---
name: project_installrhub_wrapped_1223
description: InstallrHub Wrapped 2026 (Spotify-style client cards for LinkedIn), Reels (9:16 video, 30s, music) built 23 Dec, awaiting Charlotte's review; rules and where files are
metadata:
  type: project
---
Brad's idea. Cards for Gas Worx, SWH, LJP, NIBE, Jones and Baker, LMG, RSSS, plus one for Brad to post. Files: BLC/installrhub-wrapped-2026 (index.html review page, out/ has PNGs and LinkedIn PDFs, build/make.py re-renders). She asked for a REEL, not still cards: reels/ has the videos (build/reel.py + reel.js, takes 8 min for all, render in background), whatsapp/ the light copies, reels.html the review page. Nothing sent as of 2026-12-23.

**Why:** Charlotte 12-23: no ranking; never ad spend, cancellations or £ won; give away no details; premium look; Elect left out ("they'll just moan"); clients who only just went live left out.
**How to apply:** surveys leave out cancelled ones; clean postcodes (some have no space) before counting districts; IH public line is "2,000+ surveys", see [[feedback_ih_ad_claims_rules_1116]].

Team page (Claude artifact, private until she shares it): https://claude.ai/artifact/CMt6jAWVdqMzzeSnVM1UUk, source share/. Brad: "150+ installers supplied ... so far" (all-time, signed off; 2026 alone is 119, she found that too small). NIBE only named with their written permission on IH channels.

23 Dec: she thinks client ones should be homeowner focused. Gas Worx homeowner version made (key gasworx-home in build/reel.py: no ad figures, Google rating, free survey, website) and added to the page, which she made PUBLIC (republish needs shared_live public; ask first). Waiting on Brad to choose; the rest need each client Google score, website, what to promote.

23 Dec, later: all 7 clients now have BOTH versions (homeowner = <key>-home, marketing = <key>), side by side on the public page for Brad to pick. Ratings: Gas Worx 4.7 Google (own site), SWH 10/10 and LJP 9.93/10 Checkatrade, LMG 5/5 Rated People (Hub client cards, Dec); NIBE, Jones and Baker, RSSS have none so they say Thank you. NIBE leads came in under Green Heat Pumps. RSSS has no website known.

23 Dec, later still: homeowner versions may run as ads week of 28 Dec (she is not sure). Grant (up to 9k oil/LPG until Mar 2027, up to 7.5k others) on Gas Worx, NIBE, LJP; government-backed pay monthly on Gas Worx, NIBE, SWH; plain pay monthly on LJP (no Warm Homes on card). RSSS left without finance: no broker wording on file. J&B and LMG offer neither. Broker wording is in the captions. LJP finance wording sent 17 Dec, not yet approved; NIBE resent 18 Dec; none of the four Meta verified.

23 Dec, homeowner versions now show the product (drawn heat pump or solar panels) and a saving: heat pumps up to 1,050 a year from old LPG, 530 old gas (Energy Saving Trust infogram, fuel prices July 2026, rechecked 23 Dec); solar + battery up to 67% less grid electricity (MCS figures as quoted on expertsure.com, original not opened); RSSS 310 a year panels only (EST, North of England), battery not confirmed. 70% bill saving (Solar 113 to 115) has no source found.

23 Dec: she found the flat drawn icons cheap next to the Reel; replaced with 3D heat pump / solar home made of light points (product() in build/reel.js). Any new visual here should be built in that light style, never flat icons.

23 Dec, ads: SWH, Gas Worx, LJP, Jones and Baker, LMG versions rebranded in each client's colours with NO InstallrHub logo, to try as ads week of 28 Dec (keys <key>-ad in build/reel.py; finals in ads/, square and landscape in ads/sizes). LMG ad carries no rating (its Rated People score sits under plastering). LJP finance wording approved 23 Dec. 67% now confirmed in the MCS table.

23 Dec, InstallrHub "full wrap" ad for installers (her idea, plan approved): 2026 numbers mixed with clips of Stuart, Harvard, Sean, Sophie. build/full.py + full.js, output ads/installrhub-full-wrap-ad.mp4. Review page ads/index.html on localhost:8833/ads/. Library save and Meta both still need her yes.
