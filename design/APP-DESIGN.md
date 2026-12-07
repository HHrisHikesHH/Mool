# MŪL reader app: design and build plan (DRAFT for approval)

Clickable mock: `design/mock/index.html` (also published as an artifact). Goal: fail early. Build with Ep 1 and 2, host free, review the writing inside the app.

## Principles
1. **Phone first**, tall 4:5 crop of every painting, desktop gets a two-column layout.
2. **A theme per season** changes colours, fonts, ornaments, progress strip, page-turn feel, Sources panel look. Readability first: body text contrast at least 4.5:1, body size at least 17px, user size control.
3. **Culture on show**: each era's own motifs (S1 brick and seal, S2 lotus and edict pillar, S3 handbill and halftone, S4 concrete and one window).
4. **Honest by design**: a Sources ring on every page, find cards with credits, a "How we know" page.
5. **No girl, no ending**, anywhere in the UI, share cards, alt text or metadata.

## Themes (data, not code: one `theme.json` per season)
| Season | Palette | Display / body fonts (Devanagari, OFL via Fontsource) | Ornament |
|---|---|---|---|
| S1 | ochre, terracotta, bone, charcoal, amber accent | Rozha One / Tiro Devanagari Hindi | brick-course rules, seal borders, drain-line progress |
| S2 | indigo, saffron, gold-grey | Yatra One / Eczar | lotus-bead rules, pillar progress, wheel stamp |
| S3 | newsprint, black ink, red-brown (light theme) | Khand / Mukta | double rules, halftone, rubber stamps, taped photo frames |
| S4 | cool concrete, screen blue, one warm window | Poppins / Hind | thin lines, real photos |

## Pages
Gateway (four season gates, continue reading) · Season page (cover, era strip, episode list) · Reader (6 kinds: scene, silence, source line, find card, closing fact, Sources panel) · Timeline (5,000-year strip) · How we know (tags, method, open checks, image credits, the "our propaganda, for humanity" statement) · Settings (text size, light/dark, sound; saved on device only).

## Tech (free)
Vite + React + TypeScript static site, content from `story/s1/epNN/*.json`, images from `app/public/art/`. Missing image: a coded placeholder naming the prompt id. Hosting: Cloudflare Workers static assets (`wrangler.jsonc`, SPA fallback), connected to the repo so each merge deploys. Offline caching after the pilot. No backend, no accounts, no analytics.
The fact gate runs before every build; a failing gate fails the deploy.

## Build order
1. Skeleton, S1 and S2 themes, reader with all 6 page kinds, Sources panel, Ep 1 and 2 content, placeholders. 2. Gateway, Season page. 3. Your images dropped in. 4. Timeline, How we know, S3 and S4 themes, opening.
