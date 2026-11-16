---
name: feedback_ad_copy_via_gpt
description: "Ad copy: when she asks for GPT, write it with GPT via OpenRouter, never swap in my own rewrite (11-14)"
metadata:
  type: feedback
---

When Charlotte asks for ad copy from GPT, generate it with GPT via OpenRouter (openai/gpt-5.6-sol-pro worked) and iterate the prompt, not the words myself.

**Why:** 11-14 she said the GPT copy "could be better"; I rewrote it by hand. She replied "no i asked for gpt, its better than you at copy".

**How to apply:** improve copy by tightening the GPT brief (one angle per version, no fact-dumping, hooks that also work as headlines, keep each ad in its own angle), then rerun. Script pattern lives in this session's scratchpad gpt5.py. Related: [[feedback_ad_hooks_copy_first_no_caveats]]
