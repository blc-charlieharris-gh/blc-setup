# Charlotte's setup

Only for sessions running on Charlotte's Mac. Anyone else: ask where each of these lives on your
machine. No keys or secrets are stored here, only where they live. Paths are under `~/code/BLC`
unless shown otherwise. Checked 23 Nov 2026.

## Facts and voices
- Signed-off ad facts: `FACTS.md` in this skill folder (moved here 23 Nov from
  `videos-for-charlotte/ih-ads-1116/`, which is deleted; ask Charlotte before adding to it). Re-check
  client numbers live before use: on 23 Nov LJP's close rate had fallen to 38% (5 of 13 decided),
  so "56%" is out; GasWorx close rate stays out (they rarely mark losses). Some lines there are older than later sign-offs: NIBE may now be named
  (19 Nov), and "our best installers close at over 56%" (19 Nov) replaces older wording.
- Voices: `videos-for-charlotte/VOICES.md` (the master copy of `references/voices.md`); samples in
  `videos-for-charlotte/voices-for-hub/`.

## Builds
- Build folders on disk were deleted 23 Nov once their ads were in the Hub. Working code lives in
  `examples/`: the 19 Nov builds, and `examples/ih-creatives-1121/` (approved 23 Nov round 6:
  `vbuild.py` with fit-over-blur B-roll, a FILL pool so long lines run on into a new shot, and the
  orphan check on every rendered frame; `build_v6.py` builds videos 1, 11, 13, 23, 26). Copy it to a
  new folder and change the paths at the top (they point at deleted folders and Hub ids).
- Music (all approved, no vocals) in `music/`: `tech-cut-approved.mp3` (passed her ear 14 Nov) and
  the five round 6 beds (`hype-bed-video1`, `indie-pop-video13`, `news-bed-video23`,
  `warm-bed-video26`, `impact-bed-reel11`).
- `footage/installer-grid.mp4`: four installers talking in one view, used for "trusted by 150+".
- Whisper model: `~/.cache/whisper/ggml-large-v3-turbo-q5_0.bin` (`whisper-cli` from Homebrew).
  This Mac's ffmpeg has no drawtext or subtitles filter.

## Footage
- Local footage folders were cleared on 17 Nov: everything lives in the Hub (B-roll, Client
  footage, Sales kit > Reviews, Creative Testing > Voices, creative library). Download before a build
  with the media connector's find_footage / get_footage (SKILL.md Step 3).
- Source recordings: in the Hub. `youtubevideos/` now only holds the Warm Homes Loan Webinar 2 VSL.
- The "presenter-*" and "still-ai-founder" B-roll is an AI man, not Brad.

## Review pages
- HTML in `docs/mockups`, served by the "mockups" preview (port 8794, `docs/tools/range_server.py`,
  which supports scrubbing). She can't see inline widgets.

## Meta
- Upload scripts to copy: `meta-access/upload_webinar_25nov_*.py` (shared copy as
  `asset_feed_spec`, URL tags, PAUSED). Log with `meta-access/hub_note.py`.
- Meta token: `meta-access/.env`. OpenRouter key: `~/code/BLC/.env.local` (strip quotes and `\n`).
  Use the InstallrHub media connector for anything it can make, so spend is logged.
