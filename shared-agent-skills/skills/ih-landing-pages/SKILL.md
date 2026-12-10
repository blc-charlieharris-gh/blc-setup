---
name: ih-landing-pages
description: How to build, review and test InstallrHub (IH) landing pages for installers (the /strategy-call ad page, book-demo, thank-you and before-your-call pages) and the homeowner lead pages we make for installer clients. Built from Jeremy Haynes AI's landing page answers (10 Dec 2026) and checked against Charlotte's page rules. Use whenever a session plans, words, reviews, speeds up or tests a landing, booking, thank-you or confirmation page, writes page headlines or form questions, or someone says "landing page", "strategy call page", "thank-you page", "before your call page", "page conversion", "page speed", "form questions" or "Jeremy's landing page rules". A client's whole website is crew:crew-website.
---

# InstallrHub landing pages

Learned from Jeremy Haynes AI (Dec 2026) under Charlotte's page rules; his full answer, word for word, is
in `references/jeremy-landing-pages-1210.txt`. Live numbers (costs, show rate, what's running) are never kept in a skill: look them up fresh each time in the Hub (Performance page or `ad_report`), Meta and the CRM events. If the person you're
working with gives a rule that contradicts this file, their words win: suggest updating this file.

Plain UK English, **no em dashes**. Where this skill touches others: funnel numbers and what to fix
first are `ih-funnel-strategy`; ads are `ih-meta-ads-strategy`; emails are `ih-installer-emails`; a
client's whole website is `crew:crew-website`. Figures only from `ih-video-ads/FACTS.md`.

## How this skill uses Jeremy AI

In Dec 2026 we asked Jeremy Haynes AI (an AI trained on Jeremy Haynes' direct-response and funnel
methods) eleven questions on landing pages. His answer is kept word for word in
`references/jeremy-landing-pages-1210.txt` (page order, headline formulas, form questions, proof,
video, thank-you pages, speed, conversion, testing, homeowner pages, common mistakes). The page
checklist came from his final answer (`ih-funnel-strategy/references/jeremy-final-1210.txt`). This file
turns them into rules, under Charlotte's page rules in section 0.

- **His benchmarks are industry norms**, used as targets to compare against, not proven for InstallrHub.
- **His examples are illustrations.** Any figure, client or offer detail in them is made up unless it's in `ih-video-ads/FACTS.md`; never copy one into real work as fact. The figures he invented are listed in `ih-funnel-strategy` section 20.
- **Our rules sit on top of his.** Where they differ, Charlotte's and Brad's rules win and this file says so. Brad's and clients' own words stay as given.
- **The membership has ended**, so nothing new comes from him. Update this skill from our own results, not from memory of what he might say.

## 0. Charlotte's rules come first

From her feedback (25 Nov, 2 Dec), these win over anything below:
- **Ad landing pages are simple.** She called earlier ones "too fancy". Thank-you and before-your-call
  pages can be rich: that's where we warm installers up.
- `/strategy-call`: the headline follows the ad clicked (`?h=` keys in `js/strategy-call.js`), echoing
  the ad, never copying it word for word; the green sticker line stays short so it doesn't wrap on a
  phone. The button there is "Get your free demo" and opens the form as a pop-up (her choice, 2 Dec).
- Headlines: a small line then a large line, no orphan words.
- Guarantee: "in writing", never mention refunds.
- Only real Hub assets and real client proof. No weak client brands.

## 1. Page order (booking page)

1. **Above the fold, on a phone too:** headline, sub-headline, the button and form. Always.
2. A short founder video (1 to 3 minutes).
3. What we do, said simply.
4. Proof: one strong result near the top, then 2 or 3 case studies.
5. Objections answered (the live results page, installrhub.com/inside, fits here).
6. The button again at the bottom.

Keep the form on the page (or a pop-up on it), never on a second page: every extra page loses people.

## 2. Headlines

Name the buyer in their words and say the outcome. "Grow your installation business today" filters
nobody. Jeremy's 10 formulas are in the reference file; good ones for us lean on **price-qualified**
(our real difference) and on survey capacity. His "6 installs a month to 20" and "20 minutes" are his
examples: check against FACTS.md and the real call length before using them. The headline is the first
thing to test on any page.

## 3. Form questions

- A short form, then booking, in one flow (what we do).
- Up to three kinds of qualifying question: **money** (can they take on more installs), **situation**
  (installs a month now), **timing** (ready to start in 30 days). One money and one capacity question is
  often enough.
- Never "did you watch the video?" or "will you actually turn up?": they make us look amateur.
- Better 15 good leads than 40 poor ones for the same spend.

## 4. Proof

One strong result above the fold, case studies after "what we do", a real number beside every claim,
logos only with context. Put proof next to the objection it answers (a testimonial next to the
guarantee). No logo walls, no eight case studies in a row. More than about three videos on a page:
use picture thumbnails for speed.

## 5. Video on a booking page

1 to 3 minutes: who it's for, what happens on the call, one proof point, then the form. Never a long
sales video in front of the calendar (play rates fall to about 8% on long pages).

## 6. Thank-you and before-your-call pages

Show rate is won or lost here. In order: a short video on what we'll cover, how to accept the calendar
invite (a phone screenshot on phones, a desktop one on desktop), what to have ready, one client result,
one objection video. Never just "thanks, check your email". A rich post-call page (videos on the guarantee, payments,
first 30 days, common questions) is the model for the pre-call one. Every thank-you page offers next
steps (a lead magnet, a webinar replay), never a dead end.

**Cancellations:** an automatic rebook flow on the day someone cancels; a cancelled demo not rebooked
is paid for twice.

## 7. Speed and phones

Check with Google PageSpeed Insights: page shows its main content in under 2.5 seconds, reacts in under
100 milliseconds, nothing jumps around as it loads (layout shift under 0.1). On a phone, headline,
button and form visible without scrolling. Jeremy calls this the cheapest win on the list.

## 8. Is the page the problem?

Leads divided by link clicks for the same dates:
- **Under 3%:** the page or form is the job, not the ads.
- **Over 3%:** the lead cost is an ads job (creative and targeting).
- Booked calls should be **3 to 5% of link clicks**.

For a Meta instant form there's no page: link clicks include form opens and other clicks, so read the
form's own opens figure; a good form turns 20 to 40% of opens into leads (form template:
`ih-meta-ads-strategy` section 9). Check it live in Meta and the Hub for the dates you're judging.

## 9. Testing pages

One change at a time, in this order: structure, headline, video, form length. If a page is weak, first
try the short version (headline, video, form, nothing else). Run until each version has enough
bookings to compare, weeks not days on our volumes. Never judge on a handful of leads.

## 10. Homeowner pages for installer clients

- A lead page, not a booking page. It sells **the survey**, not the system.
- Order: outcome headline in the homeowner's words, what happens after they enquire, the form, how it
  works, proof from their real installs, cost and disruption answered, the button again.
- Form: **postcode first** (kills out-of-area leads), property type, current heating, owner or not,
  when they want the work, phone number.
- Trust: MCS, real photos of their own jobs with the town, their real guarantee terms, grant facts
  stated accurately and current, a named person. No fake countdown timers.
- Good pages turn 20 to 50% of clicks into leads; under 20%, look at the headline and proof at the top
  first.
- Claims are the client's to confirm; their site build follows `crew:crew-website`.

## 11. Checklist before a page goes live

1. Headline names who it's for and the outcome in their words (and follows the ad's `?h=` key).
2. Form or its button above the fold, qualifying questions set.
3. Real proof near the form, not buried.
4. Video 1 to 3 minutes, quick to start, captions on.
5. Page matches the ad's promise.
6. PageSpeed passes, phone checked first.
7. Thank-you page says what happens now, who calls and when.
8. A test submission: the Meta event fires and the Hub/CRM shows the right source.
9. The whole form tried on a real phone.
10. A change log from here: one change at a time.
