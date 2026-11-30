---
name: feedback-live-hosted-site-updates-on-new-vercel-link
description: "Charlotte 27-28 Nov: live hosted site updates go on <project>-update.vercel.app for approval, Upload zip only after; the flow lives in the crew-website skill, not the Hub"
metadata:
  type: feedback
---

Rule (Charlotte 27 Nov 2026, Infused Solar finance page; 28 Nov: build it into the skills, not the Hub):
- **Hosted site already live** (delivery_method host, golive_live_at set, status transferred): the update goes on its own review link, `<project>-update.vercel.app` (crew-skills `scripts/deploy-update.mjs`, noindex), the builder sends the client the link from the Hub, and only after approval does the builder press Upload zip, which saves source.zip and publishes to the live domain.
- **Handed-over sites and sites not live yet:** unchanged.

**Why:** Upload zip (lib/saveBuild then the site_save job then api/site-publish.js) saves source.zip AND deploys production on the job's one Vercel project, which after go-live IS the client's domain. The daily blog run republishes source.zip, so an unapproved zip stays live. Add a task / Take it back on a transferred site sets status deployed, and the portal shows "Coming soon" (Infused 27 Nov, fixed by SQL).
**How to apply:** the flow is section 7 of the crew-website skill (crew-skills 0.2.0). No Hub feature: the planned update.zip / "Put it live" Hub build was dropped ([[project-no-hub-building-1126]]). On a live job never press Add a task / Take it back / Publish for an update. After approval, check the portal still shows the site. Related: [[project-infused-solar-domains-1126]].
