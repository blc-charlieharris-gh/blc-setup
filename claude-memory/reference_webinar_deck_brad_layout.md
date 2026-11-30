---
name: webinar-deck-brad-layout
description: "Webinar deck slide numbers Brad quotes skip his hidden slides; local index.html previews read the wrong deck's layout"
metadata:
  node_type: memory
  type: reference
  originSessionId: cd0f7323-5996-4572-ad42-f789dde1398c
  modified: 2026-11-25T10:58:04.736Z
---

Brad's slide numbers (e.g. "after slide 46") are the presented numbers, with his hidden slides (deck_layouts.hidden, by slide sid) skipped, not the built order. Map them by fetching deck_layout_get + deck_notes_get for the deck name (build.py DECK) and hashing each slide's text minus notes (deck.js hash). On 24 Nov his 46 = built 49.

Local `webinar-deck/index.html` uses deck.js `deck: 'loan-scheme-ready'` (the build only swaps in DECK for the standalone/published copy), so a local preview shows November's layout. To preview the current webinar's layout, copy deck.js with the name swapped and point a temp html at it; open `?all#<built number>` (the hash is read before the layout loads).

Changing a slide's visible text changes its sid, so check it isn't in his hidden/order list first. Changing a note Brad saved hides his edit (build.py stops). Publish = `build.py --publish <marketing-agent>/public/present/<DECK>-<6>/`, both repos get a branch. Team link + Hub "Download for offline" (adds his latest notes/order) both read that folder. Related: [[webinar-25nov-emails-load-1118]].
