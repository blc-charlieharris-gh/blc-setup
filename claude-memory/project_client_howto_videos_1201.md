---
name: project-client-howto-videos-1201
description: Client how-to videos (welcome, Facebook/Google access, payment card) live in the portal Help tab via helpVideos(); new ones get made as needed, built from the real portal
metadata:
  type: project
---

1 Dec 2026: every client how-to video goes in the portal Help tab (src/lib/accessVideos.js helpVideos, filtered by what they bought). Welcome video also on crew.installrhub.com/welcome (public) and the onboarding builder's Copy link. Charlotte: make further videos (Facebook/Google problem cases, now only staff click-throughs in Admin > Access guides) only as needed, then add each to Help.

**Sending one (Charlotte 12-08):** when a client needs a how-to, send its Loom link (list in BLC/help-videos/loom-links.md) or point them to Help in their portal. Not the mp4 file: her WhatsApp chat tool refuses even 3MB.
**Every new or remade help video goes in BOTH places (12-08):** the portal Help tab (helpVideos + public/videos + test, merged) AND Loom (she drags the file in, then rename to "Facebook - ..." style, re-check title after processing, add to loom-links.md). Not done until both. See [[reference-help-videos-on-loom]].

**Why:** she wants one place clients find every how-to.
**How to apply:** build scripts in git at blc-setup/howto-videos (8 Dec; BLC/access-videos-src binned, media not kept; welcome/rec.mjs drives the local portal with ?crew=1 and a local-only rec page; facebook-payment uses HTML copies of live Meta). Voice: ElevenLabs v4 "James - Professional British Male" (lUTamkMw7gOzZbFIwmq4), say "Installer Hub". Copy Meta screens from live first; check every step against her real route (hover menu, Payment methods second box). Sign-in = the email we have on file. Access help in the form = "I need a hand" (sorted on the onboarding call; sales book access calls). Add the new entry to helpVideos and a test.

**Before she uploads (12-15):** compare the picture and sound lengths with ffprobe (stream durations, not the file's). Two videos (full access, finance check) went live with the picture ending 4s early: `trim=start=4` in edit.py without resetting the timestamps. Fixed in both scripts, but she had to upload twice. Loom renames every upload once it finishes processing (2 to 3 minutes), so check the title after that, not straight away.
**Finance check (12-15):** clients prove their FCA entry to Meta only after Meta rejects a finance ad. Hub: companies.criteria.financeMeta (lib/metaFinanceCheck), #3974. The screens after the FCA number haven't been seen: ask the first client through for screenshots.
