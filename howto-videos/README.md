# Client how-to videos: build scripts

The finished videos live in the Hub (marketing-agent `public/videos/`, listed in `src/lib/accessVideos.js` helpVideos, shown in the portal Help tab).
This folder keeps the scripts used to make them, so new ones can be made the same way. Voice files, renders and working frames are not kept: re-make them.

- `welcome/`: `rec.mjs` records the local portal (run the Hub locally, open with `?crew=1`), `shoot_caps.mjs` and `card.html` make the captions and end card, `edit.py` cuts it together with the voice.
- `facebook-payment/`: `pay.html` is an HTML copy of the live Meta payment screens, `anim.mjs` animates it, `script.json` holds the lines, `edit.py` cuts it.

Voice: ElevenLabs v4 "James - Professional British Male" (lUTamkMw7gOzZbFIwmq4). Say "Installer Hub".
Before recording, copy the Meta screens from live and check every step against the real route.
After making one: add it to helpVideos with a test, and to `public/videos/` with a poster.
