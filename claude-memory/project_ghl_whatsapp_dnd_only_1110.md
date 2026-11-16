---
name: project-ghl-whatsapp-dnd-only-1110
description: From 10 Nov GHL is only told WhatsApp DND; app texts all go via Twilio; re-subscribes go both ways with the CRM behind crm_person_optin_mode
metadata:
  node_type: memory
  type: project
  originSessionId: 371fa5bf-83de-4b2c-831a-86133f669dc1
  modified: 2026-11-10T15:07:22.385Z
---

Charlotte 11-10: "we only need GHL for blocking WhatsApp when it's DND". Checked: the app sends no texts through GHL (homeowner_sms_via_twilio on); GHL sends installer + homeowner WhatsApps. PR #3427 live 10 Nov 15:05: the Hub writes no Email/SMS DND to GHL; broadcasts tick sets GHL WhatsApp DND for any text no (STOP, opt_out, do_not_contact, app sms_opt_out) or whatsapp_suppressions, tracked in hub_ghl_whatsapp_dnd. Hub to CRM re-subscribes and WhatsApp opt-outs wait in hub_crm_outbox until Serafim's door takes them and crm_person_optin_mode is switched on (note crm-resubscribe-whatsapp-1110).

**Why:** the Mailing list said "GHL" for bounces and STOPs; re-subscribes never synced; WhatsApp ignored every no.
**How to apply:** don't say GHL sends booking texts; never add Email/SMS writes to GHL; switch crm_person_optin_mode on only after Serafim confirms. Related: [[project-ghl-removal-hub]] [[feedback-ghl-never-a-fallback]]
