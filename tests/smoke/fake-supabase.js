// Stands in for supabase-js in the browser during the smoke run.
// It is served in place of the jsdelivr CDN script, so the app's own
// `window.supabase.createClient(...)` gets this fake. Reads come from
// window.__SMOKE_TABLES (injected by smoke.js); writes succeed and change nothing.
(function () {
  const T = () => window.__SMOKE_TABLES || {};
  const USER = () => window.__SMOKE_USER;
  function query(table) {
    let rows = (T()[table] || []).slice(), single = false;
    const q = {
      select() { return q; }, order() { return q; }, limit(n) { rows = rows.slice(0, n); return q; },
      eq(col, val) { rows = rows.filter(r => String(r[col]) === String(val)); return q; },
      in(col, vals) { rows = rows.filter(r => vals.map(String).includes(String(r[col]))); return q; },
      gte() { return q; }, lte() { return q; }, ilike() { return q; }, match() { return q; },
      insert(v) { rows = [].concat(v); return q; }, update() { return q; }, upsert() { return q; },
      delete() { rows = []; return q; }, single() { single = true; return q; }, maybeSingle() { single = true; return q; },
      then(ok, bad) {
        const data = single ? (rows[0] || null) : rows;
        return Promise.resolve({ data, error: null }).then(ok, bad);
      },
    };
    return q;
  }
  const session = () => ({ access_token: 'smoke-token', token_type: 'bearer', user: USER() });
  window.supabase = {
    createClient() {
      return {
        from: query,
        auth: {
          getSession: async () => ({ data: { session: session() }, error: null }),
          onAuthStateChange: () => ({ data: { subscription: { unsubscribe() {} } } }),
          signInWithPassword: async () => ({ data: { session: session() }, error: null }),
          signOut: async () => ({ error: null }),
          updateUser: async () => ({ data: {}, error: null }),
          resetPasswordForEmail: async () => ({ data: {}, error: null }),
          signUp: async () => ({ data: { user: USER() }, error: null }),
        },
        storage: { from: () => ({ download: async () => ({ data: null, error: null }) }) },
      };
    },
  };
})();
