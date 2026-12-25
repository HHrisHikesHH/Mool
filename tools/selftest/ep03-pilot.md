# Ep 3 shot records. PILOT: p03-p11 (the hole sequence). Format: story/PIPELINE.md section 4.
# Only CHANGES are written; the tool carries state forward. 'scene: new' resets presence, positions and fixtures.
# DECISIONS used here (user defaults 2026-12-17): courtyard layout = plan section 6 (see story/world/lane.md); p04/p05 captions swapped; p10 the stick LIES flat a hand-width short of Hari's knees, it does not hit him (IMPROVEMENTS.md "Story beats p08-p10").
# NOTE found while writing: station F (the fixed camera at the lane mouth) cannot see the hole: the neem trunk is exactly in front of it. Hole panels use W, U, G or N.

## p03
scene: new
station: W
size: ws
year: 0
sun: east
light: low dawn sun, from frame right (east), long shadows toward the wall
caption_ref: p03
beat: Dawn in the lane. Hari lies on his belly with his EYE at the hole, one hand tapping beats in the dust; Sakshi lies in the hollow under the neem with her four pups tumbling over her.
job: quiet devotion: a boy who has found the one thing nobody can forbid him to hear
at.hari: pos=hole+0,-0.5 pose=lying-belly face=hole eyes=hole age=11
at.sakshi: pos=den pose=lying face=camera
at.pups: pos=den+0.2,-0.3 pose=tumbling count=4
caption_sha: f1d3d8f5

## p04
station: N
off.pups: tumbling in the den just outside the close crop
size: mcu
caption_ref: p04
beat: Close on the boy's face at the hole: the eye pressed to the dark opening, Sakshi's upright right ear turned toward him from the hollow.
job: attention; the one thing at a glance is a single eye at a fist-sized hole
at.hari: pose=lying-belly face=hole eyes=hole
at.sakshi: pose=lying face=hole
caption_sha: 2c3d8357

## p05
station: H
enter: pupils from=courtyard
enter: vasudatta from=courtyard
size: ins
caption_ref: p05
beat: The view through the hole into the courtyard: rows of white-clad boys seen from behind, the teacher far off on the platform with a raised hand; the gate is close at the left edge.
job: wonder and distance: a whole world of sound that is one wall away
at.pupils: pos=mats pose=sitting-back-to-camera face=platform count=15
at.vasudatta: pos=platform+0,-1 pose=sitting face=mats
off.hari: outside the wall, behind the camera (his eye is the camera)
off.sakshi: outside in the den, behind the camera
off.pups: outside in the den, behind the camera
caption_sha: de98fce5

## p06
scene: new
station: D
size: ws
sun: west
light: low gold dusk sun straight ahead along the lane (west)
caption_ref: p06
beat: At the small back door at dusk Radha bends to take the leftover rice, a worn mat and sandals that were left out for her.
job: humility: what comes through the door is leftovers
at.radha: pos=back_door+0.6,-0.8 pose=bending face=basket
at.basket: pos=back_door+0.3,-0.4 pose=standing
caption_sha: 5047c908

## p07
scene: new
station: K
size: ecu
sun: east
light: warm window light
caption_ref: p07
beat: Bhima's calloused hands carve the round stick; pale curls fall; behind him on the shelf a small mended clay toy cart.
job: pride and craft: the hands that make the measure
at.bhima: pos=workshop+0,-0.5 pose=carving face=stick1
at.stick1: pos=workshop+0,-0.7 pose=held carried_by=bhima
at.clay_cart: pos=workshop+1,0.2 pose=standing
caption_sha: fbea68e5

## p08
scene: new
station: W
size: ms
sun: east
light: morning sun from the east (frame right)
caption_ref: p08
beat: The courtyard gate swings open and a twelve-year-old pupil in white steps out holding the round stick; he stops dead and looks down at Hari, who is still lying with his eye at the hole.
job: the moment of being seen: the one thing at a glance is the open gate on the left and the pupil's eyes on the boy at the right
event: pupil1 opens gate
state.gate: open
at.pupil1: pos=gate+0,-0.8 pose=standing face=hari eyes=hari
at.stick1: pos=gate+0,-0.8 pose=held carried_by=pupil1
at.hari: pos=hole+0,-0.5 pose=lying-belly face=hole eyes=hole age=11
at.sakshi: pos=den pose=lying face=pupil1
at.pups: pos=den+0.2,-0.3 pose=asleep count=4
caption_sha: 97d170e1

## p09
station: U
size: ws
caption_ref: p09
beat: The pupil throws the stick from the open gate; it spins in the air above the lane between him and Hari. His arm is still out in the throw.
job: dread: the stick frozen in mid-air like a verdict, the thrower at the gate on the left, Hari and Sakshi small on the right
event: pupil1 throws stick1 to=hari
at.pupil1: pos=gate+0.3,-0.7 pose=throwing face=hari eyes=hari
at.stick1: pos=gate+1.8,-1.0 pose=air
at.hari: pose=lying-belly face=pupil1 eyes=pupil1
at.sakshi: pose=lying face=pupil1
caption_sha: 97d170e1

## p10
station: W
size: ms
caption_ref: p10
beat: The stick lies flat in the dust a hand-width short of Hari's knees; it has not hit him. He is up on one elbow, stunned; the pupil at the gate points one stiff arm at him.
job: shock and shame: a thrown measure is a boundary
event: stick1 lands
at.stick1: pos=hole+-0.5,-1.2 pose=lying
at.pupil1: pos=gate+0.8,-0.9 pose=pointing face=hari eyes=hari
at.hari: pos=hole+0,-0.5 pose=on-elbow face=pupil1 eyes=pupil1 age=11
at.sakshi: pose=lying face=pupil1
caption_sha: 9521ac2b

## p11
station: W
size: ms
caption_ref: p11
beat: Sakshi has risen and stands over the fallen stick at Hari's feet, hackles up, teeth bared at the pupil, who backs toward the gate; Hari sits up behind her reaching for the stick; the hole is beside them.
job: first defiance: a dog stands where the boy was told he cannot
event: sakshi steps
event: pupil1 walks to=gate
at.sakshi: pos=hole+-0.5,-1.0 pose=standing-hackles face=pupil1
at.pupil1: pos=gate+0.2,-0.9 pose=backing face=sakshi eyes=sakshi
at.hari: pose=sitting face=stick1 eyes=stick1
caption_sha: eda46c93
