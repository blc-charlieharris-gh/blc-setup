---
name: feedback-ih-video-ads-house-style-audio
description: "IH video ads (15 Nov): match her InstallrHub 46/47 house style; calm conversational VO, music ducked under every line; AI b-roll only for human moments"
metadata:
  node_type: memory
  type: feedback
  originSessionId: de0d3f19-89e4-4577-9a49-2ae186369a55
  modified: 2026-11-15T05:15:08.333Z
---

For InstallrHub installer video ads, Charlotte's own InstallrHub 46 and 47 (creative library) are the reference.

- **Look:** navy background, logo + green section label, short headline with the key word in green, product screens in a mint panel, no karaoke captions. My blurred AI b-roll with yellow word captions "looks AI generated".
- **Footage:** real footage is fine for human moments (driving, knocking, the door, meeting the homeowner), not as wallpaper behind screens.
- **First scene:** call out "Heat pump & solar installers".
- **Voice:** a hyped, shouty VO ("[fired up, punchy]", stability 0) read as "too loud when he's talking". Use "[calm, confident, conversational]" with stability 0.4 and speed 1.05. Gemini rates it close to her ads, and the accent holds.
- **Music:** simple corporate-tech or indie-pop, 120 to 128 BPM, no piano riff or lead melody. Duck it under every spoken line with a sidechain, about 13dB under the voice, lifting in the gaps. A flat bed level is wrong.
- **Testimonials:** cut straight to the clips with no 'here's what they told us' lead-in. Headers DO name the client (her correction on 15 Nov: removing the names was a mistake): GasWorx, Harvard Renewables, HQ Group. installer-1 and installer-12 are GasWorx. installer-2 ("best leads") is Harvard Renewables. installer-18/19 (700 installs) is HQ Group (formerly Smartway); play the 700 clip to 11.9s so his sentence isn't cut. There is no LJP footage, but the ad that won LJP's £14,188 job is 'Heat pump 11' (creative-library f1f631d5…/portrait.mp4; public bucket creative-library). Charlotte corrected this 16 Nov: Heat pump 6 is NOT it.
- **Follow-up wording:** never 'until they speak' (it sounds like harassing). Say we follow up and filter out the freebie hunters. Bought-lead pain includes people who want it for free or don't know the cost.

**Why:** three rounds of "audio too loud / music not right / looks AI" on 15 Nov.

**How to apply:** pipeline in videos-for-charlotte/new-angles-1114 (house.html, build_house.py, mix2.py, go1.sh). Section clips cut from 46/47 are in yt/broll. Related: [[reference_openrouter_video_music_voice_1114]], [[feedback_ad_voices_need_regional_accent]].

- **Extras she asked for (15 Nov):**
  - Sounds: a stamp sound on every LOST stamp, a ding on QUALIFIED.
  - Hold the end screen for about 3s so it doesn't cut off on Facebook.
  - When showing "we run local ads", use the UGC ads from site-installrhub/creative-library/videos, not the old InstallrHub 46 ads.
  - Use install footage (heat pump or solar going in), not contract or van stills.
  - Results are "so far" or past tense (LJP have won £67k so far).
  - LJP's 56% is of the jobs quoted from our surveys. GasWorx's 30%+ is of the surveys they go to.
- **Splicing gotcha:** replacing a line using whisper word ends leaves the old line's tail in the audio (a stray "per cent"). Re-record the whole voiceover, or cut on silence.
