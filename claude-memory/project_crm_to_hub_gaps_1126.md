---
name: project_crm_to_hub_gaps_1126
description: "What the CRM does and doesn't send the Hub (26 Nov): paid yes, amounts never, names/what they bought no; \"closed\" = won"
metadata:
  node_type: memory
  type: project
  originSessionId: 591b6ba3-60f2-4467-9ad0-183f1959de5c
  modified: 2026-11-26T16:25:45.669Z
---

State of the CRM -> Hub feed on 2026-11-26 (crm-events edge fn, hub_crm_events from 3 Nov):
- Sends daily: bookings, stage moves, new leads, deal_won (= paid, lifts the not-paid hold).
- Never sent: deal_money amounts (hub_crm_money has 0 rows), recorded sales ("Happy to join: £X sold"), company name / contact changes, what they bought at Happy to join.
- The live CRM's paid stage is "closed", not closed_won. Until crm-events v19 (#3737-ish, fix/crm-closed-is-won-1126) the Hub read it as a move back and churned Ezeco (Nisar Javed) the moment he paid; restored by SQL.
- Deals at Happy to join before 3 Nov never reached the Hub; Intrinsic eco energy + mac brook gas were added by SQL (held until paid).

**Why:** Charlotte wants to hear about name changes and what they bought ("I need to hear about it"); recorded sales are fine as they are.
**How to apply:** a client with a placeholder name ("(business name to confirm)") won't update itself: rename in the Hub. Name/purchase sync needs Serafim's side first (not yet asked). If a paid client drops off Manage clients, check hub_crm_deals.moved_back_to first. See [[project_payment_hold_waiting_on_crm_amounts_1119]] and [[project_no_hub_building_1126]].
