#!/usr/bin/env python3
"""AAIP2 reproducible CPU continuation: immutable base, durable full checkpoints.

The source AAIP repository is read-only. All writes are draft release assets in AAIP2.
This continues the completed source run 20 from its F16 (NOT Q4) GGUF; it does not
resume the historical source optimizer. A verified local Persian replay file is required.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from aaip.training.durable import DraftStore, sha256

WORK = ROOT / "outputs" / "AAIP2"
BASE = WORK / "base_hf"
DATA = WORK / "data"
TRAIN = WORK / "train"
MODEL_REVISION = "7ae557604adf67be50417f59c2c2f167def9a775"
LLAMA_REVISION = "a4e5552dbbb8128d5a3335b7dafba40a45a24eac"
LLAMA = Path(os.environ.get("LLAMA_CPP_DIR", "/tmp/llama.cpp"))


def run(*args: str, env: dict | None = None) -> None:
    print(">>>", " ".join(map(str, args)), flush=True)
    subprocess.run(list(map(str, args)), cwd=ROOT, check=True,
                   env={**os.environ, "PYTHONPATH": str(ROOT / "src"), **(env or {})})


def experiment_id() -> str:
    h = hashlib.sha256()
    for name in ("configs/aaip2_cpu_continuation.yaml", "scripts/aaip2_run.py",
                 "src/aaip/training/train_sft.py", "src/aaip/training/loss_masking.py",
                 "src/aaip/data/epistemic_dataset_builder.py", "src/aaip/data/targeted_skills.py",
                 "data/targeted/skills_v1.jsonl", "configs/tool_contracts.json"):
        h.update((ROOT / name).read_bytes())
    return h.hexdigest()


def required_replay() -> Path:
    raw = os.environ.get("AAIP2_PERSIAN_REPLAY")
    expected = os.environ.get("AAIP2_PERSIAN_REPLAY_SHA256")
    if not raw or not expected:
        raise RuntimeError("set AAIP2_PERSIAN_REPLAY and AAIP2_PERSIAN_REPLAY_SHA256 explicitly")
    path = Path(raw)
    if not path.is_file() or sha256(path) != expected:
        raise RuntimeError("Persian replay missing or checksum mismatch")
    return path


def prepare(source: Path, store: DraftStore) -> None:
    replay_path = required_replay()  # fail before expensive model loading
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from aaip.training.train_sft import _load_jsonl, _tokenize_split
    # An F16 model archive must exist. Do not silently substitute a public base or Q4.
    candidates = [p for p in source.rglob("*.gguf") if p.name.endswith("-f16.gguf")]
    if len(candidates) != 1:
        raise RuntimeError(f"expected exactly one original F16 GGUF, found {len(candidates)}")
    gguf = candidates[0]
    from gguf import GGUFReader
    reader = GGUFReader(str(gguf))
    if not reader.tensors or any(t.tensor_type.name not in {"F16", "F32"} for t in reader.tensors):
        raise RuntimeError("refusing a quantized continuation base")
    del reader
    BASE.mkdir(parents=True, exist_ok=True)
    print("[BASE] restoring original trained F16 GGUF, not retraining from stock Qwen", flush=True)
    model = AutoModelForCausalLM.from_pretrained(str(gguf.parent), gguf_file=gguf.name,
            torch_dtype=torch.float16, low_cpu_mem_usage=True)
    if model.config.model_type != "qwen2":
        raise RuntimeError("wrong source architecture")
    # Counterexample guard: a successful load is insufficient if a tensor was
    # renamed/transposed incorrectly or silently initialized. Compare EVERY source
    # F16/F32 tensor against the restored HF tensor, not just the file size.
    import numpy as np
    from transformers.modeling_gguf_pytorch_utils import get_gguf_hf_weights_map
    mapping = get_gguf_hf_weights_map(model)
    state = model.state_dict()
    verify_reader = GGUFReader(str(gguf))
    verified_tensors = 0
    for tensor in verify_reader.tensors:
        hf_name = mapping.get(tensor.name)
        if not hf_name or hf_name not in state:
            raise RuntimeError(f"unmapped source tensor: {tensor.name}")
        restored = state[hf_name].detach().cpu().numpy()
        reference = tensor.data.astype(restored.dtype, copy=False)
        if restored.shape != reference.shape or not np.array_equal(restored, reference):
            raise RuntimeError(f"GGUF to HF tensor mismatch: {tensor.name} -> {hf_name}")
        verified_tensors += 1
    del verify_reader, state, reference, restored
    print(f"[BASE] verified {verified_tensors} source tensors against HF weights", flush=True)
    # The original recipe did not change the Qwen2.5 vocabulary. Pin its public tokenizer.
    tokenizer = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct", revision=MODEL_REVISION)
    if model.config.vocab_size != len(tokenizer):
        # Qwen reserves unused embedding slots; the public tokenizer may be smaller.
        if model.config.vocab_size < len(tokenizer):
            raise RuntimeError("tokenizer exceeds restored embedding vocabulary")
    model.config.use_cache = True
    model.save_pretrained(BASE, safe_serialization=True)
    tokenizer.save_pretrained(BASE)
    source_manifest = {"source_repository": "alisport1384/AAIP", "source_run": 47283644993,
        "source_artifact": 15822083545, "source_gguf": gguf.name, "sha256": sha256(gguf),
        "source_dtype": "F16/F32 only", "verified_tensor_count": verified_tensors, "tokenizer_revision": MODEL_REVISION,
        "experiment": experiment_id(), "private_hf_replay_available": True, "replay_sha256": sha256(replay_path),
        "continuation_not_exact_resume_of_source": True}
    (BASE / "aaip2_base_manifest.json").write_text(json.dumps(source_manifest, indent=2))
    del model
    import gc
    gc.collect()
    run(sys.executable, "-m", "aaip.data.epistemic_dataset_builder", "--output-dir", str(DATA),
        "--epistemic-repeat", "1", "--external-persian-replay", str(replay_path),
        "--max-external-replay", os.environ.get("AAIP2_MAX_EXTERNAL_REPLAY", "120"),
        "--targeted-data", str(ROOT / "data/targeted/skills_v1.jsonl"))
    features, stats = _tokenize_split(_load_jsonl(DATA / "core_sft_train.jsonl"), tokenizer,
                                     max_length=3072, verify_first=True)
    if stats["kept_rows"] != stats["input_rows"]:
        raise RuntimeError("a training row was discarded")
    (DATA / "tokenization_preflight.json").write_text(json.dumps(stats, indent=2))
    (DATA / "experiment.json").write_text(json.dumps({"experiment": experiment_id(),
        "train_sha256": sha256(DATA / "core_sft_train.jsonl"), "target_steps": 110}, indent=2))
    print("[DATA]", json.dumps(stats), flush=True)
    store.upload_directory(BASE, "base-hf.tar")
    store.upload_directory(DATA, "data.tar")
    print("PREPARE_COMPLETE", flush=True)


def restore_inputs(store: DraftStore) -> None:
    store.restore_directory("base-hf.tar", WORK)
    store.restore_directory("data.tar", WORK)
    experiment = json.loads((DATA / "experiment.json").read_text())
    if experiment["experiment"] != experiment_id():
        raise RuntimeError("code/recipe changed: refuse stale checkpoints, use a new experiment release")
    if experiment["train_sha256"] != sha256(DATA / "core_sft_train.jsonl"):
        raise RuntimeError("dataset checksum changed")


def train(stop: int, store: DraftStore) -> None:
    restore_inputs(store)
    TRAIN.mkdir(parents=True, exist_ok=True)
    checkpoint = store.latest_checkpoint()
    if checkpoint:
        step, name = checkpoint
        store.restore_directory(name, TRAIN)
        meta = json.loads((TRAIN / f"checkpoint-{step}" / "aaip2_checkpoint.json").read_text())
        if meta["experiment"] != experiment_id() or meta["max_steps"] != 110:
            raise RuntimeError("checkpoint is from another experiment")
        print(f"[RESUME] exact optimizer/scheduler/RNG checkpoint step {step}", flush=True)
        if step >= stop:
            print(f"[RESUME] chunk ending at {stop} already complete", flush=True)
            return
    run(sys.executable, "-m", "aaip.training.train_sft", "--config", "configs/aaip2_cpu_continuation.yaml",
        "--train-file", str(DATA / "core_sft_train.jsonl"), "--val-file", str(DATA / "core_sft_val.jsonl"),
        "--base-model", str(BASE), "--output-dir", str(TRAIN), "--precision", "cpu",
        "--resume-from-checkpoint", "auto",
        env={"AAIP2_STOP_AFTER_STEP": str(stop), "AAIP2_EXPERIMENT": experiment_id()})
    summary = json.loads((TRAIN / "training_summary.json").read_text())
    if summary["global_step"] < stop:
        raise RuntimeError("trainer stopped earlier than requested")
    report = WORK / f"training-summary-step-{summary['global_step']:04d}.json"
    report.write_text(json.dumps(summary, indent=2))
    store.upload(report)
    if summary["training_complete"]:
        store.upload_directory(TRAIN / "adapter_final", "adapter-final.tar")
        print("TRAINING_COMPLETE 110/110 optimizer steps", flush=True)
    else:
        print(f"CHUNK_COMPLETE {summary['global_step']}/110 (not final)", flush=True)


def build_llama() -> None:
    if not (LLAMA / ".git").exists():
        run("git", "clone", "--filter=blob:none", "https://github.com/ggml-org/llama.cpp.git", str(LLAMA))
    run("git", "-C", str(LLAMA), "checkout", LLAMA_REVISION)
    run("cmake", "-S", str(LLAMA), "-B", str(LLAMA / "build"), "-DGGML_CUDA=OFF",
        "-DBUILD_SHARED_LIBS=OFF", "-DLLAMA_CURL=OFF")
    run("cmake", "--build", str(LLAMA / "build"), "--target", "llama-server", "llama-quantize", "-j", "4")


def export(store: DraftStore) -> None:
    restore_inputs(store)
    store.restore_directory("adapter-final.tar", TRAIN)
    store.download("training-summary-step-0110.json", WORK / "training_summary.json")
    summary = json.loads((WORK / "training_summary.json").read_text())
    if not summary["training_complete"] or summary["global_step"] != 110:
        raise RuntimeError("no fully completed training available")
    run(sys.executable, "-m", "aaip.training.merge_export", "--base-model", str(BASE),
        "--adapter-dir", str(TRAIN / "adapter_final"), "--output-root", str(WORK / "merged"),
        "--stage", "phase2", "--dtypes", "float16", "--private")
    build_llama()
    run(sys.executable, "-m", "aaip.training.export_gguf", "--model-dir", str(WORK / "merged/merged_fp16"),
        "--output-dir", str(WORK / "gguf"), "--prefix", "aaip2-core-0.5b",
        "--llama-cpp-dir", str(LLAMA), "--quants", "Q4_K_M")
    # Each file remains <2 GiB. Weights stay on the unpublished draft release.
    store.upload_directory(WORK / "merged/merged_fp16", "merged-fp16.tar")
    for f in sorted((WORK / "gguf").glob("*.gguf")):
        store.upload(f)
    store.upload_directory(LLAMA / "build/bin", "llama-binaries.tar")
    print("EXPORT_COMPLETE", flush=True)


def evaluate(store: DraftStore) -> None:
    import importlib.util
    spec = importlib.util.spec_from_file_location("cpu_pipeline", ROOT / "scripts/aaip_cpu_full_pipeline.py")
    pipeline = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pipeline)
    model = store.download("aaip2-core-0.5b-Q4_K_M.gguf", WORK / "gguf/model.gguf")
    store.restore_directory("llama-binaries.tar", LLAMA / "build")
    os.chmod(LLAMA / "build/bin/llama-server", 0o755)
    p = pipeline.work_paths(WORK)
    report = WORK / "eval_phase6_core_base_full/golden_250_report.json"
    failed = False
    try:
        pipeline.stage_eval(p, limit=250, buckets="", port=8081, stage="phase6_core", use_lora=False,
            model_override=model, no_cache=True, out_name="full", enforce_gate=True, gate_mode="release")
    except SystemExit:
        failed = True
    if report.exists():
        store.upload_directory(report.parent, "full-evaluation.tar")
        # Only aggregate metrics are public artifacts, not predictions that may contain inputs.
        public = ROOT / "public_reports"
        public.mkdir(exist_ok=True)
        shutil.copy2(report, public / "golden_250_report.json")
        shutil.copy2(WORK / "llama_server_phase6_core_base_full.log", public / "llama_server.log")
    if failed:
        raise SystemExit("TRAINING COMPLETED, but corrected quality gates did not certify release. See real report.")
    print("FULL_250_RELEASE_CERTIFIED", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["prepare", "train", "export", "eval"])
    ap.add_argument("--source-dir", type=Path, default=ROOT / "source_artifact")
    ap.add_argument("--stop-after", type=int, default=110)
    args = ap.parse_args()
    WORK.mkdir(parents=True, exist_ok=True)
    store = DraftStore()
    if args.stage == "prepare": prepare(args.source_dir, store)
    elif args.stage == "train": train(args.stop_after, store)
    elif args.stage == "export": export(store)
    else: evaluate(store)

if __name__ == "__main__":
    main()
