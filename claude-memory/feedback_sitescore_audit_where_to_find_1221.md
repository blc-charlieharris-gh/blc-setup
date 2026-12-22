---
name: sitescore-audit-where-to-find
description: "A client's SiteScore audit is real even when the brief's link only shows \"your audit is in your portal\"; read it from hub_site_audits"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 17d384fd-247e-4924-a51c-4cf1f2ce1999
  modified: 2026-12-21T08:29:34.181Z
---

When a website research brief gives a SiteScore link (crew.installrhub.com/sitescore/<slug>/), the audit exists. The link now only shows "Your audit is in your InstallrHub portal", and the audit is not on the client card or the Hub's Audits page (that page is prospects only). Never tell Charlotte "no audit found".

**Why:** 21 Dec 2026, Solar Air UK: I reported the audit as missing and nearly saved research with "no SiteScore audit exists". She said several sessions had got this wrong.

**How to apply:** read-only SQL: `select content_path from hub_site_audits where slug = '<job slug>'` (or by company_id). Open `https://crew.installrhub.com` + content_path (a .json file) in the browser pane: it holds the score, scorecard, every finding and the promised new design. Carry each finding into the research's "sitescore" list. A client can have an audit without having bought "siteAudit".
