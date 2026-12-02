---
name: project-package-surveys-valued-200-1202
description: "Marketplace profit values surveys with no known price (Growth/Brand package) at £200 each; RSS order left at Brad's 8 on purpose"
metadata:
  node_type: memory
  type: project
  originSessionId: 29da88dc-49aa-48f0-9869-9192b20d62ae
  modified: 2026-12-02T11:48:51.593Z
---

2 Dec 2026, Charlotte: where we don't know what a client paid for their surveys (e.g. surveys included in a Growth or Brand package: Core Electrics, Infused Solar, EcoHeat, Renewable energy service), the Dashboard's profit and return use £200 a survey as what we charged. The Hub already does this (blank amount_gbp = £200, SURVEY_PRICE_GBP in lib/marketplacePerformance), so no change was made.

Renewable Sales and Service: bought 20 (£1,800 + £1,800), 13 delivered (11 in the Hub plus 2 Brad gave outside it), 7 left. Brad cut the second survey_orders row to 8 so "left" reads 7; leave it that way (price reads £200 not £180, accepted).

**Why:** no CRM cash figures reach the Hub yet ([[project_crm_cash_paid_pending_1130]]), so every amount is what was typed on the order.
**How to apply:** don't flag package clients' profit as wrong or suggest removing them from the total; don't "fix" RSS's order back to 10.
