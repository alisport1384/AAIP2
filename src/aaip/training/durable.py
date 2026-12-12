"""Complete Trainer checkpoints persisted to a draft release in AAIP2 only.

Draft releases are never published by this module. Checkpoint archives include
optimizer, scheduler, trainer state and RNG, not just adapter weights.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import tarfile
import tempfile
import time
from typing import Any

REPOSITORY = "alisport1384/AAIP2"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def extract_checked(archive: Path, destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    root = destination.resolve()
    with tarfile.open(archive) as tar:
        for item in tar.getmembers():
            if item.issym() or item.islnk() or not (item.isfile() or item.isdir()):
                raise ValueError("unsupported archive member")
            if not (root / item.name).resolve().is_relative_to(root):
                raise ValueError("unsafe archive path")
        tar.extractall(destination, filter="data")


class DraftStore:
    def __init__(self, release_id: str | None = None) -> None:
        import requests
        self.release_id = str(release_id or os.environ["AAIP2_RELEASE_ID"])
        repository = os.environ.get("GITHUB_REPOSITORY", REPOSITORY)
        if repository != REPOSITORY:
            raise RuntimeError("writes are restricted to alisport1384/AAIP2")
        self.base = f"https://api.github.com/repos/{REPOSITORY}"
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
            "Accept": "application/vnd.github+json",
        })
        self.release = self.json_request("GET", f"/releases/{self.release_id}")
        if not self.release.get("draft"):
            raise RuntimeError("refusing to store weights on a published release")
        expected = f"{self.base}/releases/{self.release_id}"
        if self.release.get("url") != expected:
            raise RuntimeError("unexpected release owner")

    def json_request(self, method: str, path: str, **kwargs: Any) -> Any:
        import requests
        # Retry reads for a bounded period. Never blindly replay dispatch POSTs:
        # a lost response could otherwise create a duplicate training run.
        attempts = 9 if method.upper() == "GET" else 3
        last_status = "network"
        for attempt in range(attempts):
            response = None
            try:
                response = self.session.request(method, self.base + path, timeout=(20, 120), **kwargs)
                last_status = response.status_code
                limited = response.status_code == 429 or (
                    response.status_code == 403 and (
                        response.headers.get("x-ratelimit-remaining") == "0"
                        or "retry-after" in response.headers))
                if not limited and response.status_code not in (500, 502, 503, 504):
                    response.raise_for_status()
                    return response.json() if response.content else None
            except (requests.ConnectionError, requests.Timeout):
                if method.upper() not in ("GET", "DELETE"):
                    raise
            if attempt + 1 == attempts:
                break
            delay = min(300, 15 * 2 ** attempt)
            if response is not None:
                try:
                    delay = max(delay, float(response.headers.get("retry-after", "0")))
                except ValueError:
                    from email.utils import parsedate_to_datetime
                    delay = max(delay, parsedate_to_datetime(response.headers["retry-after"]).timestamp() - time.time())
                if response.headers.get("x-ratelimit-remaining") == "0":
                    delay = max(delay, float(response.headers.get("x-ratelimit-reset", "0")) - time.time() + 1)
            # Fail rather than retry before a very long server-requested wait.
            if delay > 1800:
                raise RuntimeError("GitHub retry window exceeds checkpoint request budget")
            print(f"[DURABLE] transient API status={last_status}; retry {attempt + 1}/{attempts} after {delay:.0f}s", flush=True)
            time.sleep(max(0, delay))
        raise RuntimeError(f"GitHub API failed after bounded retries ({last_status})")

    def assets(self) -> list[dict[str, Any]]:
        out = []
        page = 1
        while True:
            rows = self.json_request("GET", f"/releases/{self.release_id}/assets?per_page=100&page={page}")
            out.extend(rows)
            if len(rows) < 100:
                return out
            page += 1

    def upload(self, path: Path) -> None:
        import requests
        expected = sha256(path)
        size = path.stat().st_size
        url = f"https://uploads.github.com/repos/{REPOSITORY}/releases/{self.release_id}/assets"
        status = "network"
        for attempt in range(9):
            # Reconcile each attempt: an upload may have completed even when its
            # response was lost. Delete only incomplete same-name placeholders.
            old = next((a for a in self.assets() if a["name"] == path.name), None)
            if old:
                if old.get("state") == "starter":
                    self.json_request("DELETE", f"/releases/assets/{old['id']}")
                else:
                    if old["size"] != size:
                        raise RuntimeError("refusing to replace a conflicting completed asset")
                    digest = old.get("digest")
                    if digest != "sha256:" + expected:
                        with tempfile.TemporaryDirectory() as temp:
                            remote = self.download(path.name, Path(temp) / path.name)
                            if sha256(remote) != expected:
                                raise RuntimeError("completed asset checksum conflict; retained unchanged")
                    print(f"[DURABLE] verified existing {path.name}", flush=True)
                    return
            response = None
            try:
                with path.open("rb") as f:
                    response = self.session.post(url, params={"name": path.name}, data=f,
                        headers={"Content-Type": "application/octet-stream"}, timeout=(30, 900))
                status = response.status_code
                if status == 201:
                    asset = response.json()
                    if asset.get("state") != "uploaded" or asset.get("size") != size:
                        raise RuntimeError("asset upload returned incomplete metadata")
                    print(f"[DURABLE] uploaded {path.name} ({size} bytes)", flush=True)
                    return
                limited = status == 403 and (response.headers.get("x-ratelimit-remaining") == "0" or "retry-after" in response.headers)
                if status not in (422, 429, 500, 502, 503, 504) and not limited:
                    raise RuntimeError(f"asset upload failed: HTTP {status}")
            except (requests.ConnectionError, requests.Timeout):
                status = "network"
            if attempt == 8:
                break
            delay = min(300, 15 * 2 ** attempt)
            if response is not None:
                value = response.headers.get("retry-after")
                if value:
                    try:
                        delay = max(delay, float(value))
                    except ValueError:
                        from email.utils import parsedate_to_datetime
                        delay = max(delay, parsedate_to_datetime(value).timestamp() - time.time())
                if response.headers.get("x-ratelimit-remaining") == "0":
                    delay = max(delay, float(response.headers.get("x-ratelimit-reset", "0")) - time.time() + 1)
            if delay > 1800:
                raise RuntimeError("upload retry exceeds bounded wait budget")
            print(f"[DURABLE] upload status={status}; retry {attempt + 1}/9 after {delay:.0f}s", flush=True)
            time.sleep(max(0, delay))
        raise RuntimeError(f"asset upload failed after bounded retries ({status})")

    def upload_directory(self, directory: Path, name: str) -> None:
        with tempfile.TemporaryDirectory() as temp:
            archive = Path(temp) / name
            with tarfile.open(archive, "w") as tar:
                tar.add(directory, arcname=directory.name)
            digest = archive.with_suffix(archive.suffix + ".sha256")
            digest.write_text(sha256(archive) + "\n")
            self.upload(archive)
            self.upload(digest)  # A checkpoint is complete only when both assets exist.

    def download(self, name: str, destination: Path) -> Path:
        asset = next((a for a in self.assets() if a["name"] == name), None)
        if not asset:
            raise FileNotFoundError(name)
        destination.parent.mkdir(parents=True, exist_ok=True)
        with self.session.get(f"{self.base}/releases/assets/{asset['id']}",
                headers={"Accept": "application/octet-stream"}, stream=True, timeout=(30, 900)) as response:
            response.raise_for_status()
            if "application/json" in response.headers.get("Content-Type", ""):
                raise RuntimeError("asset API returned metadata instead of binary")
            with destination.open("wb") as f:
                for chunk in response.iter_content(8 * 1024 * 1024):
                    f.write(chunk)
        if destination.stat().st_size != asset["size"]:
            raise RuntimeError("incomplete asset download")
        return destination

    def restore_directory(self, name: str, destination: Path) -> None:
        with tempfile.TemporaryDirectory() as temp:
            archive = self.download(name, Path(temp) / name)
            check = self.download(name + ".sha256", Path(temp) / (name + ".sha256"))
            if sha256(archive) != check.read_text().strip():
                raise RuntimeError("checkpoint/base checksum mismatch")
            extract_checked(archive, destination)

    def latest_checkpoint(self) -> tuple[int, str] | None:
        import re
        names = {a["name"] for a in self.assets()}
        complete = []
        for name in names:
            match = re.fullmatch(r"checkpoint-step-(\d+)\.tar", name)
            if match and name + ".sha256" in names:
                complete.append((int(match.group(1)), name))
        return max(complete) if complete else None


def make_durable_callback() -> Any:
    from transformers import TrainerCallback
    stop_after = int(os.environ.get("AAIP2_STOP_AFTER_STEP", "0"))
    store = DraftStore() if os.environ.get("AAIP2_RELEASE_ID") else None

    class DurableCheckpoint(TrainerCallback):
        def on_step_end(self, args, state, control, **kwargs):
            if stop_after and state.global_step >= stop_after:
                control.should_save = True
                control.should_training_stop = True
            return control

        def on_save(self, args, state, control, **kwargs):
            checkpoint = Path(args.output_dir) / f"checkpoint-{state.global_step}"
            required = ["trainer_state.json", "optimizer.pt", "scheduler.pt", "rng_state.pth"]
            if not all((checkpoint / n).exists() for n in required):
                raise RuntimeError("refusing to persist a non-resumable checkpoint")
            manifest = {"global_step": state.global_step, "max_steps": state.max_steps,
                        "experiment": os.environ.get("AAIP2_EXPERIMENT", ""),
                        "git_sha": os.environ.get("GITHUB_SHA", "local")}
            (checkpoint / "aaip2_checkpoint.json").write_text(json.dumps(manifest, indent=2))
            if store:
                store.upload_directory(checkpoint, f"checkpoint-step-{state.global_step:04d}.tar")
            print(f"[DURABLE] complete optimizer checkpoint at step {state.global_step}", flush=True)
            return control

    return DurableCheckpoint()
