-- InstallrHub winners: Hub Creative library ads ranked by what they actually did.
-- Read only. Run with the Supabase MCP (execute_sql). Change the three settings at the top.
--   window_days : how far back (default 90). Results end YESTERDAY (UK day), never today.
--   role        : 'all' (default: rank by demos, wherever the person came in), 'main' = demo-lead campaigns
--                 (Hydra, DTO, COLD), 'magnet' = webinar sign-ups, 'supporting' = TOF / MOF engagement
--                 (judge on hook rate and CTR, not leads). Compare cost per lead only within one role.
--   min_spend   : ignore anything that spent less than this (default £50).
-- leads = Meta conversions (what Ads Manager shows). demos = people whose sign-up came from that ad
-- (same rule as hub_ih_signup_ad: form fill_ad_id, else the site form's utm_content) and who then
-- booked a demo in the CRM (hub_crm_bookings kind 'demo'). hook = 3-second video views / impressions.
-- Identity is the Library design (creative_launches), never the Meta ad name. Meta-only ads with no
-- Library design show as "(not in the Library)": list their spend, don't judge them by name.
with cfg as (select 90 as window_days, 'all'::text as role, 50 as min_spend,
                    '6252dfdc-ba42-4f3a-b84d-558d4affc670'::uuid as ih),
perf as (
  select a.external_id ad,
         sum(i.spend_cents)/100.0 spend, sum(i.impressions) impr, sum(i.link_clicks) clicks, sum(i.conversions) leads,
         sum(coalesce((select sum((x->>'value')::numeric) from jsonb_array_elements(i.raw->'actions') x where x->>'action_type'='video_view'),0)) views3s,
         sum(i.spend_cents) filter (where i.date >= current_date-14)/100.0 spend_14d,
         sum(i.conversions) filter (where i.date >= current_date-14) leads_14d
  from ads_insights_daily i
  join ads_ads a on a.id = i.ad_id
  join ads_adsets s on s.id = a.adset_id
  join ads_campaigns c on c.id = s.campaign_id, cfg
  where i.client_id = cfg.ih and (cfg.role = 'all' or c.lead_role = cfg.role)
    and i.date >= current_date - cfg.window_days and i.date < current_date
  group by 1),
lib as (
  select distinct on (coalesce(l.meta_ad_id, aa.external_id)) coalesce(l.meta_ad_id, aa.external_id) ad, l.asset_id
  from creative_launches l left join ads_ads aa on aa.id = l.ad_id, cfg
  where l.client_id = cfg.ih),
ev as (
  select e.raw, lower(e.contact_email) email, e.occurred_at
  from sales_lead_intake_events e, cfg where e.occurred_at >= current_date - cfg.window_days),
signups as (
  select ev.email, case
    when ev.raw ? 'fill_ad_id' then ev.raw->>'fill_ad_id'
    when coalesce(f.tracking->>'ih_channel','') <> '' then f.tracking->>'utm_content'
    else coalesce(ev.raw->>'utm_content', ev.raw->>'UTM Content') end ad
  from ev left join lateral (
    select sf.tracking from site_form_submissions sf
    where ev.email <> '' and not (ev.raw ? 'fill_ad_id') and lower(sf.email) = ev.email
      and sf.created_at between ev.occurred_at - interval '10 minutes' and ev.occurred_at + interval '10 minutes'
    order by abs(extract(epoch from sf.created_at - ev.occurred_at)) limit 1) f on true),
demos as (
  select s.ad, count(distinct b.email) demos
  from (select distinct ad, email from signups where ad ~ '^[0-9]{10,}$') s
  join hub_crm_bookings b on lower(b.email) = s.email and b.kind = 'demo'
  group by 1)
select coalesce(c.title, '(not in the Library)') design, c.id asset_id, c.format, c.hook,
       count(*) ads, round(sum(p.spend)) spend, sum(p.leads) leads,
       round(sum(p.spend)/nullif(sum(p.leads),0)) cpl,
       coalesce(sum(d.demos),0) demos, round(sum(p.spend)/nullif(sum(d.demos),0)) cost_per_demo,
       round(100.0*sum(p.clicks)/nullif(sum(p.impr),0),2) ctr_pct,
       round(100.0*sum(p.views3s)/nullif(sum(p.impr),0),1) hook_pct,
       round(sum(p.spend_14d)/nullif(sum(p.leads_14d),0)) cpl_last_14d
from perf p
left join lib on lib.ad = p.ad
left join creative_assets c on c.id = lib.asset_id
left join demos d on d.ad = p.ad, cfg
group by c.title, c.id, c.format, c.hook, cfg.min_spend
having sum(p.spend) >= cfg.min_spend
order by demos desc, cost_per_demo nulls last, cpl nulls last;
