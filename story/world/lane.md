# WORLD: the lane, the teacher's courtyard and the carpenter's workshop (Ep 3). CANONICAL PLAN. Sheets, stations, prompts and checks are all derived from this file.
# Plan view: u runs EAST along the wall, v runs NORTH (1 unit = 1 pace, about 0.75 m). The gate wall is the line v=0. The lane is SOUTH of it (v<0), the courtyard NORTH (v>0), the workshop south of the lane (v<-9). The river is WEST.
# Same plan as "COURTYARD PLAN" in story/s1/ep03/CONTINUITY.md (approved 2026-12-17), with u = x - 5 (so the gate centre is u=0). Courtyard: u -5..11, v 0..12.
# Camera angle: 0 = looking east, 90 = north, 180 = west, 270 = south. The tool computes left and right from it.
# 'look' is what a prompt says; 'note' is for people. To change the geography, change it here only, then re-make every sheet and prompt that depends on it.

## place lane
era: s1
look: a packed-earth lane along the outside of a tall, plain, windowless, plastered mud-brick wall about three men high; no other door, window or opening in the wall than those named

## place courtyard
era: s1
look: a bare packed-earth yard enclosed by the same tall plain plastered wall; no workshop, no bench, no lac, no tree inside
wall: -5,0,11,0 | the gate wall (the gate, and low at its foot the hole, are in this wall and in no other) | wallhole=sealed: the gate wall (the gate, and low at its foot the ONE lac-red brick, are in this wall and in no other; there is no hole left in it)
wall: -5,12,-5,0 | a plain bare side wall with nothing in it and nothing against it
wall: 11,12,-5,12 | the platform wall, OPPOSITE the gate wall (the low platform stands against its foot; no door, no hole)
wall: 11,0,11,12 | a plain bare side wall with nothing in it and nothing against it
aisle: 3,2,3,8.4 | the end at the gate wall | the end at the altar and the platform

## place workshop
era: s1
nosheet: yes
look: inside the carpenter's small open-fronted workshop: rough posts, a low tiled roof, planks and wood shavings, deep darkness beyond the light

## fixture gate
anchor: gate, gate_in
default: shut
say: The heavy courtyard gate

## fixture wallhole
anchor: hole, hole_in
default: open
persist: yes
say: The opening low in the wall
note: open until p50, when Bhima seals it with a brick bedded in red lac; sealed ever after

## fixture trade
anchor: workshop
default: full
persist: yes
say: The carpenter's workshop
note: shrinks with the generations: full until p53, poor in p54, half from p55 on

## fixture graveplot
anchor: grave
default: none
persist: yes
say: Sakshi's grave

## anchor gate
place: lane
u: 0
v: 0
look: the courtyard's heavy gate: two plank doors with iron studs between plain square posts, a plain lintel
note: centre of the gate, in the south wall of the courtyard; opens inward

## anchor hole
place: lane
u: 4
v: 0
look: ONE dark hole the size of a man's fist (a single missing brick), at ground level at the very foot of the wall, touching the neem's root, a thin crack running up from it; never bigger, never higher, never a second one
look@wallhole=sealed: ONE glossy dark lac-red brick set FLUSH INTO the wall at ground level where the hole was, the same size as the bricks around it, hardened red lac in its joints, touching the neem's root; it is part of the wall, never a box or an object standing in front of it
note: on the GATE side of the trunk, 4 paces from the gate

## anchor neem
place: lane
u: 5
v: -0.5
occlude_r: 0.5
look: ONE large old neem tree growing against the foot of the wall, thick gnarled trunk, its crown spreading over the wall top
note: trunk about a pace wide; it hides the stretch of wall just east of it

## anchor den
place: lane
u: 4.6
v: -1.0
look: the shallow scraped hollow under the neem's root, right beside the hole
look@wallhole=sealed: the shallow scraped hollow under the neem's root, right beside the red brick
note: where Sakshi and the pups live

## anchor grave
place: lane
u: 4.2
v: -1.7
show_if: graveplot=present
look: a small low earth mound under the neem, right beside that spot in the wall, with the short round stick standing upright in it
note: from p50; never in the middle of the lane

## anchor back_door
place: lane
u: -9
v: 0
look: a small, plain, low wooden back door in the same wall, no higher than a woman's shoulders, no iron, no posts
note: west of the gate

## anchor workshop
place: lane
u: 3
v: -10
look: the carpenter's open-fronted workshop across the lane, on a low earthen plinth: tiled roof on rough posts, plank bench, leaning planks, wood shavings, a squat clay brazier with a pot of dark-red lac at its near end
look@trade=poor: the carpenter's open-fronted workshop across the lane, on a low earthen plinth, the same building grown POORER: patched tiled roof on rough posts, a plank bench, only two or three planks left, a squat clay brazier with a small pot of dark-red lac at its near end
look@trade=half: what is left of the carpenter's workshop across the lane, on the same low earthen plinth and in the same spot: HALF its old size (smaller than on the attached sheet), one sagging patched roof, one post propped with a stick, the bench gone, no planks, the squat clay brazier cold and empty
note: u 0 to 6, front edge at v=-9

## anchor river_end
place: lane
u: -18
v: -5
look: the lane's far end: low roofs, two palms and a pale line of river
note: WEST; Sakshi is driven this way

## anchor lane_mouth
place: lane
u: 12
v: -5
hide_geo: yes
look: the lane's near end
note: EAST

## anchor gate_in
place: courtyard
u: 0
v: 0.1
look: the inside face of the heavy plank gate
note: same gate as seen from inside

## anchor hole_in
place: courtyard
u: 4
v: 0.1
look: the same single fist-sized hole, at ground level at the very foot of the gate wall, a small spot of white daylight in it
look@wallhole=sealed: ONE glossy dark lac-red brick set flush into the foot of the gate wall, the size of the bricks around it
note: behind the backs of the pupils

## anchor platform
place: courtyard
u: 3
v: 11
look: a low earthen platform against the wall farthest from the gate
note: teacher sits here facing SOUTH

## anchor altar
place: courtyard
u: 3
v: 9
look: a small square brick fire-altar in front of the platform

## anchor sticks
place: courtyard
u: 5
v: 10
look: a small stack of round wooden sticks, each a foot and a half long, beside the platform

## anchor mats
place: courtyard
u: 3
v: 4.5
look: rows of plain reed mats with a bare aisle down the middle; whoever sits on them faces the platform and has his back to the gate wall
extent: -1,7,2,7
note: rows u -1..7, v 2..7; aisle at u=3

## anchor crown_in
place: courtyard
u: 5
v: 0.2
look: the dark crown of the neem showing ABOVE the top of the gate wall (the tree itself stands outside)

## anchor brazier
place: workshop
u: 4.5
v: -11
look: a squat clay floor brazier with glowing coals (amber gold, never red) and a black pot of dark-red lac on it

## anchor shelf
place: workshop
u: 5.5
v: -13
look: a plank shelf with chisels and one small mended clay toy cart
note: the cart is never named

## anchor doorstep
place: workshop
u: 2
v: -9.2
look: the worn front step of the workshop

## station F
place: lane
u: 7.5
v: -8.1
face: 149.5
fov: 62
note: standing at the near corner of the lane, close to the workshop front, looking down the length of the lane (the fixed lane view: identical framing in every picture of this lane)

## station W
place: lane
u: 2.5
v: -6.5
face: 90
fov: 42
note: across the lane, squarely facing the wall, the workshop behind the camera

## station U
place: lane
u: 2.2
v: -7.5
face: 90
fov: 42
height: low
note: across the lane, on the ground, looking slightly up at the wall, the workshop behind the camera

## station G
place: lane
u: 0
v: -6
face: 90
fov: 42
note: in the lane, squarely facing the gate

## station GS
place: lane
u: -4
v: -3.2
face: 35
fov: 42
note: in the lane just west of the gate, looking along the wall toward the neem

## station N
place: lane
u: 2.9
v: -2.2
face: 62
fov: 36
height: low
note: on the ground close to the hole

## station N2
place: lane
u: 4.0
v: -3.4
face: 78
fov: 32
height: low
note: on the ground in front of the hollow under the neem

## station D
place: lane
u: -3
v: -3.5
face: 180
fov: 40
note: in the lane beyond the gate, looking along the wall toward the river; gate, neem and hole are behind the camera

## station K
place: lane
u: 3
v: -4
face: 270
fov: 40
note: in the lane, squarely facing the workshop front, the wall behind the camera

## station B
place: lane
u: 4
v: -2
face: 90
fov: 36
height: low
note: very close to the foot of the wall

## station H
place: courtyard
u: 4
v: 0.2
face: 97
fov: 45
sees: court
height: low
note: inside the fist-sized hole itself, at ground level in the gate wall, looking straight across the courtyard; the ragged dark edge of the hole frames the whole picture

## station E
place: courtyard
u: 10.6
v: 9.5
face: 205
fov: 48
sees: court
height: high
note: high in the far corner of the courtyard, looking back at the gate wall

## station A
place: courtyard
u: 2.4
v: 3.6
face: 85
fov: 40
sees: court
height: low
note: low among the mats, facing the platform; the gate wall is behind the camera

## station I2
place: courtyard
u: 4.4
v: 11.8
face: 263
fov: 48
sees: court
height: low
note: low beside the platform, looking back over the seated rows at the gate wall

## station V
place: courtyard
u: 9.5
v: 6
face: 180
fov: 48
sees: court
note: standing at the side of the yard, looking straight across the rows

## station J
place: courtyard
u: 5.4
v: 5.5
face: 262
fov: 48
sees: court
note: in the empty yard, facing the gate wall

## station OC
place: courtyard
u: 3
v: 6.5
face: 90
fov: 7.5
sees: court
overhead: yes
height: high
note: STRAIGHT OVERHEAD, exactly 90 degrees down, a true plan view; no wall, no horizon, no sky

## station S
place: workshop
u: 1.2
v: -10.8
face: 350
fov: 42
note: inside the workshop, looking across the brazier into the dark

## station SD
place: workshop
u: 2.4
v: -6.5
face: 275
fov: 38
note: in the lane, close, facing the workshop doorstep

