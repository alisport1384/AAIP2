## Device-file loading — current default
Already have the two GGUF files? Select **فایل‌های ذخیره‌شده در دستگاه**, choose `AAIP2-Qwen3-Core-Q4_K_M.gguf` (396,704,608 bytes) and `AAIP2-Critic-r4.gguf` (2,309,728 bytes), then press **بارگذاری از فایل‌های دستگاه**. Files are passed directly as browser `File`/`Blob` objects to wllama, never uploaded or copied to OPFS by this mode. There is no fallback download if a file is missing or invalid. Core size/GGUF header are checked; critic size/header and full SHA256 are checked. This is not a full browser SHA audit of the400MB core. Tokenizer/config are embedded in GGUF; no extra model files are needed. Runtime JS/WASM assets still need an initial network load, and web search still needs internet. Choosing **دانلود از Hugging Face** retains the previous network/cache mode. File selection may need to be repeated on a fresh page for browser privacy reasons.

`test_local_browser.py` loads actual local files while blocking all HF/GGUF network requests, executes core+critic+live search, and checks no file POST/upload occurred. `test_browser.py` now explicitly selects network mode.

# AAIP2 — Cloudflare-hosted, browser-run core and critic

**Live:** https://aaip2-research.mkm-agent.workers.dev

This is not a GPU/LLM hosted on Cloudflare Workers. Cloudflare serves the UI, WASM assets, and a small search gateway; **the user's browser runs the existing AAIP2 core and rank4 critic**. No temporary inference server or tunnel is involved. No paid plan/Container/GPU was purchased or enabled by this deployment.

## Use
1. Open the live URL in an up-to-date Chrome/Edge **ordinary window, not private/incognito**.
2. Leave the cache checkbox on and press **بارگذاری مدل روی دستگاه**. First download is roughly400MB (core396.7MB + critic2.3MB + runtime assets). Download progress is shown; download can be cancelled.
3. Wait until the core and critic show ready; then send a message. Reload can reuse the optional local OPFS cache.
4. **آزادسازی حافظه** unloads the runtime, not the downloaded cache. Remove site storage in browser settings to delete cached weights.

Enough RAM and free browser storage are required. **ARMv7, old Safari, and 2GB phones are not certified.** An in-memory, no-persistent-cache mode is optional but consumes more RAM; it crashed the1.9GiB test environment in one run. The successful end-to-end test used ordinary Chromium with OPFS cache. Compatibility WASM is shipped for browsers without JSPI; those browsers were not separately validated.

## Pipeline and limitations
Each message triggers a fresh same-origin `/api/search`: EdgeSearch first; Tavily only on error/empty usable results. The browser then executes critic LoRA scale1 for evidence relevance and core scale0 for the draft. The host JS gate stops generation when evidence is empty. Formatting/repetition failures display **labelled source excerpts**, not a falsely certified model answer.

The weights still have serious observed semantic issues. An English test gave citations but invented historical claims. A successful runtime test is **not quality approval**. No training or semantic repair is performed here. The citation gate does not verify truth. The critic is also unvalidated as a quality assessor.

## Reproduce
Requires Node20+ and npm (tested Node20, Vite6.4.6, Wrangler4.86.0, wllama4.1.0).

```sh
npm ci
npm test
npm run build
# Use your own account and create a free KV namespace named AAIP2_BROWSER_USAGE.
# Put its ID in wrangler.jsonc; set account/token only in your shell, not in source.
npx wrangler deploy
npx wrangler secret put TAVILY_API_KEY
```

Cloudflare authentication uses `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` environment variables. Never commit them or `.dev.vars`. `TAVILY_API_KEY` exists **only as a Worker Secret**. The KV ID in the deployment config is not a credential; replace it when deploying to a different account. `/api/health` exposes only whether the secret is configured, not its value.

`npm run dev` is UI-only unless `/api/*` is proxied to an authorized gateway; for local gateway tests use Wrangler. `python test_browser.py` is an opt-in network/browser integration test, needs Playwright Chromium and disk/RAM; it downloads public weights, executes the real model and uses search services. Browser profiles are kept outside source in the user's cache. `TAVILY_API_KEY=... node test/real-fallback.mjs` tests a real Tavily call while simulating only the Edge outage; do not place the key literally in a shared shell command/history.

## Privacy, abuse and quotas
- Message text (up to300characters for search) is sent to EdgeSearch and, if needed, Tavily. Do not submit secrets. Model generation stays on the user's device.
- History is in page memory only. Optional cached weights live in browser OPFS, not on a server.
- Application code does not log prompts, keys, or search results; Workers observability is disabled in config.
- Same-origin JSON POST only, bounded input, safe HTTP(S) source links, and no shell/file/vault-write tools.
- Per-isolate10requests/minute/IP plus best-effort KV30Tavily calls/day. **KV consistency and isolate lifecycles mean these are not strict account-wide billing guarantees.** Provider-side limits are still recommended. Free Worker/KV quotas and search-provider quotas apply; no unlimited availability promise.
- Runtime assets are10.1MB and16.8MB, each below the25MiB per-static-file limit; GGUF remains on public Hugging Face.

## Evidence
See `reports/` in the development snapshot and `experiments/cloudflare_browser/` in the AAIP2 repository: successful browser state with coreRuns/criticRuns, live Edge results, real Tavily fallback, initial quota failures and memory-mode crash. Screenshots and test outputs deliberately preserve failures as well as successful execution.


## Live chat status
Chat-first layout with separate core/critic/search/tools states. Search provider events stream from the gateway; gateway health is not a live external-engine check. The application invokes mandatory retrieval, not autonomous model tool calling. See clarity-browser.json for real local-file core/critic execution; model semantic quality remains unapproved.
