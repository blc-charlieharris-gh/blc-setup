---
name: reference-supabase-50mb-upload-cap
description: "Supabase project upload limit is 50MB and can't go higher while the spend cap is on; bucket limits above 50MB do nothing"
metadata:
  node_type: memory
  type: reference
  originSessionId: 1ee27c1a-afb0-4a8f-8546-36e1f479ef6b
  modified: 2026-11-12T20:29:52.157Z
---

Supabase project (ozmy...) Settings > Storage > Global file size limit is 50MB, and it can only be raised with the
spend cap off (Charlotte 11-12: keep the cap on, the project is shared with the app). A bucket's own file_size_limit
above 50MB (crew-logo 200MB, broll / sales-reviews 500MB) is still capped at 50MB.

**How to apply:** make files smaller instead of raising limits. The logo brand pack zip now leaves out the full-size
premium PNG and print PDF (separate downloads): HHE option 3 went from over 50MB to 15.5MB. Related: [[project-leaving-supabase-for-cloudflare]].
