#!/usr/bin/env python3
"""Ep 3 v4: strict prompt rebuild (prompts + manifest + README only; never touches pages.json/images.json).
Adds per-panel CAMERA STATION + fixed-map block, auto-attaches ref-sakshi / location sheets / character sheets, two new
location sheets (ref-ghat, ref-square). Run: python3 tools/ep03-prompts.py && python3 tools/check-prompt-refs.py style/prompt-pack/ep03"""
import importlib.util, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
spec = importlib.util.spec_from_file_location('b4', ROOT / 'tools/build-ep03v4-pack.py')
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
O, L = B.O, B.L

# ---- location text -------------------------------------------------------------------------------
MAP = ("FIXED MAP (obey exactly; the attached location sheet shows it). The lane is a packed-earth street. A tall, plain, windowless mud-brick COURTYARD WALL, about three men high, runs along ONE side of it. "
       "ONE old NEEM tree grows against the wall's foot on the lane side, its heavy trunk and thick roots pressed to the wall, its crown spreading over the wall top. "
       "Exactly ONE hole: fist-sized, at GROUND level in the wall, directly beside the neem's roots on the GATE side of the trunk (between trunk and gate), with a thin crack above it; never two holes, never high in the wall. "
       "THE HOLE, outside and inside (always the same single hole): from the lane it is a fist-sized dark opening at ground level at the wall's foot, touching the neem's root on the gate side; from INSIDE the courtyard it is the same opening low in the foot of the gate wall, about four paces to the LEFT of the gate as you face that wall, behind the backs of the seated pupils and far from the teaching platform, with a small pale spot of daylight showing through it and a thin crack above it; the neem's root is NOT visible inside. "
       "The courtyard GATE (two heavy plank doors, iron studs, a plain lintel) is in the SAME wall about four paces beyond the neem; there is no other gate. "
       "Opposite the wall, on the other side of the lane, stands the carpenter's open WORKSHOP (low tiled roof on posts, plank bench with a hand-plane, leaning planks, wood shavings, a squat black pot of deep-red lac on a clay stand). "
       "INSIDE the courtyard there is only bare packed earth, rows of reed mats, a low earthen platform with a small brick fire-altar, a stack of logs and the stacked round sticks. COURTYARD PLAN: the platform, altar, logs and sticks stand against the FAR wall, facing the gate wall; the mats lie in rows between; every pupil sits facing the teacher with his back to the gate wall and the hole; the teacher never looks at the hole: NO workshop, bench or lac pot inside. "
       "Red appears ONLY on the lac (pot, ladle, lac-coated wood, the later red brick); every cloth, cord and wrap is undyed cream, grey or earth-brown. "
       "Hari is a small wiry boy of eleven (child head, thin limbs), never a teenager. Sakshi's litter is exactly FOUR pups when pups are shown.")
ST = {
 'F': "CAMERA STATION F (the fixed camera): the camera stands in the middle of the lane at its mouth, looking straight down it. In frame: the wall runs along the RIGHT edge; the neem stands in the right foreground against the wall; the hole is at ground level at the trunk's LEFT base, between trunk and gate; the gate is further down the wall on the right, about four paces beyond the neem; the workshop is on the LEFT across the lane; at the lane's far end low roofs, two palms and a pale river line.",
 'S': "CAMERA STATION S (side-on, the same view in p08 to p11): the camera stands in the lane at a child's height facing the wall squarely. LEFT to RIGHT: the courtyard GATE standing OPEN at the left edge, bare wall, then the NEEM trunk at the right edge with the single hole at ground level at its LEFT base. The workshop is BEHIND the camera and is not in frame.",
 'W': "CAMERA STATION W: the camera stands on the workshop side of the lane, facing the wall straight on. The wall fills the right two-thirds of the frame. The GATE is at the LEFT of the frame; the neem trunk stands to the RIGHT of the gate; the single hole is at ground level at the LEFT foot of the trunk, between gate and trunk. The workshop is BEHIND the camera and is not in frame.",
 'D': "CAMERA STATION D: the camera stands in the lane just beyond the gate, looking along the wall away from it, the wall on the RIGHT. The small plain back door is in the wall a few paces ahead. The neem, the hole and the gate are BEHIND the camera and NOT in frame; the workshop is not in frame.",
 'K': "CAMERA STATION K: the camera stands in the lane facing the workshop's doorway straight on. The wall, the neem, the hole and the gate are BEHIND the camera and NOT in frame.",
 'G': "CAMERA STATION G: the camera stands in the lane facing the gate straight on, gate at frame centre. The neem trunk is at the RIGHT edge of the frame and the single hole at ground level between the gate and the trunk (right of the gate). The workshop is behind the camera.",
 'N': "CAMERA STATION N: the camera is at ground level close to the neem's root, facing the wall. The trunk fills the RIGHT of the frame, the wall face behind it, the single fist-sized hole at the LEFT foot of the trunk (gate side), and the scraped dog-hollow under the root touching the hole. The gate is just out of frame at the LEFT.",
 'H': "CAMERA STATION H (through the hole): the camera IS the hole, lying at ground level in the gate wall, looking straight across the courtyard at the FAR wall, so the view is very low (a seated boy's knee height). In frame: the BACKS of the seated pupils and beyond them the platform and fire-altar against the far wall, the teacher on it facing this way. The gate is in the camera's own wall, four paces to the left, and is NOT in frame. The carpenter's workshop is OUTSIDE across the lane and must not appear.",
 'I': "CAMERA STATION I (the courtyard from its far corner): the camera is high at the end wall farthest from the gate, about eight paces from the gate wall, looking across the courtyard. LEFT: the gate wall, with the gate and the boy in it, and nearer the camera than the gate, about four paces from it, the single hole low in the same wall, a small slit of daylight. MIDDLE: rows of empty mats. RIGHT: the platform, fire-altar, logs and sticks against the opposite wall. The neem's crown shows over the gate wall.",
 'I2': "CAMERA STATION I2 (the howl, seen from the platform side): the camera is low beside the platform, facing the gate wall. In frame: the single fist-sized hole at ground level in that wall at frame centre-LEFT, blazing with white daylight, a dog's head in it; the gate about four paces to the RIGHT of the hole; between camera and wall the rows of seated pupils, who face the camera and have turned their heads over their shoulders to look back at the hole. The neem's root is not visible; the carpenter's workshop is not in frame.",
 'A': "CAMERA STATION A: inside the courtyard, facing the FAR wall with the platform and fire-altar against it. The gate wall, the gate and the hole are BEHIND the camera and NOT in frame.",
 'P': "CAMERA STATION P (plan view): straight overhead. The TOP edge of the frame is the platform side (teacher and fire-altar), the BOTTOM edge is the gate-wall side; the rows of mats run across the frame and everyone faces the top. No wall, gate or hole is in the frame.",
 'V': "CAMERA STATION V: inside the courtyard, looking along the gate wall toward the end wall beyond the gate. The platform and fire-altar are at the RIGHT, the gate wall with the gate is at the far LEFT; the hole is out of frame.",
 'J': "CAMERA STATION J: inside the courtyard, facing the gate wall: the glossy red brick sits low in that wall where the hole was; the gate is at the RIGHT edge of the frame. The platform and altar are BEHIND the camera and NOT in frame.",
 'U': "CAMERA STATION U: low on the ground in the lane near the workshop, looking up and across at the wall. The gate is at the LEFT of the frame, clearly visible about four paces from the neem; the neem trunk is right of the gate; the single hole at the LEFT foot of the trunk. The wall runs on the RIGHT side of the lane.",
 'B': "CAMERA STATION B: an extreme close view of the wall's face at the neem's root, the neem's root at the frame edge; the gate is out of frame.",
 'GH': "THE GHAT (identical in every picture): a broad flight of about ten wide rough stone steps descends from the town bank at the LEFT of the frame to a wide slow river; at the top a low mud wall and the first houses; across the river on the far bank a line of palms; low sun over the water to the RIGHT. No temples, no towers, no boats.",
 'SQ': "THE SQUARE (identical in every picture): a wide packed-earth town square ringed by low plastered mud-brick houses; cloth awnings on poles over baskets of grain and cloth on the near side, ALL cloth undyed bleached cotton in cream, grey and earth-brown (NO red, no saffron, no coloured cloth anywhere); under a bleached ivory DAYLIGHT sky (never night, never a black sky); at the centre ONE single-tier worn round stone step, low and flat-topped; the town's wooden gate (two plank doors under a plain lintel, in a mud-brick wall) at the far end, the road beyond. This overrides the accent rule above: NO red or accent colour at all in this place. No temples, no towers.",
}
STATION = {3:'F',5:'H',6:'D',8:'S',9:'S',10:'S',11:'S',25:'F',29:'K',35:'N',36:'F',37:'I',38:'P',39:'G',40:'A',43:'I2',44:'V',45:'V',46:'V',47:'F',49:'N',50:'F',51:'F',52:'F',53:'F',54:'F',55:'J',56:'F',59:'F',58:'B'}
GHAT = {12,13,14,15}; SQUARE = {16,17,18,19,20,21,23,24}
CAMFIX = {
 10: [('Quiet zone: the dark wall left.', 'Quiet zone: the wall behind them.')],
 6: [('Quiet zone: the plain wall at left.', 'Quiet zone: the plain wall at right.')],
 29: [('behind him the dark lane', 'the dark lane lies behind the camera'), ('Quiet zone: the dark lane behind.', 'Quiet zone: the dark above the doorway.')],
 43: [('from INSIDE the courtyard, low camera', 'low camera')],
}
SIDE = ("SIDE RULE for Sakshi (check before drawing): decide which way she faces. If she faces frame-RIGHT we see her RIGHT side: the near ear is her upright RIGHT ear, her near front foot is plain brown, and her folded LEFT ear and pale LEFT foot are on the far side (hidden or barely seen); never draw a folded ear or a pale foot on the near side. "
        "If she faces frame-LEFT we see her LEFT side: the near ear is the folded flap and the near front foot is the pale one. If she faces us or away, the folded ear must still be on HER left. Make whichever marks are visible large enough to read, even in shadow; only the one left front foot is pale.")
LASTDOG = ("THE LAST DOG (NOT Sakshi): a different dog, a great-great-descendant of Sakshi, many years later. A big, heavy, fully grown MALE village dog (pariah type) of about eight years: broad chest, thick neck, heavy square head, wide muzzle with a grey-white muzzle and grey eyebrows, a thick rough double coat in a darker, redder brown with a pale cream chest patch, thick strong legs, scarred ear edge, slow stiff movement. "
        "He is clearly bigger, heavier and older than the slim young female Sakshi: never slim, never young, no teats, no pups. No genitals visible. "
        "Fixed marks he keeps from the sheet and that must ALWAYS be correct: (1) LEFT ear folded and hanging, RIGHT ear upright; (2) LEFT FRONT FOOT pale cream like a sock, the other three feet brown; (3) tail tip kinked. "
        "He is a dog, never humanised: no human smile, no tears, no eyebrows as a person has, never on hind legs, not cute, not a breed.")
LASTDOG_SIDE = (SIDE.replace('SIDE RULE for Sakshi', 'SIDE RULE for the last dog').replace('decide which way she faces', 'decide which way he faces')
                .replace('If she faces', 'If he faces').replace('we see her', 'we see his').replace('is her upright', 'is his upright')
                .replace('her near front foot', 'his near front foot').replace('her folded', 'his folded').replace('HER left', 'HIS left'))
LASTDOG_IMG1 = ("Image 1: ref-sakshi.png, a DIFFERENT dog's ancestor: use this sheet ONLY to copy three marks (LEFT ear folded, RIGHT ear upright, pale cream LEFT front foot like a sock, kinked tail tip). "
                "Do NOT copy her face, age, build, coat, teats or pups, and do not draw her; ignore its layout.")
TEXT_AREA = "TEXT AREA: leave one calm, low-detail area (sky, wall, dark mass, still water or ground) where a caption box or speech bubble can sit without covering a face or the key action; choose the area that suits this composition."
PANEL_JOB = "PANEL JOB: the reader must feel {emo}. Show it through posture, hands and where the eyes look, never through a grin or frown label. The one thing that must read at a glance: {glance}."
JOB = {  # hand-written "one thing at a glance" lines for the signature panels
 4: "one eye at a dark hole in a wall",
 9: "the short stick frozen in mid-air, the boy in the open gate whose empty arm has just thrown it, and Hari at the hole below",
 19: "one boy stepping out of a closed ring of dark heads into the bare circle of dust, small and alone in the middle, the dog tugging at his wrap",
 20: "Hari reciting in a shaft of sun, chest out and hands open, every face in the crowd turned to him: the same light that lifts him also marks him",
 23: "a wall of open shouting mouths seen from below, and in the middle the wanderer small, still and unheard: an argument answered with noise",
 38: "rows of seated white-clad heads seen from straight above and ONE boy standing, a single vertical in a grid of everyone sitting",
 43: "a fist-sized hole in a dark wall blazing with white daylight, a dog's head thrown back howling inside it, and every seated man's silhouette turned toward it: the Veda stopped by a dog's voice",
}
REROLL = {  # corrections after strict image checks (2026-12-16); appended to the prompt
 3: "RE-ROLL CORRECTION (user review 2026-12-17): Hari's face must be AT the hole. The single hole is the small dark fist-sized opening at the foot of the wall, touching the neem's LEFT root, between the neem and the gate. Hari lies on his belly in the lane along the wall with his head right at that opening: his eye an inch from it, looking in, one hand flat in the dust beside it. Never have his face pressed to bare wall beside or away from the hole. Sakshi lies in the hollow under the neem on the RIGHT with her four pups. Only ONE hole.",
 4: "RE-ROLL CORRECTION: this is the PEEPING close-up, the same hole as p03, NOT an ear-to-the-wall picture. Extreme close-up from the lane side: the boy's face in three-quarter profile pressed close to a plastered MUD-BRICK wall (flat dry plaster, small cracks, never bark or stone), his NEARER EYE wide open, an inch from ONE small dark ragged fist-sized hole low in the plaster, a thin crack above it; a sliver of pale daylight shows inside the hole; the neem's grey root runs along the very bottom right edge of the frame to tie it to p03. His hand is flat on the wall beside the hole. Eleven years old, round child's face, wood-shavings in his hair. No second hole. No red.",
 5: "RE-ROLL CORRECTION (user review 2026-12-17): redraw as the boy's eye-view THROUGH ONE SMALL HOLE. The camera IS the hole at ground level, so the view is very low, at seated-boy knee height: mat edges, folded white knees and the BACKS of seated boys at waist height, never seen from above. EXACTLY FIFTEEN boys in white cotton with shaved heads and topknots, three neat rows of five, all facing the teacher; the nearest row is large in the frame. Beyond the boys, against the FAR wall and facing this way, the teacher sits small on the low earthen platform beside the small brick fire-altar and a stack of logs, one hand raised marking a rising note. The GATE is in the camera's own wall and is NOT in the picture. No neem tree anywhere in the courtyard, no workshop, no lac pot, no red. The hole's ragged dark plaster edge frames the picture on all sides, thick at the bottom with a clod of earth, and the opening is small, not a cave.",
 8: "RE-ROLL CORRECTION (user review 2026-12-17), beat 1 of 3 (p08 the pupil comes out, p09 he throws, p10 the stick lands). FRONTAL side view of the wall, camera in the lane at child height facing the wall squarely. ORDER LEFT to RIGHT: the courtyard GATE standing OPEN at the left edge, bare wall, then the NEEM at the right edge with the single hole at its left base. The pupil, a twelve-year-old with shaved head and topknot in clean white cotton, has just stepped out of the open gate onto the lane, a short round stick about a foot and a half long held low in one hand, glaring to the right. Hari is clearly the smaller boy: eleven, thin, child proportions, lying on his belly at the neem's root with his face AT the hole (the hole visible beside his face), unaware. Neither reads as a teenager. Sakshi lies in the hollow under the neem beside Hari with her four pups, exactly as in p09, her head lifted toward the open gate; she faces frame-LEFT, so her folded left ear and pale left front foot are on the NEAR side.",
 9: "RE-ROLL CORRECTION (user review 2026-12-17), beat 2 of 3: THE THROW. Same frontal side view and same geography as p08: the gate OPEN at the left, bare wall, the neem at the right with the hole at its left base; camera low in the lane. The pupil (twelve) stands in the open gateway at the left, small, in the follow-through of a throw: arm extended forward and EMPTY, weight on the front foot, so the reader sees WHO threw it. The short round stick (about a foot and a half) spins in the air above the lane between gate and neem, frozen mid-flight, curving toward the neem, with faint motion arcs; nothing else flies. Hari (eleven, thin child proportions, never a toddler and never a teenager) lies on his belly at the neem's root with his face at the hole, small in the frame, head turning up toward the stick; Sakshi lies in the hollow beside him with her four pups. The stick is not aimed to hit him, it arcs to land near him.",
 10: "RE-ROLL CORRECTION (user review 2026-12-17), beat 3 of 3: same frontal side view and geography as p08 and p09: the courtyard gate stands OPEN at the LEFT edge, bare wall, then the NEEM at the right with the single hole at its left base. The pupil (twelve) stands on the LEFT, a few paces out from the open gate, nearer the gate than Hari, his empty hand pointing RIGHT at Hari. Hari (eleven, clearly the smaller boy, thin, child proportions) sits back in the dust AT THE FOOT OF THE WALL at the neem's root on the RIGHT, right beside the hole, never in the middle of the lane, one hand raised in front of his face, flinching but unhurt. The short round stick lies FLAT on the ground, never standing, in the dust a hand-width in front of Hari's knees with a short scuff mark behind it. Sakshi lies in the hollow under the neem beside Hari with her four pups, exactly as in p09, her head lifted toward the pupil: she and the four pups MUST be visible, so she is not new in p11. She faces frame-LEFT, so her folded left ear and pale left front foot are on the NEAR side. No blood, no mark on Hari, he is not hit. Neither boy reads as a teenager.",
 11: "RE-ROLL CORRECTION (user review 2026-12-17): same frontal side view and geography as p08 to p10: the courtyard gate stands OPEN at the LEFT edge, bare wall, then the neem with the hole at its left base. Everyone is exactly where p10 left them: Hari sits up at the foot of the wall at the neem's root beside the hole; Sakshi, who was already lying beside him with her four pups in p09 and p10, has risen and stands over the stick with hackles up and teeth bared; the four pups stay in the hollow behind her. The short round stick lies FLAT on the ground at Hari's feet where it landed in p10, never in the air and never standing. The pupil (twelve) is on the LEFT, between them and the open gate, backing away TOWARD the gate with his hands up; he never stands to the right of the neem. Sakshi faces frame-LEFT toward the pupil, so her folded left ear and pale left front foot are on the NEAR side. Nobody is hit.",
 15: "RE-ROLL CORRECTION: use a 3:2 canvas, not a panoramic strip; arrange the five evenings in two rows on the same steps so everything stays inside a 19.5:9 crop. Each time Sakshi faces right her near front foot is plain brown (the pale cream sock is on her far left foot, hidden); when she faces left the near front foot is the pale one. Only Sakshi, no pups.",
 17: "RE-ROLL CORRECTION: the three pupils are fifteen-year-old BOYS, not young men: slim, narrow shoulders, boyish faces, no adult muscle. NO red or coloured cloth anywhere (every cloth undyed cream, grey or earth-brown); no headcloths or turbans on anyone.",
 19: "RE-ROLL CORRECTION: the camera hangs directly above the circle looking STRAIGHT DOWN at 90 degrees: NO horizon, NO sky, NO gate and NO buildings in the picture, only the tops of heads, shoulders, shadows and bare dust. Only ONE dog and NO puppies.",
 35: "RE-ROLL CORRECTION: exactly FOUR pups in total: three nursing at her belly and the smallest asleep on the boy's foot. Not five or six.",
 38: "RE-ROLL CORRECTION (strict check, 2026-12-16): the last attempt was a high oblique with the back wall, gate and tree visible, and the boy was pale. This overrides the Camera line above: CAMERA STRAIGHT OVERHEAD, exactly 90 degrees down, a true plan view. No wall, no gate, no tree, no horizon, no sky anywhere in the frame; only the earth floor, the white mats and the figures seen from above (tops of heads, shoulders, folded knees). The teacher and the small fire altar sit at the top edge of the frame as seen from above. Rows of seated white-clad men and boys on mats are pale shapes. In the centre aisle ONE small standing figure, seen from above as a small dark shape: dark brown rag cloth, dark hair, long shadow beside it; he must be the darkest thing in the picture. Nobody else is standing. 3:2 canvas.",
}
CROWDWORDS = ('crowd','market','assembly','rows','ring of','heads','pupils','elders','men ')
PEOPLE_REF = {'hari': 'ref-hari', 'bhima': 'ref-bhima', 'radha': 'ref-bhima', 'teacher': 'ref-teacher', 'wanderer': 'ref-wanderer'}

# ---- extra sheets -------------------------------------------------------------------------------------
B.REF_DESC['ghat'] = B.REF_DESC['ref-ghat'] = "location sheet: copy the river ghat, its stone steps, the bank and the far palms; ignore its layout and viewpoint"
B.REF_DESC['square'] = B.REF_DESC['ref-square'] = "location sheet: copy the market square, its awnings, the central stone step and the town gate; ignore its layout and viewpoint"
B.SHEETS = [s for s in B.SHEETS if s[0] in ('town2', 'wanderer')] + [
 ('ghat', 'Reference sheet: the river ghat', ['style-s1'],
  "Three views of the SAME place on a plain ground: (top) the whole ghat from the water's edge looking up the steps; (bottom left) the steps seen from the top looking down to the river at golden hour; (bottom right) the lowest steps with wet mud and reeds at the water. No people, no animals.",
  [ST['GH']], 'The ghat is in 4 pictures (Hari, the wanderer and Sakshi at the river); it keeps the steps and the river side fixed.'),
 ('square', 'Reference sheet: the market square and the town gate', ['style-s1'],
  "Three views of the SAME place on a plain ground: (top) the square seen from its near edge with the awnings and the central stone step; (bottom left) the single-tier round stone step close, bare dust round it, in daylight; (bottom right) the town's wooden gate seen from inside the square with the road beyond. No people, no animals.",
  [ST['SQ']], 'The square is in 8 pictures (the market, the crowd, the expulsion at the town gate); it keeps the step and the gate fixed.'),
]

# p04 was "kept from v2" (an ear-to-the-wall picture); the user's review (2026-12-17) replaces it with a new peeping close-up
B.KEEP.pop(4, None)
B.PANELS.append((4, ['hari'], None, 'wonder', "ECU, eye level at the wall, 85mm. Light: low dawn from frame left.",
                 "Extreme close-up of a boy's eye an inch from a small dark fist-sized hole in a mud-brick wall, pale daylight inside the hole.",
                 'वह सिर्फ़ सुनता नहीं था, गिनता था। उसे पहले से पता होता, आवाज़ कहाँ चढ़ेगी और कहाँ उतरेगी।'))
B.PANELS.sort(key=lambda p: p[0])

# p08-p10 are one beat (user review 2026-12-17): one side-on view, gate open at the left, neem at the right; a throw that lands short, no hit
BEAT = {
 8: ("FRONTAL side view, MS, camera at child height, 35mm. Light: morning sun from frame left. Blocking: the open gate at the left with the pupil just stepped out, the short stick held low; Hari lying on his belly at the neem's root on the right, his face at the hole; Sakshi in the hollow beside him with her four pups, head lifted toward the open gate. Quiet zone: the bare wall between them.",
     "A white-clad boy of twelve steps out of the open courtyard gate at the left holding a short round wooden stick and sees a poor boy of eleven at the right, beside the neem, peeping into a hole at the foot of the wall; a young dog with her four pups lies in the hollow beside him."),
 9: ("FRONTAL side view, the same view as p08, frozen frame, camera low, 35mm. Light: hard morning sun. Blocking: the pupil in the open gateway at the left in the follow-through of his throw, arm forward and empty; the stick spinning in mid-air between gate and neem; Hari at the neem's root on the right turning his head up. Quiet zone: the bare wall.",
     "A short round wooden stick frozen in mid-air over the lane, just thrown by a boy in white who stands in the open gate at the left; at the right, at the foot of the wall by the neem, a poor boy and a dog with her pups look up at it."),
 10: ("FRONTAL side view, the same view as p08 and p09, camera low at Hari's eye level, 50mm. Light: hard morning sun. Blocking: the pupil on the left, a few paces out from the open gate, his empty hand pointing right; Hari sitting back at the foot of the wall at the neem's root beside the hole; Sakshi in the hollow beside him with her four pups, head lifted; the stick lying flat in the dust just before his knees. Quiet zone: the bare wall.",
      "At the foot of the wall by the neem a poor boy sits back, one hand raised, unhurt, beside a young dog and her four pups; a short round stick lies flat in the dust a hand-width in front of his knees, a scuff mark behind it; a white-clad boy of twelve on the left points at him."),
 11: ("FRONTAL side view, the same view as p08 to p10, camera low at dog height, 35mm. Light: hard morning sun. Blocking: the open gate at the left; the pupil backing toward it, hands up; Sakshi risen, standing over the flat stick at Hari's feet, facing left, teeth bared; Hari sitting up at the foot of the wall by the neem's root beside the hole; the four pups in the hollow behind her. Quiet zone: the bare wall.",
      "A young dog stands bristling over a short round stick lying flat at a poor boy's feet, teeth bared toward the left, where a white-clad boy of twelve backs away toward the open gate with his hands up; behind the dog the boy sits up at the foot of the wall and her four pups stay in the hollow."),
}
# Sakshi stays in the frame once she is at the hole: p08 to p11 all carry her (with her pups)
B.PANELS = [(p[0], p[1], 'mother' if p[0] in (8, 10, 11) else p[2], p[3], BEAT[p[0]][0], BEAT[p[0]][1], p[6]) if p[0] in BEAT else p for p in B.PANELS]

# Courtyard plan (user chose the recommended layout, 2026-12-17): hole in the gate wall behind the pupils' backs, platform on the far wall
COURT_BEAT = {
 5: ("Insert CU through the hole, 85mm, very low. Light: morning sun on the courtyard. Blocking: the hole's rough dark edge frames all four sides; the backs of seated boys near the camera, the teacher far off on the platform facing this way, one hand raised. Quiet zone: the black frame of the hole.", None),
 37: ("WS, high camera at the end wall farthest from the gate, 24mm. Light: cold white dawn from above. Blocking: Hari alone and small stepping through the open gate on the left; empty mats across the middle; platform, altar and stacked sticks on the right; the slit of daylight low in the gate wall on the left. Quiet zone: the bare yard.",
      "A poor boy, small, steps through a heavy gate into a large bare courtyard at dawn: rows of white mats, a low platform with a small fire altar and stacked round sticks across the yard, and low in the gate wall a small slit of daylight."),
 40: ("MS, low camera among the mats, 50mm, facing the platform. Light: the altar fire from below. Blocking: the teacher seated before the altar beginning to chant, eyes closed, one hand raised; in the near foreground at one side Hari STANDING, only his hip and his white-knuckled fist in frame, closed round a small dark red lump. Quiet zone: the dark wall above.",
      "A white-clad teacher seated before a small fire altar chants with his eyes closed and a hand raised; in the near foreground a standing boy's white-knuckled fist is closed round a small dark red lump."),
 43: ("Signature shot: splash, 24mm, low camera beside the platform looking at the gate wall. Light: white daylight blazing through the hole. Blocking: the low hole blazing, the dark silhouette of a dog's head thrown back howling in it; the seated pupils face the camera with their heads turned over their shoulders to the hole; Hari the one standing figure in the centre aisle, turned to the hole; the teacher in the near right foreground, seen from behind, turned to it too. Quiet zone: the dark wall above the hole.",
      "Inside a courtyard, a low fist-sized hole in the wall blazes with daylight and in it is the silhouette of a dog's head thrown back, howling; every seated boy has turned his head back over his shoulder to it; one boy stands among them; a teacher in the near foreground turns to look."),
 44: ("MS, low camera, 35mm. Light: cold dawn. Blocking: the teacher has come from the platform at the right and stands over Hari, his eyes on the boy's face, one hand half out; Hari standing, lips together, fist white; elders blurred behind. Quiet zone: the dark upper left.", None),
 45: ("CU two-shot, eye level, 85mm. Light: hard side-light from frame left. Blocking: Hari on the left, the teacher on the right, faces close, eyes locked; the teacher's eyes wet, the boy's steady. Quiet zone: the black above.", None),
 46: ("MS, eye level, 35mm. Light: cold dawn. Blocking: the eldest elder rises with one hand lifted toward the gate at the far LEFT; the teacher looks at the floor; Hari small at the centre; the rows blurred behind. Quiet zone: the dark yard.", None),
 55: ("MS, eye level, 50mm, INSIDE the courtyard. Light: last dusk light. Blocking: old Vasudatta, thin and bent, alone in the empty courtyard, stoops at the gate wall and touches with his fingertips a glossy dark-red brick set low in it. Quiet zone: the dark yard.", None),
}
B.PANELS = [p[:4] + (COURT_BEAT[p[0]][0], COURT_BEAT[p[0]][1] or p[5], p[6]) if p[0] in COURT_BEAT else p for p in B.PANELS]
B.PANELS = [p[:1] + (['teacher', 'hari'],) + p[2:] if p[0] == 43 else p for p in B.PANELS]

def need_dog(p):
    import re
    return bool(p[2] or re.search(r'\b(dog|sakshi|pups?)\b', (p[4] + ' ' + p[5]).lower()))

def build_panel(p):
    n, cast, dog, emo, cam, scene, words = p
    if n == 9:
        cast, dog = ['hari', 'pupil1'], 'mother'
    for a, b in CAMFIX.get(n, []):
        cam = cam.replace(a, b)
    dog = dog or ('mother' if need_dog(p) else None)
    last = False
    if n >= 51 and dog == 'adult':
        # the grown dog of Sakshi's line is a DIFFERENT dog (THE LAST DOG); only when the scene shows a dog
        if re.search(r'\bdog\b', (scene + ' ' + cam).lower()): last = True
        else: dog = None
    st = STATION.get(n)
    pri = []
    if dog: pri.append('ref-sakshi')
    if st: pri.append('ref-town2')
    if n in GHAT: pri.append('ref-ghat')
    if n in SQUARE: pri.append('ref-square')
    if n == 7: pri.append('ref-cart')
    pri += list(dict.fromkeys(PEOPLE_REF.get(B.KEYREF.get(k, '').replace('ref-', ''), 'ref-' + B.KEYREF[k]) if k in B.KEYREF else None for k in cast))
    if n == 4: pri = ['ref-hari', 'ref-town2']  # close-up: no camera station, but the same wall and hole
    pri = [a for a in dict.fromkeys(pri) if a]
    over = ['ref-teacher'] if (n in BEAT or n == 43) and len(pri) > 3 and 'ref-teacher' in pri else []  # keep the style sheet; the pupil is described in the text
    full = [a for a in pri if a not in over] + ['style-s1']
    att = full[:4]
    dropped = over + full[4:]
    head, att_txt = B.attach_text(att)
    if last: head = re.sub(r'^Image 1: ref-sakshi\.png, .*$', lambda m: LASTDOG_IMG1, head, count=1, flags=re.M)
    parts = [L.CORE, L.MANNER['s1'], L.CANVAS, 'Camera: ' + cam]
    if st: parts.append(ST[st])
    if st and n >= 51: parts.append('AFTER-STATE (overrides any open hole named above): from now on the hole is SEALED. At exactly that spot, at ground level beside the neem root on the gate side, one glossy dark-red lac-coated brick is set in the wall; there is NO open hole anywhere (from inside the courtyard the same low spot shows the brick, with no daylight through it). A round wooden stick stands upright on the grave under the neem.')
    if n == 7: parts.append('CART ONLY: the clay-and-wood cart is a small background object on a shelf, copied from the attached sheet; do NOT draw the old woman, any person, or any bead necklace from that sheet, and no red beads.')
    if n in GHAT: parts.append(ST['GH'])
    if n in SQUARE: parts.append(ST['SQ'])
    glance = JOB.get(n) or scene.split(';')[0].rstrip('.')
    parts.append(PANEL_JOB.format(emo=emo, glance=glance if n in JOB else glance[0].lower() + glance[1:]))
    parts.append('Scene: ' + scene)
    if n in REROLL: parts.append(REROLL[n])
    sl = scene.lower() + ' ' + cam.lower()
    if cast and not any(w in sl for w in CROWDWORDS):
        names = [B.CH[k].split(' (')[0].split(':')[0].split(' at about')[0].split(',')[0] for k in cast]
        who = ', '.join(names + (['THE LAST DOG' if last else 'Sakshi' + (' and her four pups' if 'pup' in sl else '')] if dog else []))
        parts.append('EXTRAS RULE: show only the living figures named in the Scene and in "Who is in it" (' + who + '); no other person, child, dog or animal anywhere, not even small in the background. Count them before you finish.')
    parts.append(TEXT_AREA)
    if st or n == 4: parts.append(MAP.replace(" Sakshi's litter is exactly FOUR pups when pups are shown.", ' No pups appear in this picture.') if last else MAP)
    if cast: parts.append('Who is in it (match the attached sheets): ' + '; '.join(B.CH[k] for k in cast) + ('; THE LAST DOG (a grown male dog, described below)' if last else '') + '.')
    parts.append(O.CLOTH)
    if last: parts += [LASTDOG, LASTDOG_SIDE]
    elif dog: parts += [L.SAKSHI, B.DOG[dog], SIDE]
    parts.append((O.NEG + L.NEG_DOG + O.NEGX if dog else O.NEG + O.NEGX) + '.')
    return att, att_txt, head + '\n\n'.join(parts), dropped

def build_prompts():
    OUT = B.OUT
    for f in OUT.glob('*.md'):
        if f.name != 'README.md' and f.name != 'EDITS.md': f.unlink()
    items = []; counts = {}
    for p in B.PANELS:
        for a in build_panel(p)[0]: counts[a] = counts.get(a, 0) + 1
    for sid, title, att0, spec, descs, why in B.SHEETS:
        why = why.format(n=counts.get('ref-' + sid, 0))
        head, att_txt = B.attach_text(list(att0))
        place = sid in ('town2', 'ghat', 'square')
        parts = [L.CORE, L.MANNER['s1'], O.SHEET_CANVAS, 'Reference sheet: ' + spec,
                 ('The place: ' + ' '.join(descs)) if place else 'The subjects: ' + ' '.join(d + '.' for d in descs) + ' Fictional people, painted as real faces, never idealised.',
                 '' if place else O.CLOTH,
                 O.NEG + (', people, any dog or animal, temples, palaces, towers, weapons, modern objects.' if place else ', any dog or animal, scenery, props other than described, gold, weapons, modern objects.')]
        body = head + '\n\n'.join(x for x in parts if x)
        name = 'ref-' + sid
        (OUT / f'{name}.md').write_text(f'# {title}\n\nSave as `{name}.png` (rename exactly; later prompts attach it).\n\nNew ChatGPT chat, outside any Project. Attach the images below, then copy the whole block (copy button) and paste it.\n\n**Attach:** {att_txt}\n\n**Why this image:** {why}\n\n## Prompt\n```text\n{body}\n```\n')
        items.append((name, list(att0), title))
    for p in B.PANELS:
        n = p[0]; att, att_txt, body, dropped = build_panel(p); name = B.pid(n)
        nd = f"\n\n**Not attached (ChatGPT takes 4; described in the prompt text instead):** {', '.join(d + '.png' for d in dropped)}" if dropped else ''
        (OUT / f'{name}.md').write_text(f"# Ep 3 v4, panel {n:02d}: {B.ACTS[B.act_of(n)]} ({p[3]})\n\nSave as `{name}.png` (keep ChatGPT's file name; the ingest script renames by generation time).\n\nNew ChatGPT chat, outside any Project. Attach the images below, then copy the whole block (copy button) and paste it.\n\n**Attach:** {att_txt}{nd}\n\n**Planned words (context, not part of the prompt):** {p[6]}\n\n## Prompt\n```text\n{body}\n```\n")
        items.append((name, att, f'Ep 3 v4, panel {n:02d} ({B.ACTS[B.act_of(n)]}, {p[3]})'))
    order = B.plan(items, B.EXISTING)
    order = [d for d in order if d['role'] == 'ref'] + sorted((d for d in order if d['role'] == 'leaf'), key=lambda d: d['id'])
    B.write_manifest(OUT / 'manifest.json', 'art-inbox/s1e03', order, B.EXISTING)
    return order

B.build_panel = build_panel
if __name__ == '__main__':
    order = build_prompts()
    B.write_readme(order)
    r = B.OUT / 'README.md'; t = r.read_text()
    t = t.replace("**Make these two reference sheets first and rename them exactly:** `ref-town2.png`", "**Make these FOUR reference sheets first and rename them exactly:** `ref-ghat.png` (the river steps), `ref-square.png` (the market square and the town gate), `ref-town2.png`")
    t = t.replace("and `ref-wanderer.png`.", "and `ref-wanderer.png`.\n\n**Every lane or courtyard prompt now carries a CAMERA STATION line (F, S, W, D, K, G, N, H, I, A, J, U) plus the FIXED MAP block; the station says exactly where the camera stands and what sits left and right. Do not change those lines. If a prompt says 'Not attached', ChatGPT's 4-image limit was hit and that character is described in the text instead.**", 1)
    t = t.replace('so 9 are **kept**', 'so 8 are **kept**').replace('**51 are new**', '**52 are new**')
    r.write_text(t)
    print(len(order), 'items; refs:', [d['id'] for d in order if d['role'] == 'ref'])
