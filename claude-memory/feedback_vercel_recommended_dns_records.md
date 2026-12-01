---
name: feedback-vercel-recommended-dns-records
description: Always give clients Vercel's rank-1 recommended DNS records for that project (from the domain config API), never the old generic 76.76.21.21 / cname.vercel-dns.com
metadata:
  type: feedback
---

1 Dec 2026 (Castle Eco): "you never seem to give the recommended Vercel DNS records, so I always get prompted to update them." Add the domain (and www) to the site's Vercel project first, then read `vercel --scope blc-promotions api "/v6/domains/<domain>/config?projectIdOrName=<project>"` and give recommendedIPv4 rank 1 (two A records, e.g. 216.150.1.1 + 216.150.16.1) and recommendedCNAME rank 1 (project-specific, e.g. <hash>.vercel-dns-016.com).

**Why:** the generic rank-2 values work but Vercel nags to update them.
**How to apply:** every client domain instruction (crew-website skill go-live, emails). Tell the client to keep MX/email records untouched; we never take their domain login, we give the records and can do it with them on a call.
