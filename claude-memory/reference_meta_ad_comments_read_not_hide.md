---
name: reference-meta-ad-comments-read-not-hide
description: "IH ad comments - IG readable via the InstallrHub Page token, hiding refused (#10); FB ad posts show 0; no API block"
metadata:
  node_type: memory
  type: reference
  originSessionId: 91a8901c-f34b-4686-ba45-b19aecd694db
  modified: 2026-11-26T08:53:29.310Z
---

IH ad comments via the API (26 Nov 2026):
- Read Instagram comments: get the Page token (`GET 616455654886195?fields=access_token` with META_ACCESS_TOKEN), then
  `?ids=<up to 50 effective_instagram_media_id>&fields=comments{id,text,hidden,timestamp,username}`. The system-user
  token alone sees fewer.
- Hiding (`POST <comment id> hide=true`) is refused "(#10) Application does not have permission" with both tokens,
  though instagram_manage_comments is granted: the app's access level. Blocking a person has no API at all.
- Facebook: `?ids=` batches of ad post ids fail (pages_read_engagement error); `616455654886195/ads_posts` works but
  showed 0 comments on 648 posts, so check FB comments in Business Suite.
- Charlotte hides/blocks by hand (Business Suite > Inbox > Comments, or swipe left in the IG app) and keeps a Hub task
  to check ad comments; ad comments never show on the IG profile.
- `meta_api._paginate` only returned page 1 until 26 Nov (looked for `next` in `cursors`); loop on `paging.next`.
