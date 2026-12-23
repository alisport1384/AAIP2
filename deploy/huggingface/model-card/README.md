---
language:
- fa
- en
base_model: Qwen/Qwen3-0.6B
library_name: llama-cpp-python
pipeline_tag: text-generation
tags:
- gguf
- qwen3
- aaip2
---
# AAIP2 Qwen3 — compact core + critic
CPU-trained Qwen3-0.6B derivative. Complete compact deployment weights:
- **AAIP2-Qwen3-Core-Q4_K_M.gguf**: standalone merged core (396,704,608 bytes).
- **AAIP2-Critic-r4.gguf**: rank-4 LoRA critic (2,309,728 bytes), applied to this core, not standalone.
- SHA256 sidecars and manifest included.

Training completed: core SFT4487, offline DPO3229, critic SFT840 and DPO3229 updates. Training completion and checksums are verified; semantic quality, safety and ARMv7/32-bit compatibility are **not certified**. Tiny models can hallucinate and emit malformed tool calls. The companion app enforces retrieval in host code, not by trusting model-generated calls. Source citations are retrieved snippets, not proof of reasoning correctness.

No raw datasets, private conversation content, access tokens or optimizer state are published. Base model licensing applies; downstream training-source obligations have not received a comprehensive legal audit. No new blanket license is asserted for this derivative.

## Chat
https://huggingface.co/spaces/AliErfun/AAIP2-Chat

The critic is a separately selectable local adapter for the host-side evidence reviewer. It is not silently merged into the chat core.

## Observed quality limitations in deployment tests
A real Persian search-grounded test produced unrelated/repetitive phrases and omitted citations. An English test produced citations but included unsupported historical claims. Retrieval and adapter execution work, but **the trained model is not quality-validated or production-approved**. The app includes a limited format gate and clearly labelled search-excerpt fallback; this is not a semantic truth verifier. See the companion Space reports for evidence.

## Current live app
https://aaip2-research.mkm-agent.workers.dev — runs these same core/critic weights in the user browser; not Cloudflare GPU inference. Use a modern ordinary browser with sufficient RAM/storage. Quality is still not certified.
