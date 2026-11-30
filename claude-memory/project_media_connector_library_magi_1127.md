---
name: project-media-connector-library-magi-1127
description: "Hub media connector (media-mcp v15, 27 Nov): save_to_library check-then-save with the Hub's finishing steps; MAGI-2 added but Higgsfield API needs Contact Sales"
metadata:
  node_type: memory
  type: project
  originSessionId: 01daf2bd-21c8-4428-aa32-1c8732cf0d2a
  modified: 2026-11-27T15:17:35.272Z
---

27 Nov 2026 (PRs #3745, #3746, #3749, MAGI-2 PR; media-mcp v15 deployed by Charlotte):
- **save_to_library** puts a finished ad into Creative Testing > Library, so Charlotte and Erin's Claude never need Hub write access (she asked "do I just give a database token?": no, connector tool instead). Two steps: CHECK (saves nothing, lists every size with links, the number it should get, finance, whose design) returns a check id; SAVE only with approved_check = that id after the person's yes. Follows the Hub's Add a finished creative rules (original slot from pixels, exact made sizes 1200x1200 / 1080x1920 / 1200x628, Both sizes look right, video_check, hook on videos only, 45MB, one name a month) plus the Finish screen: ingredient scan (shared src/lib/ingredientScan.js, same as api/creative-ingredients), finance none/simple/specific with price, APR, 0%, no deposit (financeFigurePatch), owner_company, non-black JPG cover. Tested live: H6-01 check said InstallrHub 141; swapped sizes refused.
- This Mac's connector session caches its tool list; a new tool needs a reconnect (or call the fn URL from ~/.claude.json directly, key hidden).
- **MAGI-2** (`/sand/magi-2/text-to-video`, image-to-video beside it; $0.08/s, 1080p only, 4-30s, own sound) is in DEFAULT_MODELS (hf_magi_2, on for all Make media users) but Higgsfield's API returns 403 "model_unavailable": open.higgsfield.ai shows "Contact Sales" for it. Charlotte 27 Nov: leave it connected, she'll contact sales. Their leaderboard: Seedance 2.5 beats MAGI-2 61% head to head.
- Test 27 Nov, same 5s prompt: Seedance 2.5 Higgsfield 720p £1.05, draft 480p £0.46; both realistic but drew a wall box, not an ASHP (describe the unit or start from a photo). Clips in docs/mockups/model-test-1127.

**Why:** Charlotte wants Erin's uploads done with nothing to tidy, and cheaper video.
**How to apply:** when MAGI-2 access is granted, rerun the test shot. Related: [[project-media-connector-1114]], [[project-ih-no-instagram-account-1127]].
