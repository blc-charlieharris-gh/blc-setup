---
name: local-attribution-testing
description: "How to test installrhub-static tracking (ih_channel, referrer, consent) locally, incl. faking a Google referrer and the preview_start trap"
metadata:
  node_type: memory
  type: reference
  originSessionId: 0b280666-9553-42f8-8cef-eb33f3b933a1
  modified: 2026-11-25T13:37:31.281Z
---

- `preview_start {name}` picks up the MAIN checkout's `.claude/launch.json` ("ih-site", `serve` on 4321, no mock API), even from a worktree. To test a branch, run `node scripts/dev-server.mjs <port>` from the worktree in the background, then `preview_start {url: "http://localhost:<port>/"}`. The mock logs each POST body (first 400 chars).
- Fake a search referrer: open `http://google.localhost:<port>/privacy` (Chrome resolves *.localhost), add an `<a href="http://localhost:<port>/">` with JS and click it. The referrer host contains "google.", so track.js derives organic-search.
- Consent: `localStorage.ih_cookie_consent` = `accepted` / `declined`. Only `accepted` keeps the bag in sessionStorage.
- To compare with main: `git worktree add --detach ../wt-main-compare origin/main` and serve it on another port.

Related: [[clean-address-tradeoff]]
