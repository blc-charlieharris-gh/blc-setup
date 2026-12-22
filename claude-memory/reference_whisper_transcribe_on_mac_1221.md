---
name: reference-whisper-transcribe-on-mac-1221
description: whisper-cli and the large-v3-turbo model are on Charlotte's Mac; use them to hear what a Library video says when the Hub has no transcript
metadata:
  type: reference
---

`/opt/homebrew/bin/whisper-cli` with `~/.cache/whisper/ggml-large-v3-turbo-q5_0.bin` is installed. Pull audio with
`ffmpeg -i <public creative-library url> -vn -ar 16000 -ac 1 x.wav`, then `whisper-cli -m <model> -l en -nt -np -f x.wav`.
20 short videos took about a minute in all. Work in the scratchpad and delete the wav files after.

**Why:** on 21 Dec, 20 client videos had no transcript (`creative_ingredients.transcript` null), so their area labels
rested on stills only; transcribing them settled it (Solar 2 and 6 say Glasgow, Solar 8 names nowhere).

**How to apply:** whenever a check depends on what a video says and the Hub has no transcript, transcribe it rather
than call it unknowable. Related: [[feedback-check-every-gate-on-the-path]].
