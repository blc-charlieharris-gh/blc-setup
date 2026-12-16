---
name: project-sales-kit-now-1216
description: "Sales kit as it stands after 16 Dec 2026: Reviews is the one store for testimonials, results page lives in Trust links > Assets, and her rules for it"
metadata:
  type: project
---
Sales kit tabs (16 Dec 2026, all live): Trust links, Reviews, Crew guide. This replaces the tab list in [[project_sales_kit]].

- **Reviews = where every testimonial is stored and which website pages it's on** (read live from installrhub.com/api/testimonials). Charlotte still publishes to the website through Claude: no publish buttons, "I don't want to over-engineer it".
- A case study = the same clip framed with a headline and quote. No screenshots on the website. Two sets of testimonials (before and after booking), 4 portrait clips above 3 YouTube stories.
- **Every video needs its company** ("we really do need the client at least"). 5 old homepage quotes have no known client: leave them, written ones aren't wanted anyway.
- **The public results page** (crew.installrhub.com/results: best, average, worst, no names) had no opens in the week to 16 Dec, so it became the trust link "Live client results"; its settings moved into Trust links > Assets. She is fine with it being public.
- Test people don't belong in Sent links: use the existing person `test-heating` to try a trust link.

**Why:** she found the kit confusing: hidden purposes, cropped clips, test rows.
**How to apply:** never use a browser `<datalist>` for a picker: the list didn't open for her in the Claude browser pane (she couldn't pick a company). Build our own list, as components/salesKit/CompanyPicker does. Show clips at their real shape, never cropped to a wide card.
