# Supabase migrations

Project: `ezvpiobtzftmrqxdnebh` (ap-south-1). Every file is idempotent where practical.
Applied state at handover (4 Dec 2026) is in the table. Run order for a FRESH project is the table order.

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
| 9 | percentile-scoring.sql | Raw IRSD, percentile sub-scores (pe2..pv3), saved comparison models | CONFIRM, Kevin to run if not |
| 10 | distance-barrier.sql | db2/pdb2/db3/pdb3, `indicator_runs`, admin write policies on sa2_scores | CONFIRM, Kevin to run if not |
| 11 | venue-catchments.sql | `venue_catchments` table, RLS, audit trigger | CONFIRM, Kevin to run if not |
| 12 | demo-tours.sql | Three demo copies of the Rainbow Fish tour | CONFIRM, demo only |
| – | explore-data.sql | Data for the Explore section. HOLD until Explore is switched on (`EXPLORE_ON`) | No, deliberately |

Going forward: add new files as `YYYYMMDDHHMM_name.sql`, apply with the Supabase connector or CLI, and record the date in this table.
Never put the `service_role` key in the client or in this repo.
