# WaterFiltrationMaintenance.com

Home water, private well & septic systems for US homeowners.
Next.js App Router + TypeScript. Design tokens match the supplied Gemini
reference mockups (deep slate teal #1F4E5F, amber #E8A33D, canvas #F8FAFC).

## Run
```bash
npm install
npm run dev     # http://localhost:3000
npm run build   # production build
npm start
```

## Structure
- `app/` — routes: homepage hub, 9 section hubs + guide topics, `/tools` + 28 tool pages,
  `/states` + 50 state pages (noindex until verified local data), `/professionals`,
  `/zip-lookup`, `/research`, `/search`, trust/legal pages, sitemap + robots.
- `lib/data.ts` — hubs, topics, 28 tool definitions, brands, states, search index.
- `lib/calc.ts` — validated calculation logic for every tool + .ics generation.
- `components/` — breadcrumbs (JSON-LD), ToolRunner (left inputs / right green result),
  Dashboard (localStorage), ConversionActionBox, filters/search/ZIP UI.
- `config/affiliates.ts` — central affiliate config; all partners disabled placeholders
  until real approvals/tracking URLs exist.
- `public/diagrams/` — 5 mandatory labeled SVG diagrams (separate files, never base64).
- `public/images/<category>/` — separate illustration assets per category.

## Integrity rules baked in
- No fake reviewers, credentials, test claims, prices, rankings or listings.
- State/ZIP/directory pages show honest no-data states instead of invented local data.
- Cost tools do arithmetic on reader-entered prices/rates only.
- State pages are noindex,follow and excluded from the sitemap until they hold
  >=3 verified local data points from official sources.
