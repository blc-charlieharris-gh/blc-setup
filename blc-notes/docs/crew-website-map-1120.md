# Crew websites: what the Hub does today (map, 20 Nov 2026)

Read-only map of the Hub's website jobs, made before deciding what moves into a Claude skill. Paths are under `marketing-hub/marketing-agent/`.

## The steps

| Step | Who does it | Where |
|---|---|---|
| Job made | Hub, automatic (Crew page load + onboarding form) | `crew_ensure_jobs` SQL, `register-installer` |
| 1 Set up (host or transfer, domain, form email) | Hub fills, staff check | `siteSetupDefaults.js`, `DeliveryFieldsPanel` |
| 2 Brand kit | Hub + staff | `SiteLogoPanel`, logo bank |
| 3 Research | Staff paste brief into Claude, paste answer back | `siteBrief.js`, `api/site-old-pages.js` |
| 4 Site map + old addresses | Hub matches, staff agree | brief.old_site |
| 5 Design | Claude artifacts, approver picks on a Taskboard card | `designConcepts.js`, `crewApproval.js` |
| 6 Page words | Hub, GPT | `api/crew-generate.js` |
| 7 Build and check | Download kit, Claude builds, Upload zip, Hub publishes to Vercel + audits + auto ticks | `aiBuildKit.js`, `saveBuild.js`, `api/site-publish.js`, `api/site-audit.js` |
| 8 Ask the client | Staff publish, client answers/approves in portal, answers send the job back to 7 | `WebsitePreview.jsx`, `site-public`, `site-feedback`, SQL triggers |
| 9 Hand over | Transfer zip + .htaccess, or host: DNS page, go-live polling | `api/site-handover-zip.js`, `api/site-golive.js`, pg_cron |
| 10 Their blog (hosted) | Daily cron fills posts and redeploys | `api/site-blog-publish.js` |
| After live | Monthly care task, site reports, change requests, review ask, live watch | pg_cron, `PortalSiteChange.jsx`, `api/site-live-watch.js` |

Hidden readers of the same job record: action alert emails (every 5 min), client portal home, Taskboard and client card ticks, Actions cards, Email client sections, sales kit portfolio, about 15 SQL triggers, 2 Vercel crons + 2 pg_cron jobs. About 60 front-end files read `hub_clients`.

## Where the bugs are (changes 21 Sep to 20 Nov, approx, from commit subjects)

About 520 of 2,735 Hub changes were website work.

| Area | Changes | Fix-like |
|---|---:|---:|
| Kit, zip upload, build-and-check loop | 150 | 82 |
| Preview, questions, approvals, portal | 96 | 41 |
| Audit, rule book, gates, auto ticks | 92 | 55 |
| Handover, go-live, hosting, domains | 73 | 37 |
| Site blogs | 55 | 13 |
| Brief, research, redirects, brand | 29 | 15 |
| Page words | 8 | 3 |
| Design and templates | 8 | 2 |

The churn sits mostly in the Hub's tracking of the build (kit/zip loop, gates, auto ticks, holds), not in the build itself, which Claude already does.

## Split

**Could become a Claude skill:** research, design concepts, the build, the rule-book self-check, missing.md / AI image list / blog templates, change rounds (THIS-ROUND), maybe page words.

**Must stay in the Hub:** the job record and ticks, client questions and the portal, publish + Crew approval, client emails, source.zip storage, the audit snapshot, Vercel publish, handover zip, DNS/go-live, live watch, daily blog run, monthly care, SQL task triggers.

## Open questions

1. Does the skill upload through the Hub's Upload zip, or deploy itself? Deploying itself would stop build asks, page list, redirects, blog contract and the audit snapshot updating.
2. Do the step 7 ticks still tick themselves? They need the saved audit.
3. Page words: keep GPT in the Hub or move into Claude?
4. Retire or merge the older `build-client-website` skill and the 7 `website-factory/clients` folders?
5. What access would Erin's Claude need (Supabase read, storage, Vercel)? The kit avoids giving it any today.
