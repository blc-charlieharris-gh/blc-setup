---
name: ih-video-ads
description: Every rule and step for making InstallrHub (IH) video ad creatives for Meta, from script to paused upload. Use whenever a session plans, scripts, voices, edits, re-cuts, reviews or uploads an IH video ad (installer-facing ads, founder or presenter re-cuts, client proof videos, webinar or offer videos), or someone says "make a video ad", "re-cut this", "new video creative", "voiceover", "music bed" or "build the videos".
---

# InstallrHub video ads

How we make IH video ads, from plan to paused upload. Built 19 Nov 2026 from Charlotte's
approved rules across the Nov ad rounds. If the person you're working with gives a rule that
contradicts this file, their words win: suggest updating this file.

This skill covers every IH video ad. Rules marked **(installer ads)** apply to ads aimed at heat
pump and solar installers (our B2B ads). Homeowner and UGC variants can sit beside this as their
own skills and reuse everything else.

Write everything (scripts, captions, copy, notes) in plain UK English with **no em dashes**. Use
commas, colons or a new sentence.

**What's in this folder**
- `SKILL.md`: the rules and steps (this file).
- `references/claims.md`: claims and numbers rules.
- `references/voices.md`: approved accent voices with ids and exact tags.
- `vidkit.py`: helpers for clean cuts, cut checks, holding a shot, ducked music.
- `examples/`: real build scripts from approved ads (reference code, see its README).
- `charlotte-setup.md`: where things live on Charlotte's machine. Only read it if you're working
  on her machine; otherwise ask the person where each thing lives.

---

## 1. Before you start

1. **Find what already exists.** Ask where past builds, footage and the creative library live, and
   reuse a working build rather than starting from nothing.
2. **Facts come from the team's signed-off facts file or live Hub data only.** Never guess a
   number, client name, date or result. If it isn't signed off, ask. Rules: `references/claims.md`.
3. **Ask only what you can't look up:** the audience, the angle, what the ad ends on (demo,
   webinar seat, offer), length, voice/accent, anything new to prove.
4. **Plan the video as a table first** (seconds, visual, on-screen words, audio) and show it
   before spending money or building. Lines get reordered at this stage, and that's cheap.

---

## 2. Creative rules

### Story and hook
- Every video needs a **story**: a super strong opening line, a super strong CTA, and voiceover
  and clips that connect the two. A row of facts is not a story.
- Open on the strongest line you have: a topical news hook, a bold result, or a real person's best
  sentence. **(installer ads)** The first scene calls out who it's for: "Heat pump & solar installers".
- What has won so far: a topical hook, then **real client clips plus hard numbers**, calm regional
  voiceover, the navy InstallrHub screen, strong end card. Presenter-only re-cuts hold attention
  but click less. Image ads often beat video for us, so a video has to earn its place.
- Lengths asked for most recently: a mix of about 35s and about 60s per angle.
- Hook patterns, angles, script timings, and when to judge or switch off an ad: `ih-meta-ads-strategy`.

### Real people, shown when they speak
- When a real person speaks, **show them**: on camera, or their face in picture-in-picture over a
  slide or shot. Never a voice with no face.
- **Match the person to the story** (if the story is about "Barry", show a man).
- Small name tag for real people ("Stuart, GasWorx").
- Cut straight into testimonial clips, no "here's what they told us" lead-in.
- Name clients on screen when the facts file says they've agreed.
- **Brad Clark is the owner**, never a client: never put him among client faces.
- Never mix AI-generated presenter footage with the real Brad.
- Real footage is for human moments (driving, the door, meeting the homeowner, an install going
  in), not wallpaper behind screens. Install footage beats contract or van stills.

### Clean cuts (must-have)
- **Cut only in the gaps between words.** Whisper word times can be 0.3s out on short clips and
  up to 1.5s out on long recordings, and they hide clipped tails. Snap every cut to the quietest
  point in the gap and add short fades (`vidkit.cut`).
- **Re-check every cut**: re-transcribe each cut clip on its own and listen to its first and last
  word (`vidkit.py check`), then re-check the finished video around each join. Before anyone sees it.
- Never splice a replacement line into an old voiceover using word ends: the old line's tail stays
  in. Re-record the whole chunk, or cut on silence.

### Music (must-have)
- **No vocals, no vocal chops, no sung hooks.** Whisper finding no words is not enough: listen.
- Style: simple corporate-tech or indie-pop, 120 to 128 BPM, no piano riff or lead melody.
  Energetic, not lo-fi.
- **Duck the music under every spoken word** with a sidechain (about 13dB under the voice),
  lifting in the gaps (`vidkit.duck_mix`). A flat bed level is wrong ("too loud when he's talking").
- Loop the bed if the video is longer than the track, and fade it out yourself at the end.
- New music: Lyria via OpenRouter (`examples/lyria.py`). Ask for "Instrumental only, no vocals,
  about N seconds, no ending, no fade" (a "clean ending" prompt stops early).

### Voiceover and accents
- Neutral British voices sound AI to our audience. Use a **strong regional UK accent**.
- Recipe: ElevenLabs **el_v4**, stability **0.3**, the text starts with the accent tag only, e.g.
  `[strong Scouse accent] `. No mood tags (they flatten the accent). Tone: calm, confident,
  conversational, never shouty.
- **Record 1 to 2 lines per call**, each starting with the tag. Long takes drift out of the accent
  after about 15s. Make 2 takes of anything important.
- Rate accents **blind**: never tell the rater (e.g. Gemini) the target region, compare takes in
  one call, and check a full voiceover quarter by quarter before rendering.
- Use the approved voices in `references/voices.md` instead of testing new ones. Through the
  media connector, `make_voice` with `hub_voice` set to the saved title applies the recipe.
- Spell words the way they should sound if the voice gets them wrong (Scouse "won" as "wun";
  "Installer Hub").

### On-screen words: plain captions, not title cards
- **No "Claude" title cards or slideshow look.** Plain spoken-word captions over real footage:
  big white bold text with a dark shadow, lower third, key word in green.
- House look when a full screen is needed: navy background, InstallrHub logo, green pill label,
  short headline with the key word in green. No karaoke word-by-word captions, no blurred AI
  b-roll with yellow captions.
- Sounds that worked: a stamp sound on a LOST or NOT BOOKED stamp, a ding on QUALIFIED or BOOKED.
- Cover burned-in captions, QR codes, old dates or offers in source footage (crop above them or
  paint them out). Don't lay a band over a clip's own motion-graphic titles. This includes text
  from other ads inside B-roll (e.g. "Step 5 of 5"): crop it out or cover it.

### Line breaks and filters (Charlotte, 22 Nov: "this is amateur editing")
- **Never leave a word on its own line** and never split a phrase that belongs together: "£10 back
  per £1", "booked surveys", "your area", "free call". Break where the sense breaks: "Ads. Calls." then
  "Booked surveys." Use `text-wrap: balance`, non-breaking spaces inside phrases, or explicit `<br>`.
  Check every card and stamp frame by eye before anyone sees it.
- **Render every on-screen text card through `vidkit.card(html, out_png)`** (captions, stamps,
  titles, end cards). It makes the PNG and **stops the build** on an orphan word, a green phrase cut
  off onto another line, a split word or text off the frame (Charlotte, 23 Nov: "very often there's
  text on these video ads and we get orphan words"). Never screenshot a card with bare Playwright.
  The check itself is shared with statics, one copy:
  `/usr/bin/python3 ~/.claude/skills/ih-static-ads/check_orphans.py <card>.html --size 1080x1920 --png <dir>`,
  or in the build script (`sys.path.insert(0, "/Users/charlotteharris/.claude/skills/ih-static-ads")`,
  then `from check_orphans import check_html`) and stop the build if
  `check_html(html, 1080, 1920)` returns anything. It fails on a one-word line, a green phrase with a
  word cut off onto another line, a split word, or text off the frame.
- **Black and white is fine on testimonials, but never dark or high-contrast.** Keep it bright and
  soft (lift brightness, contrast at or below 1). Never darken testimonial montages or B-roll so far
  the installers can't be seen: at most a light darken, and when text sits on top, put a dark panel
  behind the text instead of darkening the footage.
- **Stamps land as the voice says them**: time each stamp (or each line of a stamped hook) to the
  word timings of the voice take, not to even splits.
- **Bridge every jump**: problem to solution, proof to CTA. Never cut straight from a client clip to
  the end card, or from "this is where installers go wrong" to "Step 1", without a line that links
  them (e.g. a testimonial montage with "trusted by 150+ installers", or "so here's how we fix that").
- **Intro a client once**: don't spend a later beat (hiring, expanding) in the first intro; save it to
  bridge into the clip where they say it.
- **Let clips finish their thought**: cut after the full sentence ("that exactly doubled the number if
  we compare with other companies"), never mid-claim. After each build, re-transcribe and read every
  join; a cut that lands on the start of someone's next word is a fail.

### Never repeat or loop a shot
- **Each shot appears once per video.** Never loop, restart or reuse it later in the same video.
- If a line runs longer than its shot, **hold the last frame** (`vidkit.hold_shot`, ffmpeg
  `tpad=stop_mode=clone`) or split the line across two different shots. Never `-stream_loop` a
  shot under a long line.
- Different angles in one campaign should use different clips: agree who uses what.

### Listed steps, formulas or strategies: tease, don't teach
- Whenever an ad lists steps, formulas or strategies, give each a **curious, clickbaity title that
  teases without giving the method away** ("The one thing that will make or break whether you win
  the customer", "I guarantee you're not doing this, and it's costing you sales"). Never name the
  technique. Get the names approved, then reuse them.

### CTA and end card
- End on a **strong CTA scene**: the one action (book the demo, save your seat, claim the offer),
  in voiceover and on screen, with a big button-style line.
- **Hold the end card about 3s** after the voice ends so Facebook doesn't cut it off.
- Keep it short: a 9 to 10s end card makes viewers drop before the 75% mark.

### Claims and numbers
Read `references/claims.md` before writing any line with a number or a client in it. The short
version: strongest honest framing; never a survey count next to £ won; never anything that
reveals our fee; no close rates (LJP's 56% is out since 23 Nov); buyer-intent advertising, never
"premium"; once a wording is decided, use it.

---

## 3. Production steps

### Step 1. Script via GPT, not by hand
- Write scripts and ad copy with GPT through the media connector (`make_copy`). To make it better,
  **tighten the brief and rerun**; never hand-rewrite GPT copy.
- Brief: one angle per version, the story shape (hook, proof, CTA), the real clip lines available
  word for word, the allowed facts, the claims rules, no em dashes, hooks that also work as
  headlines. Keep `{{first_name}}`-style braces intact.
- Hooks and copy bold, without caveats. Check every real clip line in a script word for word
  against the recording.

### Step 2. Media connector: their pick, the daily cap
- Make voices, video, pictures and copy through the **InstallrHub media** connector, so spend is
  logged per person. Never use local API keys instead.
- **Before making anything, call `compare_models`** for that kind of job, show a short table
  (model, quality, best for which stage, price for this job), recommend one (draft pick for drafts,
  final pick for finals) and **wait for their pick**. Ask again if the job changes kind or stage.
- Anything over £2 tells you the price first: say it and only confirm if they agree.
- **Daily spend cap per person** (set by an admin in the Hub, Parameters > Media). Check
  `my_usage` before a big batch. If the cap is spent, reuse existing shots or wait for tomorrow;
  never route around it.
- Seedance: draft at 480p first, then `finish_video` makes that exact shot in 1080p. OpenRouter
  Seedance is cheapest but refuses pictures with real-looking faces: use Higgsfield Seedance or
  Veo 3.1 Fast for faces (about $0.72 per 6s at 1080p, from a first-frame picture; it speaks in
  its own voice, so replace the audio). 9:16 unless asked.
- AI talking heads: 4 to 6s clips, one line each. Drop the model's own audio, lay our voice on top,
  map frames by DTW of the clip audio vs our voice (`examples/dtw_heads.py`).

### Step 3. Gather footage
- Use clips we already have first. Hub homes: **B-roll** (muted visuals only), **Client footage**
  (anyone talking, including Brad), **Sales kit > Reviews** (installer testimonials), past ads in
  the creative library, the InstallrHub YouTube channel.
- **Get them through the InstallrHub media connector** (read only, free, each fetch logged in the
  Hub): `find_footage` searches B-roll, Client footage, Sales kit reviews and the creative library
  by words, company and type and shows thumbnails; `get_footage` with the ids gives 1-hour links,
  so download straight away (`curl -L -o "<file_name>" "<download>"`) into the build's folder.
  Examples: `find_footage {search: "survey diary", area: "broll"}`,
  `find_footage {company: "GasWorx", area: "client_footage", kind: "interview"}`,
  `find_footage {search: "ridiculously busy", area: "reviews"}`.
- Permissions: a client's clip goes in an InstallrHub ad only if `ok_for_installrhub_ads` is true;
  a review only if `ok_to_show` is true. Otherwise flag it to the person, don't use it silently.
- If the connector isn't connected, the person makes their link in Hub Settings > Connect Claude.
- Find a line in a long recording by its words (`examples/cut_clips.py`), then cut it cleanly.
- AI video only for shots we genuinely don't have: super realistic, drafted cheap first.

### Step 4. Build
- 1080x1920, 30fps, about -14 LUFS. Overlays as HTML rendered with Playwright (many ffmpeg builds
  have no drawtext). See `examples/` for working builds.
- **Clear old frames and caches before every re-render**, or old cards ship under the new voice.
  Then grab a frame of every changed card.
- Run `python3 vidkit.py check <video>.mp4` on the finished video and read the transcript top to
  bottom against the script.

### Step 5. Review page
- Put the videos on one review page (an Artifact page, or an HTML page in the browser pane; the
  person may not see inline widgets). Poster, title, length, voice and a one-line summary per
  video. Make a 720x1280 phone copy if the file is big. Serve local videos with a server that
  supports Range requests so they can be scrubbed.
- **Only current cuts on the page.** Remove old cuts so nobody reviews a stale one.
- Once a version is approved, **keep it as its own file**. Edits get a new file name.

### Step 6. Sign-off
- Nothing goes to Meta until the exact file is approved. Nothing goes live until they say go.
- Put finals in the Hub creative library, and source clips in the right Hub home (Step 3).
- **Fresh B-roll we made goes into the Hub B-roll library** with the connector's `save_broll`, after
  the person agrees which shots are good: the checks and steps are in the `ih-winning-ads` skill,
  Step 7. Do this at the end of every build.

### Step 7. Load to Meta, paused
- Upload into the ad set they name, **status PAUSED**, with the IH standard URL tags.
- Videos: upload, then upload the poster to `/adimages` and use **`thumbnail_hash`** (a fresh
  video's `thumbnail_url` goes stale: "Image not found").
- Meta dev-tier rate limit: about 40 calls locks the IH account for an hour. Make upload scripts
  idempotent (look up by name first), watch the usage header, budget time for big builds.
- Log what you loaded in the Hub and report the ad ids.

---

## 4. Known traps

- Whisper places a clip's first word at about 0.01s and its word times drift: never cut on them
  without snapping and re-checking.
- Whisper on a whole finished ad can skip stretches: check each part's transcript too.
- The accent tag only anchors the start of a v4 take: long takes drift (Scouse to Yorkshire).
- Mood tags, stability 0.4 or a soft tag ("[Yorkshire accent]") flatten the accent. v3 reads
  bracket tags as mood, not accent.
- Gemini accent scores drift between batches: compare takes inside one call, region hidden.
- `-stream_loop -1` on a shot quietly loops it: hold the last frame instead.
- Cached frames or scenes make old cards ship with a new voice: clear before re-render.
- A source clip may carry burned captions, a QR code, an old offer date or a second speaker under
  the main one: watch every source clip in full before using it.
- `<video>` stalls in headless Chromium: pre-extract frames for HTML scenes.
- Python's plain `http.server` can't seek videos: use a Range-capable server for review pages.
- Higgsfield Seedance needs a picture (no prompt-only) and costs about 15% more than OpenRouter's.
- The Hub's ElevenLabs key has its own credit cap (quota_exceeded 401), separate from the account.
- Statics (including ones that go with a video set): use the **ih-static-ads** skill.
- Judging results: use watch time and CTR, and exclude Audience Network (it inflates view rates).

---

## 5. Done checklist (before anyone sees it)

- [ ] Story: strong hook, proof, strong CTA; first scene says who it's for
- [ ] Every number and name is signed off and passes `references/claims.md`
- [ ] Every speaker is shown when they speak, matches the story, has a name tag
- [ ] Every cut snapped to a word gap and re-checked with `vidkit.py check`
- [ ] Music has no vocals (listened), ducked under every line, fades at the end
- [ ] Voice: approved accent recipe, chunked, blind-checked
- [ ] Plain captions, no title-card slideshow look, no em dashes on screen
- [ ] Every caption and card rendered through `vidkit.card` (orphan check passed), then a frame of each looked at
- [ ] No shot repeated, looped or restarted
- [ ] Listed steps use teasing titles, not the method
- [ ] End card held about 3s
- [ ] Old frames cleared; frames of changed cards checked
- [ ] Review page shows only current cuts; approved files kept separate

---

## 6. Code

`vidkit.py` (no local paths; needs ffmpeg and whisper.cpp's `whisper-cli`):
- `snap(src, t, lo, hi)`: quietest 10ms point near `t`, where to cut.
- `cut(src, first_word_t, next_word_t, out)`: clean word-gap cut with short fades.
- `check(path)`: re-transcribes and prints the words with times plus the loudness of the first and
  last 40ms; a loud edge usually means a clipped word.
- `hold_shot(src, seconds, out, ss=0)`: fills a line with a shot, holding the last frame.
- `duck_mix(video, music, out)`: no-vocal bed under the speech, sidechain-ducked, looped, faded.
- `card(html, out_png)`: renders an on-screen text card and stops the build on orphan words (use for every card).
- Shell: `python3 vidkit.py check <file.mp4> [more ...]`.

`examples/` holds the approved Nov builds (overlays, speaker picture-in-picture, multi-shot
voiceover with plain captions, line finder, talking-head lip sync, Lyria). Their paths point at
the original machine: copy and change the paths at the top.

## Real and safe (Charlotte 30 Nov)

- **Real and safe, every picture and video (Charlotte 11-30: "installers and homeowners will notice").** Every AI picture or clip (ads, posts, covers, websites, Google) must look like genuine footage of a qualified UK installer on a real job: real UK homes and real kit (a heat pump has its fan grille, pipework and an isolator; solar panels sit in neat rows on proper rails). Work at height only from full scaffolding with guard rails and toe boards; hard hats, hi-vis, harnesses and gloves on scaffold; workwear and safety boots always; eye protection when drilling or cutting; never anyone on a ladder or an open roof edge. Put this in every prompt (the Hub wording is `MEDIA_SAFETY_RULE` in `src/lib/mediaPolicy.js`), then look at every picture and several frames of every clip before showing it: a missing hard hat or guard rail, a box that does not look like a heat pump, or anything else off means redo it. Cheap drafts are fine when they pass.
