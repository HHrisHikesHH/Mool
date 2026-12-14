#!/usr/bin/env python3
"""Build the Ep 4 (v2, Season 1 climax) pack: 4 new reference sheets + 51 panels, PLAN-v2.md and the Hindi pages.json.

Single source of truth: PANELS (picture, camera), TEXT (Hindi lines) and META (tags, sources, notes) below.
Writes:  style/prompt-pack/ep04/*.md, README.md, manifest.json,
         story/s1/ep04/PLAN-v2.md, pages.json (text only; ingest-art.py adds images), images.json, episode.json
Run:     python3 tools/build-ep04-pack.py   (do NOT rerun after panels are ingested or the text is edited by hand)
"""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from packorder import plan, write_manifest, readme_table

spec = importlib.util.spec_from_file_location('looks', ROOT / 'tools/build-looks-v4.py')
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)

OUT = ROOT / 'style/prompt-pack/ep04'
PLANF = ROOT / 'story/s1/ep04/PLAN-v2.md'
EDIR = ROOT / 'story/s1/ep04'
# already made: the style plate, Sakshi's turn sheet and sheet (Ep 1), the mended clay cart (Ep 1 panel 39), Hari's sheet (Ep 3)
EXISTING = ['style-s1', 'sakshi-s1-turn', 'ref-sakshi', 'ref-cart', 'ref-hari']

CLOTH = ("Everyone is fully clothed in opaque plain cotton wraps in earth colours (the burners in coarse, patched, greyish unbleached cloth; the carpenter's family in undyed patched cloth; "
         "the learned reciter in clean white cotton; the herald in a plain wrap with a cloth sash); bare feet; no gold, no armour, no swords, no crowns, no turbans, no sacred thread, no forehead marks. "
         "ALL people have the same range of South Asian brown skin tones in every group: do not make any group lighter or darker than another, and no ethnic caricature. "
         "Adults look clearly adult, children look like children.")
NEGX = (', temples, idols, gods or deities, palaces, gold, swords, swastikas, a child being hurt, a person being hurt on screen, a dog being hit on screen, blood, gore, a corpse\'s face shown decayed, modern objects')

CH = {
    'punna': "PUNNA, about forty: lean and very strong, a shaved head and a short beard going grey, a coarse greyish patched wrap of old shroud cloth, a thin black iron ring on one wrist, big gentle ash-greyed hands, a calm watchful face",
    'kesi': "KESI, Punna's daughter, about twelve: thin and quick, sharp counting eyes, hair tied up with a strip of cloth, a patched greyish wrap of shroud cloth, one thin black iron bangle",
    'boy': "a BURNER'S BOY of about eight: thin, a patched greyish wrap, holding a broken clay pot",
    'madhu': "MADHU, a carpenter, about thirty-five: short and broad, a cloth tied round his head against sawdust, a plain patched undyed wrap, calloused hands, an anxious, decent face",
    'tulsi': "TULSI, Madhu's wife, about thirty: slim, hair in a knot, a plain wrap pulled over one shoulder and her head, strong thin hands, steady eyes",
    'gauri': "GAURI, their daughter, ten: small, two plaits, a short plain wrap, wood-shavings caught in her hair, bare feet, bright eyes",
    'sukhu': "SUKHU, Madhu's old father, about seventy: thin, white stubble, a bent back, a plain wrap, a carpenter's big knuckled hands",
    'reader': "SHRUTADEVA, a learned reciter, about fifty: tall and lean, a shaved head with a top-knot, a clean white cotton wrap and upper cloth, holding a bundle of palm-leaf manuscripts; a calm, composed, intelligent face, the bearing of a man whose voice has been trained since childhood; never sneering",
    'herald': "the HERALD, about forty: burly, a plain wrap with a cloth sash, a big round drum slung at his hip, a loud open mouth",
    'king': "the KING, seen ONLY from behind or as a dark shape: a seated figure on a low plain wooden seat, a dark cloth over the shoulders, no crown, no face",
    'watch': "the GATE-WATCHMAN, old and grey, a staff and a torch",
    'men': "MEN OF THE LANE, five or six townsmen of thirty to fifty in plain wraps, with torches and sticks, faces angry and afraid",
    'granddaughter': "HARI's GRANDDAUGHTER, about seven: thin, bright watchful eyes, two plaits, a short plain wrap, bare feet (match the attached Hari sheet)",
}

PLACE = ("The place (identical in every picture): a small walled town on the plains by a river, about the second century CE. "
         "A town wall of plastered mud-brick with ONE heavy timber gate (two leaves, an iron chain, a small watch-platform with a torch bracket). "
         "Inside: narrow packed-earth lanes of flat-roofed mud-brick houses; the lane that runs straight in from the gate has a carpenter's open-fronted workshop on its LEFT side, with a low doorstep; "
         "near the gate on the RIGHT stands the king's assembly hall: plain timber pillars, a wide doorway at the top of three steps, no gold. "
         "Outside: a dirt road down to a bend of the river where the burning ground lies: low platforms of ash, stacked firewood, a few smouldering pyres, "
         "and a cluster of reed-and-mud huts with a tethered donkey and broken clay pots.")
RED = 'THE ONLY RED IN THE PICTURE IS OPEN FIRE (pyre, torch or fire-pot).'

ACTS = {1: 'Beyond the smoke', 2: 'Two readings', 3: 'The night', 4: 'The ash'}


def act_of(n):
    return 1 if n <= 12 else 2 if n <= 29 else 3 if n <= 42 else 4


# n, sheet refs (punna, madhu, reader, gate, hari, cart), dog, emotion, camera, scene, extra negative
PANELS = [
 (1, [], 'young', 'dread',
  "ECU, dog height, macro 100mm. Light: low dusk sun behind smoke, the sky bleached. Blocking: a thin young dog's head in profile at frame left, her folded LEFT ear toward us, her eye and nose turned to frame right where thin grey smoke rises far off. Quiet zone: the bleached right half.",
  "Extreme close-up of a thin young brown dog's head at dusk, nose lifted toward a far column of thin grey smoke; her folded left ear hangs toward the camera.", ', people'),
 (2, ['gate'], 'young', 'wonder',
  "EWS splash, low camera, 24mm. Light: dusk sun low behind the smoke. Blocking: the burning ground by the river bend as a dark band on the lower third, two pyres glowing, smoke rising into a bleached sky; the town wall a black line at frame left; a small thin dog silhouette walking toward the fires at frame centre. Quiet zone: the sky, upper half.",
  PLACE + " Dusk, many centuries before the rest of the story: the town has no wall yet, only its last houses at frame left. A thin young dog walks alone toward the smoke of two pyres by the river. " + RED, ', town wall, gate, people close up'),
 (3, ['hari'], None, 'dread',
  "MS, eye level, 35mm. Light: dusk from frame right. Blocking: a seven-year-old girl stands with one hand on the corner of the last mud-brick house at frame left, the other hand cupped at her mouth, calling; open dusty ground beyond her toward far smoke at frame right. Quiet zone: sky.",
  "At the corner of the last house of a small town at dusk, a seven-year-old girl with two plaits holds the wall with one hand and calls out with the other hand cupped at her mouth, toward smoke far away across open ground; she does not step past the corner.", ', dogs'),
 (4, [], 'young', 'wonder',
  "CU two-shot, dog height, 50mm. Light: the glow of a pyre from frame right, dusk behind. Blocking: a thin eight-year-old boy at frame left holding a broken clay pot of scraps, his head turned back over his shoulder toward the town; the thin young dog at frame right eating from the pot, her RIGHT ear lifted and turned to the same sound. Quiet zone: the black upper left.",
  "At a burning ground by a river at dusk, a thin eight-year-old boy in a patched grey wrap holds out a broken clay pot of scraps to a thin young brown dog; both turn their heads toward a call from far away; her upright right ear lifts. " + RED, ''),
 (5, ['gate'], 'adult', 'calm',
  "EWS frieze, eye level, 35mm. Light: one hard sun from frame left. Blocking: a long horizontal frieze of the burning ground by the river: from left to right the same place across the centuries, a river in flood, then drought, then the town wall rising and a gate being hung at the far right; along the frieze small figures of burners and, at intervals, brown dogs with one folded ear, each a little different. Quiet zone: the sky.",
  PLACE + " One wide picture that reads like a frieze of time from left to right: at the far left only the burning ground and huts; toward the right the town wall rises behind them and at the far right a timber gate is being hung by workmen. Small burners and several brown village dogs, each with a folded left ear, along the length of it.", ''),
 (6, ['punna', 'gate'], None, 'calm',
  "WS, low camera, 35mm. Light: dawn from behind the pyre, rim light. Blocking: PUNNA at frame centre stacking split logs on a pyre platform with care, a body wrapped in white lying beside it; the town wall and gate dark at frame left far off; smoke from an older pyre at frame right. Quiet zone: the bleached sky.",
  PLACE + " Dawn at the burning ground: a lean strong man with a shaved head and greying beard stacks firewood on a pyre platform with great care; a body wrapped in white cloth lies ready beside it. " + RED, ''),
 (7, ['punna'], None, 'love',
  "Insert CU, eye level, 85mm. Light: soft dawn from frame left. Blocking: two big ash-greyed hands at frame centre gently closing the eyelids of an old woman's peaceful face, wrapped in white cloth to the chin; only the hands and the closed eyes in sharp focus. Quiet zone: the black right.",
  "Close view of a man's big, gentle, ash-greyed hands closing the eyelids of a peaceful old woman's face, which is wrapped in white cloth to the chin; tenderness, no horror.", ', open eyes, decay'),
 (8, ['punna', 'gate'], 'adult', 'calm',
  "MS two-shot, eye level, 35mm. Light: morning sun from frame left. Blocking: KESI at frame right squatting by a reed hut, counting cowrie shells on the ground with one finger, talking up to PUNNA at frame left who stands laughing, ash on his arms; a tethered donkey and broken pots behind; SAKSHI lying in the hut's shade. Quiet zone: the upper right.",
  PLACE + " Outside a reed-and-mud hut by the burning ground: a twelve-year-old girl squats counting a small heap of cowrie shells with one finger, talking to her father, who laughs; a donkey is tethered behind them; a brown dog lies in the shade of the hut.", ''),
 (9, ['gate'], 'adult', 'dread',
  "WS, dog height, 35mm. Light: the dull glow of a cooling pyre from frame left, moonlight from behind. Blocking: SAKSHI at frame centre standing square between the ember-heap at frame left and two jackals at frame right, head low, hackles up, teeth bared; the jackals' eyes catch the glow. Quiet zone: the black sky.",
  "Night at a burning ground: a healthy adult brown village dog stands square between a cooling pyre and two jackals, head low, hackles raised, teeth bared, guarding the ashes; the jackals crouch back. " + RED, ', a fight, blood, people'),
 (10, ['gate', 'punna'], 'adult', 'calm',
  "WS, eye level, 35mm. Light: midday sun from overhead-left, short shadows. Blocking: the timber gate at frame centre-right, open; the old WATCHMAN on his platform; SAKSHI trotting in through the gate at frame centre; KESI at frame left stopped on the road a few steps outside, toes at an unmarked line in the dust, watching. Quiet zone: sky.",
  PLACE + " Midday at the town gate seen from the road outside: the gate stands open; a brown dog trots in through it; a twelve-year-old girl in a greyish patched wrap stops on the road a few steps short of the gate and watches her go; an old watchman sits on the platform above.", ''),
 (11, ['madhu'], 'adult', 'love',
  "CU two-shot, low camera at child height, 50mm. Light: warm morning light from frame left. Blocking: GAURI at frame left kneeling at a carpenter's doorstep, tying a garland of pale curled wood-shavings round SAKSHI's neck; SAKSHI at frame right sitting patiently, a smooth grey river pebble lying at her front feet. Quiet zone: the black upper right.",
  "At a carpenter's low doorstep, a ten-year-old girl with two plaits kneels and ties a garland of pale curled wood-shavings round the neck of a sitting brown village dog; a smooth grey river pebble lies on the step at the dog's feet.", ''),
 (12, ['madhu', 'cart'], None, 'love',
  "MS, eye level, 35mm. Light: a shaft of morning light from the doorway at frame left. Blocking: TULSI at frame left laying a torn flatbread on the doorstep; old SUKHU at frame right on a low stool, binding offcuts of wood into a bundle; on a shelf behind them, small but sharp, the clay toy cart with the mended wheel; MADHU at the bench in the background. Quiet zone: the dark roof.",
  "Inside a poor carpenter's open-fronted workshop at morning: a slim woman lays a torn piece of flatbread on the doorstep; an old white-stubbled carpenter on a low stool ties wood offcuts into a bundle; a younger carpenter works at the bench behind; on a shelf, the small mended clay toy cart (match the attached cart).", ', dogs'),
 (13, ['gate', 'reader'], None, 'dread',
  "EWS splash, low camera, 24mm. Light: dawn sun behind the gate, the sky bleached, long shadows toward us. Blocking: the gate in black silhouette at frame centre; the HERALD on the watch-platform beating his drum; a dense crowd inside the gate seen through it; outside, in the foreground, a small separate group of burners standing back on the road. Quiet zone: the sky.",
  PLACE + " Dawn: the town gate stands open in black silhouette against a bleached sky; a burly herald on the platform beside it beats a big drum; a dense crowd has gathered inside the gate; on the road outside, apart, a small group of people in greyish patched cloth stand back and listen.", ''),
 (14, ['reader'], None, 'dread',
  "MS, eye level, 50mm. Light: one hard shaft of morning light through a high window from frame left, the rest of the hall dark. Blocking: SHRUTADEVA standing at frame right reading aloud from a palm-leaf manuscript held in both hands; the KING at frame left only as a dark seated shape from behind; seated courtiers as dark heads in the foreground. Quiet zone: the black upper left.",
  "Inside a plain timber-pillared assembly hall: a tall lean learned man in white stands in a shaft of light reading aloud from palm-leaf manuscripts in a composed, beautiful voice; the king is only a dark seated shape seen from behind; courtiers sit as dark heads in the foreground.", ', crown, throne of gold'),
 (15, ['reader', 'gate'], None, 'dread',
  "MS, low camera, 35mm. Light: sun from behind him, rim light. Blocking: the HERALD at frame centre on the watch-platform, mouth wide, one arm flung out, the drum at his hip; below and around him, the upturned faces of the crowd at the frame bottom. Quiet zone: the bleached sky.",
  "A burly herald with a big drum at his hip stands on the platform beside a town gate and shouts with his mouth wide and one arm flung out; below him the upturned faces of a crowd.", ''),
 (16, ['madhu', 'gate'], None, 'dread',
  "WS, eye level, 35mm. Light: sun from behind the gate. Blocking: the back of the crowd just inside the gate: MADHU at frame centre with one arm held out sideways to keep TULSI behind him; TULSI behind his arm at frame right; GAURI holding her mother's wrap; old SUKHU at frame left; through the open gate, outside, PUNNA and KESI small on the road. Quiet zone: the bleached sky.",
  PLACE + " At the back of a crowd just inside the open town gate: a carpenter holds one arm out to keep his wife behind him; she stands behind his arm with her ten-year-old daughter holding her wrap; an old man beside them; through the gate, far off on the road outside, a man and a girl in greyish cloth stand apart.", ''),
 (17, ['reader'], None, 'dread',
  "CU, eye level, 85mm. Light: the shaft of light on his face from frame left. Blocking: SHRUTADEVA's face and the top edge of the palm leaf at frame centre, his eyes on the text, lips parted mid-verse, perfectly composed. Quiet zone: the black right.",
  "Close view of a learned man's composed face in a shaft of light, eyes on a palm-leaf manuscript held just below his chin, lips parted as he recites; calm, precise, untroubled.", ''),
 (18, ['reader', 'madhu'], None, 'grief',
  "MS, low camera, 35mm. Light: hard sun from behind the gate. Blocking: the HERALD at frame left high on the platform shouting; at frame right, lower, old SUKHU and MADHU in the crowd looking up, Madhu's jaw set. Quiet zone: the sky.",
  "A herald shouts from a platform beside a town gate; below him in the crowd an old carpenter and his grown son look up at him, the son's jaw set.", ''),
 (19, ['reader'], None, 'dread',
  "Insert CU, eye level, 85mm. Light: the shaft of light from frame left on the leaf. Blocking: a palm-leaf manuscript held in two clean hands, the incised lines of script catching the light, one finger resting under a line; behind it out of focus the pillared hall. Quiet zone: the black above.",
  "Close view of a bundle of palm-leaf manuscript pages held in two clean hands, the incised script catching a shaft of light, a finger resting under one line; the pillared hall soft behind.", ', readable letters, faces'),
 (20, ['madhu'], None, 'grief',
  "CU, eye level, 85mm. Light: sun from frame left. Blocking: TULSI's face at frame right, half hidden behind the out-of-focus edge of her husband's held-out arm at frame left; her eyes fixed toward the gate, still. Quiet zone: the black left.",
  "Close view of a slim woman's face half hidden behind the out-of-focus arm of her husband held out in front of her; her eyes are fixed forward, very still, her mouth closed.", ''),
 (21, ['reader'], None, 'dread',
  "MS, low camera, 50mm. Light: the shaft from frame left, the hall dark around. Blocking: SHRUTADEVA at frame centre, the manuscript lowered a little, his free hand lifted with two fingers marking the measure of the verse as he recites; courtiers motionless below. Quiet zone: the black above.",
  "A tall learned man in white recites in a dark pillared hall, a palm-leaf manuscript in one hand, the other hand lifted, two fingers marking the measure of the verse; seated courtiers below him listen without moving.", ''),
 (22, ['madhu'], None, 'dread',
  "CU, eye level, 85mm. Light: sun from frame left. Blocking: old SUKHU's face and hand at frame centre: his big knuckled hand has risen to cover his own ear, as if by itself; his eyes puzzled. Quiet zone: the black right.",
  "Close view of an old white-stubbled carpenter whose big knuckled hand has risen to cover his own ear, as if by itself; his eyes look puzzled, not afraid.", ''),
 (23, ['gate', 'reader'], 'adult', 'wonder',
  "WS, dog height, 35mm. Light: bright day behind, the hall doorway dark ahead. Blocking: SAKSHI at frame centre sitting upright on the top step in the hall's wide doorway, her back to us; inside, small in the shaft of light, SHRUTADEVA reading; a forest of people's legs in the foreground. Quiet zone: the dark interior.",
  PLACE + " Seen from behind at dog height: a brown village dog sits upright on the top step of the assembly hall's wide doorway, looking in; inside, small in a shaft of light, a learned man in white reads aloud; people's legs blur in the foreground.", ''),
 (24, ['reader'], None, 'dread',
  "MS, eye level, 50mm. Light: the shaft of light from frame left. Blocking: SHRUTADEVA at frame left reading, the manuscript up; the hall's doorway at frame right a bright rectangle with the small dark shape of a sitting dog in it. Quiet zone: the black upper right.",
  "In a dark pillared hall a learned man in white reads aloud from palm leaves; far behind him the wide doorway is a bright rectangle, and in it sits the small dark shape of a dog.", ''),
 (25, ['reader'], 'adult', 'dread',
  "ECU silence, eye level, 100mm. Split frame: at frame left the learned man's eye looking up over the edge of the palm leaf; at frame right SAKSHI's eye, dark brown and steady, looking back. Light: hard light from frame left on both. Quiet zone: the black band between them.",
  "A split extreme close-up: on the left, a learned man's eye looking up over the edge of a palm-leaf manuscript; on the right, a brown village dog's steady dark eye looking straight back at him.", ', mouths'),
 (26, ['reader', 'gate'], 'adult', 'dread',
  "WS, low camera, 35mm. Light: hard sun from behind the dog. Blocking: SAKSHI at frame centre walking slowly down the hall steps toward us, unhurried, head level; behind her at the top of the steps a SERVANT with a lowered stick; the hall dark behind. Quiet zone: sky.",
  PLACE + " A brown village dog walks slowly and unhurriedly down three steps from the assembly hall's doorway, head level; behind her at the top of the steps a servant stands with a stick lowered.", ', blood'),
 (27, ['reader', 'gate'], None, 'dread',
  "WS, low camera behind the burners, 35mm. Light: sun from behind the gate, faces in shadow. Blocking: in the foreground at frame bottom the backs of the burners standing on the road outside; at frame centre the HERALD on the platform beside the gate, shouting toward them; the crowd inside watching through the gate. Quiet zone: the bleached sky.",
  PLACE + " Seen from behind a small group of burners standing on the road outside the town gate: the herald on the platform shouts toward them; the crowd inside the gate turns to look out at them.", ''),
 (28, ['punna'], 'adult', 'grief',
  "CU, eye level, 85mm. Light: sun from frame left. Blocking: KESI's face at frame left, her lips moving as she counts, two fingers of one hand raised beside her cheek; at frame right out of focus SAKSHI's head and, behind, the donkey's ears. Quiet zone: the black upper right.",
  "Close view of a twelve-year-old girl in a greyish patched wrap counting under her breath, two fingers raised beside her cheek; behind her, out of focus, a brown dog's head and a donkey's ears.", ''),
 (29, ['punna', 'reader'], None, 'dread',
  "MS two-shot, low camera, 35mm. Light: sun from behind the gate. Blocking: PUNNA at frame left on the road, one step forward from the burners, looking up, his hands open at his sides; the HERALD at frame right on the platform looking down at him, mid-word. Quiet zone: sky.",
  "A lean strong man with a shaved head and greying beard takes one step forward on the road outside a town gate and looks up, his hands open at his sides, asking something quietly; a burly herald on the platform above looks down at him.", ''),
 (30, ['madhu'], None, 'grief',
  "MS two-shot, eye level, 35mm. Light: one small clay lamp on the floor at frame left. Blocking: old SUKHU lying on a mat at frame right, his head raised a little, whispering; MADHU kneeling at frame left with his ear bent close to his father's mouth; the rest black. Quiet zone: the black upper.",
  "Night in a poor house lit by one clay lamp: a dying old carpenter lies on a mat and whispers; his grown son kneels with his ear bent close to his father's lips.", ''),
 (31, ['madhu', 'cart'], None, 'grief',
  "WS, eye level, 35mm. Light: the clay lamp from frame left. Blocking: MADHU kneeling motionless at frame left by the still, covered shape of his father; TULSI standing at frame right with GAURI pressed against her; on the shelf above, the clay cart. The old man's face is turned away from us. Quiet zone: the black above.",
  "Night in a poor house lit by one clay lamp: a carpenter kneels motionless beside his father, who lies still on a mat with his face turned away from us; the wife stands with her daughter pressed against her; on a shelf above, the small mended clay cart.", ', a dead face, open eyes'),
 (32, ['madhu', 'gate'], None, 'dread',
  "WS, low camera, 24mm. Light: moonlight from frame right, black shadows. Blocking: seen from behind, MADHU running away from us down the dark lane at frame centre toward the shut gate and its single torch at the far end; GAURI running barefoot behind him. Quiet zone: the night sky.",
  PLACE + " Night: a carpenter runs down the dark lane toward the shut town gate, which has one torch burning on it; a ten-year-old girl runs barefoot behind him; seen from behind. " + RED, ''),
 (33, ['madhu', 'punna'], 'adult', 'dread',
  "MS, eye level, 35mm. Light: the gate torch from above and a fire-pot's glow from outside. Blocking: the shut gate fills frame centre; through the gap between its leaves, outside, PUNNA's face lit by a fire-pot he carries, KESI and SAKSHI behind him; inside at frame left, MADHU pressed against the timber calling; the old WATCHMAN at frame right with his torch, shaking his head. Quiet zone: the black above.",
  "At night at a shut town gate: through the gap between the timber leaves, a lean man outside is lit by a clay fire-pot he carries, a girl and a brown dog behind him; inside, a carpenter presses against the gate calling to him; an old watchman with a torch shakes his head. " + RED, ''),
 (34, ['punna'], None, 'dread',
  "CU, eye level, 85mm. Light: the fire-pot's glow from below. Blocking: PUNNA's face at frame centre lit from below by the fire-pot, eyes lifted toward the gate, the decision settling in his jaw. Quiet zone: the black right.",
  "Close view of a lean man's face with a greying beard lit from below by the glow of a clay fire-pot he holds; his eyes are lifted, and a decision settles in his jaw. " + RED, ''),
 (35, ['gate'], None, 'calm',
  "WS, eye level, 35mm. Light: the torch on the gate. Blocking: the old WATCHMAN at frame right on the platform, his back turned to the gate, looking out at the dark; below him the iron chain hangs loose and one gate leaf stands open a hand's width. Quiet zone: the night sky.",
  PLACE + " Night: an old watchman stands on the platform with his back turned to the gate, looking away into the dark; below him the iron chain hangs loose and one leaf of the gate stands open a hand's width. " + RED, ', people other than the watchman'),
 (36, ['punna', 'madhu'], None, 'love',
  "MS, eye level, 50mm. Light: the clay lamp from frame left. Blocking: PUNNA kneeling at frame right at the old man's head, one hand passing gently over the eyes; TULSI and GAURI watching from frame left in the shadows; the old man's face seen only from above in deep shadow. Quiet zone: the black upper left.",
  "Night in a poor house: a lean man with ash-greyed hands kneels at a dead old man's head and passes one hand gently over his eyes to close them; a woman and a girl watch from the shadows.", ', decay, open eyes visible'),
 (37, ['punna', 'madhu', 'gate'], None, 'dread',
  "WS, low camera, 35mm. Light: Madhu's lamp from frame centre, moonlight. Blocking: PUNNA walking toward us down the lane with the white-wrapped body over his shoulder; MADHU ahead of him with the lamp; on both sides doors opening, faces and torches appearing in doorways. Quiet zone: the night sky.",
  PLACE + " Night in the lane: a lean man walks toward us carrying a white-wrapped body over his shoulder; a carpenter with a small lamp walks ahead of him; on both sides doors are opening, and faces and torches appear in the doorways. " + RED, ''),
 (38, ['punna', 'gate'], 'adult', 'dread',
  "EWS splash, dog height, 24mm. Light: torches from frame right, the lamp from frame left. Blocking: a narrow lane between two black walls; at frame right a knot of MEN with torches and sticks blocking it; at frame left PUNNA with the body on his shoulder; between them in the centre, small and square, SAKSHI facing the torches. Quiet zone: the black walls above.",
  PLACE + " Night in a very narrow lane between two black walls: at one end a knot of townsmen with torches and sticks blocks the way; at the other end a man stands with a white-wrapped body on his shoulder; between them, alone in the middle of the lane, a brown village dog faces the torches. " + RED, ', blood'),
 (39, [], 'adult', 'dread',
  "ECU, dog height, 100mm. Light: torchlight from frame right in her eyes. Blocking: SAKSHI's head at frame left, low, teeth bared, hackles up, torch flame reflected in her eye; at frame right the out-of-focus flame. Quiet zone: the black left edge.",
  "Extreme close-up of a brown village dog's head held low, teeth bared and hackles up, a torch flame reflected in her dark eye; the flame itself out of focus at the edge. " + RED, ', blood, people'),
 (40, ['gate'], None, 'dread',
  "WS silhouette, eye level, 35mm. Light: torches behind the action, so everything is shadow on a wall. Blocking: on a plastered wall at frame centre, the huge black shadows of a man's arm swinging a torch downward and of a dog leaping; the real figures are out of frame. Quiet zone: the black lower third.",
  "On a plastered mud wall at night, only shadows: the huge shadow of a man's arm swinging a torch downward, and the shadow of a dog leaping; sparks in the air; the people and the dog themselves are out of the picture. " + RED, ', blood, people visible, a dog visible'),
 (41, ['madhu', 'punna'], 'burned', 'grief',
  "MS, low camera, 35mm. Light: Madhu's lamp held high at frame centre. Blocking: MADHU at frame centre with the lamp raised high, walking in front of the body; PUNNA behind him with the body on his shoulder; SAKSHI at frame left still standing her ground in the lane, a fresh burn on her RIGHT shoulder, smoke rising from singed fur; the MEN's torches lowered at frame right. Quiet zone: the black above.",
  "Night in a narrow lane: a carpenter raises a small lamp high and walks in front of a man who carries a white-wrapped body on his shoulder; a brown dog with a fresh burn on her right shoulder still stands her ground in the lane; at the edge the townsmen's torches are lowered. " + RED, ', blood'),
 (42, ['punna', 'madhu', 'gate'], 'burned', 'grief',
  "WS, eye level, 35mm, looking out through the gate. Light: torches behind us, the dark road ahead. Blocking: the open gate frames the scene; PUNNA with the body and MADHU with the lamp passing out through it onto the road; SAKSHI last, limping, at frame centre; in the foreground at frame left a man in the lane turned aside, spitting. Quiet zone: the night sky.",
  PLACE + " Night, looking out through the open town gate: a man carrying a white-wrapped body and a carpenter with a lamp pass out onto the dark road; a brown dog follows last, limping; in the foreground a townsman turns aside and spits.", ''),
 (43, ['punna', 'madhu', 'gate'], None, 'calm',
  "WS, low camera, 35mm. Light: first grey dawn behind the pyre. Blocking: PUNNA at frame left building a pyre: thick logs below, thin sticks above; MADHU standing at frame right with his hands hanging; the white-wrapped body on the pyre between them; the town wall far behind. Quiet zone: the pale sky.",
  PLACE + " First grey dawn at the burning ground: a lean man finishes a pyre, thick logs below and thin sticks above, with a white-wrapped body laid on it; a carpenter stands on the other side with his hands hanging.", ''),
 (44, ['punna', 'madhu'], None, 'love',
  "Insert CU, eye level, 85mm. Light: the flame of the stick itself. Blocking: at frame centre a short burning stick passing between two hands: an ash-greyed hand at frame left letting go, a carpenter's calloused hand at frame right taking it; two fingertips touching on the wood. Quiet zone: the black above and below.",
  "Close view of a short burning stick passing from one man's ash-greyed hand to another man's calloused carpenter's hand; for a moment their fingertips touch on the wood. " + RED, ', faces'),
 (45, ['gate'], None, 'grief',
  "EWS splash, low camera, 24mm. Light: the pyre's flames are the light; dawn sky behind. Blocking: the pyre burning at frame centre, flames and a tall column of smoke rising into a bleached dawn sky; two small black figures standing apart on either side of it; the town wall a low black line. Quiet zone: the sky.",
  PLACE + " Dawn: a pyre burns at the river bend, flames and a tall column of smoke rising into a bleached sky; two small black figures stand apart on either side of it. " + RED, ''),
 (46, ['madhu', 'punna'], 'burned', 'grief',
  "WS, eye level, 35mm. Light: low sunrise from frame right across the water. Blocking: MADHU waist-deep in the river at frame left scrubbing his forearm and hand hard; on the bank at frame right PUNNA sitting with his back deliberately turned to the river; SAKSHI lying beside Punna licking her burned shoulder. Quiet zone: the pale sky.",
  "Sunrise at a river: a carpenter stands waist-deep in the water scrubbing his forearm and hand hard; on the bank a lean man sits with his back deliberately turned to him; a brown dog lies beside the man licking a burn on her right shoulder.", ''),
 (47, ['punna'], 'burned', 'love',
  "MS two-shot, eye level, 50mm. Light: morning from frame left. Blocking: KESI at frame centre kneeling, smearing cool grey river mud on SAKSHI's burned RIGHT shoulder; PUNNA at frame right drawing Kesi in against his side with one arm; the hut behind. Quiet zone: the upper right.",
  "Outside a reed hut in the morning: a twelve-year-old girl kneels and smears cool grey river mud on the burn on a brown dog's right shoulder; her father sits beside her and draws her in against his side with one arm.", ', blood'),
 (48, ['reader'], None, 'calm',
  "Insert CU, eye level, 85mm. Light: a shaft of light in an empty hall. Blocking: a bundle of palm-leaf manuscripts tied with cord lying on a low wooden stand in an empty pillared hall, dust in the light. Quiet zone: the black right.",
  "A bundle of palm-leaf manuscripts tied with cord on a low wooden stand in an empty timber-pillared hall, dust hanging in a shaft of light; no people.", ', people, readable letters'),
 (49, ['punna'], 'adult', 'dread',
  "WS, eye level, 35mm. Light: hard midday sun. Blocking: a different, bigger city gate and market street a few centuries later; at frame centre a man in greyish patched cloth (Punna's line, not Punna) entering, striking two pieces of wood together; people stepping aside from him; at frame left in the foreground, seen from behind, a travelling Buddhist monk in a plain ochre robe with a staff and a bundle, watching; a brown dog with a folded left ear at the man's heel. Quiet zone: sky.",
  "A busy market street inside a larger city gate, a few centuries later: a man in a greyish patched wrap enters striking two pieces of wood together as he walks, and the people around him step aside; in the foreground, seen from behind, a travelling Buddhist monk in a plain ochre robe with a staff and a bundle watches; a brown village dog with a folded left ear walks at the man's heel.", ', Punna, the monk\'s face'),
 (50, ['madhu'], 'burned', 'love',
  "MS, dog height, 35mm. Light: low dusk sun from frame left. Blocking: MADHU at frame right sitting on his doorstep with wet hair, staring at nothing; GAURI at frame centre laying a torn flatbread on the step; SAKSHI at frame left reaching for it, the burn on her RIGHT shoulder dark with river mud. Quiet zone: the black upper.",
  "Dusk at a carpenter's doorstep: the carpenter sits with wet hair, staring at nothing; his ten-year-old daughter lays a torn flatbread on the step; a brown dog with a mud-covered burn on her right shoulder reaches for it.", ''),
 (51, ['madhu', 'gate'], 'burned', 'grief',
  "WS, eye level, 35mm, THE LANE LOOKING TOWARD THE GATE. Light: dusk sun behind the gate, long shadows toward us. Blocking: TULSI at frame left standing on her doorstep, one hand on the doorframe, looking down the lane; far down the lane at frame centre-right, small, SAKSHI going out through the gate with a flatbread in her mouth toward the smoke beyond. Quiet zone: the sky above the gate.",
  PLACE + " Dusk, looking down the lane from the carpenter's doorstep toward the town gate: a slim woman stands with one hand on the doorframe looking toward the gate; far down the lane a brown dog with a flatbread in her mouth trots out through the gate toward thin smoke beyond the wall. " + RED, ''),
]

N, P, C = 'narrator', 'people', 'chant'
TEXT = {
 1: [(N, '', "तुमने कभी अपनी चीज़ों की सूची बनाई है? घर, कपड़े, बर्तन, जो कुछ तुम्हारा है?"), (N, '', "इस कथा में कुछ लोगों की सूची किसी और ने बनाई थी। उसमें दो ही चीज़ें थीं।")],
 2: [(N, '', "वह दुबली कुतिया उस शाम धुएँ तक पहुँच गई। धुआँ मुर्दों का था: बस्ती के बाहर, नदी के मोड़ पर, जहाँ हर घर का आख़िरी दिन जलता था।")],
 3: [(N, '', "पीछे, आख़िरी घर का कोना पकड़े, हरि की पोती खड़ी थी। उसके आगे जाने की मनाही थी।"), (P, 'पोती', "साक्षी!")],
 4: [(N, '', "धुएँ के पास टूटी हाँडी लिए एक लड़के ने वह नाम सुना, और कुतिया का एक कान उठते देखा।"), (N, '', "उसने वही नाम पुकारा। कान फिर उठा।")],
 5: [(N, '', "फिर वह वहीं रह गई। उसके पिल्ले धुएँ के पास जन्मे, उनके पिल्ले भी।"), (N, '', "सदियाँ बीतीं। बस्ती क़स्बा बनी, क़स्बे के चारों ओर परकोटा उठा, परकोटे में फाटक लगा। धुएँ के पार हर पीढ़ी में एक कान मुड़ा रहा, और एक ही नाम पुकारा गया।")],
 6: [(N, '', "उन सदियों के पार, उसी घाट पर पुन्ना था।"), (N, '', "क़स्बा उसे नाम से नहीं, काम से जानता था: आख़िरी हाथ। कोई भी मरे, सबसे आख़िर में उसे पुन्ना के हाथ छूते थे।")],
 7: [(N, '', "वह हर मुर्दे की आँखें बंद करता, किसी का भी हो। अपनी घरवाली की भी की थीं, इसी घाट पर, इसी लकड़ी के पास।")],
 8: [(N, '', "उसकी बेटी केसी बारह बरस की थी और गिनती में तेज़: किस चिता में कितनी लकड़ी लगी, किसने पूरा दिया, किसने नहीं।"), (P, 'केसी', "बाबा, कल वाले सेठ के घर से दो कौड़ी कम आईं।"), (N, '', "पुन्ना हँस दिया। मुर्दों से वह हिसाब नहीं करता था।")],
 9: [(N, '', "साक्षी अब जवान थी, उस दुबली कुतिया की न जाने कितनी पीढ़ी बाद की।"), (N, '', "रात को सियार ठंडी होती चिता की ओर आते। वह उनके और राख के बीच खड़ी हो जाती: राख किसी की भी हो।")],
 10: [(N, '', "फाटक केसी के लिए वहीं ख़त्म हो जाता था, जहाँ सड़क की धूल में कोई लकीर नहीं खिंची थी, फिर भी सब जानते थे।"), (N, '', "साक्षी के लिए फाटक कहीं ख़त्म नहीं होता था। वह भीतर जाती, गलियाँ सूँघती, लौट आती।")],
 11: [(N, '', "भीतर बढ़ई माधु की बेटी गौरी उसके गले में लकड़ी की छीलन की माला बाँध देती। शाम को साक्षी लौटती तो मुँह में नदी का कोई चिकना पत्थर होता: केसी का भेजा हुआ।"), (N, '', "दोनों लड़कियों ने एक-दूसरे को कभी पास से नहीं देखा था।")],
 12: [(N, '', "माधु का घर हरि की पोती के घर से कई पीढ़ियाँ आगे था। ताक पर मिट्टी की वही गाड़ी थी, चौखट पर वही पहली रोटी: अब माधु की घरवाली तुलसी रखती थी।"), (N, '', "माधु का बूढ़ा बाप सुक्खू बची हुई लकड़ी घाट भिजवाता था। पुन्ना को चिता सजाना उसी ने सिखाया था: नीचे मोटी लकड़ी, ऊपर पतली।")],
 13: [(N, '', "फिर एक सुबह फाटक पर नगाड़ा बजा।"), (N, '', "राजा की सभा में धर्म की एक किताब पढ़ी जा रही थी। उसके हुक्म फाटक तक पहुँचाने थे।")],
 14: [(N, '', "भीतर, सभा में, श्रुतदेव पढ़ रहे थे: संस्कृत में, सधे हुए सुर में, जैसे उनके घर में पीढ़ियों से पढ़ा जाता था।"), (N, '', "हर हुक्म के साथ उसका कारण भी लिखा था। कारण सभा के लिए थे।")],
 15: [(N, '', "बाहर, फाटक पर, मुनादी वाला सिर्फ़ हुक्म चिल्लाता था, लोगों की बोली में।"), (N, '', "कारण फाटक तक नहीं आते थे।")],
 16: [(N, '', "फाटक के भीतर, भीड़ में सबसे पीछे, शूद्र खड़े थे। माधु ने तुलसी को अपनी बाँह के पीछे कर लिया।"), (N, '', "फाटक के बाहर, जहाँ आवाज़ बस पहुँचती भर थी, घाट वाले।")],
 17: [(C, 'श्रुतदेव', "स्वामी छोड़ दे, तब भी शूद्र दासता से नहीं छूटता; वह उसमें जन्म से है। उसे उससे कौन छुड़ाए?")],
 18: [(P, 'मुनादी वाला', "शूद्र सेवा करेगा! मालिक छोड़ दे, तब भी सेवा करेगा!"), (N, '', "सभा में वह एक प्रश्न था: कौन छुड़ाए? फाटक तक प्रश्न नहीं पहुँचा। सिर्फ़ उसका उत्तर पहुँचा।")],
 19: [(C, 'श्रुतदेव', "पत्नी, पुत्र और दास: इन तीनों का अपना कोई धन नहीं। वे जो कमाएँ, वह उसका है जिसके वे हैं।")],
 20: [(P, 'मुनादी वाला', "औरत, बेटा और दास, इनका अपना कुछ नहीं!"), (N, '', "तुलसी ने माधु की बाँह के पीछे से सुना। औरत, और फिर दास, एक ही साँस में।")],
 21: [(C, 'श्रुतदेव', "जो एक-जन्मा द्विज को कठोर गाली दे, उसकी जीभ काटी जाए; क्योंकि वह नीच से जन्मा है।"), (C, 'श्रुतदेव', "जो घमंड में ब्राह्मणों को उनका धर्म सिखाए, राजा उसके मुँह और कानों में गरम तेल डलवाए।")],
 22: [(P, 'मुनादी वाला', "जो ब्राह्मण को धर्म सिखाए, उसके मुँह में और कानों में गरम तेल!"), (N, '', "बूढ़े सुक्खू का हाथ अपने-आप कान पर चला गया। क्यों, यह वह नहीं जानता था। उसके बाप का भी जाता था।")],
 23: [(N, '', "उस सुबह फाटक पार करने वाली अकेली साक्षी थी।"), (N, '', "वह भीड़ के पैरों के बीच से निकली, सभा की सीढ़ियाँ चढ़ी, और दरवाज़े पर बैठ गई।")],
 24: [(C, 'श्रुतदेव', "चांडालों और श्वपचों के घर गाँव के बाहर हों। उनका धन हो: कुत्ते और गधे।"), (C, 'श्रुतदेव', "मुर्दों के कपड़े उनका वस्त्र, टूटे बर्तन में उनका भोजन, काला लोहा उनका गहना। और वे सदा भटकते रहें।")],
 25: [],
 26: [(N, '', "एक सेवक डंडा लेकर उठा। साक्षी ने दाँत नहीं दिखाए।"), (N, '', "वह खड़ी रही, डंडा खाया, और अपनी चाल से सीढ़ियाँ उतर गई।")],
 27: [(P, 'मुनादी वाला', "चांडाल गाँव के बाहर! उनका धन: कुत्ते और गधे! मुर्दों के कपड़े, टूटे बर्तन, लोहे के गहने!"), (P, 'मुनादी वाला', "और रात को गाँव-शहर में कोई चांडाल नहीं घूमेगा!")],
 28: [(N, '', "केसी गिनती में तेज़ थी। उसने उँगलियों पर गिना।"), (N, '', "दो।")],
 29: [(N, '', "पुन्ना ने फाटक पर कभी मुँह नहीं खोला था। उस दिन उसने एक सवाल पूछा, धीमे, काम की बात की तरह।"), (P, 'पुन्ना', "रात को कोई मरे, तो?"), (P, 'मुनादी वाला', "राजा का हुक्म है।"), (P, 'पुन्ना', "मुर्दा सुबह तक रुकेगा?"), (N, '', "मुनादी वाले ने नगाड़ा उठाया और आगे बढ़ गया।")],
 30: [(N, '', "उसी रात सुक्खू की साँस उखड़ने लगी।"), (P, 'सुक्खू', "पुन्ना... आँखें वही बंद करे। उसके हाथ हल्के हैं।"), (N, '', "फिर वह चला गया, आँखें खोले।")],
 31: [(N, '', "किसी ने वे आँखें बंद नहीं कीं। माधु ने भी नहीं।")],
 32: [(N, '', "माधु फाटक की ओर दौड़ा। गौरी उसके पीछे, नंगे पाँव।")],
 33: [(P, 'माधु', "पुन्ना! बाबा चले गए। तुझे बुलाया है।"), (P, 'पहरेदार', "रात है, माधु। सुबह का हुक्म नहीं सुना?")],
 34: [(N, '', "पुन्ना ने सुबह का हुक्म सुना था। अब उसने यह भी सुना कि एक बूढ़ा आँखें खोले उसकी राह देख रहा है।"), (P, 'पुन्ना', "मुर्दा सुबह तक नहीं रुकता, बाबा।")],
 35: [(N, '', "जिस पहरेदार ने बरसों हर अर्थी इसी फाटक से बाहर जाती देखी थी, उसने उस रात पीठ फेर ली।"), (N, '', "साँकल खुली रह गई।")],
 36: [(N, '', "पुन्ना ने सुक्खू की आँखें बंद कीं, उतने ही हल्के हाथ से, जितने से अपनी घरवाली की की थीं।")],
 37: [(N, '', "वह मुर्दे को कंधे पर लेकर निकला। माधु दीया लिए आगे। गली में दरवाज़े खुलने लगे।"), (P, 'कोई', "चांडाल! रात को! घरों के बीच!")],
 38: [(N, '', "गली संकरी थी। एक ओर एक आदमी, कंधे पर मुर्दा। दूसरी ओर मशालें।"), (N, '', "बीच में साक्षी आकर खड़ी हो गई।")],
 39: [(N, '', "सियारों से वह हर रात लड़ती थी। आदमियों से पहली बार।")],
 40: [(N, '', "एक मशाल नीचे आई।")],
 41: [(N, '', "साक्षी अपनी जगह से नहीं हटी। माधु ने दीया ऊँचा किया और मुर्दे के आगे चलने लगा, जैसे बेटा चलता है।"), (P, 'माधु', "मेरे बाप को जाने दो।")],
 42: [(N, '', "किसी ने रास्ता छोड़ा। किसी ने थूका।"), (N, '', "वे फाटक से बाहर निकले। साक्षी सबसे पीछे, लँगड़ाती हुई।")],
 43: [(N, '', "भोर में पुन्ना ने चिता सजाई: नीचे मोटी लकड़ी, ऊपर पतली, जैसे सुक्खू ने कभी उसे सिखाया था।")],
 44: [(N, '', "आग बेटा देता है। पुन्ना ने जलती लकड़ी माधु की ओर बढ़ाई।"), (N, '', "लकड़ी छोटी थी। उँगलियाँ छू गईं।")],
 45: [(N, '', "माधु ने आग दी। धुआँ उठा, नदी के उसी मोड़ से, जहाँ सदियों पहले एक दुबली कुतिया ने उसे पहली बार देखा था।")],
 46: [(N, '', "फिर माधु नदी में उतरा और अपनी कलाई रगड़ने लगा: वहीं, जहाँ उँगलियाँ छुई थीं। उसने बहुत देर रगड़ा।"), (N, '', "पुन्ना किनारे बैठा रहा, नदी की ओर पीठ करके, ताकि माधु को यह न लगे कि कोई देख रहा है।")],
 47: [(N, '', "केसी ने साक्षी के जले कंधे पर नदी की ठंडी मिट्टी लीपी।"), (P, 'केसी', "बाबा, उस सूची में कुत्ते थे, गधे थे। हम कहाँ थे?"), (N, '', "पुन्ना ने उत्तर नहीं दिया। उसने उसे अपनी ओर खींच लिया।")],
 48: [(N, '', "यह किताब मनुस्मृति है। विद्वान इसे ईसा के बाद की दूसरी-तीसरी सदी में रखते हैं; बाबासाहेब आंबेडकर इसे 185 ई.पू. के बाद का मानते थे।"), (N, '', "गौतम के सूत्र की तरह यह भी विधान है, अभिलेख नहीं। पर इस बार एक गवाह आया।")],
 49: [(N, '', "सौ-दो सौ बरस बाद चीन से एक भिक्षु आया, फ़ाहियान। उसने लिखा: चांडाल दूसरों से अलग रहते हैं; शहर के फाटक या बाज़ार में घुसते हुए लकड़ी बजाते हैं, ताकि लोग जान लें और उनसे बचें।"), (N, '', "जो सभा में पढ़ा गया था, अब वह गली में सुनाई देता था।")],
 50: [(N, '', "शाम को माधु गीले बालों में चौखट पर बैठा रहा। गौरी ने पहली रोटी रखी।"), (N, '', "जली हुई साक्षी फाटक से आई, रोटी उठाई, और धुएँ की ओर लौट गई।")],
 51: [(N, '', "तुलसी देर तक चौखट पर खड़ी रही, फाटक की ओर देखती। सुबह उसने भी एक सूची सुनी थी।"), (N, '', "तुम अपनी सूची ख़ुद बनाते हो। उनकी सूचियाँ फाटक पर चिल्लाकर सुनाई गई थीं।")],
}

INV = 'यह दृश्य और इसके संवाद हमारी रचना हैं।'
URL_M8 = 'https://sacred-texts.com/hin/manu/manu08.htm'
URL_M10 = 'https://sacred-texts.com/hin/manu/manu10.htm'
M414 = {'id': 'manu-buhler1886', 'loc': 'VIII.413–414, पृ. 326', 'url': URL_M8}
M416 = {'id': 'manu-buhler1886', 'loc': 'VIII.416, पृ. 326', 'url': URL_M8}
M272 = {'id': 'manu-buhler1886', 'loc': 'VIII.270–272, पृ. 302', 'url': URL_M8}
M51 = {'id': 'manu-buhler1886', 'loc': 'X.51–52, पृ. 414', 'url': URL_M10}
M54 = {'id': 'manu-buhler1886', 'loc': 'X.53–54, पृ. 414', 'url': URL_M10}
O272 = {'id': 'olivelle2005', 'loc': '8.272, पृ. 182'}
O51 = {'id': 'olivelle2005', 'loc': '10.51–52, पृ. 210'}
ODATE = {'id': 'olivelle2005', 'loc': 'भूमिका, पृ. 25 (तारीख़)'}
B3D = {'id': 'baws3', 'loc': 'Revolution and Counter-Revolution in Ancient India, पृ. 240: मनुस्मृति ‘after 185 B.C.’'}
B7P = {'id': 'baws7', 'loc': 'Who Were the Shudras?, पृ. 54–55 (मनु 8.270–272 का उद्धरण), पृ. 200 (मनु 10.51: ‘their wealth (shall be) dogs and donkeys’)'}
FAX = {'id': 'fahien-legge', 'loc': 'अध्याय XVI, पृ. 43', 'url': 'https://www.gutenberg.org/files/2124/2124-h/2124-h.htm'}

META = {
 1: (['documented-prescribed', 'invented'], [M51], 'जिस सूची की बात है, वह मनुस्मृति 10.51 की है: चांडालों और श्वपचों का धन ‘कुत्ते और गधे’ (ब्यूलर, 1886)। कथा के पात्र और दृश्य हमारी रचना हैं।'),
 3: (['invented'], [], 'हरि की पोती एपिसोड 3 से आई है; यह दृश्य, और नाम का धुएँ के पार पहुँचना, कथा की डोर है, कोई ऐतिहासिक दावा नहीं।'),
 5: (['invented'], [], 'सदियों का यह सिलसिला कथा की डोर है। कोई जाति किसी प्राचीन समूह से निकली, ऐसा कोई दावा यहाँ नहीं है।'),
 6: (['invented'], [], 'पुन्ना, उसका घाट और ‘आख़िरी हाथ’ नाम हमारी रचना हैं।'),
 13: (['invented'], [], 'किसी राजा ने मनुस्मृति की ऐसी मुनादी करवाई, इसका कोई अभिलेख हमें नहीं मिलता। सभा और फाटक के दो पाठ हमारी रचना हैं: किताब के हुक्म कैसे लोगों तक बिना कारण के पहुँचते, यह दिखाने के लिए।'),
 14: (['invented'], [], 'श्रुतदेव हमारी रचना हैं। वह खलनायक नहीं, एक पाठ करने वाले विद्वान हैं।'),
 17: (['documented-prescribed'], [M414], 'मनुस्मृति 8.414 (ब्यूलर, 1886, पृ. 326): ‘A Sudra, though emancipated by his master, is not released from servitude; since that is innate in him, who can set him free from it?’ हिंदी भावानुवाद हमारा है।'),
 18: (['documented-prescribed', 'invented'], [M414], 'मनुस्मृति 8.413–414 (ब्यूलर, पृ. 326)। मुनादी के शब्द हमारे हैं।'),
 19: (['documented-prescribed'], [M416], 'मनुस्मृति 8.416 (ब्यूलर, 1886, पृ. 326): ‘A wife, a son, and a slave, these three are declared to have no property; the wealth which they earn is (acquired) for him to whom they belong.’ हिंदी भावानुवाद हमारा है।'),
 20: (['documented-prescribed', 'invented'], [M416], 'मनुस्मृति 8.416 (ब्यूलर, पृ. 326)। तुलसी और मुनादी के शब्द हमारी रचना हैं।'),
 21: (['documented-prescribed'], [M272, O272, B7P], 'मनुस्मृति 8.270 (जीभ काटी जाए, ‘for he is of low origin’) और 8.272 (‘the king shall cause hot oil to be poured into his mouth and into his ears’): ब्यूलर, 1886, पृ. 302; ओलिवेल, 2005, पृ. 182। ये विधान हैं; इन्हें किसी पर लागू किए जाने का अभिलेख हमें नहीं मिलता। बाबासाहेब ने इन्हें ‘Who Were the Shudras?’ में एक साथ उद्धृत किया (खंड 7, पृ. 54–55)।'),
 22: (['documented-prescribed', 'invented'], [M272], 'मनुस्मृति 8.272 (ब्यूलर, पृ. 302)। सुक्खू का कान पर हाथ एपिसोड 3 के पिघली लाख वाले विधान की गूँज है, हमारी रचना।'),
 24: (['documented-prescribed'], [M51, O51, B7P], 'मनुस्मृति 10.51–52 (ब्यूलर, 1886, पृ. 414): ‘the dwellings of Kandalas and Svapakas shall be outside the village … and their wealth (shall be) dogs and donkeys’; मुर्दों के कपड़े, टूटे बर्तन, काला लोहा, सदा भटकना। ओलिवेल (2005, पृ. 210): ‘Their property consists of dogs and donkeys.’ यह नियम चांडाल और श्वपच के लिए है, शूद्र के लिए नहीं। हिंदी भावानुवाद हमारा है।'),
 25: (['invented'], [], INV),
 27: (['documented-prescribed', 'invented'], [M51, M54], 'मनुस्मृति 10.51–52 और 10.54 (रात को गाँवों और नगरों में न घूमें): ब्यूलर, पृ. 414। मुनादी के शब्द हमारे हैं।'),
 28: (['documented-prescribed', 'invented'], [M51], 'मनुस्मृति 10.51 (ब्यूलर, पृ. 414)। केसी की गिनती हमारी रचना है।'),
 29: (['documented-prescribed', 'invented'], [M54], 'रात वाला नियम मनुस्मृति 10.54 का है (ब्यूलर, पृ. 414)। पुन्ना का सवाल हमारी रचना है।'),
 33: (['documented-prescribed', 'invented'], [M54], 'रात का नियम: मनुस्मृति 10.54 (ब्यूलर, पृ. 414)। यह रात और इसकी घटनाएँ हमारी रचना हैं।'),
 38: (['invented'], [], 'गली की यह रात हमारी रचना है। हिंसा दिखाई नहीं गई, उसका निशान दिखाया गया है।'),
 46: (['documented-prescribed', 'inferred', 'invented'], [M54], 'मनुस्मृति 10.53 (ब्यूलर, पृ. 414): धर्म का पालन करने वाला उनसे मेल-जोल न रखे। माधु का कलाई धोना हमारी रचना है; छूने के बाद धुलने का भाव उसी नियम से निकाला गया है।'),
 47: (['documented-prescribed', 'invented'], [M51], 'मनुस्मृति 10.51 की सूची में चांडालों का धन ‘कुत्ते और गधे’ है। केसी का सवाल हमारी रचना है।'),
 48: (['documented-text', 'inferred'], [ODATE, B3D], 'तारीख़: ओलिवेल (2005, पृ. 25) मनुस्मृति को ईसा के बाद दूसरी-तीसरी सदी में रखते हैं। बाबासाहेब का पाठ: ‘after 185 B.C.’ (खंड 3, पृ. 240)। दोनों तारीख़ें हम खुलकर देते हैं; कथा ओलिवेल की तारीख़ पर चलती है।'),
 49: (['documented-observed'], [FAX], 'फ़ाहियान (यात्रा लगभग 399–414 ई.), लेग का अनुवाद, 1886, अध्याय XVI, पृ. 43: चांडाल ‘live apart from others’, और शहर के फाटक या बाज़ार में घुसते हुए लकड़ी बजाते हैं ‘so that men know and avoid them’। यह किसी यात्री की देखी हुई बात है। चित्र का भिक्षु पीछे से दिखाया गया है; दृश्य हमारी रचना है।'),
 51: (['documented-prescribed', 'invented'], [M416], 'तुलसी ने सुबह जो सूची सुनी, वह मनुस्मृति 8.416 की है (ब्यूलर, पृ. 326)। यह कथा एपिसोड 5 में आगे बढ़ती है।'),
}

NEG = L.NEG
SHEET_CANVAS = ('Canvas: a 3:2 landscape image (1536 x 1024 pixels). A reference sheet, not a scene: plain dark charcoal-grey ground, evenly lit by one soft light '
                '(the core hard-light rule is relaxed for sheets), no text, no labels, no frames.')


def pid(n):
    return f's1e04-p{n:02d}'


DOG = {
    'young': 'In this picture Sakshi is a thin YOUNG adult of about two years, lean and long-legged (the same dog who left the town at the end of Episode 3); her marks are the same: LEFT ear folded, RIGHT ear up, pale cream LEFT front foot, kinked tail tip.',
    'adult': 'In this picture Sakshi is a healthy, strong ADULT of about four years (a descendant, identical in look): alert, muscular, a fighter; her marks are the same: LEFT ear folded, RIGHT ear up, pale cream LEFT front foot, kinked tail tip.',
    'burned': 'In this picture Sakshi is a healthy ADULT with a FRESH BURN on her RIGHT SHOULDER: a dark, singed, hairless patch the size of a palm (no blood, no open wound), later smeared with grey river mud; she favours that leg a little. Her marks are the same: LEFT ear folded, RIGHT ear up, pale cream LEFT front foot, kinked tail tip. The burn is on the RIGHT shoulder only; do not mirror it.',
}

SHEETS = [
 ('punna', 'Ref sheet: Punna and Kesi', ['style-s1'],
  'Two standing figures side by side, front view, same scale (the girl smaller), on a plain ground: (left) PUNNA, (right) KESI; above them, a head-and-shoulders close-up of Punna and of Kesi; at the right edge, a small study of Punna\'s big ash-greyed hands.',
  [CH['punna'], CH['kesi']], 'Punna or Kesi is in {n} of the 51 pictures: the burner called "the last hands" and his daughter who counts.'),
 ('madhu', 'Ref sheet: Madhu, Tulsi, Gauri and Sukhu', ['style-s1'],
  'Four standing figures in a row, front view, same scale (the girl smaller), on a plain ground: (left) old SUKHU, (second) MADHU, (third) TULSI, (right) GAURI; above them, head-and-shoulders close-ups of Madhu and Tulsi.',
  [CH['sukhu'], CH['madhu'], CH['tulsi'], CH['gauri']], "The carpenter's family is in {n} pictures."),
 ('reader', 'Ref sheet: Shrutadeva, the herald, the king', ['style-s1'],
  'Three figures on a plain ground: (left) SHRUTADEVA standing, front view, holding palm-leaf manuscripts; (centre) the HERALD standing, front view, with his drum; (right) the KING seated on a low plain wooden seat, seen ONLY from behind; above them, a head-and-shoulders close-up of Shrutadeva.',
  [CH['reader'], CH['herald'], CH['king']], 'The hall and the gate reading depend on it: {n} pictures.'),
 ('gate', 'Location sheet: the walled town, the gate, the burning ground', ['style-s1'],
  'A location sheet in three panels side by side: (left) the timber town gate in the mud-brick wall seen from the road outside, with the watch-platform and torch bracket; (centre) the lane inside running straight from the gate, the carpenter\'s workshop on its LEFT, the plain pillared assembly hall with three steps on its RIGHT; (right) the burning ground at the river bend outside the wall: ash platforms, stacked firewood, reed-and-mud huts, a tethered donkey.',
  [PLACE], 'The place is in {n} of the 51 pictures; the carpenter\'s house is always on the LEFT of the lane and the hall on the RIGHT, seen from the gate.'),
]

REF_DESC = {
    'punna': 'character sheet: copy the identity of this burner and his daughter; ignore its layout',
    'madhu': "character sheet: copy the identity of the carpenter's family (old father, carpenter, wife, daughter); ignore its layout",
    'reader': 'character sheet: copy the identity of the learned reciter and the herald, and the king seen only from behind; ignore its layout',
    'gate': 'location sheet: copy the town gate, the lane with the workshop on the left and the hall on the right, and the burning ground; ignore its layout and viewpoint',
    'hari': "character sheet from Episode 3: copy ONLY the granddaughter (the girl of seven with two plaits); ignore everyone else and the layout",
    'cart': 'the small mended clay toy cart from Episode 1: copy this cart exactly, its shape and the thick patched joint of its wheel',
    'sakshi': 'Sakshi at three ages: copy her anatomy and her three marks exactly at the age shown in the scene; ignore its layout',
    'style-s1': L.REF['style-s1'],
    'sakshi-s1-turn': L.REF['sakshi-s1-turn'],
}
for k in ('punna', 'madhu', 'reader', 'gate', 'hari', 'cart', 'sakshi'):
    REF_DESC['ref-' + k] = REF_DESC[k]

# who appears (for the "Who is in it" line)
CAST = {
    3: ['granddaughter'], 4: ['boy'], 6: ['punna'], 7: ['punna'], 8: ['kesi', 'punna'], 10: ['kesi', 'watch'], 11: ['gauri'],
    12: ['tulsi', 'sukhu', 'madhu'], 13: ['herald'], 14: ['reader', 'king'], 15: ['herald'], 16: ['madhu', 'tulsi', 'gauri', 'sukhu', 'punna', 'kesi'],
    17: ['reader'], 18: ['herald', 'sukhu', 'madhu'], 19: [], 20: ['tulsi'], 21: ['reader'], 22: ['sukhu'], 23: ['reader'], 24: ['reader'], 25: ['reader'],
    27: ['herald'], 28: ['kesi'], 29: ['punna', 'herald'], 30: ['sukhu', 'madhu'], 31: ['madhu', 'tulsi', 'gauri'], 32: ['madhu', 'gauri'],
    33: ['punna', 'kesi', 'madhu', 'watch'], 34: ['punna'], 35: ['watch'], 36: ['punna', 'tulsi', 'gauri'], 37: ['punna', 'madhu', 'men'],
    38: ['punna', 'men'], 40: [], 41: ['madhu', 'punna', 'men'], 42: ['punna', 'madhu', 'men'], 43: ['punna', 'madhu'], 44: [],
    46: ['madhu', 'punna'], 47: ['kesi', 'punna'], 50: ['madhu', 'gauri'], 51: ['tulsi'],
}


def attach_text(att):
    if not att:
        return '', 'nothing'
    lines = ['Attach these images to the chat, in this order:']
    for i, a in enumerate(att, 1):
        lines.append(f'Image {i}: {a}.png, {REF_DESC.get(a, "reference")}.')
    return '\n'.join(lines) + '\n\n', ', '.join(a + '.png' for a in att)


def build_panel(p):
    n, refs, dog, emo, cam, scene, neg = p
    att = ['style-s1']
    if dog:
        att.append('ref-sakshi')
    att += ['ref-' + r for r in refs]
    if len(att) > 4:
        att = [a for a in att if a != 'style-s1']
    if len(att) > 4:
        raise SystemExit(f'panel {n}: more than 4 attachments: {att}')
    head, att_txt = attach_text(att)
    cast = [CH[k] for k in CAST.get(n, [])]
    parts = [L.CORE, L.MANNER['s1'], L.CANVAS, 'Camera: ' + cam, 'Scene: ' + scene]
    if cast:
        parts.append('Who is in it (match the attached sheets): ' + '; '.join(cast) + '.')
    parts.append(CLOTH)
    if dog:
        parts += [L.SAKSHI, DOG[dog]]
        negs = NEG + L.NEG_DOG + NEGX + neg + '.'
    else:
        negs = NEG + NEGX + neg + '.'
    parts.append(negs)
    return att, att_txt, head + '\n\n'.join(parts)


def words(n):
    return ' '.join(('C: ' if v == C else 'B: ' if v == P else 'T: ') + (w + ' ' if w and v != N else '') + t for v, w, t in TEXT[n]) or '(silence)'


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob('*.md'):
        f.unlink()
    items = []
    counts = {}
    for p in PANELS:
        for a in build_panel(p)[0]:
            counts[a] = counts.get(a, 0) + 1
    for sid, title, att0, spec_, descs, why in SHEETS:
        why = why.format(n=counts.get('ref-' + sid, 0))
        att = list(att0)
        head, att_txt = attach_text(att)
        parts = [L.CORE, L.MANNER['s1'], SHEET_CANVAS, 'Reference sheet: ' + spec_]
        parts.append('The subjects: ' + ' '.join(d + '.' for d in descs) + (' Fictional people, painted as real faces, never idealised.' if sid != 'gate' else ''))
        if sid == 'gate':
            negs = NEG + ', people, any dog or animal other than the donkey, temples, palaces, towers, swords, modern objects.'
        else:
            parts.append(CLOTH)
            negs = NEG + ', any dog or animal, scenery, props other than described, gold, swords, modern objects.'
        parts.append(negs)
        body = head + '\n\n'.join(parts)
        name = 'ref-' + sid
        md = (f'# {title}\n\nSave as `{name}.png` (rename exactly; later prompts attach it).\n\n'
              f'New ChatGPT chat, outside any Project. Attach the images below, then copy the whole block (copy button) and paste it.\n\n'
              f'**Attach:** {att_txt}\n\n**Why this image:** {why}\n\n## Prompt\n```text\n{body}\n```\n')
        (OUT / f'{name}.md').write_text(md)
        items.append((name, att, title))
    for p in PANELS:
        n = p[0]
        att, att_txt, body = build_panel(p)
        name = pid(n)
        title = f'Ep 4, panel {n:02d} ({ACTS[act_of(n)]}, {p[3]})'
        md = (f'# Ep 4, panel {n:02d}: {ACTS[act_of(n)]} ({p[3]})\n\nSave as `{name}.png` (keep ChatGPT\'s file name; the ingest script renames by generation time).\n\n'
              f'New ChatGPT chat, outside any Project. Attach the images below, then copy the whole block (copy button) and paste it.\n\n'
              f'**Attach:** {att_txt}\n\n**Planned words (for context, not part of the prompt):** {words(n)}\n\n## Prompt\n```text\n{body}\n```\n')
        (OUT / f'{name}.md').write_text(md)
        items.append((name, att, title))
    order = plan(items, EXISTING)
    order = [d for d in order if d['role'] == 'ref'] + sorted((d for d in order if d['role'] == 'leaf'), key=lambda d: d['id'])
    write_manifest(OUT / 'manifest.json', 'art-inbox/s1e04', order, EXISTING)
    (OUT / 'README.md').write_text(INTRO + '<!-- table -->\n' + readme_table(order, EXISTING))
    plan_md()
    print(f'Wrote {len(items)} prompts ({len(SHEETS)} sheets + {len(PANELS)} panels), manifest and README to {OUT.relative_to(ROOT)}')


INTRO = """# Episode 4 image pack: 4 reference sheets + 51 panels

Plan: [`story/s1/ep04/PLAN-v2.md`](../../../story/s1/ep04/PLAN-v2.md). Prompts are generated by `tools/build-ep04-pack.py`; edit that file, not the prompts. Same approved looks-v4 S1 core as Episodes 1-3.

**You need on hand (already made):** `style-s1.png`, `sakshi-s1-turn.png` (in `app/public/art/showcase/` on the preview branch), `ref-sakshi.png` and `ref-cart.png` from Episode 1, and `ref-hari.png` from the Episode 3 pack (used once, panel 3, for Hari's granddaughter).

**How:** make them in table order, **a new ChatGPT chat for each**, attaching what the row says. **Rows 1-4 are the new reference sheets: rename each one exactly as the row says**, because later prompts attach them. The rest are panels: **keep ChatGPT's file names**, in table order.

**Every panel with Sakshi attaches `ref-sakshi.png` and carries her description** (checked by `tools/check-prompt-refs.py`). Check every Sakshi: LEFT ear folded, RIGHT ear up, pale LEFT front foot, kinked tail tip. She is a thin YOUNG dog in panels 1, 2 and 4; a strong ADULT from panel 5; **burned on her RIGHT shoulder from panel 41 on** (no blood; mud on it from 47).

**The red:** open fire is the only red (pyres, torches, Punna's fire-pot). Keep every other red out. **Violence is never on screen:** panel 40 is shadows only; 26 shows the servant with the stick lowered, after.

"""

PLAN_HEAD = """# Ep 4 plan v2: Their Wealth (Season 1 climax)

Status: written 2026-12-13, for the user's review on the preview. Plan, image pack (4 sheets + 51 panels) and the full Hindi text (`pages.json`, checked by `tools/fact-gate.mjs`) are written the Ep 1-3 way. Title **उनका धन / Their Wealth**. The old Ep 4 map (`seasons/s1/ep04.md`: Manu read verse by verse, a clerk, a family's day, Faxian page) is **replaced by one story**.

Voice (as Ep 1-3): an unnamed teller who speaks to you (तुम) at the opening and the close, never says मैं, leads with narration; spoken bubbles only where the words are the event; verses are `chant` lines in the hall. Sakshi never speaks.

## The one story
Ep 3's thin young dog reaches the smoke of the burning ground outside the town; Hari's granddaughter calls her name from the last house and a burner's boy hears it. Centuries pass in one panel. In the time of Manu (Olivelle: 2nd-3rd c. CE) **Punna**, the corpse-burner the town calls "the last hands", lives outside the new town wall with his daughter **Kesi**, a donkey and Sakshi, a fighter who keeps jackals off the ashes. Inside, the carpenter **Madhu** of Hari's line, his wife **Tulsi**, daughter **Gauri** and old father **Sukhu**, who once taught Punna to stack a pyre. One morning the king's assembly hears a law book recited in Sanskrit by the learned **Shrutadeva**, while at the gate a herald shouts only the orders, never the reasons. Sakshi walks into the hall and sits in the doorway as the verse that names her as Chandala "wealth" is read. Kesi counts: two. Punna asks the herald one practical question: "and if someone dies at night?" That night Sukhu dies asking for Punna's hands. Punna enters the town after dark; the lane stops him with torches; Sakshi holds the lane and is burned; Madhu walks ahead of the body "as a son walks". At dawn the two men's fingers touch on the burning stick; then Madhu scrubs his wrist in the river and Punna turns his back so he need not be seen. The honest panels give Manu's date both ways and the witness who came: Faxian saw the Chandalas strike wood at the gate. Gauri lays the first roti; the burned dog carries it out to the smoke; Tulsi stands at the door, holding the list she heard that morning (hook to Ep 5).

## Feeling
| Ep | Feeling | Shape |
|---|---|---|
| 1 | Wonder, love, grief | A wide ring: a lane and a city |
| 2 | Cold dread | An outsider at the fire |
| 3 | Held breath, then a tender horror | One lane, one wall, one hole |
| **4** | **Slow-burning anger, then dignity** | Two readings of one law (hall and gate), one night, one fire; the man the law puts lowest is the one who keeps everyone's last duty |

Why this is the climax: Ep 2 is a hymn, Ep 3 a rule nobody is seen to enforce, Ep 4 the whole code read aloud and, for the first time in the season, a **witness who saw it practised** (Faxian). The season's anger peaks here, and the first act of defiance (Punna walking in at night, Sakshi holding the lane) costs something real.

## Cast and what each wants
| Who | Background (tag) | Wants |
|---|---|---|
| **Punna**, about 40 | Chandala corpse-burner, "the last hands"; burned his own wife on this ground (invented) | to do his work with care, for anyone |
| **Kesi**, 12 | his daughter, quick at counting (invented) | to know where she is in the count |
| **Sakshi**, adult | the line's fighter; keeps jackals off the ashes; crosses the gate freely (invented line) | to stand between |
| **Madhu**, about 35 | carpenter of Hari's line (invented; thread) | to be a son to his father, and safe |
| **Tulsi**, about 30 | keeps the first roti; held behind his arm at the gate (invented; Ep 5 opens on her) | to hear |
| **Gauri**, 10 | ties wood-shaving garlands on Sakshi for Kesi (invented; Ep 5's lead) | her unseen friend |
| **Sukhu**, about 70 | taught Punna to stack a pyre (invented) | Punna's hands on his eyes |
| **Shrutadeva**, about 50 | learned reciter in the king's hall; no villain, a trained voice (invented) | to read it right |
| **the herald** | shouts the orders, not the reasons (invented) | to be done by noon |

## The four acts
1. **Beyond the smoke** (panels 1-12): the hand-off from Ep 3; the name crosses the open ground; centuries in a frieze; the last hands; Kesi's counting; Sakshi and the jackals; the gate that ends for Kesi and not for the dog; two girls who have never seen each other close; Sukhu's lesson. *Wonder to warmth.*
2. **Two readings** (13-29): the drum; the hall and the gate cross-cut verse by verse (8.414, 8.416, 8.270-272, 10.51-52, 10.54); Sukhu's hand goes to his ear; Sakshi sits in the hall door at 10.51; the eye to eye; the stick; Kesi counts "two"; Punna's question. *Cold to burning.*
3. **The night** (30-42): Sukhu dies with open eyes; the shut gate; the watchman turns his back; Punna closes the eyes; the lane, the torches, Sakshi holds; one torch comes down (shadows only); "let my father go"; spit; out through the gate. *Fury.*
4. **The ash** (43-51): the pyre built Sukhu's way; fingers on the stick; the smoke from the same bend; the wrist scrubbed and the back turned; "where were we?"; the honest panels (date both ways; Faxian); the first roti carried out; Tulsi at the door. *Dignity, and a held breath for Ep 5.*

## Rules for the writing (applied)
- Every spoken exchange is introduced by the teller before anyone speaks; the verses are only ever in the hall, the orders only at the gate.
- ओज only at panels 2, 38, 45, 49; the one compression of time is panel 5 ("सदियाँ बीतीं") and the flash-forward of panel 49 (Faxian).
- **No narrator comment after Manu 10.51** (season emotional design): panel 24 is the verse alone, 25 is silence.
- No villain: Shrutadeva reads; the herald shouts; the men of the lane are afraid; the watchman turns his back. The law is the cruelty.
- Violence is implied, aftermath shown: the torch is a shadow (40), the burn is seen after (41).
- No punishment from the book is carried out on anyone; the harm in the story comes from people acting on what they were told.

## Panel list
Linked prompts below. Image numbers match the pack: panel N is `s1e04-pNN`.

"""

PLAN_TAIL = """
## Image plan
- 4 new reference sheets first (Punna and Kesi; the carpenter's family; Shrutadeva, the herald, the king from behind; the gate, lane, hall and burning ground), then 51 panels. Reused: `style-s1`, `ref-sakshi`, `ref-cart` (Ep 1), `ref-hari` (Ep 3, panel 3 only). Index with a link for every prompt: [`style/prompt-pack/ep04/README.md`](../../../style/prompt-pack/ep04/README.md).
- Camera: from the gate, the carpenter's house is always on the LEFT of the lane and the hall on the RIGHT. Fire is the one red (pyres, torches, fire-pot).
- Sakshi appears in {dogn} of the 51 panels; young in 1, 2, 4; burned on the RIGHT shoulder from 41 (in Ep 5 a pale hairless scar there).

## Decisions I made (shout if you disagree)
1. **Two readings.** The verses are recited in Sanskrit in the hall; the gate gets only the orders. Manu itself keeps the sacred law from Shudras (Ep 5 quotes that verse), so the people it governs hear the commands without the reasons.
2. **Faxian is the season's turn**: after a rule nobody is seen to enforce (Ep 3), here a traveller writes down that he saw it practised. He is about two centuries after the story, so he is a flash-forward panel, like Madhava in Ep 3.
3. **Sakshi is burned, not killed.** S1's one Sakshi death stays in Ep 3; Ep 4's cost is a burn on her right shoulder that becomes Ep 5's scar.
4. **The 8.416 line (wife, son, slave)** is read at the gate so that Ep 5 can open on Tulsi, who heard it (agreed with the Ep 5 thread).
5. **Hari's line** carries on in the carpenter's house (cart on the shelf, first roti, the hand to the ear), and the old fear of the ear passes from Ep 3 without a word.
6. The scene of the reading at a town gate is invented: there is no record of a king proclaiming this book; the panel note says so.
"""


def plan_md():
    rows = ['| # | Act | Emotion | Shot (camera) | Picture | Words planned (T = teller, B = spoken, C = verse) |', '|---|---|---|---|---|---|']
    for p in PANELS:
        n, refs, dog, emo, cam, scene, neg = p
        short = scene.replace(PLACE + ' ', '')[:150].rsplit(' ', 1)[0].replace('|', '/') + '...'
        rows.append(f'| {n:02d} | {ACTS[act_of(n)]} | {emo} | {cam.split(".")[0]} | [{pid(n)}](../../../style/prompt-pack/ep04/{pid(n)}.md): {short} | {words(n).replace("|", "/")} |')
    PLANF.write_text(PLAN_HEAD + '\n'.join(rows) + '\n' + PLAN_TAIL.replace('{dogn}', str(sum(1 for q in PANELS if q[2]))))


def write_pages():
    pages = []
    counter = {}
    for p in PANELS:
        n, refs, dog, emo, cam, scene, neg = p
        act = act_of(n)
        counter[act] = counter.get(act, 0) + 1
        lines = TEXT[n]
        tags, srcs, note = META.get(n, (['invented'], [], INV))
        page = {'id': f'p{n:02d}', 'scene': f'{act}.{counter[act]}', 'kind': 'scene' if lines else 'silence',
                'text': [t for _, _, t in lines], 'voices': [v for v, _, _ in lines], 'who': [w for _, w, _ in lines],
                'brief': cam.split('.')[0] + ': ' + scene.replace(PLACE + ' ', '')[:170],
                'image': 'none', 'tags': tags, 'sources': srcs, 'note': note}
        pages.append(page)
    (EDIR / 'pages.json').write_text(json.dumps({'pages': pages}, ensure_ascii=False, indent=1) + '\n')
    (EDIR / 'images.json').write_text(json.dumps({'_readme': 'Image plan. Panels are generated from style/prompt-pack/ep04 and ingested by tools/ingest-art.py, which adds each entry here.', 'images': {}}, ensure_ascii=False, indent=1) + '\n')
    ep = json.loads((EDIR / 'episode.json').read_text())
    ep.update({'title': 'उनका धन', 'titleEn': 'Their Wealth', 'dates': 'मनुस्मृति का दौर: ईसा के बाद दूसरी-तीसरी सदी (ओलिवेल); गंगा के मैदान का एक परकोटे वाला क़स्बा',
               'status': 'draft-v2-for-review', 'sourcesAudited': True})
    ep['sourcesPage'] = {
        'heading': 'स्रोत और टिप्पणियाँ',
        'notes': [
            'पुन्ना, केसी, माधु, तुलसी, गौरी, सुक्खू, श्रुतदेव, मुनादी वाला, पहरेदार, क़स्बा, घाट और सारे संवाद हमारी रचना हैं (invented)। मिट्टी की गाड़ी, ‘पहली रोटी’, हरि की पोती और ‘साक्षी’ एपिसोड 1–3 से आई कथा की डोर हैं, कोई ऐतिहासिक दावा नहीं। किसी राजा ने इस किताब की मुनादी करवाई, इसका अभिलेख हमें नहीं मिलता: सभा और फाटक के दो पाठ हमारी रचना हैं।',
            'सभा में पढ़ी गई पंक्तियाँ मनुस्मृति की हैं, ब्यूलर के अनुवाद (1886) से: 8.413–414 और 8.416 (पृ. 326), 8.270–272 (पृ. 302), 10.51–54 (पृ. 414)। 8.272 और 10.51–52 ओलिवेल के अनुवाद (2005, पृ. 182, 210) से भी मिलाई गईं। हिंदी भावानुवाद हमारे हैं। 10.51–54 चांडाल और श्वपच के लिए है, शूद्र के लिए नहीं; 8.413–414 और 8.270–272 शूद्र के लिए।',
            'ये पंक्तियाँ विधान हैं: इनमें लिखा है कि क्या किया जाए, यह नहीं कि किसी के साथ किया गया। कथा में भी किताब का कोई दंड किसी पर लागू नहीं होता; गली की रात की हिंसा लोगों की है, और वह दिखाई नहीं गई, उसका निशान दिखाया गया है।',
            'तारीख़: ओलिवेल (2005, भूमिका, पृ. 25) मनुस्मृति को ईसा के बाद दूसरी-तीसरी सदी में रखते हैं; कथा इसी पर चलती है। बाबासाहेब आंबेडकर का पाठ इससे पहले का है: ‘after 185 B.C.’ (खंड 3, पृ. 240)।',
            'बाबासाहेब ने शूद्रों से जुड़े दंड-विधान ‘Who Were the Shudras?’ में एक साथ रखे (खंड 7, पृ. 54–55 पर 8.270–272) और 10.51 को उद्धृत किया (खंड 7, पृ. 200)। उनके दिए श्लोक-अंक कहीं-कहीं ब्यूलर से अलग हैं; हम ब्यूलर के अंक देते हैं।',
            'गवाह: फ़ाहियान, चीनी बौद्ध भिक्षु, जिसकी यात्रा लगभग 399–414 ई. की है। लेग के अनुवाद (1886), अध्याय XVI, पृ. 43 में: चांडाल ‘live apart from others’ और शहर के फाटक या बाज़ार में घुसते हुए लकड़ी बजाते हैं ‘so that men know and avoid them’। यह मनुस्मृति के कुछ सदी बाद की देखी हुई बात है, कथा के समय की नहीं।',
            'साक्षी का जला कंधा एपिसोड 5 तक एक निशान बनकर रहता है। तुलसी ने जो सूची सुनी, उसकी कथा एपिसोड 5 में है।',
        ],
        'refs': [dict(M414), dict(M416), dict(M272), dict(M51), dict(M54), dict(O272), dict(O51), dict(ODATE), dict(B3D), dict(B7P), dict(FAX)],
    }
    (EDIR / 'episode.json').write_text(json.dumps(ep, ensure_ascii=False, indent=1) + '\n')


if __name__ == '__main__':
    build()
    write_pages()
