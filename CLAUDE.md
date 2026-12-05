# CLAUDE.md: Children's Theatre Access Index (CTAI)

Read this first. For the full story (method, decisions, history, open items) read `HANDOVER.md`.

## What this is
A live, invitation-only web dashboard for the National Children's Theatre Initiative. It scores every Australian SA2/SA3 community 0 to 10 for relative priority for children's theatre support (the Index), then models a touring subsidy, builds tours, and produces funder reports. Owner: Kevin du Preez, Founding Director. Live at ctii.childrenstheatre.com.au.

Formerly "Children's Theatre Impact Index" (CTII). Renamed to **Children's Theatre Access Index** (review item R1). Some file names, localStorage keys (`ctii.*`) and the Supabase project still say CTII. Leave those; do not rename without being asked.

## How the code is organised
- `build.py` generates the whole app into `dist/index.html`. The HTML, CSS and JS live inside one big Python raw string (`HTML = r"""..."""`). **Never hand-edit `dist/index.html`.** It is generated and git-ignored.
- Placeholders replaced at build: `__FONT__` (Charlie Kingdom), `__INTER__`, `__LOGOSVG__`, `__POA__` (postcode to SA2 lookup), `__SBURL__`, `__SBKEY__`.
- `assets/` holds fonts, the cream logo SVG and `poa2sa2.json`. Boundary GeoJSON (about 2.7 MB, simplified) is NOT in the repo: it lives in the private Supabase Storage bucket `geo` as `sa2_boundaries.geojson`.
- `tests/` has jsdom suites. `npm test` runs all of them. `npm run check` builds then tests. Every change needs a test first or alongside.
- `supabase/` holds SQL migrations. See `supabase/README.md` for order and applied state.
- `docs/` holds the method specification, technical paper and the Explore build plan.
- Netlify runs `python3 build.py` and publishes `dist/` on every push. Branches and PRs get preview URLs. `main` is live (see Workflow: Claude only changes `main` when Kevin says publish).

## Workflow: prepare, then ask to publish
Kevin approves changes in plain words. He does not need to hear about branches, commits, PRs or merges; Claude handles all of that.

**Prepare** (no approval needed):
1. Branch from `main`. Make the change in `build.py`.
2. Add or update tests in `tests/`. Run `npm run check` and `npm run smoke`. All must pass.
3. Update the in-app record: the `VERSIONS` array (Audit, Version history) for any user-visible or method change, and remind Kevin to add it to `CTAI Change Tracker.xlsx`.
4. Commit with a message describing the actual change, push the branch and open a PR (this is the record; Netlify builds a preview from it). If pulling the latest `main` conflicts, stop and explain the conflict rather than guessing which side wins.
5. Tell Kevin, in plain words, what changed and what he will see, with the preview link and screenshots where useful. Then ask: **"Shall I publish this?"**

**Publish** (only after Kevin says so):
- Kevin's go-ahead is a word like "publish", "go", "yes", "push it live" or "push it up". It covers only the changes just described. Anything new needs its own ask.
- Then: confirm CI is green, merge the PR into `main`, wait for the Netlify production deploy to be ready, and confirm to Kevin that it is live (or say plainly what failed).
- To confirm the deploy, use the Netlify connector: site `childrenstheatreimpactindex` (id `f2e1f5b0-6b9d-4776-8e98-c61f5b492088`). Its current deploy should be `ready` with `commit_ref` equal to the merge commit; it usually takes under a minute. Netlify does not post GitHub checks on `main`, so do not wait for those.
- If CI fails or the change has grown since he approved, do not publish; tell him and ask again.
- "Update", "commit" or "save" mean prepare only. Never publish without the go-ahead, and never push straight to `main`.

**Database changes** are separate from publishing the app. Write them as a new numbered file in `supabase/`, tell Kevin in plain words what they change, and apply them via the Supabase connector only after he says go. Record each in `supabase/README.md` (Supabase itself has no migration history; that table is the record). If an app change depends on a database change, say which must happen first.

Publishing **is** deploying: when `main` changes, Netlify rebuilds the live site at ctii.childrenstheatre.com.au within about a minute.

## Test harness notes
- `tests/harness.js` boots `dist/index.html` in jsdom with stubbed Leaflet, Chart and fetch. It patches `const sbc` to `let sbc` so tests can fake Supabase.
- jsdom runs with `runScripts:'outside-only'`, so inline `onclick="..."` attributes do NOT fire. Call the functions directly (`w.__run('toggleUserMenu()')`) or dispatch events for listeners added in script.
- Explore suites run with `EXPLORE_ON=1`. `run-all.js` sets that.
- **Visual smoke test:** `npm run smoke` builds, serves `dist/index.html` locally and opens it in Chromium (Playwright) with Supabase mocked: a fake admin session and synthetic venues, SA2 scores and tours from `tests/smoke/fixtures.js`. No network is used. It fails on page errors, a showing login gate or any unmocked request, and saves screenshots of Index, Tours and About at 1440px and 390px, plus the Account and burger menus, to `screenshots/` (git-ignored). CI runs it and attaches the screenshots to the run. Locally, run `npx playwright install chromium` once first.

## Product rules (do not break)
- **Index formula:** `Σ(wᵢ·sᵢ)/Σ(wᵢ)` over indicators that are on and have data. Tiers: High ≥ 6.3, Medium ≥ 3.8. Subsidy applies to High only: ramp 50% at the High threshold to 100% at 8.0, in 5% steps.
- **Tours freeze their model.** Recomputing indicators must never change an agreed tour subsidy.
- **Catchments are built from SA2s only.** SA3 appears only through the global geography toggle. Never create per-venue SA3 scoring or mix SA2 and SA3 in one model.
- **One aggregation rule per model.** Catchment aggregate is the child-weighted mean of member community scores.
- **Distance Barrier is experimental** and off in default models, because the venue register (~161) is a pilot. Any register change should prompt a recompute (Audit, Maintenance).
- **Explore is switched off** by `const EXPLORE_ON=false`. Do not enable it unless asked. Its data (`explore-data.sql`) is already loaded in the live project; do not re-run it.
- Roles are enforced by Postgres RLS (`is_approved()`, `is_admin()`), not only the UI. Viewers cannot write.

## Wording and style (visible text)
- Australian English. Sentence case for menu labels and headings. No em-dashes in visible text; use commas, colons or full stops.
- "National Children's Theatre Initiative" or "the Initiative". Never "NCTI" in visible text.
- The app is "Children's Theatre Access Index" in full. "Theatre Access Index" only in tight spaces.
- Brand: navy `#073B4C`, cream `#FFF8E7`, deep cream `#FFECCB`, pink `#EF476F`, deep pink `#D62F57`, yellow `#FFD166`, green `#06D6A0`, blue `#118AB2`, purple `#9B5DE5`. Fonts: Inter (body), Charlie Kingdom (display; licence for app use still to be confirmed).
- Header and footer follow the Initiative website pack (sticky navy header, `--hdr` height variable drives sticky offsets).

## Security
- Secrets belong in Supabase or Netlify environment settings, never in `build.py` or the generated page.
- Only the Supabase publishable key lives in the client. Never add the `service_role` key, deploy keys or tokens to code, commits or chat.
- No anonymous access. Every table is RLS-locked to approved users.
- Do not run destructive SQL (drop, truncate, delete without a where) without Kevin's explicit yes.

## Known gotchas
- Supabase free tier pauses after about a week idle ("Failed to fetch" on login). `.github/workflows/keepalive.yml` pings weekly. Restore from the dashboard if it still pauses.
- Reports read the header logo via `document.querySelector('.brandlogo')`. Keep that class on the header image.
- The page `<header>` (hero) is styled as `.wrap>header`; the site header is `header.site-header`. Do not re-introduce a bare `header{}` rule.
- Tables use sticky headers offset by `var(--hdr)` on desktop; on phones the table wrapper scrolls so offset is 0.
- Basemap is Esri World Light Gray (base plus reference labels). CARTO tiles previously failed with "API key required".

## Files outside this repo (Kevin's knowledge base)
Decks, papers and the change tracker spreadsheet live in `Knowledge Centre/NCTI/Programs/Childrens Theatre Impact Index/` (folders: Working documents, Decks and papers, Data and reference, Media, Archive). `CTAI Change Tracker.xlsx` is shared with the UWA data scientist; keep it current.
