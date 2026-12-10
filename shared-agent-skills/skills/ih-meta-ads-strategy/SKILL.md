---
name: ih-meta-ads-strategy
description: How to judge, structure, test, scale and refresh InstallrHub (IH) Meta ads aimed at installers, learned from Jeremy Haynes AI (Dec 2026) under our own rules. Use whenever a session decides whether an IH ad works, when to switch one off, how to set up a test or ad sets, budgets and scaling, hooks and angles to try, ad copy (primary text, headlines, descriptions, cold/warm/hot versions, copy tests, a swipe file), lead form questions and template, retargeting, creative fatigue or lead form questions, or someone says "is this ad working", "should we turn it off", "how should we test these", "new angles", "write the primary text", "ad headlines", "ad copy", "lead form questions", "why are leads expensive" or "Jeremy's ad rules". For making the creatives use ih-video-ads / ih-static-ads; for picking what to make from winners use ih-winning-ads; for client ads use crew:client-ads.
---

# InstallrHub Meta ads: judging, testing and scaling

Rules for running IH's own Meta ads to installers. Learned from Jeremy Haynes AI (Dec 2026) and checked
against the rules we already had; his full answers, word for word, are in `references/` (ads playbook
and ad copy playbook). Where InstallrHub stands right now (current costs, what's live, ideas not yet
decided) is in `ih-funnel-strategy/NOW.md`, dated; the rules here don't depend on it. Where his advice and ours differ, both are written down
and Charlotte's word wins. If the person you're working with gives a rule that contradicts this file,
their words win: suggest updating this file.

Plain UK English, **no em dashes**. In reports and chat, Hydra is "our main test" (never "Thunderdome";
Meta ad set names stay as they are).

## How this skill uses Jeremy AI

In Dec 2026 we asked Jeremy Haynes AI (an AI trained on Jeremy Haynes' direct-response ads methods)
two sets of questions on Meta ads and ad copy. His answers are kept word for word in
`references/jeremy-ads-playbook-1210.txt` (judging, structure, testing, scaling, hooks, angles,
retargeting, fatigue, mistakes) and `references/jeremy-ad-copy-1210.txt` (primary text, headlines,
descriptions, cold/warm/hot copy, copy tests, hook multiplication, lead form template, swipe file).
This file turns them into rules.

- **His benchmarks are industry norms**, used as targets to compare against, not proven for InstallrHub.
- **His examples are illustrations.** Any figure, client or offer detail in them is made up unless it's in `ih-video-ads/FACTS.md`; never copy one into real work as fact. The figures he invented are listed in `ih-funnel-strategy/NOW.md`.
- **Our rules sit on top of his.** Where they differ, Charlotte's and Brad's rules win and this file says so. Brad's and clients' own words stay as given.
- **The membership has ended**, so nothing new comes from him. Update this skill from our own results, not from memory of what he might say.

## 0. One set of numbers first

Every step needs one number from one source (spend, leads, qualified leads, booked demos, demos that
went ahead), or nobody can judge anything. Cost per demo has two true measures that differ a lot, so
always say which one you mean:
- **All demos (Hub Performance page, `ad_report`):** all spend ÷ all demos booked in the dates,
  including people who came in earlier (webinar sign-ups, older leads, sales team bookings).
- **New leads who booked:** spend ÷ new leads in the dates who have booked so far. This shows whether
  this period's ads are bringing in buyers.
When you give anyone (a person or an AI) our numbers, give the measure with the number. Current figures:
`ih-funnel-strategy/NOW.md`.

## 1. Is the ad working? When to switch it off

- **No verdict before 48 to 72 hours of spend, never on day one.** Small UK installer audience, so lean
  to 72 hours. Every edit resets learning: an early tweak interrupts your own test.
- **What to judge on, in order:** cost per booked demo (target £160), cost per lead (target £80), unique
  link click-through rate (2%+ good, 1.5% floor), hook % for videos (3-second views ÷ impressions,
  over 20% is good for us), CPM in its normal range, frequency under 2 per ad.
  The final judge is cash from the demos those leads produce.
- **Jeremy's switch-off rules:**
  - spent about 3 times the target cost per lead (about £240) with no leads: off;
  - cost per lead at double target (£160+) for a full week on decent spend: off;
  - click-through under 1.5% with normal CPMs: the hook is dead. Replace the hook, keep the body.
  - profitable: don't touch it, however bored you are of it.
- **Our own rules sit on top:** switch-offs are shown to Charlotte and done only on her yes, checked
  live on Meta; they're raised first at /session-end and /handoff. A probation rule she sets wins (for
  example ad 62 in Hydra 10: off if over £120 a lead after 7 days).
- Never count Meta's leads by adding up action types (count `lead` only), and never add one ad's spend
  across ad sets (see memory: Meta lead counting, per-ad costs within one ad set).

## 2. Structure for a small B2B audience

- **Consolidate.** Fewer ad sets, more ads in each. A small pool can't carry many ad sets: they show the
  same people the same thing and push each other's CPMs up. Our test-then-winners structure (Hydra) is
  right, Jeremy said keep it.
- Exclude warm audiences from cold so they never compete.
- **Ads per ad set:** 5 to 10 when the message is proven, many more (he says 25 to 30) when hunting a new
  angle. Expect 1 to 3 ads to take most of the spend; that's normal.
- **Budget:** each ad set should be able to buy 10 to 15 leads a week. Jeremy's figure for that is £150 to
  £300 a day per ad set. On a smaller budget, read it as "if you can't fund an ad set properly, you have too many ad sets, merge them", not as a
  budget to set. Budget changes are Charlotte's call.
- **Scaling:** up 10 to 30% a day while cost per demo holds. When it passes £160, step back to where it
  was under target and hold. Duplicate when a winner saturates; merge when two ad sets fight over the
  same pool.

## 3. Testing fairly

- **One change at a time. Hooks first,** then bodies with the winning hook, then offers last. An offer
  test with three different hooks tells you nothing.
- New ads go in the test ad set against the current winners: same budget, audience and event.
- Give each new ad 2 to 3 times target cost per lead (£160 to £240) before calling it.
- **A winner (the one rule for every IH ad, used by ih-winning-ads too):** at least 2 demos, and a
  better cost per booked demo than the current winner over a fair spend (at least £160, ideally
  £240), not one good day. Clearly better cost per lead on £150+ spend makes it a "likely winner" to
  keep running, not a proven one. It moves to the winners ad set; losers go without emotion.
- **A starved ad** (one the winners stop getting spend): give it its own ad set, one ad each, excluding
  people who watched 3 seconds of it. Jeremy calls this Thunderdome; it isn't what our Hydra is.
- Building a test round: follow the duplicate rule (straight duplicate, mirror on/off, winners off,
  original untouched, budget only at go-live). See memory: Thunderdome duplicate rule.

## 4. Hooks (first 3 seconds)

A tradesperson scrolls between jobs with no patience. The first 3 seconds name **them, their trade or
their pain**, out loud. No logo, no intro, no music sting, no drone shot. Speak their situation, not our
feature. A hook that speaks to everyone buys junk leads; a callout qualifies before the click.

Patterns (Jeremy's examples are in the reference file; **his numbers in them are made up**, only
FACTS.md figures go in a real ad):
trade callout ("If you install heat pumps and your diary's got gaps in it, listen up"), cost of
inaction, envy (some installers are booked solid, others wait for the phone), time claim, objection
flip ("You've been burned by lead gen before. Good."), news hook (only if the news is real and
current), question ("What would 15 extra surveys a month do?"), proof first, before and after, us
versus them, insider secret, warning (shared leads fund someone else), story open, specific number,
local callout (one region).

## 5. Video and static structure

- **Founder talking head, 45 to 60s:** 0-3s hook with the trade named; 3-10s pain in their words; 10-25s
  how we do it, concrete; 25-40s one proof point (one installer, one number); 40-60s the call and what
  happens on it.
- **Client testimonial, 30 to 45s:** 0-5s who, trade, area (said and on screen); 5-15s the honest before;
  15-35s the result with a real number and timeframe; 35-45s why it worked, then the call.
- Common mistakes: 10 seconds of warm-up, logo first, no captions (dies on mute), hedging the claim to
  nothing, 90 seconds when 45 does it. Real vans and workshops, not stock offices.
- **Statics:** one idea, a bold headline under about 10 words, a native look, at most 30 words on the
  image. Headline, one supporting line, one proof element, one call. Text-heavy and news-style statics
  suit installers (they trust trade-press headlines more than ads), and beat video when CPMs spike or
  the proof is a number.
- The making itself follows `ih-video-ads` and `ih-static-ads` (house style, voices, captions, checks).

## 6. Ad copy: primary text, headlines, descriptions

Examples to work from (10 cold primary texts, 10 headlines, cold/warm/hot versions, a worked hook
multiplication, a swipe file of 10 openers, 10 proof lines and 10 calls to action):
`references/jeremy-ad-copy-1210.txt`. Check every line against FACTS.md before using it (list below).

**Primary text: Hook, Reasons, CTA.**
- **Hook (line 1):** the buyer's pain or payoff in their words, so the right installer thinks "that's
  me". Never the product. Call out the trade and situation in the first two lines ("heat pump
  installers", not "business owners"). The first 125 characters must work alone.
- **Reasons (middle):** one or two reasons to believe, never more: one proof point and the answer to
  their main objection.
- **CTA (end):** one specific action tied to a benefit ("Tap the button and tell us your install
  capacity"), never "learn more".
- One sentence per line, 5 to 8 lines. Write to the installer who already wants more installs, not one
  who needs convincing that marketing works. A well-off operator who wants scale, not a beginner.
- No income claims, no all-caps, no emoji walls, nothing written about the company ("leading
  provider", "cutting-edge"), no volume bait ("100 leads for £5"): it attracts the wrong installers
  and teaches Meta to find more of them.
- UK rules: claims must be honest and provable (ASA/CAP code). Scarcity ("limited slots") only when
  it's true.

**Headline (under the video or image):** the hook or promise in its shortest form, 3 to 10 words,
about 40 characters so it doesn't cut off on a phone. Offer or number, never the brand.
**Description:** optional, one line of 15 to 30 characters adding specificity or urgency, or leave it
off. Write 10 headline versions per campaign.

**By audience temperature (same offer):**
- **Cold:** pain, one proof point, one CTA. The job is to get the next step, not to close.
- **Warm** (watched, visited, engaged): handle the objections that stopped them last time, deeper proof.
- **Hot** (booked, started a form): short, direct: offer, guarantee, a real deadline, one CTA.

**Testing copy:**
- 10 primary texts and 10 headlines per campaign. Use the same 5 and 5 across every video in an ad set,
  so the creative is the thing being tested. Vary copy per video only when it's tied to that video,
  and know which you're testing.
- Copy and creative are judged together in the live account, on **cost per qualified appointment**,
  not click-through or likes. Lower click-through that books cheaper appointments wins.
- 48 to 72 hours before any verdict. Expect about 9 in 100 ads to win and 3 in 100 to scale.
- Cut losers and leave winners where they are: a winner moved to a new campaign often dies.

**Multiplying a winning hook:**
1. New primary text: keep the hook, rewrite the reasons and CTA around a different objection (price,
   trust, timing, effort).
2. New headlines: the hook's promise in five lengths.
3. New angles: each separate reason to buy (capacity, wasted surveyor time, referrals drying up, a bad
   past agency) is a whole new ad, not a reworded one.
On video: swapping 10 to 15 hooks onto one body is the quick version; refilming the whole ad around
each reason converts better.

**Before using his example lines, check against FACTS.md:**
- Fine as written (in FACTS.md): unquotable surveys replaced; refund the difference if we miss the
  guarantee; we fund the ad spend on pay-per-appointment; 10,000+ surveys over 4 years.
- Check first: "Four years working **only** with heat pump and solar installers"; "£200 each" (prices
  need Brad); "From 6 installs to 20" and "you can fit 20, you're doing 6" (his illustration, fine as a
  question or scenario, never as a client result); "Our installers plan rotas instead of chasing" (a
  claim); "limited slots this month" (only if true); "Join our installer community" (we have none).
- The guarantee in FACTS.md is 12+ qualified surveys a month in writing. Our button wording rules
  still apply (`ih-video-ads`); "hyper-targeted", "buyer-intent", never "premium" or "off-oil".

## 7. Proof and claims

- **One ad, one result, one angle.** Never stack three results in one ad.
- Understate and be specific: real number, real timeframe, real trade, region named.
- Match proof to angle: cost angle, cost result; speed angle, speed result; quality angle, show the
  price qualification.
- Installers have been burned, so plain speaking wins and marketing speak is punished.
- **Every figure from `ih-video-ads/FACTS.md`** and its combo rules (one combo per client, never £ won
  next to weekly numbers or £ back per £1, LJP 56% is out, NIBE never named). Brad's own words stay as
  he gave them.

## 8. Angles

**Start with the in-market buyer:** installers already sure more installs means more money and already
looking for lead flow. Max them out before spending on people who need convincing that marketing works.

One ad per angle, never two blended. Each angle reaches a different pocket of the same small audience
(the struggling installer, the doing-okay one who wants more, the burned sceptic). Run several at once
and judge winners per angle. A new angle or format for the same message opens a new pocket: that's how
you get past a ceiling.

Angles: pain (the empty diary), proof (a real calendar), offer, how price qualification works,
guarantee, fear of missing out (installers near you are booking these), speed to first appointment,
the cost of shared leads, scale and status (the installers hiring have full diaries), objection flip
(you don't need more leads, you need better appointments).

**Check before using his example lines:** "pay per appointment, no retainer", "first appointment
within 14 days", "we credit the first three in writing" and "20 minute call" are his inventions. Our
real offer and guarantee wording is in FACTS.md and the email skill (12+ qualified surveys a month
guaranteed in writing; unquotable surveys replaced; first bookings usually within seven days of
launch; launch in one to three weeks).

## 9. Lead forms and follow-up

Lead forms are low friction, so low intent by default. Buy intent back with questions that make
tyre-kickers drop out: every question qualifies **money, capacity or timing**. 4 to 6 questions in
total (we've used 2 to 4; more questions raise cost per lead, so test it).

Template (Jeremy, adapt the wording):
- **Intro:** headline "Check availability in your area"; text "Answer 5 quick questions so we only
  book surveys that fit your criteria. Takes 60 seconds."
- **Questions:** installs a month now (0-2 / 3-5 / 6-10 / 11+); how many more if the leads were there;
  what they install (air source, ground source, solar PV, batteries); average install value (bands);
  when they want appointments to start (this week / 2 weeks / next month / just researching); phone
  number (pre-filled).
- **Thank-you screen:** what happens next and when ("a member of our team will call you within one
  working day"), plus one next step to keep them reading (the Installer MOT, a webinar replay). Never
  a dead end.

Follow-up: **contact every lead in minutes.** People answer forms carelessly both ways; treat every lead
as worth a call until they clearly aren't. Check speed to lead before changing ads.

## 10. Fatigue and refresh

- Fatigue is cost per result rising week on week while volume falls, and getting worse. Quick check:
  an ad's last-14-day cost per lead much worse than its 90-day one. One bad week
  is not fatigue (auctions, holidays, Q4).
- Frequency over 2 on an ad: the hook is failing that pocket.
- New creative every 4 to 6 weeks per angle, sooner when the trend turns. Refresh by duplicating, adding
  the new creative, switching the old off once the new is approved, changing nothing else.

## 11. Retargeting (warm)

- A warm campaign once a pool reaches about 150 people: 3-second video viewers, site visitors, form
  openers who didn't submit, leads who didn't book. Exclude buyers and booked demos.
- Show them proof, not the same hooks: testimonials, real numbers, objections answered, how price
  qualification works, what happens on the call.
- Jeremy says frequency of 15 to 20 is fine here. Treat that as his view, untested on our account.
- Check what's already live (`ih-funnel-strategy/NOW.md`, then Meta) before "adding retargeting".
- Group warm people by what they did and never mix a form opener with a demo no-show
  (`ih-funnel-strategy` section 12).

## 12. The expensive mistakes (audit monthly)

1. Judging and tweaking too early.
2. Changing several things at once.
3. Chasing cheap leads instead of booked demos and cash (deadliest in our model: everything rests on
   lead to demo, made or broken by follow-up speed and form questions).
4. No warm campaign.
5. Too few creatives in rotation.
6. Blaming Meta before checking the offer, the message and the follow-up.
7. Scaling before cost per demo has held at the current spend.
8. Over-filtering leads instead of calling everyone.

## 13. Checklist before an ad goes live

1. The hook calls out the installer by situation in the first 3 seconds (room to install more, burned by an agency, referrals up and down).
2. One buyer, one outcome. No beginner language, no income promises.
3. Every claim from FACTS.md and its claims rules (`ih-video-ads`).
4. The ad's promise matches the form or page it lands on.
5. Right link, right lead form, our standard URL tags so the Hub and CRM can trace it.
6. Mix across a test round roughly 80% video, 20% image (Jeremy's suggestion).
7. Goes into the test ad set, never straight into winners.
8. Hook rate target 20%+, link click-through floor 1.5% noted.
9. No promised results (our written maximum cost per appointment is a cost guarantee, which is fine), no made-up scarcity.
10. Nobody judges it for 48 to 72 hours. Switching off is Charlotte's call.
