---
name: project-claude-hub-connector-1128
description: "28 Nov: all client doing moves into Claude; Hub connector (media-mcp) gained client/day/job/message/ad tools; crew-skills 0.5.0 has every Crew build skill plus Erin's prime-project and handoff"
metadata:
  node_type: memory
  type: project
  originSessionId: a1730745-02cf-4369-bd04-064aaedba7ed
  modified: 2026-11-28T09:30:06.318Z
---

Charlotte 28 Nov: "the hub needs to be where we manage our tasks and clients and updates, but all the work is done within Claude". No-Hub-building rule lifted for this; she merges and pastes once at the end of the day.

- **Connector (branch feat/claude-hub-connector, one PR incl. task tools):** find/add/update_task, client_brief, my_day, set_priorities (ultra admin), save_handoff, ad_report (Everflow checks), get_job, save_work, send_for_approval, publish_work (logo/google/social, check id = hash), draft_message/send_message/cancel_message (not paid refused, texts outside UK hours queued in hub_client_messages, pg_cron send_queued), ad_change (meta-change act_as, Make changes on Meta only). Tables hub_day_notes + hub_client_messages (SQL 20261128100000). Steps: _deploy/DAILY-ISSUES-1128.md.
- **Websites** stay Upload zip + Publish on the job (publish needs user session + audit). Hub buttons still: logo trace, brand pack, Read their page, Write the plan, Put live on Facebook.
- **Email sender** from Claude defaults brad@installrhub.com; secrets CLIENT_EMAIL_FROM / CLIENT_EMAIL_REPLY_TO to match Email client.
- **WhatsApp:** built but off until the CRM gives a send door (secret WHATSAPP_DOOR_URL) and message events; the 5-point Serafim ask is in DAILY-ISSUES-1128.
- **crew-skills** now live in the Marketing Hub repo at crew-skills/ (#3753, 29 Nov; install: /plugin marketplace add serafimparente-blc/marketing-agent then /plugin install crew@blc-crew; ~/code/BLC/crew-skills is the old copy, edit the Hub one): crew-website/logo/social/google, client-ads, prime-project (access@ inbox, Charlie says, chasers 2 working days, no planned day), handoff (Hub and Manage Clients right, messages by UK hours, close sessions, save_handoff).
- Plan doc: https://claude.ai/artifact/JzTSH8wSNisrthRrRxsq42 tab "Erin works from Claude".

- **LIVE 29 Nov:** SQL run, #3751 + #3752 merged, media-mcp (re-pasted after #3752) and meta-change v60 pasted; live-tested my_day, client_brief, find_tasks, add_task refusal, ad_report Everflow, drafts (nothing sent). Not yet tried for real: send_message, ad_change, publish_work, send_for_approval, save_work, the 8am queue. Test helper: scratchpad hub.py reads the connector URL from ~/.claude.json (key in URL, never print it).

- **Direction 29 Nov (clean-up session):** Crew is what leaves the Hub. Read their page and Write the plan move to Claude too; Erin says "do X's website". Hub Website builds becomes a list (preview, stage, what's left). Creative Library, ad performance and Hub Meta changes stay. Nothing removed until Claude is proven on Erin's and Charlotte's real sessions. Next gaps: telesales/surveys in client_brief, launching tests, websites fully in Claude.

- **30 Nov, all live (#3751-#3761):** session notes, Actions board in my_day, client_performance (shared _shared/hubPerformance.js), publish_work with the Hub's own checks (lib/publishBlock.js), launch_ads + new_campaign (_shared/launchRules.js), meta-change act_as incl. continue. Rule (Charlotte 11-29): only approvals (Charlie's, client's) and not paid are hard stops; every other check is a warning pushed through with override_reason logged on History; session-end ASKS about tasks/job/client, never automates; show Hub pages in the browser pane for any view. Not yet in Claude: websites Upload zip/Publish, finance-tagged launches. Erin: erin815 not on marketing-agent (Serafim to add). Test helper: scratchpad hub.py (connector URL from ~/.claude.json).

- **30 Nov, Erin release live (#3766):** websites (upload_site, publish_work website, save_site_research, site_research_brief), launch overlays (logo, badges, finance drawn on Erin's Mac via crew-skills/scripts render-overlays.py + overlay-assets.swift, needs ffmpeg + Xcode CLT), client updates whole page (client_update, sort_client_update, client_media, add_client_footage, client_details, client_contacts, client_finance, change_package, log_client_email, sales_outcome; SQL hub_*_as wrappers + hub_set_actor; apply-company-packages and generate-invite-token accept service key + x-hub-actor), Crew saves (save_job_details, save_posts, job_questions, save_work marks/removal, logo_kit_inputs, save_logo_files, job param on messages clears Not emailed yet). Still not from Claude: booking/deleting Facebook posts, reading a Google profile, premium cut-out. New write tools not yet run on real data. Elect finance has no loan length (blocks figure ads in Hub too).

**Why:** Hub building was the time sink (see [[project-less-building-more-business-1120]]); the Hub keeps the record, Claude does the work.
**How to apply:** after her paste, live-test the tools (list in DAILY-ISSUES-1128); new client work tools go on this connector, never raw DB writes. Related: [[project-no-hub-building-1126]], [[feedback-live-hosted-site-updates-on-new-vercel-link]].
