# Client how-to videos: build scripts

The finished videos live in the Hub (marketing-agent `public/videos/`, listed in `src/lib/accessVideos.js` helpVideos, shown in the portal Help tab).
This folder keeps the scripts used to make them, so new ones can be made the same way. Voice files, renders and working frames are not kept: re-make them.

- `welcome/`: `rec.mjs` records the local portal (run the Hub locally, open with `?crew=1`), `shoot_caps.mjs` and `card.html` make the captions and end card, `edit.py` cuts it together with the voice.
- `facebook-full-access/` (8 Dec): partial to full access. `access.html` is an HTML copy of the live Meta screens (People, the row's three dots, the permissions box), `anim.mjs` animates it, `shoot_caps.mjs` makes the captions, cards and bokeh background, `build.sh` renders all of it, `edit.py` cuts it with a ducked music bed. Needs puppeteer-core (`npm i puppeteer-core`).
- `facebook-finance-verify/` (15 Dec): get verified for finance ads. `verify.html` copies the live Meta screens, `portal.mjs` takes the real portal Finance page, `build.sh` runs it all. The steps after the FCA number are words only (not seen live yet).
- `facebook-payment/`: `pay.html` is an HTML copy of the live Meta payment screens, `anim.mjs` animates it, `script.json` holds the lines, `edit.py` cuts it.

Voice: ElevenLabs v4 "James - Professional British Male" (lUTamkMw7gOzZbFIwmq4). Say "Installer Hub".
Before recording, copy the Meta screens from live and check every step against the real route.
After making one, it goes in BOTH places (Charlotte 12-08), and isn't done until it's in both:
1. The portal Help tab: add it to helpVideos with a test, and to `public/videos/` with a poster; merged.
2. Loom: upload it (Charlotte drags the file into Loom's Upload a video box), title it like the others ("Facebook - ..."), check the title again after Loom's processing (its AI renames uploads), and add the link to `BLC/help-videos/loom-links.md`.

To send a client a how-to: their Loom link, or point them to Help in their portal. Not the mp4 file (the WhatsApp chat tool refuses it).
