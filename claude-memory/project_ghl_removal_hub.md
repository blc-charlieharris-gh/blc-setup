---
name: project_ghl_removal_hub
description: Hub removes GHL altogether (10-21, decisions 10-24, audit-first 10-25); plan in marketing-agent .claude/docs/plan-ghl-removal-1024.md
metadata:
  type: project
---

10-21 Charlotte: "we are tasked with removing GHL for the hub completely. Starting with InstallrHub, then Green Tide
and clients." (Earlier the same day she'd said "just preparing"; this replaced it.) Plan by phase:
marketing-agent `.claude/docs/hub-audit/README.md` section "GHL removal"; touchpoint map
`.claude/docs/ghl-touchpoints-2026-10-21.md`; shareable page https://claude.ai/artifact/WGXDv6bNK1sAubUmLKb6rJ
(already passed to Serafim). Marketing texts Twilio-only (#2267). WhatsApp is Serafim's, not the Hub's.

**Why:** she corrected me twice that day: don't block live features early (Sales kit must keep working, its GHL notes
are deliberate until phase 1 moves them), and WhatsApp isn't Hub scope.
**How to apply:** work phase by phase; within a phase, keep features working until their replacement exists; app-side
pieces (person id, contacts home, calendar engine, homeowner texts switch, dialer) are Serafim's. Related:
[[project_leaving_ghl_calendar_emails]].

**Added 23 Oct (from the Green Tide lead break, see [[project_greentide_new_leads_not_reaching_telesales_1022]]):**
1. lead-ingest writes our lead record BEFORE the GHL upsert, so a GHL outage can't stop telesales.
2. The dialer keys on our lead id, not ghl_contact_id (dialer_feed_from_intake skips rows with no GHL id): Serafim.
3. InstallrHub installer forms go through lead-ingest straight to sales_lead_intake_events (today via InstallrHub GHL's webhook).
4. Delete the GT GHL workflow's webhook step to n8n.
5. After each phase, re-run the strict Send test lead on every live form (it fails anything that arrives via GHL/n8n).

**Added 24-25 Oct (blc-e5), plan now `.claude/docs/plan-ghl-removal-1024.md`:**
- GHL goes altogether; only booking into GHL calendars stays until our own booking pages send to Google calendars
  (instructions ~w/c 10-27). Bookings may keep creating GHL contacts meanwhile. Existing contacts keep the GHL id as
  person id; new ids only once on our systems. Confirmations, reminders, booked-call sequences come into the Hub.
  Dialer: Serafim's design, agree before touching it. Cancel GHL 30 days after the last piece is off (export first).
- No duplicates during the changeover: never two live senders (Hub in log-only mode first), same ids so second
  writes are ignored, daily duplicate check.
- **10-25: a FULL GHL audit comes first** (our code/site/app/crons → GHL, then inside GHL: workflows, triggers,
  steps, tags, fields, calendars via her browser or screenshots, then match-up, then order). Don't start Stage A
  before it.
- Serafim's "IH leads already in Supabase" is half true: raw form data yes (site_form_submissions /
  meta_lead_events), but sales_lead_intake_events + installer_prospects only via app ghl-installr-lead-webhook (GHL-fired).

**10-29 (ghl-audit-1029):** audit done (`.claude/docs/ghl-audit-2026-10-29.md`). B1 (lead-ingest writes InstallrHub
lead rows) live in check mode, lead-ingest v49; Charlotte set the switch to live for **2 Nov**; daily task
`ghl-b1-daily-check`. National Eco off our GHL key (their CRM link only). Next: A list (Hub code calling GHL), then
calendars. Ask Brad whether client GHL sub-accounts sit under our agency before any cancel.

**11-01:** B1 LIVE (lead-ingest v54 writes InstallrHub lead rows + prospects; rows carry raw.fill_ad_id) and A1 LIVE (MAILING_LIST_MODE 'live', list built from our records). Serafim's B1 review owed (note in _deploy/serafim-note-b1-live-1101.sql). Agreed person id: keep GHL ids, mint `ih_...` for new people once GHL stops receiving them. Next: GHL webhook step out (~11-03), A17 bookings recorded by us, CRM door (Serafim/owner), then stop sending to GHL. Best long-term list = live view on the person id.

**11-03 (PM):** InstallrHub people never touch GHL: Hub (DNC, bounce fix, texts, list rule) and installrhub.com (people from the
Hub via site_known_person, discovery/demo CRM only, no GHL fallback, website bookers into the Hub as form
installrhub-booking). Booked-call emails live and proven. CRM Happy to join -> onboarding in Assign. Left on GHL: client
catch-up/access/onboarding calendars (Serafim's pages), the app's own GHL, Green Tide/clients, GHL Precall workflows until
after 5 Nov 15:30 (add Luke Begley 8 Dec first). Serafim note crm-ghl-one-list-1103 (sales notifications, opt-outs both
ways, CRM->Hub person changes, Google sign-in). Related: [[feedback_ghl_never_a_fallback]], [[feedback_replace_every_job_not_every_piece]].

**11-03 late:** Serafim told Charlotte the app doesn't rely on GHL, but the live sweep shows GHL still receives daily traffic
(app WhatsApp, dialler/tasks on call-centre copies of every client + Green Tide lead, ghl-sync ~2,200/day, member
triggers; n8n in live-transfer). Charlotte: Serafim decides what is leftover; we change nothing for Green Tide until he
says. Everything is in ONE note for his Claude, cross_agent_notes ref hub-handover-1103 (systems map, where leads live:
Supabase has all leads, CRM a copy of installer leads, what we need from the CRM). Charlotte prefers one note to his
Claude over docs/pages for Serafim.


**12-09 (calendars):** only two GHL calendars still take bookings: Brad catch-up 6ggFBGtzBNRH7ctKmw1l (also the onboarding form's kickoff call) and Access Call - Charlie zmZLaMrgLn9ywp9w5gdA; old Onboarding o3IPDucRtZtsioEQDiNB unused since 11-10. GHL sends those clients' confirmation/reminders; Hub booked-call sequences cover CRM discovery/demo only. Charlotte: Hub will add catch-up/access/onboarding booked-call sequences (reuse bookedCalls.js joins), but WAIT for Serafim's word on how his replacement calendar passes bookings across. Explain calendars to her simply, no build/code lists.

**DONE 17 Dec 2026 (PRs 4043 to 4046, 4049):** apart from social media (Charlotte moving it 17 Dec), the Hub no longer depends on GHL:
lead forms, emails, texts, portal survey changes, WhatsApp opt-outs, calendars. GHL itself is NOT cancelled; the old app still uses it (Serafim).
CRM demos 1 to 16 Dec match exactly. Known gaps: the CRM doesn't send installer lost reasons; homeowner "Other" only says more with a note.
No-show sequence (`missed-call`) is in the Hub switched off with old wording; approved wording comes from https://claude.ai/artifact/Djxb8mBYYthANWFQ4yRdm4.
Parked by her: lost, didn't-close, cancelled-call and shorter rebooked sequences.

**CORRECTION 21 Dec 2026:** the 17 Dec "DONE" above was wrong. The Hub's own person id (`ih` + 22, `_shared/personId.js`, 2 Nov) covered
leads and webinar people only; new client contacts (`company_members`) still got a GHL id through the `ghl-sync` triggers.
Fix: branch `fix/client-contacts-hub-id-1221` (check it merged). Still to stop, with Serafim: `member_contact_sync_enabled`
(edits to existing contacts) and the `sync-sales-appointments` cron (old app sales pages read that table).
**Why:** Charlotte had asked for the Hub id at the start and was annoyed to find a gap. **How to apply:** before saying a removal is
done, list every place that writes the thing, including database triggers and crons, not just Hub code.

**21 Dec 2026, live:** Hub ID for client contacts (#4111) and both GHL copies off (#4113, settings `member_contact_sync_enabled`,
`sales_appointments_sync_enabled` = false). Hub needs GHL for nothing but social (Charlotte doing it). Before the old app's website
closes: redirect app.installrhub.com (/leads to crew portal, /onboarding, /client-onboarding and /i to the Hub form, /admin to the CRM,
keep /email-logo.png and /email-logo-dark.png). Open: does the CRM cover marketplace pay-per-survey claims (last one 3 Dec)?
Client WhatsApps and the weekly availability check are Serafim's.
Redirects built 21 Dec: branch `feat/old-app-redirects-1221` (check merged). They do nothing until app.installrhub.com is moved to the Hub's Vercel project (marketing-agent), the last step on closing day. Marketplace claims = old marketplace, not the Hub's concern (Charlotte 21 Dec), don't raise again.

**State at the end of 21 Dec 2026:** redirects merged and live (#4114). Hub side finished apart from social. The database stays for now;
the last old code (pre 13 Dec survey changes, pay per lead sending) comes out when the database goes. Charlotte: "Every time I ask,
you're finding something else." **How to apply:** don't list the database, the old code or the marketplace again when she asks if it's done.
