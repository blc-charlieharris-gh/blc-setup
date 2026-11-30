# Archive, 14-19 Nov 2026

Moved from MEMORY.md on 26 Nov to keep the index small. The linked files are unchanged.

- [Run eslint AND vite build before push (10-26, 11-05, 11-06, 11-18)](feedback_run_eslint_not_just_vite_build.md): Vercel build = eslint . && vite build, even for text edits; #2525 sparse array, #3255 + #3289 quotes; #3598 deleted file still imported (only vite build catches it); check exit codes
- [Ad copy via GPT, not me (11-14)](feedback_ad_copy_via_gpt.md): she asked for GPT; tighten the brief and rerun, never hand-rewrite
- [Text-heavy statics: HTML, not AI image (11-14)](feedback_text_ads_html_not_ai_image.md): AI lettering drifts; HTML + Playwright 1080x1350, room at bottom
- [Hub media connector (11-14)](project_media_connector_1114.md): media-mcp live: ElevenLabs voice (v4 for accents) + OpenRouter video/pictures, ask-first model pick; Higgsfield live 11-15 (needs a picture, ~14 min, plan cancelling); hub-admin-users needs the .mjs bundler; 11-16 v9 prices by size, OR Seedance final (HF ~15% dearer)
- [IH case study numbers (11-14)](project_ih_case_study_numbers_1114.md): GasWorx 74/£58.8k/4.3x, LJP 53/£67.2k/5.5x grants added back, named; 2,000+ surveys this year; 150+ installers
- [IH video ads: house style + calm VO + ducked music (11-15)](feedback_ih_video_ads_house_style_audio.md): copy her InstallrHub 46/47 look; shouty VO + loud piano bed = 'too loud'; duck music under every line
- [Brad/webinar ad re-cuts (11-15)](project_ih_brad_recuts_1115.md): 9-10s end card causes the 75% cliff, Growth Session CTA, re-cut scripts in youtubevideos/_work, snap cuts + re-transcribe
- [IH shared ad copy (11-16)](project_ih_shared_copy_1116.md): one set = main `installrhub` copy on every IH ad; old per-ad sets deleted
- [Hydra live 17 Nov (11-16, 11-17)](project_ih_only_hydra_1116.md): only Hydra runs; 3 ad sets x 29 ads, £300/day, ids in hydra_ids.json; duplicate ad sets in Ads Manager, not API
- [Hand ticks go where the job waits (11-16)](feedback_hand_ticks_where_job_waits.md): access buttons on the waiting job (#3539); paused = only the campaign pauses, builds keep status (#3529)
- [Demo is the only call booked (11-17)](project_demo_only_call_1117.md): all links to /book-demo, discovery manual only, say 30 block 45, 20 demos/week, book-a-demo redirect trap
- [Access guides: copy live Meta/Google (11-17)](reference_meta_mockups_check_live_meta.md) — Clients > Mock-ups; pane signed in, new-device wait + passkey, Settings > Business settings, read-only, blur + click tests
- [Access-call booking links (11-17)](reference_access_call_booking_links.md): portal #book-access (sign-in), installrhub.com/access-call forwards; GHL widget zmZL… = no-login, untracked
- [Conditional lead forms hide thank-you in API (11-17)](reference_meta_form_conditional_thank_you_hidden.md): DTO-V5 end screen invisible to Graph; absent = unknown, not none
- [Discriminatory practices = prefill form (11-17)](project_meta_prefill_form_rejections_1117.md): LMG ads mislabelled as housing; Meta's human review reversed them on the normal form; request review, never delete rejected ads or change forms first
- [A change left is never Done (11-17)](feedback_change_left_never_done.md): board, Crew work, moves, handover email read the job page's count; Jones and Baker sat in Done with 1 change
- [Low disk = Chrome site storage (11-18)](reference_disk_space_chrome_site_storage.md): MEGA held 26GB in Chrome Profile 2 File System; settings page understates it; npm caches 5.8GB
- [SQL editor RLS warning is false on CTE inserts (11-18)](reference_sql_editor_rls_false_warning.md) — check relrowsecurity, run without enabling
- [Hub warnings explain, Claude doesn't fix (11-18)](feedback_hub_explains_problems_not_claude_fixes.md): unclear Hub box = rewrite its wording (what, why, To fix), show it first; don't fix her data unasked
- [Webinar ads rules (11-18, 11-20)](feedback_webinar_ads_rules_1118.md): end on sign-up, WHL + surge FOMO; 11-20: one always-on ad set not 3 angles, ignore LPV (cookie-gated pixel), count sign-ups in the Hub
- [Check sends before saying nothing sent (11-18)](feedback_check_sends_before_saying_nothing_sent.md): read nurture_sends + sequence active live; check raw.via before blaming GHL
- [Handoff: no tables, just tidy (11-18, 11-23)](feedback_handoff_no_tables_just_tidy.md): skip the step 0 table; EVERY session deletes its own leftovers at handoff (grep other builds first), says what went and what stayed
- [Webinar email copy: clickbait, one angle each (11-18)](feedback_webinar_email_copy_1118.md): hard-sell not education, 2 alt subjects, rotate angles to test sign-ups; keep {{first_name}} braces in GPT briefs
- [25 Nov webinar emails: approval then load (11-18)](project_webinar_25nov_emails_load_1118.md): artifact Y3W6Fp..., LOADED 19 Nov, all 43 verified; link+goal fix SQL docs/webinar-25nov-link-fixes.sql, links checked end to end
- [Elect finance: WHL 4.6% via Phoenix (11-18)](project_elect_finance_whl_1118.md): not 4.9%; IAR wording template; brand Elect Building and Maintenance; £4,500 = £46.65/mo over 10y; term unconfirmed
- [Payment hold waits on CRM amounts (11-19)](project_payment_hold_waiting_on_crm_amounts_1119.md): mock-up approved (super admin Sales approved send, no contact till paid); build only once hub_crm_money has live rows
- [Meta reviews paused ads (11-19)](feedback_meta_reviews_paused_ads.md): never say off ads skip review; PAUSED effective_status hides it
