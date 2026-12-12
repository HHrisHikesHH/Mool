#!/usr/bin/env python3
# NOTE (2026-12-12): story/s1/epNN/pages.json and episode.json are now the source of truth for text, notes and sources (source-rules.md). Do not regenerate them from this script; copy only the prompt-pack parts.
"""Build the Ep 1 (v2, epic teller) image pack: 6 reference sheets + 45 panels, plus PLAN-v2.md.

Source of truth for the plan: the PANELS list below (beat, camera, picture, planned words).
Writes:  style/prompt-pack/ep01/*.md, README.md, manifest.json   and   story/s1/ep01/PLAN-v2.md
Run:     python3 tools/build-ep01-pack.py
Reuses the MOOL core look, S1 manner, canvas and Sakshi text from tools/build-looks-v4.py.
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from packorder import plan, write_manifest, readme_table

spec = importlib.util.spec_from_file_location('looks', ROOT / 'tools/build-looks-v4.py')
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)

OUT = ROOT / 'style/prompt-pack/ep01'
PLANF = ROOT / 'story/s1/ep01/PLAN-v2.md'
EXISTING = ['style-s1', 'sakshi-s1-turn']

# ---------------------------------------------------------------- people
CLOTH = ('Everyone is fully clothed in opaque period cloth: plain undyed cotton wraps in earth colours, bare feet, '
         'no gold, no jewellery beyond clay and shell beads, bangles and the red carnelian bead. Adults look clearly adult, children look like children.')

CH = {
    'priya-child': 'PRIYA at nine: a thin girl in a short undyed cotton wrap, bare feet, a string of clay and shell beads at her neck, black hair in a loose knot, a steady curious gaze, scabbed knees',
    'priya-prime': 'PRIYA at about twenty-five: wiry and strong, forearms dusted with mortar, a plain cotton wrap tied up at the waist for work, hair knotted tight, clay beads at her neck, the same steady gaze',
    'priya-late': 'PRIYA at about fifty-five: weathered and wiry, grey streaks in her knotted hair, deep lines round the eyes, big knuckled hands, a plain faded cotton wrap, the same clay beads at her neck, the same steady gaze',
    'kannu-young': 'KANNU, the mason, about thirty-five: broad-shouldered, heavy forearms and big square hands spattered with grey mortar, short black beard, cropped hair, an undyed cotton wrap tied at the waist',
    'kannu-old': 'KANNU at about seventy-five: thin and bent, a white beard, the same big cracked square hands, a faded cotton wrap, slow movements',
    'kannu-mid': 'KANNU at about fifty-five: grey in his short beard, the same heavy square hands, still strong',
    'chemmi-old': 'CHEMMI at about fifty: the same small sharp-eyed woman, grey in her bun, stiff hands, fewer bangles',
    'chemmi': 'CHEMMI, Priya\'s mother, about thirty-five: small and sharp-eyed, hair in a tight bun, many clay bangles on both arms, fingertips stained red by carnelian dust, a plain cotton wrap',
    'neelu': 'NEELU, Priya\'s son, about thirty: tall and long-limbed, tired deep-set eyes, his grandfather\'s square hands, a worn cotton wrap and a shoulder cloth',
    'neelu-family': 'NEELU\'s family: his wife (young, thin, a shawl over her hair), a boy of about eight, a girl of about five, and a baby carried on the wife\'s hip',
    'sukka': 'SUKKA, a neighbour, about forty: gaunt, a torn wrap, a long wooden pry-stick in his hands; hungry and ashamed, not cruel',
}

LANE = ('The lane (identical in every picture): a straight narrow lane of fired-brick houses, flat roofs, ten doorways, a covered brick drain down the middle of the lane, '
        'a well at the far end, walls laid in perfectly regular courses.')

ACTS = {1: 'The lane', 2: 'The years', 3: 'The last winter', 4: 'The fires'}

# id, act, ref-keys (sheets to attach), dog ('pup'|'adult'|'old'|None), emotion, camera, scene, planned words, extra negative
# words: T = teller caption idea, B = spoken bubble (Hindi lines kept from the approved Ep 1 where they earn their place)
PANELS = [
 # ---- ACT I
 (1, ['sakshi'], 'pup', 'wonder',
  'ECU eyes strip, dog height, macro 100mm. Light: warm brick glow from frame right. Blocking: the single eye fills the width, lids half-open. Quiet zone: the black left third.',
  'Extreme close-up of one newborn pup\'s eye opening for the first time, a thin slit of warm light, the colour of baked brick reflected in the wet dark eye, pale lashes, nothing else in the frame but a hint of brown fur.',
  'T: opens to the reader (तुम): the first thing this story shows is an eye opening, and what it sees first is brick. B: none.', ''),
 (2, [], None, 'wonder',
  'EWS splash, low camera at the water\'s edge, 24mm. Light: low white sun behind the city, the sky bleached. Blocking: the city a long dark band across the lower third, boats small in the foreground, people tiny. Quiet zone: the sky, upper half.',
  'A great brick city on a broad river at first light, about 2500 BCE, seen from the water: a long band of flat-roofed fired-brick houses in perfectly regular blocks, hundreds of thin hearth-smoke columns rising and hanging still, ropes at wells, a few small reed boats, no tower, no palace, no temple, no wall of kings.',
  'T: this tale does not start with a king, and the city had none we can find (documented: no palace or royal tomb identified at Mohenjo-daro). Sets 600 years of mornings.', ', towers, palaces, temples, kings, crowns'),
 (3, ['lane'], None, 'calm',
  'WS, eye level, 35mm, THE FIXED CAMERA: standing in the middle of the lane mouth looking straight down it. Light: low sun from behind the camera, long shadows toward the far well. Blocking: the covered drain is the vanishing line; neighbours at their doors small on both sides. Quiet zone: the bleached sky above the roofs.',
  LANE + ' Early morning, ordinary life: a water-carrier with a pot on her head, a woman sweeping her step, smoke from the doorways. The red accent: one small red cloth drying on a doorway.',
  'T: names this one lane and its ten doors: whose lane this is. Gives the neighbours as people, not scenery.', ', temples, palaces, weapons'),
 (4, [], None, 'calm',
  'Insert CU, eye level, 85mm. Light: low sun from frame left. Blocking: two big hands square one fired brick against another over a stack of identical bricks. Quiet zone: the black lower third.',
  'Close-up of a mason\'s big square hands squaring one fired brick against another, a neat stack of identical bricks beside them, fine dust hanging still in the light; every brick the same size, long as two widths, as wide as two thicknesses.',
  'T: every brick in every city the same size, ratio 1:2:4 (documented). No one knows who set it. Everyone obeyed.', ', faces'),
 (5, ['kannu'], None, 'pride',
  'MS, low camera, 35mm. Light: sun low behind him through the dust. Blocking: KANNU frame centre, a brick in each hand, his straight wall rising behind him; neighbours\' doors small in the deep background. Quiet zone: bleached sky upper left.',
  'Kannu the mason stands at his half-built wall, a brick in each hand, dust lit gold-white around him, the wall behind him perfectly straight.',
  'T: Kannu, third generation; the wall of his that has never fallen in thirty years; folk hyperbole in the lane\'s mouth (गली कहती थी...). Epithet.', ''),
 (6, ['chemmi', 'lane'], None, 'calm',
  'MS, eye level, 50mm. Light: one hard shaft of light through the door onto her hands. Blocking: Chemmi frame right, bent over a bow-drill on a low bench; the courtyard well behind her frame left. Quiet zone: the black upper left.',
  'In a brick courtyard house with a well, Chemmi works a bow-drill on a long red carnelian bead clamped in a block, a drop of water on the stone, red dust in the light. The red of the bead is the one accent.',
  'T: Chemmi came from the bead-makers\' town to marry; one bead takes days; her trade feeds a house (carnelian beads documented, found far overseas). Invented background: why she wants Priya at the drill.', ''),
 (7, ['priya', 'chemmi', 'sakshi'], 'pup', 'love',
  'MS two-shot, dog height, 35mm. Light: warm low sun from frame left through the doorway. Blocking: Priya (frame left) kneels on the threshold with a torn piece of bread; Chemmi stands over her in the doorway, frame right, arms folded; the pup between them at Priya\'s knee. Quiet zone: the dark doorway interior upper right.',
  'A brick doorway at morning. PRIYA at nine kneels on the threshold with a torn piece of flatbread, a small brown pup with a folded left ear pressed against her knee. CHEMMI, her mother, stands over them with her arms folded, looking down, unhappy but not cruel.',
  'B: Chemmi: एक पेट और खिलाने को दाना कहाँ से आएगा? Priya: मेरी रोटी में से। T: introduces Priya: the girl who wants to lay bricks, not drill beads.', ', priests, weapons'),
 (8, ['sakshi'], 'pup', 'love',
  'CU insert, dog height, 50mm. Light: warm low sun from frame left. Blocking: the torn piece of bread on the brick threshold, the pup\'s nose reaching in from frame right. Quiet zone: the dark lower third.',
  'Close-up on a brick doorstep: one small torn piece of flatbread laid on the threshold, a small brown pup\'s nose and folded left ear entering the frame, dust hanging still.',
  'T: prolepsis (once): this first piece of bread will be set on thresholds for four thousand years, by hands that never heard Priya\'s name.', ', people'),
 (9, ['priya', 'kannu', 'sakshi'], 'pup', 'love',
  'MS two-shot, dog height, 35mm. Light: warm low sun from frame left. Blocking: Kannu stands in the doorway frame right wiping his hands on a cloth, looking down; Priya kneels frame left with the pup, looking up at him. Quiet zone: dark interior upper right.',
  'The same doorway. KANNU the mason stands in it wiping mortar from his hands on a cloth, looking down at his daughter. PRIYA at nine kneels on the threshold with the brown pup in her lap, looking up at him, ready to argue.',
  'B: Kannu: नाम? Priya: साक्षी। (the name is never explained)', ''),
 (10, ['priya', 'sakshi'], 'pup', 'love',
  'SPLASH, profile, dog height, 85mm. Light: low sun directly behind them, rim light on both. Blocking: Priya and the pup in profile, facing frame right (forward), Priya\'s hand resting on the pup\'s folded LEFT ear. Quiet zone: the bleached sky upper left.',
  'Close profile of a nine-year-old girl and a small brown pup, both facing frame right, lit from behind by a low white sun; the girl\'s hand rests on the pup\'s folded left ear; dust motes hang still around them.',
  'B: Kannu: इतना बड़ा नाम, कुत्ते का? Priya: बड़ी होगी न। T: (one word) हुई।', ''),
 (11, ['priya', 'kannu', 'lane'], None, 'love',
  'WS two-shot, low, 35mm. Light: low sun from frame left. Blocking: Kannu kneels at the half-built wall frame right, a trowel in his hand; Priya crouches beside him frame left holding one brick in both hands; the lane behind. Quiet zone: sky upper left.',
  'At the wall in the lane. KANNU kneels laying bricks. PRIYA at nine crouches beside him holding one brick in both hands, her chin up, asking without a word.',
  'B: Priya: एक ईंट। बस एक। Kannu says nothing: he moves aside. T: tells us what she wants: to be a mason.', ''),
 (12, [], None, 'love',
  'Insert ECU, eye level, 100mm. Light: low sun from frame left. Blocking: a small girl\'s brick pressed into the course, one hair out of line; a big hand hovering over it, not touching. Quiet zone: black lower third.',
  'Extreme close-up of a wall of perfectly straight fired bricks with one brick set a hair out of line, a child\'s small hand just withdrawing, a big cracked square hand hovering over it, not correcting it.',
  'B: Priya: टेढ़ी है। Kannu: रहने दे। (the hinge of the episode)', ', faces'),
 (13, ['lane'], None, 'love',
  'WS, eye level, 35mm, the lane wall in evening. Light: low red-gold sun from frame right, long shadows. Blocking: the new wall, hundreds of bricks in straight courses, ONE brick very slightly out of line near the centre; the two figures small in the lane far behind. Quiet zone: sky upper left.',
  'The finished wall in evening light, hundreds of bricks perfectly straight, and one brick very slightly out of line near the middle, barely visible; far down the lane two tiny figures, a man and a girl, walking home.',
  'T: thirty years without a crooked brick; "उस दिन से उसकी दीवार में एक थी।"', ''),
 (14, ['kannu', 'priya', 'sakshi'], 'pup', 'love',
  'WS, eye level, 35mm. Light: last red light from frame right, the sky going dark. Blocking: father and daughter seated on the flat roof, backs to the lane, Kannu mending a clay toy cart in his big hands; the pup asleep against Priya. Quiet zone: sky upper left.',
  'Dusk on a flat brick roof. KANNU sits mending a small clay toy cart, pressing a clay wheel back on with a dab of wet clay. PRIYA at nine sits close against his arm, the brown pup asleep against her. The roofs of the whole lane spread behind them.',
  'B: Priya: बापू, ये दीवार कब तक रहेगी? Kannu: तेरे बच्चों के बच्चों तक। Priya: और फिर? Kannu: फिर तू नई लगा देना। सीधी। (Kannu and Priya keep the toy cart: ties to Ep 2)', ''),
 # ---- ACT II
 (15, ['priya', 'kannu', 'chemmi', 'lane'], None, 'pride',
  'WS, eye level, 35mm, the fixed camera on the lane. Light: low sun behind the camera. Blocking: PRIYA, a woman, kneels laying bricks fast and true on a new wall frame centre; KANNU, grey-bearded, watches from the side; CHEMMI, grey-haired, sits in a doorway frame right with the bow-drill idle in her lap, looking away. Quiet zone: sky upper left.',
  LANE + ' Years later, bright morning. PRIYA, a strong woman in her twenties, lays bricks fast and straight on a new wall; KANNU, grey-bearded, stands watching with his arms folded; CHEMMI, now grey, sits in her doorway with the bow-drill idle in her lap, looking away.',
  'T: "प्रिया के हाथ बड़े हुए। चेम्मी हार गई।" (a quick compression: the years pass, the lane stays)', ''),
 (16, ['priya'], None, 'grief',
  'CU insert, dog height, 50mm. Light: first grey dawn, flat. Blocking: a worn brick threshold, one piece of flatbread laid on it, untouched; a woman\'s hand lying flat beside it. Quiet zone: black upper half.',
  'Dawn on a brick threshold: one torn piece of flatbread untouched on the step, a woman\'s hand resting flat on the brick beside it; no dog in the frame; the doorway empty behind.',
  'T: the first Sakshi lived fourteen years; she slept on the threshold where her bread was laid; this morning it lay untouched. (the body is NOT shown: death rules)', ', any dog or animal'),
 (17, ['priya', 'kannu', 'sakshi'], 'pup', 'hope',
  'CU, eye level, 85mm. Light: pale first sun from frame left. Blocking: Priya\'s cupped hands frame centre holding a new brown pup with a folded left ear; Kannu, grey-bearded, at frame right looking down at it. Quiet zone: the dark left third.',
  'Dawn. PRIYA, a woman of about twenty-five, holds a tiny brown pup in her cupped hands, its LEFT ear folded; KANNU, grey-bearded, stands close by on frame right, looking down at it, his hand on the doorframe.',
  'B: Kannu: फिर वही नाम? Priya: वही।', ''),
 (18, ['sakshi'], 'adult', 'calm',
  'WS frieze, dog height, 35mm, the fixed camera on one threshold. Light: low sun from frame left, different on each. Blocking: the same brick doorway, four brown dogs of the same lineage lying or sitting on the threshold in a row from left to right, each older than the last, each with her LEFT ear folded and her pale LEFT front foot; the last, grey-muzzled, at frame right. Quiet zone: top band.',
  'A frieze: ONE brick threshold and doorway painted four times side by side as if the same place across the years; on it four brown dogs of one family line, left to right a young dog, a strong adult, a thin older dog, a grey-muzzled old dog; the folded left ear and pale left forepaw recognisable in every one; the doorway frame shifts a little as the bricks wear.',
  'T: three more came, the name stayed the same; compressed with a flat prolepsis (once): the fourth would be the last in the lane.', ''),
 # ---- ACT III
 (19, [], None, 'dread',
  'EWS, high camera, 24mm. Light: flat bleached sky, hard. Blocking: a wide dry riverbed of cracked mud fills the lower two thirds; three boats lie tilted on it; a thin new channel glints far off at the top right. Quiet zone: sky, upper left.',
  'A broad river that has pulled far away from its city: boats tilted on cracked grey mud, a thin bright channel far in the distance, the brick city a dark band on the far bank, no people.',
  'T: "किसी एक साल में कुछ नहीं हुआ। बस हर साल थोड़ा।" (drying monsoon and shifting rivers: inferred, not proven)', ', people, towers, temples'),
 (20, ['kannu', 'lane'], None, 'dread',
  'WS, eye level, 35mm, THE FIXED CAMERA down the lane. Light: low cold sun from frame right. Blocking: in the middle distance a family smears wet clay over their own door and walks away to frame left with a handcart; a small boy looks back; old Kannu watches from his doorway in the foreground, frame right. Quiet zone: sky upper left.',
  LANE + ' Cold morning. In the middle of the lane a man and woman smear wet clay across their own doorway and walk away to the left pushing a handcart piled with pots; a small boy walks backwards, looking at the sealed door. KANNU, very old, stands in his own doorway in the foreground, watching.',
  'B: boy: वे लौटेंगे? Kannu: लौटेंगे। (kind, and a lie)', ''),
 (21, ['kannu', 'priya', 'sakshi', 'lane'], 'old', 'love',
  'WS, eye level, 35mm. Light: one oil lamp held by Kannu, frame left; the rest black. Blocking: Kannu fills a crack in the wall of an empty house; Priya stands frame right in the doorway, an old grey-muzzled dog at her knee. Quiet zone: the black upper right.',
  'Night. In the doorway of an empty house, very old KANNU holds a small oil lamp and presses wet clay into a crack in the brick wall with his thumb; PRIYA, about fifty, stands in the doorway watching him, an old grey-muzzled brown dog with a folded left ear beside her leg. The room behind is bare.',
  'B: Priya: उस घर में कोई नहीं रहता, बापू। Kannu: दीवार तो रहती है।', ''),
 (22, ['kannu', 'priya'], None, 'love',
  'WS, eye level, 35mm. Light: one small lamp on the floor between them. Blocking: Kannu lies on a string cot in the courtyard frame right; Priya sits on the ground beside him frame left holding his hand. Quiet zone: black above.',
  'Night in a brick courtyard. Very old KANNU lies on a string cot, a thin blanket over him; PRIYA sits on the ground beside it holding his hand, a small clay lamp on the floor between them.',
  'B: Kannu: पूरब वाली दीवार में दरार है। बारिश से पहले भर देना। Priya: भर दूँगी।', ''),
 (23, ['kannu', 'priya'], None, 'love',
  'Insert ECU, eye level, 100mm. Light: the lamp from frame left. Blocking: his rough cracked old hand inside her rough hand, both filling the frame. Quiet zone: black lower third.',
  'Extreme close-up of two hands, an old man\'s rough cracked square hand held inside a woman\'s equally rough hand, lamp light on the knuckles.',
  'B: Kannu: सीधी भरना। (his last words)', ', faces'),
 (24, ['sakshi'], 'old', 'grief',
  'ECU silence, dog height, 85mm. Light: none but a last faint glow. Blocking: in pure black, only an old dog\'s grey-muzzled head lifting and turning toward the cot; her LEFT folded ear toward camera. Quiet zone: all black.',
  'Almost total black: only the pale grey muzzle and eyes of an old dog lifting her head in the dark, turning toward something just out of frame, her LEFT ear folded.',
  'SILENCE. The dog knows before anyone: no words.', ''),
 (25, ['kannu', 'priya', 'sakshi', 'lane'], 'old', 'grief',
  'EWS, high camera, 24mm. Light: flat grey dawn. Blocking: a burial at the city\'s edge; Kannu laid on his back in a shallow grave among clay pots; Priya small at frame right with the old dog; far behind, the dark band of the city. Quiet zone: sky upper left.',
  'At the city\'s edge at dawn: a shallow grave in grey earth, an old man laid on his back with a ring of clay pots around him and a mason\'s trowel beside his hand; PRIYA, a small figure in a plain wrap, stands at the edge with an old brown dog; the city a thin dark band behind.',
  'T: documented: Harappan burials hold pots; the trowel is ours. Few words.', ', priests, ceremony, crowd'),
 (26, ['priya'], None, 'defiance',
  'CU, eye level, 85mm. Light: a storm cloud\'s last gold at frame left. Blocking: Priya\'s face lower right, intent; her thumb presses wet mortar into a crack in a brick wall; the wall fills the left of frame. Quiet zone: storm sky top.',
  'Dusk under storm clouds: PRIYA, about fifty-two, presses wet mortar into a long crack in a brick wall with her thumb, her jaw set, the crack running straight up the wall.',
  'T: "उसी शाम उसने पूरब वाली दरार भरी।" Priya: (to herself, or nothing). "सीधी।"', ''),
 (27, ['lane'], None, 'dread',
  'WS, high camera, 35mm. Light: flat white noon. Blocking: a man on a roof pries bricks from an empty house with a wooden stick; behind him a big house has been cut into small cells; sand fills the covered drain in the foreground. Quiet zone: sky upper right.',
  LANE + ' Years later: one house has its front wall half pulled down, a man on the roof prying out bricks with a wooden stick; a large house nearby has been divided by rough new walls into small cells; windblown sand fills the open drain in the foreground; most doors sealed with grey clay.',
  'T: late-phase Mohenjo-daro: large houses subdivided, bricks reused, drains choked (documented). Nobody came to clear the sand.', ''),
 (28, ['priya', 'sakshi', 'lane'], 'old', 'anger',
  'MS two-shot, eye level, 35mm. Light: low sun from frame right behind Sukka, so he is a silhouette. Blocking: Sukka frame right with his pry-stick against the wall with the crooked brick; Priya frame left with her trowel; the old dog at her knee, hackles up. Quiet zone: sky upper left.',
  'The old wall with ONE slightly crooked brick. SUKKA, gaunt, backlit, sets a long wooden pry-stick against it. PRIYA, about fifty-two, stands in front of him with a mason\'s trowel in her hand, her jaw set. An old grey-muzzled brown dog stands at her knee, her LEFT ear folded, hackles up.',
  'T: Sukka is not bad: his roof fell and his children are hungry. B: Sukka: तेरा बाप भी गया। ये ईंटें अब किसकी? Priya: मेरे बाप की। हाथ हटा।', ''),
 (29, ['sakshi'], 'old', 'anger',
  'CU, dog height, 35mm. Light: low sun from frame right. Blocking: the old dog\'s head and shoulders frame centre, lips drawn back, barking, her LEFT side to camera; a man\'s legs backing away at frame right. Quiet zone: sky upper left.',
  'Close view of an old, grey-muzzled brown village dog barking with her lips drawn back, hackles raised along her spine, her LEFT ear folded, the pale cream LEFT front foot planted; at frame right a man\'s bare feet and legs stepping backwards.',
  'T: Sakshi walks him to the lane\'s bend. (no bite; she is a guard, not a killer)', ''),
 (30, ['priya', 'neelu', 'lane'], None, 'grief',
  'MS two-shot, eye level, 50mm. Light: one oil lamp on the floor between them. Blocking: mother and son sit on the ground side by side against the brick wall, not looking at each other. Quiet zone: black above.',
  'Night inside Priya\'s house: PRIYA, about fifty-two, and her grown son NEELU sit on the floor against the wall with a small lamp between them, both looking forward, not at each other.',
  'B: Neelu: मौसा पूरब चला गया, अम्मा। वहाँ ज़मीन गीली है। Priya: तो तू भी जा। (Neelu is introduced by the teller as the one who laid bricks with her, and whose daughter is the next hand)', ''),
 (31, ['neelu', 'neelu-family'], None, 'grief',
  'CU, eye level, 50mm. Light: the lamp from frame left on his face. Blocking: Neelu\'s face frame right; behind him in the doorway, soft and small, a girl of five asleep with her knees pulled up on a mat. Quiet zone: black upper left.',
  'Close view of NEELU\'s tired face in lamplight; behind him, out of focus in the doorway, a small girl of about five asleep on a mat with her knees pulled up to her chest.',
  'B: Neelu: मेरी बेटी रात को भूखी सोती है।', ''),
 (32, ['priya', 'neelu'], None, 'grief',
  'MS, eye level, 50mm. Light: the lamp from frame left. Blocking: Priya, frame left, one hand flat on the crooked brick in the wall behind her, not looking at Neelu; Neelu frame right, tired, not angry. Quiet zone: black upper right.',
  'PRIYA sits against the wall with her hand flat on one slightly crooked brick behind her shoulder; NEELU faces her, tired, not angry.',
  'B: Priya: और नाना की दीवार अकेली रहे? Neelu: दीवार को भूख नहीं लगती, अम्मा।', ''),
 (33, ['neelu-family', 'priya', 'sakshi', 'lane'], 'old', 'grief',
  'EWS, low camera, 35mm, THE FIXED CAMERA down the lane, dawn. Light: first white light behind the camera. Blocking: Neelu\'s family walks away down the lane toward frame left, small, pushing a handcart; a brown pup trots behind them; Priya stands in her doorway in the foreground frame right with the old dog. Quiet zone: sky upper left.',
  LANE + ' Dawn. NEELU, his wife, a boy, a girl and a baby leave the lane pushing a handcart down the lane away from us; a small brown pup trots beside the cart; in the foreground PRIYA, about fifty-two, stands in her doorway with an old brown dog at her knee, watching until the dust settles.',
  'T: Neelu took a pup of the line; Priya stood in the door until the dust settled. Then she lit the fire, as every day.', ''),
 (34, ['lane'], None, 'grief',
  'EWS silence, eye level, 35mm, THE FIXED CAMERA down the lane. Light: flat grey. Blocking: the lane empty, every door sealed with grey clay but one; a single thread of smoke from one roof. Quiet zone: sky.',
  LANE + ' Winter. The lane is completely empty of people, nine doorways sealed with grey clay, one door open, one thin thread of smoke rising straight from one roof.',
  'SILENCE. (a held panel; no words)', ', people, any dog'),
 (35, ['sakshi', 'priya', 'lane'], 'old', 'anger',
  'MS low, dog height, 35mm. Light: moon from frame left; a faint glow from Priya\'s doorway frame right. Blocking: the old dog planted across the lane mouth, legs set, facing away from camera frame centre; beyond her, pairs of jackal eyes shining in the dark; Priya small in her doorway behind. Quiet zone: black upper.',
  LANE + ' Night, moonlight. The old grey-muzzled brown dog stands planted across the mouth of the lane, legs set, barking at the dark; beyond her several pairs of small bright jackal eyes; behind her far down the lane a small woman in a lit doorway.',
  'T: she smelled them before Priya did; she stood there until every one turned back. B: Priya: बस। आ जा। साक्षी, आ।', ', blood, bites'),
 (36, ['priya'], None, 'grief',
  'CU, eye level, 85mm. Light: lamp from frame left. Blocking: Priya, old, sits with her back to the wall and her palm on the crooked brick; her face turned to it. Quiet zone: black upper right.',
  'Night. PRIYA, about fifty-two, sits with her back against her wall, her palm flat on the one slightly crooked brick, speaking to it softly.',
  'T: that night, for the first time, she spoke to the wall. B: Priya: बापू, दरार सीधी भरी थी।', ''),
 (37, ['neelu', 'priya', 'lane'], None, 'hope',
  'EWS, low camera, 24mm. Light: spring dawn, white. Blocking: at the lane\'s far end a single man leads a bullock cart toward us; Priya\'s doorway frame left, her small figure; the empty lane between. Quiet zone: sky.',
  LANE + ' Spring dawn. At the far end of the empty lane a single man walks leading a bullock cart toward us, small against the white light; in the foreground a woman stands in her doorway.',
  'T: Neelu came back in the spring, alone, to take his mother.', ''),
 (38, ['neelu', 'priya'], None, 'grief',
  'MS two-shot, eye level, 50mm. Light: soft dawn from frame right. Blocking: Neelu at the door frame right; Priya, back half turned, going back inside frame left. Quiet zone: sky.',
  'At the door: NEELU stands outside holding out a hand; PRIYA, grey-haired, has half turned away and is walking back into the dark house, one hand raised: wait.',
  'B: Neelu: चल, अम्मा। Priya: रुक। एक चीज़।', ''),
 (39, ['priya'], None, 'love',
  'Insert CU, eye level, 85mm. Light: dawn from frame right. Blocking: two weathered hands lift a small clay toy cart off a niche in a brick wall; one wheel has a thick clay joint. Quiet zone: black lower third.',
  'Close view of two weathered hands lifting a very small clay toy cart down from a small niche in a brick wall; one wheel is joined to the axle with a thick clay patch; fine dust hangs in the light.',
  'T: "पहिया उसके बाप ने जोड़ा था। जोड़ अब तक नहीं खुला था।" (the cart: reappears in Ep 2)', ', faces'),
 (40, ['priya'], None, 'grief',
  'ECU silence, eye level, 50mm. Light: dawn from frame right. Blocking: an old hand smears wet grey clay across a wooden doorway; beside it her other hand rests flat on the doorframe. Quiet zone: black upper.',
  'Extreme close-up: a weathered woman\'s hand smears wet grey clay across the closed door of her own house; her other hand rests flat on the doorframe beside it.',
  'SILENCE. (no words)', ', faces'),
 (41, ['priya', 'neelu', 'sakshi'], 'old', 'grief',
  'SPLASH, wide, low camera, 35mm. Light: sun directly behind the cart, a blaze of white. Blocking: the bullock cart leaves along the lane toward frame left, seen from behind; Priya sits on it facing forward holding the toy cart in her lap, not looking back; far behind, the old dog runs to the lane\'s end and stops, alone, watching. Quiet zone: sky upper right.',
  LANE + ' A bullock cart carries PRIYA and NEELU away along the lane, seen from behind, the cart small; Priya sits facing forward, holding a tiny clay toy cart in her lap; the sun is a blaze of white behind them; at the far end of the lane, small and alone on the threshold, the old grey-muzzled brown dog stands watching them go.',
  'T: "प्रिया ने पीछे मुड़कर नहीं देखा। साक्षी ने देखा।" (the peak; and the refrain "और साक्षी ने देखा")', ''),
 # ---- ACT IV
 (42, [], None, 'dread',
  'EWS, low camera, 24mm. Light: white noon sky, hard. Blocking: a ruined city of brick walls and open drains seen from the ground, walls waist-high, drains like veins; no figures. Quiet zone: sky upper half.',
  'The same brick city thousands of years later, a ruin under a white sky: waist-high walls in perfectly regular courses, open drains like veins, a shaded well-shaft, no people, no grand building, a thin trail of dry grass.',
  'T: to the reader (तुम): go there now; no palace, no temple that all agree on; drains, toys, thousands of walls; "किसी एक में, शायद, एक ईंट टेढ़ी है।"', ', people, towers, temples, kings'),
 (43, ['priya', 'sakshi'], 'old', 'love',
  'MS two-shot, dog height, 35mm. Light: soft evening from frame left. Blocking: an older, grey-haired Priya kneels at a new threshold of a mud-brick house frame left, laying down the first piece of bread; a small girl, her granddaughter, beside her; a brown dog with a folded left ear at the threshold. The lane behind bends. Quiet zone: sky upper right.',
  'A small village of mud-brick houses by a river to the east; the lanes bend, no straight lines. PRIYA, now about fifty-eight, grey and bent, kneels at the new threshold laying down a torn piece of bread; her little granddaughter stands beside her, frowning at it; a brown dog with a folded left ear waits at the step.',
  'B: granddaughter: दादी, पहली रोटी हमेशा उसकी क्यों? Priya: मेरी अम्मा भी यही पूछती थी। (the answer is not given)', ''),
 (44, ['sakshi'], 'adult', 'dread',
  'CU, dog height, 85mm. Light: faint firelight from far frame right. Blocking: the dog\'s head lifting from sleep, nose raised toward frame right (north-west), her LEFT ear toward camera. Quiet zone: black left half.',
  'Night. The brown dog with the folded left ear lifts her head from sleep, nose raised and sniffing the dark toward the right of the frame, the faint orange of far fires glinting on one eye.',
  'T: generations pass; one night the wind comes from the north-west with smoke and more cattle than a Sakshi has ever smelled (several centuries sit between the end of the lane and the fires; the dog is a later one of the line).', ''),
 (45, [], None, 'dread',
  'EWS, high camera, 24mm. Light: hundreds of small orange fires; a dark sky. Blocking: across a dark plain a line of hundreds of camp fires runs to the horizon; herds of cattle as black shapes between them; one tall figure at the nearest fire pouring something into the flames. Quiet zone: the black sky.',
  'Night across a wide plain: hundreds of camp fires in a line to the horizon, herds of cattle as dark shapes, tents or carts, smoke rising; at the nearest fire one tall backlit figure pouring a liquid into the flames. No weapons, no soldiers.',
  'T: they came seeking grazing for their herds; the speech at their fires held a word the lane never had (the word that opens Ep 2). Not an invasion claim: genetics shows steppe-related ancestry reaching north-west South Asia in the 2nd millennium BCE (documented); language link inferred.', ', weapons, soldiers, swords, horses charging'),
 (46, ['sakshi'], 'adult', 'dread',
  'ECU eyes strip, dog height, macro 100mm. Light: the line of far fires only. Blocking: the single wide-awake dark eye fills the width; the line of far fires reflected as a row of orange points. Quiet zone: the black right third.',
  'Extreme close-up of one wide-awake brown dog\'s eye in the dark, a long thin row of small orange fires reflected across it, the pupil large.',
  'T: nothing, or one flat line: the ring closes on the opening eye (compare panel 1). Open loop into Ep 2.', ''),
]

SHEETS = [
 ('priya', 'Reference sheet: Priya at 9, 25 and 55', ['style-s1'],
  'Three full-length standing figures of the SAME woman at three ages, side by side at the same scale, front view: (left) PRIYA at nine, (centre) at about twenty-five, (right) at about fifty-five; above each a head-and-shoulders close-up.',
  [CH['priya-child'], CH['priya-prime'], CH['priya-late']], 'Priya is in {n} of the 46 pictures.'),
 ('kannu', 'Reference sheet: Kannu at 35, 55 and 75', ['style-s1'],
  'Three full-length standing figures of the SAME man at three ages, front view, side by side at the same scale: (left) KANNU the mason at about thirty-five, (centre) at about fifty-five, (right) at about seventy-five; below each, a close-up of his hands.',
  [CH['kannu-young'], CH['kannu-mid'], CH['kannu-old']], 'Her father, the mason (in {n} pictures); his hands carry the episode.'),
 ('chemmi', 'Reference sheet: Chemmi, the bead-maker', ['style-s1'],
  'Three views of the SAME woman on a plain ground: front, left profile, three-quarter; above, a head-and-shoulders close-up. In one hand a small red carnelian bead.',
  [CH['chemmi']], 'Priya\'s mother (in {n} pictures); the red carnelian is the accent.'),
 ('neelu', 'Reference sheet: Neelu and his family', ['style-s1'],
  'A family group standing in a row, front view, same scale, on a plain ground: NEELU at the left, his wife, the boy, the girl, and the baby on the wife\'s hip; above them, a head-and-shoulders close-up of Neelu.',
  [CH['neelu'], CH['neelu-family']], 'Priya\'s son and his children (in {n} pictures): the leaving.'),
 ('sakshi', 'Reference sheet: Sakshi at three ages (pup, adult, old)', ['sakshi-s1-turn', 'style-s1'],
  'Three views of the SAME dog line on a plain ground, each at its true size relative to the adult: (left) a PUP of about eight weeks sitting, LEFT side to us, (centre) the ADULT standing in left profile, (right) the OLD dog with a grey muzzle and a slightly sagging back, standing in left profile; above, a close-up of her head, three-quarter left. All three show her marks.',
  [], 'Attached by {n} panels; it shows her marks at three ages.'),
 ('lane', 'Reference sheet: the lane, house and wall', ['style-s1'],
  'Three views of the SAME place on a plain ground: (top) the lane seen from its mouth looking straight down it, (bottom left) the courtyard of a house with a well and a doorstep, (bottom right) a close view of a brick wall with one slightly crooked brick. No people, no animals.',
  [LANE], 'The lane is in {n} of the 46 pictures; the fixed camera depends on it.'),
]

REF_DESC = {
    'priya': 'character sheet: copy the identity of this person, her face and build at each age, her clothing; ignore its layout',
    'kannu': 'character sheet: copy the identity of this man, his face and build at each age, his clothing and his hands; ignore its layout',
    'chemmi': 'character sheet: copy the identity of this woman, her face, hair, bangles and clothing; ignore its layout',
    'neelu': 'character sheet: copy the identity of this man and his family; ignore its layout',
    'sakshi': 'Sakshi at three ages: copy her anatomy and her three marks exactly at the age shown in the scene; ignore its layout',
    'lane': 'location sheet: copy the architecture, the covered drain, the brick courses and the crooked brick; ignore its layout and viewpoint',
    'style-s1': L.REF['style-s1'],
    'sakshi-s1-turn': L.REF['sakshi-s1-turn'],
}
for k in ('priya', 'kannu', 'chemmi', 'neelu', 'sakshi', 'lane'):
    REF_DESC['ref-' + k] = REF_DESC[k]

NEG = L.NEG
SHEET_CANVAS = ('Canvas: a 3:2 landscape image (1536 x 1024 pixels). A reference sheet, not a scene: plain dark charcoal-grey ground, evenly lit by one soft light '
                '(the core hard-light rule is relaxed for sheets), no text, no labels, no frames.')


def pid(n):
    return f's1e01-p{n:02d}'


def attach(refs):
    """Keep at most 4 attachments: style-s1 only if there is room."""
    att = list(refs)
    if len(att) > 4:
        att = att[:4]
    return att


def attach_text(att):
    if not att:
        return '', 'nothing'
    lines = ['Attach these images to the chat, in this order:']
    for i, a in enumerate(att, 1):
        lines.append(f'Image {i}: {a}.png, {REF_DESC.get(a, "reference")}.')
    return '\n'.join(lines) + '\n\n', ', '.join(a + '.png' for a in att)


DOG = {
    'pup': 'In this picture Sakshi is a PUP of about eight weeks, small and round-bellied, soft short brown coat; her marks are the same: LEFT ear folded, RIGHT ear up (still small and pricked), pale cream LEFT front foot, kinked tail tip.',
    'adult': 'In this picture Sakshi is a healthy ADULT.',
    'old': 'In this picture Sakshi is OLD: a grey muzzle and grey around the eyes, a thin body with visible ribs, a slightly sagging back; her marks are the same: LEFT ear folded, RIGHT ear up, pale cream LEFT front foot, kinked tail tip.',
}


# which character descriptions go into which panel (by panel number)
CHAR_KEYS = {}
_cast = {
    5: ['kannu-young'], 6: ['chemmi'], 7: ['priya-child', 'chemmi'], 9: ['kannu-young', 'priya-child'], 10: ['priya-child'], 11: ['kannu-young', 'priya-child'],
    14: ['kannu-young', 'priya-child'], 15: ['priya-prime', 'kannu-mid', 'chemmi-old'], 16: ['priya-prime'], 17: ['priya-prime', 'kannu-mid'],
    20: ['kannu-old'], 21: ['kannu-old', 'priya-late'], 22: ['kannu-old', 'priya-late'], 23: ['kannu-old', 'priya-late'],
    25: ['priya-late', 'kannu-old'], 26: ['priya-late'], 28: ['sukka', 'priya-late'], 30: ['priya-late', 'neelu'], 31: ['neelu', 'neelu-family'],
    32: ['priya-late', 'neelu'], 33: ['neelu', 'neelu-family', 'priya-late'], 35: ['priya-late'], 36: ['priya-late'], 37: ['neelu', 'priya-late'],
    38: ['neelu', 'priya-late'], 39: ['priya-late'], 40: ['priya-late'], 41: ['priya-late', 'neelu'], 43: ['priya-late'],
}
# refs attached by a cast key
KEYREF = {'kannu-mid': 'kannu', 'chemmi-old': 'chemmi', 'priya-child': 'priya', 'priya-prime': 'priya', 'priya-late': 'priya', 'kannu-young': 'kannu', 'kannu-old': 'kannu', 'chemmi': 'chemmi',
          'neelu': 'neelu', 'neelu-family': 'neelu'}


def build_panel(p):
    n, refs, dog, emo, cam, scene, words, neg = p
    cast_keys = _cast.get(n, [])
    refs = [r for r in dict.fromkeys(refs) if r != 'sakshi']
    # derive character sheet refs from the cast, plus lane and sakshi
    sheet_refs = list(dict.fromkeys(KEYREF[k] for k in cast_keys if k in KEYREF))
    if 'lane' in [r for r in p[1]]:
        sheet_refs.append('lane')
    att = ['style-s1']
    if dog:
        att.append('ref-sakshi')
    att += ['ref-' + r for r in sheet_refs]
    if len(att) > 4:
        att = [a for a in att if a != 'style-s1']
    head, att_txt = attach_text(att)
    cast = [CH[k] for k in cast_keys]
    parts = [L.CORE, L.MANNER['s1'], L.CANVAS, 'Camera: ' + cam, 'Scene: ' + scene]
    if cast:
        parts.append('Who is in it (match the attached sheets): ' + '; '.join(cast) + '.')
    parts.append(CLOTH)
    if dog:
        parts += [L.SAKSHI, DOG[dog]]
        negs = NEG + L.NEG_DOG + ', temples, palaces, weapons, modern objects, gold' + neg + '.'
    else:
        negs = NEG + ', temples, palaces, weapons, modern objects, gold' + neg + '.'
    parts.append(negs)
    body = head + '\n\n'.join(parts)
    return att, att_txt, body


def act_of(n):
    return 1 if n <= 14 else 2 if n <= 18 else 3 if n <= 41 else 4


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    items = []
    counts = {}
    for p in PANELS:
        for a in build_panel(p)[0]:
            counts[a] = counts.get(a, 0) + 1
    # sheets
    for sid, title, att0, spec, descs, why in SHEETS:
        why = why.format(n=counts.get('ref-' + sid, 0))
        att = list(att0)
        head, att_txt = attach_text(att)
        parts = [L.CORE.split(' ONE hard light')[0] if False else L.CORE, L.MANNER['s1'], SHEET_CANVAS, 'Reference sheet: ' + spec]
        if descs:
            parts.append('The subjects: ' + ' '.join(d + '.' for d in descs) + ' Fictional people, painted as real faces, never idealised.')
        if sid not in ('sakshi', 'lane'):
            parts.append(CLOTH)
        if sid == 'sakshi':
            parts.append(L.SAKSHI)
            negs = NEG + L.NEG_DOG + ', people, scenery, props.'
        elif sid == 'lane':
            negs = NEG + ', people, any dog or animal, temples, palaces, towers, weapons, modern objects.'
        else:
            negs = NEG + ', any dog or animal, scenery, props other than described, gold, weapons, modern objects.'
        parts.append(negs)
        body = head + '\n\n'.join(parts)
        name = 'ref-' + sid
        md = (f'# {title}\n\nSave as `{name}.png` (rename exactly; later prompts attach it).\n\n'
              f'New ChatGPT chat, outside any Project. Attach the images below, then copy the whole block (copy button) and paste it.\n\n'
              f'**Attach:** {att_txt}\n\n**Why this image:** {why}\n\n## Prompt\n```text\n{body}\n```\n')
        (OUT / f'{name}.md').write_text(md)
        items.append((name, att, title))
    # panels
    for p in PANELS:
        n = p[0]
        att, att_txt, body = build_panel(p)
        name = pid(n)
        title = f'Act {act_of(n)} p{n:02d}: ' + p[7].split('.')[0][:70] if False else f'Ep 1, panel {n:02d} ({ACTS[act_of(n)]}, {p[3]})'
        md = (f'# Ep 1, panel {n:02d}: {ACTS[act_of(n)]} ({p[3]})\n\nSave as `{name}.png` (keep ChatGPT\'s file name; the ingest script renames by generation time).\n\n'
              f'New ChatGPT chat, outside any Project. Attach the images below, then copy the whole block (copy button) and paste it.\n\n'
              f'**Attach:** {att_txt}\n\n**Planned words (for context, not part of the prompt):** {p[6]}\n\n## Prompt\n```text\n{body}\n```\n')
        (OUT / f'{name}.md').write_text(md)
        items.append((name, att, title))
    order = plan(items, EXISTING)
    order = [d for d in order if d['role'] == 'ref'] + sorted((d for d in order if d['role'] == 'leaf'), key=lambda d: d['id'])
    write_manifest(OUT / 'manifest.json', 'art-inbox/s1e01', order, EXISTING)
    readme = OUT / 'README.md'
    intro = INTRO
    readme.write_text(intro + '<!-- table -->\n' + readme_table(order, EXISTING))
    plan_md()
    print(f'Wrote {len(items)} prompts ({len(SHEETS)} sheets + {len(PANELS)} panels), manifest and README to {OUT.relative_to(ROOT)}')


INTRO = """# Episode 1 image pack: 6 reference sheets + 46 panels

Plan: [`story/s1/ep01/PLAN-v2.md`](../../../story/s1/ep01/PLAN-v2.md). Prompts are generated by `tools/build-ep01-pack.py`; edit that file, not the prompts. The look is the approved looks-v4 S1 core (the round-2 city plate).

**You need on hand (already made):** `style-s1.png` and `sakshi-s1-turn.png` (in `app/public/art/showcase/` on the preview branch).

**How:** make them in table order, **a new ChatGPT chat for each**, attaching what the row says. **Rows 1-6 are reference sheets: rename each one exactly as the row says**, because later prompts attach them. Rows 7-52 are the panels: **keep ChatGPT's file names**, make them in table order, and delete rejected retries (Claude matches unnamed files to panels by generation time). Put everything in `art-inbox/s1e01/inbox/` on the preview branch (or any folder on your Mac) and tell Claude. Claude then runs `python3 tools/ingest-pack.py --pack style/prompt-pack/ep01 --from <folder>` and `python3 tools/ingest-art.py s1e01`.

**Check every Sakshi:** LEFT ear folded, RIGHT ear up, pale LEFT front foot, kinked tail tip (ChatGPT often mirrors). **Check every frame against its Camera line.** If a sheet comes out wrong, redo that sheet before the panels that attach it.

"""


def plan_md():
    rows = ['| # | Act | Emotion | Shot (camera) | Picture | Words planned (T = teller caption, B = spoken bubble) |', '|---|---|---|---|---|---|']
    for p in PANELS:
        n, refs, dog, emo, cam, scene, words, neg = p
        short = scene.replace(LANE + ' ', '')[:150].rsplit(' ', 1)[0].replace('|', '/') + '...'
        rows.append(f'| {n:02d} | {ACTS[act_of(n)]} | {emo} | {cam.split(".")[0]} | [{pid(n)}](../../../style/prompt-pack/ep01/{pid(n)}.md): {short} | {words.replace("|", "/")} |')
    PLANF.write_text(PLAN_HEAD + '\n'.join(rows) + '\n' + PLAN_TAIL.replace('{dogn}', str(sum(1 for q in PANELS if q[2]))))


PLAN_HEAD = """# Ep 1 plan v2: the epic teller (for approval)

Status 2026-12-11: plan, image pack and the full Hindi text (`pages.json`, 46 panels, checked by `tools/fact-gate.mjs`) are all written. Title changed to **ईंटों की गली / The Lane of Bricks**, because the old title claimed the Indus language had no word for priest, which nobody can know.

Voice decided 2026-12-11: an unnamed **teller who speaks to you** (तुम) at the opening and the close, never says मैं, leads with narration; spoken bubbles only where the words are the event. Study: https://claude.ai/artifact/AN3wxeVp9Sg697fdbgSxTj. Fixed: facts never exaggerated; Sakshi never speaks; no body of a Sakshi shown in this episode.

## What changed from the first Ep 1 (69 pages)
| First Ep 1 | New Ep 1 |
|---|---|
| 69 pages, Priya from 9 to old, six time jumps | 46 panels in four acts; **one crisis window** (the last winter, panels 19-41); the years before it told by the teller in three panels (15-18) |
| About 25 two-line exchanges, matched zingers | **About 16 short exchanges (35 spoken lines, most one line)**, each an event or a stake (a name given, a crooked brick left, a hunger, a promise) |
| Olu the seal-cutter, who talked about priests in Ur | **Cut.** The teller states the absence of a palace or temple once, to the reader (panel 2 and 42) |
| Bead-drill lesson, clay bead | Cut. Chemmi's want is told by the teller (panel 6) and shown once (panel 7) |
| Sakshi dies in one line; a pup replaces her a page later | Her death is **not shown** (panel 16: the bread untouched); the line passes in three panels (16-18) |
| Neelu appears at p47 as a grown man | The teller introduces Neelu by what he is to Priya before he speaks (panel 30) |

## Cast and what each wants (the missing background)
| Who | Background (tag) | Wants |
|---|---|---|
| **Kannu**, mason | third in a line of masons; his wall has never fallen in thirty years (invented) | that nothing he builds is crooked; at last, that his daughter finishes his wall |
| **Chemmi**, bead-maker | came from a bead-makers' town to marry; carnelian beads documented, far-travelled (documented; the person invented) | for Priya to learn the drill, because beads feed a house |
| **Priya** | their only child (invented) | to lay one brick; later, to stay in the lane |
| **Neelu**, her son | laid bricks beside her (invented) | to feed his daughter |
| **Sukka**, neighbour | his roof fell, his children are hungry (invented) | bricks; not a villain |
| **Sakshi** | four dogs of one line over some forty-five years | to be at the threshold |

## The four acts
1. **The lane** (panels 1-14): a city with no king; Priya wants to lay one brick; the naming; the crooked brick left standing. *Wonder to love.*
2. **The years** (15-18): told fast. Priya grows, Chemmi gives way, the first Sakshi dies off-page, the name passes on. *Pride to tenderness.*
3. **The last winter** (19-41): the river leaves, Kannu dies, bricks are stolen, the lane empties, Neelu leaves, Priya stays through the winter and then goes. *Dread to the peak: the cart leaving (panel 41).*
4. **The fires** (42-46): the ruin in our own time, the new village, and fires on the horizon. The last image mirrors the first: an eye. *The ring.*

## Rules for the writing (from the study, applied)
- Every spoken exchange is introduced by the teller (who, where, what they want) before anyone speaks.
- Teller registers: प्रसाद (plain) for life, माधुर्य for love, ओज only at panels 2, 5, 10, 25, 41, 42.
- Prolepsis at most three times (panels 8, 18, 41). Hyperbole only as the lane's folk saying (panel 5), never as the teller's claim.
- No panel's caption describes its picture; each adds smell, time, history or the future.
- Facts tagged `documented` (brick ratio, drains, carnelian, burials with pots, late-phase subdivision, no palace or temple identified, steppe-related ancestry in the 2nd millennium BCE) go to the sources panel.

## Panel list
Linked prompts below. Image numbers match the pack: panel N is `s1e01-pNN`.

"""

PLAN_TAIL = """
## Image plan
- 6 reference sheets first (Priya at 3 ages, Kannu at 2, Chemmi, Neelu's family, Sakshi at 3 ages, the lane), then 46 panels in story order. Index with a link for every prompt: [`style/prompt-pack/ep01/README.md`](../../../style/prompt-pack/ep01/README.md).
- Camera notes: THE FIXED CAMERA down the lane is used in panels 3, 15, 20, 33, 34, so the reader feels the lane empty. Loss moves right to left (panels 20, 33, 41), the march of life left to right. The splash peaks are panels 2, 10 and 41.
- Sakshi appears in {dogn} of the 46 panels; her body is never shown.

## Decisions I made (shout if you disagree)
1. Olu and the seal-cutter scene are cut; the "no word for priest" idea is carried by the teller and by the empty ground of the city, not by a character's speech.
2. Priya's husband is never mentioned (avoids inventing more cast).
3. Sakshi's death in old age is told by an untouched bread piece, not shown.
4. Panel 45 names no invasion; it says what the genetics and language evidence say, in the sources panel.
"""

if __name__ == '__main__':
    build()
