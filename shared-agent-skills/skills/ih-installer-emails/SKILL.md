---
name: ih-installer-emails
description: How to write, tighten and review InstallrHub (IH) emails to heat pump and solar installers (nurture sequences, pre-call, post-demo, no-booked-call, webinar, one-off broadcasts), built from Jeremy Haynes AI's reviews of our three main sequences (10 Dec 2026). Use whenever a session writes a new installer email or sequence, rewrites or "tightens" existing ones, reviews email copy, picks subject lines, or someone says "write an email", "new nurture sequence", "these emails are wordy", "tighten this", "Jeremy-style review" or "check this email".
---

# InstallrHub installer emails

How we write and tighten emails to installers. Built 10 Dec 2026 from Jeremy Haynes AI's reviews of
our three live sequences (no booked call, pre-call, post-demo), before the membership ended, plus
what held up when we checked his work line by line. If the person you're working with gives a rule
that contradicts this file, their words win: suggest updating this file.

Plain UK English, **no em dashes** (commas, colons or a new sentence).

**What's in this folder**
- `SKILL.md`: the rules (this file).
- `examples/`: all three sequences as they were on 10 Dec (`*-now.txt`) and Jeremy's rewrites with
  his reason for every cut (`*-jeremy.txt`). Read the pair for the sequence you're working on before
  writing anything for it.
- `tools/compare.py`: builds the side-by-side "now vs suggested" review page (red = taken out,
  green = added, words before and after, and a check for any figure or link that went missing).

**House style:** Brad signed off Jeremy's versions of all three sequences (`examples/*-jeremy.txt`);
they went live 10 Dec and are the model for new emails. Post-demo email 6 (the money email) is
switched off: Charlotte's call. Where InstallrHub stands right now (current figures, what's live, ideas not yet decided) is in
`ih-funnel-strategy/NOW.md`, dated; the rules here don't depend on it.

## How this skill uses Jeremy AI

In Dec 2026 Jeremy Haynes AI (an AI trained on Jeremy Haynes' direct-response methods) reviewed and
rewrote our three live sequences, email by email, with a reason for every cut, and gave seven lessons.
His rewrites and reasons are in `examples/*-jeremy.txt`, next to the versions they replaced. We checked
his work line by line: some of his claims didn't hold (his "30 to 50% shorter" was really 6 to 16%),
which is why section 8 says how to check any AI rewrite. Brad signed off his versions; this file turns
what held up into rules.

- **His benchmarks are industry norms**, used as targets to compare against, not proven for InstallrHub.
- **His examples are illustrations.** Any figure, client or offer detail in them is made up unless it's in `ih-video-ads/FACTS.md`; never copy one into real work as fact. The figures he invented are listed in `ih-funnel-strategy/NOW.md`.
- **Our rules sit on top of his.** Where they differ, Charlotte's and Brad's rules win and this file says so. Brad's and clients' own words stay as given.
- **The membership has ended**, so nothing new comes from him. Update this skill from our own results, not from memory of what he might say.

## 1. The one rule: one email, one job, said once

Jeremy's verdict on all three sequences was the same: structure was never the problem (the order, the
objections and the timing were all right), but most emails carried two or three ideas and then said
them again. Installers scan, they don't read: say it once, let it land, move on.

**One email, one job.** The best emails in all three sets did exactly one thing, and he barely touched
them: the "quick question" email (no booked call 5), the live dashboard email (post-demo 4) and
"closing the loop" (post-demo 9). Short and single-minded wins. If an email has two jobs, it's two
emails or one of the jobs goes.

Nearly every cut he made is one of these. Look for them in every draft:

1. **The recap paragraph.** A paragraph that sums up what the reader just read. "That's the whole
   game", "That's what a 10x looks like from the inside", "That's the difference between an enquiry
   and a sales opportunity". Cut it, the paragraph above already said it.
2. **The same fact three times.** Pre-call email 9 said "you keep the website, reviews, training and
   database" three times. Say it once, where it lands hardest (usually the end).
3. **Two paragraphs, one idea.** The same point from two angles (post-demo email 5: "we fix your
   website first" and "we fix your sales process" are both "we fix the foundations, not just ads").
   Merge them into one.
4. **Repeating an earlier email.** Email 2 re-explaining the mechanism email 1 gave. The reader has it.
   If two emails make the same point, keep it in the one whose frame suits it best (pre-call 7's
   "couldn't close one in fourteen" went because email 9's worst-case frame does it better).
5. **Previews of your own sequence.** "More on consistency tomorrow", "keep an eye on your inbox, over
   the next few days I'll...". The reader's next step is the link or the button, not your calendar.
   One exception: a first email can say in a line what's coming ("I'll send you one thing at a time
   from that page") when that sets up the whole sequence.
6. **Talking about the email.** "We've spent this whole email on the downside because...". Cut.
7. **Signposts.** "Here's the number that matters", "Short version". The figure carries itself.
8. **The same link line in every email.** "Everything from the demo is on your page" in emails 1, 2,
   4, 6 and 9. Keep the page link in the first and last, and let the middle emails link only to their
   own piece.
9. **Set-up around a good line.** Keep the line that lands, drop the lead-in ("Worth 20 minutes if
   you're still on the fence, because..." became just "Someone on there has almost certainly been in
   your exact position").
10. **Throat-clearing before a case study.** One clause for the background, then the result.
11. **Run-on sentences doing four jobs.** Split them. ("Close 1 or 2 which covers everything then we
    scale from there" became two clean sentences.)

Cutting these took the emails 6 to 16% shorter without losing a single case study, figure or link.
(Jeremy kept saying "30 to 50%". It wasn't: always measure.)

## 2. Lines that cost trust

- **Hedges read as doubt, not grace.** "We're not necessarily saying go with us. You may have spoken
  to other companies" was cut. Be direct.
- **Never blame a burned prospect.** "Even if it was entirely their fault, you signed the deal, so the
  review is yours to own" was cut as blame-shifting to someone who's already been burned. Keep the ask
  (sort your reviews), lose the blame.
- **Proof beats claims, every time.** "We're generating hundreds of qualified surveys every week" is a
  claim, and claims slow the reader down. A named result is proof (Brad's client going from 25 installs
  a month to 250). The strongest proof we have is the live client dashboard, because it can't be
  cherry-picked. When you have proof like that, get out of its way: link it, say what it shows in a
  line, stop.
- **Name-drops that interrupt.** The Q Smart / Spruce partnership paragraph in a day-one email was cut:
  at that stage the reader wants to know if the pipeline works, not which admin tools we partner with.
  Save it for the call.
- **Don't promise what doesn't happen.** "One of the team will give you a ring" stays only because the
  team really does ring everyone who fills in a form (Charlotte, 10 Dec). If a promise isn't true for
  every reader, cut it: a promised call that never comes is worse than none.

## 3. What to keep (and protect)

- **Every case study, figure and video link, exactly.** Jeremy cut around them, never through them.
  Brad's own words, case studies and stories stay as he gave them (see memory: Brad's words as given).
  Anything *we* add must come from `ih-video-ads/FACTS.md` and its claims rules (one results combo per
  client, no close rates (LJP 56% is out), never £ won next to weekly numbers or £ back per £1).
- **The most human line.** "They're probably sat on the sofa bored" was called the best line in its
  email. Concrete, a bit funny, sounds like Brad. Keep lines like this.
- **A real question the reader can answer in a word.** No-booked-call email 5 ("Is there a better time
  to catch you? Or is there something I haven't explained properly?") was the best email in that
  sequence: short, personal, an easy out, "just reply with a word or two".
- **Numbered questions** they can take into the call (pre-call email 8).
- **The best line, in the best place.** "This is the one that's actually happened to you, isn't it?"
  and "Standing still is the most expensive option on the table" were left exactly where they were.
- **A graceful exit in the last email.** "If not, genuinely no hard feelings, and everything I've sent
  over the past week is yours to use." / "If it's a yes or a not yet with a date on it, tell me."
- **Show, don't claim.** The live client dashboard email (post-demo 4) was called the strongest in its
  sequence because it gets out of the way of the proof.

## 4. Subject lines

- **Lowercase, no punctuation, under nine words, like a person sent it.** Jeremy made every subject
  lowercase and said this wins split tests. (Exceptions he kept on purpose: the brackets in "quick
  question (reply welcome)" and the comma in "real numbers, right now".) We haven't tested that ourselves yet: if Brad takes it on, try it on one sequence and
  check the open rates before rolling it everywhere.
- **Name the fear in the reader's own words.** "The worst case, in full" (reads like a legal document)
  became "what happens if this doesn't work". Nobody searches their inbox for a legal document, they
  search for their actual worry.
- **Shorter beats clever.** "you've probably been burned before", "what this costs", "the £25 lead vs
  the homeowner ready to buy".
- **The strongest ones he picked:** "quick question (reply welcome)" (keep the brackets, they say a
  reply is wanted), "last one from me" and "closing the loop" (they promise an exit), "real numbers,
  right now" (the comma does work).

## 5. Sequence shape

- **No booked call** (6 emails: straight away, 4h, 1 day, 3, 5, 6 days): give them what they asked
  for, frame the problem (cheap leads vs buyers), consistency, proof plus the guarantee, ask why they
  haven't booked, exit.
- **Pre-call** (10 emails between booking a demo and the call, timed back from the call): confirm and
  set up, then one worry per email (lead quality, scaling, burned before, first month, costs, worst
  case), ending with "we'll be starting shortly".
- **Post-demo** (9 emails over 21 days: within an hour, day 2, 4, 7, 10, 12, 14, 17, 21): each one
  walks them back to one part of their personal page (guarantee, worst case, live dashboard, how we're
  different, money, first 30 days, proof, close the loop).
- Jeremy left every timing ladder as it was.
- **Money gets its own email, and it doesn't wait.** His view on post-demo email 6 (switched off now):
  money is the one worry that grows with time, and an email that explains how payment works without
  giving a price is right at day 12. Brad's call.
- **Stop triggers fire on the event, not the next send.** Someone who books on day 2 must never get
  "we haven't managed to speak" on day 5, and someone who signs on day 5 must never get the onboarding
  walkthrough. The copy is only as good as the automation under it. The Hub's nurture-run checks for a
  booking before every send, so the no-booked-call emails stop in time; check the stop rule for any new
  sequence before it goes on.

## 6. Measuring

Jeremy's targets: 40 to 60% opens per email.
- One email below 40%: suspect its subject line first, not the body.
- Every email sitting around 20%: that's deliverability (spam folder, sender reputation), a completely
  different fix. Don't rewrite copy that isn't the problem.
Check opens per step in the Hub before rewriting anything.

## 7. Our fixed parts

- From Brad, signed "Brad Clark / InstallrHub". The button wording is "Book your free strategy call".
- Merge fields: `{{first_name}}`, `{{call_time}}`, `{{call_with}}`, and post-demo page links
  `{{link:after-your-demo#anchor}}` (fills in each person's own page; `#rebook` only shows when the
  follow-up calendar is on, so don't link to it).
- These emails send from the Hub (`nurture_sequences` / `nurture_steps`), not the CRM.
- Going live: a merge-to-run PR with a guarded update per step (`where ... and md5(body_html) =
  '<current md5>'`, so a later edit is never overwritten). Claude has no Supabase write access.

## 8. Reviewing a draft (or anyone's rewrite)

1. Read the draft against section 1, then sections 2 and 3. For each email, write the reason in one
   line ("Cut: ... Keep: ...") the way the examples do. That reason is what Brad reads.
2. Never trust an AI reviewer's own summary. What we found when we checked Jeremy line by line:
   - He said every email would be "30 to 50% shorter". The real figures were 6 to 16%.
   - He said every figure was kept, but post-demo email 8 lost "20 minutes".
   - One "tighter version" (post-demo email 7) was word for word the original.
   - He changed things he didn't mention: lowercase subjects, a removed line in pre-call email 6,
     list numbers dropped.
3. So always build the compare page and read the diff:
   - Put each sequence's current text in a file (header, then emails split by `==========`, each
     `EMAIL n  (when it sends)` / `Subject: ...` / body).
   - Put the suggested text in a second file (emails split by `@@@`, each `EMAIL n` / `Cut: reason` /
     `Subject: ...` / body).
   - List them in `tabs.json` (key, label, who gets it, the two files, notes for the "Worth a look"
     box), then run `python3 tools/compare.py <folder with tabs.json and compare-shell.html>`. It
     writes `index-compare.html`. Serve it on localhost (not file://) to look at it, and publish it as
     an artifact to send to Brad.
4. Copying a sequence out for review: take the live text from `nurture_steps` (strip HTML, show links
   as `[link to their ...]`), add a short header saying who gets it, when, what stops it, and "keep the
   case studies, figures and links exactly", and copy with `LANG=en_US.UTF-8 pbcopy`.

## 9. Checklist before an email goes to Brad

- One job, one idea, said once. No recap, no preview, no signpost, no talk about the email.
- No repeat of an earlier email in the sequence.
- Every figure from Brad or FACTS.md, every link working, merge fields spelt right.
- A clear next step (the button, a reply, the page), and only one main one.
- Lowercase subject in the reader's own words.
- No hedges, no blame, no promise the team doesn't keep.
- No em dashes, UK spelling.

**Before a whole sequence goes live, also:**
- Value is in the email itself, not only behind a click.
- Each email is timed to the step it serves (the booking-to-demo gap, the post-demo window).
- Reads like a person wrote it, from a real sender name (Brad).
- Unsubscribe and sender details work; a test send checked on a phone.
- Opens tracked: 40 to 60% is the bar, about 20% means deliverability.
- Decide what happens after the last email to people who never opened or clicked.
