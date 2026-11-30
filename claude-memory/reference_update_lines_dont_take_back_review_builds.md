---
name: reference-update-lines-dont-take-back-review-builds
description: "Client update Builds step sending lines to a build awaiting client review does NOT take it back; press Take it back by hand (known gap, won't be built)"
metadata:
  node_type: memory
  type: reference
  originSessionId: 6b2e5da6-ec4f-4bf4-9c30-b359d2fbd957
  modified: 2026-11-26T16:23:33.789Z
---

Sending a client update's lines to a build that is with the client (website ready_to_preview, crew job ready_for_review) moves nothing: it keeps saying "Awaiting their review". Only Add a task on an approved/finished build, the last open question answered on the preview page, Request changes, or Take it back move it back to us. Approve stays blocked while answers are still to go in, so a stale version can't be approved.

Found 26 Nov 2026 on Core Electrics. Fix was proposed and declined: no Hub building ([[project-no-hub-building-1126]]).

**How to apply:** if she asks why a build still says awaiting review after an update, explain this and point her to Take it back on that job, or to publish the new version. Don't propose the code fix again.
