# Ad voices that work (ElevenLabs, via the installrhub-media connector)

All: model **el_v4**, stability **0.3**, the accent tag ONLY at the start of the text (no mood tags), record **1 to 2 lines per call** (long takes drift out of the accent after ~15s), each chunk starts with the tag.

| Accent | Voice | voice_id | Tag | Used on | Charlotte |
|---|---|---|---|---|---|
| Scouse | Callum | N2lVS1w4EtoT3dr4eOWO | `[strong Scouse accent]` | Capacity Trap, Warm Homes Loan, Brad re-cuts | approved |
| Geordie | Callum | N2lVS1w4EtoT3dr4eOWO | `[strong Geordie accent]` (not ", Newcastle": came out Welsh) | Brad re-cut Warm Homes | approved |
| Manchester | Ben | eUlIljct4YrEQRcEqrii | `[strong Manchester accent]` | Burned Before, Chicken & Egg Hiring | approved (V9) |
| Manchester / Salford | James | tkWr6klIDADZ7T8TWUuj | `[strong Manchester accent]` | Case Study | approved (V11) |
| Yorkshire | Happy Steve | QRhTAe7GxHLXi302GQVj | `[strong Yorkshire accent]` | Social Proof 2027 | approved (V10) |
| South London | Jack | EtsjFhqOd0YWASYxlmIg | `[strong South London accent]` | new | approved 16 Nov |
| Brummie | Darren | MIRXQ6kaSGUnvKewcGhZ | `[strong Brummie accent]` | new | approved 16 Nov |

Didn't work: Tom, George, Grizzled, Dylan, Elliot, plain James/Callum with no tag (sound AI). Inworld voices came out American, Australian or RP. ElevenLabs "native" library voices failed blind: Millie (sold as Geordie) was heard as Welsh, Nige sounded AI. "[strong Geordie accent, Newcastle]" came out Welsh: use the plain tag. Jack with a Manchester tag comes out Yorkshire. Callum/Ben/James with a Brummie tag stay northern.

Cost: about £0.06 per 1,000 characters whichever voice; a 60s ad is ~1,000 characters. The Hub key has its own credit cap (ElevenLabs > Developers > API keys > "InstallrHub Hub media").
Samples: one mp3 per voice is saved in the Hub (Creative Testing > Voices).
