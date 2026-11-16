---
name: project-ih-reporting-rules-1111
description: InstallrHub reporting rules Charlotte set 11-11/11-12 - TOF in DTO cost, MOF in no cost, brought in vs converted, follow_up after close = lost, Analytics merged into KPIs
metadata:
  type: project
---

InstallrHub reporting rules (Charlotte, 11 and 12 Nov 2026), built in #3474, #3475, #3506:
- TOF spend counts in the DTO campaign it feeds (`ads_campaigns.feeds_campaign_ids`, client card). MOF retargeting feeds nothing and counts in NO cost ("for when they already are a lead or booked call"). `shareAwareness` / `splitSpend.unsharedSpend` in src/lib/b2bAppointments.js.
- Show both what brought someone in (ad credit) and what converted them (booked direct / after our email or text, 7-day click rule / by sales team).
- GHL is not used for InstallrHub: any report reading only `sales_appointments` is wrong after 2 Nov; CRM bookings are `hub_crm_bookings`.
- A CRM deal moved closed -> follow_up = lost ("its gone backwards"). Broads Electrical (won 6 Nov £6,200, follow_up 9 Nov) is out of KPIs; `hub_crm_deals` still says won, so the two disagree: she was checking the CRM (13 Nov).
- Analytics is part of KPIs (/ih-kpis?tab=..., /ih-analytics redirects); both count NEW people only (first-ever entry in the dates). Hub broadcast links (`utm_content` bc-...) are our list, not outbound.
- Webinar report: calls and closes stop at the next webinar for people who signed up to it.

**Why:** she said the data must be accurate to be trusted ("i cant trust data that is wrong").
**How to apply:** any new InstallrHub figure follows these rules; check Performance, Dashboard, KPIs and the webinar report agree. See [[reference-ih-cost-per-discovery-demo]].
