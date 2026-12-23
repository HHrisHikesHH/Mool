# WORLD for Ep 4 and Ep 5 (the Manu-era walled town). CANONICAL PLAN, derived from story/s1/ep04/PLAN-v3.md section 6 and ep05/PLAN-v3.md section 6.
# Each place has its OWN plan frame: u runs EAST, v runs NORTH, 1 unit = 1 pace (about 0.75 m). A camera with face 90 looks north; face 0 looks east;
# face 180 looks west; face 270 looks south. The tool computes left/right from these numbers: never type left/right by hand in a shot record.
# Loaded only by episodes that list this folder in episode.json "world" (Ep 4 and Ep 5). Ep 3's lane is not touched.
# Screen-direction rule of Ep 4 (plan section 3): in lateral shots OUT of the town moves frame-RIGHT, IN moves frame-LEFT. Stations R, GL, LS, M are built for that.

## place ground
era: s1-manu
note: OUTSIDE the town's south wall. Origin = the south gate. A long brick town wall runs east-west through the origin; open dusty ground slopes south 150 paces to the river, which curves past the town's south-west and bends at the burning ground (SOUTH-WEST of the gate, toward the setting sun). No trees near the pyre; a few dry thorn bushes.
look: open, dusty, sloping ground outside a long, plain, sun-baked brick town wall about three men high; a gated road runs down the slope to a wide slow river that bends past the burning ground; a few dry thorn bushes, no trees; bare earth the colour of ash

## place oldground
era: s1-gautama
note: THE SAME GROUND many centuries earlier (old Hari's era): NO brick wall and NO gate. Where the wall will stand there is only the corner of the LAST low mud house of Hari's lane; beyond it, to the west and south-west, open ground slopes to the same river bend, where one reed hut stands and a small pyre smokes.
look: the same open ground sloping to the same river bend, many centuries earlier: NO brick wall and NO gate anywhere; only the low mud houses of a village lane ending at the top of the slope; ONE small reed hut by the river bend; bare earth

## place gatein
era: s1-manu
note: INSIDE the south gate. Origin = the gate. The main road runs NORTH from the gate between low mud-and-brick houses with flat roofs; the king's hall stands at its far north end. A small open space just inside the gate where a crowd gathers.
look: inside a brick town wall: a small open space of trodden earth just inside the gate, a plank platform against the wall beside the gate, and a straight main road running away from the gate between low flat-roofed mud-and-brick houses

## place lane4
era: s1-manu
note: the carpenters' lane. Origin = its mouth on the main road (60 paces inside the south gate). The lane runs WEST 30 paces to a DEAD END at the town wall. Narrow: two arm-spans wide (about 3 paces); a man with a body on his shoulder fills half of it. Low mud houses with small plank doors on both sides; packed earth.
look: a narrow packed-earth lane about three paces wide (a man with a body on his shoulder fills half of it) between low mud houses with flat roofs and small plank doors; the walls are pale, rough mud plaster; the lane ends in a dead end against the tall brick town wall

## place madhuhouse
era: s1-manu
note: inside Madhu's one-room house behind his workshop: mud walls, a reed mat on the floor, a niche with a clay lamp, a grinding stone, a plank door to the lane on the SOUTH side.
look: a single small room with rough mud walls and a beaten-earth floor: reed sleeping mats, a small wall niche for a clay lamp, a flat grinding stone, and a plank door with a wooden bar

## place market4
era: s1-manu
note: the market street at the centre of town: awnings on poles, stalls of grain and cloth, a water-seller with clay pots; the street runs north-south.
look: a market street of trodden earth with cloth awnings on bamboo poles over low stalls of grain and cloth, low mud-brick shopfronts behind

## place insert4
era: s1-manu
nosheet: yes
note: an empty timber hall in a shaft of light (honest panel); only a palm-leaf bundle on a low wooden stand; no people.
look: an empty timber hall in a single shaft of light; only a bundle of palm-leaf pages on a low wooden stand

## place faxgate
era: s1-gupta
nosheet: yes
note: about two centuries later: the gate of a larger, richer city: a tall brick gateway with a timber gallery, a paved threshold, a busy road; daylight.
look: the gate of a larger, richer city: a tall brick gateway with a timber gallery above, a paved threshold, a busy road, daylight

## anchor sgate
place: ground
u: 0
v: 0
note: the town's SOUTH GATE seen from outside: two tall timber leaves in the brick wall, a small wicket door in the LEFT leaf (the west leaf), a chain latch on it, a watchman's plank platform on top of the gate

## anchor wall_w
place: ground
u: -45
v: 0
note: the brick town wall running WEST from the gate

## anchor wall_e
place: ground
u: 45
v: 0
note: the brick town wall running EAST from the gate

## anchor road
place: ground
u: 0
v: -60
note: the dusty road from the gate south toward the river

## anchor huts
place: ground
u: -18
v: -136
note: the burners' three low reed-and-mud huts on a small rise, EAST of the pyre (the town side); a wooden tether post by them

## anchor pyre
place: ground
u: -35
v: -142
note: the knee-high stone-and-earth pyre platform, two body-lengths long, near the water at the river bend SOUTH-WEST of the gate; a thin column of smoke when a pyre burns

## anchor river
place: ground
u: -42
v: -152
note: the river at its bend: a wide slow river curving past the town's south-west, the bank sloping down to it

## anchor lasthouse
place: oldground
u: 0
v: 0
note: the corner of the LAST low mud house of Hari's lane (no town wall in this era); one hand-high step of beaten earth at its corner

## anchor oldlane
place: oldground
u: 8
v: 0
note: Hari's lane running back EAST between low mud houses (its river end is here, at the west)

## anchor boyhut
place: oldground
u: -22
v: -134
note: ONE low reed hut on a rise above the river bend

## anchor smoke
place: oldground
u: -35
v: -142
note: a small pyre at the river bend with a thin column of grey smoke rising straight up

## anchor oldriver
place: oldground
u: -42
v: -152
note: the same river at the same bend, south-west of the lane's end

## anchor sgate_in
place: gatein
u: 0
v: 0
note: the south gate seen from INSIDE: two tall timber leaves, the wicket door in the RIGHT leaf (the west leaf), one torch in an iron bracket on the inside of the gate, the watchman's plank platform on top

## anchor platform
place: gatein
u: 5
v: 2
note: the herald's raised plank platform, chest-high, with a big kettle drum on a stand, just EAST of the gate inside (LEFT of the gate when you face it from inside)

## anchor mainroad
place: gatein
u: 0
v: 40
note: the main road running north between low flat-roofed houses

## anchor hall
place: gatein
u: 0
v: 420
note: far up the main road at its north end, the king's hall: a two-storey timber hall with a deep, dark doorway

## anchor lanemouth_in
place: gatein
u: -3
v: 60
note: the mouth of the carpenters' lane opening WEST off the main road

## anchor mouth
place: lane4
u: 0
v: 0
note: the lane's mouth on the main road (east end)

## anchor workshop
place: lane4
u: -8
v: 1.5
note: Madhu's open-fronted workshop on the lane's NORTH side: plank bench, hand plane, leaning planks, wood shavings, a bundle of forearm-length offcuts tied with grass rope by the door

## anchor doors
place: lane4
u: -18
v: 1.5
note: small plank house doors on both sides of the lane

## anchor bhuri_step
place: lane4
u: -30
v: 0
note: Bhuri's small mud house at the DEAD END, its low doorstep facing EAST down the lane; her round clay water pot on the step, on its LEFT side as seen from down the lane

## anchor deadwall
place: lane4
u: -32
v: 0
note: the brick town wall closing the lane's dead end, rising behind Bhuri's house

## anchor mat
place: madhuhouse
u: 0
v: 0
note: reed sleeping mats on the floor

## anchor niche
place: madhuhouse
u: 2
v: 2
note: a wall niche with a small clay lamp

## anchor housedoor
place: madhuhouse
u: 0
v: -3
note: the plank door to the lane

## anchor stalls
place: market4
u: 6
v: 4
note: awnings on poles over stalls of grain and cloth

## anchor waterseller
place: market4
u: 5
v: -5
note: a water-seller's stand: big clay water pots on a low wooden frame under a cloth awning

## anchor standpost
place: insert4
u: 0
v: 3
note: a low wooden stand holding a tied palm-leaf bundle

## anchor citygate
place: faxgate
u: 0
v: 0
note: a tall brick city gateway with a timber gallery and a paved threshold

## station X
place: ground
sees: both
u: 100
v: -70
face: 180
fov: 45
note: far out on the open ground EAST of the road, looking WEST: the burning ground, its smoke and the river bend at the LEFT, open ground, the town wall and its south gate at the RIGHT; at dusk the sun sets behind the smoke

## station O
place: ground
sees: both
u: -42
v: -149
face: 52
fov: 45
height: low
note: on the burning ground near the water, looking NORTH-EAST: the pyre platform in front of the camera, the huts on the rise to the RIGHT, the road climbing to the wall and the south gate far away

## station OH
place: ground
sees: both
u: -30
v: -128
face: 320
fov: 40
note: by the burners' huts, looking SOUTH-EAST along the rise; the river glints behind

## station OP
place: ground
sees: both
u: -33
v: -136
face: 270
fov: 40
note: at the pyre, close, looking SOUTH across the platform to the river

## station OG
place: ground
sees: both
u: 0
v: -14
face: 90
fov: 45
note: on the road just OUTSIDE the south gate, facing NORTH at it: the gate in the centre, the wall running off to both sides

## station R
place: ground
sees: both
u: -25
v: -15
face: 0
fov: 45
note: beside the road, west of it, looking EAST across it: the south gate at the LEFT, the road running away to the RIGHT (south, toward the river)

## station OB
place: ground
sees: both
u: -30
v: -150
face: 80
fov: 45
note: at the water's edge below the pyre, looking NORTH up the bank: the pyre above, the huts beyond

## station X0
place: oldground
sees: both
u: 100
v: -70
face: 180
fov: 45
note: far out on the open ground, long lens, looking WEST: the hut and the smoke at the river bend at the LEFT, open ground, the last house of the lane at the RIGHT

## station P1
place: oldground
sees: both
u: -3
v: -3
face: 256
fov: 35
height: low
note: at dog height at the west end of Hari's lane, looking AWAY from the lane, SOUTH-WEST toward the river: open ground, the smoke at the river bend ahead, the low dusk sun beyond it

## station P2
place: oldground
sees: both
u: -5
v: -5
face: 50
fov: 40
note: at a child's height out on the open ground, looking back NORTH-EAST at the corner of the last house

## station P4
place: oldground
sees: both
u: 80
v: -65
face: 180
fov: 45
note: far to the east on the open ground, long lens, looking WEST: the hut and the smoke at the LEFT, the corner of the last house at the RIGHT, the open ground between

## station P5
place: oldground
sees: both
u: -19
v: -131
face: 225
fov: 40
height: low
note: close beside the reed hut at dog height

## station GI
place: gatein
sees: both
u: -3
v: 28
face: 270
fov: 45
height: low
note: inside the town on the main road, low, looking SOUTH at the gate: the herald's platform to the LEFT of the gate

## station GN
place: gatein
sees: both
u: 2
v: 6
face: 90
fov: 25
note: just inside the gate looking NORTH up the main road, long lens: the road running far away to the king's hall

## station HP
place: gatein
sees: both
u: 9
v: 7
face: 225
fov: 40
height: low
note: in the crowd below the herald's platform, looking up at him; the gate behind him

## station GL
place: gatein
sees: both
u: -12
v: 8
face: 0
fov: 45
note: inside, west of the road, looking EAST across it: the gate at the RIGHT (south), the road running north to the LEFT

## station L
place: lane4
sees: both
u: 2
v: 0
face: 180
fov: 35
note: at the lane's mouth looking WEST down the lane: Madhu's workshop on the RIGHT, house doors on both sides, Bhuri's step at the far dead end facing us, the town wall behind it

## station LW
place: lane4
sees: both
u: -5
v: -1.2
face: 130
fov: 45
note: in the lane by Madhu's workshop, looking at its open front and door

## station LB
place: lane4
sees: both
u: -24
v: -0.6
face: 180
fov: 40
note: near the dead end, looking WEST at Bhuri's doorstep, the town wall behind her house

## station LD
place: lane4
sees: both
u: -29
v: 0.3
face: 0
fov: 35
height: low
note: at the dead end, at dog height, looking EAST up the whole narrow lane to its mouth

## station LS
place: lane4
sees: both
u: -16
v: -1.4
face: 90
fov: 60
note: lateral: pressed to the south side of the lane facing the north side; the lane runs from the LEFT (west, deeper in, the dead end) to the RIGHT (east, toward the mouth)

## station MH
place: madhuhouse
sees: both
u: 0
v: -2.6
face: 90
fov: 50
note: inside Madhu's house from the door, looking at the mats and the lamp niche

## station M
place: market4
sees: both
u: -8
v: 0
face: 0
fov: 50
note: lateral at a girl's eye level across the market street, facing EAST: the street runs from the LEFT (north, deeper into town) to the RIGHT (south, toward the gate)

## station I4
place: insert4
sees: both
u: 0
v: 0
face: 90
fov: 30
note: close, level with the stand

## station FX
place: faxgate
sees: both
u: 0
v: -12
face: 90
fov: 45
note: on the road outside the city gate, behind a monk, looking NORTH at the gateway

## fixture sgate
anchor: sgate, sgate_in
default: open
say: The town's south gate (the two big leaves)
note: shut at night

## fixture wicket
anchor: sgate, sgate_in
default: shut
say: The small wicket door in the gate
note: chain latch; hangs loose when the watchman turns his back

# ---------- close and special stations (Ep 4) ----------

## station P3
place: oldground
sees: both
u: 0.5
v: 1.5
face: 256
fov: 40
height: low
note: just behind the girl at the corner of the last house, at her height, looking out SOUTH-WEST over the open ground toward the river

## station CK
place: ground
sees: both
u: 1.3
v: -9
face: 270
fov: 25
note: close on the road just outside the gate, back to the gate, facing SOUTH toward the river, long lens

## station CP
place: ground
sees: both
u: -2.5
v: -7.5
face: 270
fov: 25
note: close on the road outside the gate, back to the gate, facing SOUTH

## station CB
place: gatein
sees: both
u: -2
v: 16.5
face: 270
fov: 20
note: close inside the crowd, facing SOUTH toward the gate, long lens

## station MC
place: market4
sees: both
u: -2
v: 1
face: 0
fov: 25
note: close across the market street, facing EAST, long lens

## station LB2
place: lane4
sees: both
u: -26.5
v: -0.8
face: 170
fov: 35
note: close at the dead end, looking WEST at Bhuri's doorstep

## station LDi
place: lane4
sees: both
u: -31
v: 0
face: 0
fov: 40
height: low
note: on the floor just INSIDE Bhuri's doorway, looking EAST out over the threshold and up the dark lane

## station GG
place: gatein
sees: both
u: -2.5
v: 4.5
face: 300
fov: 40
note: inside, a few paces from the shut gate, looking SOUTH-EAST at it and up at the platform on top

## station OGc
place: ground
sees: both
u: 0
v: -3.5
face: 270
fov: 35
note: close OUTSIDE the shut gate at night, back to the gate, looking SOUTH at whoever stands before it

## station LSW
place: lane4
sees: both
u: -21
v: -1.4
face: 90
fov: 50
height: low
note: low against the south side of the lane facing the plastered north wall, near the dead end

## station OPc
place: ground
sees: both
u: -34.6
v: -137.6
face: 270
fov: 20
note: extreme close at the head of the pyre, looking SOUTH across it

## station OR
place: ground
sees: both
u: -33
v: -185
face: 90
fov: 40
note: on the FAR bank across the river, looking NORTH over the water at the burning ground: the man in the river toward the LEFT, the pyre and its smoke column in the centre, the near bank with the huts beyond
## station OHc
place: ground
sees: both
u: -21
v: -133
face: 320
fov: 30
note: close by the burners' huts, looking SOUTH-EAST

## station TG
place: ground
u: 40
v: -190
face: 122
fov: 42
sees: both
height: high
note: high above the far side of the river bend, south-east of the burning ground: a high three-quarter view looking NORTH-WEST over the whole ground at once, the river and the pyre nearest, the town wall and the south gate on the far side of the slope

## station TGI
place: gatein
u: 8
v: 25
face: 252
fov: 28
sees: both
height: high
note: high above the main road inside the town, looking back SOUTH-WEST down at the inside of the south gate, the plank platform beside it and the trodden open space; the main road runs away below the camera

## station TL
place: lane4
u: 8
v: -14
face: 140
fov: 30
sees: both
height: high
note: high above the roofs south-east of the lane's mouth: a high three-quarter view looking WEST-NORTH-WEST along the whole narrow lane, its mouth nearest, the dead end and the town wall farthest

## station CF
place: ground
sees: both
u: -0.5
v: -6.5
face: 270
fov: 40
note: on the road just outside the gate, back to the gate, looking SOUTH at the faces of the people standing on the road

## station LM
place: lane4
sees: both
u: -17
v: 0.2
face: 180
fov: 25
note: in the lane among the torch-bearers, looking WEST down the lane toward the dead end: whoever comes toward the torches walks straight at us

## station MD
place: madhuhouse
sees: both
u: 2
v: -2.2
face: 178
fov: 35
note: inside Madhu's one room, by the wall, looking WEST along the plank door to the lane: the door and whoever stands at it, side-on

## station ON
place: ground
sees: both
u: -42
v: -149
face: 30
fov: 30
height: low
note: low on the burning ground by the water, looking NORTH-EAST along the bank

## station HQ
place: gatein
sees: both
u: -0.3
v: 7
face: 295
fov: 45
height: low
note: low in the crowd just inside the gate, looking up at the herald's platform, with the open gateway in the same frame

## station CBW
place: gatein
sees: both
u: -2
v: 11.4
face: 90
fov: 20
note: close inside the crowd, looking NORTH, away from the gate, long lens

## station MT
place: gatein
sees: both
u: -0.5
v: 16.5
face: 135
fov: 30
note: inside the crowd near its back, looking NORTH-WEST at the faces of the people turned toward the herald

## station LT
place: lane4
sees: both
u: -16
v: 0
face: 180
fov: 30
note: in the middle of the lane, looking WEST down to the dead end against the town wall

## station LSH
place: lane4
sees: both
u: -22
v: -1.4
face: 90
fov: 30
height: low
note: low and very close in the lane, near the dead end, looking NORTH across the lane

## station X1
place: ground
sees: both
u: 100
v: -70
face: 180
fov: 45
note: far out on the open ground EAST of the road, looking WEST: the burning ground, its smoke and the river bend at the LEFT, open ground, the town wall and its south gate at the RIGHT
