# Distance Barrier (DB) — Method Specification

Children's Theatre Access Index · Version 1.2 (in development) · October 2026
Responds to UWA methodology review Recommendation 3 (stage one). This document is the testable record of exactly how the indicator is calculated.

## What it measures

The physical barrier between a community's children and the nearest venue able to host professional children's theatre, expressed as a 0 to 10 sub-score where higher means poorer access. It is an alternative lens to Remoteness, which is retained so the two can be compared, as the reviewers recommended.

## Calculation, step by step

1. **Community point.** The geometric centroid of each SA2's boundary polygon (largest polygon where an SA2 has several), computed from the simplified ASGS 2021 boundary file served by the application.
2. **Eligible venues.** Venues in the register with coordinates, excluding status "Not active/Closed". The register snapshot used — count and fingerprint — is recorded with every run.
3. **Distance.** Straight-line (great-circle, haversine) distance in kilometres from the community point to the nearest eligible venue.
4. **SA3 catchment value.** The child-population-weighted mean of member SA2 distances (children 0 to 14, ERP).
5. **Sub-score.** Mid-rank percentile of the distance across all scored communities (2,353 SA2s; 338 SA3s), divided by 10. A sub-score of 8.0 means poorer physical access than roughly 80% of communities. The Distance Barrier is percentile-based under both scoring methods, since distance has no national-average anchor.

## Stated deviations from the review's ideal

| Review ideal | Stage-one implementation | Upgrade path |
|---|---|---|
| Child-population-weighted centre of each SA2 | Geometric centroid | SA1 2021 boundaries + Census 2021 G04 child counts (being sourced) will replace centroids with child-weighted centres |
| Travel time to the nearest suitable venue | Straight-line distance (explicitly permitted by the review where travel time is unavailable) | Batch routing (drive time) as a later stage; percentile conversion is rank-based, so the two correlate strongly |
| Multiple population points for large or dispersed SA2s | Single point per SA2 | Follows from the SA1 upgrade |
| A settled definition of "suitable venue" | The pilot register (~161 venues), rule as stated above | Register audit and completion is separate, ongoing work |

## Known limitations

- **The register is a pilot and incomplete.** Every missing venue overstates the barrier for communities near it. The indicator is labelled *experimental* in the application and is off in default models.
- **Scores are register-relative.** A score is only meaningful against the dated register snapshot recorded with its run. When the register changes materially, scores must be recomputed; the application warns when the register has changed since the last run.
- **Tours are protected.** Tour commitments freeze their model, so recomputation never alters agreed subsidies.

## Reproducibility

Every computation writes a row to `indicator_runs`: timestamp, user, venue count, eligibility rule, register fingerprint and the method statement. The computation itself runs in the application (Audit → Maintenance → Recompute Distance Barrier) from the same data every user sees, so any run can be reproduced and checked from this specification plus the recorded snapshot.
