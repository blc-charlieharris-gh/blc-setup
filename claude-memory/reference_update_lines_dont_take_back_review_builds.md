---
name: reference-update-lines-dont-take-back-review-builds
description: "Fixed 15 Dec 2026 for every Crew build (LIVE, PR 3975, checked 15 Dec 13:08): a change on a build with the client takes it back by itself"
metadata:
  node_type: memory
  type: reference
  originSessionId: 6b2e5da6-ec4f-4bf4-9c30-b359d2fbd957
---

**Websites (Charlie 15 Dec, after Everflow):** anything to change on a website that's with the client takes it off their portal (Coming soon, Being built) until the new version is published, every round on or off: Request changes, last question answered, Add to crew builds with a website note (Hub page and the connector's sort_client_update), sent back or approved with feedback. Live 15 Dec (PR 3975, SQL and five functions checked). Detail: repo `.claude/memory/project_website_off_portal_while_changing_1215.md`. This replaces the 26 Nov "won't be built" answer ([[project-no-hub-building-1126]]).

**Logo, Google, Facebook (Charlie 15 Dec: "fix it for the rest of the crew builds as well"):** the same routes, same PR, plus crew-files and one SQL function. Logo = Coming soon; Google and Facebook keep the old version marked "We're updating this". A live website or finished logo reopened with Add a task keeps showing the one they have.
