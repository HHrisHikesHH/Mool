# WORLD: the lane and the teacher's courtyard (Ep 3). CANONICAL PLAN. Sheets, stations, prompts and checks are all derived from this file.
# Plan view: NORTH is the wall side. u runs EAST along the wall (1 unit = 1 pace, about 0.75 m); v runs NORTH. The wall is the line v=0.
# The lane is SOUTH of the wall (v<0); the courtyard is NORTH of it (v>0). The gate is u=0. A camera with angle 90 faces north (the wall): its screen-RIGHT is east (+u).
# A camera with angle 180 looks WEST down the lane: the wall is on its RIGHT. A camera with angle 270 faces south: screen-RIGHT is west (-u).
# To change the geography, change this file, run tools/shotcheck.py, and re-make every sheet and prompt that depends on it.

## place lane
era: s1
note: packed-earth lane, windowless mud-brick wall three men high on the north side, carpenter's workshop on the south side

## place courtyard
era: s1
note: bare packed earth inside the same wall. Platform and brick fire-altar against the FAR (north) wall, facing the gate wall. Pupils sit on mats in rows with their BACKS to the gate wall (so the hole is behind their backs). No lac, no workshop, no bench.

## anchor gate
place: lane
u: 0
v: 0
note: two heavy plank doors with iron studs and a plain lintel, in the south wall of the courtyard. State: open or shut (fixture gate)

## anchor neem
place: lane
u: 4
v: -0.8
occlude_r: 0.7
note: ONE old neem, trunk against the wall on the lane side, four paces east of the gate. The trunk hides what stands behind it from a camera east of it.

## anchor hole
place: lane
u: 3.3
v: 0
note: ONE fist-sized hole at ground level in the wall, touching the neem's root on the GATE side (between gate and trunk), thin crack above. From inside it is the same opening low in the foot of the gate wall, 3.3 paces EAST of the gate, which is to the LEFT of the gate as you face that wall from inside.

## anchor den
place: lane
u: 3.9
v: -1.0
note: the scraped hollow under the neem's root where Sakshi lies with her pups; touches the hole

## anchor grave
place: lane
hide_geo: yes
u: 4.3
v: -1.3
note: from p50 the mound and the stick stand here, under the neem beside the hole (NOT in the middle of the lane)

## anchor back_door
place: lane
u: -9
v: 0
note: a small plain back door in the same wall, west of the gate

## anchor workshop
place: lane
u: 2
v: -9
note: the carpenter's open workshop across the lane (south side)

## anchor lane_mouth
place: lane
u: 14
v: -4
note: east end of the lane, where the fixed camera stands

## anchor river_end
place: lane
u: -18
v: -4
note: west end of the lane: low roofs, two palms, a pale river line

## anchor platform
place: courtyard
u: 2
v: 13
note: low earthen platform and small brick fire-altar against the far wall (plan section 6, user default 2026-12-17)

## anchor mats
place: courtyard
u: 2
v: 6
note: centre of the rows of seated pupils (v from 3 to 9); their backs are to the gate wall

## anchor court_centre
place: courtyard
u: 2
v: 8
note: the bare middle of the courtyard

## station F
place: lane
u: 14
v: -4
face: 180
fov: 42
sees: lane
note: THE FIXED CAMERA at the lane mouth looking west down the lane; wall on the RIGHT. NOTE: the neem trunk hides the hole from here; do not use F for hole panels.

## station W
place: lane
u: 2
v: -6
face: 90
fov: 45
sees: lane
note: on the workshop side facing the wall; gate LEFT, neem RIGHT, hole between them. The workshop is behind the camera.

## station U
place: lane
u: 1
v: -7
face: 90
fov: 45
sees: lane
height: low
note: like W but on the ground, looking up

## station G
place: lane
u: 0
v: -6
face: 90
fov: 45
sees: lane
note: facing the gate straight on; neem and hole to the right

## station N
place: lane
u: 2.2
v: -2.4
face: 75
fov: 40
sees: lane
height: low
note: close to the neem's root, facing the wall; the gate is out of frame to the left

## station D
place: lane
u: -3
v: -3
face: 180
fov: 40
sees: lane
note: just beyond the gate looking west along the wall (wall on the right); the back door is ahead; the gate, neem and hole are behind the camera

## station K
place: lane
u: 2
v: -3
face: 270
fov: 40
sees: lane
note: facing the workshop; the wall is behind the camera

## station H
place: courtyard
u: 3.3
v: 0.3
face: 140
fov: 50
sees: court
height: low
note: the camera IS the hole, seeing into the courtyard; the gate is close at the LEFT edge, seen almost edge-on; pupils' backs and the far platform beyond. Sees nothing of the lane.

## station I
place: courtyard
u: 2
v: 10
face: 270
fov: 45
sees: court
note: inside, facing the gate wall; the hole is LEFT of the gate (as the plan says)

## station I2
place: courtyard
u: 2
v: 6
face: 270
fov: 45
sees: court
height: low
note: the howl seen from inside: hole centre-left, gate to the right

## station A
place: courtyard
u: 3
v: 2
face: 90
fov: 45
sees: court
note: inside facing the platform; gate wall behind the camera

## station J
place: courtyard
u: 4
v: 8
face: 270
fov: 45
sees: court
note: inside facing the gate wall; the gate is at the RIGHT edge

## fixture gate
anchor: gate
default: shut
note: the courtyard gate; opens inward
