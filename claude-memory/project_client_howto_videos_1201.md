---
name: project-client-howto-videos-1201
description: Client how-to videos (welcome, Facebook/Google access, payment card) live in the portal Help tab via helpVideos(); new ones get made as needed, built from the real portal
metadata:
  type: project
---

1 Dec 2026: every client how-to video goes in the portal Help tab (src/lib/accessVideos.js helpVideos, filtered by what they bought). Welcome video also on crew.installrhub.com/welcome (public) and the onboarding builder's Copy link. Charlotte: make further videos (Facebook/Google problem cases, now only staff click-throughs in Admin > Access guides) only as needed, then add each to Help.

**Why:** she wants one place clients find every how-to.
**How to apply:** sources and recorder in BLC/access-videos-src (welcome/work/rec.mjs drives the local portal with ?crew=1 and a local-only rec page; facebook-payment uses HTML copies of live Meta). Voice: ElevenLabs v4 "James - Professional British Male" (lUTamkMw7gOzZbFIwmq4), say "Installer Hub". Copy Meta screens from live first; check every step against her real route (hover menu, Payment methods second box). Sign-in = the email we have on file. Access help in the form = "I need a hand" (sorted on the onboarding call; sales book access calls). Add the new entry to helpVideos and a test.
