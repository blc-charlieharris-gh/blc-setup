---
name: ih-winning-ads
description: Make new InstallrHub (IH) ads from what is already winning. Pulls the Hub's real results (demos booked, cost per lead, hook rate) for every Library design, works out why the winners won, turns that into new concepts, gathers our own footage from the Hub (B-roll, Client footage, Sales kit reviews, the Creative library) and builds them with the media connector (ElevenLabs voices, OpenRouter / Higgsfield video and pictures, GPT copy). Use when someone says "make more like our winners", "what's working, do more of it", "new IH concepts", "iterate on the best ads", "use the footage we have" or "next round of IH creatives".
---

# InstallrHub ads from winners

The loop: **results -> why it won -> concepts -> our footage -> build -> sign-off -> paused upload
-> save fresh B-roll**.
This skill does the first four and hands the build to the `ih-video-ads` skill (videos) or the
`ih-static-ads` skill (statics). For hooks, angles, testing and when to switch ads off, follow the
`ih-meta-ads-strategy` skill. If the person gives a rule that contradicts this file, their words win:
suggest updating this file.

Plain UK English, **no em dashes** anywhere (scripts, captions, copy, notes, tables).

**What's in this folder**
- `SKILL.md`: the steps (this file).
- `winners.sql`: the tested results query (read only).

**Tools this needs**
- Supabase MCP `execute_sql` (read only) for results. Never write to the database.
- The **InstallrHub media connector** (`installrhub-media`): `find_footage`, `get_footage`
  (Hub footage, free, read only), `save_broll` (fresh B-roll into the Hub), `compare_models`, `list_voices`, `make_voice`, `make_video`,
  `make_image`, `make_copy`, `job_status`, `upload_file`. Every job is logged and capped in the
  Hub. Don't call OpenRouter, ElevenLabs or Higgsfield directly. If it isn't connected, the
  person makes their link in Hub Settings > Connect Claude, then reconnects.

---

## Step 1. Pull the winners

Run `winners.sql` with `execute_sql`. Settings at the top: `window_days` (90), `role` ('all'),
`min_spend` (£50). Run it twice: `role 'all'` to rank by demos, then the role the new ads are
for ('main' demo leads, 'magnet' webinar, 'supporting' TOF/MOF) to compare cost per lead like for
like.

How to read it:
- **Demos booked is the number that matters.** Cost per lead is a signal, not the goal (cheap
  webinar sign-ups make CPL look great). Cost per demo next.
- **Leads** = Meta conversions (what Ads Manager shows). **Demos** = people whose sign-up came
  from that ad and who booked a demo in the CRM, wherever they first came in. A webinar ad can be
  a demo winner.
- **hook %** = 3-second views / impressions (videos only). Over 20% is good for us. **CTR** for
  statics and TOF.
- **cpl_last_14d** much worse than the 90-day CPL = fatigue: make fresh versions of it now.
- Small numbers lie: 1 demo is not a winner. Use the winner rule in `ih-meta-ads-strategy`
  section 3 (the one rule for every IH ad). Say how sure you are, once.
- Identity is the **Library design** (InstallrHub 21, 79...), never the Meta ad name. "(not in the
  Library)" rows: report the spend, don't judge them by name.
- Results end yesterday (UK day), never today.

Show the person a short table: design, format, spend, leads, CPL, demos, cost per demo, hook or
CTR, fatigue. Pick **3 to 5 winners** with them before going on.

## Step 2. Work out why each winner won

For each winner:
1. Get the ad itself: `get_footage {ids: ["<asset_id>"], slot: "portrait"}` and download it.
   Videos: transcribe (`ih-video-ads` `vidkit.py`) and pull 4 frames. Statics: look at it.
2. Read its hook and copy from `creative_assets` (`hook`, `copy`, `notes`).
3. Write one line each: **hook** (first 3 seconds / headline), **angle** (pain or promise),
   **proof** (whose result, which number), **format** (talking head, screen demo, testimonial,
   text static, meme), **CTA** (demo, webinar seat).
4. Compare with the losers on the same role: what do the winners share that the losers don't?
   That shared thing is what the new ads keep.

## Step 3. Concepts

Plan as a table first and show it before spending anything:

| # | Based on | Keep (the winning thing) | Change (one thing) | Format | Footage (Hub ids) | New shots needed | Claims to check |

- Each concept keeps the winner's angle and changes **one** thing: the hook, the opening visual,
  the proof (another client's result), the format (static -> video, screen -> testimonial), or the
  voice. One change per concept so the test teaches us something.
- 2 or 3 concepts per winner, plus 1 or 2 that cross two winners (one's hook, another's proof).
- Copy, hooks and scripts come from GPT via `make_copy` (compare_models first). Brief it with the
  winner's hook, angle and proof, the facts the person signed off and the claims rules. Don't
  hand-write copy; tighten the brief and run again.
- Facts and numbers only from the team's signed-off facts or live Hub data. Rules:
  `ih-video-ads/references/claims.md`. Never guess one.
- Every installer ad ends on **"Book your free strategy call"** (Charlotte 22 Nov, replaced "Book a 30-minute demo"); webinar ads end on the sign-up.

Wait for the person to pick concepts before Step 4.

## Step 4. Gather our footage (Hub first)

Use what we already have before making anything:
- `find_footage` areas: `broll` (product shots of the Hub, survey diary, booking software, our ads),
  `client_footage` (installer clips, interviews, Brad's clips), `reviews` (Sales kit testimonial
  videos and screenshots), `library` (our past ads, by slot).
- Search by the words said (`search: "best leads"`), company (`company: "GasWorx"`) or type
  (`kind: "interview"`). Reviews hold their transcript, so search what the person says.
- `get_footage` with the ids, download at once (links last 1 hour) into the build folder. Write
  an `index.md` (file, id, title, length) beside them.
- Permissions: client footage in an IH ad needs `ok_for_installrhub_ads`; a review in a public ad
  needs `ok_to_show`. If not ticked, ask the person, don't use it quietly.
- **Not in the Hub = say so.** If a clip the concept needs is only on someone's computer, ask them
  to put it in the Hub (Creative Testing > Client footage, or Sales kit > Reviews) so the next
  session can find it too.
- Only make AI video for shots we genuinely don't have (see `ih-video-ads` Step 2 and 3).

## Step 5. Build

- **Videos:** follow the `ih-video-ads` skill (house style, voices, captions, music, checks,
  review page). Voices: `list_voices` first, saved Hub voices win; `make_voice` with `hub_voice`.
- **Statics:** follow the **ih-static-ads** skill (HTML mock-ups, orphan check, GPT wording,
  finals, Hub Library). AI pictures (`make_image`) only for the image itself, with no words in it.
- Every paid job: `compare_models` first, show options with a recommendation (draft pick for
  tests, final pick for finished ads), wait for the pick. Tell the price before anything over the
  ask-first limit.

## Step 6. Review, sign-off, upload

As `ih-video-ads` Steps 5 to 7: one review page with only current cuts, nothing to Meta until the
exact file is approved, finals into the Hub Creative library (so the next winners run can see
them), uploaded **PAUSED** with the IH standard URL tags. Going live is the person's call.

## Step 7. Save fresh B-roll to the Hub (every build)

Brad doesn't supply B-roll: we make it, so every ad build ends by adding the good new shots to
Creative Testing > B-roll, where the next session's `find_footage` finds them.
1. List every fresh shot made for this round that isn't already in the Hub: screen recordings of
   the Hub, AI shots (`make_video` / `make_image`), product shots, phone mock-ups of our ads.
   Not final ads (they go in the Creative library), not client footage, not voices.
2. Judge each one: keep it if it is clean (no captions, end cards, QR codes, old dates, offers or
   watermarks burned in), sharp, shows one clear thing, 3 to 15 seconds, and would work in
   another ad. AI shots only if they pass for real at a glance. Skip near-copies of a clip
   already in B-roll (check with `find_footage`).
3. Show the person one short list: shot, keep or skip, why. Save only the ones they agree to.
4. For each keeper: strip the sound (`ffmpeg -i in.mp4 -an -c:v copy out.mp4`), read its length
   and size (`ffprobe`), grab a clean JPG frame, `upload_file` both (MP4, under 20MB), then
   `save_broll` with a library-style title ("Product shot of InstallrHub booking software",
   "UGC filming of installer on phone outside home"), categories (ASHP, Solar, InstallrHub,
   Home), duration, width, height, `sound_removed: true` and the frame as `thumbnail`. A
   `make_video` / `make_image` job can be passed straight as `file` when it has no sound.
5. Say what was saved and what was skipped.

## After launch

Re-run Step 1 after 7 to 14 days and £150+ spend per concept. Note which change won (hook,
proof, format, voice) and feed it into the next round.

## Real and safe (Charlotte 30 Nov)

- **Real and safe, every picture and video (Charlotte 11-30: "installers and homeowners will notice").** Every AI picture or clip (ads, posts, covers, websites, Google) must look like genuine footage of a qualified UK installer on a real job: real UK homes and real kit (a heat pump has its fan grille, pipework and an isolator; solar panels sit in neat rows on proper rails). Work at height only from full scaffolding with guard rails and toe boards; hard hats, hi-vis, harnesses and gloves on scaffold; workwear and safety boots always; eye protection when drilling or cutting; never anyone on a ladder or an open roof edge. Put this in every prompt (the Hub wording is `MEDIA_SAFETY_RULE` in `src/lib/mediaPolicy.js`), then look at every picture and several frames of every clip before showing it: a missing hard hat or guard rail, a box that does not look like a heat pump, or anything else off means redo it. Cheap drafts are fine when they pass.
