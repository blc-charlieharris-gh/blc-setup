---
name: reference-meta-card-added-ads-keep-payment-error
description: "After a client adds a card on Meta, ads can stay \"Not delivering\" with Payment Method Invalid (1487220) until each ad is turned off and on"
metadata:
  node_type: memory
  type: reference
  originSessionId: bb676c99-cd77-44a9-9f40-179061fc2830
  modified: 2026-12-01T16:33:08.289Z
---

1 Dec 2026, Outlook Energy: card added, account active with funding_source set, but all 3 ads kept issues_info error 1487220 "Cannot Make Ad Active, Payment Method Invalid", ad set "Not delivering". Account-level checks (account_status, funding_source) looked fine, so I wrongly said "nothing blocking".

**How to apply:** when checking "are their ads running" after a payment fix, read each ad's effective_status + issues_info (GET <adset>/ads?fields=name,effective_status,issues_info), not just the account. Fix on her yes: POST status=PAUSED then ACTIVE per ad (meta-access/.env token); errors clear, ads go Processing then Preparing.
