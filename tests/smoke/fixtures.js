// Synthetic data for the Playwright smoke run. Nothing here is real:
// venue names are invented, SA2 codes are made up, scores are deterministic.
// Shapes follow the live tables and the venue_full view (supabase/schema.sql).

// Town centres give the map a believable spread across Australia.
const TOWNS = [
  ['NSW', 'Broken Hill', -31.95, 141.47, 'Remote Australia'],
  ['NSW', 'Dubbo', -32.25, 148.60, 'Inner Regional Australia'],
  ['NSW', 'Parramatta', -33.81, 151.00, 'Major Cities of Australia'],
  ['NSW', 'Lismore', -28.81, 153.28, 'Inner Regional Australia'],
  ['VIC', 'Mildura', -34.19, 142.16, 'Outer Regional Australia'],
  ['VIC', 'Geelong', -38.15, 144.36, 'Major Cities of Australia'],
  ['VIC', 'Bendigo', -36.76, 144.28, 'Inner Regional Australia'],
  ['QLD', 'Mount Isa', -20.73, 139.49, 'Remote Australia'],
  ['QLD', 'Cairns', -16.92, 145.77, 'Outer Regional Australia'],
  ['QLD', 'Toowoomba', -27.56, 151.95, 'Inner Regional Australia'],
  ['WA', 'Kalgoorlie', -30.75, 121.47, 'Remote Australia'],
  ['WA', 'Broome', -17.96, 122.24, 'Very Remote Australia'],
  ['WA', 'Bunbury', -33.33, 115.64, 'Inner Regional Australia'],
  ['SA', 'Whyalla', -33.03, 137.58, 'Outer Regional Australia'],
  ['SA', 'Mount Gambier', -37.83, 140.78, 'Outer Regional Australia'],
  ['TAS', 'Burnie', -41.05, 145.91, 'Outer Regional Australia'],
  ['NT', 'Alice Springs', -23.70, 133.88, 'Remote Australia'],
  ['NT', 'Katherine', -14.47, 132.26, 'Very Remote Australia'],
  ['ACT', 'Belconnen', -35.24, 149.07, 'Major Cities of Australia'],
  ['TAS', 'Launceston', -41.44, 147.14, 'Inner Regional Australia'],
];
const REM = { 'Major Cities of Australia': 0, 'Inner Regional Australia': 2.5, 'Outer Regional Australia': 5, 'Remote Australia': 7.5, 'Very Remote Australia': 10 };
const STATE_DIGIT = { NSW: 1, VIC: 2, QLD: 3, SA: 4, WA: 5, TAS: 6, NT: 7, ACT: 8 };

// Small deterministic pseudo-random so screenshots are stable run to run.
let seed = 7;
const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
const r1 = x => Math.round(x * 10) / 10;

const SA2 = [], VENUES = [], FEATURES = [];
TOWNS.forEach(([state, town, lat, lng, ra], i) => {
  const sa3 = `${STATE_DIGIT[state]}0${String(i + 1).padStart(3, '0')}`;
  const sa2 = `${sa3}${String(1000 + i).slice(-4)}`;
  const decile = 1 + Math.floor(rnd() * 10);
  const e2 = r1(rnd() * 10), d2 = 11 - decile, r2 = REM[ra];
  const ch = 800 + Math.floor(rnd() * 6000);
  SA2.push({
    sa2_code: sa2, sa2_name: town, e2, d2, r2, e3: r1((e2 + 5) / 2), d3: d2, r3: r2,
    v2: r1(rnd() * 10), v3: null, ch, hv: 1, irsd: 850 + Math.floor(rnd() * 250),
    pe2: r1(rnd() * 10), pd2: r1(rnd() * 10), pr2: r1(r2), pv2: r1(rnd() * 10),
    pe3: null, pd3: null, pr3: null, pv3: null,
    db2: r1(rnd() * 300), pdb2: r1(rnd() * 10), db3: null, pdb3: null,
  });
  VENUES.push({
    id: i + 1, name: `${town} ${i % 3 ? 'Arts Centre' : 'Civic Theatre'} (sample)`, state,
    status: i === 7 ? 'Prospective' : 'Active', postcode: String(2000 + i * 37),
    sa2code: sa2, sa3code: sa3, sa2name: town, ll: [lat, lng],
    sa2: { em_pct: r1(e2 * 5), decile, ra, em_sub: e2, seifa_sub: d2, rem_sub: r2, census: {} },
    sa3: { em_pct: r1(e2 * 4), decile, ra, em_sub: r1((e2 + 5) / 2), seifa_sub: d2, rem_sub: r2, census: {} },
    childSA2: { a: [Math.round(ch * .3), Math.round(ch * .35), Math.round(ch * .35)], t: ch },
    childSA3: { a: [ch, ch, ch], t: ch * 3 },
  });
  const d = 0.6; // a square "community" around each town
  FEATURES.push({ type: 'Feature', properties: { c: sa2 }, geometry: { type: 'Polygon',
    coordinates: [[[lng - d, lat - d], [lng + d, lat - d], [lng + d, lat + d], [lng - d, lat + d], [lng - d, lat - d]]] } });
});

const COMPANIES = [
  { id: 1, name: 'Sample Theatre Company', address: null },
  { id: 2, name: 'Another Sample Company', address: null },
];
const SHOWS = [
  { id: 1, company_id: 1, title: 'The Paper Boat (sample)' },
  { id: 2, company_id: 2, title: 'Night Garden (sample)' },
];
const TOURS = [
  { id: 1, show_id: 1, name: '2027 National Tour (sample)', model: null, sources: null, default_fee: 12500, archived: false },
  { id: 2, show_id: 2, name: 'Regional WA Tour (sample)', model: null, sources: null, default_fee: 9800, archived: false },
];
const TOUR_VENUES = [];
let tvId = 1;
VENUES.forEach((v, i) => {
  TOUR_VENUES.push({ id: tvId++, tour_id: 1, venue_id: v.id, fee: 12500, subsidy_confirmed: i % 4 === 0 });
  if (v.state === 'WA') TOUR_VENUES.push({ id: tvId++, tour_id: 2, venue_id: v.id, fee: 9800, subsidy_confirmed: false });
});

const USER = { id: '00000000-0000-0000-0000-000000000001', email: 'smoke.admin@example.test' };
const PROFILES = [{ id: USER.id, email: USER.email, name: 'Smoke Test Admin', role: 'admin', must_change_password: false, created_at: '2026-01-01T00:00:00Z' }];

const TABLES = {
  venue_full: VENUES,
  sa2_scores: SA2,
  app_config: [],
  models: [],
  venue_catchments: [],
  companies: COMPANIES,
  shows: SHOWS,
  tours: TOURS,
  tour_venues: TOUR_VENUES,
  indicator_runs: [],
  profiles: PROFILES,
  audit_log: [],
  community_sa2: [],
  community_sa3: [],
};
const GEOJSON = { type: 'FeatureCollection', features: FEATURES };

module.exports = { TABLES, GEOJSON, USER };
