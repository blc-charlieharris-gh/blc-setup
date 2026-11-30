---
name: project-ih-marketing-round4-1123
description: "IH Marketing page round 4 mock-up (23 Nov): money first (ROAS + cost per step from CRM wins), wins traced, webinar timing ROAS, email vs text; awaiting her approval"
metadata:
  node_type: memory
  type: project
  originSessionId: 808b8170-b22c-48bb-a2da-30ad22b06205
  modified: 2026-11-23T11:03:26.109Z
---

23 Nov 2026 Charlotte: doesn't trust IH numbers; wants ROAS + cost per lead/sign-up/demo/shown/close over 7/14/30/90/custom, organic social + Google search terms, email vs text effect, webinar timing ROAS. Round 3 (agreed 1 Nov) was never built; round 4 extends it: docs/mockups/ih-marketing-round4.html (served on localhost:8794).

Live facts found: hub_crm_wins has values but deal_id is null on all (join wins to hub_crm_deals by person_id); hub_crm_lead_links.enquiry_id is the CRM's id, not ours (trace via hub_crm_outbox.person_id or deals.ghl_contact_id -> sales_lead_intake_events). Nov wins: 8, £46,500; 6 first came from paid ads (£36,700), 1 webinar (Broads), 1 untraced (My Energy Care). Show/no-show only as hub_crm_events, never on hub_crm_bookings.status. CRM sends ~2.3 booking_made events per demo person: always count people. hub_crm_money is empty. No Search Console, organic post insights or per-person webinar attendance stored.

**Why:** she must answer "what's working" instantly with numbers she trusts.
**How to apply:** build from round 4 once approved; first-touch credit on the Scorecard, webinars/email as "helped". Related: [[project-ih-marketing-page-1101]], [[feedback_ih_leads_by_signup_ad_not_raw_search]].

Later 23 Nov (rounds 5-6, docs/mockups/ih-marketing-round6.html): she wants it LEAN. Tabs: Overview, Webinars, Direct to offer, Email & SMS, Social, Organic. Demos only (no discovery). Every count shows its rate; funnel columns = came in, booked (booking rate), turned up (show rate), no-show (count + rate), won (close rate = won / shown), won £, return, sales length (avg days came in -> won). One view only: people who came in during the dates. Ad funnels count only people whose first touch was an ad; social/organic wins go on their own tabs. ALL awareness (TOF + MOF) counts in Direct to offer (Charlotte 23 Nov, replaces the 11-11 'MOF in no cost' rule). Lead = DTO forms + homepage funnel; sign-up = webinar/lead magnet, a sign-up who books stays a sign-up. Win credit = webinar first signed up for, later ones "came back". Nov webinar was 4 Nov (campaign named "Webinar 6 Nov"). All three webinars share form_key installrhub-webinar-oct6: assign by sign-up date. Broads came via the new CRM door, not sales_lead_intake_events: the build must read both. Real figures 20 Sep-22 Nov: all ads 3.2x, webinars 6.7x, DTO 1.6x; 25 Nov sign-ups ~£42 vs £4.87 (6 Oct).
Round 7 (23 Nov, ih-marketing-round7.html): Overview = every channel (Ads, Social, Organic, Email & SMS, Unknown) with ROI; social/organic wins are "all profit". Ads tab has sub-tabs All ads / Webinars / Direct to offer. Ad spend 20 Sep-22 Nov matched Meta to the penny (£17,238.47). Ads 3.2x, everything 4.0x, webinars 6.7x, DTO 1.4x with awareness.
