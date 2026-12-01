---
name: reference-meta-sectors-from-districts
description: "Meta UK zip targeting takes postcode sectors only (GB:RM17 6), never districts; build from app districts via adgeolocationmeta; bulk-pasted lists are location_cluster_ids"
metadata:
  node_type: memory
  type: reference
  originSessionId: 64ccc893-9b93-4c5b-9970-da01d9943cf6
  modified: 2026-11-30T16:26:54.320Z
---

Meta rejects district keys ("Invalid zip code: GB:RM17"). To target a client's app areas: take `client_coverage_districts` for the company, try sectors 0-9 per district through `/search?type=adgeolocationmeta&zips=[...]` (250 per call), keep what Meta returns. Script: meta-access/fix_areas_infused_outlook_1130.py (30 Nov, Infused AS07 to 2,388 sectors). Ad sets built by bulk paste hold `location_cluster_ids`, which the API can't read back, so replace them rather than edit.

Clients change areas in the app (company_bases + companies.postcode_areas, no history table); edge_logs PATCH on company_bases shows when. Related: [[project-everflow-wrong-area-1127]].
