---
name: reference-plain-day-skill-names-1130
description: "Plugin skills only show as /crew:session-start; Charlotte's Mac has plain /prime-project /session-start /session-end /handoff via ~/.claude/skills symlinks to the plugin's marketplace clone"
metadata:
  node_type: memory
  type: reference
  originSessionId: 7fcb3ab9-0b23-462b-ae40-2a5be7ea5cc8
  modified: 2026-11-30T11:41:46.782Z
---

Claude Code always namespaces plugin skills (/crew:session-start); no plugin.json or setting drops the prefix. Charlotte wanted the plain names (30 Nov), so `~/code/blc-setup/bin/blc-link-skills` links `~/.claude/skills/{prime-project,session-start,session-end,handoff}` to `~/.claude/plugins/marketplaces/blc-crew/crew-skills/skills/<name>` (the plugin's own GitHub download, refreshed by `claude plugin update crew@blc-crew`). Runs on `blc-sync pull`, so the laptop gets them too. Both names show in the menu; same skill.

Don't tell her "type the plain name, it should work" without checking: it cost her trust on 30 Nov. Gmail connector here = charlieharris@installrhub.com; access@ mail lands in it. Related: [[feedback-main-session-vs-work-sessions-1130]].
