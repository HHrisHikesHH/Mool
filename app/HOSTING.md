# Hosting on Cloudflare (Workers Builds, free)

Deploys are driven from the repo. The root `wrangler.jsonc` runs the build (`cd app && npm ci && npm run build`, which includes the fact gate) and serves `app/dist` with single-page-app fallback. Every merge to `main` redeploys.

Dashboard settings that must stay as they are: Build command **empty** (wrangler runs the build itself), Deploy command `npx wrangler deploy`, Root directory blank, Production branch `main`.
Do not add a `wrangler.jsonc` inside `app/`.
