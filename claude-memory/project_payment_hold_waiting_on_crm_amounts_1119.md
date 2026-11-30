---
name: project_payment_hold_waiting_on_crm_amounts_1119
description: Payment hold (paid in full or Sales approved send) approved 19 Nov but NOT to be built until the CRM sends payment amounts
metadata:
  node_type: memory
  type: project
  originSessionId: fbf0dc76-87ab-44d3-91f6-48625b0e9e7b
  modified: 2026-11-19T08:03:00.114Z
---

Approved mock-up: /Users/charlotteharris/code/BLC/docs/mockups/payment-hold-1118.html (served by the "mockups" preview, port 8794). Rules: Not paid column + Begin now; first payment moves them on; nothing final (website go-live/handover/files, logo pack, Google/social hand-over, Take live, launch emails, marketplace order) until paid in full or a SUPER ADMIN ticks "Sales approved send" (any time in the build, covers the whole client, History line). Actions card button: window (who/why), card clears, the stepped-aside held task returns to its builder as priority with a note. No contact at all to a client who has paid nothing (questions may sit on the portal, but no emails/texts about them); sales do all contact. Every client made at Happy to join must be Not paid (Smart Energie 18 Nov was made unheld: no old prospect record). Picks: no money record = paid; payment plan up to date still held; weekly social posts not held; Ask sales = an email to sales (Charlotte 19 Nov).

**Why:** Charlotte 19 Nov: "hold this until we've got confirmation the amounts are coming through ... so there's minimal impact when we turn it on". hub_crm_money had 0 rows on 19 Nov; the CRM's money switch (HUB_MONEY_EVENTS) was waiting on the Hub deploy note (plan-crm-money.md step 9).

**How to apply:** before building, check hub_crm_money has live rows for current clients and ask Serafim whether the CRM backfill ran; only then build. Related: [[feedback_not_paid_holds_only_launch]].
