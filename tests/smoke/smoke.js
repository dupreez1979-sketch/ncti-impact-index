// Playwright smoke run: opens the built app in Chromium with Supabase mocked,
// checks the main pages render without errors, and saves screenshots.
//
//   npm run smoke            (builds first, then runs this)
//
// No network is used. dist/index.html is served from a local HTTP server;
// Leaflet and Chart.js come from node_modules; supabase-js is replaced by
// tests/smoke/fake-supabase.js; REST and Storage calls get fixture data;
// map tiles get a plain grey square. Screenshots go to screenshots/ (git-ignored).
const http = require('http');
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { TABLES, GEOJSON, USER } = require('./fixtures');

const ROOT = path.join(__dirname, '..', '..');
const OUT = path.join(ROOT, 'screenshots');
const DIST = path.join(ROOT, 'dist', 'index.html');
const nm = p => path.join(ROOT, 'node_modules', p);
const SB_HOST = 'ezvpiobtzftmrqxdnebh.supabase.co';
// A 1x1 light-grey PNG, stretched by Leaflet into each map tile.
const TILE = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGP4/58BAAT/Av7m3mDnAAAAAElFTkSuQmCC', 'base64');

const WIDTHS = [
  { name: 'desktop', width: 1440, height: 900 },
  { name: 'tablet', width: 768, height: 1024 },
  { name: 'phone', width: 390, height: 844 },
];
const PAGES = ['venues', 'tours', 'about'];

function serve() {
  const html = fs.readFileSync(DIST);
  const srv = http.createServer((req, res) => {
    res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' });
    res.end(html);
  });
  return new Promise(r => srv.listen(0, '127.0.0.1', () => r(srv)));
}

async function route(context, blocked) {
  await context.route('**/*', async (rt) => {
    const req = rt.request();
    const u = new URL(req.url());
    if (u.hostname === '127.0.0.1') return rt.continue();
    if (u.hostname === 'cdnjs.cloudflare.com') {
      if (u.pathname.endsWith('chart.umd.min.js')) return rt.fulfill({ path: nm('chart.js/dist/chart.umd.js'), contentType: 'application/javascript' });
      if (u.pathname.endsWith('leaflet.min.js')) return rt.fulfill({ path: nm('leaflet/dist/leaflet.js'), contentType: 'application/javascript' });
      if (u.pathname.endsWith('leaflet.min.css')) return rt.fulfill({ path: nm('leaflet/dist/leaflet.css'), contentType: 'text/css' });
      if (u.pathname.includes('/leaflet/') && u.pathname.includes('/images/')) return rt.fulfill({ path: nm('leaflet/dist/images/' + path.basename(u.pathname)) });
    }
    if (u.hostname === 'cdn.jsdelivr.net' && u.pathname.includes('@supabase/supabase-js')) {
      return rt.fulfill({ path: path.join(__dirname, 'fake-supabase.js'), contentType: 'application/javascript' });
    }
    if (u.hostname === SB_HOST && u.pathname.startsWith('/rest/v1/')) {
      const table = u.pathname.slice('/rest/v1/'.length);
      const rows = TABLES[table];
      if (!rows) { blocked.push('unmocked table ' + table); return rt.fulfill({ status: 404, body: '{}' }); }
      // sbAll pages with a Range header; honour it so paging ends.
      const m = /(\d+)-(\d+)/.exec(req.headers()['range'] || '');
      const page = m ? rows.slice(+m[1], +m[2] + 1) : rows;
      return rt.fulfill({ json: page });
    }
    if (u.hostname === SB_HOST && u.pathname.includes('/storage/v1/object/') && u.pathname.endsWith('sa2_boundaries.geojson')) {
      return rt.fulfill({ json: GEOJSON });
    }
    if (u.hostname === 'server.arcgisonline.com') return rt.fulfill({ body: TILE, contentType: 'image/png' });
    blocked.push(req.url());
    return rt.abort();
  });
}

async function main() {
  if (!fs.existsSync(DIST)) throw new Error('dist/index.html missing: run "npm run build" first');
  fs.mkdirSync(OUT, { recursive: true });
  const srv = await serve();
  const base = `http://127.0.0.1:${srv.address().port}/`;
  const browser = await chromium.launch();
  const failures = [];
  const shots = [];
  try {
    for (const vp of WIDTHS) {
      const context = await browser.newContext({ viewport: { width: vp.width, height: vp.height }, deviceScaleFactor: 2 });
      const blocked = [];
      await route(context, blocked);
      await context.addInitScript(({ tables, user }) => {
        window.__SMOKE_TABLES = tables; window.__SMOKE_USER = user;
      }, { tables: TABLES, user: USER });
      const page = await context.newPage();
      const errors = [];
      page.on('pageerror', e => errors.push('pageerror: ' + e.message));
      page.on('console', m => { if (m.type() === 'error') errors.push('console: ' + m.text()); });

      const snap = async (label, opts = {}) => {
        const file = path.join(OUT, `${vp.name}-${vp.width}-${label}.png`);
        await page.screenshot({ path: file, fullPage: !!opts.fullPage });
        shots.push(path.relative(ROOT, file));
      };
      const check = (ok, msg) => { if (!ok) failures.push(`[${vp.name} ${vp.width}px] ${msg}`); };

      for (const pg of PAGES) {
        await page.goto(base + '#/' + pg);
        // Signed-in admin: the login gate must not show, the data must load.
        await page.waitForFunction(() => typeof V !== 'undefined' && V.length > 0, null, { timeout: 15000 })
          .catch(() => check(false, `${pg}: venue data never loaded`));
        await page.waitForTimeout(800); // let maps, charts and fonts settle
        const state = await page.evaluate(() => ({
          page: typeof curPage !== 'undefined' ? curPage : null,
          gateOpen: (g => !!g && getComputedStyle(g).display !== 'none' && !g.hidden)(document.getElementById('gateView')),
          loadErr: !!document.querySelector('.loaderr'),
          admin: typeof EDIT !== 'undefined' && EDIT === true,
        }));
        check(!state.gateOpen, `${pg}: login gate is showing`);
        check(!state.loadErr, `${pg}: "Couldn't load the data" shown`);
        check(state.admin, `${pg}: fake session is not admin`);
        check(state.page === pg, `${pg}: app opened page "${state.page}"`);
        await snap(pg, { fullPage: true });

        // Layout guards (see PR "Fix table header overlap and phone overflow").
        const lay = await page.evaluate(() => {
          const tables = [...document.querySelectorAll('table')]
            .filter(t => t.offsetParent && t.querySelector('thead th') && t.querySelector('tbody tr'))
            .map(t => {
              const th = t.querySelector('thead th').getBoundingClientRect();
              const tr = t.querySelector('tbody tr').getBoundingClientRect();
              return { name: t.className || t.closest('[id]')?.id || 'table', thBottom: th.bottom, rowTop: tr.top };
            });
          // A table wider than its card must be reachable: its wrapper has to scroll sideways.
          const clipped = [...document.querySelectorAll('.tblcard')].filter(c => c.offsetParent).map(c => {
            const t = c.querySelector('table'), w = c.querySelector('.tablewrap');
            return t && t.getBoundingClientRect().right > c.getBoundingClientRect().right + 1 && w && !/auto|scroll/.test(getComputedStyle(w).overflowX) ? (c.id || c.querySelector('table').className || 'table card') : null;
          }).filter(Boolean);
          const mc = document.querySelector('.maincol');
          return { tables, clipped, bodyW: document.body.scrollWidth, mainRight: mc ? mc.getBoundingClientRect().right : 0, vw: innerWidth };
        });
        if (vp.width >= 1024) {
          // At scroll 0 every table's header row must sit above its first data row.
          lay.tables.forEach(t => check(t.thBottom <= t.rowTop + 1,
            `${pg}: header row of ${t.name} overlaps its first data row (header bottom ${Math.round(t.thBottom)}px, first row top ${Math.round(t.rowTop)}px)`));
        }
        if (vp.width < 1024) {
          lay.clipped.forEach(c => check(false, `${pg}: ${c} is wider than its card and cannot be scrolled sideways`));
          check(lay.bodyW <= lay.vw, `${pg}: page is ${lay.bodyW}px wide on a ${lay.vw}px screen (horizontal overflow)`);
          check(lay.mainRight <= lay.vw + 1, `${pg}: main column ends at ${Math.round(lay.mainRight)}px, past the ${lay.vw}px screen edge`);
        }
      }

      // On desktop the Index table header should stay pinned under the site header while the page scrolls.
      if (vp.width >= 1024) {
        await page.goto(base + '#/venues');
        await page.waitForFunction(() => typeof V !== 'undefined' && V.length > 0, null, { timeout: 15000 });
        await page.waitForTimeout(500);
        await page.evaluate(() => window.scrollTo(0, 700));
        await page.waitForTimeout(200);
        const pin = await page.evaluate(() => {
          const th = document.querySelector('#venueTableCard thead th').getBoundingClientRect();
          const hdr = document.querySelector('header.site-header').getBoundingClientRect();
          return { thTop: th.top, hdrBottom: hdr.bottom };
        });
        check(Math.abs(pin.thTop - pin.hdrBottom) <= 2,
          `venues: after scrolling, table header is at ${Math.round(pin.thTop)}px, expected just under the site header (${Math.round(pin.hdrBottom)}px)`);
        await snap('venues-scrolled');
      }

      // Account menu (desktop header). On phones the account items live in the burger menu.
      await page.goto(base + '#/venues');
      await page.waitForFunction(() => typeof V !== 'undefined' && V.length > 0, null, { timeout: 15000 });
      await page.waitForTimeout(500);
      const acct = page.locator('#acctBtn');
      if (await acct.isVisible()) {
        await acct.click();
        const open = await page.locator('#usermenu.open').isVisible();
        check(open, 'Account menu did not open');
        await snap('account-menu');
        await page.mouse.click(5, vp.height - 5); // close it
      } else {
        check(vp.width < 1024, 'Account button hidden on a wide screen');
      }

      // Burger menu (shown under 1024px).
      const burger = page.locator('[data-burger]');
      if (await burger.isVisible()) {
        await burger.click();
        await page.waitForTimeout(300);
        check(await page.locator('#mobile-menu').isVisible(), 'Burger menu did not open');
        check((await burger.getAttribute('aria-expanded')) === 'true', 'Burger aria-expanded not true');
        await snap('burger-menu', { fullPage: true });
      } else {
        check(vp.width >= 1024, 'Burger button missing on a narrow screen');
      }

      errors.forEach(e => failures.push(`[${vp.name} ${vp.width}px] ${e}`));
      // Anything that tried to leave the machine and wasn't mocked.
      [...new Set(blocked)].forEach(b => failures.push(`[${vp.name} ${vp.width}px] unmocked request: ${b}`));
      await context.close();
    }
  } finally {
    await browser.close();
    srv.close();
  }
  console.log('Screenshots:\n  ' + shots.join('\n  '));
  if (failures.length) {
    console.error('\nSMOKE FAILED\n  ' + failures.join('\n  '));
    process.exit(1);
  }
  console.log('\nSMOKE PASSED');
}

main().catch(e => { console.error(e); process.exit(1); });
