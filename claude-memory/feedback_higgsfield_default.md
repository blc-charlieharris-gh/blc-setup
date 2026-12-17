---
name: feedback-higgsfield-default
description: "Make all images, videos and voices through the Hub media tool (installrhub-media), never the Higgsfield CLI or Higgsfield's own connector"
metadata:
  type: feedback
---

Updated 17 Dec 2026 (replaces the old "always use the Higgsfield CLI" rule). All images, videos and voices go through the Hub media tool (installrhub-media), which uses our API accounts and logs the cost. Never generate with the `higgsfield` command line or Higgsfield's own connector: both spend the old Team plan's credits, which is being cancelled.

Ask which model before generating (compare_models, then Charlotte picks).

**Why:** two Higgsfield pots caused top-ups to the wrong one in Nov and Dec 2026. See [[higgsfield-hub-api-only-1217]].
**How to apply:** the CLI is only for reading the Team plan balance until it ends.
