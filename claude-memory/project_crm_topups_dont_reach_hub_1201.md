---
name: project-crm-topups-dont-reach-hub-1201
description: CRM sends no deal_won for top-up deals on existing clients, so Marketplace top-ups never become Hub survey orders; Serafim asked to send them (1 Dec)
metadata:
  type: project
---

1 Dec 2026: RSS (Renewable Sales and Service Solutions Ltd) top-up of 10 surveys won in the CRM at 08:50 never reached the Hub: crm-events got no request at 08:50 or at Serafim's 10:10 "cancel undone", only Brad's 09:54 deal_cancelled. Order added by SQL. The Hub's linking was fine (prospect converted_company_id points at RSS Ltd); I first wrongly blamed the blank primary contact.

**Why:** since 24 Nov orders come only from CRM wins ([[project-crm-orders-live-gates-booking-1124]]), so any top-up the CRM doesn't send has no way in.
**How to apply:** DONE 1 Dec: Serafim ships isTopUp on wins; Hub fixed (crm-events v21 crmRejoinPatch won-after-cancel, hub-action-alerts v92 winAlreadyOrdered by CRM event). Not yet seen: a real top-up end to end. History of the fix: won after cancel should revive the deal (crmRejoinPatch only handles Happy to join; a test asserts won does not), and crmWonSurveyOrders' 30-day same-size dedupe would drop a second 10-pack. Check edge logs for crm-events requests before saying "the CRM sent it".
