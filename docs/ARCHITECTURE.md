# Architecture

**Stack:** Next.js 15 (App Router, static generation), React 19 Server Components, TypeScript (strict), deployed from GitHub to Vercel. No Tailwind: the original design CSS is kept as-is so the site looks exactly like the approved design.

## How a page is built

1. **Design source** — `source/canvas/*.dc.html` holds every page and template exactly as designed (header, footer, topic, calculator, hub and state templates, and each page's content as structured data).
2. **Content build** — `npm run content` (`scripts/content-build/build.js`) reads the design source, writes `content/manifest.json` (URL, title, description, canonical, robots, schema, breadcrumbs, FAQ per page), collects the design CSS into `app/globals.css`, copies images, diagrams and fonts, and writes the browser bundles for interactive tools.
3. **React compile** — `node scripts/content-build/compile-react.js` turns every design template into a typed React Server Component in `components/dc/` (419 components) using the runtime in `lib/dc-runtime.tsx`. `components/dc/pages.ts` maps each page id to its component.
4. **Next.js** — `app/[...slug]/page.tsx` and `app/page.tsx` prerender every URL from the manifest (`generateStaticParams`, `dynamicParams = false`). `components/SitePage.tsx` renders metadata, JSON-LD and the page component.

Interactive tool pages (37, e.g. calculators) render the same markup on the server and are then driven by their client bundle in `public/_dc/p/`.

## Key folders

| Path | Purpose |
| --- | --- |
| `app/` | Routes, layout, sitemap, robots, API routes (`api/zip`, `api/contact`) |
| `components/SitePage.tsx` | Page shell: metadata, JSON-LD, body |
| `components/dc/` | Generated React Server Components (do not edit by hand) |
| `lib/pages.ts` | Manifest loader, metadata helpers, JSON-LD, share images |
| `lib/dc-runtime.tsx` | Template semantics for the generated components |
| `lib/lookup.ts` | ZIP lookup: Zippopotam, FCC, EPA SDWIS, USGS |
| `source/` | Design source, SEO manifest, images, diagrams, new-page data |
| `public/fonts/` | Self-hosted Inter, Poppins, JetBrains Mono (same files as Google Fonts) |
| `public/og/` | 1200x630 share images per section |
| `scripts/qa/dom-parity.mjs` | Compares rendered page bodies between two builds |

## Commands

```
npm run content                          # design source -> manifest, CSS, assets
node scripts/content-build/compile-react.js   # templates -> React components
npm run check                            # typecheck + ESLint
npm run build                            # Next.js production build
```
