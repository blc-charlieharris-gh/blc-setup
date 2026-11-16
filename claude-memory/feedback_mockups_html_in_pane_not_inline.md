---
name: feedback-mockups-html-in-pane-not-inline
description: Charlotte can't see inline show_widget mock-ups; write an HTML file, open it in the browser pane and send it with SendUserFile render
metadata:
  type: feedback
---

Client-visible UI mock-ups go in an HTML file, opened in the browser pane and sent with SendUserFile (display render), never only as an inline widget.

**Why:** 2026-11-09, "cant see mockup" after an inline show_widget.
**How to apply:** one file with a button per view, example data, then ask for approval before building. Save it in ~/code/BLC/docs/mockups/ and open it with preview_start name "mockups" (python http.server, port 8794, in ~/code/BLC/.claude/launch.json), then navigate to http://localhost:8794/<file>.html. A file:// open in the pane is a static snapshot: Tailwind CDN never runs, so she saw nothing (2026-11-12 "cant see the designed mockup").
