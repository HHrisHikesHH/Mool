# MŪL reader app

Static React + Vite + TypeScript site. Reads the story straight from `../story/` (pages, episode info, image plan, `sources.json`). No backend, no accounts, no analytics, no sound. Reading position and text size are saved in the browser on the reader's own device only.

```
cd app
npm install
npm run dev      # local preview
npm run build    # runs the fact gate for every episode, type-checks, builds to app/dist
```
A failing fact gate fails the build, so nothing unchecked can deploy.

## Where images go (just drop files in and push)
```
app/public/art/opening/root.webp          # the opening tree-root image (prompt: style/prompt-pack/opening-root.md)
app/public/art/<episode id>/<image id>.webp   # e.g. app/public/art/s1e01/eye-open.webp
```
- `<episode id>` is the `id` in `story/s1/epNN/episode.json` (s1e01, s1e02...). `<image id>` is the key in that episode's `images.json` (eye-open, river, lane...). The ids are also printed on every placeholder in the app.
- Accepted: `.webp`, `.jpg`, `.png` (tried in that order). Portrait, about 4:5 or taller, 1200 px wide is plenty. Smaller files load faster: prefer webp or jpg.
- Real photos: same folder, same naming. Fill `credit` (and `sourceUrl`) in that episode's `images.json`: the credit then appears small under the picture. Until then the Sources sheet shows the Commons search link.
- No file yet: a placeholder is shown. Nothing breaks.

## Themes
One theme per season in `src/styles.css` (`[data-season="N"]`): colours, fonts (Fontsource, OFL), ornaments. S1 and S2 stories use theme 1 today; seasons 2 to 4 unlock when their episodes exist.

## Hosting (Cloudflare Workers static assets, free)
See `HOSTING.md`.

## Panels (graphic-novel reader)
Each page is one panel. Put the painting at `app/public/art/<epId>/<panelId>.webp` (or .jpg/.png), e.g. `app/public/art/s1e01/p04.webp`.
`panelId` is the page's `image` field if it is set (and not `none`), otherwise the page `id`. Until the file exists, a drawn stand-in shows.
Layout comes from the first words of the page's `brief`: `SILENCE` = black page, `EXTREME CLOSE`/eyes = wide strip (3:1), `SPLASH`/`CLOSE`/`MEDIUM`/`DOG EYE` = portrait (2:3), anything else = wide (3:2).
