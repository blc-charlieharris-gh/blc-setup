---
name: reference-meta-mockups-check-live-meta
description: Hub Admin > Access guides (Show the client) screens must be copied from live Meta and Google in the browser pane; how to get in and stay read-only
metadata:
  node_type: memory
  type: reference
  originSessionId: 98797ef3-b197-4e39-9282-0546b7d9f775
  modified: 2026-11-17T11:14:34.799Z
---

The Hub's Access guides (Admin > Access guides, /access-guides; walkthroughs at /clients/access-walkthrough; lib/accessWalkthroughs.js + accessWalkthrough/MetaMockup.jsx) Meta and Google were all checked live on 2026-11-17 (#3548-#3554). The add-a-scenario checklist is in the header of lib/accessWalkthroughs.js. Google: the pane account is only Manager on client profiles, so owner screens come from Google help. Charlotte wants them "as it shows per Meta", so read the real screen before changing one, never guess.

- The browser pane can be signed in to her Meta. Business settings first hit a "new device" block (about 14 min wait), then a passkey prompt she clears herself.
- Direct /latest/settings/people URLs redirect home: go Settings (bottom left) > Business settings > People (real URL /latest/settings/business_users).
- Widen the pane to 1440x900 to see the real layout, then reset it.
- Read-only: open boxes, read text via the dialog's innerText, Cancel/X. The invite wizard can be walked to Review with access@installrhub.com, then closed; never press "Invite with 0 assets".
- Clicking in Meta once wrote to her clipboard: warn her.
- Every made-up name must be in PII (blur test) and every step's hl must exist (click test).

Related: [[feedback-mockups-html-in-pane-not-inline]]
