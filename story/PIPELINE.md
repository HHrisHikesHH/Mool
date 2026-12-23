# MOOL panel pipeline (the single entry point for every image). Any AI or person can follow this; nothing lives in a chat memory.

**Purpose.** A picture must never contradict the place, the cast, the props, the story beat or its neighbours (Ep 3 p08-p11 did: an open door that was shut, a stick from nowhere, Hari aged 5 then 14, a pupil on the wrong side). Rule: **facts live in data files; prompts, QA and maps are generated from them; a checker fails on contradictions; no picture is ingested without a recorded pass.**

**Honest limit.** The checker proves records, prompts and neighbours agree. It cannot make an image model draw correctly (it ignores left/right, counts and ages). So the image-QA step below is the real gate.

## 1. Where everything is
| What | File |
|---|---|
| One plan per place (anchors in paces, stations with camera angle and field of view, fixtures with states). North = the wall. | `story/world/lane.md` ; also `ghat.md`, `square.md`, `misc.md` (macros) |
| Cast: born year (age = year - born, computed), height, look, never-list | `story/world/cast.md` |
| Props: SIZE and poses | `story/world/props.md` |
| Reference sheets and their status (approved / pending / missing), what each covers | `story/world/sheets.md` |
| Approved empty-location plate per station (attached as a reference, never edited in a chain) | `story/world/plates.md` |
| One record per panel (only the CHANGES; state carries forward) | `story/s1/epNN/shots.md` |
| QA file per panel (pre-filled) | `story/s1/epNN/qa/pNN.md` |
| Which image version is live per panel | `story/s1/epNN/versions.md` (append-only) |
| Generated prompts (never hand-edit) | `style/prompt-pack/epNN/gen/` |
| Prompt blocks (look, manner, canvas, do-not) | `style/prompt-pack/blocks/` |
| **What to generate, in order** (generated) | `style/prompt-pack/epNN/README.md`, and `prompts.html` with copy buttons |
| Map page | `story/s1/epNN/storyboard.html` (generated) |

## 2. The procedure, in order. Do not skip a step; do not start a step before the one above is done.
1. **Plan the place.** Draw it in `world/*.md` (anchors, stations). If the geography changes, change it here only, then re-make every sheet, plate and prompt that depends on it.
2. **Sheets.** Make and approve every sheet a panel will attach (`sheets.md`): location, characters at the shown age, a composite (e.g. Hari at 11 beside the 12-year-old pupil) when it saves an attachment. Commit the files to `style/prompt-pack/sheets/epNN/`. ChatGPT takes 4 attachments.
3. **Cast and props** files complete (born year, height, SIZE).
4. **Write the shot records** (section 3). Run `python3 tools/shotcheck.py s1e03`. Fix until it says OK.
5. **Look at the map:** `python3 tools/storyboard.py s1e03`, open `story/s1/ep03/storyboard.html`. Is everyone where the story says?
6. **Stamp captions:** `python3 tools/shotcheck.py --stamp` (after re-reading each caption against its beat). If a caption is edited later, the checker fails until the record is re-read and re-stamped.
7. **Build prompts:** `python3 tools/build-sheets.py s1e03` (sheets not yet approved), `python3 tools/build-prompt.py s1e03 [p09] [--allow-pending]`, `python3 tools/prompt-index.py s1e03`, then `python3 tools/check-prompt-refs.py`. `--allow-pending` writes the panel prompts early so they can be read; the index marks what each one waits for. It refuses while a sheet is not approved or more than 4 attachments are needed. Corrections go into the RECORD, then rebuild; never append a correction to a prompt.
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
- `off.<who>: <where they are and why they are out of frame>`: required for anyone present but not visible. If the plan says a medium or wide shot would show them, that is an error (E_OFF_VISIBLE) unless the line starts with `hidden:` and names what hides them (a crowd, a gate leaf).
- `status:` keep (picture stays, still needs QA), edit (one small edit, text in `edit:`), reroll, new. Only reroll and new get a full prompt.
- `blocking:` what is seen, in plain words. **Never write left or right in it** (E_HANDED); name the place or person instead. `camera:` lens and angle.
- `head=<anchor|entity>` on an `at.` line when an animal looks back over its body: the marks are then written for the body and the head separately.
- An enclosed place has `wall: u0,v0,u1,v1 | what it is | fixture=state: what it is then` lines and an `aisle:`; which wall fills which part of the picture is computed from them.
- `montage: yes` (several scenes or a macro: no plan check), `backdrop: blur` (nothing of the place can be read), `source: moon`.
- `look@30:` in cast.md gives the look from age 30 on; `look@fixture=state:` in a world file gives a place its look in that state; a fixture with `persist: yes` keeps its state across scenes.
- `event: <agent> <verb> <object> [to=anchor]`: verbs: walks runs steps emerges turns crouches lies rises stands sits (movers); throws drops lifts carries sets plants hands picks lands places (props); opens shuts (fixtures). A prop moves, a pose changes or a door changes state ONLY through an event.
- `state.<fixture>: open|shut`. `beat:` what the reader must see. `job:` the feeling and the one thing at a glance. `caption_ref:` the page. `caption_sha:` stamped by the tool.

## 4. What the checker fails on (codes)
E_STATION, E_ANCHOR, E_ENTITY, E_NOPOS, E_HIDDEN (present but the camera cannot see them and not declared off-frame), E_OFF_VISIBLE, E_ARRIVE, E_EXIT, E_MOVE (moved with no cause), E_PROP_POSE, E_AIR (airborne with no thrower), E_LAND, E_LAND_POSE, E_AGENT, E_REACH, E_HELD (a held thing is not in the holder's hand), E_DIRECTION (ran the wrong way), E_FIXTURE (door changed with no event), E_TIME (time ran backwards), E_AGE, E_CAPTION (caption changed since the record was read), E_COUNT, E_FIELD.
`python3 tools/shotcheck.py --selftest` proves the checker still catches the known Ep 3 errors. **Run it first in any new session or with any new AI.**

## 5. Rules that stay (from HANDOFF.md section 2.4 and the standing image rules)
Sakshi's marks and the side rule are generated from her computed facing; the extras count is computed; red only on lac; no text in images; 19.5:9 crop-safe middle 70 percent; one calm text area; the panel job line. Text edits to captions never silently change a beat (E_CAPTION).

## 6. Status (2026-12-23, Ep 3)
Records for all 60 panels pass the checker. 27 panels are to be generated (25 again, 2 new), 16 get one small edit, 17 are kept. Prompts for all of them are built.
**Sheets:** `ref-lane`, `ref-hari-pupil`, `ref-courtyard` and `ref-gravedog` are approved. Only `ref-lane-after` is still to be made.
**When words are not enough for a layout:** ref-courtyard failed twice from text (the platform kept landing on the wrong wall) and passed on the first try with a flat perspective drawing made from the plan: new chat, `style/prompt-pack/layouts/ep03/layout-courtyard.png` as Image 1 (layout only), the earlier sheet as Image 2. The drawing comes from `tools/make-layout-courtyard.py`. Do the same for any panel whose layout fails twice.
 When a sheet passes: put the file in `style/prompt-pack/sheets/ep03/`, set `status: approved` in `sheets.md`, rebuild. Only then generate the panels that attach it.
**No panel has a recorded QA pass yet.** All 60 files in `qa/` are open, the 17 kept pictures included. The kept ones were compared with the plan by eye on 2026-12-23; that look moved p38 and p45 to re-roll and p29, p34, p41 to one edit.
**Kept with a known small flaw:** p15, fifth evening: both ears look pricked on a very small dog.
**Reading the percentages:** they are aims. The order from edge to edge, which side a thing is on, what is near and what is far are strict; a landmark up to about 10% off is not a fault. Kept p36 is framed a little closer, so its trunk stands further out than the plan says; its order is right.
**Camera F** stands at (7.5, -8.1) facing 149.5, fitted on 2026-12-23 to the old lane sheet's top view, so sheet and text agree (gate about 58% across, hole 69%, neem 73%). An anchor that covers ground (the mats) has `extent: u0,u1,v0,v1` and is placed by its whole width. Light is geography too: dawn sun is EAST, which at station W is frame-RIGHT.
