---
name: project-infused-solar-domains-1126
description: "Infused Solar (Dawn) has two Porkbun domains; new site on infusedsolarenergy.co.uk, infusedsolar.co.uk redirects and holds info@ email"
metadata:
  node_type: memory
  type: project
  originSessionId: d9a19a01-c986-44e1-85c1-0f94a18559cc
  modified: 2026-11-26T13:05:47.914Z
---

Infused Solar Energy Ltd (Dawn Sach) owns two domains, both registered at Porkbun (26 Nov 2026):
- **infusedsolarenergy.co.uk**: where the new Hub-built site goes (Hub end_domain, Vercel main = www). Old Porkbun nameservers (maceio etc), was on WordPress.com. Dawn adds A 76.76.21.21 + CNAME www cname.vercel-dns.com on a call with Charlotte; keep MX fwd1/fwd2, SPF, google-site-verification TXT.
- **infusedsolar.co.uk**: holds her real Porkbun mailbox info@infusedsolar.co.uk. DNS was on Landingsite (old one-page offer site nobody remembers setting up). Dawn asked Porkbun support to move it to Porkbun nameservers, point it at Vercel and keep MX/SPF/DMARC. Vercel 308-redirects it to www.infusedsolarenergy.co.uk.

**Why:** I assumed "infusedsolar" meant infusedsolar.co.uk and wrote the Porkbun email for it without checking the Hub's end_domain; cost several rounds of confusion.
**How to apply:** for any client domain job, read hub_clients.end_domain and the Vercel project's domains FIRST, and ask which domain if the client owns more than one. Porkbun fwd1/fwd2 MX serve both forwarding and mailboxes, so don't call it "forwarding" from DNS alone.

27 Nov 2026: site went live on www.infusedsolarenergy.co.uk (apex + infusedsolar.co.uk 308 to www). It had been blocked because the "Add finance" client update's Add a task (hub_client_update_build_task) took the approval back (status deployed, taken_back_at). Fix: SQL restoring status awaiting_payment + signoff_decision approved + taken_back_at null + golive_done_at now() (starts the 15-min live check); then HTTPS needed Vercel Domains refreshed (project not in the blc-promotions team, so Claude can't see it). Finance page still to build and re-approve.
