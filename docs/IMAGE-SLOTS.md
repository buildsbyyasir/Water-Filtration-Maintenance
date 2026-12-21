# Image and diagram slots: how to fill them

WaterFiltrationMaintenance.com has 640 hidden slots where an image or diagram belongs:
**322 diagrams** (SVG) and **318 photos** (WebP) on 319 pages. A slot is invisible on the
live site until its file exists. Once the file is added and the site is rebuilt, the picture
appears automatically under the right heading with its alt text and caption.

The full list is `docs/image-diagram-slots.csv`. Columns:

| Column | Meaning |
|---|---|
| status | `todo` or `done` (file exists) |
| kind | `diagram` or `image` |
| file_name | exact file name to create |
| save_to | folder for the file |
| page_url | live page, e.g. `/products/water-softeners` |
| source_file | page source in `source/canvas/` |
| place_after_heading | the H2 section the picture appears in |
| alt_text | alt text and caption (already set — do not change) |
| brief | what the picture must show |

## Rules (from the site owner — must be followed)

- Do not change the site's visual design, layout, CSS or templates.
- AI images and illustrations must never be presented as real field inspections, homeowner
  experiences, product tests or test results.
- No brand names, logos, real people, faces of identifiable people or copyrighted characters.
- Diagrams must not invent numbers: no local hardness, groundwater depths, setback distances,
  prices, licensing numbers or regulatory limits that are not already on the page with a source.
- No dangerous steps shown as DIY (live electrical work, opening/entering septic tanks,
  confined spaces, concentrated chemicals).
- Never put API keys, passwords or tokens in code, commits or chat. Keys live only in
  Vercel environment variables.
- Do not delete or overwrite existing images, pages or production resources.

## Diagrams (`kind = diagram`)

1. Make a clean SVG that follows `brief` and matches `alt_text`.
2. Use a `viewBox` (e.g. `viewBox="0 0 1200 800"`); the page reads its width/height from it.
   For mobile, prefer vertical or compact layouts with labels of at least ~18 px at 1200 wide.
3. Site colors: navy `#0F172A`, teal `#1F4E5F`, sky `#0369A1`, light `#F1F5F9`,
   border `#E2E8F0`, accent `#E8A33D`. Font: Inter, system-ui, sans-serif.
4. Save as `source/diagrams/<file_name>`. No external fonts, images or scripts inside the SVG.

## Photos (`kind = image`)

1. Generate the picture from `brief` (realistic, no brands, no text overlays).
2. Name the original after the slot, e.g. `softener-brine-tank-salt-level.jpg`, and put all
   of them in one folder.
3. Convert and copy them in one step (makes the 1536 px and 768 px WebP files):

   ```
   python3 scripts/content-build/add_slot_images.py <folder>
   ```

   Files whose name matches no image slot are skipped and listed.

## Build and check

```
python3 scripts/content-build/gen_pages.py        # fills slots whose files exist
python3 scripts/content-build/export_slots.py      # refreshes the status column
npm run content
node scripts/content-build/compile-react.js
npm run check                                      # must report 0 errors
npx next build                                     # must build all pages
```

Then open a few changed pages (desktop and ~390 px mobile) and confirm the picture sits under
the right heading and nothing else moved.

## Publishing

Work on a branch (e.g. `images-workshop`) and open a pull request. Vercel builds a preview for
it. Merging to `main` deploys to production — only merge after the site owner approves.

## Dec 17, 2026 — final Drive image set

- 27 owner Drive illustrations placed in the section each one explains: `source/new-pages/zzzz_final_images.py` (`FINAL` list: page, heading, SEO file name, alt, caption). `gen_pages.py` (`place_after`) puts each one after the heading's first block and re-places it on every run.
- Replaced on the site: the Water Softener Installation Cost guide image (`water-softener-and-brine-tank.webp`, same name and size, better illustration); the lab-bottle/septic fallback pictures on About, Contact, Accessibility and Corrections (now the general home-water-systems image the other trust pages use).
- Rejected from the Drive folder: hands inside an open pressure switch (live wiring), a lit UV lamp held outside its chamber, blueprint drawings with invented dimensions, a septic flow arrow pointing the wrong way, pumping through the outlet riser, filters ahead of the pressure tank, a well with both a submersible and a jet pump, a PRV with a bypass around it, and near-duplicates of images already live.

## Image check, Dec 21, 2026

- Fixed technical errors in five live images (anode rod, water heater flushing, softener drain air gap, copper stain crop, septic pump chamber).
- Replaced the weak vector base images with owner-supplied Drive illustrations or AI-generated illustrations (bfl/flux-2-flex via Vercel AI Gateway). None of these are photographs of real installations.
- Kept four original drawings (UV system, TDS meter, expansion tank, rainwater first flush).
- Added 13 more owner-supplied Drive images (see `source/new-pages/zzzz_final_images.py`).
- Alt text and captions for replaced base images live in `scripts/content-build/blob_text.py`. Edit them there when a picture changes.
