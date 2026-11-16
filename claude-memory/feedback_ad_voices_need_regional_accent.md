---
name: feedback_ad_voices_need_regional_accent
description: "Ad voiceovers need a clear regional UK accent; neutral British voices (James, Callum plain, Ripon) sound too AI to her"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6f5127f5-d9c9-436a-910a-6f41e6af430a
  modified: 2026-11-13T14:33:15.750Z
---

For UGC-style ad voiceovers, Charlotte rejected neutral/generic British voices (James, plain Callum, Ripon, Cillian) as "too AI". She picked Scouse.

**Why:** a generic accent reads as synthetic; a regional accent sounds like a real installer.

**How to apply:** use Higgsfield `elevenlabs_v4` with an accent tag at the start of the text, e.g. `[strong Scouse accent] ` + line, Callum preset `858499d9-fef5-40e1-bc29-b4dc661dc283`, `--stability 0.3`. The tag is not read aloud. Tested and working: Scouse, Geordie, Manchester, Yorkshire, Scottish, Cockney. Inworld voices came out American/Australian/RP, skip them. CTA lines tend to drift polished; re-record with `[very strong Scouse accent] [enthusiastic]`. She also wanted energetic music, not lo-fi, and a stronger CTA than "Form's below". See [[reference_video_ad_build_pipeline]].

**15 Nov, what broke it:** adding a mood tag ("[calm, confident, conversational]"), raising stability to 0.4, a soft tag ("[Yorkshire accent]" with no "strong"), or using other base voices flattened the accent. Charlotte: "the accents didn't work". The fix was the same recipe as before, through the Hub connector: el_v4, Callum N2lVS1w4EtoT3dr4eOWO, "[strong X accent]" only, stability 0.3. Blind Gemini test (region hidden, run twice) placed Scouse, Geordie and Glasgow correctly. Manchester came out light, Yorkshire was heard as Geordie, and Cockney was weak. Jack EtsjFhqOd0YWASYxlmIg with a Manchester tag comes out as strong Yorkshire. Multilingual v2 "native" library voices failed blind: Millie (sold as Geordie) was heard as Welsh, and Nige sounded AI. Always rate accents blind, never tell Gemini the target region.

Base voice matters more than the tag. With the tags "[strong Manchester accent]" and "[strong Yorkshire accent]", the blind test placed these: Ben eUlIljct4YrEQRcEqrii as Manchester; Happy Steve QRhTAe7GxHLXi302GQVj as Yorkshire; James tkWr6klIDADZ7T8TWUuj with the Manchester tag as Manchester/Salford, rated 9. Tom, George and Grizzled failed. Gemini scores also drift between batches, so always compare takes within one call.
