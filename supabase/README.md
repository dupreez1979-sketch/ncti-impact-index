# Supabase migrations

Project: `ezvpiobtzftmrqxdnebh` (ap-south-1). Every file is idempotent where practical.
Applied state was checked against the live project on 5 Dec 2026 with the Supabase connector. Run order for a FRESH project is the table order.

**There is no migration history in Supabase.** Every file below was run by hand in the SQL editor, so `list_migrations` returns nothing and this table is the only record of what has been applied.

| # | File | Purpose | Applied to live project? |
|---|---|---|---|
| 1 | schema.sql | Core tables, `venue_full` view, base RLS | Yes |
| 2 | (CSV imports) | sa2_scores, census_sa2, census_sa3, sa2_geometry, app_config, venues. Source CSVs are not in git; export from the live project if you need them | Yes |
| 3 | models.sql, model-order.sql | Saved models, starring and order | Yes |
| 4 | tours.sql, archive.sql | Companies, shows, tours, tour_venues, archive flag | Yes |
| 5 | dv2.sql | DV2 indicator columns and data | Yes |
| 6 | auth.sql, fix-admin.sql | Profiles, roles, locked-down RLS, storage policy, first admin | Yes |
| 7 | addresses.sql | Venue street addresses, Cowra duplicate cleanup | Yes |
| 8 | audit-log.sql | `audit_log` and the `log_changes()` trigger | Yes |
| 9 | percentile-scoring.sql | Raw IRSD, percentile sub-scores (pe2..pv3), saved comparison models | Yes (verified 5 Dec 2026) |
| 10 | distance-barrier.sql | db2/pdb2/db3/pdb3, `indicator_runs`, admin write policies on sa2_scores | Yes (verified 5 Dec 2026). Distance Barrier last recomputed 24 Oct 2026 on 150 eligible venues |
| 11 | venue-catchments.sql | `venue_catchments` table, RLS, audit trigger | Yes (verified 5 Dec 2026). No catchments locked in yet (0 rows) |
| 12 | demo-tours.sql | Three demo copies of the Rainbow Fish tour | Yes (verified 5 Dec 2026), demo only |
| 13 | explore-data.sql | Data for the Explore section: tables `aedc_sa2`, `aedc_sa3`, `pop_sa2`, `pop_sa3` and views `community_sa2`, `community_sa3` | Yes (found applied 5 Dec 2026). Explore itself stays off via `EXPLORE_ON=false`. Do not re-run unless asked: it drops and recreates the views |

## Notes on the live project (5 Dec 2026)
- `sa2_geometry` is empty and unused. The app reads boundaries from the private Storage bucket `geo` (`sa2_boundaries.geojson`, about 2.7 MB, a simplified file).
- All 6 users in `profiles` are admins. The viewer role has not yet been tested with a real account.

## Adding changes from now on
Add each change as a new numbered file in this folder, named `YYYYMMDDHHMM_name.sql`. Apply it with the Supabase connector (or CLI), then add a row to the table above with the date applied. Tell Kevin when a file must run before a deploy.
Never put the `service_role` key in the client or in this repo.
