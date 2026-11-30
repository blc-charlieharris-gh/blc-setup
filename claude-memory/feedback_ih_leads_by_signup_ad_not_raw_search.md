---
name: feedback-ih-leads-by-signup-ad-not-raw-search
description: "Count IH leads per ad set via hub_ih_signup_ad (fill_ad_id), never by searching raw for an ad set id; returning people keep old first-touch UTMs"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d631cdc5-24d5-4685-8368-d719e8032443
  modified: 2026-11-20T17:39:11.284Z
---

20 Nov 2026: I told Charlotte the Hub had only 9 of Meta's 13 Hydra leads. Wrong: all 12 form leads were in sales_lead_intake_events. I'd matched by searching raw for the ad set id, and 3 returning people (earlier webinar sign-ups) keep their FIRST-touch "UTM Campaign"/contact_source ("Webinar Sign Up", old campaign). Their fill_ad_id was the Hydra ad. Meta's 13th "lead" was a pixel lead, not a form fill. She said the Hub should never have fewer than Meta.

**Why:** a false gap nearly drove a wrong ad set decision (Interests looked worst, really tied for cheapest).
**How to apply:** per ad / ad set, join `public.hub_ih_signup_ad(raw, contact_email, occurred_at)` to `ads_ads.external_id` (ads_ads.adset_id is a Hub uuid). Check the form's /leads list against the Hub before calling anything missing. Apply her "new people only" rule separately (priorIntakeCount > 0 = returning). Related: [[project_ih_reporting_rules_1111]] [[feedback-meta-lead-counting]]
