---
name: project-media-connector-1114
description: "Hub media connector (media-mcp) live 14 Nov for ElevenLabs voice; Higgsfield keys pending Brad's sign-in code; deploy gotchas"
metadata:
  node_type: memory
  type: project
  originSessionId: 6f5127f5-d9c9-436a-910a-6f41e6af430a
  modified: 2026-11-14T14:04:31.152Z
---

Hub media connector (#3522, merged 14 Nov 2026): people with the **Make media** tick connect their own Claude with a personal link (Settings > Connect Claude) to the `media-mcp` edge function (remote MCP, verify_jwt OFF). Video and pictures also through OpenRouter (#3523, live 14 Nov, media-mcp v3: Seedance 2.5 with our voice file up to 720p, Veo 3.1, Kling 3.0, HeyGen Avatar IV; images via /api/v1/images; real cost from usage.cost). Claude must call compare_models and get the person's pick: make_* refuse without a model (Charlotte: recommend on quality, design stage, cost). ElevenLabs v4 is the default voice: v3 read [strong Scouse accent] as mood, so the first test had no accent. Voice = ElevenLabs direct (secret `ELEVENLABS_MEDIA_API_KEY`, a restricted key: TTS + Voices read, 25,000 credit limit, account on Creator plan so no ElevenLabs video). Video/pictures = Higgsfield API (prepaid balance, `HIGGSFIELD_KEY_ID` / `_SECRET`), NOT set yet on 14 Nov: the console sign-in code goes to Brad. Limits (caps per person, models on/off, ask-first £2) are admin-only in hub_media_settings on Parameters > Media; tips in marketing_parameters params.mediaTips. Jobs in hub_media_jobs, files in private bucket media-jobs.

Defaults since #3524 (media-mcp v4, 14 Nov): v4 voice, GPT Image 2 pictures, GPT-5.6 Sol Pro copy (make_copy, kind 'copy'), Seedance video; hf Seedance becomes the video default once switched on; v3 + accent tag is made with v4. OpenRouter Seedance refuses realistic face pictures (Veo 3.1 Fast worked, £0.32). Her Claude sometimes skips the connector and uses Mac keys: nothing logged; tell her to start with "Use InstallrHub media to...".

**Why:** Charlotte wanted no keys on any laptop, Erin able to use it, and per-person spend visible.
**How to apply:** first live tests still to do (voice, then a 4s Seedance 2.5 reference-to-video with our audio: check lip sync and that cost matches Higgsfield's console). hub-admin-users must be bundled with `node scripts/bundle-edge-fn.mjs <entry> <out>` (the .py bundler left `src/lib/hubUserKind.js` unresolved, deploy failed). Related: [[reference_video_ad_build_pipeline]].

**11-15 Higgsfield live:** one combined key from the console split at the colon into HIGGSFIELD_KEY_ID / _SECRET; hf_seedance_2_5_ref on + default. Test clip (4s, 720p, from a picture) done, £0.23, but took ~14 min. Higgsfield Seedance NEEDS a picture (refuses prompt only). API balance is separate from the higgsfield.ai plan (plan credits never pay API jobs); the Claude Higgsfield connector uses the plan. Charlotte to cancel the plan at renewal and remove that connector.
**11-15 drafts:** media-mcp v8: hf_seedance_2_5_draft (480p, draft:true; words-only route = text-to-video) + finish_video (finalize-draft, 1080p, ~$0.65/s, over £2 asks first). Draft + final picks per kind (settings.draftDefaults, compare_models defaultFor, Parameters › Media columns): drafts v4 / Nano Banana / GPT-6.1 Terra / Seedance draft; finals v4 / GPT Image 2 / GPT-5.6 Sol Pro / Seedance 2.5. Words-only draft tested OK (£0.37); finish untested.

16 Nov (v9, #3530): all prices checked vs providers. Video priced by size (usdByRes): Higgsfield Seedance 480p $0.1177, 720p $0.2647, 1080p $0.6518 (matched console to the cent); OpenRouter Seedance 480p $0.1028, 720p $0.2311, so Higgsfield is ~15% dearer: OR Seedance stays the final pick, Higgsfield for real faces/1080p. GPT copy ~$0.20 a go, GPT Image 2 $0.05. Higgsfield /estimate never worked, removed.
