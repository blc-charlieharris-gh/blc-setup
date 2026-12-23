---
name: feedback-vercel-handover-check-their-domains-page-1223
description: Moving a client site from our Vercel to theirs, DNS is not finished until their own Vercel Domains page shows no change required
metadata:
  type: feedback
---

When a client's site moves from our Vercel to their own, the site can load on the old DNS records while their Vercel still says "DNS Change Required". The www CNAME is specific to the Vercel account/project, so expect new records.

**Why:** On SWH (23 Dec 2026) I tested that the old records served Sean's copy, told Charlotte no DNS change was needed, and she repeated it to the client. Sean's screenshot showed both records had to change.

**How to apply:** After the client adds the addresses, get a screenshot of their Settings > Domains page before saying DNS is done. Send their DNS person the exact records it shows, then check them on the domain's own name servers. Release the domain from our project AND our team's Domains list first. Full steps: BLC/swh-handover-1223/switch-plan.md (useful for Charlotte's hosting process task, week of 28 Dec).
