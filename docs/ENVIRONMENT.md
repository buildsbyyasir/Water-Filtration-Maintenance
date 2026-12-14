# Environment variables

Set in Vercel → Project → Settings → Environment Variables. Never commit values to GitHub.

| Variable | Required | Used by | Notes |
| --- | --- | --- | --- |
| `NEXT_PUBLIC_GOOGLE_MAPS_EMBED_KEY` | Optional | `/find-a-pro` map | Maps Embed API key restricted to the site's referrers. Public by design (browser). |
| `GOOGLE_MAPS_API_KEY` | Optional | `lib/lookup.ts` | Server-side Places (New) key. Not set today on purpose. |
| `SMTP_HOST` | For contact form | `app/api/contact` | e.g. `smtp.hostinger.com` |
| `SMTP_PORT` | For contact form | `app/api/contact` | `465` (SSL) |
| `SMTP_USER` | For contact form | `app/api/contact` | Sending mailbox, e.g. `contact@waterfiltrationmaintenance.com` |
| `SMTP_PASS` | For contact form | `app/api/contact` | Mailbox password. Secret. |
| `CONTACT_TO` | Optional | `app/api/contact` | Inbox that receives messages; defaults to `SMTP_USER`. |

Planned (not yet set): `NEXT_PUBLIC_GA4_ID` (Google Analytics 4), search-engine verification codes, IndexNow key.
