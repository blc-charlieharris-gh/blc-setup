---
name: feedback-hub-build-runs-lint
description: "Hub (marketing-agent) Vercel build runs eslint; one lint error in any file, tests included, fails the deploy (12-07, #3874)"
metadata:
  type: feedback
---

12-07 #3874 merged but never went live: the production build ran eslint and stopped on one error in my new smoke test (`global.fetch`, no-undef). Charlotte saw "nothing has changed" and a failed deployment. Fixed with `globalThis.fetch`.

**Why:** `npm run build` lints the whole repo; warnings pass, a single error fails the deploy, and test files count.
**How to apply:** before pushing any Hub branch, run `npx eslint <changed files>` and fix every error (use `globalThis`, never `global`). Passing vitest is not enough.
