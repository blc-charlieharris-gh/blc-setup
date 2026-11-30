---
name: project_everflow_wrong_area_1127
description: "Everflow ran 3 days on Newcastle (NE) instead of Lincoln (LN): onboarding form saved base \"Lincolnshire, LN5 9NT\" covering only NE; nothing checks areas vs address"
metadata:
  node_type: memory
  type: project
  originSessionId: 915508fb-f018-4b15-a83e-5d551ede3b13
  modified: 2026-11-27T16:34:59.693Z
---

27 Nov 2026: Everflow Renewables (Lincoln, LN5 9NT) went live 25 Nov on 194 NE postcode sectors, about £210 spent, 0 leads. Cause: David's onboarding form (16 Nov) saved one base, label "Lincolnshire", postcode LN5 9NT, areas ["NE"]. Proof: onboarding_drafts.pages.coverage saved 15 Nov 19:27 with postcodeAreas ["NE"] (pages keep each step's answers after submit). The area box (PostcodeTagInput) suggests bare codes with no place names and Enter adds the top suggestion, so typing "Ne"/"NE" gives Newcastle. No step compares a base's areas with its own postcode (form, onboarding call, kick-off checks only "any areas", campaign set-up built sectors from postcode_areas, Take live).

Fixed same day: ad set 52615917714249 switched to the 44 LN sectors (Hub list public/data/meta-postcode-sectors.json), noted on campaign History. Hub areas set to LN by Charlotte 27 Nov (verified). Later 27 Nov widened in Meta to "Lincolnshire towns within an hour" (Charlotte's pick over the full 35-mile circle with Nottingham/Doncaster): 149 sectors, LN1-13, NG23/24/31-34, PE10/11/20-25, DN15-21/31-41, about 400-470k people. Hub SQL in _deploy/everflow-areas-1127.sql (LN,NG,PE,DN + excluded_districts). Pending: confirm with David 30 Nov, decide on a form/launch check (Hub building = ask first, see [[project_no_hub_building_1126]]).

28 Nov: first lead (DN16, Solar 113). 1 lead from 71 form opens vs 8-12 per 100 on SWH/J&B/Greentide. Form questions identical to theirs (not the cause; theirs have higher intent on). Only setting difference: Advantage audience was ON; turned OFF 28 Nov, logged on History. Judge after ~£150 in Lincolnshire. Audience Network was never on.

**How to apply:** when checking any new client's targeting, compare owner_postcode / base postcode area with postcode_areas first. Sweep query used: home area not in company or base areas. Only other hit was Harvard Heating (DA17 base, areas TN only, not live yet).
