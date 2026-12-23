> SUPERSEDED: the former temporary inference backend is obsolete. Current app/source: ../cloudflare-browser. Current HF landing page: ../cloudflare-browser/hf-landing.html. This folder preserves the earlier implementation for history.

---
title: AAIP2 Research Studio
emoji: 🔎
colorFrom: green
colorTo: blue
sdk: static
app_file: index.html
pinned: false
---
# AAIP2 Research Studio
Public Persian/English search-first chat UI for [AAIP2 compact core + critic](https://huggingface.co/AliErfun/AAIP2-Qwen3-0.6B).

## Hosting status — IMPORTANT
This is a **static frontend**. Docker Space creation was rejected with HTTP402 because this account does not have a required PRO subscription. No purchase was made. Its current backend runs temporarily in an Arena session through a public temporary tunnel; **it stops when that session stops**. This is not permanent Hugging Face inference hosting. When unavailable, the UI shows an offline state instead of fabricated responses.

## Execution
Every message: EdgeSearch → Tavily only on Edge failure/empty result → rank4 critic checks evidence relevance → Q4 core drafts an answer → conservative citation/repetition format check. Failed format checks display clearly labelled source excerpts instead of presenting a broken model answer as verified. This gate does not prove semantic truth. In the first real Persian test, the core produced irrelevant/repetitive text despite retrieval. Quality remains unverified.

Keys are server-only environment variables. **Never put keys in index.html or public Space variables.** Queries are sent to search providers; do not submit secrets. Chat history stays in page memory, not server logs. Every message performs a new primary search; no search response cache bypasses retrieval. Server usage counters contain only date/category/count. No shell or file-writing tool is exposed to the model.

## Independent Docker hosting
Included `Dockerfile`, `requirements.txt`, `server.py` and UI form a ready-to-deploy service. For a paid-capable Docker Space, use a separate Space, set README `sdk: docker`, `app_port: 7860`, set `TAVILY_API_KEY` as a Secret, `HOSTING_LABEL=huggingface-docker`, and the UI automatically uses same-origin outside the static HF host. No HF token is needed for these public weights.

Environment: `EDGESEARCH_URL`, `TAVILY_API_KEY`, `MODEL_REPO`, optional `MODEL_DIR`, `CHAT_DAILY_LIMIT` (default200), `TAVILY_DAILY_LIMIT` (default30), `MODEL_THREADS` (default2). Public demo quotas and a single concurrent request bound API spending. Usage DB is ephemeral unless explicitly configured to persistent storage.

## Actual test findings
- Real EdgeSearch HTTP200 with usable sources.
- Real Tavily fallback HTTP200 after a simulated Edge outage.
- Core and rank4 adapter loaded and executed on CPU.
- Persian first-generation test: irrelevant repetition and no citations (quality failure); added labelled extractive fallback for failed format checks.
- English live browser test produced citations but also unsupported historical claims. **Citation formatting is not semantic verification. Do not rely on this model for high-stakes facts.**
- Desktop and390px mobile UI exercised in Chromium; no JavaScript errors or horizontal overflow.
