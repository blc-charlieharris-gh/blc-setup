---
name: project_ih_trust_page_dashboard_1130
description: "IH trust assets (30 Nov): password-protected installrhub.com trust page + live operations dashboard; Hub work OK for IH; preset-card safeguards edited in a Hub back-end; monthly review is Charlotte's own manual task"
metadata:
  node_type: memory
  type: project
  originSessionId: 68502296-8180-4b1c-aed5-0c507d59c48d
  modified: 2026-11-30T16:05:57.166Z
---

30 Nov 2026, Hub task "Trust assets - see brad doc". Decisions:
- Name: "Inside InstallrHub" at installrhub.com/inside (chosen 30 Nov over Engine Room/Open Book/By the Numbers). Must look really strong and premium, InstallrHub-branded (site green #3D9B4E + charcoal, logo, site type).
- Prospects get a password-protected parent page on installrhub.com (/inside + sub pages): live dashboard, case studies, interview videos, forecast, installer reference request. Password must be free (no paid Vercel add-on): edge check with one shared password.
- Dashboard design agreed as mock-up round 28: docs/mockups/live-results-1130/ (index.html, PARAMETERS.md), shared mock-up https://claude.ai/artifact/JfZiSYuRg69YPhu6a8RHrR (public link, team review only; prospect version must have no mock-up bar, no Show parameters/preset/8pm buttons, no client names even in code comments).
- Safeguards: every card has one "strong" line; if it drops under, it swaps to a fixed preset card (next best true figure). Presets edited in a Hub back-end (Sales kit, next to Serafim's Results page settings). Charlotte adds a monthly review task herself; she doesn't want it automated.
- "Hub work is fine if it's for InstallrHub" (30 Nov), which narrows [[project_no_hub_building_1126]] for this build.
- Never claim figures the data doesn't back: e.g. "100% called within 5 min" (real 83%), "all followed up" (93% in 24h), 30-day callbacks on time 73%/88%.

- 30 Nov later: the dashboard must update LIVE as each call/text/booking happens ("that was the whole point"); the plan's every-minute snapshot is wrong, change it in the build. Look first, then build it all at once after her sign-off. Dashboard look is signed off; the other pages (password, Inside main, Results, Installer stories, Speak to an installer) mocked up at docs/mockups/inside-pages-1130/ (localhost:8794), awaiting sign-off. Round 2 (30 Nov eve): Results = Brad's 3 case studies (GasWorx, SWH, Impact+SmartWay; Brad's Case Studies doc 1jCNL0vI4PQqAlNdHSA6BjXkxjVgVP4dPq5GgBnqiizU, Trust Assets doc 1kQH3N6h1R5KufaKQCMLhJZU--slueWqgkyD9kuvHkHA); Videos = Brad's YouTube interviews/FAQs/playbook; no 'Book your free strategy call' anywhere (prospects already in talks); 15 client logos cropped from crew-social Google logos; forecast rebuilt inside (same maths as js/forecast.js, no form). Team mock-up https://claude.ai/artifact/BSCW9G6yKxw2rGs6zkqwUT. Brad's figures that clash with sign-offs flagged amber: GasWorx 25%+ and £100k+, SWH 2-3 a day, '9% to break even'. Round 3: no screenshots of reviews/emails (she thinks they look weak); 'Don't take our word for it' = testimonial clips from Sales kit > Reviews; FAQ videos + playbook are sections on the Inside homepage; Videos page became Interviews (maybe a podcast section later); no 'don't share the password' line; dashboard included as live.html in the mock-up.

**Why:** prospects distrusted the static results page ("looks made up"); live activity plus honest, never-weak figures is the trust asset.
**How to apply:** build from the round-28 mock-up and PARAMETERS.md; check git history first ([[feedback_check_history_before_building]]); reuse Serafim's hub_results_public snapshot pattern for the public feed.
