---
name: feedback_text_ads_html_not_ai_image
description: "Text-heavy statics (notes, forum posts, calendars): build in HTML + Playwright; AI image lettering drifts and looks fake (11-14)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 03c4ae4c-3a8b-440c-9f6d-ed8ae28e40ec
  modified: 2026-11-14T13:53:17.438Z
---

For static ads that are mostly text or app UI (iPhone Notes, forum post, phone calendar), build the design in HTML with real system fonts and render with Playwright at 400x500 CSS, device_scale_factor 2.7 (1080x1350). GPT Image 2 can draft the look, but its lettering subtly changes towards the end of long text and Charlotte spots it ("looks AI generated"). Leave empty space at the bottom of note/screenshot styles or it reads as squashed.

**Why:** 11-13/14: Reddit post, calendar and Notes ad were all rejected as AI-looking until rebuilt in HTML.
**How to apply:** for her GPT image requests, generate with GPT first if asked, then rebuild the chosen design in HTML for the final; say so in one line. Related: [[feedback_ad_copy_via_gpt]]
