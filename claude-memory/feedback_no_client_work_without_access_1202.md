---
name: feedback_no_client_work_without_access_1202
description: "Never start or task client work (Facebook, Google) without access on the client card; Claude must move Hub tasks freely once access + approval are there"
metadata:
  node_type: memory
  type: feedback
  originSessionId: cbf7ad20-7e9d-4add-a1f1-8e8cf0fb56d2
  modified: 2026-12-02T07:14:32.521Z
---

"We can't start things we don't have access for." (Charlotte, 2 Dec 2026)

On 2 Dec Erin's Claude made "Facebook page set up: Core Electrics" and "Facebook page clean-up: Ezeco" tasks itself while neither card had Meta access, and Core Electrics then got a duplicate build task. Charlotte: that's Claude guiding Erin wrong.

**Why:** work started without access stalls at Put live, clutters the board and makes duplicates.
**How to apply:** before starting a Crew job or adding its task, read the client card's access (client_onboarding.access_answers metaAccess / googleAccess); if it isn't "done", don't start it, say what access is missing. Once access and approval are there, Claude should be able to move any task where it needs to go (connector bug 2 Dec: planTaskUpdate refused every task with a link_key, incl. recur: and flag: tasks). Things to keep on top of (like a "worth checking" in a session note) must reach the person's next /prime-project, not just sit in a note. Any new Claude ability goes in a "what's new" line Erin sees at /prime-project. See [[feedback_erin_restart_fixed_day_skills_1201]], [[reference_hub_upload_big_files_direct]].
