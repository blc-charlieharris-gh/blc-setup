---
name: project-open-for-telesales-paused-1207
description: "Open for telesales tick works for Paused clients (Madola); before 12-07 the tick only reached the CRM link (practice mode), real gate = companies went_live_at/paused_at"
metadata:
  node_type: memory
  type: project
  originSessionId: bbf463da-41aa-4e9c-92e0-5b16e7c94858
  modified: 2026-12-07T16:17:15.885Z
---

7 Dec 2026 (Madola not continuing, but telesales should still pass them leads; kept Live they showed up all over the Hub).
Built (merged, run on merge): the Open for telesales tick shows on Paused cards too. Paused + ticked keeps the company row
live (hub_status_to_company leaves paused_at empty, trigger now also fires on checklist), the Hub still shows Paused,
the Telesales page lists them as live (also Onboarding + ticked). Any status change clears the tick (BEFORE trigger
client_onboarding_status_clears_telesales + useClientOnboarding).

Found on the way: the tick only reached the sales CRM through the client-settings link (crm_tele_settings_mode =
practice), so for real clients who telesales can book is decided by companies.went_live_at / paused_at. An Onboarding +
ticked client still has went_live_at empty, so the Onboarding tick may not reach real booking yet: not tested live.

**Why:** Charlotte wanted the already-built tick to just work, without Serafim building anything.
**How to apply:** "keep a client open for telesales" = Paused + tick (not Live). Next step for Madola: Paused, then tick.
Related: [[project-crm-orders-live-gates-booking-1124]].

**17 Dec 2026:** Charlotte said three marketplace clients had been ticked by misunderstanding. A client still owed surveys
while ads are off (Christmas) should be LIVE with campaigns paused, not Paused + tick ("the status was what needed changing,
not the tick box"). Cozy Home was set Live; Core Electrics and Renewable Sales and Service unticked (all surveys used).
My Energy Care stays Paused on purpose. The tick never comes off by itself when the order is used up (only on a status
change), so an Actions card now asks to untick it (PR 4055). Check surveys left before ticking anyone.
