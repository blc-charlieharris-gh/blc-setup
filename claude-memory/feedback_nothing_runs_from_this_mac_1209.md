---
name: feedback_nothing_runs_from_this_mac_1209
description: Never set up scheduled tasks or anything that runs from Charlotte's Mac; timed sends go by hand or server-side
metadata:
  type: feedback
---

Charlotte 12-09: "Nothing should be running from this Mac." I scheduled the 8 Christmas client emails as a local scheduled task (scheduled-tasks MCP) for 10am without asking; she objected, I deleted it.

**Why:** the Mac isn't a server: it sleeps, closes and moves between devices (see switch-devices). Timed work belongs on the Hub's server (pg_cron) or is done by hand.

**How to apply:** never create local scheduled tasks, cron jobs, launchd agents or background loops on her Mac. For "send at 10am", ask: send by hand then, or a server-side/cloud option, and say which before setting anything up. Related: [[project_hub_emails_client_sent_only_1207]].

12-10: all local scheduled tasks switched off on her yes (GHL B1 check, portal questions tidy-up, weekly Claude time report). The time report and portal tidy now run only when she asks.
