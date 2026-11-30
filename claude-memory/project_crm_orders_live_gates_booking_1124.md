---
name: project-crm-orders-live-gates-booking-1124
description: Marketplace survey orders come from the CRM win only (Growth/Brand package = 10 surveys); Hub Live/Paused already decides who telesales can book via went_live_at/paused_at triggers
metadata:
  node_type: memory
  type: project
  originSessionId: b5b6f605-9df3-4a38-ba4e-e6fc2510cc96
  modified: 2026-11-24T17:06:22.929Z
---

24 Nov 2026 (EcoHeat Live but invisible to Brad, cause = no survey order): survey orders come ONLY from the won CRM deal (_shared/crmWinOrder: Marketplace line = its qty + price; "Brand package" line with no Retainer = the Growth package, 10 surveys, no price). The picker no longer has "What they paid". The order and direct booking switch on at the win (hub-action-alerts, 5 min); Live is refused without an order (#3698).

Who Brad can book is ALREADY decided by the Hub board: DB trigger hub_status_to_company copies client_onboarding.status onto companies (Live sets went_live_at and clears paused_at, Onboarding clears went_live_at, Paused/Churned set paused_at), and companies_direct_booking_waits_for_hub keeps went_live_at empty when direct booking switches on while onboarding.

**Why:** I wrongly added #3699 (booking waits for Live) and nearly shipped "switch direct booking off when not Live", which would also have cut onboarding clients' portal booking/availability pages (installer-leads-availability needs isBookableCompany). Undone 24 Nov (branch booking-at-win-again-1124). Charlotte was confused by the back-and-forth.
**How to apply:** before claiming who telesales can see, check went_live_at/paused_at and those triggers, not direct_booking alone. Never toggle direct_booking to hide a client. Related: [[project-direct-booking-code-bug-1123]], [[feedback-whole-impact-before-any-change]].
