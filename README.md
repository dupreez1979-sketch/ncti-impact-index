# Children's Theatre Access Index

A live modelling and touring-subsidy dashboard for the National Children's Theatre Initiative. Invitation only. Live at ctii.childrenstheatre.com.au.

```
npm install        # once (jsdom, Playwright, Leaflet and Chart.js for tests)
npm run build      # python3 build.py -> dist/index.html
npm test           # all jsdom suites
npm run check      # build + test
npm run smoke      # build + Playwright screenshots with Supabase mocked (screenshots/)
```

Before the first smoke run on a new machine: `npx playwright install chromium`.

Netlify builds on every push (`netlify.toml`): branches and pull requests get preview URLs, `main` goes live.

- `CLAUDE.md`: working rules for Claude Code and contributors
- `HANDOVER.md`: full project record (method, features, database, decisions, open items)
- `supabase/README.md`: migrations and applied state
- `docs/`: method specification, technical paper, Explore plan

The app is generated from `build.py`. Do not hand-edit `dist/index.html`.

© 2026 National Children's Theatre Initiative
