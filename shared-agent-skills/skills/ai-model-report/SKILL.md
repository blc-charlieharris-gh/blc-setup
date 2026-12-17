---
name: ai-model-report
description: Charlotte's weekly report on the best AI models for making InstallrHub and client videos and pictures - what's new, what to use for each job, prices, and whether we have access, with a short tab for Erin. Use when /prime-project says the weekly AI model report is due, or when Charlotte asks for "the AI model report", "any new video models", "what's the best model for" or "is Seedance still the best". Report only - she decides on tests and Hub changes.
---

# Weekly AI video and image model report

Charlotte, 17 Dec 2026: "if you can give me a report each week, it just allows me to analyze. That's all I really
need. Then from there, we'll decide what we need to do for hub and tests."

**So this is a report and nothing else.** No test generations, no Hub changes, no skill changes and nothing sent to
Erin. Say what you'd recommend in the report, then stop. She decides.

Plain UK English, short, no code talk, no em dashes. Never look for, print or ask for keys.

## The report

One living doc, updated in place each week, never a new one:
https://claude.ai/artifact/2EQBX348fgjvLhSWXeVpQV (Claude Docs connector)
- **Report** tab: hers. **For Erin** tab: what Erin should use now.
- The date under the Report title is the date of the last report.
- It's her doc: read it first, and keep any edits, decisions and comments she has made.

## Steps

1. **Read last week's report**, including anything she filled in under Decision.
2. **What we have.** `compare_models` for video and image (connector installrhub-media), and how each model has been
   doing. Read only, with the Supabase connector:
   `select provider, model, status, count(*), max(created_at)::date, left(max(error),200) from hub_media_jobs where
   kind in ('video','image') and created_at > now() - interval '8 days' group by 1,2,3 order by 4 desc`
   A model that keeps failing is news. Being on the Hub's list doesn't mean it works.
3. **What changed on the two accounts.** Run `python3 check_models.py` in this folder: new, gone and repriced models
   on OpenRouter and the Higgsfield API. If it says it couldn't read a list, say so in the report. Never report that as
   no change.
4. **Is anything better for our jobs?** Look up what's new, and check the live rankings: Artificial Analysis (picture
   to video, words to video, pictures, editing) and Arena (the same, plus wording in pictures). Our jobs: people
   talking in our own voice file, realistic faces, B-roll from a picture or from words, static ads with exact wording,
   changing part of a photo.
   - Open the page a fact comes from. A search summary isn't a source.
   - Say when the evidence is from the seller, from one test, or missing.
   - Price every suggestion for a typical job in pounds, and say whether it's in the Hub, on our accounts but not in
     the Hub, or on neither.
5. **Update the doc.**
   - Change the date. Replace "What's new" with only what changed since the last report. If nothing matters, write
     "Nothing worth changing this week" and leave the rest alone.
   - Change the job table, the recommendations and the sources only where the facts moved.
   - For Erin tab: only models that are in the Hub and working now. Change it only if her advice changes.
6. **Save the lists:** `python3 check_models.py --save`, only once the doc is updated.
7. **Tell her** in a few lines: what changed, what you'd do about it, and the link. Sharing it with Erin is hers.

If she then asks for a test or a Hub change, show the price or the change first. When advice changes, the Hub's media
tips, the model notes in the Hub and the ih-video-ads skill all name models, so propose updating them together.
