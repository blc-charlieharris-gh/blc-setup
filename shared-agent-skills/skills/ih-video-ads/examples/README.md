# Examples

Working build scripts from real InstallrHub ad rounds, kept here so the skill travels with them.
They are reference code: the file paths inside point at the original build machine's folders
(footage, music, fonts, logos). Copy one into your own build folder and change the paths at the top.

| File | What it shows |
|---|---|
| `build_videos.py` | HTML overlays rendered by Playwright, navy cards, end card, segments, assemble with ducked music |
| `build_v3b.py` | Word-gap cut snapping, speaker picture-in-picture over a slide or shot, clock cards |
| `build_v4.py` | One voice take over several shots, plain spoken captions, `tpad` hold so shots never loop, client clip zoomed with a name tag |
| `cut_clips.py` | Find a quoted line in a whisper.cpp JSON transcript and cut it out |
| `dtw_heads.py` | Lip sync for AI talking heads: map clip frames to our voice by DTW of the two audio tracks |
| `lyria.py` | No-vocal music from Lyria via OpenRouter (needs `OPENROUTER_API_KEY` in the environment) |

`../vidkit.py` has the reusable pieces (cut, check, hold, duck) without any local paths.
