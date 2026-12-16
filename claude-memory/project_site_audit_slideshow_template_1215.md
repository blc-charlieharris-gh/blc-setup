---
name: site-audit-slideshow-template-1215
description: Approved look (15 Dec 2026) for the premium site audit slideshow, first made for Solar Air, Simcott probably next
metadata:
  type: project
---

Charlotte approved the look of the site audit slideshow on 15 Dec 2026 as the template for future audits. It lives in BLC/site-audit-solar-air-1215/deck: content.js is the per-client file (plus img/ and home/), deck.js and deck.css are the template.

What they asked for and approved:
- Score first, a little of what's working, mostly what we found, with Google and AI findings. No video.
- Client's branding leads (colours, real photos). InstallrHub green only marks what we'd do; redesign slides use our dark grid style.
- Animations act out each finding, no plain text-only slides.
- Every finding has an "All findings" button back to the list, opened ones ticked.

**Why:** they want clients to feel "I can't believe these guys have done this for me", and both Charlotte and Erin to be able to make them through Claude.
**How to apply:** copy the deck folder for the next client, recheck every fact and Google result on the day, scores are our judgement. Related: [[feedback_site_audit_with_client_before_portal_click]]

**How it goes out (all live, 16 Dec):** the audit kit builds the slideshow (`scripts/sitescore/deck.mjs`, `deck/README.md` in the Hub repo); upload the zip on the Site audit page, check it, Publish, then Mark complete. It shows on the portal even before the onboarding form is in. Solar Air: published 15 Dec, marked complete 15 Dec, source in BLC/site-audit-solar-air-1215 (`hub-source/`), call with the client Thu 17 Dec 10:00.

**Links:** the portal link ending `#website` never expires but needs sign-in by emailed link. The slideshow's own address (`?pk=`) needs no sign-in and lasts 30 days (Charlotte's choice, 15 Dec: an hour "doesn't seem very helpful"). Taking the audit off the portal doesn't stop a copied link.

**Logos:** the Hub's automatic redraw of a small logo came out with a cream box and broken strapline. Look at both versions on light AND dark before using them, show Charlotte, then `brand_files`.

**Simcott (done 16 Dec):** published and task Done, score 56, new design 92. Source in BLC/site-audit-simcott-1216/hub-source (home.html is the savings-led homepage to copy from). Charlotte's corrections are now in the kit and the crew-website skill (0.9.13). To make a 30-day link: open the client's portal as staff, press Open your audit, copy the `?pk=` address. Solar Air's audit still shows the old stock 85+.
