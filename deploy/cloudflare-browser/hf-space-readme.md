---
title: AAIP2 Research Studio
emoji: 🔎
colorFrom: green
colorTo: blue
sdk: static
app_file: index.html
pinned: false
---
# AAIP2 — browser inference, Cloudflare search gateway

## [Open the working Cloudflare app in a new tab](https://aaip2-research.mkm-agent.workers.dev)

The former temporary inference backend is obsolete. This Space is now an entry page. The current app runs the trained GGUF core and rank4 critic **on the user's device**, not on Cloudflare GPU or this static Space. Open it directly in a new tab to enable cross-origin isolation and WASM threads; don't embed it in this iframe.

Use up-to-date ordinary Chrome/Edge, leave cache enabled, click the model-load button and wait for the initial roughly400MB download. RAM and browser disk space are required. Private/incognito and low-memory modes have failed tests; ARMv7 and2GB phones are not certified.

Every chat message performs EdgeSearch first, Tavily only on failure/empty results, then browser-side critic and core generation. Keys are Cloudflare Worker Secrets, not in this HTML. Worker hosting uses free-plan features; search provider and Worker/KV quotas still apply.

Successful browser tests verified real execution of both models, live search, and a real Tavily request with only Edge outage simulated. **Model quality remains poor/unverified:** cited English output still hallucinated; Persian output failed the format gate and was replaced by labelled source excerpts. No semantic quality certification is implied.

Current browser source is in `cloudflare/`; current evidence is in `cloudflare-reports/`. Old root server/UI files are historical artifacts and are not the live backend. The AAIP2 GitHub repository contains the complete source and checkpoints.

Model: https://huggingface.co/AliErfun/AAIP2-Qwen3-0.6B

## Load your saved files
The Cloudflare UI now defaults to selecting core and critic GGUF files from the device. No weight download or upload occurs in that mode. Runtime assets and live web search still need internet.


## Live chat status
Chat-first layout with separate core/critic/search/tools states. Search provider events stream from the gateway; gateway health is not a live external-engine check. The application invokes mandatory retrieval, not autonomous model tool calling. See clarity-browser.json for real local-file core/critic execution; model semantic quality remains unapproved.
