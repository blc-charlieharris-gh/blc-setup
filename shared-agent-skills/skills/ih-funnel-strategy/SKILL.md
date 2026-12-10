---
name: ih-funnel-strategy
description: How to find and fix the weak step in an installer-facing sales funnel (ad, lead, demo booked, demo shown, sale, cash) for InstallrHub (IH): measuring, benchmarks, funnel types, speed to lead, show rate, follow-up after a no, old-lead campaigns, offer, guarantee and pricing, lead magnets, cold/warm/hot retargeting groups, budget split, weekly numbers, tracking, case studies, renewals, a 90-day shape, and go-live checklists for a funnel and a webinar. Built from Jeremy Haynes AI's answers (10 Dec 2026) under our own rules. Use whenever a session asks where we're losing money, why demos don't show or close, what to fix first, which funnel to run, how to price or package the offer, how to plan a webinar, lead magnet or reactivation, how to split budget, what to review weekly, or someone says "funnel", "show rate", "no-shows", "speed to lead", "lead magnet", "calculator", "retargeting groups", "reactivation", "old leads", "tracking", "our offer", "pricing", "webinar plan" or "90-day plan". Ad rules are in ih-meta-ads-strategy, email wording in ih-installer-emails, pages in ih-landing-pages.
---

# Installer funnel strategy

The rules for building and fixing an installer-facing funnel. Learned from Jeremy Haynes AI (Dec 2026)
and checked against our own rules; his full answers, word for word, are in `references/`.
Live numbers (costs, show rate, what's running) are never kept in a skill: look them up fresh each time in the Hub (Performance page or `ad_report`), Meta and the CRM events. If the person you're working with gives a rule that contradicts this file, their words win: suggest
updating it.

Plain UK English, **no em dashes**. Figures in any copy only from `ih-video-ads/FACTS.md`; never use a
figure from Jeremy's reference files as fact (his examples are illustrations, see section 20). Ad rules:
`ih-meta-ads-strategy`. Emails: `ih-installer-emails`. Pages: `ih-landing-pages`. Social:
`ih-organic-social`. Weekly team report: `ih-ads-update`. Decisions on spend, switch-offs and offers
are Charlotte's and Brad's.

## How this skill uses Jeremy AI

In Dec 2026 we asked Jeremy Haynes AI (an AI trained on Jeremy Haynes' direct-response and funnel
methods) about strategy and offer, funnels, and what we'd missed. His answers are kept word for word in
`references/jeremy-strategy-1210.txt` (benchmarks, speed to lead, no-shows, offer, pricing, webinars,
budget, weekly numbers, case studies, 90 days), `references/jeremy-funnels-1210.txt` (funnel types,
lead magnets, retargeting groups, follow-up, old leads, tracking) and `references/jeremy-final-1210.txt`
(ten team rules and five go-live checklists). This file turns them into rules.

- **His benchmarks are industry norms**, used as targets to compare against, not proven for InstallrHub.
- **His examples are illustrations.** Any figure, client or offer detail in them is made up unless it's in `ih-video-ads/FACTS.md`; never copy one into real work as fact. The figures he invented are listed in `ih-funnel-strategy` section 20.
- **Our rules sit on top of his.** Where they differ, Charlotte's and Brad's rules win and this file says so. Brad's and clients' own words stay as given.
- **The membership has ended**, so nothing new comes from him. Update this skill from our own results, not from memory of what he might say.

## 1. Measure before you fix

- Count every step from raw data for the last 30 days: link clicks, leads, contacted, demos booked,
  demos shown, sales, cash collected. Work every rate out from those counts.
- **Always say which measure a number is.** "Cost per demo" can mean all spend over every demo booked
  in the dates (includes webinar sign-ups and old leads coming back) or spend over new leads who went on
  to book. Both are true and they differ a lot.
- When Meta and the CRM disagree, **the CRM wins.** More than about 10% apart: fixing that gap comes
  before any ad change.
- Meta counts opening an instant form as a link click, and other clicks too: read the form's own opens
  figure before judging a form.
- No verdict on thin data: "50% close on 4 demos" is not a rate.
- Hub query pattern for demos: `hub_crm_events` `booking_made` / `booking_showed` / `booking_no_show` /
  `booking_cancelled` by `payload->>'meetingId'`, kind `demo`.

## 2. Find the weak step (the doubles game)

Line every step up in funnel order next to its normal number (section 3). Divide normal by actual for
rates, actual by normal for costs. **Work the biggest gap first**: the step furthest below normal is the
easiest to double, because doubling only brings it back to normal. Fixing an earlier step sends more
people through but doesn't raise the later rates, so never skip a broken later step hoping it fixes
itself. Dig into why a step is low before picking the fix; "new creative" isn't the answer to
everything. Check the money first: if cash back over 30 days is strong, scale it and stop tinkering.

## 3. Benchmarks (B2B service, one-call close)

| Step | Normal | Good | If under, look at |
|---|---|---|---|
| Unique link click-through | 2% (floor 1.5%) | | hook and creative |
| Instant form: opens to lead | 20 to 40% | | the form questions, accidental openers |
| Landing page: link clicks that book a call | 3 to 5% | | the page and offer |
| Lead to demo booked | 30 to 50% | 40%+ | lead quality, form questions, the first call |
| Demo shows | 60% | 70%+ (the 30s are terrible) | booking to call gap (section 7) |
| Shows that buy | 25% | | record demos, compare closers, qualify harder |
| Cash back within about 30 days | above spend | | the whole chain |

Two-call close: 65%+ book a second call, 80% show, 40% of those buy. Webinar: £10 to £30 a
registration (best £5 to £10), 20 to 50% of visitors register, 20 to 30% attend live (under 15% bad),
80% of peak still there at the pitch, 30% of those book, 70% show, 35%+ buy. Lead magnet: 20 to 50%
opt in; under 10% of them ever booking means it attracts the wrong people. These are Jeremy's industry
norms, targets to compare against, not proven for us.

**Targets that fight:** cost per lead ÷ booking rate must fit the cost-per-demo target. For example, £80
a lead at 4 in 10 booking is £200 a demo, so a £160 target needs about £64 a lead or half of leads
booking. Do the sum with the current targets and say which lever you're pulling.

## 4. Funnel types

Pick by how much the buyer must learn before a call and how much intent each lead needs. Low friction
buys more, weaker leads; high friction buys fewer, better ones. Match it to what the sales team can
close.

| Funnel | Good for | Watch out |
|---|---|---|
| Instant lead form to call | volume fast, data in 1 to 3 days, a caller triages | weakest lead quality |
| Landing page to call (form and calendar together) | the workhorse for high-ticket B2B | needs a page and proper events |
| Video sales letter then application | warm traffic | cold traffic won't sit through it |
| Deck sales letter (a deck they click through) | fixes video's low play rate | needs strong content |
| Webinar | trust-heavy offers, burned buyers | costliest to test |
| Video funnel (cold video, retarget viewers to a form) | warming a cold B2B audience | judge on cost per demo vs forms |
| Lead magnet, quiz, calculator | a front door to a call funnel | needs nurture behind it |
| Application only | quality matters more than lead cost | fewer leads |
| Challenge (multi-day event) | B2C info products | wrong for busy trades |

Run **two funnels at most** on a modest budget: one that matches how buyers already buy, one that
educates those not ready. More than that and none gets enough spend to read.

## 5. The best version of each

Every step either qualifies the buyer or moves them on. If it does neither, cut it.
- **Call funnel:** the ad names exactly who it's for in 3 seconds; the page headline repeats the ad; a
  1 to 3 minute video or a short deck; application and calendar on one page (installs a month, where
  leads come from now, capacity, who decides, when); confirmation page with a short video; a caller
  rings within minutes; pre-call emails and texts; the demo; on a no, tag the reason.
- **Webinar:** registration ads, a regular slot (weekly or fortnightly), promoted 3 to 5 days out on a
  lifetime budget, ads off 1 to 3 hours before start. Teach two thirds (problem, proof), pitch one
  third; the call to action is booking a demo. 6 emails and 4 to 6 texts across the promotion,
  heaviest on the day; replay emails straight after for 3 to 5 days. Bookings go into the **same**
  pre-call process as the call funnel.
- **Video funnel:** cold video 3 to 5 minutes on why installers get bad leads; long videos only as
  retargeting. Judge on hook and hold rate, then the retargeting layer's cost per lead, then cost per
  demo against forms.

## 6. Speed to lead

- **First call within 5 minutes**, then 6 to 8 tries across calls, texts and email in the first 48
  hours, then a tail over 14 days before the lead drops into nurture. Staffed, not hoped for.
- Calling within 5 minutes roughly doubles contact rate against calling within a day.
- The first text can mention what they put on the form.
- Track time to first try and contact rate per caller, weekly. Record calls; compare best and worst.

## 7. Booking to show

Show rate is won in the gap between booking and the call.
- **Booking window:** 72 hours at most, 24 ideal.
- **Confirmation page sells:** a short video first (what we'll cover, what a good outcome looks like),
  how to accept the calendar invite (phone screenshot on phones), what to have ready, one result, one
  objection answered. Never "thanks, check your email". (`ih-landing-pages`.)
- **Value emails, not reminders** (`ih-installer-emails`), texts mirroring them, a human call to
  confirm. Heaviest touches the day before and the day of.
- **"Hammer Them":** once people who've booked reach about 150, run proof and objection ads at them
  until the call.
- **Cancellations:** an automatic rebook flow on the day someone cancels. A cancelled demo not rebooked
  is paid for twice.

## 8. After a no

A no is a "not yet" with a reason. Tag the reason on every call (price, timing, trust, partner, not
now) and send each its own follow-up, not one drip. Rotate the reason to buy each time; send value
emails with no ask between asks. Heavy for 30 days, then monthly to 6 to 12 months. A regular call to
the best unclosed leads. Judge on revenue won back per 100 leads.

## 9. Old leads

A campaign with a start and an end, not a permanent drip. Lead with what's genuinely new (a case study,
a guarantee angle, a real deadline), new ads to the old-lead audience, and the phone team calling the
same list at the same time. Expect a spike. Judge on demos and cash per 100 contacted.

## 10. Offer, guarantee and price

- Sell the outcome in the installer's own maths (surveys against extra installs), not a list of
  services. Write to installers already sure more installs means more money.
- An entry offer gets the first yes; step up to bigger packages. **Renewals are the business:** the
  second sale is won in delivery, so treat the last months of a package as a selling period.
- **A guarantee is believable when it's specific:** exactly what counts as an appointment and exactly
  what happens on a miss. A vague guarantee reads as a red flag.
- **Check the client before guaranteeing them.** A cost guarantee depends on their close rate and
  sales process; put the support they must follow in writing as a condition.
- **Price:** a range before the call, the exact number on the call. Shock on calls: the range came too
  late. Bookings fall after adding a range: a messaging problem, not a reason to hide price.
- Work out the most you can pay per demo **backwards from cash per sale**, not a round target; it moves
  when the package mix moves.
- Our real offer and guarantee wording come from FACTS.md and Brad, never from Jeremy's examples.

## 11. Lead magnets

A magnet must attract owners with capacity **and** qualify them by what they type in. Best first: an
**appointments-to-revenue calculator** (surveys needed to hit their install target, and what that's
worth): every answer is a qualifying question. Then an audit (our Installer MOT): an audit creates the
appetite for the fix. Other ideas: a break-even cost per appointment calculator, a grants guide for
installers, a survey-to-install benchmark report, a price-qualifying script, a no-show swipe file, a
lead-flow teardown video, a lead-flow quiz, a seasonal demand forecast. A long PDF nobody opens
qualifies nobody.

## 12. Cold, warm, hot and retargeting groups

Cold buys the hook, warm buys the trust, hot buys the offer. Move people down with retargeting, not
more cold spend.
- **Cold:** who it's for and the problem, no offer pressure. **Warm:** proof, how it works, "I've been
  burned before" answered. **Hot:** offer, guarantee, a real deadline, a direct call to action. (Copy
  for each: `ih-meta-ads-strategy` section 6.)
- Group people by what they did: video watchers; page visitors and form openers who didn't book;
  booked; booked but didn't show. **Never mix** a form opener with a no-show. About 150 people before a
  group is worth running.
- Video watch steps 25, 50, 75, 95%. Frequency 2+ is fine warm, a tiredness warning cold.

## 13. Budget, capacity and the season

- About **90% on what's proven, 10% on tests.** Inside the 90%: most to the main funnel, a fixed slice
  to retargeting and Hammer Them, webinars their own per-event budget. Never starve the winner to fund
  tests, never split evenly "to be fair". Scaling and test sizes: `ih-meta-ads-strategy`.
- **Fix the weakest step before scaling:** scaling multiplies what's broken.
- **Capacity runs out before money does:** demo slots and each installer's install capacity are the
  real limits. Add closers and onboard installers 3 to 4 weeks before raising spend.
- **December costs run about double.** Don't compare December with autumn or make structural decisions
  on December data.

## 14. Weekly numbers and tracking

- Every week, in funnel order: **cost per qualified lead, lead to demo, show rate, shows that buy, cash
  collected within about 30 days against spend.** Leading numbers weekly, revenue monthly. Impressions,
  reach and engagement don't pay salaries.
- Tags on every ad; hidden fields carry ad and campaign into the CRM; one dashboard with each step's
  rate and cost; cash per booked call per source.
- **Only qualified actions should teach Meta.** If every lead fires the same event, Meta finds more
  tyre-kickers. Check what each campaign optimises for before changing it.

## 15. Case studies

- Permission to use results goes in the client agreement up front.
- Capture a result the week it happens: one 90-second problem, action, result clip, used as an ad, a
  pre-call email and a slide in the demo.
- Match the case study to the prospect's size. One new filmed case study a month; use more of the ones
  that turn up in won deals.
- Figures only from FACTS.md; Brad's and clients' own words stay as given.

## 16. Team rules (Jeremy's ten, our wording)

1. Work out the cost-per-demo limit from cash per sale. 2. Fix the weakest step before scaling.
3. The sales team multiplies every pound of ads. 4. Only qualified leads teach Meta. 5. Read the trend
in December, not the week. 6. Leading numbers weekly, revenue monthly. 7. Renewals are the business.
8. Check the client before guaranteeing them. 9. Capacity runs out before money. 10. If it works,
don't touch it; one change at a time, and go back to the last version that worked if a change hurts.

## 17. A 90-day shape

- **Month 1, data and speed:** real counts and one numbers sheet; the 5-minute speed-to-lead routine;
  the confirmation page.
- **Month 2, conversion:** a big creative test round, the test structure, a regular webinar.
- **Month 3, scale:** winners up 10 to 30% a day while cost per demo holds; a second angle.
- Checkpoints: day 30 every step has a real count and first calls are under 5 minutes; day 60 show rate
  60%+ and lead cost heading to target; day 90 spend up 30 to 50% with cost per demo holding.

## 18. Checklist before a funnel goes live

1. A number tracked at every step: clicks, leads, demos booked, shows, sales.
2. The CRM is the source of truth, every step tagged by channel.
3. A first call within 5 minutes is staffed.
4. No-show rebooking and follow-up by objection built before launch.
5. An old-lead campaign exists for whoever doesn't buy.
6. The cost-per-demo limit is worked out from cash per sale.
7. Test money kept to 10%.
8. Meta's event fires only on qualified actions.
9. Every page matches the ad that feeds it.
10. 48 to 72 hours before the first read.

## 19. Checklist before a webinar

1. Registration page: headline, short form, proof, nothing else in the way.
2. Confirmation page with a short video and a one-click calendar add.
3. Reminders at 7 days, 3 days, 1 day, 4 hours, 1 hour, 15 minutes and at the start.
4. Value emails before it, not just reminders.
5. Tech check: platform tested, a backup platform, backup internet, slides saved in two places.
6. A full rehearsal with the real deck and timings.
7. The replay plan and the post-webinar emails loaded.
8. Ads 3 to 5 days out on a lifetime budget, off 1 to 3 hours before start.
9. The pitch rehearsed, the offer clear, the call to action on screen during the pitch.
10. A live attendance target (30%) and the numbers ready to read the next morning.

## 20. Figures Jeremy invented: never use as fact

His examples are illustrations. These came from him, not from us, and are not true for InstallrHub
unless `ih-video-ads/FACTS.md` says so: "£9,000 a month for 6 customers at £9,000 each", "£55k a
month", pay-per-appointment "£200" ("£180 bulk"), "£4-5k growth packages", retainers "£6,000 to
£10,000", "the webinar brings 30% of customers", a "Michael" who calls, a price range "£2,000 to
£10,000", example clients ("Dave in Leeds", "17 surveys last month", "an installer in Manchester"),
"6 installs to 20", "four years working only with installers", "limited slots", an "installer
community", and grant amounts (check the current figure on gov.uk before using one).

## 21. Where live numbers come from

- **Costs, leads and demos:** the Hub Performance page or `ad_report` (it also shows the current
  targets). Say which cost-per-demo measure you mean (section 1).
- **Show rate, cancellations, wins:** CRM events in the Hub (`hub_crm_events`, section 1).
- **What's running:** Meta, live. **What emails are live:** the Hub's nurture settings.
- **Approved claims for copy:** `ih-video-ads/FACTS.md`, which the team keeps current.
