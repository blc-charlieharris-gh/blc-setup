---
name: project-jeremy-ai-knowledge-skills-1210
description: "Jeremy Haynes AI membership being cancelled; capture its know-how as IH skills (emails done 10 Dec, ads/strategy and social next)"
metadata:
  node_type: memory
  type: project
  originSessionId: 1ff2f060-6263-4105-85ea-e7b67a74cada
  modified: 2026-12-10T14:25:52.548Z
---

Charlotte is cancelling the Jeremy Haynes AI ("Jeremy AI") membership (10 Dec 2026) and wants everything learned from it turned into skills first.

- Emails: done 10 Dec as the `ih-installer-emails` skill (blc-setup/shared-agent-skills/skills, symlinked in ~/.claude/skills), built from his reviews of the no-booked-call, pre-call and post-demo sequences, with the before/after examples and the compare-page tool.
- Ads: done 10 Dec as `ih-meta-ads-strategy` (his full answer in its references/). Lesson: give him one clearly named measure; he read our £139 all-demos cost against new-lead cost and said the numbers didn't add up.
- Skills to build from Jeremy's answers: email (done), ads (done), strategy (done 10 Dec as `ih-funnel-strategy`; batch 5 funnels answers extend it, no separate funnels skill), social (done 10 Dec as `ih-organic-social`; its section 9 on client pages should also be pointed to from crew:crew-social in the Crew plugin, not done yet), funnels (done 10 Dec, added to `ih-funnel-strategy` sections 13-19), landing pages (done 10 Dec as `ih-landing-pages`; Hydra 30 Nov-9 Dec: 553 clicks, 17 leads 3.1%, 7 booked 1.3%), social media, ads, strategy, landing pages (new), funnels (new), and anything else he raises. Question batches 1-6 are in BLC/jeremy-questions-1210/questions-for-jeremy.md; she pastes one at a time and saves his answers there.
- Final step once all are sorted: collate every skill into one pack she can pass to the team so each person's Claude is upskilled (likely a Crew plugin in the blc-crew marketplace, so it installs and updates like the day skills; confirm the format with her then).

- Skill map (audited 10 Dec, no duplicates): ih-meta-ads-strategy owns judging, testing, winner rule, hooks, angles; ih-video-ads / ih-static-ads own making; ih-winning-ads owns picking from winners; ih-ads-update owns the team report; crew:client-ads owns client ads; ih-installer-emails owns emails; FACTS.md (in ih-video-ads) owns every figure. New skills (strategy, social, landing pages, funnels) must point to these, not repeat them; IH organic social sits beside crew:crew-social (client Facebook pages), not inside it. Audit also fixed stale rules: LJP 56% was still allowed in FACTS/claims/video skill (out since 23 Nov), winning-ads still said "30-minute demo".

**Why:** once the membership ends, his analysis is gone unless it's written down.
**How to apply:** when she pastes Jeremy output on ads, strategy or social, collect it into a skill the same way. Check his claims line by line, because his summaries overstated things (he said "30 to 50% shorter" when it was 6 to 16%, and said "every figure kept" when one went). When Brad decides on the email wording, update the skill's Status line. See [[project-ih-ads-plan-1207]].


**Finish plan (Charlotte 10 Dec):** each batch goes to Jeremy in its own chat. After the last batch: collate everything, ask Jeremy if anything else was missed, refine all the skills once more, then save to GitHub and share with the team. Not on GitHub yet (blc-setup uncommitted: 5 new skills + 4 edited ad skill files).

All 6 batches answered 10 Dec (batch 6 = ten rules + checklists, spread into each skill). Next: collate, ask Jeremy if anything else, refine, then GitHub and team share.

Refined 10 Dec after his ad copy answer: copy in ih-meta-ads-strategy s6 (+ lead form template s9); funnel skill rewritten as one evergreen file (19 sections); dated figures, what's live, invented figures and undecided ideas in ih-funnel-strategy/NOW.md. Team pack BLC/jeremy-questions-1210/team-pack.md. Left: GitHub branch for blc-setup + add to Crew pack.

10 Dec: each skill has a 'How this skill uses Jeremy AI' section. Team paste pack page https://claude.ai/artifact/NcpoqEYCjmH1eiSnE6v1wg (copy-all button, built by scratchpad pack/build.py into BLC/jeremy-questions-1210/skills-pack.html; private until she shares). blc-setup branch skills-jeremy-1210 pushed (worktree ../wt-skills-jeremy-1210, remove after merge). Not in the Crew plugin pack (that lives in the Hub repo crew-skills).

Later 10 Dec: PR #3 merged; NOW.md removed and all baked figures/targets stripped (branch skills-no-stale-data-1210, worktree ../wt-skills-no-stale-1210, remove after merge). Invented-figures list now ih-funnel-strategy s20, live sources s21.

10 Dec close: working folders precall-case-studies-1210 and jeremy-questions-1210 deleted (pack page source gone; rebuild from the skills if the pack needs updating). Branches and worktrees all tidied.
