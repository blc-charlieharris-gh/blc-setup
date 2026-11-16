---
name: reference-openrouter-video-music-voice-1114
description: "No-Higgsfield ad pipeline (14 Nov): Veo 3.1 Fast talking heads, Lyria 3 music (stream only), ElevenLabs v3 Scouse voice via Hub connector; Seedance on OpenRouter refuses real-looking faces"
metadata:
  node_type: memory
  type: reference
  originSessionId: de0d3f19-89e4-4577-9a49-2ae186369a55
  modified: 2026-11-14T16:21:40.550Z
---

Built 5 IH ads on 14 Nov without Higgsfield (videos-for-charlotte/new-angles-1114, scripts or_video.py, lyria.py, dtw_heads.py, engine.html + build.py + render.py).

- **Talking heads:** OpenRouter `POST /api/v1/videos` with `google/veo-3.1-fast`, 1080p 9:16, first_frame = kit/founder.png, line in the prompt + "strong Liverpool accent". $0.72 per 6s, looks great. `bytedance/seedance-2.5` on OpenRouter (and the Hub connector's or_seedance) REJECTS the founder photo: "input image may contain real person". Veo speaks its own (southern) voice: drop it, lay our ElevenLabs line over, map frames by DTW of Veo's audio vs ours (dtw_heads.py). MediaPipe lag scores are too noisy on 4-6s clips; eyeball m/b closures instead.
- **Music:** `google/lyria-3-pro-preview` via chat completions needs `"stream": true` + `modalities ["text","audio"]`; audio arrives as base64 in delta.audio.data. $0.08 a track, ask for "Instrumental only, about N seconds".
- **Voice:** Hub connector make_voice, el_v3, voice "James" tkWr6klIDADZ7T8TWUuj (scouse), tag `[strong Scouse accent] [energetic]`, stability 0.4. Tags like [excited]/[very energetic, fast] lose the accent; long scripts can drift neutral, so record in halves. Gemini accent scores swing run to run: compare takes in one call.
- **Captions:** faster-whisper small.en in a scratch venv for word times; v3 leaves ~1s gaps, tighten to 0.2s.

Related: [[reference_video_ad_build_pipeline]], [[feedback_ad_voices_need_regional_accent]].
