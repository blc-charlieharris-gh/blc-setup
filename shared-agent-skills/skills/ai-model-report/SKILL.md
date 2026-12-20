---
name: ai-model-report
description: Charlotte's weekly report on the best AI models for making InstallrHub and client videos, pictures and ad copy - what's new, what to use for each job, prices, and whether OpenRouter, Higgsfield and the Hub have each one, with a short tab for Erin. Use when /prime-project says the weekly AI model report is due, or when Charlotte asks for "the AI model report", "any new video models", "what's the best model for" or "is Seedance still the best". Report only - she decides on tests and Hub changes.
---

# Weekly AI model report (video, pictures and text)

Charlotte, 17 Dec 2026: "if you can give me a report each week, it just allows me to analyze. That's all I really
need. Then from there, we'll decide what we need to do for hub and tests."

**So this is a report and nothing else.** No test generations, no Hub changes, no skill changes and nothing sent to
Erin. Say what you'd recommend in the report, then stop. She decides.

**Recommend, never limit** (Charlotte 20 Dec 2026: "we shouldn't be limiting models that me or Erin could use"). The
report says which models are best for each job. It never says a model shouldn't be available to them.

Plain UK English, short, no code talk, no em dashes. Never look for, print or ask for keys.

## The report

One living doc, updated in place each week, never a new one:
https://claude.ai/artifact/2EQBX348fgjvLhSWXeVpQV (Claude Docs connector)
- **Report** tab: hers. **For Erin** tab: what Erin should use now.
- The date under the Report title is the date of the last report.
- It's her doc: read it first, and keep any edits, decisions and comments she has made.

## Steps

1. **Read last week's report**, including anything she filled in under Decision.
2. **What we have.** `compare_models` for video, image and copy (connector installrhub-media), and how each model has been
   doing. Read only, with the Supabase connector:
   `select provider, model, status, count(*), max(created_at)::date, left(max(error),200) from hub_media_jobs where
   kind in ('video','image','copy') and created_at > now() - interval '8 days' group by 1,2,3 order by 4 desc`
   A model that keeps failing is news. Being on the Hub's list doesn't mean it works.
3. **What changed on the two accounts.** Run `python3 check_models.py` in this folder: new, gone and repriced models
   on OpenRouter (video, pictures and text) and the Higgsfield API. If it says it couldn't read a list, say so in the
   report. Never report that as no change.
4. **Is anything better for our jobs?** Artificial Analysis is the core source (Charlotte 20 Dec 2026). Open these every
   week, in the browser pane:
   - https://artificialanalysis.ai/leaderboards/models : the main one. It ranks text models only (score, cost, speed), so
     use it for ad copy, scripts and the Hub's own writing. The same model is listed at several effort levels: compare
     like with like. Its score is for reasoning, not for how well a model writes ads, so say that when recommending one.
   - https://artificialanalysis.ai/video/arena and https://artificialanalysis.ai/image/arena : video and pictures. The main
     page doesn't cover these.
   Then Arena as a second opinion (the same, plus wording in pictures). If a page won't open, say so in the report.
   Our jobs: people talking in our own voice file, realistic faces, B-roll from a picture or from words, static ads with
   exact wording, changing part of a photo, ad copy and scripts. The Hub also writes with text models by itself (call
   summaries, the MOT plan): find them with `git grep -nE "const MODEL" origin/main -- supabase/functions` in the Hub repo.
   - Open the page a fact comes from. A search summary isn't a source.
   - Say when the evidence is from the seller, from one test, or missing.
   - Price every suggestion for a typical job in pounds.
5. **Can we use it?** For every model you recommend, and everything in the top 10 of those pages, run
   `python3 check_models.py --find "<name>" "<name>"`, then check `compare_models`. Put a short table in the report:
   model, best for, OpenRouter (yes or no), Higgsfield API (yes or no), in the Hub, what it needs. "What it needs" is one of:
   - **Nothing, ready to use:** `compare_models` with `search` finds it. The Hub takes every model OpenRouter or Higgsfield
     sells (built 20 Dec 2026), so new ones need no switching on.
   - **Worth recommending:** usable already, and good enough to add to our recommended list. A small Hub change, on her yes.
   - **Listed, but refused:** Higgsfield sells it but refuses our account. `--find` shows
     `contact_sales` for these (MAGI-2, Dec 2026): Higgsfield has to open it for us.
   - **Not available to us yet:** neither has it. Check again next week.
   If `compare_models` has no `search`, that Hub change isn't live yet: say so, and that the model needs it.
   Names differ between sites, so match the exact version: "not listed" can mean a different spelling. Being listed means
   the provider sells it, not that it has worked for us: only say it works if the Hub's jobs show it.
6. **Update the doc.**
   - Change the date. Replace "What's new" with only what changed since the last report. If nothing matters, write
     "Nothing worth changing this week" and leave the rest alone.
   - Change the job table, the recommendations and the sources only where the facts moved.
   - For Erin tab: only models that work for us now. Change it only if her advice changes.
7. **Save the lists:** `python3 check_models.py --save`, only once the doc is updated.
8. **Tell her** in a few lines: what changed, what you'd do about it, anything worth adding to our recommended list,
   and the link. Sharing it with Erin is hers.

If she then asks for a test or a Hub change, show the price or the change first. When advice changes, the Hub's media
tips, the model notes in the Hub and the ih-video-ads skill all name models, so propose updating them together.
