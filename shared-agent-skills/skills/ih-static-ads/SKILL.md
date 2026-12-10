---
name: ih-static-ads
description: Every rule and step for making InstallrHub (IH) static ad creatives for Meta (single images, text-heavy statics, webinar statics, news-style, chat or phone-screen mock-ups), from mock-up to Hub Library and upload. Use whenever a session plans, mocks up, words, builds, reviews or uploads an IH static ad, or someone says "make statics", "static ads", "new image ads", "mock up some ads", "build the statics" or "webinar statics". For videos use ih-video-ads; to pick what to make from what's winning, start with ih-winning-ads.
---

# InstallrHub static ads

How we make IH static ads, from mock-up to the Hub Library and Meta. Built 23 Nov 2026 from
Charlotte's notes on the 25 Nov webinar statics (four rounds). If the person gives a rule that
contradicts this file, their words win: suggest updating this file.

Plain UK English everywhere, **no em dashes** (on the ad, in notes, in messages).

**In this folder**
- `SKILL.md`: the steps (this file).
- `check_orphans.py`: the one orphan-word check for every IH ad, statics and video cards. The
  ih-video-ads skill uses this same file: keep it the only copy.

**Related skills**
- `ih-winning-ads`: pull the Hub's real results and pick what to build on. Do that first when the
  brief doesn't already say which winners to build from.
- `ih-video-ads`: claims rules (`references/claims.md`), voices and the house look for videos.

---

## Step 1. Brief, facts and date

Hook patterns, angles and what makes a static work for installers: `ih-meta-ads-strategy` (sections 4 to 8).

- Read the brief and the winners it names. Each mock-up builds on a named winner (its hook, angle
  or look) and changes one thing.
- **Claims only from the signed-off facts file** in `ih-video-ads/FACTS.md`. A claim already in
  approved, live copy is fine to reuse: say so once on the page. Never guess a number. Raise a claim
  concern once, then use the person's wording.
- **Webinar date and time from the Hub event**, never guessed:
  `select title, starts_at at time zone 'Europe/London' from calendar_events where title ilike '%webinar%' and starts_at > now()`.
- Made-up details (a homeowner's name, a chat, a quote figure) are fine as illustration: flag each
  one on the mock-up page so the person decides.

## Step 2. Mock-ups (HTML, in the browser pane)

- Text-heavy statics are **HTML rendered with Playwright at 1080x1350**, never AI lettering. AI
  pictures only for a photo with no words in it.
- House look (from the webinar statics): InstallrHub white logo + green pill "FOR HEAT PUMP & SOLAR
  INSTALLERS" top, Inter, green #4ee08a for the key words, dark #0b0f0d, and a footer with the
  offer: webinar = "FREE LIVE WEBINAR / date / In partnership with FinMatch" + "SAVE YOUR FREE
  SEAT"; demo ads = "Book your free strategy call". Room at the bottom for Meta's overlay.
- One page in `docs/mockups/`, served by the **"mockups" preview** (file:// shows blank; the person
  can't see inline widgets). Each ad is a `.ad` box (1080x1350) in a `.card` with a `.num` label,
  shown scaled down, click to enlarge. Above each: number, angle, hook, which winner it builds on,
  and a yellow note for any claim or made-up detail. A status tag per ad (Approved, Reworked, New).
- Keep the numbers across rounds so the person's notes still match. Drop what they drop.
- Make 1 to 3 per angle. Different looks across the set: TV news bulletin, phone lock-screen
  alerts, news website article, WhatsApp chat, CRM card with a stamp, flip clock, calendar alert.

## Step 3. Check before anyone sees it

1. `/usr/bin/python3 ~/.claude/skills/ih-static-ads/check_orphans.py http://localhost:8794/<page>.html --png <dir>`
   It fails on a one-word line, a green phrase with a word cut off onto another line, a word split
   across lines, or text off the canvas. **Fix and re-run until PASS.** Fixes: `&nbsp;` inside
   phrases, `<br>` where the sense breaks, `text-wrap: balance` on headlines, a smaller size.
2. Then **look at every PNG**: overlaps (a stamp over a key line, a ticker over a headline, a
   footer clipping a stamp), cramped or empty areas, logo missing, sideways symbols.
3. Only then show the page and stop for sign-off.

## What Charlotte's notes taught (23 Nov)

- Never say the same thing twice on one ad (ticker and headline repeating each other). Less text.
- News looks win (MC5 "Breaking news", NA9 "the window is open", 02 phone alert). A newspaper
  masthead read as corny: a modern news website worked.
- Chats must read as real: real WhatsApp layout, timestamps, casual short messages, the installer's
  own follow-up. The story must match the angle (lost the job because they couldn't pay upfront,
  then the Warm Homes Loan fixes it), never "lose the job to the loan".
- Every line backs the angle (Warm Homes Loan = close more, 10x in 2027). Her wording beats ours.
- Stamps (JOB LOST, SOLVED, PAUSED) sit where they don't hide the line that tells the story.
- Unclear designs get dropped fast ("not sure what I'm looking at"): one idea, readable at a glance.

## Step 4. Wording (GPT), then final files

- Final on-image words come from GPT through the media connector: `compare_models {kind: "copy"}`,
  show the options, wait for the pick (Sol Pro for finished ads), then one `make_copy` with every
  slot, the facts, LOCKED slots for approved lines, max lengths, and JSON out. If the call times
  out, the job often still finishes: `my_usage` shows it, `job_status` gives the file. Don't resend
  until you've checked (a retry is charged again).
- Apply the wording, re-run the check, look again, show the person.
- After their yes, render finals at exactly **1080x1350** (crop a 1351 sub-pixel row), named
  `<code><nn> <what it is>.png`, plus dated variants (e.g. "Tomorrow" and "Tonight"). Run the check
  on the finals too. Show a review page of the actual PNGs.

## Step 5. Hub Library, then Meta

- **Hub Library**: the person uploads (Hub > Creative Testing > Library > Add creatives); Claude
  has no Hub write. Give them a hook list (file -> headline) for the Library's hook field.
- **Check it landed**: `select title, original_name, files from creative_assets where created_at > now() - interval '1 day'`
  and confirm every file's `master_slot` path exists in `storage.objects`. Report the Library
  titles (e.g. InstallrHub 121 to 132).
- **Meta only after the person's yes to the exact files**, into the ad set they name, with the IH
  standard URL tags, PAUSED unless they say live. Log it in the Hub (`meta-access/hub_note.py`).
- Then **delete the local copies**: the Hub is the copy. Delete mock-up pages and build folders at
  handoff too, unless the person wants them kept.

## Done checklist

- [ ] Every ad builds on a named winner; one idea each; no repeated statement
- [ ] Claims from the facts file or approved live copy; made-up details flagged
- [ ] Real date and time from the Hub event
- [ ] `check_orphans.py` PASS on the page and on the finals; every PNG looked at
- [ ] GPT wording applied; the person's own wording kept where they gave it
- [ ] Finals exactly 1080x1350; dated variants made
- [ ] In the Hub Library (checked by SQL); local copies deleted
- [ ] Meta only after a yes to the exact files

## Real and safe (Charlotte 30 Nov)

- **Real and safe, every picture and video (Charlotte 11-30: "installers and homeowners will notice").** Every AI picture or clip (ads, posts, covers, websites, Google) must look like genuine footage of a qualified UK installer on a real job: real UK homes and real kit (a heat pump has its fan grille, pipework and an isolator; solar panels sit in neat rows on proper rails). Work at height only from full scaffolding with guard rails and toe boards; hard hats, hi-vis, harnesses and gloves on scaffold; workwear and safety boots always; eye protection when drilling or cutting; never anyone on a ladder or an open roof edge. Put this in every prompt (the Hub wording is `MEDIA_SAFETY_RULE` in `src/lib/mediaPolicy.js`), then look at every picture and several frames of every clip before showing it: a missing hard hat or guard rail, a box that does not look like a heat pump, or anything else off means redo it. Cheap drafts are fine when they pass.
