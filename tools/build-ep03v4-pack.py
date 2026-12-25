#!/usr/bin/env python3
"""Build the Ep 3 v4 (The Leftover Sound) pack: 2 new reference sheets + 51 new panels, the keep/edit table,
the Hindi pages.json, episode.json, images.json. Single source of truth for Ep 3 v4: PANELS (pictures), TEXT (Hindi), META (tags, sources).

Plan: story/s1/ep03/PLAN-v4.md.  Run:  python3 tools/build-ep03v4-pack.py
WARNING: it rewrites pages.json / images.json / the prompt folder. Do NOT run it after panels are ingested or after hand-edits to the text.
"""
import sys as _sys
if '--legacy' not in _sys.argv: _sys.exit('Superseded: Ep 3 prompts are built from story/world and shots.md (see story/PIPELINE.md). This script would overwrite pages.json.')
import importlib.util
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from packorder import plan, write_manifest, readme_table


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


O = load('ep03old', 'tools/build-ep03-pack.py')   # reuse its character text, cloth rules, dog states
L = O.L
OUT = ROOT / 'style/prompt-pack/ep03'
EDIR = ROOT / 'story/s1/ep03'
# already made and still valid: style plate, Sakshi sheets, Ep 3's old sheets for Hari / Bhima+Radha / teacher+pupils, the clay cart
EXISTING = ['style-s1', 'sakshi-s1-turn', 'ref-sakshi', 'ref-cart', 'ref-hari', 'ref-bhima', 'ref-teacher']
N, P, C = 'narrator', 'people', 'chant'

# ---------------------------------------------------------------- picture side
CH = dict(O.CH)
CH['hari'] = ("HARI at about eleven: a wiry boy, brown skin, a short undyed wrap held by a waist-cord, hair cropped with one tuft, wood-shavings in his hair, bare feet, big listening eyes "
              "(the same boy as the attached sheet's nine-year-old, two years older and a little taller)")
CH['wanderer'] = ("THE HAIR-BLANKET MAN, about fifty-five: lean and weathered, a heavy dark coarse hair-blanket draped over one shoulder even in the heat, a plain wrap, a grey-streaked beard, "
                  "matted hair, deep laugh lines, bare feet, a long wandering staff; amused, fearless eyes, the bearing of a man at home everywhere")
CH['pupil1'] = ("A PUPIL of about twelve (the sheet shows pupils only from behind, so the FACE is described here): a round-cheeked child's face, brown skin like Hari's, clear unmarked forehead, a clean white cotton wrap, shaved head with a top-knot, a rigid proud posture, chin up, a child repeating what he was taught")
CH['pupils15'] = ("senior PUPILS of about fifteen: clean white cotton wraps, shaved heads with top-knots, set jaws")
CH['elder'] = ("an ELDER of the assembly, about sixty: white cotton wrap, white beard, shaved head with a top-knot, a stern tired face")
CH['teacher-old'] = ("VASUDATTA as an old man of about eighty: thin and bent, a white beard, a clean white cotton wrap, the same calm kind face now very tired")
CH['son'] = ("HARI's SON, about twenty-five: lean, strong forearms, a short beard, a plain undyed wrap, a wary, tired face that echoes Hari's")
CH['grandson'] = ("HARI's GRANDSON, about twenty: lean, a plain undyed wrap, hands held behind his back, eyes lowered")
CH['creditor'] = ("a well-fed CREDITOR, about fifty: a clean wrap, rounded shoulders, a calm patient face; one finger rests on a line of a palm-leaf")
KEYREF = dict(O.KEYREF)
KEYREF.update({'wanderer': 'wanderer', 'pupil1': 'teacher', 'pupils15': 'teacher', 'elder': 'teacher', 'teacher-old': 'teacher', 'son': 'hari', 'grandson': 'hari', 'creditor': 'bhima'})

TOWN2 = ("The town (identical in every picture): a small town on a low river bank in the plains: flat-roofed houses of plastered mud-brick, packed-earth lanes, a few palms, the river beyond the roofs. "
         "ONE lane: along the RIGHT side of the lane (looking down it from its mouth) runs a tall, plain, windowless plastered mud-brick wall around a teacher's courtyard. "
         "At the wall's foot stands ONE large old neem tree growing against the wall, its thick gnarled root rising out of the earth and its dark crown rising over the wall top. "
         "Directly beside the neem's root, on the GATE side of it, one brick is missing: a dark fist-sized hole at ground level with a thin crack running up and to the left; "
         "under the neem root, touching the hole, is a scraped hollow where a dog sleeps. About four paces further along the wall is the heavy wooden gate. "
         "On the LEFT side of the lane, directly opposite the hole, is a carpenter's house with an open-fronted workshop: a plank bench, stacks of planks, a clay brazier with a pot of red lac, a low doorstep. "
         "The wall, the neem, the hole and the gate keep exactly these places in every picture.")

COURT = ("Inside the teacher's courtyard (identical in every picture): a large bare packed-earth yard enclosed by the same tall plain plastered wall; rows of plain reed mats for pupils; "
         "a low earthen platform with a small fire altar; a few round wooden sticks (each about a foot and a half long) stacked beside the platform; the heavy wooden gate in one wall (call it the gate wall); the platform, altar and sticks stand against the FAR wall opposite it, facing it, and the mats lie between with the pupils' backs to the gate wall; "
         "the neem's dark crown hanging over the wall top; and low in the foot of the gate wall, about four paces to the LEFT of the gate as you face that wall, behind the pupils' backs, the single fist-sized hole, a dark opening with a pale spot of daylight in it.")

PUPS = ("Her litter: four small brown pups of about four weeks; the smallest has its LEFT ear folded over like a flap, the other three have both ears up; none has her pale paw.")
DOG = dict(O.DOG)
DOG['mother'] = ("In this picture Sakshi is a young MOTHER of about two years, lean and long-legged, with full teats from nursing; her marks are the same: LEFT ear folded, RIGHT ear up, pale cream LEFT front foot, kinked tail tip. " + PUPS)
DOG['mother-dead'] = ("In this picture Sakshi is a young MOTHER of about two years who has died peacefully: she lies curled on her RIGHT side so that her folded LEFT ear and pale cream LEFT front foot are on top and visible, "
                      "her body wet from the river and wrapped around her four living pups; eyes closed, mouth closed, no blood, no wounds, no flies; she looks asleep. Her marks are the same: LEFT ear folded, RIGHT ear up, pale cream LEFT front foot, kinked tail tip. " + PUPS)
DOG['pup'] = ("In this picture the dog is the smallest PUP of Sakshi's litter, about four weeks old, brown, with its LEFT ear folded over like a flap and its RIGHT ear up (the same folded-ear mark as Sakshi, copy it from the attached sheet); "
              "the other pups have both ears up.")
DOG['adult'] = "In this picture Sakshi's line continues in a healthy ADULT dog of the same look, with the same marks: LEFT ear folded, RIGHT ear up, pale cream LEFT front foot, kinked tail tip."

REF_DESC = dict(O.REF_DESC)
REF_DESC['town2'] = ("location sheet: copy the lane, the tall wall with the neem tree at its foot, the hole beside the neem's root, the gate, the carpenter's workshop opposite, and the teacher's courtyard inside; ignore its layout and viewpoint")
REF_DESC['wanderer'] = 'character sheet: copy the identity of the hair-blanket man; ignore its layout'
REF_DESC['ref-town2'] = REF_DESC['town2']
REF_DESC['ref-wanderer'] = REF_DESC['wanderer']
for k in ('hari', 'bhima', 'teacher'):
    REF_DESC['ref-' + k] = REF_DESC[k]
REF_DESC['ref-cart'] = REF_DESC['cart']
REF_DESC['ref-sakshi'] = REF_DESC['sakshi']

SHEETS = [
 ('town2', "Reference sheet: the lane with the neem and the hole, the courtyard inside, and the workshop", ['style-s1'],
  "Three views of the SAME place on a plain ground: (top) the lane seen from its mouth: the tall plain wall along the right with the large neem at its foot, the dark fist-sized hole beside the neem's root on the gate side, "
  "the heavy wooden gate four paces on, and the carpenter's open workshop on the left opposite the hole; (bottom left) the teacher's courtyard seen from the platform side looking back at the GATE WALL: in the near foreground the low platform with a small fire altar, "
  "a few round wooden sticks stacked beside it, beyond them bare packed earth and rows of reed mats, the heavy gate at the RIGHT of the far wall, the neem's crown over that wall, and low in it about four paces LEFT of the gate a fist-sized slit of daylight; (bottom right) the hole at the foot of the wall, close, with the neem's root and the scraped hollow beside it. No people, no animals.",
  [TOWN2, COURT], 'The place is in {n} of the 60 pictures; the fixed places of the neem, the hole and the gate depend on it. This replaces the old ref-town sheet, which had no neem.'),
 ('wanderer', "Reference sheet: the hair-blanket man", ['style-s1'],
  "One standing figure at the centre, front view, with a side view and a head-and-shoulders close-up above, on a plain ground; his long staff at his side.",
  [CH['wanderer']], 'The wanderer is in {n} pictures: the man at the river, the market and the town gate.'),
]

# n, cast keys, dog, emotion, camera, scene, planned words (context only)
PANELS = [
 (1, [], None, 'dread',
  "ECU, macro 100mm, eye level. Light: low dawn sun grazing from frame left. Blocking: a fat thick drop of molten deep-red lac hangs from the lip of a wooden ladle at frame top, about to fall onto the pale grain of a carpenter's door frame; wood grain in sharp focus, a blurred workshop behind. Quiet zone: the black lower right.",
  "A wooden ladle dripping molten deep-red lac onto a pale wooden door frame in a carpenter's workshop; the red is the only strong colour in the picture.", "तुम्हारे कानों पर आज कोई पहरा नहीं... यह लाख है। लकड़ी पर चढ़ा दो..."),
 (3, ['hari'], 'mother', 'wonder',
  "THE FIXED CAMERA: WS, eye level, 35mm, standing at the lane's mouth looking straight down it. Light: low dawn from frame left. Blocking: the tall wall right with the neem and the hole; the carpenter's workshop left, empty at this hour; Hari lies on his belly at the hole with his ear to it, one hand tapping beats in the dust; Sakshi lies in the hollow under the neem with her four pups tumbling over her. Quiet zone: the sky above the roofs.",
  "Dawn in the lane: a boy lies on his belly with his ear to a hole at the foot of a tall wall beside a neem tree; beside him a young dog with her four pups.", "हरि। बढ़ई भीमा का इकलौता बेटा, ग्यारह बरस का..."),
 (5, ['teacher'], None, 'wonder',
  "Insert CU through an opening, 85mm, eye level. Light: a shaft of pale light inside. Blocking: the view from outside through a fist-sized hole whose rough dark edge frames the picture on all sides; beyond it, a courtyard in morning light, rows of seated white-clad boys from behind, and far off the teacher's raised hand marking the rise of a note. Quiet zone: the black frame of the hole.",
  "Looking through a fist-sized hole in a mud-brick wall into a courtyard: rows of white-clad boys seated on mats, seen from behind, a teacher's raised hand far off; the hole's dark rough edge frames the whole picture.", "भीतर पंद्रह लड़के थे। बाहर एक।"),
 (6, ['radha'], None, 'calm',
  "WS, eye level, 35mm. Light: low gold dusk from frame right. Blocking: a small plain wooden back-door in the plain mud-brick wall; on the packed earth beside it a leaf-basket of leftover rice on leaf plates, a rolled worn reed mat, a pair of worn leather sandals; Radha, thin and quiet, bends to take the basket, her face half in shade. Quiet zone: the plain wall at left.",
  "At the small back door of a courtyard wall at dusk a poor woman bends to take what has been left out: a basket of leftover rice on leaf plates, a worn rolled mat, a pair of worn sandals.", "उस आँगन से जो कुछ इस पार आता, सब उनका था..."),
 (7, [], None, 'love',
  "Insert CU, eye level, 85mm. Light: warm window light from frame left. Blocking: a carpenter's big square calloused hands carving a round wooden stick about a foot and a half long with a chisel, pale curls falling; behind, out of focus on a shelf among chisels, the small mended clay toy cart (match the attached cart exactly); no faces. Quiet zone: the dark top right.",
  "A carpenter's hands carve a round wooden stick, pale curls falling; on the shelf behind, out of focus among chisels, a small mended clay toy cart.", "भीमा के हाथ उस आँगन में जा सकते थे। वेदी नापने की शम्या उसी की छेनी गढ़ती थी।"),
 (8, ['hari', 'pupil1'], None, 'dread',
  "MS, low camera at Hari's height, 35mm. Light: morning sun from frame left. Blocking: foreground, Hari lying on his belly at the foot of the wall beside the neem's root, his ear still to the hole, small; the courtyard gate beyond; a pupil of twelve in white steps out of the gate carrying a round wooden stick, stops dead and looks down at him. Quiet zone: the plain wall right.",
  "A white-clad boy of twelve steps out of a courtyard gate holding a round wooden stick and sees a poor boy lying with his ear to a hole at the foot of the wall, by a neem tree.", "(silence)"),
 (9, [], None, 'dread',
  "Signature shot: speed-ramp frozen frame, low camera, 24mm, slight Dutch tilt. Light: hard morning sun. Blocking: a round wooden stick about a foot and a half long spinning in mid-air high over the lane, a streak of motion blur, dust sparkling; far below at the wall's foot a small boy and a dog, tiny. Quiet zone: the bleached sky.",
  "A short round wooden stick frozen in mid-air, spinning high over a lane; far below at the foot of a wall, a tiny boy and a dog.", "(silence)"),
 (10, ['hari', 'pupil1'], None, 'dread',
  "CU two-shot, low camera at Hari's eye level, 50mm. Light: hard sun from behind the pupil. Blocking: the round stick stands quivering in the dust at Hari's knees; Hari on one elbow looks up with a stunned still face; above him the pupil of twelve points one stiff arm at him, face rigid with certainty. Quiet zone: the dark wall left.",
  "A round stick stuck upright in the dust at a poor boy's knees; he looks up from the ground; above him a white-clad boy of twelve points at him with a rigid arm.", "शम्या भर दूर रह। किताब कहती है, तू मसान है।"),
 (11, ['hari', 'pupil1'], 'mother', 'anger',
  "MS, dog height, 35mm. Light: hard sun from frame left. Blocking: Sakshi stands over the fallen stick at Hari's feet, hackles up, teeth bared at the white-clad pupil who is backing away in the background; Hari sits up behind her reaching for the stick; the neem root and hole beside them. Quiet zone: the plain wall upper right.",
  "A young dog stands bristling over a wooden stick, teeth bared at a white-clad boy backing away; behind her a poor boy sits up and reaches for the stick.", "लकड़ी पर बाप की छेनी के निशान थे।"),
 (12, ['hari'], 'mother', 'wonder',
  "EWS, golden hour, low camera, 24mm. Light: low gold sun across the water from frame right, rim light on the boy. Blocking: a river ghat of wide stone steps; far down on the lowest step a small boy stands with his arms at his sides, chin lifted, mouth open, reciting to the water; Sakshi sits a few steps above him from behind, her right ear turned to him; the river wide and shining. Quiet zone: the glowing sky, upper half.",
  "A boy stands alone on the lowest stone step of a river ghat at golden hour, his head back, reciting aloud to the water; a young dog sits on the steps behind him.", "उस दिन पहली बार वह लय दीवार से नहीं, उसके अपने सीने से उठी।"),
 (13, ['wanderer', 'hari'], None, 'wonder',
  "MS, eye level, 35mm. Light: low gold sun from frame right. Blocking: on the stone steps of the ghat the hair-blanket man sits laughing with his staff beside him, head thrown back; before him Hari stands with his hands behind his back, wary but caught by the laugh. Quiet zone: the river behind.",
  "On the river steps a weathered man in a dark hair-blanket sits laughing, his staff beside him; a boy stands in front of him with his hands behind his back.", "किसका है यह? / उनका। ..."),
 (14, ['wanderer', 'hari'], 'mother', 'wonder',
  "CU two-shot, low camera at the water's edge, 50mm. Light: low gold sun, rim light on both faces. Blocking: the man's big weathered hand presses the boy's small hand flat into wet river mud; their two faces above it close and intent; Sakshi lies between them in the lower foreground, only her back, her right ear and her pale paw visible. Quiet zone: the dark water lower left.",
  "A weathered man presses a boy's small hand flat into wet river mud, their faces close and intent; a young dog lies between them.", "यह मिट्टी, यह पानी, यह धूप, यह साँस..."),
 (15, ['wanderer', 'hari'], 'mother', 'love',
  "EWS frieze, eye level, 35mm. Light: gold fading to grey across the picture left to right. Blocking: ONE wide picture that reads as five dusks from left to right on the same ghat steps: the man and the boy talking, the man laughing, the boy miming a verse with one arm raised, the man drawing in the mud with his staff, the two sitting silent; Sakshi in each. Quiet zone: the sky, upper third.",
  "A frieze of five evenings on the same river steps, left to right: a man and a boy talking, laughing, the boy reciting with a raised arm, the man drawing in the mud, then both sitting silent; a young dog in each.", "हर साँझ घाट पर हरि पद लाता... यज्ञ में कटा बकरा..."),
 (16, ['wanderer'], None, 'thrill',
  "EWS, high eye level, 24mm. Light: hard late-morning sun with deep awning shadows. Blocking: a crowded market day in the town square, baskets, cloth awnings, many people in plain wraps; at the centre a worn stone step where the hair-blanket man stands speaking with one open hand; the crowd turned toward him. Quiet zone: the awning shadows upper left.",
  "A crowded market square on market day, baskets and cloth awnings; at its centre a man in a dark hair-blanket stands on a stone step speaking with one open hand, the crowd turned toward him.", "हाट का दिन था... ये रस्में किसी की रोज़ी-रोटी हैं, भाइयो।"),
 (17, ['pupils15', 'wanderer'], None, 'dread',
  "MS, low camera, 35mm. Light: hard sun. Blocking: three senior pupils of fifteen in white wraps push through the market crowd, set faces, the crowd parting around them like water; behind them, small, the hair-blanket man still speaking. Quiet zone: the awning shadow upper right.",
  "Three white-clad youths of fifteen push through a market crowd with set faces; behind them a man in a dark hair-blanket is still speaking.", "आँगन के शिष्य जवाब देने आए।"),
 (18, ['pupils15', 'wanderer'], None, 'thrill',
  "MS two-shot, eye level, 50mm. Light: hard sun. Blocking: a white-clad pupil of fifteen points one stiff finger at the hair-blanket man; the man answers with an open amused hand, his head back, laughing; a ring of crowd behind them out of focus. Quiet zone: the crowd's dark mass at left.",
  "In a market square a white-clad youth points a stiff finger at a man in a dark hair-blanket, who answers with an open, amused hand; a ring of crowd behind.", "जिसे एक पद बोलना न आए, वही हँसता है। / बोलना? तोता भी बोलता है।"),
 (19, ['wanderer', 'hari'], 'mother', 'dread',
  "Signature shot: OVERHEAD, straight down, 24mm. Light: hard noon sun. Blocking: the crowd seen from above as a ring of dark heads around a bare circle of dust; in the circle the hair-blanket man alone; at the ring's edge a small boy in an undyed wrap with a dog tugging the hem of his wrap, pulling him back. Quiet zone: the bare circle.",
  "A market crowd seen straight down from above: a ring of dark heads around a bare circle of dust with one man in it; at the ring's edge a small boy and a dog tugging at his wrap.", "(silence)"),
 (20, ['hari', 'wanderer'], 'mother', 'pride',
  "Splash, low camera at Hari's feet, 24mm. Light: one shaft of hard sun falling on the boy. Blocking: Hari steps into the bare circle, chest out, mouth open mid-recitation, both hands open; around him the crowd's faces as dark masses all turned to him; behind him the hair-blanket man smiling; Sakshi at the ring's edge. Quiet zone: the dark crowd mass left.",
  "A carpenter's son steps into a bare circle of dust before a market crowd, chest out, reciting, hands open, a shaft of sun on him; the crowd's faces all turned to him; behind him a man in a hair-blanket smiling.", "‘जो अकेला खाता है...’ एक बढ़ई के बेटे ने ऋचा बोली।"),
 (21, ['pupils15', 'bhima', 'wanderer'], None, 'dread',
  "Triptych inside one painting, three tall faces side by side with dark dividers, ECU, 85mm. Light: hard sun. Blocking: left, a pupil of fifteen's shocked face; centre, Bhima at the market's edge with a wooden door frame on his shoulder, frozen, his mouth slightly open; right, the hair-blanket man's smile fading. Quiet zone: the dark dividers.",
  "Three faces side by side: a white-clad youth shocked, a carpenter at the market's edge with a door frame on his shoulder, frozen, and a man in a hair-blanket whose smile is fading.", "(silence)"),
 (23, ['wanderer', 'pupils15'], 'mother', 'thrill',
  "Signature shot: low angle, Dutch tilt, 24mm. Light: hard sun, dust haze. Blocking: foreground a wall of open shouting mouths and raised arms as dark masses; in the middle ground the hair-blanket man small and still, his mouth open and silent; in the dusty back a dog barking, unheard. Quiet zone: the dust haze upper right.",
  "A crowd of open shouting mouths and raised arms in a market, a low tilted shot; in the middle a man in a dark hair-blanket small and still, his mouth open, unheard; far back a dog barking.", "हुं! / उन्होंने उससे बहस नहीं की। उसे डुबो दिया।"),
 (24, ['wanderer', 'hari'], None, 'grief',
  "WS, eye level, 35mm. Light: late afternoon gold from frame left. Blocking: the town's wooden gate at frame centre; a line of dark silhouettes (no blows shown) has just pushed the hair-blanket man out through it; he stands on the road with his staff, turning to look back; at the lower right edge Hari stands small, watching. Quiet zone: the road lower left.",
  "At a town's wooden gate a man in a dark hair-blanket stands on the road outside with his staff, turning to look back; at the edge of the frame a small boy watches.", "जी ले, लड़के। पहले जी ले।"),
 (25, ['bhima', 'hari', 'elder'], 'mother', 'dread',
  "THE FIXED CAMERA: WS, eye level, 35mm, down the lane. Light: low dusk, long shadows. Blocking: the wall right with the neem and the hole; Bhima drags Hari by the wrist down the lane toward the workshop on the left; two men in white wait at the workshop's doorway; Sakshi follows a few steps behind, ears back. Quiet zone: the sky.",
  "Dusk in the lane: a carpenter drags his boy by the wrist toward the workshop; two white-clad men wait in its doorway; a young dog follows behind.", "सुना। बोला। अब देखना है, याद रखा कि नहीं..."),
 (27, ['radha', 'hari'], None, 'grief',
  "CU two-shot, eye level, 85mm. Light: the brazier's red-gold glow from frame left. Blocking: Radha holds Hari against her body too hard, her face over his head, eyes wide with fear, one wet cheek lit by the glow; Hari's face is pressed into her shoulder, his eyes open. Quiet zone: the black upper right.",
  "Night by a glowing brazier: a mother holds her son against her too hard, her face over his head, eyes wide with fear.", "मैंने कहा था न। जो उनका है, वह उनका है। लिखा है।"),
 (29, ['teacher', 'bhima'], 'mother', 'dread',
  "WS, eye level, 35mm. Light: one small oil lamp. Blocking: night at the workshop's doorway; the tall teacher stands alone with a small oil lamp, his hands empty; behind him the dark lane; at the lower edge Sakshi stands with her hackles up between him and the threshold; Bhima's silhouette within. Quiet zone: the dark lane behind.",
  "Night at a workshop door: a tall white-clad man alone with a small oil lamp and empty hands; a dog stands bristling between him and the threshold; a carpenter's silhouette inside.", "(silence)"),
 (32, ['teacher', 'hari'], None, 'grief',
  "CU, eye level, 85mm. Light: the brazier's red glow low from frame right. Blocking: the tall teacher crouches to the boy's height, a kind hand held out but not touching; Hari's face unyielding; behind them the pot of lac glowing. Quiet zone: the black upper left.",
  "In a workshop at night a tall white-clad man crouches to a boy's height and holds out a kind hand without touching him; the boy's face is hard; a pot of red lac glows behind them.", "कल तुम्हें कुछ नहीं आता। ..."),
 (33, ['hari', 'teacher'], None, 'wonder',
  "CU, low camera, 85mm. Light: the lamp from frame left. Blocking: Hari seated on the workshop doorstep, his open palm full of dust, letting it fall slowly through his fingers; the teacher's lower robe and hand blurred at the right edge. Quiet zone: the black upper right.",
  "A boy on a doorstep letting a palmful of dust fall slowly through his fingers; at the edge of frame the hem and hand of a white-clad man.", "हम दीवार के इस तरफ़ क्यों हैं? ..."),
 (34, [], None, 'dread',
  "Insert CU, eye level, 100mm. Light: the brazier's glow low from frame right. Blocking: a carpenter's thick calloused fingers close a child's small hand around a small cooled lump of dark red lac; the child's fingers curl over it; the red a deep brown-red. Quiet zone: the black upper left.",
  "A carpenter's thick fingers close a child's small hand around a small cold lump of dark red lac.", "जब आए, इसे भींच लेना।"),
 (35, ['hari'], 'mother', 'love',
  "CU, dog height, 85mm. Light: cold moonlight from frame left. Blocking: in the hollow under the neem root, Hari lies on his side with his lips at Sakshi's RIGHT ear, whispering; she lies facing him, eyes half-closed; the smallest pup, its LEFT ear folded, sleeps on his bare foot; the wall behind. Quiet zone: the black upper right.",
  "Night under a neem tree: a boy lies whispering into a young dog's ear while she lies facing him; the smallest pup sleeps on his foot.", "तू रख ले।"),
 (36, ['hari'], 'mother', 'grief',
  "EWS silence, 24mm, eye level. Light: full moon from frame left. Blocking: the moonlit lane, the tall wall, the neem black against the sky, the hole a black dot at its foot; in the hollow a boy and a dog curled together, tiny; nothing else living. Quiet zone: the whole sky.",
  "A moonlit lane: a tall wall, a neem tree black against the sky, and in its hollow at the wall's foot a boy and a dog curled together, tiny.", "(silence)"),
 (37, ['hari'], None, 'dread',
  "WS, eye level, 35mm, INSIDE the courtyard. Light: cold white dawn from above. Blocking: Hari alone, small, steps through the heavy gate into a large bare courtyard: rows of white reed mats, a low platform with a small fire altar, round wooden sticks stacked beside it; in the wall low on the left a fist-sized slit of daylight; the neem's crown over the wall top. Quiet zone: the bare yard.",
  "A poor boy, small, steps through a heavy gate into a large bare courtyard at dawn: rows of white mats, a low platform with a small fire altar, a few round sticks stacked beside it, and low in the far wall a small slit of daylight.", "जिस आँगन को वह सिर्फ़ आवाज़ से जानता था..."),
 (38, ['hari', 'elder'], None, 'dread',
  "Signature shot: GOD'S-EYE, straight down, 24mm. Light: cold white dawn, the altar's small glow. Blocking: rows of seated white-clad elders and pupils as pale shapes in neat lines on mats; in the centre aisle one small dark figure standing. Quiet zone: the geometry of the rows.",
  "A courtyard seen straight down: neat rows of seated white-clad men and boys on mats, pale shapes; in the centre aisle one small dark standing figure.", "सब बैठे थे। वह खड़ा रहा।"),
 (39, ['bhima', 'radha'], None, 'grief',
  "MS, eye level, 50mm. Light: pale morning from behind them. Blocking: Bhima held at the gate's threshold by two men's arms, not violently, his face straining toward the yard; behind him Radha with both hands at her mouth; the courtyard dark beyond. Quiet zone: the dark courtyard.",
  "A carpenter held back at a gate's threshold by two men's arms, his face straining toward the dark yard; behind him his wife with both hands at her mouth.", "(silence)"),
 (40, ['teacher', 'hari'], None, 'dread',
  "MS, low camera, 50mm. Light: the altar fire from below. Blocking: the teacher seated before the altar beginning to chant, eyes closed, one hand raised; in the foreground below, the boy's fist white-knuckled round a small dark red lump. Quiet zone: the dark yard right.",
  "A white-clad teacher seated before a small fire altar chants with his eyes closed and a hand raised; in the foreground a boy's white-knuckled fist closed round a small dark red lump.", "‘जो अकेला खाता है...’ (वासुदत्त)"),
 (41, ['teacher'], None, 'dread',
  "ECU, speed-ramp, macro 100mm. Light: the altar fire from below. Blocking: the teacher's mouth and chin only, mid-chant, a bead of sweat at the lip; nothing else. Quiet zone: the black frame.",
  "Extreme close-up of a teacher's mouth and chin lit from below by a fire, mid-chant, a bead of sweat at the lip.", "(silence)"),
 (42, ['hari'], None, 'dread',
  "ECU, eye level, 100mm. Light: cold white dawn from frame left. Blocking: Hari's lips parting and his jaw trembling as a note rises in his throat; his white fist at the edge of the frame; eyes wide. Quiet zone: the black right.",
  "Extreme close-up of a boy's lips parting and his jaw trembling, his fist white at the frame's edge.", "जो सीखा जा चुका, वह इजाज़त नहीं माँगता।"),
 (43, [], 'mother', 'anger',
  "Signature shot: splash, 24mm, from INSIDE the courtyard, low camera. Light: white daylight blazing through the hole. Blocking: the low fist-sized hole in the wall blazing with daylight, and in it the dark silhouette of a dog's head thrown back howling; in the foreground rows of white-clad men's heads, silhouettes, all turned to it. Quiet zone: the dark wall above the hole.",
  "From inside a courtyard, a low fist-sized hole in a wall blazing with daylight, and in it the silhouette of a dog's head thrown back, howling; rows of seated men's heads turned toward it in silhouette.", "और दीवार के पाँव से एक हूक उठी।"),
 (44, ['teacher', 'hari'], None, 'grief',
  "MS, low camera, 35mm. Light: cold dawn. Blocking: the teacher rises and stands over Hari, his eyes on the boy's face, one hand half out; Hari's lips together, fist white; the elders blurred behind. Quiet zone: the dark upper left.",
  "A white-clad teacher stands over a boy, his eyes on the boy's face, one hand half raised; the boy's lips together, his fist white; elders blurred behind.", "लड़का चुप था। इसे कुछ नहीं आता... होंठ सिर्फ़ उन्होंने देखे थे।"),
 (45, ['teacher', 'hari'], None, 'grief',
  "CU two-shot, eye level, 85mm. Light: hard side-light from frame left. Blocking: the teacher's face and the boy's face close, eyes locked; the teacher's eyes wet, the boy's steady. Quiet zone: the black right.",
  "Two faces close, a teacher's and a boy's, eyes locked; the man's eyes wet, the boy's steady.", "(silence)"),
 (46, ['elder', 'hari', 'teacher'], None, 'dread',
  "MS, eye level, 35mm. Light: cold dawn. Blocking: the eldest elder rises with one hand lifted toward the gate; the teacher looks at the floor; Hari small at the centre; the rows blurred behind. Quiet zone: the dark yard.",
  "An old white-bearded elder rises with one hand lifted toward the gate; a teacher looks at the floor; a small boy stands at the centre.", "लड़का घर जाए... जिस कुतिया ने पाठ तोड़ा, उसे नदी के पार।"),
 (47, ['bhima', 'hari'], 'mother', 'grief',
  "THE FIXED CAMERA: WS, low camera, 35mm, down the lane. Light: hard noon. Blocking: men in white with raised sticks (no stick touches her) drive Sakshi down the lane toward the river; she runs low, looking back at the neem; a pup mewing under the neem root; at the workshop Bhima holds Hari from behind. Quiet zone: the sky.",
  "A lane at noon: men in white with raised sticks drive a young dog down it toward the river; she runs low, looking back at a neem tree where a pup waits; at a workshop a carpenter holds his son from behind.", "(silence)"),
 (48, [], 'mother', 'grief',
  "EWS, high camera, 24mm. Light: full moon, a moon path on the water. Blocking: a wide dark river with a moon path; a small dark dog's head swimming strongly back toward the town bank; the town's far wall small and dark. Quiet zone: the black sky.",
  "A wide dark river under a full moon; a small dog's head swimming strongly back toward the town bank.", "रात को नदी ठंडी थी। किसी ने उसे लौटते नहीं देखा।"),
 (49, [], 'mother-dead', 'grief',
  "MS, dog height, static, 35mm. Light: cold dawn mist. Blocking: Sakshi lies dead, curled around her four living pups in the hollow under the neem root; her fur wet; the pups tucked against her belly, one with a folded left ear; the wall and the dark hole behind. Quiet zone: the mist above.",
  "Dawn mist under a neem tree: a young dog lies dead, curled around four living pups in the hollow beside a hole in a wall; no wounds.", "भोर में वह नीम की जड़ में मिली, पिल्लों के चारों ओर लिपटी हुई। पिल्ले गरम थे।"),
 (50, ['bhima', 'hari'], 'pup', 'grief',
  "THE FIXED CAMERA: WS, eye level, 35mm, down the lane. Light: flat grey morning. Blocking: at the wall's foot Bhima kneels pouring molten red lac from a ladle around a brick into the dark hole; Hari stands at a fresh grave under the neem planting a round stick upright, the folded-ear pup in the crook of his arm; two lane children carry the other pups away. Quiet zone: the grey sky.",
  "A carpenter kneels at a wall pouring molten red lac into a dark hole at its foot; his son plants a round stick upright on a fresh grave under a neem, a pup in his arm; two children carry other pups away.", "(silence)"),
 (51, ['hari-man'], 'adult', 'grief',
  "THE FIXED CAMERA: WS, eye level, 35mm, down the lane, about twenty-five years later. Light: warm afternoon. Blocking: the same lane: Hari at about thirty-five at the workshop brazier with his back to us; under the neem (now larger) the round stick stands upright on the grave and a grown dog with a folded left ear lies by it; beside the neem's root a glossy lac-red brick is set in the wall where the hole was. Quiet zone: the sky.",
  "The same lane, years later: a bearded carpenter at his brazier with his back to us; under the neem a round stick stands upright on a grave and a grown dog lies by it; beside the root a glossy red brick is set in the wall.", "उस दिन के बाद हरि ने कोई पद नहीं बोला। विद्या न रही, तो मति गई।"),
 (52, ['teacher-old'], None, 'grief',
  "MS, eye level, 50mm, INSIDE the courtyard. Light: last dusk light. Blocking: old Vasudatta, thin and bent, alone in the empty courtyard, touches with his fingertips a glossy dark-red brick low in the wall; the platform and altar behind him cold. Quiet zone: the dark yard.",
  "An old, thin, bent white-bearded man alone in an empty courtyard at dusk, touching a glossy dark-red brick low in the wall with his fingertips.", "(silence)"),
 (53, ['son'], 'adult', 'grief',
  "THE FIXED CAMERA: the same lane frame, about twenty years later again (Hari is about fifty-five). Light: warm afternoon. Blocking: Hari's son, about twenty-five, sits on the workshop threshold turning a palm-leaf upside down in his hands, unable to read it; the same wall, neem, stick and red brick; the dog by the stick. Quiet zone: the sky.",
  "The same lane, a generation later: a young carpenter sits on his threshold turning a palm-leaf in his hands, unable to read it; under the neem a stick and a red brick in the wall.", "मति न रही, तो नीति गई। नीति न रही, तो गति गई।"),
 (54, ['grandson', 'creditor'], 'adult', 'grief',
  "THE FIXED CAMERA: the same lane frame, about fifteen years later (Hari is about seventy; the same year as the panel of old Hari and his granddaughter). Light: harsh afternoon. Blocking: the grandson stands with his hands behind his back and his eyes lowered before a well-fed creditor whose finger rests on a line of a palm-leaf; the same wall, neem, upright stick and red brick behind. Quiet zone: the sky.",
  "The same lane, a generation later: a young man stands with his eyes lowered before a well-fed creditor whose finger rests on one line of a palm-leaf; behind them a stick under a neem and a red brick.", "गति न रही, तो धन गया। धन न रहा, तो शूद्र टूट गए।"),
 (55, [], 'adult', 'grief',
  "THE FIXED CAMERA: the same lane frame, dusk of that same year. Light: grey dusk. Blocking: no people; the workshop on the left smaller and patched; the wall, the neem, the upright stick, the glossy red brick; a dog with a folded left ear asleep by the stick. Quiet zone: the sky.",
  "The same lane, long after, with no people: a smaller patched workshop, a neem tree, an upright stick, a glossy red brick in the wall, a dog asleep by the stick.", "इतने अनर्थ अकेली अविद्या ने किए। फुले ने यही लिखा था।"),
 (56, ['hari-old', 'girl'], 'adult', 'love',
  "MS, low camera at the child's height, 35mm. Light: gold dusk. Blocking: old Hari sits on his doorstep; his seven-year-old granddaughter stands looking across at the wall; the wall right with the neem, the upright stick and the red brick; the dog by the stick. Quiet zone: the wall's dark mass right.",
  "Dusk: an old man sits on a doorstep while his seven-year-old granddaughter stands looking across the lane at a tall wall with a neem tree, an upright stick and a red brick; a dog lies by the stick.", "बाबा, उधर क्यों नहीं जाते? लिखा है क्या? / पूछ, किसने लिखा।"),
 (58, [], None, 'grief',
  "ECU silence, 100mm, eye level. Light: late side light. Blocking: a glossy dark-red brick set in a plastered mud-brick wall, grass blades at its foot, the neem's root at the frame's edge. Quiet zone: the plaster.",
  "A glossy dark-red brick set in a plastered mud-brick wall, grass blades at its foot, a neem root at the frame's edge.", "(silence)"),
 (59, [], 'adult', 'love',
  "THE FIXED CAMERA: WS, eye level, 35mm, down the lane. Light: blue dusk with the first star. Blocking: the same lane empty of people: the wall, the neem, the small red brick, the upright stick; a dog lying beside the stick; a faint lamp glow in the workshop. Quiet zone: the sky.",
  "The same lane at blue dusk, empty of people: a wall, a neem, a small red brick, an upright stick with a dog lying beside it, a faint lamp in the workshop.", "लाख किसी के कान में डाली गई, इसका कोई लेखा नहीं मिलता... पूछना: किसने लिखा।"),
]
NEWN = [p[0] for p in PANELS]
# kept from the v2 pictures: new panel -> old panel (renamed on disk by this script's follow-up step)
KEEP = {2: 'p02', 4: 'p01', 22: 'p12', 26: 'p25', 28: 'p29', 30: 'p18', 31: 'p20', 57: 'p42', 60: 'p46'}


def pid(n):
    return f's1e03-p{n:02d}'


def act_of(n):
    return 1 if n <= 14 else 2 if n <= 25 else 3 if n <= 36 else 4 if n <= 49 else 5


ACTS = {1: 'Remnants', 2: 'The square', 3: 'The night of lac', 4: 'The test', 5: 'What one theft cost'}


def attach_text(att):
    if not att:
        return '', 'nothing'
    lines = ['Attach these images to the chat, in this order:']
    for i, a in enumerate(att, 1):
        lines.append(f'Image {i}: {a}.png, {REF_DESC.get(a, "reference")}.')
    return '\n'.join(lines) + '\n\n', ', '.join(a + '.png' for a in att)


# panels whose picture shows the lane, the wall, the neem or the courtyard: they attach ref-town2
PLACE = {3, 5, 6, 8, 10, 11, 25, 29, 35, 36, 37, 38, 39, 40, 43, 44, 46, 47, 49, 50, 51, 52, 53, 54, 55, 56, 59}


def build_panel(p):
    n, cast_keys, dog, emo, cam, scene, words = p
    att = ['style-s1']
    if dog:
        att.append('ref-sakshi')
    if n == 7:
        att.append('ref-cart')
    if n in PLACE:
        att.append('ref-town2')
    att += ['ref-' + r for r in dict.fromkeys(KEYREF[k] for k in cast_keys if k in KEYREF)]
    att = list(dict.fromkeys(att))
    if len(att) > 4:          # ChatGPT takes 4: drop the style plate first, then the last character sheets
        att.remove('style-s1')
    att = att[:4]
    head, att_txt = attach_text(att)
    cast = [CH[k] for k in cast_keys]
    parts = [L.CORE, L.MANNER['s1'], L.CANVAS, 'Camera: ' + cam, 'Scene: ' + scene]
    if cast:
        parts.append('Who is in it (match the attached sheets): ' + '; '.join(cast) + '.')
    parts.append(O.CLOTH)
    if dog:
        parts += [L.SAKSHI, DOG[dog]]
        negs = O.NEG + L.NEG_DOG + O.NEGX + '.'
    else:
        negs = O.NEG + O.NEGX + '.'
    parts.append(negs)
    return att, att_txt, head + '\n\n'.join(parts)


def build_prompts():
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob('s1e03-p*.md'):
        f.unlink()
    items = []
    counts = {}
    for p in PANELS:
        for a in build_panel(p)[0]:
            counts[a] = counts.get(a, 0) + 1
    for sid, title, att0, spec, descs, why in SHEETS:
        why = why.format(n=counts.get('ref-' + sid, 0) + 0)
        head, att_txt = attach_text(list(att0))
        parts = [L.CORE, L.MANNER['s1'], O.SHEET_CANVAS, 'Reference sheet: ' + spec,
                 'The subjects: ' + ' '.join(d + '.' for d in descs) + ' Fictional people, painted as real faces, never idealised.' if sid != 'town2' else 'The place: ' + descs[0] + ' ' + descs[1],
                 O.CLOTH if sid != 'town2' else '',
                 O.NEG + ', any dog or animal, scenery, props other than described, gold, weapons, modern objects.' if sid != 'town2' else O.NEG + ', people, any dog or animal, temples, palaces, towers, weapons, modern objects.']
        body = head + '\n\n'.join(x for x in parts if x)
        name = 'ref-' + sid
        (OUT / f'{name}.md').write_text(f'# {title}\n\nSave as `{name}.png` (rename exactly; later prompts attach it).\n\n'
                                        f'New ChatGPT chat, outside any Project. Attach the images below, then copy the whole block (copy button) and paste it.\n\n'
                                        f'**Attach:** {att_txt}\n\n**Why this image:** {why}\n\n## Prompt\n```text\n{body}\n```\n')
        items.append((name, att0 and [a for a in att0], title))
    for p in PANELS:
        n = p[0]
        att, att_txt, body = build_panel(p)
        name = pid(n)
        (OUT / f'{name}.md').write_text(f"# Ep 3 v4, panel {n:02d}: {ACTS[act_of(n)]} ({p[3]})\n\nSave as `{name}.png` (keep ChatGPT's file name; the ingest script renames by generation time).\n\n"
                                        f'New ChatGPT chat, outside any Project. Attach the images below, then copy the whole block (copy button) and paste it.\n\n'
                                        f'**Attach:** {att_txt}\n\n**Planned words (context, not part of the prompt):** {p[6]}\n\n## Prompt\n```text\n{body}\n```\n')
        items.append((name, att, f'Ep 3 v4, panel {n:02d} ({ACTS[act_of(n)]}, {p[3]})'))
    order = plan(items, EXISTING)
    order = [d for d in order if d['role'] == 'ref'] + sorted((d for d in order if d['role'] == 'leaf'), key=lambda d: d['id'])
    write_manifest(OUT / 'manifest.json', 'art-inbox/s1e03', order, EXISTING)
    return order


# ---------------------------------------------------------------- text side
INV = 'यह दृश्य और इसके संवाद हमारी रचना हैं।'
GA = 'https://sacred-texts.com/hin/sbe02/sbe0276.htm'


def S(id_, loc, url=None):
    d = {'id': id_, 'loc': loc}
    if url:
        d['url'] = url
    return d


GAU4 = S('gautama-buhler1879', 'अध्याय 12, सूत्र 4–6, पृ. 236 (ऑक्सफ़र्ड 1879, पहला संस्करण; sacred-texts.com के संस्करण में पृ. 239)', GA)
GAU7 = S('gautama-buhler1879', 'अध्याय 12, सूत्र 7: ‘If he assumes a position equal (to that of twice-born men) in sitting… he shall undergo (corporal) punishment’, पृ. 236 (ऑक्सफ़र्ड 1879; sacred-texts.com में पृ. 239)', GA)
GAU10 = S('gautama-buhler1879', 'अध्याय 10, सूत्र 56–61: ‘serve the higher (castes)… cast-off shoes, umbrellas, garments, and mats… eat the remnants of their food’, पृ. 230 (ऑक्सफ़र्ड 1879)', 'https://sacred-texts.com/book/the-sacred-laws-of-the-aryas/chapter-x')
GAU11 = S('gautama-buhler1879', 'अध्याय 11, सूत्र 29–30: ‘by virtue of a remnant of their (merit) they are born again in excellent countries, castes, and families’, पृ. 235 (ऑक्सफ़र्ड 1879)', 'https://sacred-texts.com/book/the-sacred-laws-of-the-aryas/chapter-xi')
GAU16 = S('gautama-buhler1879', 'अध्याय 16, सूत्र 8: ‘Nor if the barking of many dogs and jackals, or the braying of many donkeys (is heard)’ (वेद-पाठ नहीं होगा), पृ. 257 (ऑक्सफ़र्ड 1879)', 'https://sacred-texts.com/book/the-sacred-laws-of-the-aryas/chapter-xvi')
APA6 = S('apastamba-buhler1879', 'I, 3, 9, 6–9: वेद-पाठ श्मशान के पास ‘within the throw of a Śamya’ वर्जित; ‘A Śūdra and an outcast are (included by the term) burial-ground’; पृ. 34; सूत्र 6 की पाद-टिप्पणी में शम्या: ‘a round stick, about a foot and a half in length, which is used for the preparation of the Vedi’')
APA17 = S('apastamba-buhler1879', 'I, 3, 10, 17: कुत्तों का भौंकना वेद-पाठ रोकने का कारण, पृ. 38')
OLI = S('olivelle2005', 'भूमिका, पृ. 21, पाद-टिप्पणी 32: ओलिवेल पहले गौतम को तीसरी सदी ई.पू. के मध्य के आसपास रखते थे, अब ‘somewhat later’')
SHA = S('sharma1958', 'पृ. 144: लोकायत दर्शन ‘perhaps pre-Buddhistic, and definitely pre-Mauryan’, प्रारंभिक बौद्ध ग्रंथों में उल्लिखित')
DN2 = S('dn2-sujato', 'दीघ निकाय 2 (सामञ्ञफल सुत्त), §23: अजित केसकम्बल का मत: मनुष्य चार महाभूतों से बना है और उनमें लौट जाता है; ‘Both the foolish and the astute are annihilated’', 'https://suttacentral.net/dn2/en/sujato#23.2')
COW3 = S('cowell1882', 'अध्याय I (चार्वाक दर्शन), पृ. 2–3: लोकायत; ‘perception is the only source of knowledge’', 'https://gutenberg.org/files/34125/34125-h/34125-h.htm')
COW10 = S('cowell1882', 'अध्याय I, पृ. 10: बृहस्पति के नाम से: ‘If a beast slain in the Jyotishtoma rite will itself go to heaven, Why then does not the sacrificer forthwith offer his own father?’; ‘Hence it is only as a means of livelihood that Brahmans have established here all these ceremonies’; ‘While life remains let a man live happily’', 'https://gutenberg.org/files/34125/34125-h/34125-h.htm')
COW10B = S('cowell1882', 'अध्याय I, पृ. 10: ‘The three authors of the Vedas were buffoons, knaves, and demons’ (बृहस्पति के नाम से, विरोधी की ओर से उद्धृत)', 'https://gutenberg.org/files/34125/34125-h/34125-h.htm')
MBH = S('mbh-ganguli-santi', 'शांतिपर्व (राजधर्मानुशासन), अध्याय/खंड XXXIX, पृ. 82: ब्राह्मण ‘uttered the sound Hun’ और राक्षस चार्वाक को ‘slew him there (with that very sound)’ (गंगुली); संस्कृत पाठ 12.39.22–36', 'https://sacred-texts.com/book/the-mahabharata-book-12-santi-parva/section-xxxix')
RV = S('rigveda-jb2014', 'खंड 3, पृ. 1586–87 (X.117, उनकी संख्या 943), छंद 6: ‘Who eats alone has only evil’', 'https://archive.org/details/the-rigveda-1')
B7 = S('baws7', 'The Shudras: Brahmanic Status of the Shudras, पृ. 63: ‘Can anything be more barbarous than preventing a man to grow out of his disability?’; पृ. 49: गौतम का उद्धरण')
B3 = S('baws3', 'Philosophy of Hinduism, पृ. 43: ‘reading and writing has become the right of the high class few and illeteracy has become the destiny of the low class many’')
PH = S('phule-patil1991', 'Introduction to ‘The Cultivator’s Whip-Cord’ (6 अप्रैल 1883), पृ. 94: ‘For want of education, intellect was lost; for want of intellect, morality was lost; for want of morality, dynamism was lost; for want of dynamism, wealth was lost; for want of wealth the Shudras were degraded’', 'https://archive.org/details/PARI.collected-works-of-mahatma-jotirao-phule/page/93')

TEXT = {
 1: [(N, '', 'तुम्हारे कानों पर आज कोई पहरा नहीं। जो चाहो सुनो, जिससे चाहो सीखो।'), (N, '', 'यह लाख है। लकड़ी पर चढ़ा दो, तो बारिश भीतर नहीं जाती।')],
 2: [(N, '', 'उन दिनों वेद लिखे नहीं जाते थे। गुरु बोलता, चेले रटते, कान से कान।'), (N, '', 'नदी किनारे के उस क़स्बे में सबसे पहले गुरु का आँगन जागता था।')],
 3: [(N, '', 'हरि। बढ़ई भीमा का इकलौता बेटा, ग्यारह बरस का।'), (N, '', 'दीवार के उस पार रोज़ भोर में एक ही पद दोहराया जाता था। इस पार, नीम की जड़ में, उसे रोज़ कोई सुनता था।')],
 4: [(N, '', 'वह सिर्फ़ सुनता नहीं था, गिनता था। उसे पहले से पता होता, आवाज़ कहाँ चढ़ेगी और कहाँ उतरेगी।')],
 5: [(N, '', 'भीतर पंद्रह लड़के थे। बाहर एक।')],
 6: [(N, '', 'उस आँगन से जो कुछ इस पार आता, सब उनका था: फटी चटाइयाँ, घिसी चप्पलें, पत्तलों पर बचा भात।'), (N, '', 'और दीवार के एक छेद से, बची हुई आवाज़।')],
 7: [(N, '', 'भीमा के हाथ उस आँगन में जा सकते थे। वेदी नापने की शम्या उसी की छेनी गढ़ती थी।')],
 8: [], 9: [],
 10: [(P, 'शिष्य', 'शम्या भर दूर रह। किताब कहती है, तू मसान है।')],
 11: [(N, '', 'लकड़ी पर बाप की छेनी के निशान थे।')],
 12: [(N, '', 'उस दिन पहली बार वह लय दीवार से नहीं, उसके अपने सीने से उठी।')],
 13: [(P, 'कम्बल वाला', 'किसका है यह?'), (P, 'हरि', 'उनका।'), (P, 'कम्बल वाला', 'जिसके कान में पड़ गया, उसका। मतलब क्या है इसका?'), (P, 'हरि', 'पता नहीं। बस आवाज़ है।'), (P, 'कम्बल वाला', 'तो छिलका तेरे पास है, गिरी उनके पास।')],
 14: [(P, 'कम्बल वाला', 'यह मिट्टी, यह पानी, यह धूप, यह साँस। बस इतना है आदमी: पंडित भी, तू भी। मरेगा तो सब यहीं लौटेगा, समझदार का भी, मूरख का भी।'),
      (P, 'कम्बल वाला', 'जो तेरी आँख देखे, तेरा कान सुने, वही ज्ञान। बाक़ी सब किसी का कहा।'),
      (P, 'कम्बल वाला', 'और जब कोई कहे “लिखा है”, तो पूछना: किसने लिखा?'),
      (N, '', 'क़स्बा ऐसों को एक नाम देता था: लोकायत।')],
 15: [(N, '', 'हर साँझ घाट पर हरि पद लाता, और कम्बल वाला सवाल लौटाता।'), (P, 'कम्बल वाला', 'यज्ञ में कटा बकरा सीधा स्वर्ग जाता है? तो यजमान अपने बाप को क्यों नहीं चढ़ा देता?')],
 16: [(N, '', 'हाट का दिन था।'), (P, 'कम्बल वाला', 'ये रस्में किसी की रोज़ी-रोटी हैं, भाइयो। बस।')],
 17: [(N, '', 'आँगन के शिष्य जवाब देने आए।')],
 18: [(P, 'शिष्य', 'जिसे एक पद बोलना न आए, वही हँसता है।'), (P, 'कम्बल वाला', 'बोलना? तोता भी बोलता है।'), (P, 'कम्बल वाला', 'है कोई? कोई भी?')],
 19: [],
 20: [(C, 'हरि', '‘जो अकेला खाता है, उसके पास केवल पाप बचता है।’'), (N, '', 'एक बढ़ई के बेटे ने ऋचा बोली।')],
 21: [],
 22: [(N, '', 'वासुदत्त उस आवाज़ को पहचानते थे। बरसों से हर भोर दीवार के पार एक गूँज उठती थी। उन्होंने उसे नीम की सरसराहट समझा था।')],
 23: [(P, 'भीड़', 'हुं!'), (N, '', 'उन्होंने उससे बहस नहीं की। उसे डुबो दिया।')],
 24: [(P, 'कम्बल वाला', 'जी ले, लड़के। पहले जी ले।')],
 25: [(P, 'बुज़ुर्ग', 'सुना। बोला। अब देखना है, याद रखा कि नहीं। भोर में सभा बैठेगी।')],
 26: [(N, '', 'उस रात भीमा ने अंगीठी बुझने नहीं दी। हाँडी की ओर उसने एक बार नहीं देखा।')],
 27: [(P, 'राधा', 'मैंने कहा था न। जो उनका है, वह उनका है। लिखा है।')],
 28: [(P, 'भीमा', 'एक बार सुना।'), (N, '', 'भीमा ने पहली बार सुना कि उसका बेटा क्या कर सकता है। सुंदर था। डर इसी का था।')],
 29: [],
 30: [(P, 'वासुदत्त', 'अब यदि वह जानबूझकर वेद सुने, तो उसके कान पिघले रांगे या लाख से भर दिए जाएँ।'), (P, 'वासुदत्त', 'यदि वह पाठ करे, तो उसकी जीभ काट दी जाए।'), (P, 'वासुदत्त', 'यदि वह याद रखे, तो उसकी देह चीर दी जाए।')],
 31: [(P, 'भीमा', 'बच्चा भूल गया, यह कोई कैसे जाँचेगा?'), (P, 'वासुदत्त', 'मैं पाठ करूँगा, और तीसरे पद पर सुर गिरा दूँगा, जैसे शिष्यों को परखते हैं। जो सुधार दे, उसे याद है।')],
 32: [(P, 'वासुदत्त', 'कल तुम्हें कुछ नहीं आता।'), (P, 'हरि', 'और अगर मुँह अपने आप सुधार दे?')],
 33: [(P, 'हरि', 'हम दीवार के इस तरफ़ क्यों हैं?'), (P, 'वासुदत्त', 'पिछले जन्मों के पुण्य का बचा हुआ फल, बेटा। जितना बचा, उतना मिला।'), (N, '', 'हरि ने मिट्टी, पानी, धूप और साँस के बारे में सोचा, और कुछ नहीं कहा।')],
 34: [(P, 'भीमा', 'जब आए, इसे भींच लेना।')],
 35: [(P, 'हरि', 'तू रख ले।')],
 36: [],
 37: [(N, '', 'जिस आँगन को वह सिर्फ़ आवाज़ से जानता था, उसमें वह पहली बार दाख़िल हुआ, मुजरिम बनकर।')],
 38: [(N, '', 'सब बैठे थे। वह खड़ा रहा।')],
 39: [], 40: [(C, 'वासुदत्त', '‘जो अकेला खाता है, उसके पास केवल पाप बचता है।’')], 41: [],
 42: [(N, '', 'जो सीखा जा चुका, वह इजाज़त नहीं माँगता।')],
 43: [(N, '', 'और दीवार के पाँव से एक हूक उठी।')],
 44: [(P, 'वासुदत्त', 'लड़का चुप था। इसे कुछ नहीं आता। बाज़ार में जो बोला, वह तोते की बोली थी।'), (N, '', 'होंठ सिर्फ़ उन्होंने देखे थे।')],
 45: [],
 46: [(P, 'बुज़ुर्ग', 'लड़का घर जाए, और इस दीवार के पास फिर न दिखे। और जिस कुतिया ने पाठ तोड़ा, उसे नदी के पार।')],
 47: [],
 48: [(N, '', 'रात को नदी ठंडी थी। किसी ने उसे लौटते नहीं देखा।')],
 49: [(N, '', 'भोर में वह नीम की जड़ में मिली, पिल्लों के चारों ओर लिपटी हुई। पिल्ले गरम थे।')],
 50: [],
 51: [(N, '', 'उस दिन के बाद हरि ने कोई पद नहीं बोला।'), (N, '', 'विद्या न रही, तो मति गई।')],
 52: [],
 53: [(N, '', 'मति न रही, तो नीति गई। नीति न रही, तो गति गई।')],
 54: [(N, '', 'गति न रही, तो धन गया। धन न रहा, तो शूद्र टूट गए।')],
 55: [(N, '', 'इतने अनर्थ अकेली अविद्या ने किए। फुले ने यही लिखा था।')],
 56: [(P, 'पोती', 'बाबा, उधर क्यों नहीं जाते? लिखा है क्या?'), (P, 'हरि', 'पूछ, किसने लिखा।')],
 57: [(N, '', 'यह सूत्र गौतम का है। विद्वान इसे सवा दो हज़ार बरस पुराना मानते हैं, शायद कुछ कम।'),
      (N, '', 'कम्बल वाले जैसों की अपनी किताबें नहीं बचीं। जो बचा, उनके विरोधियों के हाथ से बचा।'),
      (N, '', 'एक महाकाव्य में चार्वाक नाम का एक राक्षस है, जिसे ब्राह्मणों ने एक हुंकार से मार गिराया। और माधव ने उसकी पंक्तियाँ उतारीं, उन्हें काटने के लिए: ‘वेदों के तीनों रचयिता भाँड, धूर्त और निशाचर थे।’')],
 58: [],
 59: [(N, '', 'लाख किसी के कान में डाली गई, इसका कोई लेखा नहीं मिलता। डालनी पड़ी ही नहीं।'),
      (N, '', 'बाबासाहेब ने पूछा था: किसी आदमी को उसकी अक्षमता से बाहर बढ़ने से ही रोक देना, क्या इससे बड़ी बर्बरता कुछ हो सकती है?'),
      (N, '', 'तुम्हारे कानों पर आज कोई लाख नहीं। फिर भी, जब कोई कहे “लिखा है”, पूछना: किसने लिखा।')],
 60: [(N, '', 'गली के मोड़ पर एक दुबली कुतिया रुकी। उसका बायाँ कान मुड़ा हुआ था।'), (N, '', 'वह उस ओर चली, जहाँ धुआँ उठ रहा था।')],
}

META = {
 1: (['invented'], [], INV),
 2: (['inferred', 'invented'], [OLI], 'गौतम की तारीख़ केवल अनुमान है: ओलिवेल (2005) पहले इसे तीसरी सदी ई.पू. के मध्य के आसपास रखते थे और अब ‘somewhat later’। क़स्बा और उसका आँगन हमारी रचना हैं।'),
 3: (['invented'], [], INV),
 6: (['documented-prescribed', 'invented'], [GAU10], 'गौतम धर्मसूत्र 10.56–61 में शूद्र के लिए लिखा है कि वह ऊँची जातियों की सेवा करे, उनकी उतरन (जूते, छाते, वस्त्र, चटाई) पहने और उनकी जूठन खाए (ब्यूलर, 1879, पृ. 230)। उस दृश्य का बाक़ी ब्योरा हमारी रचना है।'),
 7: (['documented-text', 'invented'], [APA6], 'शम्या एक गोल लकड़ी है, लगभग डेढ़ फ़ुट, वेदी तैयार करने के काम की (ब्यूलर की पाद-टिप्पणी, आपस्तंब I.3.9.6)। भीमा का उसे गढ़ना हमारी रचना है।'),
 10: (['documented-prescribed', 'invented'], [APA6], 'आपस्तंब धर्मसूत्र I.3.9.6–9: श्मशान के पास, ‘शम्या की फेंक के भीतर’, वेद-पाठ वर्जित है; और ‘शूद्र और बहिष्कृत’ को इसी ‘श्मशान’ शब्द में गिना जाता है (ब्यूलर, 1879, पृ. 34)। यह विधान है; इसे किसी बच्चे को कहे जाने का प्रसंग हमारी रचना है।'),
 13: (['invented'], [], INV),
 14: (['documented-text', 'inferred', 'invented'], [DN2, COW3, SHA], 'कम्बल वाला हमारी रचना है; उसके विचार उसके मत के दर्ज शब्दों से हैं: चार महाभूत और ‘पंडित और मूर्ख दोनों नष्ट होते हैं’ (दीघ निकाय 2, §23), और ‘प्रत्यक्ष ही ज्ञान का एकमात्र स्रोत’ (माधव, कॉवेल और गफ़, पृ. 2–3)। लोकायत विचार बुद्ध के समय से पुराना और मौर्य काल से निश्चित रूप से पहले का है (शर्मा, 1958, पृ. 144), इसलिए गौतम के युग में ऐसे घुमंतू वक्ता का होना संभव है। यह अनुमान है। ‘किसने लिखा?’ उसका सवाल हमारी रचना है।'),
 15: (['documented-text', 'invented'], [COW10], 'बृहस्पति के नाम से दर्ज पंक्ति: ‘यदि यज्ञ में मारा पशु स्वर्ग जाता है, तो यजमान अपने पिता को ही क्यों नहीं चढ़ा देता?’ (माधव, कॉवेल और गफ़, 1882, पृ. 10)। बृहस्पति नाम परंपरा का है।'),
 16: (['documented-text', 'invented'], [COW10], 'माधव में चार्वाक मत की पंक्ति: कर्मकांड ‘केवल आजीविका का साधन’ हैं (कॉवेल और गफ़, 1882, पृ. 10)। बाज़ार का दृश्य हमारी रचना है।'),
 20: (['documented-text', 'invented'], [RV], 'ऋग्वेद 10.117.6: ‘जो अकेला खाता है, उसके पास केवल पाप बचता है’ (जैमिसन-ब्रेरटन 2014)। यह सूक्त उदारता की प्रशंसा है; एपिसोड 2 में पुरोहित यही सुनाता है। हरि का इसे बाज़ार में बोलना हमारी रचना है।'),
 23: (['tradition', 'invented'], [MBH], 'महाभारत के शांतिपर्व (XXXIX) में चार्वाक नाम का एक ‘राक्षस’ राजा के सामने ब्राह्मणों की ओर से बोलने का ढोंग करता है; ब्राह्मण ‘हुं’ की ध्वनि करते हैं और वह वहीं गिरकर मर जाता है (गंगुली, पृ. 82)। यह परंपरा है, इतिहास नहीं। बाज़ार की हुंकार और उस भीड़ का दृश्य हमारी रचना हैं; चार्वाक नाम कथा में कहीं नहीं आता।'),
 24: (['documented-text', 'invented'], [COW10], 'पंक्ति माधव में बृहस्पति के नाम से: ‘जब तक जीवन है, सुख से जियो’ (कॉवेल और गफ़, 1882, पृ. 10)। निकाले जाने का दृश्य हमारी रचना है।'),
 25: (['documented-prescribed', 'invented'], [GAU4], 'गौतम 12.4–6 में तीन क्रियाएँ हैं: सुनना, पाठ करना, याद रखना (ब्यूलर, 1879)। सभा और बुज़ुर्गों का संवाद हमारी रचना है।'),
 30: (['documented-prescribed', 'invented'], [GAU4, B7], 'गौतम धर्मसूत्र 12.4–6: यदि शूद्र जानबूझकर वेद का पाठ सुने तो उसके कान पिघले रांगे या लाख से भर दिए जाएँ; पाठ करे तो जीभ काटी जाए; याद रखे तो शरीर दो फाँक किया जाए (ब्यूलर, 1879)। हिंदी भावानुवाद हमारा है। अध्याय 12 की शुरुआत उन अपराधों से होती है जो शूद्र द्विजों के विरुद्ध करे (सूत्र 1–3)। यह विधान है; इसे किसी पर लागू किए जाने का उल्लेख हमें नहीं मिलता। आंबेडकर ने इसी सूत्र को उद्धृत कर इसे ‘बर्बर’ कहा (Writings and Speeches खंड 7, पृ. 49, 63)।'),
 31: (['invented'], [], 'परीक्षा का यह तरीक़ा हमारी रचना है। गौतम 12.4–6 में केवल तीन दंड हैं; ‘जानबूझकर’ (intentionally) शब्द सुनने के लिए है।'),
 33: (['documented-prescribed', 'invented'], [GAU11], 'गौतम 11.29–30: जो अपने कर्तव्य पर चलते हैं वे ‘अपने (पुण्य के) बचे हुए अंश से’ उत्तम देश, जाति और कुल में जन्म पाते हैं (ब्यूलर, 1879, पृ. 235)। जन्म को पिछले कर्मों का ‘बचा हुआ फल’ कहना इसी सिद्धांत का सार है; वासुदत्त और हरि का संवाद हमारी रचना है।'),
 38: (['documented-prescribed', 'invented'], [GAU7], 'गौतम 12.7: जो शूद्र बैठने, लेटने, बातचीत करने या रास्ते में द्विजों के बराबर की जगह ले, उसे दैहिक दंड मिलेगा (ब्यूलर, 1879)। सभा में सबका बैठना और हरि का खड़ा रहना हमारी रचना है।'),
 40: (['documented-text', 'invented'], [RV], 'ऋग्वेद 10.117.6 (जैमिसन-ब्रेरटन 2014)। तीसरे पद पर सुर गिराने का परीक्षण हमारी रचना है।'),
 43: (['documented-prescribed', 'invented'], [GAU16, APA17], 'गौतम 16.8 और आपस्तंब I.3.10.17: कुत्तों के भौंकने पर वेद-पाठ रोक दिया जाता है (ब्यूलर, 1879, क्रमशः पृ. 257 और 38)। साक्षी की हूक और पाठ का टूटना हमारी रचना है।'),
 46: (['documented-prescribed', 'invented'], [GAU16], 'कुत्ते का भौंकना पाठ रोकता है (गौतम 16.8); कुतिया को नदी पार भेजने का फ़ैसला हमारी रचना है।'),
 51: (['documented-text', 'invented'], [PH], 'फुले के 1883 के शब्द: ‘शिक्षा के अभाव में बुद्धि गई; बुद्धि के अभाव में नीति गई; नीति के अभाव में गति गई; गति के अभाव में धन गया; धन के अभाव में शूद्र दीन हुए।’ (Collected Works of Mahatma Jotirao Phule, खंड II, पृ. 94)। यह फुले का विश्लेषण है; हरि की पीढ़ियाँ हमारी रचना हैं।'),
 53: (['documented-text', 'invented'], [PH, B3], 'फुले (1883) की कड़ी का अगला हिस्सा; आंबेडकर ने भी लिखा कि निरक्षरता ‘निम्न वर्ग के बहुतों की नियति’ बन गई (Philosophy of Hinduism, पृ. 43)। यह उनका विश्लेषण है, किसी अभिलेख का प्रमाण नहीं।'),
 54: (['documented-text', 'invented'], [PH], 'फुले की कड़ी (1883, पृ. 94)। साहूकार का पोथी पर उँगली रखना हमारी रचना है; यह फुले के ‘शेतकऱ्याचा असूड’ में वर्णित कर्ज़ और अनपढ़ किसान के विचार से मेल खाता है।'),
 55: (['documented-text'], [PH], 'फुले (1883): ‘शिक्षा के अभाव ने ये सारे अनर्थ किए’ (Collected Works, खंड II, पृ. 94)।'),
 57: (['documented-text', 'tradition', 'inferred'], [OLI, COW10B, MBH], 'गौतम की तारीख़ केवल अनुमान है (ओलिवेल 2005, पृ. 21, टिप्पणी 32)। ‘सवा दो हज़ार बरस’ हमारी गिनती है। चार्वाक/लोकायत की अपनी रचनाएँ हमारे सामने नहीं; उनका मत विरोधियों के ग्रंथों में मिलता है: महाभारत (शांतिपर्व XXXIX) में एक ‘राक्षस चार्वाक’ और माधव की ‘सर्वदर्शनसंग्रह’ में, विरोधी की ओर से दोहराई पंक्ति: ‘वेदों के तीनों रचयिता भाँड, धूर्त और निशाचर थे’ (कॉवेल और गफ़, 1882, पृ. 10)। बृहस्पति का नाम परंपरा का है।'),
 59: (['documented-text', 'documented-prescribed'], [B7, GAU4], 'आंबेडकर: ‘Can anything be more barbarous than preventing a man to grow out of his disability?’ (Writings and Speeches खंड 7, पृ. 63)। गौतम 12.4–6 एक विधान है; इसके कभी लागू किए जाने का कोई उल्लेख हमें नहीं मिलता, और कथा में भी यह कहीं लागू नहीं होता।'),
 60: (['invented'], [], 'अंतिम चित्र की दुबली कुतिया एपिसोड 4 की ओर जाती कथा की डोर है; उसका कोई ऐतिहासिक दावा नहीं।'),
}
BRIEF = {p[0]: p[4].split('.')[0] + ': ' + p[5] for p in PANELS}


def write_pages():
    pages = []
    counter = {}
    for n in range(1, 61):
        act = act_of(n)
        counter[act] = counter.get(act, 0) + 1
        lines = TEXT[n]
        tags, srcs, note = META.get(n, (['invented'], [], INV))
        page = {'id': f'p{n:02d}', 'scene': f'{act}.{counter[act]}', 'kind': 'scene' if lines else 'silence',
                'text': [t for _, _, t in lines], 'voices': [v for v, _, _ in lines], 'who': [w for _, w, _ in lines]}
        if n in KEEP:
            page['image'] = f'p{n:02d}'
        else:
            page['brief'] = BRIEF[n][:260]
            page['image'] = 'none'
        page.update({'tags': tags, 'sources': srcs, 'note': note})
        pages.append(page)
    (EDIR / 'pages.json').write_text(json.dumps({'pages': pages}, ensure_ascii=False, indent=1) + '\n')
    imgs = {f'p{n:02d}': {'kind': 'ai', 'status': 'ready', 'alt': ''} for n in sorted(KEEP)}
    (EDIR / 'images.json').write_text(json.dumps({'_readme': 'Image plan. Panels are generated from style/prompt-pack/ep03 and ingested by tools/ingest-art.py, which adds each entry here. Panels kept from v2 are renamed by tools/build-ep03v4-pack.py --rename.', 'images': imgs}, ensure_ascii=False, indent=1) + '\n')
    ep = json.loads((EDIR / 'episode.json').read_text())
    ep.update({'title': 'बची हुई आवाज़', 'titleEn': 'The Leftover Sound',
               'dates': 'कोई साल नहीं मिलता; गौतम का सूत्र लगभग सवा दो हज़ार बरस पुराना माना जाता है; नदी किनारे का एक क़स्बा',
               'status': 'draft-v4-for-review', 'sourcesAudited': True})
    ep['sourcesPage'] = {
        'heading': 'स्रोत और टिप्पणियाँ',
        'notes': [
            'हरि, भीमा, राधा, वासुदत्त, कम्बल वाला, उनकी पोती, क़स्बा, दीवार, नीम और सारे संवाद हमारी रचना हैं (invented)। साक्षी, उसके पिल्ले और मुड़े कान की निशानी एपिसोड 1–2 से आई कथा की डोर हैं, कोई ऐतिहासिक दावा नहीं।',
            'दंड की पंक्तियाँ गौतम धर्मसूत्र 12.4–6 की हैं (ब्यूलर, ऑक्सफ़र्ड 1879, पृ. 236; sacred-texts.com के संस्करण में पृ. 239): यदि शूद्र जानबूझकर वेद सुने तो उसके कानों में पिघला रांगा या लाख भरी जाए; पाठ करे तो जीभ काटी जाए; याद रखे तो शरीर दो फाँक किया जाए। हिंदी भावानुवाद हमारा है। ये पंक्तियाँ एक विधान हैं: उनमें लिखा है कि क्या किया जाए, यह नहीं कि किसी के साथ किया गया। किसी पर इसके लागू होने का उल्लेख हमें नहीं मिलता, और कथा में भी यह कहीं लागू नहीं होता।',
            'शूद्र की ‘उतरन और जूठन’ गौतम 10.56–61 में है, और जन्म का ‘बचा हुआ पुण्य’ गौतम 11.29–30 में। शम्या और ‘शूद्र श्मशान है’ आपस्तंब धर्मसूत्र I.3.9.6–9 में (ब्यूलर, 1879, पृ. 34)। कुत्ते के भौंकने से पाठ का रुकना गौतम 16.8 (पृ. 257) और आपस्तंब I.3.10.17 (पृ. 38) में।',
            'गौतम की तारीख़ केवल अनुमान है: ओलिवेल (2005, भूमिका पृ. 21, टिप्पणी 32) पहले इसे तीसरी सदी ई.पू. के मध्य के आसपास रखते थे, अब ‘कुछ बाद’ का झुकाव रखते हैं। ‘सवा दो हज़ार बरस’ हमारी गिनती है।',
            'लोकायत (भौतिकवादी) विचार बुद्ध के समय से पुराना और मौर्य काल से पहले का माना गया है (शर्मा, 1958, पृ. 144); अजित केसकम्बल का मत दीघ निकाय 2 §23 में है; माधव की ‘सर्वदर्शनसंग्रह’ (कॉवेल और गफ़, 1882, पृ. 2–3, 10) में इस मत की पंक्तियाँ विरोधी की ओर से दोहराई गई हैं। ‘चार्वाक’ नाम इस कथा में नहीं आता: यह नाम हमें महाभारत के शांतिपर्व (XXXIX) और बाद के ग्रंथों से मिलता है, जो उसे राक्षस कहते हैं। कम्बल वाले की अपनी कोई रचना हमारे सामने नहीं।',
            'फुले की 1883 की कड़ी (शिक्षा, बुद्धि, नीति, गति, धन, शूद्रों की दुर्दशा) Collected Works of Mahatma Jotirao Phule खंड II, पृ. 94 में है। आंबेडकर का ‘बर्बर’ प्रश्न Writings and Speeches खंड 7, पृ. 63 में है; उनका निरक्षरता वाला विश्लेषण खंड 3, पृ. 43 में। ये दोनों उनके विश्लेषण हैं, किसी अभिलेख का प्रमाण नहीं।',
        ],
        'refs': [
            S('gautama-buhler1879', 'अध्याय 10 (पृ. 230), 11 (पृ. 235), 12 (पृ. 236), 16 (पृ. 257); ऑक्सफ़र्ड 1879, पहला संस्करण', GA),
            S('apastamba-buhler1879', 'I, 3, 9, 6–9 (पृ. 34); I, 3, 10, 17 (पृ. 38)'),
            S('olivelle2005', 'भूमिका, पृ. 21, टिप्पणी 32'),
            S('sharma1958', 'पृ. 144'),
            S('dn2-sujato', 'दीघ निकाय 2, §23', 'https://suttacentral.net/dn2/en/sujato#23.2'),
            S('cowell1882', 'अध्याय I, पृ. 2–3 और 10', 'https://gutenberg.org/files/34125/34125-h/34125-h.htm'),
            S('mbh-ganguli-santi', 'शांतिपर्व, खंड XXXIX, पृ. 82', 'https://sacred-texts.com/book/the-mahabharata-book-12-santi-parva/section-xxxix'),
            S('phule-patil1991', 'खंड II, पृ. 94', 'https://archive.org/details/PARI.collected-works-of-mahatma-jotirao-phule/page/93'),
            S('baws7', 'The Shudras: Brahmanic Status of the Shudras, पृ. 49, 63'),
            S('baws3', 'Philosophy of Hinduism, पृ. 43'),
            S('rigveda-jb2014', 'खंड 3, पृ. 1586–87 (X.117.6)', 'https://archive.org/details/the-rigveda-1'),
        ],
    }
    (EDIR / 'episode.json').write_text(json.dumps(ep, ensure_ascii=False, indent=1) + '\n')


def add_sources():
    f = ROOT / 'story/sources.json'
    d = json.loads(f.read_text())
    d['gautama-buhler1879']['citation'] = ("G. Bühler (tr.), The Sacred Laws of the Āryas, Part I: Āpastamba and Gautama (Sacred Books of the East 2, Oxford: Clarendon Press 1879, first edition), "
                                           "Gautama Dharmasūtra 10.56–61 (p. 230), 11.29–30 (p. 235), 12.1–7 (p. 236), 16.8 (p. 257). The online reprint at sacred-texts.com paginates differently (ch. XII begins p. 239).")
    d['apastamba-buhler1879'] = {'citation': "G. Bühler (tr.), The Sacred Laws of the Āryas, Part I (SBE 2, Oxford 1879, first edition), Āpastamba Dharmasūtra 1.3.9.6–9 (p. 34) and 1.3.10.17 (p. 38)",
                                 'kind': 'primary-translation', 'status': 'read-cited-pages'}
    d['dn2-sujato'] = {'citation': "Bhikkhu Sujato (tr.), Sāmaññaphala Sutta (Dīgha Nikāya 2), SuttaCentral, §23 (the doctrine of Ajita of the hair blanket)",
                       'kind': 'primary-translation', 'url': 'https://suttacentral.net/dn2/en/sujato#23.2', 'status': 'read-cited-pages'}
    d['phule-patil1991'] = {'citation': "Collected Works of Mahatma Jotirao Phule, Vol. II: Selections, tr. P. G. Patil (Bombay: Education Department, Government of Maharashtra, 1991), Introduction to 'The Cultivator's Whip-Cord' (6 April 1883), p. 94",
                            'kind': 'scholarly-primary-author', 'url': 'https://archive.org/details/PARI.collected-works-of-mahatma-jotirao-phule/page/93', 'status': 'read-cited-pages'}
    d['mbh-ganguli-santi'] = {'citation': "Kisari Mohan Ganguli (tr.), The Mahabharata of Krishna-Dwaipayana Vyasa, Book 12: Santi Parva (Rajadharmanusasana Parva), Section XXXIX, p. 82 (Calcutta: Bharata Press 1883-1896); Sanskrit 12.39.22-36; translation of the vulgate text",
                              'kind': 'primary-translation', 'url': 'https://sacred-texts.com/book/the-mahabharata-book-12-santi-parva/section-xxxix', 'status': 'read-cited-pages'}
    d['olivelle2005']['citation'] += "; Introduction p. 21, n. 32 (date of Gautama)"
    d['cowell1882']['citation'] = d['cowell1882']['citation'].replace('p. 10', 'pp. 2–3 and 10')
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n')


def rename_kept():
    """Move the kept v2 pictures to their new panel ids and archive every other v2 picture outside the app."""
    art = ROOT / 'app/public/art/s1e03'
    arch = ROOT / 'art-archive/s1e03-v2'
    (arch / 'lq').mkdir(parents=True, exist_ok=True)
    tmp = ROOT / 'art-archive/_tmp'
    (tmp / 'lq').mkdir(parents=True, exist_ok=True)
    for old in sorted(art.glob('p*.webp')):
        shutil.move(str(old), arch / old.name)
        lq = art / 'lq' / old.name
        if lq.exists():
            shutil.move(str(lq), arch / 'lq' / old.name)
    for new, old in KEEP.items():
        shutil.copy(arch / f'{old}.webp', art / f'p{new:02d}.webp')
        shutil.copy(arch / 'lq' / f'{old}.webp', art / 'lq' / f'p{new:02d}.webp')
    shutil.rmtree(tmp, ignore_errors=True)


def write_readme(order):
    new_ref = [d for d in order if d['role'] == 'ref' and d['id'] in ('ref-town2', 'ref-wanderer')]
    keep_rows = '\n'.join(f'| p{n:02d} | kept from v2 `p{o[1:]}` | no change needed |' for n, o in sorted(KEEP.items()))
    intro = f"""# Episode 3 (v4, The Leftover Sound): image pack

Plan: [`story/s1/ep03/PLAN-v4.md`](../../../story/s1/ep03/PLAN-v4.md). Prompts are generated by `tools/build-ep03v4-pack.py`; edit that file, not the prompts.

**What changed:** the v2 pictures belong to a different story, so 9 are **kept** (renamed to their new panel ids, already in the app), **51 are new**, and the pictures that cannot be reused are archived in `art-archive/s1e03-v2/` (not shipped). Edits to the kept ones are in [`EDITS.md`](EDITS.md).

**Make these two reference sheets first and rename them exactly:** `ref-town2.png` (the lane with the neem and the hole, the courtyard inside, the workshop; **this replaces the old `ref-town.png`, which has no neem, so do not attach the old one**) and `ref-wanderer.png`.

**Already made, reused:** `style-s1.png`, `sakshi-s1-turn.png`, `ref-sakshi.png`, `ref-cart.png`, and Ep 3's `ref-hari.png`, `ref-bhima.png`, `ref-teacher.png` (Hari is now about eleven, the same boy two years older).

**The fixed map (the reason the hole kept jumping):** in every lane picture the wall is on the RIGHT, the carpenter's workshop on the LEFT; the neem grows against the wall's foot; **the hole is at ground level directly beside the neem's root, on the gate side of it**; the gate is four paces on. Check this in every image before you keep it. After panel 50 a glossy **lac-red brick** sits where the hole was, and a **round stick** stands upright on the grave under the neem; both stay in every later lane picture.

**The red:** the molten lac and the red brick are the only strong red in the episode.

**Every panel with Sakshi attaches `ref-sakshi.png`** (checked by `tools/check-prompt-refs.py`). Here she is a young MOTHER (full teats, four pups, the smallest with a folded left ear). Check every dog: LEFT ear folded, RIGHT ear up, pale LEFT front foot, kinked tail tip. She is dead in 49 only (peaceful, no wounds).

## Kept pictures (already in the app)
| New | From | Note |
|---|---|---|
{keep_rows}

## New prompts
"""
    (OUT / 'README.md').write_text(intro + readme_table(order, EXISTING))


if __name__ == '__main__':
    do_rename = '--rename' in sys.argv
    order = build_prompts()
    write_pages()
    add_sources()
    write_readme(order)
    if do_rename:
        rename_kept()
    print(f'Wrote {len(PANELS)} panel prompts + {len(SHEETS)} sheets, pages.json (60), images.json ({len(KEEP)} kept)' + (', renamed kept pictures' if do_rename else ''))
