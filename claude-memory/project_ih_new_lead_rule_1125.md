---
name: project_ih_new_lead_rule_1125
description: IH new lead = no earlier record of the person OR a colleague at the same company; else a booking with original source; build as step 1 of the IH Marketing accuracy checks
metadata:
  node_type: memory
  type: project
  originSessionId: 91a8901c-f34b-4686-ba45-b19aecd694db
  modified: 2026-11-25T12:54:29.291Z
---

Charlotte 25 Nov 2026 (David Newitt case): someone is only a new lead if we don't already have them on the system. If we do, they count as a booking (a lead that booked), never a new lead, and every report must show their ORIGINAL source; what brought them back to book is a nice extra.
- Same person = email or phone (last 9 digits). Same company = same work email domain (never gmail/hotmail etc.) or same company name: a colleague's earlier record makes them not new, and the company's first source is their original source (David at Greenstorm, booked 25 Nov via old GHL nurture email 1; colleague Usama came in via the Forecast calculator 29 Sep).
- Earlier records to check: site_form_submissions (non-webinar forms), sales_lead_intake_events, meta_lead_events (IH), installer_prospects.
- Today hub_ih_first_lead_ids only looks at sales_lead_intake_events, so GHL-backfilled forms (e.g. Forecast) are missed; Lead Intake (useLandingLeads) only hides existing clients. Fix both, plus every reader (whole impact).
- Also add Sam Taylor / taylorrenewables.co.uk (Installer MOT test fills, 29 Sep to 12 Oct) to the test filter.

**Why:** David showed as a new lead on Lead Intake and the IH Marketing page.
**How to apply:** do it first in the IH Marketing accuracy checks (after the video funnel build), then compare the page with Serafim's CRM. Related: [[project_ih_marketing_page_1123]], [[feedback_ih_leads_by_signup_ad_not_raw_search]]

**Update 25 Nov (#ih-rebook-company-match-1125, run):** hub_ih_company_key replaced by hub_ih_company_keys(email, company) returning text[]: work domain, the name inside the domain (renewafuel.co.uk -> n:renewafuel) and the company name, names letters/digits only. Readers: hub_ih_marketing, hub_ih_first_lead_ids, hub_ih_known_before. Also bool_and(outcome='cancelled') skipped blank outcomes, so rebooked people showed cancelled; fixed with coalesce in hub_ih_marketing, _messages, _video_stats, _website_stats. Nov 1-24 after: 255 people, 48 booked.
