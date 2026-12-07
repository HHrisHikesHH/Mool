# Episode 1 pilot: Hindi script and image plan (DRAFT for your review)

**What this is:** the full Hindi text of Ep 1 as 24 pages, each tagged with how we know it, plus the list of images it needs. The app comes in the next step.

## Where to read
- Text: `story/s1/ep01/pages.json` (each page: text, tags, sources, a short note readers see in the Sources panel).
- Images needed: `story/s1/ep01/images.json`.
- Sources panel notes (names, labels, contested points): `story/s1/ep01/episode.json`.
- Check it: `node tools/fact-gate.mjs` (fails if a page has no tag, cites a source we don't list, or uses a banned phrase like "Priest-King" or "आक्रमण").

## The 24 pages in one line each
1 eye opens · 2 the brick city · 3 lane, mason, Priya, the pup · 4 real drain photo · 5 "कभी न कभी काफ़ी नहीं" · 6 Priya names her Sakshi · 7 beads and weights · 8 beads reach Ur · 9 the raised pool (no claim who may enter) · 10 real Great Bath photo · 11 seal workshop · 12 "no word for that" and the bronze joke · 13 real Dancing Girl photo · 14 real seal photo · 15 generations pass · 16 rains weaken, first family leaves · 17 the lane empties, the cracked brick · 18 Sakshi stands in the lane's mouth · 19 the old woman takes the clay cart · 20 silence (cracked brick) · 21 east, a small new settlement · 22 fires in the north-west, Sakshi steps back · 23 silence (eye with fires) · 24 closing fact: no palace or temple that all scholars accept.

## Images: 12 painted (AI), 5 real
Real photos sit only on "find" pages and the last page, so a reader always knows whether they are looking at the past as we imagine it or at what was actually dug up. All 5 real ones still need to be picked from Wikimedia Commons with a free licence and credited; this environment cannot reach Commons.

## Honest flags
- I **left out** the claim "no Vedic fire altars at Indus sites". Some excavators (Kalibangan, Lothal) reported altar-like structures, and it is disputed. Noted on the Sources page.
- The last page says "no palace or temple **that all scholars accept**", not "none found", because some read parts of the citadel as ritual buildings.
- "Priya" and "Sakshi" are translations; the Sources page says so.
- All page numbers for Kenoyer, Ratnagar, Marshall, Mackay, Narasimhan and Shinde are still unchecked (copyright, not online here).
- Hindi was written by me, not a native editor. Please read for rhythm and tell me what sounds wrong.

## Season 1 image plan (added)
- `style/prompt-pack/03-s1-reference-sheets.md`: reference sheets for Sakshi at six ages, 15 people, and 7 places (real site photos named where they can serve as references).
- `style/prompt-pack/04-s1-image-list.md`: every image for eps 2 to 5 with its prompt: 35 painted, 5 real. With ep 1 that is about **47 painted and 10 real** for the season.
- Every real photo carries a Commons search link under the picture, so if a file fails to load the reader is still pointed to real photos.
