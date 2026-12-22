---
name: project-ih-social-posting-off-ghl-1211
description: "11 Dec: IH social posting (Brad LinkedIn, IH LinkedIn page, IH Facebook, YouTube Shorts) moves from GHL to a Hub Social media page; access checked: no LinkedIn app, YouTube API off"
metadata:
  node_type: memory
  type: project
  originSessionId: bd285896-469d-40f1-b68a-7f2741282612
  modified: 2026-12-11T14:35:56.105Z
---

Charlotte 11 Dec 2026: GHL posts to Brad's LinkedIn, the IH LinkedIn page, the IH Facebook page and YouTube Shorts. All of it moves into the Hub (InstallrHub section > Social media). Cherry writes and schedules, Charlotte approves, edits or sends back with a note; a passed time moves to the next free slot. Facebook + IH LinkedIn usually get the same post; Brad has his own schedule. May be offered to clients later, IH only for now.

Access checked 11 Dec:
- LinkedIn: Charlie Harris's LinkedIn has NO developer apps. Brad's account not checked.
- Google Cloud (charlieharris@installrhub.com): Hub project `installrhub-hub-client-media` (OAuth web client "Hub", audience Internal) and `installrhub-reports`; YouTube Data API is NOT enabled in either. No YouTube upload audit done.
- Facebook already works through api/crew-post.js (page 616455654886195, native scheduling).

GHL Social Planner (checked 11 Dec) lives in the **BLC Promotions** sub-account (location RohNtOnTmMkFzmzhqWBw), NOT the InstallrHub one (empty). 7 accounts: Facebook BLC Promotions, Green Tide Energy, InstallrHub; LinkedIn Brad Clark (profile), InstallrHub (Formerly BLC) page, Renewables Lead Generation Mastery page; YouTube channel "BLC Promotions". 521 posts in all, 24 from 11 Dec (scheduled to 21 Dec, In Review to 27 Dec), 2 to 4 a day. GHL goes Mon 14 Dec or soon after; she accepts a gap in posts. **Only 4 accounts move (Charlotte 11 Dec):** Facebook InstallrHub (616455654886195), LinkedIn Brad Clark, LinkedIn InstallrHub (Formerly BLC) page (the big one, 104499732; GHL was wrongly on 112585018), YouTube BLC Promotions (UC_S7YnJQdKGSRq3uhsIuS7Q). The other 3 aren't ours to move. Queued posts saved 11 Dec to BLC/ih-social-ghl-export-1211 (posts.md + media, 22 posts 14-27 Dec, none for Brad).

**Two IH LinkedIn pages (11 Dec):** 104499732 linkedin.com/company/installrhub "InstallrHub (Formerly BLC)", ~859 followers (old BLC page renamed); 112585018 linkedin.com/company/installrhub-2 "InstallrHub", ~45 followers. GHL's account LABELLED "InstallrHub (Formerly BLC)" actually posts to 112585018 (the small new page). Charlie admins both. **Charlotte 11 Dec: the BIG page 104499732 is the one we want**; the small page was wrong.
**YouTube (11 Dec):** YouTube Data API v3 ENABLED in installrhub-hub-client-media. Channel UC_S7YnJQdKGSRq3uhsIuS7Q is now "InstallrHub" @installrhub; charlieharris@installrhub.com is a manager. YouTube's audit form (support.google.com/youtube/contact/yt_api_form) needs a working upload script or an end-to-end screencast to a live video, so it can only be sent after the Hub upload works; until it passes, API uploads stay private.

**LinkedIn app (11 Dec):** "InstallrHub Hub" app id 266859499, client id 781ocvwbprcrkg, made from Charlie's LinkedIn, verified with the big page 104499732. Community Management API (Development tier) requested 11 Dec as InstallrHub Ltd (co 15178624, High Trees, Westerham Road, Oxted RH8 0EE), Direct Advertiser, page management + analytics + profile management (covers Brad's posts). It must be the app's only product. Review by email to charlieharris@installrhub.com, Microsoft Vetting Services may email first.

**Status 22 Dec 2026:** LinkedIn GRANTED: Community Management API, Development tier, shows under Added products on app 266859499, with w_organization_social and w_member_social (no email found, check the developer page itself). Limits 500 calls/day per app, 100 per member; 12 months to upgrade to Standard (needs a screencast). Sign-ins last 60 days. No redirect URL on the app yet and no LinkedIn posting code in the Hub. YouTube form NOT sent: needs the test-upload recording (BLC/youtube-approval/recording-steps.md) and Brad's OK on the contact email and statements. Facebook posting from the Hub is live. Hub task 8925f51f.

**LinkedIn DONE 22 Dec 2026 (later that day, replaces the LinkedIn lines above):** Hub posts to our page and Brad's profile (PR 4152), both connected until 20 Feb 2027. First posts: page 22 Dec 5pm, Brad's 23 Dec 9am (Brad approves); check both posts and first comments went on. Only YouTube is left on GHL removal (Charlotte 22 Dec).
**YouTube form SENT 22 Dec 2026** (confirmation page only, no reference number). Contact is bradclark@installrhub.com, NOT access@ (Charlotte's correction); the reply should go to Brad. Answers, files and Loom links: BLC/youtube-approval; keep the Looms public until Google answers. Homepage footer got YouTube/Facebook/LinkedIn icons because the form wants YouTube branding on the homepage screenshot (site PR 338): don't remove them. On approval: set YOUTUBE_APPROVED true in src/lib/ihSocial.js. Any new YouTube use (editing titles, thumbnails) must be approved by Google first.
**Brad's approval notice (22 Dec, PRs 4158, 4159):** posts for Brad's LinkedIn put ONE item on Today in the CRM, "You have LinkedIn posts to approve"; no new one while any post still waits, once a day at most. The CRM never tells the Hub about tick-offs (Claude can look in CRM explore, ai_tasks). Both first posts moved to 23 Dec 9am.
**Brad's posts are never the page's words copied:** same video is fine, words rewritten in Brad's style (first person we/our, a client's story with real detail, short lines, often no full stop at a line's end, no hashtags, "link in the comments"). Read Brad's latest LinkedIn posts first.

**Why:** GHL is being removed ([[project_ghl_removal_hub]]); Hub building allowed for this because she asked.
**How to apply:** keep GHL posting to each account until the Hub has posted there for real, then switch that account. Reuse the Crew social engine (crewContentPlan shiftDraftsFrom, approval lock). Open questions to her: posting slots, GHL Social Planner screenshot, who admins the IH LinkedIn page.
