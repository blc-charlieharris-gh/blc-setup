---
name: reference_portal_form_hidden_from_members
description: "Portal \"Get set up\" onboarding form only shows to owner/admins or the invite email; a \"member\" never sees it"
metadata:
  node_type: memory
  type: reference
  originSessionId: 60a7db7d-1a6e-4edb-b972-a354c5540ac4
  modified: 2026-11-24T13:04:47.663Z
---

client-portal `me` setupOf: the onboarding form (Get set up tab) shows only to owner/admin roles, the email the onboarding_invite_tokens link went to, or the company email. A team "member" gets no form at all.

24 Nov 2026: Smart Energie's Hiral (member, the only one signed in) "couldn't load the onboarding form". The one-off "Something went wrong" screen was a red herring (no server errors); the real cause was this rule. Charlotte made Hiral admin.

**How to apply:** when a client says they can't get to the form, check their company_members role and the invite email first, before blaming the page load.
