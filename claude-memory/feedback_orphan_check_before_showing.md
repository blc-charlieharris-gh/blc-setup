---
name: feedback_orphan_check_before_showing
description: Run the ih-video-ads check_orphans.py on every static/mock-up page before Charlotte sees it; she caught one-word lines twice on 23 Nov
metadata:
  type: feedback
---
Run `/usr/bin/python3 ~/.claude/skills/ih-static-ads/check_orphans.py <page url or .html> --png <dir>` on every static, mock-up page AND video caption/card frame (`--size 1080x1920`, or `check_html()` inside a build) and get PASS before showing Charlotte. Then still eye every PNG. One shared copy lives in the ih-static-ads skill (created 23 Nov at her ask: one skill for statics, one for videos); ih-video-ads links to it.

**Why:** 23 Nov webinar statics round 1 shipped "open." and "you." alone on a line; she said "you've not listened to the skill... the skill should be stopping you". The skill had the rule but nothing enforced it.

**How to apply:** it also fails a green phrase with one word cut off onto another line (her 17 note). Mock-up pages: each ad a `.ad` box inside a `.card` with a `.num`; `&nbsp;` inside phrases, `text-wrap: balance` on headlines. See [[feedback_video_edit_polish_1122]].
