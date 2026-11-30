---
name: ih-ads-update
description: "Build the InstallrHub (IH) ads performance update for the team as a Claude Doc, in the fixed template Charlotte approved on 30 Nov 2026: results since the last update, the 7 and 14 day trend per strategy (cost per lead and cost per demo), what we're doing about each strategy and why, with ad thumbnails. Use when Charlotte says \"put the performance report together\", \"ads update\", \"performance update\", \"write up the IH ads\", \"update for the team\" or \"how are the IH ads doing, write it up\". InstallrHub only (not client ads, not Erin's Crew work)."
---

# InstallrHub ads update (team template)

One Claude Doc per update, titled **"InstallrHub ads update, <d Mon>"** (e.g. "InstallrHub ads update, 30 Nov").
Charlotte edits it and shares it with the team. The model to copy is the 30 Nov update:
https://claude.ai/artifact/RXqWuCisit5TfZB6YuRy1J (read it with the docs connector for the exact wording and shape).

Plain UK English, short sentences, **no em dashes**, no code words. Results end **yesterday** (UK). Every number comes
from the Hub (Supabase) or Meta, never guessed. Spend is fine here (internal team doc), never in client wording.

## 1. Find the last update and the period

- List artifacts (`Artifact action list`) and take the newest titled "InstallrHub ads update, ...". Its date is the
  **last update**. "Since last update" = the day of the last update to yesterday. "Before" = the same number of days
  just before it.
- Trend windows: **last 14 days** and **last 7 days**, both ending yesterday.
- Strategies = the live, non-webinar IH campaigns. On 30 Nov: **Hydra** (campaign "Hydra Lead Forms") and the
  **Video funnel** (campaigns "IH Video Funnel - Videos (25 Nov)" and "IH Video Funnel - Lead form (25 Nov)").
  Check `ads_campaigns` for IH (client 6252dfdc-ba42-4f3a-b84d-558d4affc670) in case a strategy was added or ended,
  and ask Charlotte which campaigns make up a new strategy. Webinar campaigns are left out unless she says.

## 2. Pull the figures (one query per window, Supabase MCP `execute_sql`)

Leads = lead-form leads in `meta_lead_events` (by the campaign's Meta id, UK date). A demo is counted for the lead
that booked it: `hub_ih_demo_bookings` with the same email, booked after the lead came in (any time up to now).
Spend from `ads_insights_daily`. Cost per lead = spend / leads, cost per demo = spend / demos booked.

```sql
with win(label,f,t) as (values ('14d','<yesterday-13>'::date,'<yesterday>'::date),('7d','<yesterday-6>','<yesterday>'),
  ('since','<last update>','<yesterday>'),('before','<before start>','<last update - 1>')),
camp(strategy,cname) as (values ('Hydra','Hydra Lead Forms'),('Video funnel','IH Video Funnel - Videos (25 Nov)'),('Video funnel','IH Video Funnel - Lead form (25 Nov)')),
sp as (select w.label, cp.strategy, round(sum(i.spend_cents)/100.0) spend
  from win w join ads_insights_daily i on i.date between w.f and w.t join ads_ads a on a.id=i.ad_id join ads_adsets s on s.id=a.adset_id
  join ads_campaigns c on c.id=s.campaign_id join camp cp on cp.cname=c.name
  where i.client_id='6252dfdc-ba42-4f3a-b84d-558d4affc670' group by 1,2),
ld as (select w.label, cp.strategy, e.lead_email em, e.received_at from win w
  join meta_lead_events e on (e.received_at at time zone 'Europe/London')::date between w.f and w.t
  join ads_campaigns c on c.external_id=e.campaign_id join camp cp on cp.cname=c.name),
agg as (select label, strategy, count(*) leads, count(*) filter (where exists (select 1 from hub_ih_demo_bookings b
  where lower(b.em)=lower(ld.em) and b.booked_at >= ld.received_at - interval '1 hour')) booked from ld group by 1,2)
select sp.*, coalesce(agg.leads,0) leads, coalesce(agg.booked,0) booked,
  case when agg.leads>0 then round(sp.spend/agg.leads) end cpl, case when agg.booked>0 then round(sp.spend/agg.booked) end cpd
from sp left join agg using (label,strategy) order by 2,1;
```

Also pull: who booked since the last update and from which ad (names, ad, ad set, demo date, went ahead / coming up /
no-show), the live ad sets with budgets and live ads (`ads_adsets` / `ads_ads`, or Meta), and for the video funnel its
video views and clicks. Targets: `ad_report { client: "6252dfdc-ba42-4f3a-b84d-558d4affc670" }` (on 30 Nov: £80 a lead,
£160 booked). Never count an ad's spend across ad sets.

## 3. What's booking demos (only when it changed or Charlotte asks)

Demos booked in the last 30 days, each person credited to the ad they first came in on (every earlier record:
`meta_lead_events`, `sales_lead_intake_events` fill_ad_id / UTM Content, `site_form_submissions`), webinar-first people
left out. Group by idea (e.g. Warm Homes Loan, the guarantee) and show the ads behind it as thumbnails.

## 4. What we're doing

From this session's work and the Hub change log (`hub_meta_changes`, campaign History). Per strategy: what changed
since the last update, what we're doing now and **why** in one line each (why an ad set stays the same, why a budget
moved, why an ad was switched off). If anything is unclear, ask Charlotte rather than guess. Text and headline
changes are not interesting to the team: leave them out unless she asks.

## 5. Thumbnails

Show ads as one picture strip per point (the ads behind a result, the new ads), never a list of ad names alone.
Images: the Hub Library (`creative_assets.files`, public bucket
`https://ozmyjrzleejbqxqphbut.supabase.co/storage/v1/object/public/creative-library/<path>`: `square.png`, or
`poster.jpg` for videos). Render the strip as HTML with Playwright (`/usr/bin/python3`, device scale 2): 230x288 tiles,
red "VIDEO" tag on videos, bold ad name and a one-line caption under each. Upload to the doc's artifact
(`Artifact publish asset:true url=<doc link>`), record each with the docs `create object:"blob"`, then embed
`![alt](blob/<id>)`. Uploads go in after the words.

## 6. The doc (Claude Docs connector)

Create the doc first (one `batch` with title, byline and a `pending` block per section), open it, then fill one
section per call. The template:

- **Lead (2 to 3 sentences):** the headline result since last update with its numbers, what we're doing this week, and
  the budget picture ("so overall Hydra stays at £300 a day").
- **1. Results since last update:** one line: "The last update was on <day date>. This compares the <n> days since
  then with the <n> days just before it." Then ONE table (Charlotte 30 Nov: "Hydra since last update / Hydra 3 days
  before" rows were unclear): columns = blank | "Before the last update (<dates>)" | "Since the last update (<dates>)" |
  a one-word verdict (Better, Worse, Same, First leads, Too early). Rows = **Strategy** cost per lead (with leads and
  spend in brackets), **Strategy** cost per demo (with demos in brackets), for each strategy. Then 3 to 4 bullets on who
  booked from which ad, and when the demos are. One line: how leads and demos are counted.
- **2. Trend:** one lead sentence (which way cost per lead and cost per demo are heading), then one table per
  strategy: rows Spend, Cost per lead (leads), Cost per demo (demos); columns Last 14 days | Last 7 days | Since last
  update, each with dates. A strategy younger than 14 days shows "Since it started". Close with the targets and that
  the newest cost per demo usually improves as recent leads book.
- **3. <Strategy>: what we're doing** (one section per strategy, Hydra first): a line on how the strategy works, what's
  booking demos (thumbnail strip), this week's change (thumbnail strip of new ads), then a budgets table: Ad set |
  Budget a day | Ads live | Why. Say plainly what stays the same and why.
- **4. Video funnel: what we're doing** (or the next strategy): a short table of its steps with budget and what each has
  done, and when we'll judge it.

End with a short line in chat and the link. Charlotte shares it herself.

## Rules that apply here

- Claims rules: `~/.claude/skills/ih-video-ads/references/claims.md`. Never a close rate, never our fee.
- Name clients and people only as they appear in the Hub (first name and company); this is internal.
- Thunderdome terms: Hydra 3 = the original with the proven winners; each new round is a copy aimed at the same people,
  winners off, new ads on; the original is never changed except its budget at go-live.
- AI pictures and video must look real and follow health and safety (see the "Real and safe" section in ih-video-ads).
