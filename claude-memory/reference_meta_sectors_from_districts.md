---
name: reference-meta-sectors-from-districts
description: "Meta UK zip targeting takes postcode sectors only (GB:RM17 6), never districts; build from app districts via adgeolocationmeta; bulk-pasted lists are location_cluster_ids"
metadata:
  node_type: memory
  type: reference
  originSessionId: 64ccc893-9b93-4c5b-9970-da01d9943cf6
  modified: 2026-12-07T16:11:17.834Z
---

Meta rejects district keys ("Invalid zip code: GB:RM17"). To target a client's app areas: take `client_coverage_districts` for the company, try sectors 0-9 per district through `/search?type=adgeolocationmeta&zips=[...]` (250 per call), keep what Meta returns. Script: meta-access/fix_areas_infused_outlook_1130.py (30 Nov, Infused AS07 to 2,388 sectors). Ad sets built by bulk paste hold `location_cluster_ids`. 7 Dec: Meta ALSO turns a big zips list posted by API (~2,600 sectors) into a cluster, so a read-back shows location_cluster_ids and no zips even when the write worked. Read the cluster with GET /<cluster key>?fields=locations (returns every GB:sector), or check the ad account's /activities ("2,658 ZIP codes"). The Hub can't read clusters yet, so it keeps the old areas (hub_as_codes.postcode_areas / the ad set name): AS07's "278 districts no Live client works" card on 7 Dec was false, and I re-saved an identical list (learning reset) before checking. Always read the cluster before calling an area wrong.

Clients change areas in the app (company_bases + companies.postcode_areas, no history table); edge_logs PATCH on company_bases shows when. Related: [[project-everflow-wrong-area-1127]].
