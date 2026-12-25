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
**One path for panels:** drop the painting in `art-inbox/<epId>/<epId>-pNN.png` (e.g. `art-inbox/s1e01/s1e01-p04.png`). `tools/ingest-art.py` turns it into `app/public/art/<epId>/pNN.webp` and sets that page's `image` to `pNN` (it also drops the page's `brief`). The reader loads `app/public/art/<epId>/<image or page id>.(webp|jpg|png)`.
Until a file exists a drawn stand-in shows, shaped by the first words of the `brief`: `SILENCE` = black page, `EXTREME CLOSE`/eyes = 3:1 strip, `SPLASH`/`CLOSE`/`MEDIUM`/`DOG EYE` = portrait 2:3, otherwise wide 3:2.
Once a real image loads, its own proportions set the frame (clamped between 1:2 and 3.2:1), so a painting is never cropped to a guess. Silent pages (kind `silence`) show their picture without words; one whose picture is not ready yet is a black screen.

## App textures (Season 1 look)
Raw files go in `art-inbox/app/` (`wall-bg.png`, `frame-wide.png`; later `smear.png`, `walkers.png`, `brush-rule.png`). Run `python3 tools/ingest-app-art.py` to make `app/public/art/app/*` (wall, ink frame and its mask, landscape and rotated portrait). Fonts: Kadwa (title, Storyteller, Record, body) and Kalam (Sakshi, people).
