# Deployment and rollback

**Production path:** GitHub `main` → Vercel (auto-deploy) → `waterfiltrationmaintenance.com`. DNS is at Hostinger (apex A records and `www` CNAME to Vercel). Cloudflare is not in the path.

## Deploying a change

1. Work on a branch; every push creates a Vercel preview URL (`*.vercel.app`, served with `X-Robots-Tag: noindex`).
2. Run `npm run content`, `node scripts/content-build/compile-react.js`, `npm run check` and `npm run build` locally; all must pass.
3. For any template or CSS change, run the visual check: screenshots of all sitemap URLs at 390/768/1280/1440 px before and after, plus `node scripts/qa/dom-parity.mjs`.
4. Merge to `main` only after review. Vercel deploys production automatically.
5. After deploy, check: home, one page per section, `/find-a-pro`, `/sitemap.xml`, `/robots.txt`, a redirect (`/reviews/whole-house-water-filters`), canonical tags.

## Rollback

- **Fastest:** Vercel → Project → Deployments → pick the last good production deployment → **Instant Rollback**. Last good deployment before the React-component migration: `dpl_3vC6eKPdtfWo5T3uaGQgDKSFbktf` (commit `16bbd8e`).
- **Code:** `git revert` the merge commit on `main` and push; Vercel redeploys.
- **DNS:** no DNS change was made in this migration. If DNS is ever moved, keep the old Hostinger zone unchanged so switching nameservers back restores the previous routing.
