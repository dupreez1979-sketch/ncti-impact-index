# Handover: Children's Theatre Access Index (CTAI)

Written 4 December 2026 in a Claude Cowork session, for continuation in Claude Code. It carries everything needed to carry on without the original chat. `CLAUDE.md` is the short rule sheet; this is the full record.

---

## 1. Purpose, people, status

**Product.** A live web app that (1) scores every Australian community 0 to 10 for relative priority for children's theatre support, (2) turns that score into a transparent touring subsidy, (3) lets companies and funders build tours against it, and (4) produces funder-ready reports. Invitation only.

**Owner.** Kevin du Preez, Founding Director of the National Children's Theatre Initiative (also runs Monkey Baa). Email on file: dupreez1979@gmail.com. He is the Supabase admin.

**Partners and audience.** Pilot companies Barking Gecko, Monkey Baa and Arts on Tour. Methodology partner: UWA School of Population and Global Health (their data scientist reviews the method; they issued the 21 Oct 2026 methodology review). A stakeholder info session was set for Fri 4 Sep 11am AEST, hosted by Kevin and Anne Hollonds AO. A one-page brief for the Department of Social Services was drafted.

**Names.** Now "Children's Theatre Access Index" (CTAI). Previously "Impact Index" (CTII) and before that "Equity Index". The rename was review item R1 and is signed off. Legacy: file names, `ctii.*` localStorage keys, the Netlify subdomain `ctii.childrenstheatre.com.au`, and the in-app Version history (which deliberately mentions the old name).

**Versions (also in the app: burger menu, Audit, Version history).**
- Version 0: original prototype (Aug to Oct 2026).
- Version 1.1: methodology review round one. R1 rename; R2 common percentile scoring as a model option.
- Version 1.2 (in development): access measurement. Distance Barrier indicator, Maintenance section, venue catchments.

---

## 2. Architecture

```
Browser: dist/index.html (single file, ~660 KB, no framework, no bundler)
   Leaflet + Chart.js + supabase-js from CDN; fonts and logo embedded as base64
   Esri World Light Gray basemap (base + reference labels)
        |
        v
Supabase (PostgreSQL, ap-south-1, project ezvpiobtzftmrqxdnebh)
   PostgREST reads  : venue_full view, sa2_scores, census_sa2/3, models, tours...
   Auth             : email + password; roles in `profiles`
   Storage          : private bucket `geo` / sa2_boundaries.geojson (~2.7 MB, simplified)
```

- **Generated app.** `build.py` holds the whole app as one Python raw string and writes `dist/index.html`. About 4,000 lines of CSS, HTML and JS in that string.
- **State** is in memory (`MODEL`, `V`, `SA2LOOK`, `CATCH`, `COMM`...). Scoring all 2,353 SA2s takes about a millisecond, so sliders recompute live.
- **Reads** go through PostgREST with `sbAll(table, select)` (paged by 1,000). **Writes** use the supabase-js client `sbc`.
- **Routing** is hash based (`#/venues`, `#/tours`, `#/about`, `#/xmap`). Last page, dock, active tour, filters and dock width persist in localStorage (`ctii.page`, `ctii.dock`, `ctii.tour`, `ctii.filters`, `ctii.dockw`).
- **Boundary GeoJSON** loads asynchronously after the dashboard is interactive (skeleton with progress bar); first from the authenticated storage path, falling back to public.
- **Publishable key** (`sb_publishable_...`) is embedded and is safe: RLS gives it nothing without an approved login.

### Layout of the UI
Sticky navy site header (website look) with Index, Explore (hidden), Tours, About; Partner Hub link; Account dropdown (Profile, and for admins Users, Audit tools). A cream context strip under it shows the active Model chip and Tour chip. The Index page has a workbench rail (Model, Subsidy, Map builder when Explore is on) opening docks, KPI row, filters, and List / Map / Analysis views. Under 1024px the header becomes a burger; under 600px the layout switches to phone mode with card lists and bottom sheets. Footer follows the Initiative website pack.

---

## 3. The Index method (current, v1.2)

### Indicators and sub-scores (0 to 10, higher = more need)
| Key | Indicator | Anchored sub-score | Percentile sub-score | Default weight |
|---|---|---|---|---|
| em | Emotional maturity, AEDC 2024 (% developmentally vulnerable) | `min(10, EM% / 25.17 * 5)` | mid-rank percentile / 10 | 40% |
| seifa | Disadvantage, ABS SEIFA 2021 IRSD | `11 - decile` | percentile of raw IRSD score (low IRSD = high need) / 10 | 40% |
| rem | Remoteness, ABS ASGS 2021 | Major Cities 0, Inner Regional 2.5, Outer Regional 5, Remote 7.5, Very Remote 10 | percentile / 10 (see open decision D1) | 20% |
| dv2 | Vulnerable on two or more AEDC domains | `min(10, DV2% / 12.46 * 5)` | percentile / 10 | off |
| db | Distance Barrier (experimental) | n/a | percentile of straight-line km to nearest eligible venue / 10 | off |

5.0 on the anchored scale equals the national average. "Anchored" is the name given to the original method; "Percentile" is the R2 common-scale method. A model picks one (`MODEL.scoring`).

`Index = sum(w_i * s_i) / sum(w_i)`, skipping indicators that are off or have no data. Rounded to 1 decimal.

### Tiers and subsidy
High >= 6.3, Medium >= 3.8, Low below. Subsidy applies to High only: 50% at the High threshold ramping to 100% at 8.0, in 5% steps. All of these are model parameters (`MODEL.thr`, `MODEL.sub`), not constants.

### Geography (third dimension of a model, `MODEL.geo`)
- `sa2`: venue scored on the SA2 it sits in (2,353 scored SA2s).
- `sa3`: venue scored on its SA3 catchment value (338 SA3s), a population-weighted aggregation done at ingestion.
- `catch`: venue scored on a custom **venue catchment**, the child-weighted mean of the community scores of the SA2s locked into that venue's catchment (`catchAgg`). Venues without a catchment fall back to their own SA2.

### Distance Barrier (DB)
Straight-line (haversine) km from each SA2's geometric centroid to the nearest eligible venue (has coordinates, status not "Not active/Closed"). SA3 value is the child-weighted mean of member SA2 distances. Sub-score is mid-rank percentile / 10 under both scoring methods. Computed in the browser (Audit, Maintenance, Recompute) and written to `sa2_scores` (db2, pdb2, db3, pdb3); each run is logged in `indicator_runs` with venue count, rule, register fingerprint. The app warns when the register changed since the last run. Full spec: `docs/Distance Barrier - Method Specification.md`. Planned upgrade: child-weighted centres from ABS SA1 2021 boundaries plus Census 2021 G04 child counts, then travel time.

### Key code (all in build.py)
`communitySubs(code, m)` community sub-scores for a model; `computeWith` the venue scoring path including the catch geography; `catchAgg(v, m)` child-weighted catchment aggregate; `midrankSubs`, `recomputeDB`, `venueRegisterSnapshot`, `polyCentroid`, `havKm`; `setScoring` and `applyModel` (R2 toggle and saved-model switching; `MODEL.sub=` assignment sites are patched in several places, keep them in sync); `tourNetFee`, `resolveSources` (income sources shape); `VERSIONS` array.

---

## 4. Features (what exists and why)

**Index page.** Score, filter and map 161 venues. Live model dock: indicator toggles and weights, geography, scoring method (Anchored vs Percentile), tier thresholds, subsidy ramp. Saved models (named, starred, ordered), including two seeded comparison models for R2.

**Venue drawer.** Score breakdown, calculator linked to tour fees, "Maintain area" (renamed from "Check area"): stat tiles including distance to nearest venue, community map, and **catchment editing**: select multiple SA2s (turn amber), member list with per-community Index, EM, decile, remoteness and distance, aggregate strip, before/after delta, Lock in / Clear / "Use SA3 as catchment". Catchment changes are admin-only and audited.

**Tours.** Portfolio table across companies (company, work, tour, venues, confirmed, subsidy, **net fee** = fee minus subsidy), List / Map / Analysis. Tours freeze the model they were built under. Tour editing: company, work, tour name editable after creation. Tour building: activate a tour and the venue list becomes the editor; changes stage and commit on Save. **Income sources** were rebuilt from scratch: "Children's Theatre Investment Fund" is a dropdown source; a "Subsidy required" KPI shows in Model view. Existing tours need an explicit CTIF funding line (not yet done).

**Reports** (print to PDF): model, tour proposal, funder, venue offer letter. Use the header logo.

**Audit tools (admin).** Location audit, Change log (trigger-based `audit_log`), Version history, Maintenance. Users screen: add users with temporary password and role, revoke, reset email.

**Explore (built, OFF).** Community map explorer over all SA2/SA3 with layers, filters, profiles. Switched off by `const EXPLORE_ON=false` and removed from nav at Kevin's request ("come back to it"). Plan: `docs/Explore Section - Build Plan.md`. Decisions already made for it: drop postcode filter; Focus lens separate from Model; visible to all roles; default colouring is the Index; other datasets later. Data: `supabase/explore-data.sql` (394 KB). It has already been run on the live project (tables `aedc_sa2`, `aedc_sa3`, `pop_sa2`, `pop_sa3`, views `community_sa2`, `community_sa3`); Explore itself stays off via `EXPLORE_ON=false`.

**Design.** Hero title "Children's Theatre Access Index"; About page states use and non-use ("It does not mean...").

---

## 5. Database

Tables: `venues`, `sa2_scores` (sub-scores both geographies, child counts, has-venue flag, plus percentile and DB columns), `census_sa2`, `census_sa3` (display only, never scored), `sa2_geometry`, `app_config`, `scenarios` (legacy), `models`, `companies`, `shows`, `tours` (`model` jsonb frozen snapshot, `sources`, `default_fee`, `archived`), `tour_venues` (fee, subsidy_confirmed), `profiles` (roles), `venue_catchments`, `indicator_runs`, `audit_log`, plus the Explore tables `aedc_sa2`, `aedc_sa3`, `pop_sa2`, `pop_sa3`. Views `venue_full`, `community_sa2`, `community_sa3`. `sa2_geometry` is empty and unused: the app reads boundaries from Storage.

Functions: `is_admin()`, `is_approved()`, `log_changes()` (audit trigger), `set_updated_at()`.
RLS: reads need `is_approved()`; writes need `is_admin()`. `sa2_scores` has admin insert/update policies so the app can write DB scores. Storage bucket `geo` is private with a policy for authenticated users.
Migrations and applied state: `supabase/README.md`. Auth setup steps: `supabase/AUTH-SETUP.md`.

**Verified 5 Dec 2026** with the Supabase connector: `percentile-scoring.sql`, `distance-barrier.sql`, `venue-catchments.sql`, `demo-tours.sql` and `explore-data.sql` are all applied. `venue_catchments` has 0 rows so far. The Distance Barrier was last recomputed on 24 Oct 2026 (150 eligible venues) and the venue register has not changed since.

**No migration history.** Everything was run by hand in the SQL editor, so Supabase has no migration records. From now on, changes go in as new numbered files in `supabase/` and are recorded in `supabase/README.md`.

**Roles.** All 6 users are admins. The viewer role has not been tested with a real account.

**Data backups.** Source CSVs for the original ingestion are not in git (they hold the full dataset); the live tables are the source of truth. Kevin keeps backups himself as CSV exports from the Supabase Table Editor. Claude does not export data snapshots.

---

## 6. Review status (UWA methodology review, 21 Oct 2026)

| Ref | Item | Status |
|---|---|---|
| R1 | Rename to Children's Theatre Access Index | Done, signed off |
| R2 | Common percentile scoring (comparison vs Anchored) | Implemented as model option plus comparison models; signed off to compare |
| R3 | Access measurement: Distance Barrier (stage one) | Implemented, experimental; SA1 upgrade pending data |
| R3b | Venue catchments, score communities first then derive venue scores | Implemented as Catchment geography |
| R4 | AEDC sufficiency analysis | Not started |
| Other | Remaining review recommendations | "We will come back to the other recommendations" (Kevin) |

The data scientist also gets `CTAI Change Tracker.xlsx` (columns: Ref, Date, Version, Area, Change, Detail, Status, Shared with reviewer, Notes). The review's feedback on Remoteness: keep it, and compare it against the Distance Barrier.

---

## 7. Decisions made, and options rejected

- Index default colouring in Explore is the Index; Explore visible to all roles; postcode dropped there.
- Keep Remoteness alongside Distance Barrier (reviewers' recommendation) rather than replacing it.
- Name it **Distance Barrier** (not "Access Barrier Score").
- DB is percentile-only under both methods because distance has no national-average anchor.
- Venue register is a pilot (~161), so DB is labelled experimental, off by default, and tours are protected by frozen models.
- Catchments are SA2-built only. SA3 only via the global toggle. Rejected: per-venue SA3 scoring and mixed SA2/SA3 models.
- Centroid now, child-weighted centre when ABS SA1 and G04 files arrive (Kevin to download). Straight-line now, travel time later.
- ASGS Edition 4 (July 2026) exists but every Index input is Edition 3 (2021). Migration deferred.
- Basemap switched from CARTO to Esri World Light Gray (CARTO needed an API key).
- Header and footer replicate the Initiative website pack; app name not added beside the logo (Option A); page content shares the header's side gutter; bottom tab bar removed in favour of the burger; address and phone dropped from the footer (Contact us links to the website); Vimeo icon omitted until a link exists.

---

## 8. Open items

**Kevin's actions**
1. Push the repo package; set Netlify build to `python3 build.py`, publish `dist` (netlify.toml does this).
2. ~~Run in Supabase: `percentile-scoring.sql`, `distance-barrier.sql`, `venue-catchments.sql`, `demo-tours.sql`.~~ Done (verified 5 Dec 2026).
3. ~~After deploy: Audit, Maintenance, Recompute Distance Barrier.~~ Done 24 Oct 2026; register unchanged since. Recompute again whenever the venue register changes.
4. Download ABS SA1 2021 boundaries (ASGS Edition 3) and Census 2021 GCP SA1 DataPack (G04) into the project folder.
5. Eyeball the new header and footer at about 1440px and 390px wide (never visually verified in Cowork; only logic-tested).
6. Confirm the Charlie Kingdom licence covers the app.

**Decisions needed**
- D1: Remoteness under percentile scoring. Remoteness has only five classes, so percentile ranks tie heavily. Flagged "Decision needed" in the tracker.

**Build backlog**
- Swap centroids for child-weighted centres (needs SA1 data), then travel time.
- Model comparison report. R4 AEDC sufficiency analysis.
- Explore phases 2+ (gaps, Focus lens, focus sets) when switched on.
- Existing tours need an explicit CTIF funding line.
- Update the Introduction v2 deck and Claude Design handover from "Impact" to "Access" naming when asked. Deck logos (UWA, Creative Australia) incomplete on old Introduction slide 1.
- Consider Supabase Pro to avoid pauses (keep-alive workflow is the free fix).

---

## 9. Documents and where they live

In Kevin's knowledge base: `Knowledge Centre/NCTI/Programs/Childrens Theatre Impact Index/`
- Working documents: CTAI Change Tracker.xlsx, Methodology review - UWA recommendations (21 Oct 2026).pptx, Distance Barrier - Method Specification.md (copy in `docs/`), Explore Section - Build Plan.md (copy in `docs/`).
- Decks and papers: Introduction v2 (13-slide combined deck, pdf and pptx, built with pptxgenjs `onedeck_build.js`), Technical Paper (copy in `docs/`), single-slide version for the NCTI Introduction deck.
- Data and reference: venue masters, postcode to SA2 lookup, fee/subsidy matrices, QGIS files (including SA2_boundaries.geojson).
- Media: APAX demo videos. Archive: older decks, UX redesign plan and mockups.
- Also produced in the chat (not saved as files unless noted): the information-session invitation email, the DSS one-pager, the Claude Design deck handover (`CTII Deck - Claude Design Handover.md`).

---

## 10. Migration checklist for Claude Code

1. Put this package's contents at the root of the existing GitHub repo (it replaces `index.html`, `README.md`, `netlify.toml`, `.gitignore`, `tests/`; keep `supabase/` and `classic.html`). Delete the committed `index.html` (it is now generated). Commit on a branch `claude-code-setup`.
2. `npm install && npm run check`. Expect 14 suites, all green, and `dist/index.html` about 660 KB.
3. Netlify: confirm the site reads `netlify.toml` (build command `python3 build.py`, publish `dist`). Open the branch's deploy preview and check login, Index, Tours, About, and the new header and footer at 1440px and 390px. Take screenshots with Playwright against the preview and compare with the website pack screenshots.
4. Merge to `main`. Confirm the live deploy. Done 5 Dec 2026. From now on Kevin approves by saying "publish" or "go"; Claude merges and confirms the deploy (see `CLAUDE.md`, Workflow).
5. Connect the Supabase and Netlify connectors in Claude Code. Verify migration state (section 5). Done 5 Dec 2026. Data backups are Kevin's (CSV exports from the Table Editor), not Claude's.
6. Enable the GitHub Actions (CI and keep-alive). Optionally require CI to pass before merge. Actions are on; CI and the keep-alive both ran successfully on 5 Dec 2026.
7. Rewrite `README.md` if desired (the shipped one is short and points here).
8. Work through the open items in section 8 in the order Kevin chooses.

**Suggested first tasks for Claude Code**
- Visual QA of header and footer (section 8 item 5) and fix anything off.
- Add Playwright smoke tests against a local build using a mocked Supabase, so the login gate no longer blocks visual checks.
- Split `build.py` into `src/template.html`, `src/app.css`, `src/app.js` with the build stitching them together. Behaviour must not change; the tests are the safety net.
