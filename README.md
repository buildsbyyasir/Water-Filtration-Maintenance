# WaterFiltrationMaintenance.com

Home water, private well & septic systems for US homeowners: 369 URLs.

Next.js (App Router) + TypeScript. Every page is prerendered to static HTML at build time with its own
title, meta description, canonical, robots, Open Graph tags and JSON-LD.

## Run
```bash
npm install
npm run dev       # http://localhost:3000
npm run build     # production build (what Vercel runs)
npm start
```

## How the content is produced
The pages are designed in a Claude Design canvas. Its source files are kept in `source/`:

- `source/canvas/*.dc.html`: page and component templates.
- `source/seo-manifest.json`: the URL, title, description, robots and schema for every page.
- `source/images/`, `source/diagrams/`: illustrations and labeled SVG diagrams.

`npm run content` (`scripts/content-build/build.js`) renders every page to an HTML fragment in
`content/pages/`, writes `content/manifest.json`, and copies images and diagrams to `public/`.
The 38 interactive pages (calculators, analyzers, planners) also get a small script in `public/_dc/p/`
that re-renders the page in the browser as inputs change. The script has no tracking and makes no network calls.

After editing anything in `source/`, run `npm run content` and commit the result.

## Routes
- `app/page.tsx`: home page.
- `app/[...slug]/page.tsx`: every other page from `content/manifest.json` (static, `dynamicParams = false`).
- `app/search`: client-side search over page titles and descriptions (noindex).
- `app/sitemap.ts`, `app/robots.ts`: sitemap of indexable pages only; robots.txt.
- `lib/pages.ts`: manifest loader and JSON-LD builder (no invented authors, ratings or reviews).

## Indexing
- Canonical URLs point to `https://waterfiltrationmaintenance.com`.
- Any `*.vercel.app` host sends `X-Robots-Tag: noindex, nofollow`, so only the custom domain is indexed.
- These pages are `noindex` until real data replaces their template text:
  - `/reviews/whole-house-water-filters`
  - `/tools/filter-compatibility-finder`
  - `/find-a-pro`
  - `/costs/water-softener-installation`
  - `/my-records` (private, by design)

## Still to do before full launch
- Owner and author details for the About and editorial pages.
- Real photos for the image slots.
- A backend for the contact form (the form does not send yet).
- Legal review of the Terms page.
