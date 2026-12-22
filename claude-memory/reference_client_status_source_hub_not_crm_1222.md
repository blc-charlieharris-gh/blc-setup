---
name: reference_client_status_source_hub_not_crm_1222
description: Client live/paused/churned/onboarding lives only in the Hub (client_onboarding.status); the CRM only knows bought or not and copies the Hub's status for telesales
metadata:
  type: reference
---
The CRM has no live/paused/churned field: its business card only says "Already a client" / "Was a client", and its stage "closed" covers every buyer, marketplace credit top-ups included (~145 businesses). The CRM's telesales list takes each client's status from the Hub (`_shared/crmTelesales.js` teleStatus: churned/archived first, then Live or Paused-with-Open-for-telesales = active, Paused, else onboarding).

So an audit of statuses = check `client_onboarding.status` against real signals: ad spend (`ads_insights_daily.spend_cents`, joined via `clients.company_id`), telesales bookings (`hub_crm_tele_bookings`), and the Open for telesales tick. `clients.is_active` is an ads-side switch and is wrong for many churned clients: never use it as status. CRM buyers missing from the Hub are almost all marketplace (`origin` top_up), which is right.

22 Dec audit: every CRM retainer sale since Nov was linked to a Hub card. See [[reference_retainer_client_coding_inconsistent]], [[project_open_for_telesales_paused_1207]].
