# WORLD for Ep 5: Shrutadeva's house and the east road. CANONICAL PLAN from story/s1/ep05/PLAN-v3.md section 6. Loaded together with story/s1/ep04/world (same town, same cast).
# House frame: u runs EAST (0 to 20 paces), v runs NORTH (0 to 16 paces); the street is on the NORTH side. Front court v 10-16; inner rooms v 6-10; back court v 0-6.
# Road frame: origin = the town's EAST gate; u runs EAST along the road, v NORTH.
# Ep 5 screen direction: in back-court views the inner house is toward the LEFT and the servants' door / outside world toward the RIGHT wherever the stations allow; on the road, EAST (away from town) = moving frame-RIGHT.

## place back5
era: s1-manu
note: the BACK COURT of a big Brahmin house: packed earth, plain lime-washed mud walls, a stone mortar sunk flush in the ground, a well in the south-east corner, a small storeroom on the west side, a narrow servants' door in the east wall onto a back lane, the inner doorway to the house in the north side
look: a walled back court of packed earth behind a big house: plain lime-washed mud walls a man and a half high, a stone mortar sunk flush in the ground, a low round well, a small dark storeroom with a low plank door, a narrow servants' door in the outer wall, and a carved wooden inner doorway into the house

## place front5
era: s1-manu
note: the FRONT COURT (men's court) of the same house: swept earth, a low household-fire platform on the EAST side, mats and a lamp at the centre, the heavy street door in the NORTH wall, the inner passage door in the SOUTH side
look: a walled front court of swept earth: lime-washed walls, a low clay household-fire platform on one side, reed mats round a single clay lamp in the middle, a heavy carved street door in the outer wall and an inner passage door back into the house

## place room5
era: s1-manu
note: the bride's small inner room (the WEST one of the row of inner rooms): one small window, a low bed, a carved doorframe
look: a small inner room of a big house: lime-washed mud walls, one small high window, a low wooden bed, and a carved wooden doorframe

## place road5
era: s1-manu
note: OUTSIDE the town's EAST gate: a dusty road running EAST across open fields to a wide ford; a crossroads 40 paces out with a dry stepped tank on its south side and a stone cattle trough on its north side; the outer road from the burning ground comes in from the south
look: open flat country outside a brick town wall: a dusty road running away from a timber town gate across stubble fields; a crossroads of trodden earth with a dry stepped stone tank on one side and a long stone cattle trough on the other; further on, a wide shallow river ford under an open sky

## place legend5
era: s1-legend
nosheet: yes
note: a told legend, painted as a memory: an assembly of seated sages in an open timber pavilion, a king's seat far back; one woman rising
look: an open timber pavilion with rows of seated sages, a king's seat far back, hard light from the open side

## anchor storedoor
place: back5
u: 3
v: 3
note: the low plank door of the small storeroom on the WEST side of the back court, facing EAST toward the mortar

## anchor mortar
place: back5
u: 7
v: 3
note: a stone mortar sunk flush in the ground, knee-wide and a forearm deep, four paces east of the storeroom door; paddy and a flat winnowing basket beside it

## anchor innerdoor
place: back5
u: 10
v: 6
note: the inner doorway from the house into the back court, with one step and a carved wooden frame

## anchor servdoor
place: back5
u: 20
v: 2
note: the narrow servants' door in the EAST wall, opening onto the back lane

## anchor well
place: back5
u: 18
v: 0.6
note: a low round well with a rope and a clay pot, in the south-east corner

## anchor passdoor
place: front5
u: 10
v: 10
note: the inner passage door in the SOUTH side of the front court, leading back into the house

## anchor lampc
place: front5
u: 10
v: 13
note: mats round a single clay lamp at the centre of the front court

## anchor fireplat
place: front5
u: 17
v: 13
note: the low household-fire platform on the EAST side of the front court

## anchor streetdoor
place: front5
u: 10
v: 16
note: the heavy street door in the NORTH wall, with a raised threshold

## anchor bed5
place: room5
u: 1
v: 1
note: a low bed and a small window high in the wall

## anchor egate
place: road5
u: 0
v: 0
note: the town's EAST gate: timber leaves in the brick wall, open

## anchor crossroads
place: road5
u: 40
v: 0
note: the crossroads 40 paces out: bare trodden earth where two roads cross

## anchor tank
place: road5
u: 40
v: -9
note: a dry stepped tank (stone steps down to a dry bottom) on the SOUTH side of the crossroads

## anchor trough
place: road5
u: 40
v: 6
note: a long stone cattle trough on the NORTH side of the crossroads

## anchor outerroad
place: road5
u: 40
v: -40
note: the outer road coming up from the SOUTH (from the burning ground) to the crossroads

## anchor eroad
place: road5
u: 500
v: 0
note: the road running EAST across flat fields

## anchor ford
place: road5
u: 1000
v: 0
note: a wide shallow FORD where the river bends north: the road goes down into the water and up the far bank, east; open sky beyond

## anchor council
place: legend5
u: 0
v: 6
note: rows of seated sages in white in an open pavilion

## station K1
place: back5
sees: both
u: 3.5
v: 3.6
face: 0
fov: 30
note: in the storeroom door on the WEST side, looking EAST across the back court toward the mortar and the narrow servants' door in the far wall

## station K2
place: back5
sees: both
u: 19
v: 3
face: 180
fov: 30
note: beside the servants' door on the EAST side, looking WEST across the back court toward the mortar and the storeroom door in the far wall
shows: storedoor, mortar, innerdoor, well, servdoor

## station K3
place: back5
sees: both
u: 7
v: 1
face: 90
fov: 35
height: low
note: low on the ground just south of the mortar, looking NORTH up past its stone rim to the sky

## station KD
place: back5
sees: both
u: 23
v: 0.8
face: 158
fov: 25
note: in the back lane outside the servants' door, looking WEST-NORTH-WEST straight through the narrow door: across the back court to the carved inner doorway; the house's east wall fills the rest of the frame
shows: servdoor, mortar, innerdoor

## station KS
place: back5
sees: both
u: 5
v: 3
face: 180
fov: 25
note: just outside the storeroom door, looking WEST into it

## station F
place: front5
sees: both
u: 10
v: 9.6
face: 90
fov: 30
note: in the inner passage door looking NORTH into the front court: the lamp and the mats in the centre, the heavy street door far behind them

## station FL
place: front5
sees: both
u: 13
v: 12
face: 150
fov: 25
height: low
note: low in the front court east of the lamp, looking WEST-NORTH-WEST across the lamp

## station R5
place: room5
sees: both
u: 4
v: 1
face: 180
fov: 30
note: in the bride's room, looking WEST at the bed and the window

## station C
place: road5
sees: both
u: 70
v: 20
face: 215
fov: 35
note: high on the road verge north-east of the crossroads, looking SOUTH-WEST: the east gate in the town wall at the RIGHT, the crossroads in the centre, the outer road coming up from the south at the LEFT

## station CC
place: road5
sees: both
u: 41.5
v: -3.2
face: 88
fov: 30
height: low
note: at ground level just south of the pot on the crossroads, looking NORTH along the dust

## station CW
place: road5
sees: both
u: 20
v: -50
face: 95
fov: 33
note: in the fields south of the road between the gate and the crossroads, looking NORTH: the east gate in the town wall at the LEFT, the crossroads at the RIGHT

## station RD
place: road5
sees: both
u: 600
v: -12
face: 90
fov: 25
note: lateral beside the east road, looking NORTH across it: the road runs from the LEFT (west, the town) to the RIGHT (east, the ford)

## station FD
place: road5
sees: both
u: 985
v: -18
face: 40
fov: 30
note: on the near (west) bank of the ford, looking NORTH-EAST over the wide water and the far bank

## station FW
place: road5
sees: both
u: 996
v: -1
face: 0
fov: 25
height: low
note: at dog height at the water's edge on the near bank, looking EAST along the road over the ford

## station LG
place: legend5
sees: both
u: 0
v: 0
face: 90
fov: 30
height: low
note: low among the seated sages, looking at the one who rises

## place street5
era: s1-manu
note: the street on the NORTH side of Shrutadeva's house: a broad swept street of the north-east quarter, the house's long lime-washed front wall with a heavy carved street door, neighbouring big houses
look: a broad swept street of big houses: long lime-washed front walls, heavy carved street doors with raised thresholds, flat roofs

## anchor housefront
place: street5
u: 10
v: 16.5
note: the heavy carved street door of Shrutadeva's house, in its long lime-washed front wall, a raised threshold, mango-leaf strings over it for the wedding

## anchor shelf
place: back5
u: 1.2
v: 3.3
note: a plank shelf on the back wall inside the small dark storeroom

## station ST
place: street5
sees: both
u: 30
v: 40
face: 230
fov: 27
height: high
note: high above the street to the north-east, looking SOUTH-WEST down at the house front and the street door

## station KI
place: back5
sees: both
u: 11.5
v: 4.5
face: 130
fov: 15
note: close in the back court just south-east of the inner doorway, looking NORTH-WEST at its carved frame

## station KP
place: back5
sees: both
u: 9
v: 1.5
face: 77
fov: 20
note: in the back court south of the inner doorway, looking NORTH at it: the doorway is a frame within the frame

## station KN
place: back5
sees: both
u: 14
v: 2.5
face: 355
fov: 22
note: in the back court west of the servants' door, looking EAST at it: the narrow door bright with the lane beyond

## station KL
place: back5
sees: both
u: 23
v: -12
face: 100
fov: 25
note: out in the back lane south-east of the servants' door, looking NORTH-WEST at the house's east wall and its narrow door; the lane runs off to the RIGHT (east, toward the gate)
shows: servdoor

## station FI
place: front5
sees: both
u: 11.5
v: 14.5
face: 135
fov: 20
height: low
note: low in the front court close to the street door, looking NORTH-WEST at its threshold

## station CS
place: road5
sees: both
u: 40
v: -6
face: 90
fov: 25
note: on the crossroads just south of the road, looking NORTH: the town side (west) at the LEFT, the far side (east) at the RIGHT

## station CN
place: road5
sees: both
u: 41
v: -16
face: 92
fov: 30
note: on the outer road just south of the crossroads, looking NORTH across it: the gate side (west) at the LEFT, the east road at the RIGHT

## station FK
place: road5
sees: both
u: 992
v: -5
face: 115
fov: 23
note: on the near (west) bank of the ford, looking NORTH-WEST at the two at the water's edge

## station FC
place: road5
sees: both
u: 970
v: -60
face: 60
fov: 30
height: high
note: high above the near bank south-west of the ford, crane-up, looking NORTH-EAST over the wide ford and the far bank into the widest open sky of the season

## station RE
place: road5
sees: both
u: 60
v: 0
face: 0
fov: 27
note: standing on the east road beyond the crossroads, looking straight EAST along it to the horizon

## station FF
place: front5
sees: both
u: 10.5
v: 10.2
face: 33
fov: 22
note: in the inner passage door looking NORTH-EAST across the front court to the household fire on its low platform on the EAST side

## station MM
place: madhuhouse
sees: both
u: 1.5
v: -2.5
face: 105
fov: 40
note: inside Madhu's one room, by the door, looking NORTH across the room to the sleeping mats and the lamp niche

## anchor farbank
place: road5
u: 1030
v: 0
note: the far (east) bank of the ford, the road climbing out of the water and on east under open sky

## station CR
place: road5
sees: both
u: 46
v: -8
face: 102
fov: 28
note: on the road verge south-east of the crossroads, looking NORTH across the road

## station TB
place: back5
u: 24
v: -8
face: 132
fov: 34
sees: both
height: high
note: high above the back lane south-east of the house: a high three-quarter view looking NORTH-WEST down into the whole open back court over its wall
shows: storedoor, mortar, innerdoor, servdoor, well

## station TF
place: front5
u: 24
v: 4
face: 142
fov: 25
sees: both
height: high
note: high above the house's east side: a high three-quarter view looking NORTH-WEST down into the whole front court

## station TR
place: road5
u: 95
v: -60
face: 145
fov: 26
sees: both
height: high
note: high above the fields south-east of the crossroads: a high three-quarter view looking NORTH-WEST over the crossroads, the tank and the trough, with the town wall and the east gate beyond

## station CG
place: road5
sees: both
u: 48.6
v: -2.0
face: 186
fov: 24
note: on the road a few paces east of the crossroads, looking WEST down the road to the town wall and the east gate

## station FG
place: road5
sees: both
u: 993.5
v: -1.6
face: 135
fov: 30
note: on the near (west) bank of the ford, close by the water, looking NORTH-WEST at the girls at the water's edge

## anchor roadmid
place: road5
u: 600
v: 3
note: the dusty road running straight EAST across flat open fields of stubble, a few low trees far off, no buildings

## station KC
place: back5
sees: both
u: 4.4
v: 2.6
face: 15
fov: 25
note: close in the back court beside the mortar, looking EAST

## station K2N
place: back5
sees: both
u: 14
v: -1.5
face: 150
fov: 30
note: in the south-east part of the back court, looking WEST-NORTH-WEST across it toward the storeroom

## station KM
place: back5
sees: both
u: 16
v: 2
face: 145
fov: 30
note: in the back court near the servants' door, looking NORTH-WEST across the court at the inner doorway

## station FB
place: front5
sees: both
u: 9.3
v: 12.6
face: 18
fov: 25
height: low
note: low by the lamp in the front court, looking NORTH-EAST, lamp from below

## station FS
place: front5
sees: both
u: 7.5
v: 13
face: 0
fov: 35
height: low
note: low on the west side of the lamp in the front court, looking EAST across it

## station CY
place: road5
sees: both
u: 41
v: 18
face: 270
fov: 25
height: high
note: high above the road north of the crossroads, looking SOUTH down at it

## station CT
place: road5
sees: both
u: 40.5
v: -9
face: 84
fov: 25
note: on the outer road just south of the crossroads, looking NORTH

## station CS2
place: road5
sees: both
u: 41.6
v: -4.5
face: 85
fov: 20
note: on the outer road close to the crossroads, looking NORTH, long lens
