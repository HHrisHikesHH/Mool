# SHEETS: every reference image a prompt may attach. status: approved | pending | missing. A panel prompt is not built (tools/build-prompt.py) while a sheet it needs is not approved.
# covers = entities or places the sheet shows (hari@30 = the look from age 30; place:lane@sealed = the lane after p50).
# A location sheet lists 'view' lines: <station> | <what this view is for>. Its prompt is generated from the plan by tools/build-sheets.py, so the sheet, the panels and the QA can never disagree.
# approved means: it passed a strict check against story/world/*.md. in_repo says whether the file is committed; the others are in the owner's Mac folder s01e03-v4/ref/.

## sheet ref-lane
file: style/prompt-pack/sheets/ep03/ref-lane.png
covers: place:lane
status: approved
round: 1
title: The lane, from outside (replaces ref-town2)
attach: ref-town2, style-s1
view: F | the large top view, the full width of the sheet
view: W | lower row, first picture: the flat side-on stage
view: N | lower row, second picture: the hole, close
extra: The attached old sheet is right in ONE picture only: its large top view of the lane. Repaint that top view faithfully (same camera, same workshop, same wall, gate, crack, hole, neem and roots). Ignore its two small lower pictures completely; they are wrong.
note: a new name on purpose, so the old sheet cannot be attached by mistake (scan rows 10-11)

## sheet ref-courtyard
file: style/prompt-pack/sheets/ep03/ref-courtyard.png
covers: place:courtyard
status: approved
round: 1
title: The teacher's courtyard, from inside
made_with: a new chat with style/prompt-pack/layouts/ep03/layout-courtyard.png (tools/make-layout-courtyard.py, drawn from the plan) as Image 1 and the previous failed sheet as Image 2; text alone failed twice
attach: ref-town2, style-s1
view: E | the large top view, the full width of the sheet: the whole yard at once
view: A | lower row, first picture: looking at the platform
view: J | lower row, second picture: looking at the gate wall
extra: From the attached old sheet copy ONLY the materials: the plaster of the wall, the gate's planks and studs, the mats, the brick altar. Its picture of the yard has the wrong layout: do not copy where things stand.

## sheet ref-lane-after
file: style/prompt-pack/sheets/ep03/ref-lane-after.png
covers: place:lane@sealed
status: approved
round: 2
title: The lane after the hole is sealed (p51 to p59)
attach: ref-lane, style-s1
fix: wallhole=sealed, graveplot=present
view: F | the large top view, the full width of the sheet
view: N2 | lower row, one wide picture: the brick, the mound and the stick, close
extra: This is the same lane as the attached sheet, many years later. Keep the camera, wall, gate, crack, neem and workshop of its top view exactly; only three things are new: the red brick where the hole was, the low mound, and the short stick in it.

## sheet ref-hari-pupil
file: style/prompt-pack/sheets/ep03/ref-hari-pupil.png
covers: hari, pupil1, bhima
status: approved
round: 1
title: Hari at eleven, the pupil of twelve, and Bhima for height
attach: ref-hari, ref-bhima, style-s1
people: hari, pupil1, bhima
extra: Image roles: from ref-hari take ONLY the face, hair and skin of the youngest boy on it, two years older now; ignore the grown and old versions. From ref-bhima take the man.
layout: TOP ROW, a height line-up on one straight ground line, three full standing figures seen from the front, all at the SAME scale, side by side: Hari, then the pupil, then Bhima. Hari is the smallest: the top of his head reaches only Bhima's armpit. The pupil is a hand taller than Hari: the top of his head reaches Bhima's shoulder. Both boys are plainly CHILDREN beside the man. BOTTOM ROW, four pictures: Hari's face close, seen from the front; Hari's full figure from behind; Hari lying flat on his belly on the ground, whole body seen from the side, one eye level with the earth; the pupil's face close, seen from the front.
note: scan rows 12-13

## sheet ref-gravedog
file: style/prompt-pack/sheets/ep03/ref-gravedog.png
covers: gravedog
status: approved
round: 1
title: The dog by the grave (p51 to p59)
attach: ref-sakshi, style-s1
people: gravedog
extra: Image roles: from ref-sakshi take ONLY the kind of dog (an ordinary village dog with a short plain coat) and three marks: the folded LEFT ear, the pale LEFT front foot, the kinked tail tip. This is a different animal: male, older, heavier.
layout: FOUR pictures of the same dog at the same scale: standing, facing frame-LEFT (we see his left side: the folded ear and the pale front foot are on the NEAR side); standing, facing frame-RIGHT (we see his right side: the near ear is upright and the near front foot is plain brown); lying down with his head up, seen from the front; his head close, seen from the front.
note: scan row 16

## sheet ref-sakshi
file: style/prompt-pack/sheets/ep03/ref-sakshi.png
covers: sakshi, pups, pup1, thindog
status: approved

## sheet ref-hari
file: style/prompt-pack/sheets/ep03/ref-hari.png
covers: hari@30, hari@60, granddaughter
status: approved
note: for the grown and the old Hari only; for the boy use ref-hari-pupil

## sheet ref-bhima
file: style/prompt-pack/sheets/ep03/ref-bhima.png
covers: radha, bhima
status: approved

## sheet ref-teacher
file: style/prompt-pack/sheets/ep03/ref-teacher.png
covers: vasudatta
status: approved

## sheet ref-wanderer
file: style/prompt-pack/sheets/ep03/ref-wanderer.png
covers: wanderer
status: approved

## sheet ref-square
file: style/prompt-pack/sheets/ep03/ref-square.png
covers: place:square
status: approved

## sheet ref-ghat
file: style/prompt-pack/sheets/ep03/ref-ghat.png
covers: place:ghat
status: approved

## sheet ref-cart
file: style/prompt-pack/sheets/ep03/ref-cart.png
covers: clay_cart
status: approved

## sheet style-s1
file: app/public/art/showcase/style-s1.png
covers: style
status: approved
