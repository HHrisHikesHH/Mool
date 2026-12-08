# Visual guide v2: cinematic gravitas (DRAFT for approval; replaces v1)

> **2026-12-08:** the look and style plate are replaced by `art-direction.md` (approved, style plate v3.2). Workflow and checklist below still apply.

**Medium:** reading app, one painting per page where a page needs one, made in ChatGPT (the user's Go plan). Real archival photos on "find" pages. Everything else is free.
**North star:** the same gravitas as the writing. Scale against one human face; light like a held breath; time slowed to a stop. We never name a living director or artist in prompts. We describe the look.

## The look (every painted image shares it; text lives in `s1-prompts.json` > blocks > style)
1. **Scale.** Tiny figures against vast sky, land, walls or fire.
2. **Backlight and rim light.** One dominant light source, long shadows, silhouettes.
3. **Desaturate, then one accent.** Ash, bone, ochre, charcoal, plus one saturated colour per image.
4. **Crushed shadows, high contrast.** Black is allowed.
5. **Frozen motes.** Dust, ash, embers or seeds hang in the air as if time has slowed.
6. **Monumental framing.** Low camera and symmetry for power and place; level and still for ordinary life.
7. **The held moment.** The brick before it is set, the hand before it moves. Never the act itself.
8. **Return to the same angle.** A place we revisit (the lane) is painted from the identical camera, so change is the story.
9. **Silence.** Some pages carry an image and no words.
10. **Quiet faces.** Real, not theatrical. No grimace, no shock.
Painted texture and film grain. Not photographic, not 3D, not cartoon, no text.

## Palette by season
| Season | Colours | Accent |
|---|---|---|
| S1 The Construction | ochre, dust, terracotta, bone; blue-green water in ep 1 only | amber (fires from ep 1.7 on) |
| S2 The Refusals | deep blue, gold-grey, saffron | saffron |
| S3 The Modern Battle | newsprint grey, khaki, white cotton, monsoon green-grey | red-brown |
| S4 The Unfinished War | cool daylight, concrete, screen-blue | one warm window |

## Sakshi
Ordinary brown short-coated dog, **left ear folded** in every era. Eyes dark brown, steady. Never cute, never humanised. Condition by era (fed in ep 1, lean and outside from ep 3). Three sheets keep her one dog: young, fed adult, lean. The eye close-up opens and closes ep 1.

## What we took from the Betal workflow, and what we changed
| Betal (checked in `content/art/chatgpt`) | MOOL |
|---|---|
| A **style plate** painted first, attached to every later image as "style reference only" | Same. Painted-epic style plate, kept and attached everywhere |
| **Character sheets** (three views + close-up), attached by name; a **new chat per image**; do not ask ChatGPT to read the repo; paste the block | Same |
| One markdown file per image with the whole prompt in one copy block; a **START.md order table** saying what to attach | Same, but the files are **generated** from one data file (`s1-prompts.json`) by `tools/build-prompts.mjs`, so a wording change reaches every prompt |
| Rajasthani miniature style, jewel colours | Replaced by the cinematic painted look above |
| "Kept" earlier painting attached to keep a place consistent | Same, plus **place plates** (an empty version of each recurring place) and real-site photos as optional layout references |
| Long "Do not include" lists per image | One shared list plus a short per-image extra |
| Image animated in parts | Not needed (no animation) |
| Not planned: real photos | **Find cards** with a free, credited archival photo and a Commons link, so the reader always knows what was dug up and what is painted |

## Workflow
1. `style/prompt-pack/START.md` is the order. Do rows 1 to 27 (sheets), then scenes.
2. Per image: new chat, attach what the row lists, paste the file's block, send.
3. Keep one, save it as `<id>.png`, check it against the list below, put the webp in `app/public/art/s1e01/` named as in `images.json`.
4. Real photos: follow `findAt` in `images.json`, take only a public-domain or CC picture, fill `credit` and `sourceUrl`.
5. Aspect: 3:2, subject in the central 60 percent, so a phone crop to 4:5 keeps it.

## Image checklist
1. Left ear folded (when Sakshi is shown)? 2. One accent only, the rest desaturated? 3. One clear light source and a long shadow? 4. Same camera as before for a returning place? 5. No modern objects? 6. Faces quiet, hands right? 7. No text? 8. **No young woman beside the dog** (reveal protection)? 9. Same world as the previous page?

## Real people (S3 and S4)
Historical figures are real. Show them with dignity, from behind, in silhouette or in groups; a face only as a likeness drawn from a public-domain photograph, never mocking or sexualised. If ChatGPT refuses, use silhouette or hands, never a swapped face. Decide before S3.
