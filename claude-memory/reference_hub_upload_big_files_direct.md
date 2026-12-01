---
name: reference-hub-upload-big-files-direct
description: "Videos into the Hub Library: call media-mcp upload_file from a script (URL in ~/.claude.json), not through chat; edge fn dies above ~12MB"
metadata:
  node_type: memory
  type: reference
  originSessionId: 1b3f7097-9574-48c7-aef3-55d9b0ca32a5
  modified: 2026-12-01T09:41:59.003Z
---

1 Dec 2026: upload_file takes base64, so a video can't go through the chat. Instead, POST JSON-RPC `tools/call`
`upload_file` straight to the installrhub-media URL in `~/.claude.json` (mcpServers, key in the `?k=`; never
print it) from a Python script that reads the file from disk. Returns `job:<id>` for save_to_library.
The edge function fails with 546 WORKER_RESOURCE_LIMIT at about 12.5MB (12.2MB passed): re-encode videos
to about 10MB first (libx264 -b:v 1350k for 60s 1080x1920). Meta gets the full-quality file separately.
Script used: meta-access/hydra7_1130.py `video` step for Meta; G1 video lib/ folder for the sizes.

Related: [[project-media-connector-library-magi-1127]], [[reference-supabase-50mb-upload-cap]].
