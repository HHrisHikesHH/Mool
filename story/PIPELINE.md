# MOOL panel pipeline (the single entry point for every image). Any AI or person can follow this; nothing lives in a chat memory.

**Purpose.** A picture must never contradict the place, the cast, the props, the story beat or its neighbours (Ep 3 p08-p11 did: an open door that was shut, a stick from nowhere, Hari aged 5 then 14, a pupil on the wrong side). Rule: **facts live in data files; prompts, QA and maps are generated from them; a checker fails on contradictions; no picture is ingested without a recorded pass.**

**Honest limit.** The checker proves records, prompts and neighbours agree. It cannot make an image model draw correctly (it ignores left/right, counts and ages). So the image-QA step below is the real gate.

## 1. Where everything is
| What | File |
|---|---|
| One plan per place (anchors in paces, stations with camera angle and field of view, fixtures with states). North = the wall. | `story/world/lane.md` (add `ghat.md`, `square.md` the same way) |
| Cast: born year (age = year - born, computed), height, look, never-list | `story/world/cast.md` |
| Props: SIZE and poses | `story/world/props.md` |
| Reference sheets and their status (approved / pending / missing), what each covers | `story/world/sheets.md` |
| Approved empty-location plate per station (attached as a reference, never edited in a chain) | `story/world/plates.md` |
| One record per panel (only the CHANGES; state carries forward) | `story/s1/epNN/shots.md` |
| QA file per panel (pre-filled) | `story/s1/epNN/qa/pNN.md` |
| Which image version is live per panel | `story/s1/epNN/versions.md` (append-only) |
| Generated prompts (never hand-edit) | `style/prompt-pack/epNN/gen/` |
| Prompt blocks (look, manner, canvas, do-not) | `style/prompt-pack/blocks/` |
| Map page | `story/s1/epNN/storyboard.html` (generated) |

## 2. The procedure, in order. Do not skip a step; do not start a step before the one above is done.
1. **Plan the place.** Draw it in `world/*.md` (anchors, stations). If the geography changes, change it here only, then re-make every sheet, plate and prompt that depends on it.
2. **Sheets.** Make and approve every sheet a panel will attach (`sheets.md`): location, characters at the shown age, a composite (e.g. Hari at 11 beside the 12-year-old pupil) when it saves an attachment. Commit the files to `style/prompt-pack/sheets/epNN/`. ChatGPT takes 4 attachments.
3. **Cast and props** files complete (born year, height, SIZE).
4. **Write the shot records** (section 3). Run `python3 tools/shotcheck.py s1e03`. Fix until it says OK.
5. **Look at the map:** `python3 tools/storyboard.py s1e03`, open `story/s1/ep03/storyboard.html`. Is everyone where the story says?
6. **Stamp captions:** `python3 tools/shotcheck.py --stamp` (after re-reading each caption against its beat). If a caption is edited later, the checker fails until the record is re-read and re-stamped.
7. **Build prompts:** `python3 tools/build-prompt.py s1e03 p09`. It refuses while a sheet is not approved or more than 4 attachments are needed. Corrections go into the RECORD, then rebuild; never append a correction to a prompt.
8. **Generate** (new chat per image). **At most one edit per image** (edits lower quality); a problem panel is regenerated from the rebuilt prompt.
9. **QA (the real gate):** `python3 tools/qa-make.py s1e03 p09`. Open previous, this, next picture and the storyboard map side by side. Mark every line `[x]` pass or `[!]` fail with a note after `--`. Fill `image_file`, `image_sha1` (`sha1sum file`), `reviewer`, set `verdict: pass` only if every line passes. A failure goes in the improvement sheet with the exact cause.
10. **Ingest:** `python3 tools/ingest-art.py s1e03` (it calls `tools/ingest-gate.py`: refused without a passing QA on that exact file; logs `versions.md`; a live approved image is replaced only with `--replace "reason"`).
11. **Kept old pictures get no exemption:** they pass the same QA or are regenerated.

## 3. The shot record (`shots.md`): format and fields
`## p09` then `key: value` lines. Anything not written is carried from the previous panel; `scene: new` starts clean.
- `station:` a station from the world file. The tool computes what is left, right, near, far, behind and hidden (by the wall and by the neem trunk). **Never type left/right by hand.**
- `size:` ecu, cu, mcu, ms, ws. `year:` story year (p03 of Ep 3 = 0). `sun:` east/west/north/south and `light:` words.
- `at.<who>: pos=<anchor or anchor+du,dv> pose=... face=<anchor|entity|camera|away> eyes=... age=... carried_by=...` (positions are in paces on the plan; v<0 is the lane, v>0 the courtyard).
- `enter: <who> from=...` / `exit: <who> to=...`: required whenever someone appears or vanishes between panels.
- `off.<who>: <where they are and why they are out of frame>`: required for anyone present but not visible.
- `event: <agent> <verb> <object> [to=anchor]`: verbs: walks runs steps emerges turns crouches lies rises stands sits (movers); throws drops lifts carries sets plants hands picks lands places (props); opens shuts (fixtures). A prop moves, a pose changes or a door changes state ONLY through an event.
- `state.<fixture>: open|shut`. `beat:` what the reader must see. `job:` the feeling and the one thing at a glance. `caption_ref:` the page. `caption_sha:` stamped by the tool.

## 4. What the checker fails on (codes)
E_STATION, E_ANCHOR, E_ENTITY, E_NOPOS, E_HIDDEN (present but the camera cannot see them and not declared off-frame), E_OFF_VISIBLE, E_ARRIVE, E_EXIT, E_MOVE (moved with no cause), E_PROP_POSE, E_AIR (airborne with no thrower), E_LAND, E_LAND_POSE, E_AGENT, E_REACH, E_DIRECTION (ran the wrong way), E_FIXTURE (door changed with no event), E_TIME (time ran backwards), E_AGE, E_CAPTION (caption changed since the record was read), E_COUNT, E_FIELD.
`python3 tools/shotcheck.py --selftest` proves the checker still catches the known Ep 3 errors. **Run it first in any new session or with any new AI.**

## 5. Rules that stay (from HANDOFF.md section 2.4 and the standing image rules)
Sakshi's marks and the side rule are generated from her computed facing; the extras count is computed; red only on lac; no text in images; 19.5:9 crop-safe middle 70 percent; one calm text area; the panel job line. Text edits to captions never silently change a beat (E_CAPTION).

## 6. Status (2026-12-17)
Built and tested on the Ep 3 pilot p03-p11. Not yet done: records for p12-p60; the ghat and square plans; sheets approved; plates made; the base-plate method must be proven on p03-p11 before scaling (if it gains nothing, keep sheets + QA only). Decisions taken (user defaults): courtyard = hole in the gate wall behind the pupils' backs, platform and altar on the far wall; p04/p05 captions swapped; p55 moves right after p51; one edit at most per image.
**Found while building:** the fixed camera F at the lane mouth cannot see the hole (the neem trunk is in front of it), so every hole panel must use W, U, G or N. Light is geography too: dawn sun is EAST, which at station W is frame-RIGHT; the old prompts said "from frame left".
