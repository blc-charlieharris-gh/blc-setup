---
name: project-webinar-25nov-emails-load-1118
description: "25 Nov webinar email rewrite (43 pieces) awaiting team approval, then load into the Hub; link fixes to make at load time"
metadata:
  node_type: memory
  type: project
  originSessionId: eec0477f-90b3-437f-a21b-64a6a22aa1ea
  modified: 2026-11-18T16:00:31.312Z
---

18 Nov 2026: GPT rewrite of every 25 Nov webinar email/SMS (2 invite broadcasts, nurture Webinar-25Nov2026 + Replay, 4 post-event broadcasts) is on https://claude.ai/artifact/Y3W6FpRKoswHQYvnBjjFZ4 (shared by link, has Save for the team). Data: session scratchpad rewrites8.json (may be gone), page state JSON inside docs/mockups/webinar-emails-25nov.html is the source. LOADED 19 Nov 09:08 UK: team signed off, docs/webinar-25nov-load-wording.sql run by Charlotte, all 43 steps verified by md5 against the signed-off page (before nurture step 2 at 12pm). Invites still to launch from Events; post-event broadcasts stay drafts.

Decided: one angle per email; no Installer MOT anywhere; no group stats ("150 surveys across 11 installers"); post-event emails follow each step's existing context (sorry we missed you / you missed the best bit / thanks for watching); no attendee count after the event ("250+" only about the LAST webinar).

Links (checked end to end 18 Nov): all /go/ links 200, unique utm_content per step, cid carried (api/go.js keeps cid of 10-40 alnum). Replay page ignores ?ev (reads /api/webinar-event), so no ev fix needed.
Fix SQL docs/webinar-25nov-link-fixes.sql RUN by Charlotte 18 Nov and verified live: new short links 7ekqt8g (attended-didn't-book s1 -> /webinar/book-demo, replaces BOOK_DEMO_LINK, already in the copy) and sc2yq47 (clients s1 -> /catch-up = Crew #book-catchup, replaces old 4 Nov tracking, already in the copy); jghywe8/qkm3bkn share links -> /webinar/replay; goals: came-last-time = joined 25 Nov sequence, 4 post-event broadcasts + replay sequence = booked_call (they had none, so 0 credited last time).
Invites go to plain /webinar (nationals words, angle "main"): Charlotte said fine for now.
**Why:** the nurture is live (next step Thu 19 Nov 12pm) and links decide attribution.
**How to apply:** on her go-ahead, rebuild from the page's saved state, fix the links above, run the event build checks. Related: [[feedback_webinar_email_copy_1118]] [[project_demo_only_call_1117]]
