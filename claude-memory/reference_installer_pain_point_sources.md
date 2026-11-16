---
name: reference_installer_pain_point_sources
description: "Where installer and homeowner pain points live in the Hub DB (for webinar topics, ad angles, content): tables, counts at 11 Nov 2026, gaps"
metadata:
  node_type: memory
  type: reference
  originSessionId: 8850eeb1-5c0f-44f0-b530-ed1c5d361987
  modified: 2026-11-11T16:21:22.052Z
---

Pain-point sources (read-only SQL, 11 Nov 2026):
- `installer_prospects.notes` (809 useful) + `sales_outreach_log.notes` (431, some Fathom summaries): best source, installers' own situation. Theme counts: capacity/labour 56, own marketing 40, finance 36, grants 35, MCS 20, closing 14, lead quality 14.
- `installer_prospects.disqualified_reason` (free text) + `lost_objection` (enum, mostly "other").
- `hub_event_chat_notes` (webinar chat by event_slug), `site_form_submissions.answers` jsonb (form_key installrhub-webinar-*: service, installs, mcs, reasons; installrhub-webinar-question).
- `cancellation_events` (category + notes): homeowner side, why surveys fall through.
- Gaps: no "biggest challenge" sign-up question yet (Charlotte raising it); Brad's Fathom recordings are links only.

Output: Webinar topic shortlist doc https://claude.ai/artifact/Dt4eQncCToxWMJzTB1j2kX. Related: [[project_webinar_questions_1102]].
