---
name: reference-plain-day-skill-names-1130
description: "Plugin skills only show as /crew:session-start; Charlotte's Mac has plain /prime-project /session-start /session-end /handoff via ~/.claude/skills symlinks to the plugin's marketplace clone"
metadata:
  node_type: memory
  type: reference
  originSessionId: 7fcb3ab9-0b23-462b-ae40-2a5be7ea5cc8
  modified: 2026-11-30T11:41:46.782Z
---

Claude Code always namespaces plugin skills (/crew:session-start); no plugin.json or setting drops the prefix. Charlotte wanted plain names for her AND Erin (30 Nov, Crew skills 0.9.0): the four day skills live in crew-skills/day-skills/ (outside the plugin, so no /crew: copies) and `crew-skills/tools/link-day-skills.sh` links `~/.claude/skills/<name>` to `~/.claude/plugins/marketplaces/blc-crew/crew-skills/day-skills/<name>` (the plugin's own GitHub download, refreshed by plugin updates). Everyone runs it once per Mac; /prime-project checks the links. On Charlotte's Macs blc-link-skills does the same on `blc-sync pull`.

Don't tell her "type the plain name, it should work" without checking: it cost her trust on 30 Nov. Gmail connector here = charlieharris@installrhub.com; access@ mail lands in it. Related: [[feedback-main-session-vs-work-sessions-1130]].
