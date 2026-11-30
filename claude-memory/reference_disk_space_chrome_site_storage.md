---
name: reference-disk-space-chrome-site-storage
description: "Low disk on this Mac (11-18) was MEGA holding 26GB in Chrome's File System; Chrome's settings page shows far less than du"
metadata:
  node_type: memory
  type: reference
  originSessionId: f35037df-5e29-4dd8-b034-0c94f1da6c0c
  modified: 2026-11-18T09:39:00.541Z
---

Low disk space on this Mac, 2026-11-18: 6.9GB free. The cause was mega.nz holding 26GB in
`~/Library/Application Support/Google/Chrome/Profile 2/File System/057` (Profile 2 = the blc-promotions.com profile;
origin found in `File System/Origins/000003.log`). Charlotte cleared it at chrome://settings/content/all (search mega,
bin icon). Chrome's page showed it as small, but du confirmed 26GB freed. `npm cache clean --force` plus removing
`~/.npm/_npx` freed ~5.8GB more (both refill on demand). Ended at 37GB free.

Where to look first next time: `du -sh ~/Library/Application\ Support/*`, then Chrome profiles' `File System`;
`~/.npm`, `~/.cache` (huggingface, puppeteer, whisper), Chrome `OptGuideOnDeviceModel` (4GB, re-downloads).
Charlotte deletes site data herself; Claude only clears caches she OKs.
