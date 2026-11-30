---
name: project_ih_brad_recuts_1115
description: "15 Nov: InstallrHub Brad/webinar ad re-cuts (6 drafts), why old videos drop at 75%, Growth Session CTA, re-cut pipeline files and whisper timing gotcha"
metadata:
  node_type: memory
  type: project
  originSessionId: 7156bf65-48b6-470d-81bf-19e81aecb120
  modified: 2026-11-15T16:16:49.365Z
---

15 Nov 2026, Charlotte asked to re-edit the best webinar and Brad-talking ads: open on Brad's strongest sentence, end on a stronger CTA.

Findings:
- Every MOF talking video and every YT clip ends on a 9 to 10s "Renewable customers every month, guaranteed" end card (YT renderer `youtubevideos/_work/render.py` adds `endclip.mp4`, 9.4s). Talk stops at 45 to 65% of runtime, so 75% view rate falls inside the card: ~70% hold at 50%, ~19% at 75%. Judge re-cuts on avg watch time and CTR, not 75%.
- Audience Network inflates MOF 75% rates to 84 to 93%; always exclude it when ranking.
- Webinar ads that did well were IMAGES (webinar4 £4.20, webinar3 £5.61 per registration, "£1.7BN is about to enter the renewables market" hook); the only webinar video ad was InstallrHub 35 (£14.10).
- Brad Clark is the speaker in MOF-VIDEO3-11, 13-17, 20-27, the YT clips and the Warm Homes webinar (src 3, 85 min). MOF18/19 are a client podcast, MOF1/12 another person, TOF15/16/20 not Brad.
- Webinar deck names the call "Growth Session": "Free, 30 minutes, one to one". Late webinar slides show a QR code and "offer ends Friday 6 Nov": cover them.

Built (drafts, Brad's real voice, existing music (now in ~/.claude/skills/ih-video-ads/music; new-angles-1114 deleted 23 Nov), no paid tools): youtubevideos/reedit/out/IH re-cut 01-06. Files: `_work/spec_reedit.json` + `reedit_render.py` (webinar re-cuts), `cut_short.py` (re-order vertical shorts + hook headline), `finish.py` (3s Growth Session card, slide cover, music bed, -14 LUFS), `snap.py` (snap cuts to quiet gaps).

Gotcha: whisper-cli word times on the long webinar drift up to ~1.5s, and short-window times are loose too. Snap cuts to RMS gaps and always re-transcribe the finished cut to check the first/last words.

Charlotte's feedback on those: "feels like all you've done is add some music". She wants real edits: strongest lines cut across DIFFERENT sources (webinars, testimonials, Brad shorts) with cutaways to B-roll. Rebuilt as 4 mashups in youtubevideos/mashup/out (build.py + ads.py shot lists, locate.py finds lines by words, line bank in mashup/bank). Gotchas: VSL (S2) has burned captions, crop above them (316x560); Gas Worx kitchen interview (S4) has burned captions mid-frame, can't crop to 9:16; "presenter-*"/"still-ai-founder" B-roll is an AI man, not Brad, never mix with Brad; punch bands must not cover motion-graphic titles; ih46/47 "300+ surveys" clips carry an unchecked claim.

Round 2 feedback: "a bit short, not ending on a strong scene, not massively impressed". She wants 4 strong ads (case studies, Warm Homes, burned before, surge) using webinar + YT + B-roll + testimonials + clips I make. Built 69-76s versions: mashup/ads2.py, made scenes in mashup/scenes/scenes.html (say, case, clock, price, list, bars, guar, end) rendered by render_scene.py; each ad ends on Brad's strongest closing line, then an animated end scene (client faces, 150+ installers, 2,000+ surveys this year, Growth Session). Scene cache is keyed by params, not HTML: delete scenes/cache after editing scenes.html.

Round 3 feedback: "still not there"; she liked ad 1 and its 3-or-4-surveys opener (T12), the rest weak; wants regional VO talking over cuts. Built v3 (mashup/ads3.py, out/*v3.mp4, 66-84s): GPT (make_copy) wrote VO lines, v4 voices in mashup/vo (Scouse Callum ads 1+4, Geordie Callum ad 2 with plain "[strong Geordie accent]" since ", Newcastle" came out Welsh, Ben eUlIljct4YrEQRcEqrii "[strong Manchester accent]" ad 3, heard as Yorkshire; James+Manchester sounded AI). build.py now takes `vo='<name>'` shots and ducks music under speech (sidechaincompress, bed 0.24). Gotchas: T12 has its own burned headline, no punch band on it; S3 webinar cuts to a guest's "E" webcam tile at ~4487s, cut away; whisper on the full ad skips stretches, check captions in tmp/<id>/j.json not the full-file transcript.

Round 4 (her round-3 notes, same day): mashup/ads4.py, out/*v4.mp4, same preview artifact 2qEmWKCC4hA8SzMFGJyJ1P. Brad Clark is the OWNER: never put him in the end-page client faces (now scenes/faces4: Stuart, t2, J&B (=T13 client), Hafiz (=T18/T19, SmartWay HQ), Impact Energy from YouTube thumb), cropped wider. Client interviews live on youtube.com/@installrhub (yt-dlp in ~/Library/Python/3.9/bin; thumbs in mashup/yt/thumbs; yt/yt-scan.mp4 is the scroll clip). Scouse "won" reads as "on"-vowel: spell it "wun". Don't have VO tell installers to call fast (we do the calling): use "that's where we come in" + our process. S3 ~4490.6s onward has a guest voice under Brad: end that cut at "capacity". Chat-exchange B-roll = new-angles-1114/out/burned-before-video.mp4 zoomed (yt/bb-chats-z.mp4).

Going live (15 Nov): ads 1, 2, 4 approved (not 3). Copy via GPT in videos-for-charlotte/for-library/InstallrHub re-cuts 15 Nov - upload (copy.json, SQL for lm_ad_recut_* keys); team page VbgHNv52nNjsdEioCJ5xRc has a re-cuts section; Meta build (meta-access/outputs/strategy_1112/hydra_ads_1115b.py) handed to the "5 new InstallrHub ad angles" session, waiting on her upload, SQL run and Hydra-vs-MOF pick.

Not done 15 Nov: AI voice / new Lyria music (media MCP needs compare_models + her pick first), B-roll inserts, MOF10/8 re-cuts, upload to Meta/Hub.

Related: [[project_ih_ads_tof_mof_1109]], [[reference-video-ad-build-pipeline]].
