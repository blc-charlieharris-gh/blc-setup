---
name: reference-gbp-vs-business-manager-invites
description: "Client GBP access: \"manage apps\" Business Manager invites are not Business Profile access; we use access@installrhub.com"
metadata:
  node_type: memory
  type: reference
  originSessionId: 176b6cb6-4481-4430-a2a2-d320367dfa2f
  modified: 2026-11-23T15:54:00.818Z
---

Found 2026-11-23 (Everflow Renewables): client sent "Invite to manage apps for X" from businessmanager-noreply@google.com twice. Accepting made access@installrhub.com (shown as Brad Clark) "super admin" on Google Business Manager, but the profile never appeared in business.google.com/locations.

- "Super admin" = Business Manager role, not a Business Profile role (those are Primary owner, Owner, Manager).
- Fix: client adds access@installrhub.com on the profile itself: three dots > Business Profile settings > People and access > Add, Owner.
- Quick check: search Gmail for the invite sender; businessmanager-noreply = wrong place, a Business Profile invite is what we need.
- Charlotte writes client emails in the Hub, not Gmail: give the text in chat, don't make Gmail drafts.
