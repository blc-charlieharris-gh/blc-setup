---
name: project-ideal4finance-hub-gaps-1127
description: "Infused Solar went IAR of Ideal4Finance 27 Nov; Hub ad launch ignores the broker's pasted example and uses its own maths (lower than the broker's); no-figure finance ads only add the disclaimer if ticked"
metadata:
  node_type: memory
  type: project
  originSessionId: 76b3bbc9-ebf0-4dc5-8163-9c8086b3ebfb
  modified: 2026-11-27T11:13:07.230Z
---

27 Nov 2026: Infused Solar (Dawn) became an Introducer Appointed Representative of Ideal4Finance. Pack in ~/code/BLC/FINANCE; docs: checklist https://claude.ai/artifact/6Mevv67RWkwwmXqJ5xuRqA, team guide https://claude.ai/artifact/CiTvPVciMChWbWC2LwjoFe. Finance box holds max 4 Other offers (OTHER_OFFERS_MAX).

Fixed 27 Nov by #3739 (rateMethodFromExample in lib/legalElements): a pasted broker example now sets the maths for every figure (launch, copy, Finance box, portal, Elements). What was found:
- Ideal4Finance works payments as APR/12 a month (10.9%, £3,750, 60m = £81.35); the Hub's financeFigures converts APR properly (£80.40). Rate or monthly-price ads get the Hub's lower figure.
- launchFinance (lib/legalElements) never reads approved.example: the broker's pasted example only shows on the Finance box / wording options, not in launched ads.
- Charlotte 27 Nov, not gaps: no-figure "finance available" ads keep the wording optional (her call); getting Ideal4Finance's check is Dawn's job before she approves with us.

**Why:** Charlotte "We will be running ads for them soon" and "I won't remember this": she wants the build to handle it, not a rule to remember.
**How to apply:** before launching any Infused finance ad, check these are fixed or worked around; ask before any Hub code ([[project-no-hub-building-1126]]).
