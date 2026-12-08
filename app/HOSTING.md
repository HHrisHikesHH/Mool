# Hosting on Cloudflare (once, about 3 minutes)

1. Cloudflare dashboard, **Workers & Pages**, **Create**, **Import a repository** (Git), choose `HHrisHikesHH/Mool`. (If the repo is not listed, allow it in the Cloudflare GitHub app.)
2. Project name: `mool`. Production branch: `main`. Root directory: leave blank.
3. Build command: `cd app && npm ci && npm run build`
4. Deploy command: `cd app && npx wrangler deploy`
5. Save and deploy. The site appears at `https://mool.<your-subdomain>.workers.dev`.

Every merge to `main` redeploys. `app/wrangler.jsonc` already sets the single-page-app fallback. Branch builds give preview URLs.
