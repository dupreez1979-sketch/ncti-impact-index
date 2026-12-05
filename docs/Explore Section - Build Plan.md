# Explore

## A community map explorer for identifying priority and pilot communities

**Status:** approved, in build · August 2026

**Decisions taken**

1. **Postcode geography: dropped.** SA2, SA3 and State only.
2. **Focus lens stays separate from the Model** and cannot affect subsidy.
3. **Explore is available to all roles**, viewers included.
4. **Default map colouring is the Impact Index.**
5. **Catalogue is closed for now**; further datasets to be considered later.

---

## 1. What Explore is, and how it differs from Index

The two sections answer different questions and work on different units.

| | **Index** (existing) | **Explore** (new) |
|---|---|---|
| Unit of analysis | The venue (161) | The community (2,353 SA2s) |
| Question | Where should we tour, and what subsidy applies? | Where should we focus, and where are the gaps? |
| Default view | List | **Map** |
| Output | Tours, subsidy, funder reports | Shortlisted focus communities, pilot candidates |
| Anchored by | Venues we already know | The whole country, venue or no venue |

The crucial difference: Index can only ever tell you about places that already have a venue in our register. Explore starts from every community in Australia and lets the venues be one layer among many. That is what makes gap-finding possible.

Both share one scoring engine and one Model panel, so a change to the model is reflected in both instantly.

---

## 2. Navigation

Top-level navigation becomes four items:

```
Index  ·  Explore  ·  Tours  ·  About
```

Inside Explore, the same toolbar grammar already used everywhere:

```
[ Map | List | Analysis ]     filter chips…     [ Filters (n) ]  [ Report ▾ ]
```

with **Map** as the default view. The workbench rail on the left carries two panels:

```
⚙  Model          identical to Index, shared state
🗺  Map builder    replaces Subsidy in this section
```

Mobile keeps the same bottom tabs, gaining Explore, and the workbench becomes the horizontal strip already used on the Index page.

---

## 3. The three views

### Map (default)

Full-bleed choropleth of the chosen geography, coloured by whatever the Map builder is set to. Click any community for a profile card: name, code, its Impact Index and tier, the active layer's value, children 0 to 14, venues present, distance to nearest venue, and a full data readout. A "Add to focus set" button sits on that card.

### List

The same communities as a sortable, filterable table: code, name, state, geography, Impact Index, tier, the active layer value, children, venue count. Everything the Index list already does (grouping, paging, sorting, sticky headers) applies here.

### Analysis

Charts describing the current filtered set of communities: distribution of the active layer, tier mix, children by tier, top and bottom communities, state comparison, and a scatter of any two chosen measures (for example disadvantage against distance to nearest venue). This is where concentration patterns become visible.

---

## 4. Geography switching

Three levels, selected in the Map builder:

| Level | Count | How it is drawn | Confidence |
|---|---|---|---|
| **SA2** | 2,353 | Native boundaries, already loaded | Exact |
| **SA3** | 358 | SA2 polygons grouped by the first 5 digits of the code | Exact |
| **State** | 9 | SA2 polygons grouped by the first digit | Exact |

**Postcode is not included.** We do not hold postcode boundaries, and postcodes are not statistical geography, so every measure we carry would have to be approximated onto them. Every level in Explore is therefore exact, which keeps the section defensible without a caveat attached to a whole geography. The venue Area Checker keeps its postcode lookup, which is a different job.

**Aggregation rule when the level is coarser than SA2.** Counts (children, venues) sum. Rates and scores (AEDC percentages, Index, decile) are averaged weighted by child population, never a plain average of areas. This must be stated in the interface, because a plain average of areas is the classic way to make a statistic quietly wrong.

---

## 5. The Map builder

This replaces the Subsidy panel when you are in Explore. Four sections, following the pattern the Model panel already uses.

### 5.1 Geography
SA2 · SA3 · State, as above.

### 5.2 Colour by

A single scrollable, hierarchical catalogue. One selection at a time drives the map colour.

```
▸ Impact Index
    Impact Index (0 to 10)
    Priority tier
    Subsidy rate

▸ AEDC 2024  (children developmentally vulnerable or at risk)
    Emotional maturity
    Physical health and wellbeing
    Social competence
    Language and cognitive skills
    Communication and general knowledge
    Vulnerable on one or more domains (DV1)
    Vulnerable on two or more domains (DV2)
    On track on all five domains

▸ Disadvantage
    SEIFA IRSD decile

▸ Remoteness
    Remoteness class

▸ Children
    Aged 0 to 4
    Aged 5 to 9
    Aged 10 to 14
    Total 0 to 14
    Children as a share of population

▸ Community profile  (ABS Census 2021)
    Median age · Median household income · Median rent
    Year 12 completion · Unemployment · One-parent families
    Rented homes · Social housing · First Nations · Language other than English

▸ Cultural infrastructure
    Venues in this community
    Distance to nearest venue
    Has a venue (yes/no)

▸ Focus lens   (see 5.4)
    [any saved lens]
```

Groups are collapsed by default with the Impact Index group open, so the list is manageable at a glance and expands only where you are working.

### 5.3 Classification and colour

- **Method:** quantiles (default), equal interval, or natural breaks
- **Classes:** 3, 5 or 7
- **Ramp:** sequential (single hue) for magnitudes, diverging for measures with a meaningful midpoint such as SEIFA decile 5, and the existing tier colours for tiers
- **Reverse ramp** toggle, since for some measures high is bad and for others high is good
- **Opacity** slider so the basemap reads through
- A live legend with the class breaks and the count of communities in each

### 5.4 Focus lens: the community builder

This is the heart of it, and it is deliberately distinct from the Model.

- **The Model** produces the Impact Index from the four formal indicators. It drives tiers and subsidy, it is frozen to tours, and it is the instrument we publish. It should not be casually extended.
- **A Focus lens** is an exploratory composite for finding communities. Pick any two to five measures from the catalogue, give each a weight, and the map colours by the combined result. It never touches subsidy.

Example lens: "Pilot candidates" = DV2 40% + SEIFA 30% + children 0 to 14 20% + distance to nearest venue 10%.

Each measure is normalised to 0 to 100 across the current geography before weighting, so measures in different units can be combined. Lenses are named, saved, starred and reordered exactly like saved models, and stored in their own table.

### 5.5 Overlays

Independent toggles drawn on top of whatever colouring is active:

- Venues (dots, coloured by tier)
- Gaps: communities meeting a need threshold with no venue within *n* km
- Concentration: communities whose neighbours also exceed the threshold
- State boundaries
- Active tour venues, when a tour is active

---

## 6. Finding gaps and concentrations

Two derived measures, computed in the browser from data already present.

**Distance to nearest venue.** For each community centroid, the straight-line distance to the nearest venue. Cheap to compute for 2,353 areas and instantly useful: a high-need community 300 km from the nearest venue is a different proposition from one 15 km away.

**Gap score.** A simple, explainable combination: need (the active layer or lens, normalised) multiplied by isolation (distance, capped and normalised). High gap score means high need and nothing nearby. This becomes a catalogue field like any other, so it can be mapped, sorted, filtered and charted.

**Concentration.** For each community above the threshold, count how many of its neighbours are also above it. Clusters of adjacent high-need communities are the natural shape of a pilot region, and they show up immediately when this drives the colouring.

---

## 7. Focus sets: the shortlisting workflow

The purpose of the section is to end with a defensible list of communities, so the workflow should end in an artefact.

1. Set the geography and the lens or layer.
2. Filter down (state, tier, index range, any catalogue field, gap score).
3. Click communities on the map, or tick them in the list, to add them to a **focus set**. The selection tray already used in Index appears with live totals: communities, children 0 to 14, venues present, communities with no venue, average index.
4. Name and save the set. Saved sets appear as chips, reload instantly, and can be shared because everyone reads the same database.
5. **Report → Focus set report** produces a PDF: the map, the communities grouped by state with their scores and children, the lens definition and weights, the venue coverage and gaps, and totals.

That report is the thing you would take into a pilot conversation.

---

## 8. Data work required

Explore is readable by every approved user, viewers included. Saving a focus lens or a focus set writes to the database, so those remain admin actions; a viewer can open, map, filter, chart and report on anything, but cannot save a lens or set.

| Item | Status | Work |
|---|---|---|
| SA2 boundaries | Loaded | None |
| Impact Index sub-scores | Loaded | None |
| Children by age band | Loaded per venue only | Load for **all** 2,353 SA2s, not just venue areas |
| SEIFA decile | Loaded per venue only | Same |
| AEDC emotional maturity, DV2 | Loaded as sub-scores | Keep, plus raw percentages |
| AEDC other five domains, DV1, on track five | **In the source files, not loaded** | New table `aedc_sa2` and `aedc_sa3`, 8 measures each |
| Census profile | Loaded for all SA2/SA3 | None |
| Venues | Loaded | None |
| Distance to venue, gap, concentration | Not present | Computed in the browser at load |

The significant piece is that today the app only holds demographic detail for *venue* areas. Explore needs it for every community. That is one new table plus an extension of `sa2_scores`, both straightforward, and the AEDC files you have already provided contain everything needed.

**Payload.** Roughly 2,353 rows by about 30 fields, which is well under a megabyte compressed and loads in the same call pattern as the existing scores. No performance concern. Recolouring 2,353 polygons is already what the Index map does.

---

## 9. Build phases

Each phase is usable on its own.

| Phase | Contents | Size |
|---|---|---|
| **1. Shell** | Explore nav item, three views with Map default, shared Model panel, Map builder skeleton, colour by Impact Index (default) / tier / children / SEIFA / remoteness, SA2 and SA3 geographies, community profile card | M |
| **2. Full data** | `aedc_sa2` and `aedc_sa3` tables, all eight AEDC measures, per-community children and SEIFA for the whole country, full catalogue with hierarchy | M |
| **3. Cartography** | Classification methods, class counts, ramps, reverse, opacity, live legend, List and Analysis views complete | M |
| **4. Finding** | Distance to nearest venue, gap score, concentration, overlays, scatter chart | M |
| **5. Focus lens and sets** | Lens builder, saved lenses, focus sets, selection tray, Focus set report | L |

---

## 10. Open items

The five decisions in the review version of this plan have all been settled and are recorded at the top. The remaining open item is the catalogue itself: further datasets, such as school enrolment, transport access or arts participation, are deliberately out of scope for this build and will be considered once the section is in use.
