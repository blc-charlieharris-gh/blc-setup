---
name: feedback_music_steady_bed_under_talking_head
description: "Brad talking-head ads (7 Dec): vidkit.duck_mix too loud, sidechain pumps; use one steady bed ~20dB under speech, lift on end card"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 2813471a-ce7f-409d-a144-a447b2c72082
  modified: 2026-12-07T15:17:54.114Z
---

On Brad's ad 1, Charlotte said the vidkit.duck_mix default (bed 0.5) was "too loud and doesn't quieten when Brad speaks". A harder sidechain duck then "jumps up and down a bit in volume, and still a tad loud". Pauses had been trimmed to about 0.2s, so the duck kept switching on and off.

What she accepted (v4): no ducking. One steady music level measured to sit about 20dB under the voice while he talks, rising about 10dB for the end card, then -14 LUFS on the whole mix. Script: BLC/brad-video-1207/ad1/mix_v4.py (measures the voice-to-music gap and sets the level).

**Why:** a fast sidechain on continuous speech pumps, and 15dB under still read as loud to her.
**How to apply:** for talking-head or tight-paced ads, measure the gap and aim for about 20dB under, steady. Offer to update ih-video-ads duck_mix. Lyria needed a "drum machine and synthesizers only" prompt; 3 of 5 takes had "oohs". Gemini (~google/gemini-pro-latest via OpenRouter) caught the vocals that Whisper missed. Related: [[feedback_video_edit_polish_1122]]
