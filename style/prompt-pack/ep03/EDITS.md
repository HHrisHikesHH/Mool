# Ep 3 v4: edits to the pictures we keep (paste-ready ChatGPT edit prompts)

Rule from `story/s1/IMPROVEMENTS.md`: minor = fix later, major (changes the story) = fix at once. Nothing here is major. For each: open the picture in a new ChatGPT chat, attach it, paste the prompt. Save the result as `s1e03-pNN-edit.png` in `art-inbox/s1e03/` and it is ingested over the old one.

Links go to the preview site: https://claude-project-thread-cygvfa-mool.gather-family.workers.dev/ (until the preview branch carries the renamed pictures, the old v2 ids are in `art-archive/s1e03-v2/`).

| Picture | From v2 | Priority | Problem | Edit prompt |
|---|---|---|---|---|
| p04 | p01 | Optional | A small red smear on the wall left of the boy's cheek. In this episode the only red is the lac, so a stray red mark reads as blood or lac with no reason. | Edit this image. Keep the boy, his face, his ear against the wall, the light and the painting style exactly. Change only the small red mark on the wall to the left of his cheek: make that patch plain plaster like the rest of the wall. Change nothing else. |
| p31 | p20 | Optional | A bright red cloth lies on the seat at the lower right beside the teacher: a second red accent that competes with the lac glow. | Edit this image. Keep both men, their faces and poses, the brazier glow, the light and the painting style exactly. Change only the red cloth at the lower right: make it an undyed, dull brown-grey cloth. Change nothing else. |

## Kept as they are (checked against the v4 plan)
| Picture | From v2 | Why it stays |
|---|---|---|
| p02 | p02 | The far river town with the tall wall rising above the roofs; nothing near enough to show the hole. |
| p22 | p12 | The teacher's face recognising a voice; no setting to contradict. |
| p26 | p25 | Bhima at the brazier, Radha behind him; the plan's p26 beat. |
| p28 | p29 | Bhima's profile and Hari's steady face by the fire; Hari reads about eleven. |
| p30 | p18 | The teacher speaks quietly to Bhima, the lac glowing behind; the plan's p30 beat. |
| p57 | p42 | A scribe's hand copying on a palm leaf by a lamp. |
| p60 | p46 | The thin young dog at the bend of the lane looking toward smoke; hook into Ep 4. Sakshi's marks were checked at full size on 2026-12-14. |

## Not kept (archived in `art-archive/s1e03-v2/`, not shipped)
The other 37 v2 pictures show a different story (the roti, the winter death, the grain gift) or draw the wall and the hole in positions that do not match the fixed map in the pack README. The old Fix items for v2 p05 and p08 (dog's foot mirrored) are void because those pictures are retired.

## Round 2 (first 10 panels checked, 2026-12-15)

Ingested as fine: p01, p03, p07, p08, p09, p10 (see notes in story/s1/IMPROVEMENTS.md). Held for the user's edit:

### p05 (major: geography and viewpoint)
Problems: (1) the carpenter's workshop (bench, plane, planks, red lac pot) is INSIDE the courtyard; it stands outside, across the lane. (2) The viewpoint is wrong: the camera is the hole, which is at ground level in the wall about four paces from the gate. So we look at the courtyard from a low ground-level angle, along the inside face of the same wall; the gate is in that same wall, close at one side, seen at a steep angle from its inside (its doors edge-on, not facing us). Edit prompt (if ChatGPT cannot, re-roll with the updated prompt in s1e03-p05.md):
> Redo this image from a different viewpoint. The camera lies on the ground inside a fist-sized hole in a mud-brick wall, so the view is very low, at the height of a sitting boy's knees. The dark rough edge of the hole frames the picture on all sides. The courtyard's own wall and its heavy plank gate are in the SAME wall as the hole, about four paces to the LEFT: show that wall running away along the left edge of the frame at a steep angle, with the gate's inside face seen almost edge-on, close to the frame edge. Beyond, a bare packed-earth courtyard with rows of reed mats, about fifteen white-clad boys seated and seen from behind and from the side, low to the ground, and far off the teacher seated on a low brick platform raising one hand; a small square brick fire-altar and a stack of logs. Remove the carpenter's workbench, hand-plane, leaning planks and black lac pot completely: there is NO workshop and NO red anywhere inside the courtyard. Keep the light, the colours and the painted style.

### p06 (hole on the wrong side)
Problem: the hole at the neem's root is on the side AWAY from the gate; it must be on the gate side. The lane is also mirrored (wall on the left); acceptable, but then keep the hole toward the gate. Edit prompt:
> Edit this image. In the root of the neem tree, close up the dark hole on the left side of the trunk (fill with roots and earth). Add one fist-sized dark hole in the wall at ground level on the RIGHT side of the trunk, between the trunk and the gate. Change nothing else. (Optional: the red patch on Radha's wrap may be made dull brown-grey.)

## Round 3 (user: "the previous signature image is not accurate to the geography")
Checked p04 (the panel just before p05) and p09 (the speed-ramp signature shot).

### p04 (kept old picture): no hole, ear flat on the wall
Problem: Hari's ear is pressed on plain wall; the story is an ear at THE HOLE. Edit prompt (extends the earlier red-smear fix):
> Edit this image. Remove the red smear on the wall. In the wall beside his ear, at the level of his ear, show one fist-sized dark hole in the mud plaster, his ear pressed just against its rim; the edge of a thick neem root curls into the frame at the lower left. Keep his face, hair with wood shavings, the cloth and the light unchanged.

### p09 (signature stick-throw): gate far, lane mirrored
Problems: the gate is shown very far away (it stands only about four paces beyond the neem); the wall runs on the LEFT (everywhere else it is on the right). Hole side is correct. Edit prompt, or re-roll:
> Edit this image. Mirror it left to right so the tall wall and the neem tree are on the RIGHT and the houses on the LEFT. Then move the courtyard gate (two plank doors with a lintel) much nearer: it should stand in the wall only about four paces beyond the neem's roots, clearly visible just behind the boy and the dog. Keep the hole at the neem's root on the gate side, the spinning stick, the sun and the low angle.

## Round 4: STRICT review of every picture you sent (2026-12-15) — supersedes rounds 2 and 3
Reference: ref-town2 (wall RIGHT from the lane mouth; neem at the wall foot; ONE hole at ground level at the trunk's gate-side base; gate ~4 paces on; workshop LEFT opposite; courtyard inside = bare earth, mats, altar, logs). Camera stations are defined in every prompt (tools/ep03-prompts.py).

| Panel | Verdict | Exact problem | Fix |
|---|---|---|---|
| p01 lac drop | PASS | none (close-up, blurred workshop left) | in app |
| p07 carving hands | PASS | cart is close to ref-cart (patched wheel joint soft, blurred) | in app |
| p03 dawn at the hole | FAIL (removed from app) | THREE pups not four (the folded-ear pup must be one of four); Hari reads 12-13 | re-roll from new p03 prompt, or edit: "Add a fourth small brown pup beside the others; the smallest pup keeps its LEFT ear folded. Make the boy a little smaller and more child-like (eleven). Change nothing else." |
| p04 ear on wall (kept) | FAIL (still in app until you edit) | no hole at all; red smear | edit below (Round 3) |
| p05 through the hole | FAIL (not added) | workshop inside the courtyard; camera not the hole | edit below (Round 2/3) or re-roll from new prompt (station H) |
| p06 Radha at back door | FAIL (not added) | lane mirrored; hole on the wrong side of the neem; neem and back door both in frame | re-roll from new prompt (station D: no neem, no gate in frame) |
| p08 pupil sees Hari | FAIL (removed) | courtyard inside is a roofed pillared hall (ref = open yard); Hari reads 13-14 | re-roll from new prompt (station W: workshop and courtyard not in frame) |
| p09 spinning stick | FAIL (removed) | gate far away; wall mirrored; the prompt had NO location ref and no Sakshi ref (my error) | re-roll from new prompt (station U, attaches ref-sakshi, ref-town2, ref-hari) |
| p10 the accusation | FAIL (removed) | a second gate-like frame on the right; red waist-cord on Hari | re-roll from new prompt (station W); undyed cord |
| p02, p22, p26, p28, p30 | PASS | no lane geography; p30/p31 red cloth already noted | in app |
| p31 | FIX | red cloth on teacher's seat (red = lac only) | earlier EDITS entry |
| p57 | PASS | hands on palm-leaf | in app |
| p60 final dog | VERIFY | lane without neem or wall; dog's left ear not visible | check it matches the intended last frame |

My earlier misses: I passed p03, p08, p09 and p10 on the wrong test (wall side only), and p09's prompt had no location or dog reference at all.

New in the pack: ref-ghat and ref-square sheets (the river steps and the market/town gate: 12 panels had no location reference); every lane panel has a CAMERA STATION line; every panel with a dog attaches ref-sakshi (lint checks this).
