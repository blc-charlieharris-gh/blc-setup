---
name: feedback-mockups-via-localhost-not-file
description: "Open docs/mockups pages in the pane at http://localhost:8794/<folder>/, never file://; file tabs show grey images"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 0e11d60b-67f8-4d3c-aba9-98c98d62f0a7
  modified: 2026-11-27T13:21:00.281Z
---

27 Nov 2026: Charlotte saw grey thumbnails twice on a mock-up page. `docs` is a symlink to blc-setup/blc-notes/docs (outside the project), so a file:// tab (mine, or one she opens from the file pane) is a static snapshot that doesn't load images. The same page at http://localhost:8794/live-ads-1127/ (the existing "mockups" server, range_server.py) loaded all 15.

**Why:** she couldn't see the ads and I'd verified a different tab.
**How to apply:** open mock-ups with navigate to http://localhost:8794/<folder>/ in a foreground tab, close any file:// tab of the same page, and check the tab she has active (tabs_context) before saying it works. Related: [[feedback_mockups_html_in_pane_not_inline]].
