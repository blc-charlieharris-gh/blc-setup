# Archive, 20 Nov to 2 Dec 2026

Moved from MEMORY.md on 16 Dec to keep the index small. The linked files are unchanged.

- [Two OpenRouter accounts (11-20)](reference_openrouter_key_location.md): main org = Vercel+Mac key; Supabase secret (media-mcp, call summaries) on a 2nd account; merge via "Hub Supabase" key at next top-up
- [IH booking tracking (11-20)](project_ih_booking_tracking_1120.md): Schedules (CAPI) = bookings; old URL conversions renamed OLD; team sends /before-your-call, never a thank-you URL; CRM Schedule now sends form lead_id (confirmed 11-22)
- [Less building, more business (11-20)](project_less_building_more_business_1120.md): time-track Claude work; Crew builds may move from Hub to skills; 1,334 Hub PRs in 30 days
- [Webinar: demo bookers get light emails (11-20)](project_webinar_demo_bookers_light_1120.md): demo_light tick, 25 Nov steps 1/11/13, copied to next webinar; never bring back webinar exit-on-booking
- [Marketplace client economics (11-21)](project_marketplace_client_economics_1121.md): £2k/10 surveys, 2 weeks, £120 max per survey; setup checks both area shares, no overlapping ad sets, 80% custom = no other
- [IH Marketing rounds 4-6 (11-23)](project_ih_marketing_round4_1123.md): lean 6-tab mock-up, rates + no-shows + sales length, ads-only funnels, TOF in DTO, wins join deals by person_id
- [GBP vs Business Manager invites (11-23)](reference_gbp_vs_business_manager_invites.md): "manage apps" invites aren't profile access; client adds access@ under People and access; client emails go in the Hub, not Gmail drafts
- [Direct booking code bug (11-23)](project_direct_booking_code_bug_1123.md): set_direct_booking cuts NM codes to 2 digits, Heatwise + Smart Energie stuck, Serafim told; picker re-save records a sale
- [Portal form hidden from members (11-24)](reference_portal_form_hidden_from_members.md): Get set up shows to owner/admins/invite email only; Smart Energie Hiral was a member
- [CRM orders; Hub Live decides booking (11-24)](project_crm_orders_live_gates_booking_1124.md): orders only from the CRM win (Growth package = 10); Live/Paused hide clients via went_live_at/paused_at triggers, never toggle direct_booking
- [Heatrite not a close (11-25)](project_heatrite_not_a_close_1125.md): paid £500 then backed out; video funnel = 2 clients £15k, 2.98x best weeks, 1.35x whole run
- [Heatrite is not a win (11-25)](project_heatrite_not_a_win_1125.md): paid £500 then backed out; TOF/MOF best period = 2 clients £15k 2.98x, whole run 1.35x
- [Webinar deck: Brad's numbers skip hidden slides (11-24)](reference_webinar_deck_brad_layout.md): map via deck_layout_get + sid hash; local index.html shows the wrong deck's layout; sid changes with slide text
- [IH new lead rule (11-25)](project_ih_new_lead_rule_1125.md): new = no earlier record of person or same-company colleague; else booking + original source; step 1 of accuracy checks
- [Meta ad comments: read, not hide (11-26)](reference_meta_ad_comments_read_not_hide.md): IG via Page token, hide refused #10, no API block, FB in Business Suite; _paginate page-1 bug fixed
- [Infused Solar two domains (11-26)](project_infused_solar_domains_1126.md): new site on infusedsolarenergy.co.uk, infusedsolar.co.uk redirects + holds info@ mailbox; check Hub end_domain before any client DNS email
- [CRM to Hub gaps (11-26)](project_crm_to_hub_gaps_1126.md): paid yes, amounts never, names/purchases no; CRM won stage = "closed" (churned Ezeco until crm-events v19)
- [Ideal4Finance Hub gaps (11-27)](project_ideal4finance_hub_gaps_1127.md): Infused is an Ideal4Finance IAR; broker example now sets the maths (#3739); no example = strict APR maths
- [Add a task leaves board in Done (11-27)](reference_add_a_task_leaves_board_done_1127.md): finished website reopened but Manage Clients reads notes.website; SQL sets it
- [IH has no Instagram account (11-27)](project_ih_no_instagram_account_1127.md): IG id in scripts is the Page-backed ad identity; no IG audiences or IG to-dos
- [Client texts UK hours + internal note tick (11-27)](project_client_texts_uk_hours_internal_note_1127.md): Erin on Japan time, every SMS path checks UK hours server-side; Internal, from us = builds only, sales manual
- [Everflow wrong area (11-27)](project_everflow_wrong_area_1127.md): form saved LN5 base as NE, ran 3 days in Newcastle; switched to LN; nothing checks areas vs address
- [Hub launches copy Advantage audience (11-28)](reference_hub_launch_copies_advantage_audience.md): Parameters reference ad sets had AA on, every fresh launch inherited it; both refs fixed 28 Nov; age_range needs AA on; 1 write per 30s
- [Claude Hub connector + Crew skills (11-28)](project_claude_hub_connector_1128.md): all client doing in Claude; feat/claude-hub-connector tools, crew-skills 0.5.0, WhatsApp ask, steps in DAILY-ISSUES-1128
- [Crew pulled from Hub once proven (11-29)](project_crew_pullout_from_hub_1129.md): staff-side Crew to Claude incl. Read their page/Write the plan; portal, Library, ads stay; nothing out until end-to-end proven and Hub/Claude/portal match; gaps in _deploy/hub-crew-pullout-audit-1129.md
- [Plain day-skill names on this Mac (11-30)](reference_plain_day_skill_names_1130.md): plugin skills always /crew:...; ~/.claude/skills symlinks to the marketplace clone give /session-start etc.; Gmail = charlieharris@ + access@
- [CRM cash paid still pending (11-30)](project_crm_cash_paid_pending_1130.md): hub_crm_money empty, she's asked Serafim; build cash/CAC/ROAS reporting once rows arrive
- [IH trust page + live dashboard (11-30)](project_ih_trust_page_dashboard_1130.md): "Inside InstallrHub" password page at installrhub.com/inside, premium + branded, preset-card safeguards in a Hub back-end, monthly review is her own task; Hub work OK for IH; 1 Dec: Sales kit Trust links tab, per-person crew links, their link skips the password
- [Meta sectors from districts (11-30)](reference_meta_sectors_from_districts.md): UK zips = sectors only, build via adgeolocationmeta; bulk lists are unreadable clusters; area changes show in edge_logs
- [Videos to Hub Library: call upload_file directly (12-01)](reference_hub_upload_big_files_direct.md): script posts to media-mcp URL, ~12MB edge limit, shrink to ~10MB
- [CRM top-ups don't reach the Hub (12-01)](project_crm_topups_dont_reach_hub_1201.md): no deal_won for top-ups; Serafim asked; SQL order meanwhile; two Hub fixes after
- [Card added, ads keep payment error (12-01)](reference_meta_card_added_ads_keep_payment_error.md): check each ad's issues_info, not just the account; off/on clears 1487220
- [Hydra 8 plan, run 2 Dec on her yes (12-01)](project_hydra8_plan_1201.md): pause H6, H5 £80, H8 £50 x 21 days, total £330; hydra8_1201.py golive
- [Package surveys = £200; RSS left at 8 (12-02)](project_package_surveys_valued_200_1202.md): unknown survey price counts £200 each in profit; RSS 20 bought, Brad's 8 stays
- [Strategy-call landing page (12-02)](project_strategy_call_landing_1202.md): live; ?h= keys per ad, own form + Lead on form fill, case studies, Brad's video until a VSL
- [Build task comes back; pause card per fill-up (12-02)](reference_hub_build_task_comes_back_1202.md): job in build + builder remakes a deleted task, move the job; pause/Live cards now carry the fill-up round (#3820)
