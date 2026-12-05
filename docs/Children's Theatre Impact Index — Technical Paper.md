# The Children's Theatre Impact Index

## A technical specification of the index, its data, and the modelling system

**National Children's Theatre Initiative**
Version 1.0 · August 2026
Prepared for analysts, evaluators and reviewers

---

## Contents

1. [Purpose and scope](#1-purpose-and-scope)
2. [The problem the Index solves](#2-the-problem-the-index-solves)
3. [Geographic framework](#3-geographic-framework)
4. [Data sources](#4-data-sources)
5. [Constructing the Index](#5-constructing-the-index)
6. [Priority tiers](#6-priority-tiers)
7. [The subsidy function](#7-the-subsidy-function)
8. [Reach: counting children](#8-reach-counting-children)
9. [Models as first-class objects](#9-models-as-first-class-objects)
10. [The tour layer](#10-the-tour-layer)
11. [System architecture](#11-system-architecture)
12. [Access control and governance](#12-access-control-and-governance)
13. [Outputs](#13-outputs)
14. [Limitations and known biases](#14-limitations-and-known-biases)
15. [Validation and quality assurance](#15-validation-and-quality-assurance)
16. [Extension points](#16-extension-points)
17. [Reproducibility](#17-reproducibility)
18. [Glossary](#18-glossary)

---

## 1. Purpose and scope

The Children's Theatre Impact Index (CTII) is a place-based prioritisation instrument. It assigns every Australian community a score from 0 to 10 representing the *opportunity for social impact* that professional children's theatre could create there, and converts that score into a transparent, defensible touring subsidy.

This paper specifies the Index precisely enough to be reproduced, interrogated or criticised. It documents what is measured, how measures are transformed, where the judgement calls sit, and what the Index does **not** claim.

Two claims frame everything that follows:

- **The Index measures opportunity, not outcome.** A score of 8.4 asserts that the conditions for impact are strong — developmental need, socio-economic disadvantage, distance from cultural infrastructure — not that impact has occurred. Nothing in this system evaluates a production.
- **The Index is explicitly parameterised, not authoritative.** Weights, thresholds and subsidy rates are decisions, not discoveries. The system's central design choice is to make those decisions visible, adjustable and recordable rather than embedding them invisibly in a formula.

---

## 2. The problem the Index solves

Touring subsidy in Australian performing arts has historically been allocated through a mix of relationship history, venue capacity to pay, proximity to existing routes, and application-based competition. Each is rational locally; together they produce a national pattern that correlates weakly with where children would benefit most, and no shared instrument exists for saying so.

The Index answers one operational question: **with finite touring and subsidy budgets, where should children's theatre go first?** It does so by scoring all communities on the same evidence, applying the same rules, and showing its working — so that a subsidy offer can be explained to a venue, a funder or a board with the same numbers.

---

## 3. Geographic framework

The Index uses the ABS **Australian Statistical Geography Standard (ASGS) 2021**.

| Level | Count in system | Median population | Role |
|---|---|---|---|
| SA2 | 2,472 (2,353 scored) | ~10,000 | Default scoring unit — a "community" |
| SA3 | 358 | ~50,000 | Alternative unit — a catchment or region |

**SA2** approximates a suburb or town and is the natural unit for "the community a venue serves". **SA3** approximates the realistic drive-time catchment of a regional theatre. Both are computed and stored; the model switches between them, which changes scores, tiers and reach figures simultaneously.

The choice matters and is not neutral. SA2 gives sharper targeting and higher variance — small disadvantaged pockets score highly. SA3 smooths, better reflects touring reality where audiences travel, and has materially better data coverage (see §4.4). Venues are mapped to both their SA2 and its parent SA3 via postcode-to-SA2 correspondence, with manual assignment where a postcode spans multiple SA2s.

Of 2,472 SA2s, **2,353 carry scores**. The remainder are non-residential or negligible-population areas (industrial zones, airports, national parks, offshore territories) with no AEDC or SEIFA data.

---

## 4. Data sources

### 4.1 AEDC — emotional maturity (primary indicator)

**Australian Early Development Census, 2024 collection.** The AEDC is a triennial national census of children in their first year of full-time school, completed by teachers across five developmental domains. Coverage is near-universal (~96% of the eligible cohort).

The Index uses the **emotional maturity** domain: prosocial and helping behaviour, anxious and fearful behaviour, aggressive behaviour, and hyperactivity/inattention. The variable used is the proportion of children **developmentally vulnerable or at risk** on that domain.

*Rationale for this domain over the other four.* Emotional maturity is the domain most closely aligned with the mechanism by which theatre is theorised to act — narrative, empathy, emotional rehearsal, shared attention — and is the least confounded by school-level literacy and numeracy instruction, which dominate the language/cognitive domain. This is a defensible choice, not the only defensible choice; §14.2 records the argument against.

### 4.2 AEDC — DV2 (optional summary indicator)

**Developmentally vulnerable on two or more domains (DV2)**, 2024. A standard AEDC summary measure identifying children with broad rather than isolated developmental vulnerability, and the measure most commonly used in Australian place-based disadvantage work.

DV2 is available in the system as a fourth indicator but is **switched off in the default model**. It is offered for sensitivity testing and for models that intend to target compounded disadvantage. Coverage: 2,142 of 2,353 SA2s (91.0%) and 2,335 at SA3 level (99.2%) — the gap is AEDC's small-area suppression, applied where cell counts risk identifying individuals.

### 4.3 SEIFA — socio-economic disadvantage

**ABS Socio-Economic Indexes for Areas 2021, Index of Relative Socio-economic Disadvantage (IRSD)**, expressed as national deciles (1 = most disadvantaged 10%).

IRSD is used in preference to the other three SEIFA indexes because it measures disadvantage directly (low income, low educational attainment, unemployment, unskilled occupations, overcrowded or no-car households) rather than blending advantage and disadvantage into a single scale, which would allow affluence to cancel deprivation within the same area.

*Rationale.* Disadvantage is the strongest available proxy for the barrier the subsidy exists to remove — households' capacity to pay for professional live performance, and schools' capacity to fund excursions.

### 4.4 ABS Remoteness Areas

**ASGS 2021 Remoteness Structure**, five classes from Major Cities to Very Remote. A structural proxy for distance from cultural infrastructure and for touring cost.

### 4.5 Population

**ABS Estimated Resident Population** by SA2 and SA3, single years aggregated to three bands: 0–4, 5–9, 10–14. Used exclusively for reach reporting (§8), never for scoring.

### 4.6 Census 2021 (contextual only)

**ABS Census of Population and Housing 2021, General Community Profile**, at SA2 and SA3: median age, median household and personal income, median rent, Year 12 completion, unemployment, one-parent families, rental and social housing share, First Nations population, language other than English at home.

These twelve variables are displayed in the venue profile to give a qualitative picture of a community. **They do not enter the Index.** They exist to help a human sanity-check a score, not to influence it.

---

## 5. Constructing the Index

### 5.1 Design principle

Each indicator is transformed to a common 0–10 sub-score, then combined as a weighted arithmetic mean. Sub-scores are constructed so that **5 represents the national average** wherever a meaningful average exists, making scores interpretable without reference to a lookup table.

### 5.2 Emotional maturity sub-score

```
EM_sub = min(10, EM_pct ÷ 25.17 × 5)
```

where `EM_pct` is the local percentage of children developmentally vulnerable or at risk on the emotional maturity domain, and **25.17%** is the national rate (AEDC 2024).

An area at the national average scores exactly 5. Twice the national rate scores 10. The cap at 10 binds only above 50.34% vulnerability, which affects a small number of areas; the alternative — an uncapped scale — would let a handful of extreme areas dominate the national distribution.

The transformation is deliberately **linear in the vulnerability rate**, not in its rank. Ranking would discard information about the size of the gap between areas, which is precisely what should drive prioritisation.

### 5.3 SEIFA sub-score

```
SEIFA_sub = 11 − IRSD_decile
```

Decile 1 (most disadvantaged) scores 10; decile 10 scores 1. The scale is 1–10 rather than 0–10 because a decile of 0 does not exist; the most advantaged decile retains a small positive weight rather than nullifying the indicator.

Note the asymmetry with EM: deciles are **rank-based**, so this sub-score is uniform by construction across the country — exactly 10% of areas sit in each decile. This is a known property, not an accident (§14.3).

### 5.4 Remoteness sub-score

| Remoteness Area | Sub-score |
|---|---|
| Major Cities of Australia | 0 |
| Inner Regional Australia | 2.5 |
| Outer Regional Australia | 5.0 |
| Remote Australia | 7.5 |
| Very Remote Australia | 10.0 |

Equal-interval steps across five ordered classes. This is the most judgement-laden transformation in the Index: it asserts that the step from Major Cities to Inner Regional is equal in impact-relevance to the step from Remote to Very Remote, which is unlikely to be exactly true. It is retained for transparency and because no defensible alternative spacing is available from the source data.

### 5.5 DV2 sub-score

```
DV2_sub = min(10, DV2_pct ÷ 12.46 × 5)
```

where **12.46%** is the national child-weighted DV2 rate (AEDC 2024), computed from state-level counts rather than an unweighted average of area rates.

### 5.6 Aggregation

```
Index = Σ(wᵢ × subᵢ) ÷ Σ(wᵢ)   for all active indicators i with data
```

rounded to one decimal place. Default weights:

| Indicator | Default weight | Default state |
|---|---|---|
| Emotional maturity | 40% | On |
| SEIFA disadvantage | 40% | On |
| Remoteness | 20% | On |
| DV2 | 0% | **Off** |

**Missing-data rule.** Where an indicator has no value for an area, it is dropped from both numerator and denominator, and the remaining weights re-normalise. An SA2 with no DV2 value is therefore scored on the indicators it does have rather than being penalised or excluded. This is the correct behaviour for prioritisation but introduces a subtle inconsistency: two areas with identical available data may be scored on different indicator sets. The effect is visible mainly in the 9% of SA2s lacking DV2 when DV2 is switched on.

**Weight normalisation.** Weights need not sum to 100; the denominator handles it. The interface nonetheless keeps them summing to 100 to preserve interpretability.

---

## 6. Priority tiers

Two thresholds cut the 0–10 scale into three bands:

| Tier | Default rule | Meaning |
|---|---|---|
| **High** | Index ≥ 6.3 | Priority for touring and subsidy |
| **Medium** | 3.8 ≤ Index < 6.3 | Secondary consideration |
| **Low** | Index < 3.8 | Not prioritised |

The defaults are calibrated, not derived: 6.3 was chosen so that the High band identifies a set of venues large enough to build multi-state tours from, yet small enough that subsidy remains meaningful per venue. Both thresholds are model parameters and are recorded with every saved model.

**Only High-tier areas attract subsidy.** This is a policy decision embedded in the subsidy function (§7), not a property of the Index.

---

## 7. The subsidy function

Subsidy is expressed as a percentage of the presenter fee, applied only to High-tier venues, and rising with the Index:

```
if tier ≠ High:            subsidy = 0
else:
    span = full_at − high_threshold
    frac = clamp((Index − high_threshold) ÷ span, 0, 1)
    subsidy = round_to_5%(floor + (ceiling − floor) × frac)
```

Default parameters: `floor = 50%`, `ceiling = 100%`, `full_at = 8.0`.

Under defaults a venue at exactly 6.3 receives 50%; at 8.0 or above, 100%; between, a linear ramp rounded to the nearest 5%. The 5% rounding is intentional — it produces negotiable, memorable figures and avoids implying a precision the underlying data does not support.

The function is deliberately **continuous within the High band** rather than stepped by tier. A cliff at a tier boundary would create arbitrary unfairness between two venues either side of a 0.1 difference; a ramp makes the difference proportionate.

The dashboard renders this function as a directly manipulable visual: tier boundaries and ramp geometry are dragged, and the underlying parameters update. This is the primary interface for subsidy policy design.

---

## 8. Reach: counting children

Reach is reported as **children aged 0–14 resident in the areas served**, using ERP.

The critical rule is **de-duplication by area**. Where several venues sit in the same SA2 (or SA3), that area's child population is counted **once**. Without this, a tour visiting three venues in one metropolitan SA3 would triple-count the same children.

This has an important and initially counter-intuitive consequence: **switching geography changes the total**. Under SA3, venues that were distinct SA2s often collapse into one SA3, so the de-duplicated total *falls* even though the areas are larger. This is correct behaviour — it reflects genuine catchment overlap — and is the reason reach figures always carry their geography label (SA2) or (SA3).

Reach is a **resident-population** measure, not an attendance forecast. It states the number of children living in the communities reached. It should never be presented as the number of children who will see a performance.

---

## 9. Models as first-class objects

A **model** is the complete parameter set:

```json
{
  "geo": "sa2",
  "on":  { "em": true, "seifa": true, "rem": true, "dv2": false },
  "pct": { "em": 40, "seifa": 40, "rem": 20, "dv2": 0 },
  "thr": { "high": 6.3, "med": 3.8 },
  "sub": { "floor": 0.5, "ceil": 1.0, "full": 8.0 }
}
```

Models are named, described, saved and re-applied. This is the system's answer to the central epistemological problem: the Index has no single correct parameterisation, so rather than pretending otherwise, the system treats parameterisation as data — versioned, attributable and comparable.

Every score, tier, subsidy figure and report in the system is meaningful **only** with reference to a model. The interface therefore displays the active model persistently, and every generated report states the model in use.

The **model report** (§13) is the formal specification document for any given model: weights, formulas, thresholds, subsidy parameters, resulting tier distribution, subsidy ladder, venue index distribution, and national area counts.

---

## 10. The tour layer

Above the Index sits an operational layer that turns scores into committed programmes.

**Structure:** `Company → Work → Tour → Tour venues`. A tour carries per-venue presenter fees and a per-venue *subsidy confirmed* flag; only confirmed venues contribute to committed subsidy totals.

**Model freezing.** A tour stores a **snapshot** of the model in force when it was built. Thereafter, the tour's scores, tiers and subsidy amounts are computed against that frozen snapshot, not the live model.

This is the most consequential architectural decision in the system. Without it, refining the national model would silently restate the subsidy on tours already negotiated — a venue offered 65% would find itself offered 55% because a weight changed elsewhere. With it, a commitment made under a given policy remains valid under that policy, while the national model continues to evolve. Changing a tour's frozen model is possible but requires explicit confirmation, because it re-scores every venue and alters agreed figures.

**Aggregate reporting.** Because each tour carries its own model, cross-tour totals are computed by evaluating each tour under *its own* snapshot and summing the results — never by re-scoring all tours under the current live model.

---

## 11. System architecture

**Client.** A single self-contained HTML application (~300 KB) — no build step, no framework, no bundler. All state is held in memory and recomputed on parameter change; scoring 2,353 areas is sub-millisecond work, which is what makes live parameter manipulation feel instantaneous.

**Data layer.** PostgreSQL via Supabase. Core tables: `venues`, `sa2_scores` (pre-computed sub-scores at both geographies), `census_sa2`, `census_sa3`, `sa2_geometry`, `app_config`, `models`, `companies`, `shows`, `tours`, `tour_venues`, `profiles`. A `venue_full` view assembles the nested shape the client consumes in a single query.

**Design decision — pre-computed sub-scores.** Sub-scores are computed once during ingestion and stored; only the *weighting and thresholding* happen client-side. This keeps the payload small and the interaction instant, at the cost of requiring a data pipeline run whenever a source dataset is revised.

**Boundary geometry** (SA2 polygons, ~95 MB GeoJSON) is served from object storage and loaded asynchronously after the dashboard is interactive, so map rendering never blocks analysis.

**Mapping.** Leaflet with CARTO basemaps; choropleth shading by tier or index, venue markers, and a gap-analysis layer highlighting High-tier areas with no venue.

---

## 12. Access control and governance

Access is closed. Authentication is email and password; there is no public or anonymous access to any table.

**Two roles.** *Viewers* see everything — the Index, maps, tours, reports — but cannot alter any record. *Admins* additionally manage venues, models, tours and users. Roles are enforced at the database level through row-level security policies, not merely hidden in the interface: a viewer's write request is rejected by the database regardless of client behaviour.

Users are created by an administrator with a temporary password and an optional forced password change on first login. Access is revoked by deleting the profile record, which removes all data access immediately.

**Audit position.** The system currently records *what* the parameters were (through models and frozen tour snapshots) but not *who* changed them or when. This is the most significant governance gap and the first candidate for extension (§16).

---

## 13. Outputs

Four report types, all generated client-side as print-ready documents:

| Report | Audience | Content |
|---|---|---|
| **Model report** | Analysts, reviewers | Full technical specification of a model: weights, formulas, thresholds, subsidy ramp, resulting tier distribution, subsidy ladder, index distribution, national counts |
| **Tour report** | Funders | Subsidy sought, presenter contribution, total tour value, funding sources, venues by state with fees and subsidy, national map, model used |
| **Funder subsidy report** | Funders | The same for an ad-hoc selection of venues rather than a committed tour |
| **Venue report** | Presenters | The venue's score with indicator breakdown, its position on the subsidy ramp, the offer, and the children reached |

Every report states the model it was produced under. Tour reports state the frozen model and its date.

---

## 14. Limitations and known biases

This section is deliberately extensive. An index used to allocate public and philanthropic money should be at least as clear about what it cannot do as about what it can.

**14.1 Opportunity is not impact.** The Index contains no measure of what theatre actually achieves. It is a targeting instrument built on the *assumption* that impact is greatest where developmental need, disadvantage and cultural isolation coincide. That assumption is plausible and consistent with the place-based literature, but it is not tested by this system. Evaluating delivered impact requires a separate measurement programme.

**14.2 Single-domain AEDC dependence.** The default model uses one of five AEDC domains. A reasonable critic would argue that language and cognitive skills, or communication and general knowledge, are equally theatre-relevant, and that using DV2 alone would be more robust than any single domain. The system accommodates all of these positions — that is why DV2 is included and why weights are adjustable — but the *default* embeds a choice.

**14.3 Mixed measurement bases.** EM and DV2 sub-scores are ratio-scaled against a national mean; SEIFA is rank-scaled (deciles); remoteness is ordinal with imposed equal intervals. Averaging quantities with different underlying scale properties is a compromise. The consequence is that a one-point movement in the Index does not mean the same thing at every point on the scale or for every indicator mix.

**14.4 Ecological fallacy.** Every measure is areal. A high-scoring SA2 contains advantaged households and a low-scoring SA2 contains disadvantaged ones. The Index prioritises *places*, and any statement it appears to make about individual children is an inference the data does not support.

**14.5 Modifiable areal unit problem.** Results are sensitive to the geography chosen. SA2 and SA3 produce different scores, different tiers and different reach for the same venue. Neither is more correct; they answer slightly different questions. The system's response is to make the choice explicit and reversible rather than to hide it.

**14.6 Data currency and asynchrony.** AEDC is 2024, SEIFA and Census are 2021, ERP is more recent, and boundaries are ASGS 2021. Communities change faster than the slowest of these. Scores describe the recent past.

**14.7 Suppression gaps.** AEDC suppresses small-area results; 9% of SA2s lack DV2, and 119 SA2s lack scores entirely. Suppression is not random — it correlates with very small and often very remote populations, precisely the areas the remoteness indicator elevates. When DV2 is active, the missing-data rule may therefore mildly understate exactly those areas.

**14.8 Venue-to-area assignment.** Venues are assigned via postcode correspondence. Where a postcode spans several SA2s, assignment is a judgement. A venue on the boundary of a disadvantaged and an advantaged SA2 may score materially differently depending on that assignment.

**14.9 Reach is residence, not attendance.** Restated because it is the most frequently misread figure in the system.

**14.10 Parameters are policy.** Thresholds and subsidy rates are institutional choices presented with numerical precision. The precision of "6.3" should not be mistaken for empirical derivation.

---

## 15. Validation and quality assurance

**Data validation.** Row counts and coverage are checked at ingestion (2,353 scored SA2s; 2,142 with DV2; 161 venues; 2,472 SA2 and 358 SA3 census records). National rates used as denominators (25.17%, 12.46%) are recomputed from source rather than taken from summary publications.

**Software validation.** The application is covered by an automated test suite executed against a headless DOM on every build — currently around 120 assertions spanning model mathematics, backwards compatibility of saved models, tour staging and save semantics, access-control behaviour by role, report generation, responsive layout, and interface state machines. Model mathematics is tested against hand-computed expected values, including the missing-data path.

**Face validation.** Scores are checked against expectation for known communities, and the Census profile displayed alongside each venue exists partly to support this check.

**What has not been done.** No external methodological peer review; no statistical validation against delivered outcomes; no sensitivity analysis quantifying how much tier membership shifts across plausible weightings. The third is straightforward to produce and is recommended.

---

## 16. Extension points

In approximate order of value:

1. **Change audit** — record who changed which parameter and when (§12).
2. **Sensitivity analysis** — report tier stability across a defined range of weightings; identify venues whose tier is robust versus knife-edge.
3. **Additional AEDC domains** — language/cognitive, communication, social competence, and the DV1 summary; the ingestion path and interface already generalise.
4. **Delivered-impact layer** — attendance, workshops, school engagement, so that opportunity can eventually be compared against outcome.
5. **Time series** — AEDC has run since 2009; tracking whether prioritised communities change over time is feasible from data already sourced.
6. **First Nations weighting** — Census already supplies the population share; whether it should enter the Index is a governance question requiring consultation, not a technical one.

---

## 17. Reproducibility

The system is reproducible from documented artefacts:

- `schema.sql` — tables, the `venue_full` view, base security policies
- `auth.sql` — profiles, roles, row-level security, storage policy
- `models.sql` — saved models
- `tours.sql` — companies, works, tours, tour venues
- `dv2.sql` — DV2 columns, values and the updated view
- `/data/*.csv` — scored areas, census profiles, geometry, venues, configuration
- `gen_dashboard.py` — generates the complete single-file application

Source datasets are public: AEDC (Australian Early Development Census), ABS SEIFA 2021, ABS ASGS 2021 (boundaries, remoteness), ABS Census 2021 GCP, ABS ERP. Every transformation from source to sub-score is specified in §5 and implemented identically in the ingestion scripts and the client.

---

## 18. Glossary

**AEDC** — Australian Early Development Census. Triennial teacher-completed census of children in their first year of school, across five developmental domains.

**ASGS** — Australian Statistical Geography Standard. The ABS geographic framework defining SA2, SA3 and Remoteness Areas.

**DV2** — Developmentally vulnerable on two or more AEDC domains.

**Emotional maturity** — AEDC domain covering prosocial behaviour, anxiety, aggression and hyperactivity/inattention.

**ERP** — Estimated Resident Population.

**Frozen model** — the model snapshot stored against a tour, used for that tour's calculations in perpetuity.

**IRSD** — Index of Relative Socio-economic Disadvantage; the SEIFA index used here.

**Model** — the complete parameter set defining a scoring run (§9).

**Reach** — de-duplicated count of children 0–14 resident in the areas served.

**SA2 / SA3** — Statistical Area Level 2 (~10,000 people) and Level 3 (~50,000).

**SEIFA** — Socio-Economic Indexes for Areas.

**Sub-score** — an individual indicator transformed to the common 0–10 scale.

**Tier** — High, Medium or Low priority band derived from the Index by threshold.

---

*Children's Theatre Impact Index — National Children's Theatre Initiative. Theatre for Every Child.*
