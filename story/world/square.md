# WORLD: the market square and the town gate (Ep 3 p16-p24). u runs EAST, v runs NORTH; the stone step is (0,0); the town gate is NORTH; the road outside is beyond it.

## place square
era: s1
look: a wide packed-earth market square ringed by low plastered mud-brick houses; undyed cream and earth-brown cloth awnings on poles over baskets of grain; bleached daylight sky; no red or coloured cloth anywhere, no temple, no tower

## fixture towngate
anchor: town_gate
default: open
say: The town gate

## anchor stone_step
place: square
u: 0
v: 0
look: ONE worn, round, single-tier, flat-topped stone step in the middle of the square

## anchor awnings_west
place: square
u: -9
v: 3
look: cloth awnings over market baskets

## anchor awnings_east
place: square
u: 9
v: 3
look: cloth awnings over market baskets

## anchor awnings_south
place: square
u: 1
v: -12
look: cloth awnings over market baskets

## anchor town_gate
place: square
u: 0
v: 16
look: the town's wooden gate: two plank doors between square mud-brick posts, a plain lintel

## anchor road
place: square
u: 0
v: 24
look: the bright empty road OUTSIDE the town, seen through the open gate

## station QA
place: square
u: 0
v: -14
face: 90
fov: 40
sees: both
height: high
note: at the edge of the square, slightly raised, looking across the crowd

## station QO
place: square
u: 0
v: 0
face: 90
fov: 7
sees: both
overhead: yes
height: high
note: STRAIGHT OVERHEAD, exactly 90 degrees down; no horizon, no sky, no buildings

## station QL
place: square
u: 0.4
v: -4.5
face: 90
fov: 44
sees: both
height: low
note: on the ground just inside the ring of the crowd, facing the stone step

## station QM
place: square
u: 0
v: -4
face: 90
fov: 38
sees: both
note: close, facing the stone step

## station QW
place: square
u: 0
v: -7.5
face: 90
fov: 44
sees: both
height: low
note: on the ground inside the shouting crowd, looking between them at the stone step

## station QE
place: square
u: 0
v: -0.8
face: 270
fov: 40
sees: both
note: beside the stone step, looking out at the edge of the crowd

## station QG
place: square
u: 1
v: 8.5
face: 95
fov: 38
sees: both
note: inside the town behind the boy, looking out through the open gate

