#!/usr/bin/env python3
"""Build the Ep 2 (v2, epic teller) pack: 3 new reference sheets + 46 panels, PLAN-v2.md and the Hindi pages.json.

Single source of truth: PANELS (picture, camera) and TEXT (Hindi lines) below.
Writes:  style/prompt-pack/ep02/*.md, README.md, manifest.json,
         story/s1/ep02/PLAN-v2.md, pages.json (text only; ingest-art.py adds images), episode.json notes
Run:     python3 tools/build-ep02-pack.py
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

OUT = ROOT / 'style/prompt-pack/ep02'
PLANF = ROOT / 'story/s1/ep02/PLAN-v2.md'
EDIR = ROOT / 'story/s1/ep02'
# already made: the style plate, Sakshi's turn sheet and sheet (Ep 1), and Ep 1 panel 39 (the mended clay cart) saved as ref-cart.png
EXISTING = ['style-s1', 'sakshi-s1-turn', 'ref-sakshi', 'ref-cart']

CLOTH = ("Everyone is fully clothed in opaque plain cotton and wool wraps in earth colours (the fire-ground people may wear a little more wool and "
         "simple copper bangles, no more); bare feet; no gold, no armour, no weapons except herders' sticks, no turbans, no sacred thread, no forehead marks. "
         "ALL people have the same range of South Asian brown skin tones in every group: do not make any group lighter or darker than another, and no ethnic caricature. "
         "Adults look clearly adult, children look like children.")
NEGX = (', temples, idols, gods or deities, palaces, weapons, swastikas, an animal being killed, blood, modern objects, gold')

CH = {
    'konda': "KONDA at ten: a thin boy, brown skin, a short undyed wrap held by a waist-cord, hair cropped with one tuft tied up, bare feet, big watchful eyes, a healed scar on one knee",
    'konda-man': "KONDA at about thirty: lean with strong forearms, the same watchful eyes, a short beard, a plain wrap, calloused hands",
    'konda-son': "KONDA's son, about six: thin, the same watchful eyes, a short wrap, cropped hair",
    'dadi': "KONDA's grandmother (dadi), about sixty-five: small, a deeply lined face, thin white hair in a knot, a patched undyed wrap, a few copper bangles, strong thin hands",
    'vasu': "VASU at ten: a sturdy boy, a little rounder than Konda, a clean white cotton wrap, a thin grass cord round his wrist, hair in a top-knot, a bright eager face",
    'purohit': "VASU's father, the singer of the hymns, about forty: broad bare chest, a clean white cotton wrap, hair in a top-knot, a calm generous face, kind eyes",
    'elder': "the village ELDER, about seventy: bald with a white beard, sits very straight, a wool shawl, a wooden staff",
    'villager': "a broad villager of about thirty-five in a clean wool wrap, a tired face, not cruel",
}

VILLAGE = ("The village (identical in every picture): a loose village of round and rectangular reed-and-mud huts with thatched roofs, no brick; thorn-branch cattle pens; "
           "in the middle a wide ring of cleared, beaten earth with a shallow fire-pit at its centre (the fire-ground); the richer huts close around the ring; "
           "across a dry channel at the far edge a handful of poor huts, the last one the smallest; flat grassland, a wide river far behind, thin columns of smoke from villages on the horizon.")

ACTS = {1: 'The edge', 2: 'The fire', 3: 'The generous man', 4: 'The rhythm'}

# n, extra refs (sheets), dog, emotion, camera, scene, (unused), extra negative
PANELS = [
 (1, [], 'adult', 'dread',
  "ECU, dog height, macro 100mm. Light: low firelight from frame right. Blocking: the dog's black nose and whiskers at frame left, nostrils flared, thin ribbons of smoke crossing from frame right; her folded LEFT ear just in the top edge. Quiet zone: the black right third.",
  "Extreme close-up of an adult brown village dog's nose and whiskers lifting into drifting smoke at dusk, nostrils flared, grains of ash in the air; no people.", '', ', people'),
 (2, [], None, 'wonder',
  "EWS splash, low camera, 24mm. Light: low sun behind the horizon, the sky bleached. Blocking: the land a dark band across the lower third with tiny smoke columns; no one close. Quiet zone: the sky, upper half.",
  "The wide land of the seven rivers at dusk, about 1200 BCE: flat grassland under a huge bleached sky, a broad river very far away, dozens of thin smoke columns from scattered villages of round reed-and-mud huts, herds of cattle as dark shapes, a few circles of cleared earth with a small fire in each; no brick, no walls, no towers.", '', ', people close up'),
 (3, ['village'], None, 'dread',
  "WS, high camera, 35mm. Light: low sun from frame left. Blocking: the cleared fire-ground ring at centre-left with a cold fire-pit; across the dry channel a few poor huts, the last one at frame right with a thread of smoke. Quiet zone: sky, upper third.",
  VILLAGE + " Early evening, the day before a gathering: a few people small in the middle distance, none close.", '', ''),
 (4, [], 'adult', 'love',
  "Insert CU, dog height, 50mm. Light: low dawn sun from frame left. Blocking: an old woman's thin hand lays a torn piece of flatbread on a packed-earth threshold; a dog's nose and folded LEFT ear entering from frame right. Quiet zone: the black lower left.",
  "Close-up of an old woman's thin hand laying one torn piece of flatbread on the packed-earth threshold of a mud hut, a brown dog's nose and folded left ear just reaching it from the right edge of the frame.", '', ', faces'),
 (5, [], None, 'calm',
  "CU, eye level, 50mm. Light: dawn sun from behind-left, rim-lighting his hair. Blocking: Konda in his doorway frame centre-left, looking out toward the fire-ground; behind him the dark interior. Quiet zone: the right third, a dusty path.",
  "Konda, a thin ten-year-old boy, stands in the low doorway of the last mud hut at the edge of a village at dawn, looking out across a dry channel toward a cleared ring of earth in the distance.", '', ''),
 (6, ['village'], None, 'calm',
  "WS, eye level, 35mm. Light: low sun behind them. Blocking: KONDA frame left and VASU frame right sit side by side on a thorn cattle-pen fence, legs dangling, a clay toy cart between them; far behind, tiny, a woman herding cattle along the dry channel; the fire-ground and the edge huts on either side. Quiet zone: sky.",
  "Two ten-year-old boys, one thin in a plain wrap and one sturdier in a clean white wrap, sit on a thorn-branch fence between the cleared fire-ground and the poor huts at the village edge, a small clay toy cart between them; far behind, tiny, a wiry woman with a herding stick drives cattle along a dry channel.", '', ''),
 (7, ['cart'], None, 'love',
  "Insert CU, eye level, 85mm. Light: low sun from frame left. Blocking: two boys' hands (one thin, one rounder) turn the wheel of a small hand-made clay toy cart; one wheel is joined to the axle with a thick clay patch. Quiet zone: the black lower third.",
  "Close view of two boys' hands, one thin and one rounder, turning the wheel of a small hand-made toy cart (match the attached cart exactly), dust in the light; hands only, no faces.", '', ', faces'),
 (8, ['village'], None, 'hope',
  "WS, eye level, 35mm. Light: bright morning, low sun from behind. Blocking: a column of cattle led across the middle ground toward the fire-ground, villagers in clean cloth walking beside them, children running; the poor huts small at frame left. Quiet zone: sky.",
  VILLAGE + " Morning of a great gathering: a long column of cattle and villagers walking toward the fire-ground, dust rising.", '', ''),
 (9, [], None, 'calm',
  "MS, eye level, 35mm. Light: soft morning light from the doorway. Blocking: DADI crouched at a stone grinding-slab inside the doorway frame right, not looking up; KONDA in the doorway frame centre pulling on his wrap; VASU waiting outside at frame left, half in frame. Quiet zone: the black interior, upper right.",
  "Inside the low doorway of a poor mud hut: an old woman crouched at a stone grinding-slab, her head bent over the grain; a thin boy in the doorway pulling on his wrap, looking out; a sturdier boy in a clean white wrap waiting outside, eager.", '', ''),
 (10, [], 'adult', 'dread',
  "CU, dog height, 85mm. Light: last orange light low on the right. Blocking: Sakshi frame centre, nose lifted, mouth slightly open, LEFT ear folded toward camera; behind her out of focus, tethered bulls and a glow of fire. Quiet zone: the left third.",
  "Close view of an adult brown village dog at dusk lifting her nose to the wind, the fire-ground glow blurred behind her, tethered cattle as dark shapes; no people.", '', ', people'),
 (11, [], None, 'dread',
  "EWS splash, low camera, 24mm. Light: the fire itself, from the centre. Blocking: a very tall flame at frame centre on the cleared ring, rows of seated priests as black silhouettes before it, the crowd in a wide ring, and at the far right the poor huts where the fire's shadow just reaches them; two tiny boys at the ring's rim. Quiet zone: the black sky above the flame.",
  "Night at a village fire-ground: one very tall flame in the middle of a wide ring of beaten earth, a row of seated priests in white cloth as black silhouettes in front of it, a wide ring of villagers watching, tethered cattle at the edge, and at the far right the poor mud huts of the village edge catching the fire's long shadow; two tiny boys at the ring's rim.", '', ', faces close up'),
 (12, [], None, 'hope',
  "MS two-shot, eye level, 50mm. Light: firelight from frame right. Blocking: VASU frame right tugging KONDA's wrist toward the fire; KONDA frame left leaning back, uneasy; the crowd soft behind. Quiet zone: the black lower left.",
  "At the edge of the fire-lit ring, a sturdy boy in a clean white wrap tugs a thin boy by the wrist toward the fire, smiling; the thin boy leans back, unsure, looking at the ring of adults.", '', ''),
 (13, [], None, 'dread',
  "WS, eye level, 35mm. Light: the fire behind the priests; silhouettes. Blocking: five priests sit in a row facing the fire, the singer at the centre with his head tilted back and mouth open; one priest pours ghee from a long wooden ladle into the flames. Quiet zone: the black sky.",
  "Night: five priests in white cloth sit in a row facing a tall fire, the one at the centre (the singer, about forty) with his head tilted back and mouth open in song; at the left a priest pours ghee from a long wooden ladle into the flames; ladles and clay pots in front of them.", '', ''),
 (14, [], None, 'wonder',
  "CU, eye level, 85mm. Light: firelight from frame right on his face. Blocking: KONDA's face frame centre-left, lips moving, eyes wide, the glow in his eyes; VASU's shoulder soft at right. Quiet zone: the black left.",
  "Close view of a thin ten-year-old boy's face in firelight, lips moving silently with a song he cannot understand, eyes wide, the glow of the fire in them.", '', ''),
 (15, ['vasu'], None, 'dread',
  "ECU eyes strip, eye level, 100mm. Light: flame from frame right. Blocking: the singer's closed eyes and brow across the full width of the frame, sweat and firelight; his mouth out of frame. Quiet zone: the black lower third.",
  "Extreme close-up: only the closed eyes and brow of the singer-priest, lit by flame, a bead of sweat at the temple.", '', ', mouth, nose'),
 (16, [], None, 'dread',
  "EWS, low camera, 24mm. Light: flame. Blocking: smoke from the fire rising as one pillar into the night, sparks, with the silhouettes of the seated priests and the tiny rim of the crowd below. Quiet zone: the smoke and the black sky.",
  "A single pillar of smoke and sparks rising from a sacrificial fire into the night above a row of silhouetted priests and a ring of people; no figure in the smoke, no god, no face in the smoke.", '', ', faces'),
 (17, ['vasu'], None, 'dread',
  "CU, low camera, 50mm. Light: flame from below-right. Blocking: the singer's mouth and jaw, open in song, lit from below, beard, a ladle blurred in the foreground. Quiet zone: the black left.",
  "Close view of the singer-priest's open mouth and jaw lit from below by fire, beard and a wooden ladle blurred in the foreground.", '', ''),
 (18, ['vasu'], None, 'dread',
  "SPLASH, low camera, 35mm. Light: the flame behind the singer. Blocking: the singer standing with one arm raised, in full black silhouette against the flame, head thrown back, the flame's edge on his arm; the ring of the crowd a dark band below. Quiet zone: the black left.",
  "The singer-priest standing against a great flame, arm raised, in full black silhouette, head thrown back mid-song; a dark band of the crowd below him; the flame is the only light.", '', ', faces'),
 (19, [], 'adult', 'dread',
  "WS, low camera at boy height, 35mm. Light: flame from frame left. Blocking: from the boy's eye level, a ring of adult faces lit by fire, several heads turned toward us, expressionless; at the frame's bottom right KONDA's shoulder and the back of his head, the dog's head at his knee. Quiet zone: the black upper right.",
  "From a ten-year-old boy's eye level at the edge of a fire-lit ring: rows of adult villagers in wool and cotton, a few of them turning their heads toward us with blank, unreadable faces; in the bottom corner the back of the boy's head and shoulder and a brown dog's head at his knee.", '', ''),
 (20, [], None, 'dread',
  "CU, eye level, 85mm. Light: flame from frame right. Blocking: VASU's face frame centre, brows knit, looking at Konda, mouth half open mid-question; Konda out of focus behind. Quiet zone: the black left.",
  "Close view of a sturdy ten-year-old boy in a white wrap, brows knit, mouth half open as if mid-question, firelight on his face, looking at a boy out of focus beside him.", '', ''),
 (21, [], None, 'dread',
  "MS, eye level, 50mm. Light: flame from frame left. Blocking: the ELDER seated frame right on a low stool in the front row, leaning on his staff, looking calmly ahead, answering without turning; the two boys small at frame left. Quiet zone: the black upper left.",
  "A very old bald bearded man with a staff sits upright on a low stool in the front row at a fire-lit gathering, answering without turning his head; two small boys stand to one side.", '', ''),
 (22, [], None, 'grief',
  "ECU silence, low camera, 85mm. Light: flame from frame left, low. Blocking: a boy's two small bare feet on beaten earth, toes curled, the shadow of an adult's leg crossing them; one grain of ash falling. Quiet zone: the black upper two thirds.",
  "Extreme close-up of a thin boy's bare feet on dust, toes curled, the shadow of an adult man's leg crossing them, firelight; no faces.", '', ', faces'),
 (23, [], None, 'dread',
  "MS, eye level, 35mm. Light: flame from frame right. Blocking: a villager (face half in shadow, tired, not cruel) holds KONDA by the shoulder and steers him back from the ring toward the dark; VASU frame left, staring. Quiet zone: the black right.",
  "A broad villager in a clean wool wrap, face half in shadow and tired rather than cruel, holds a thin boy by the shoulder and steers him backward out of the firelight toward the dark; a sturdier boy in white stares after them.", '', ', hitting, violence'),
 (24, [], 'adult', 'anger',
  "SPLASH, dog height, 35mm. Light: a burning log's flame from frame right. Blocking: Sakshi frame centre-left, legs braced, lips drawn back mid-bark, standing between KONDA behind her at frame left and a raised arm holding a burning log at frame right; the log's flame is the brightest thing. Quiet zone: the black upper left.",
  "A brown village dog braced between a thin boy and a man's raised arm holding a burning log, lips drawn back, barking; the log's flame is the only light; the log-bearer's face is out of frame.", '', ', the log-bearer\'s face, blood, a dog being hit'),
 (25, ['village'], 'adult', 'grief',
  "WS, dog height, 35mm. Light: the distant fire behind. Blocking: Sakshi seated on the beaten earth at the exact edge where the firelight ends, her back to us; KONDA standing a few paces beyond her in the half-dark at frame right; the fire and the singers small and far at frame left. Quiet zone: the black right.",
  "A brown dog sits on beaten earth at the exact edge where firelight ends, her back to us, facing the dark; a few paces beyond her a thin boy stands in the half-dark; far to the left, small, a tall fire and a ring of people.", '', ''),
 (26, ['village'], None, 'dread',
  "EWS, high camera, 24mm. Light: the fire. Blocking: the whole ring from above: the fire, the priests, the crowd, and at the far rim two tiny figures apart, Konda in the dark edge and Vasu in the front row glancing back. Quiet zone: the black margin around.",
  "The whole village gathering seen from high above at night: a tall fire in a wide ring, rows of priests and a ring of villagers around it, and at the far dark rim of the ring one tiny boy standing alone, while in the front row another small boy looks back over his shoulder.", '', ''),
 (27, [], None, 'grief',
  "MS two-shot, eye level, 50mm. Light: one small clay lamp on the floor at frame left. Blocking: in a hut at night VASU frame right sits beside his father; the PUROHIT frame left, mending a wooden ladle, not looking up; the hearth glows behind. Quiet zone: the black upper.",
  "Night inside a mud hut lit by one clay lamp: a calm priest of about forty mending a wooden ladle on his knee, not looking up; his ten-year-old son sits beside him, looking at him, waiting for an answer.", '', ''),
 (28, ['vasu'], None, 'grief',
  "CU, eye level, 85mm. Light: lamp from below-left. Blocking: the PUROHIT's face frame right, eyes lowered on his work; Vasu's small face out of focus at left. Quiet zone: the black.",
  "Close view of the priest's calm face lit from below by a lamp, eyes lowered on his work; a boy's face out of focus at the left edge.", '', ''),
 (29, [], None, 'grief',
  "MS two-shot, eye level, 50mm. Light: lamp. Blocking: the PUROHIT frame left lays a hand on VASU's head; Vasu frame right looking up at him, searching. Quiet zone: the black upper.",
  "In a lamplit hut a priest lays a gentle hand on his son's head while the boy looks up at him, searching his face.", '', ''),
 (30, ['village'], None, 'calm',
  "WS, eye level, 35mm. Light: low cold sunrise from frame right. Blocking: the PUROHIT walks along the dry channel with a basket of flatbreads on his hip toward the poor huts, small; the fire-ground cold and grey behind him. Quiet zone: the sky.",
  VILLAGE + " Cold sunrise the morning after: a priest walks alone along the dry channel carrying a wide basket of flatbreads on his hip toward the poor huts of the edge.", '', ''),
 (31, [], 'adult', 'grief',
  "MS two-shot, eye level, 50mm. Light: sunrise from frame left. Blocking: at the last hut's threshold the PUROHIT at frame left holds out a flatbread to KONDA at frame right; DADI stands in the doorway behind Konda, hands folded, face in shadow; the dog at Konda's foot. Quiet zone: the black interior.",
  "At the threshold of the smallest mud hut a priest in white holds out one flatbread to a thin boy; behind the boy in the dark doorway his grandmother stands with folded hands, face in shadow; a brown dog sits at the boy's feet.", '', ''),
 (32, [], None, 'grief',
  "Insert CU, eye level, 85mm. Light: sunrise from frame left. Blocking: a big generous hand holds out one flatbread; a boy's thin hand rises to take it. Quiet zone: the black lower third.",
  "Close view of a man's big generous hand holding out one round flatbread and a thin boy's hand rising to take it; hands and bread only.", '', ', faces'),
 (33, [], 'adult', 'love',
  "Insert CU, dog height, 50mm. Light: sunrise low from frame left. Blocking: a boy's hand lays a torn first piece of the flatbread on the packed earth; a dog's nose and folded LEFT ear reach it from frame right. Quiet zone: the black upper left.",
  "Close view of a thin boy's hand laying a torn first piece of flatbread on packed earth in front of a mud hut; a brown dog's nose and folded left ear reach it from the right edge of the frame.", '', ', faces'),
 (34, ['vasu'], None, 'grief',
  "ECU silence, eye level, 85mm. Light: sunrise. Blocking: the PUROHIT's lowered eyes and the line of his cheek, looking down at the piece of bread on the ground, not at the boy. Quiet zone: the black.",
  "Extreme close-up of a calm priest's lowered eyes and cheek in sunrise light, looking down; no mouth.", '', ', mouth'),
 (35, [], 'adult', 'hope',
  "MS, dog height, 35mm. Light: faint moon from frame left. Blocking: Sakshi at frame right lifting her head, nose toward the dark path; at the far end of the path, small and pale, a boy's figure creeping toward the poor huts. Quiet zone: the black left.",
  "Night: a brown dog at the right of the frame lifts her head, nose toward a dark path; far down the path, small and pale in the moonlight, a boy in a white wrap creeps toward the poor huts.", '', ''),
 (36, [], 'adult', 'love',
  "MS two-shot, low, 35mm. Light: the moon behind them, rim light. Blocking: KONDA and VASU sit side by side on the bank of the dry channel, knees drawn up, looking at each other, whispering; Sakshi lying a pace away. Quiet zone: the moon-bleached sky above.",
  "Two ten-year-old boys, one thin and one in a white wrap, sit side by side on the bank of a dry channel at night, knees drawn up, whispering and looking at each other; a brown dog lies a pace away.", '', ''),
 (37, [], None, 'love',
  "CU two-shot, eye level, 85mm. Light: moon rim light. Blocking: the two boys' faces close together at frame centre, VASU's mouth shaping a word, KONDA copying; sparks of the dying fire far behind in soft focus. Quiet zone: the black upper corners.",
  "Close view of two boys' faces side by side at night, the sturdier one shaping a word with his mouth and the thin one copying it, the glow of a dying fire far behind them out of focus.", '', ''),
 (38, [], None, 'grief',
  "WS, low camera, 35mm. Light: the far glow of fire embers at frame left; a lit doorway far at frame right. Blocking: VASU running away from us along the dry channel toward a doorway where his father stands in silhouette; KONDA small and frozen at frame left foreground, his back to us. Quiet zone: the black upper.",
  "Night: a boy in a white wrap runs away along a dry channel toward a lit doorway where a man stands in silhouette; in the foreground, small, a thin boy stands frozen with his back to us.", '', ''),
 (39, ['village'], 'adult', 'grief',
  "EWS silence, low camera, 24mm. Light: the moon. Blocking: the last hut's threshold at the far edge: KONDA sitting on the step with Sakshi lying beside him; the dead fire-ground a pale circle beyond the dry channel. Quiet zone: the sky.",
  VILLAGE + " Night, moon: a thin boy sits on the step of the smallest hut beside a lying brown dog, the cold fire-ground a pale circle beyond the dry channel.", '', ''),
 (40, ['village'], None, 'hope',
  "MS, eye level, 35mm. Light: late-afternoon low sun from frame right. Blocking: Konda alone at the edge, mending a thorn fence, humming with his mouth barely open, his face turned away from the fire-ground, which is small and far at frame left. Quiet zone: the sky.",
  "A thin ten-year-old boy mends a thorn-branch fence alone at the edge of the village, humming with his mouth barely open, his face turned away from the fire-ground, which is small and far behind him.", '', ''),
 (41, [], None, 'grief',
  "Insert CU, eye level, 85mm. Light: soft light from the doorway. Blocking: DADI's two thin hands on the grinding-stone, frozen mid-turn; beyond the doorway, out of focus, Konda's back. Quiet zone: the black.",
  "Close view of an old woman's two thin hands resting on a stone grinding-slab, frozen mid-turn; beyond the doorway, out of focus, a boy's back.", '', ', faces'),
 (42, ['cart'], None, 'love',
  "Insert CU, eye level, 85mm. Light: a shaft from a small window. Blocking: the small clay toy cart on a ledge in the hut wall, its mended wheel with the thick joint in the foreground, a thin layer of dust. Quiet zone: the black.",
  "The small hand-made clay toy cart on a ledge of a mud hut wall (match the attached cart exactly), its mended wheel in the foreground, dust lit by a shaft of light.", '', ', people'),
 (43, ['village'], None, 'dread',
  "EWS, high camera, 24mm. Light: cold grey dawn. Blocking: the fire-ground the morning after: a cold black fire-pit, ash blown in curves, scattered pots, a few tiny footprints crossing the beaten earth toward the dry channel. Quiet zone: the sky.",
  VILLAGE + " Cold grey dawn after the gathering: the empty fire-ground, a black cold fire-pit, ash blown in curves across the earth, scattered clay pots and a few small footprints leading toward the dry channel.", '', ', people'),
 (44, [], None, 'dread',
  "WS, high camera, 35mm. Light: low morning sun. Blocking: seen from behind, about fifteen boys sit in rows on the ground before a teacher who sings a line, mouths open; at the far back edge, apart, one small boy sits just beyond the last row, listening. Quiet zone: the sky, upper.",
  "Morning: about fifteen boys in white cloth seen from behind, sitting in tidy rows on the ground and repeating a line after an adult teacher in front; at the far back edge, apart from the rows, one small boy in a plain wrap sits just beyond the last row, listening.", '', ''),
 (45, ['village'], None, 'hope',
  "MS two-shot, low camera, 35mm. Light: low sun from behind. Blocking: KONDA at about thirty at frame right mends a thorn fence at the edge, humming; a little boy of about six at frame left sits on the ground watching him with the same watchful eyes; the far fire-ground a pale circle. Quiet zone: the sky.",
  "At the edge of a village a lean man of about thirty with a short beard mends a thorn-branch fence, humming; beside him on the ground a thin boy of about six watches him with the same watchful eyes; the cleared fire-ground far behind them.", '', ''),
 (46, [], 'adult', 'dread',
  "ECU, dog height, 100mm. Light: the faint glow of embers far off. Blocking: Sakshi's head in black silhouette, her pricked RIGHT ear in the foreground turning toward the dark; far off a pinprick of orange. Quiet zone: the black.",
  "Extreme close-up of a dog's pricked right ear in black silhouette against a faint dark-orange glow, turning toward a sound; nothing else.", '', ', people'),
]


# ---------------------------------------------------------------- Hindi text. (voice, who, line); voice: n narrator, p people, c chant
N, P, C = 'narrator', 'people', 'chant'
TEXT = {
 1: [(N, '', "सदियाँ बीतीं। ईंटों की वे गलियाँ मिट्टी में लौट चुकी थीं।"), (N, '', "जो गंध कभी क्षितिज पर थी, अब चौखट तक आ पहुँची थी: धुआँ, घी और ढोर।")],
 2: [(N, '', "ऋचाएँ इस धरती को सात नदियों का देश कहती थीं। यहाँ कोई ईंट नहीं जोड़ता था।"), (N, '', "यहाँ धन गायों में गिना जाता था, और आग को खिलाया जाता था।")],
 3: [(N, '', "गाँव के बीच आग का घेरा था। उसके बाहर, सूखी नहर के पार, बस्ती का किनारा।"), (N, '', "ऋचाएँ कुछ लोगों को ‘दास’ कहती थीं, शत्रु के अर्थ में। किनारे वाले किस नाम से पुकारे जाते थे, कोई नहीं जानता।")],
 4: [(N, '', "किनारे की आख़िरी झोंपड़ी में दादी रोज़ पहली रोटी चौखट पर रखती थी। क्यों, यह उसे भी नहीं पता था। उसकी दादी भी रखती थी।"), (N, '', "चौखट पर जो बैठी थी, उसका बायाँ कान मुड़ा था।")],
 5: [(N, '', "कोंडा। ढोर चराने वाली का बेटा, बरसात में जन्मा।"), (N, '', "जिन गायों का दूध गाँव पीता था, उनमें एक भी उसकी नहीं थी।")],
 6: [(N, '', "वसु का बाप ऋचाएँ गाता था। वसु और कोंडा एक ही बरसात में पैदा हुए थे।"), (N, '', "उनके खेल की जगह बीच की थी: आग के घेरे और किनारे के बीच।")],
 7: [(N, '', "गाड़ी मिट्टी की थी, और उसका एक पहिया कभी जोड़ा गया था। वह कितने हाथों से होकर यहाँ पहुँची, कोई नहीं जानता।"), (P, 'वसु', "इसके पहिए सच में घूमते हैं।"), (P, 'कोंडा', "दादी की है। टूटी तो दादी मुझे तोड़ेगी।")],
 8: [(N, '', "उस दिन मुखिया ने यज्ञ रखा था।"), (P, 'भीड़ में से', "सुना है, सौ गायें दान होंगी।")],
 9: [(P, 'वसु', "आज बापू गाएँगे। तू आगे से देखना।"), (N, '', "दादी ने चक्की से आँख नहीं उठाई।"), (P, 'दादी', "वसु आग वालों का है। तू किनारे से देख।")],
 10: [(N, '', "साक्षी को आग से पहले चर्बी की गंध आई।"), (N, '', "फिर बँधे बैल की साँस, तेज़ और गरम।")],
 11: [(N, '', "आग इतनी ऊँची उठी कि किनारे की झोंपड़ियों पर उसकी परछाईं गिरने लगी।")],
 12: [(P, 'वसु', "आ ना। यहाँ से दिखता है।"), (P, 'कोंडा', "यहाँ से भी दिखता है।"), (P, 'वसु', "डर मत। मेरे बापू गा रहे हैं।")],
 13: [(N, '', "ऋचाएँ लिखी नहीं जाती थीं। वे बाप के मुँह से बेटे के कान में उतरतीं, और वहाँ से उसके बेटे के कान में।"), (N, '', "एक अक्षर इधर-उधर नहीं।")],
 14: [(N, '', "कोंडा को शब्द समझ नहीं आए। लय आ गई।"), (N, '', "वह होंठों में उसे दोहराने लगा।")],
 15: [(C, 'पुरोहितों का स्वर', "हज़ार सिर वाला पुरुष। हज़ार आँखें, हज़ार पाँव।")],
 16: [(N, '', "उसी की आहुति से घोड़े बने, गायें बनीं, ऋचाएँ और छंद बने।")],
 17: [(C, 'पुरोहितों का स्वर', "जब उन्होंने पुरुष को बाँटा, कितने हिस्से किए?"), (C, 'पुरोहितों का स्वर', "उसका मुख क्या था? भुजाएँ क्या? जाँघें और पाँव क्या कहलाए?")],
 18: [(C, 'पुरोहितों का स्वर', "ब्राह्मण उसका मुख था। भुजाओं से राजन्य बना।"), (C, 'पुरोहितों का स्वर', "जाँघें वैश्य हुईं। पाँवों से शूद्र जन्मा।")],
 19: [(N, '', "आख़िरी शब्द पर कुछ सिर कोंडा की ओर मुड़े। किसी ने उससे कुछ नहीं कहा।"), (N, '', "साक्षी को उसके पसीने में डर की गंध आई।")],
 20: [(N, '', "वसु ने वही पूछा जो उसकी समझ में नहीं आया।"), (P, 'वसु', "पाँव से? पाँव से कोई कैसे निकलता है?")],
 21: [(P, 'वसु', "और कोंडा? वह किससे निकला?"), (N, '', "गाँव के सबसे बूढ़े ने, जो हर यज्ञ की पहली पंक्ति में बैठता था, जवाब दिया।"), (P, 'बुज़ुर्ग', "सूक्त में जो है, वही है।")],
 22: [],
 23: [(P, 'एक आदमी', "चल, पीछे। किनारे का छोरा आग तक आ गया।")],
 24: [(N, '', "साक्षी दोनों के बीच आ खड़ी हुई और भौंकी।"), (N, '', "जलती लकड़ी उठी।")],
 25: [(N, '', "वह दस क़दम पीछे हटी, फिर बैठ गई, ठीक रोशनी के किनारे पर, जहाँ कोंडा खड़ा था।"), (N, '', "दो बार उसे भगाया गया। दो बार वह लौटी।")],
 26: [(N, '', "लय एक पल को भी नहीं रुकी।")],
 27: [(N, '', "उस रात वसु अपने बाप के पास बैठा रहा, जब तक चूल्हे की आग धीमी नहीं पड़ गई।"), (P, 'वसु', "बापू, कोंडा को धक्का क्यों दिया?"), (P, 'पुरोहित', "मैंने नहीं दिया।")],
 28: [(P, 'वसु', "तो रोका क्यों नहीं?"), (P, 'पुरोहित', "मैं गा रहा था।")],
 29: [(P, 'पुरोहित', "कल से उसे आग के पास मत लाना। उसके लिए भी यही ठीक है।"), (P, 'वसु', "और खेलने?"), (P, 'पुरोहित', "खेल लेना। किनारे पर।")],
 30: [(N, '', "वसु का बाप दानी आदमी था। उस गाँव में उससे ज़्यादा कोई नहीं बाँटता था।"), (N, '', "अगली सुबह वह रोटियों की टोकरी लेकर बस्ती के किनारे तक आया।")],
 31: [(N, '', "उसने कोंडा को रोटी दी। दादी चौखट पर चुप खड़ी रही।"), (P, 'पुरोहित', "ले। खा ले।")],
 32: [(N, '', "‘जो अकेला खाता है, वह अकेला पाप खाता है।’"), (N, '', "यह भी ऋग्वेद की ऋचा थी। उसी मंडल की।")],
 33: [(N, '', "कोंडा ने पहला टुकड़ा ज़मीन पर रखा।")],
 34: [],
 35: [(N, '', "साक्षी ने उसे अँधेरे में सूँघ लिया: घी और धुआँ, और उनके नीचे वसु की अपनी गंध।"), (N, '', "वह भौंकी नहीं।")],
 36: [(P, 'वसु', "तू सच में पाँव से निकला?"), (P, 'कोंडा', "माँ से निकला। तू?"), (P, 'वसु', "माँ से।"), (P, 'कोंडा', "तो?"), (P, 'वसु', "बापू को मत बताना।")],
 37: [(P, 'कोंडा', "हज़ार सिर... हज़ार आँखें..."), (P, 'वसु', "ऐसे नहीं। सहस्रशीर्षा पुरुषः। बोल।"), (P, 'कोंडा', "सहस्र... शीर्षा...")],
 38: [(P, 'पुरोहित', "वसु। घर आ।"), (N, '', "वसु घर की ओर दौड़ा। कोंडा के मुँह में आधा शब्द रह गया।")],
 39: [],
 40: [(N, '', "उस दिन से कोंडा सूक्त की लय गुनगुनाने लगा।"), (N, '', "धीमे, ताकि आग तक न पहुँचे।")],
 41: [(N, '', "दादी की चक्की एक पल रुकी। फिर चल पड़ी।")],
 42: [(N, '', "गाड़ी ताक पर रखी रही। उसका जोड़ अब तक नहीं खुला था।")],
 43: [(N, '', "आज तुम पूछो कि यह शाम कब हुई थी, तो कोई तारीख़ नहीं मिलेगी।"), (N, '', "सूक्त मिलता है: ऋग्वेद के दसवें मंडल में, जिसे सबसे बाद की परत माना जाता है।")],
 44: [(N, '', "ऋग्वेद के एक हज़ार अट्ठाईस सूक्तों में ‘शूद्र’ शब्द एक ही बार आता है। इसी सूक्त में।"), (N, '', "विद्वान इसे समाज की तस्वीर कम, एक आदर्श अधिक कहते हैं।")],
 45: [(N, '', "कोंडा बड़ा हुआ। लय उसके साथ बड़ी हुई, किनारे पर, धीमे।"), (N, '', "उसका बेटा उसे सुनता रहा।")],
 46: [(N, '', "साक्षी का सीधा कान उसी ओर घूम गया।")],
}

INV = 'यह दृश्य और इसके संवाद हमारी रचना हैं।'
# n -> (tags, sources, note)
META = {
 1: (['documented-observed', 'inferred'], ['narasimhan2019', 'thapar2002'], 'सदियों का अंतराल कथा का है। दूसरी सहस्राब्दी ई.पू. में स्टेपी-संबंधी वंशानुगत मिश्रण आनुवंशिक अध्ययनों में दर्ज है (नरसिम्हन 2019); पशुपालकों का धुआँ-ढोर वाला चित्र अनुमान (inferred) है। साक्षी की वंश-रेखा हमारी रचना है।'),
 2: (['documented-text', 'inferred'], ['rigveda-jb2014', 'thapar2002'], 'ऋग्वेद ‘सात नदियों’ (सप्त सिंधवः) का बार-बार ज़िक्र करता है, और धन का माप गायें थीं (documented-text)। ऋग्वैदिक बस्तियों में ईंट का न होना पुरातात्त्विक प्रमाण की कमी पर टिका अनुमान है।'),
 3: (['documented-text', 'inferred', 'invented'], ['rigveda-jb2014', 'thapar2002'], 'ऋचाओं में ‘दास’ और ‘दस्यु’ शब्द शत्रु के अर्थ में आते हैं (documented-text)। यह स्पष्ट नहीं कि वे सिंधु सभ्यता के लोगों के वंशज थे; किसी वर्तमान समूह को उनका वंशज नहीं कहा गया। गाँव का नक्शा हमारी रचना है।'),
 8: (['documented-text', 'invented'], ['rigveda-jb2014', 'thapar2002'], 'दान-स्तुति (दानस्तुति) सूक्तों में पुरोहितों को सैकड़ों गायें दान मिलने का वर्णन है (documented-text)। सौ की संख्या और यह यज्ञ हमारी रचना है।'),
 13: (['documented-observed', 'inferred'], ['thapar2002', 'rigveda-jb2014'], 'ऋचाओं का मौखिक संचरण, अक्षरशः कंठस्थ, सदियों तक इसी तरह चला (documented, observed); लिखित रूप बहुत बाद में आया। इस गाँव और इस शाम का वर्णन हमारी रचना है।'),
 15: (['documented-text'], ['rigveda-griffith', 'rigveda-jb2014'], 'ऋग्वेद 10.90.1: ‘सहस्रशीर्षा पुरुषः सहस्राक्षः सहस्रपात्’। हिंदी भावानुवाद ग्रिफ़िथ के अंग्रेज़ी से हमारा है; जैमिसन-ब्रेरटन से मिलाना बाक़ी है।'),
 16: (['documented-text'], ['rigveda-griffith'], 'ऋग्वेद 10.90.8–10: उस यज्ञ से पशु, ऋचाएँ और छंद उत्पन्न होते हैं। भावानुवाद हमारा है।'),
 17: (['documented-text'], ['rigveda-griffith', 'rigveda-jb2014'], 'ऋग्वेद 10.90.11: ‘जब उन्होंने पुरुष को बाँटा, कितने हिस्से किए? उसका मुख क्या था, भुजाएँ क्या, जाँघें और पाँव क्या कहलाए?’ भावानुवाद हमारा है।'),
 18: (['documented-text'], ['rigveda-griffith', 'rigveda-jb2014'], 'ऋग्वेद 10.90.12: मुख से ब्राह्मण, भुजाओं से राजन्य, जाँघों से वैश्य, पाँवों से शूद्र। यह सूक्त दसवें मंडल में है, ऋग्वेद की सबसे बाद की परत में। भावानुवाद हमारा है।'),
 32: (['documented-text'], ['rigveda-griffith', 'rigveda-jb2014'], 'ऋग्वेद 10.117.6 (ग्रिफ़िथ: ‘All guilt is he who eats with no partaker’); यह सूक्त दान की प्रशंसा है, 10.90 का खंडन नहीं। कथा में पुरोहित इसी पर चलने वाला दानी आदमी है; यह चित्रण हमारी रचना है।'),
 37: (['documented-text', 'invented'], ['rigveda-griffith'], 'पहला पद ऋग्वेद 10.90.1 का है। लड़कों का यह संवाद हमारी रचना है।'),
 43: (['inferred'], ['rigveda-jb2014', 'thapar2002'], 'ऐसे किसी यज्ञ का कोई प्रमाण नहीं; सूक्त का है। पुरुष सूक्त (10.90) दसवें मंडल में है, जिसे ऋग्वेद की सबसे बाद की परत माना जाता है (विद्वानों का मत)।'),
 44: (['documented-text', 'inferred'], ['basham1989', 'sharma1990', 'rigveda-jb2014'], '‘शूद्र’ शब्द ऋग्वेद में केवल 10.90 में आता है: यह बासम और शर्मा के हवाले से (विकिपीडिया के उद्धरण के ज़रिए); मूल पुस्तकें पढ़ने तक अपुष्ट। जैमिसन-ब्रेरटन: ऋग्वेद में ‘एक विस्तृत, बहुत-विभाजित जाति-व्यवस्था का कोई प्रमाण’ नहीं, और वर्ण ‘सामाजिक आदर्श है, सामाजिक यथार्थ नहीं’ (यह सार विकिपीडिया से लिया गया; मूल पाठ पढ़ना बाक़ी)।'),
}

NEG = L.NEG
SHEET_CANVAS = ('Canvas: a 3:2 landscape image (1536 x 1024 pixels). A reference sheet, not a scene: plain dark charcoal-grey ground, evenly lit by one soft light '
                '(the core hard-light rule is relaxed for sheets), no text, no labels, no frames.')


def pid(n):
    return f's1e02-p{n:02d}'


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

SHEETS = [
 ('konda', 'Reference sheet: Konda at 10 and 30, his grandmother and his son', ['style-s1'],
  'A group of four standing figures in a row, front view, same scale, on a plain ground: (left) KONDA at ten, (second) KONDA at about thirty, (third) his GRANDMOTHER, (right) his SON at about six; above them, a head-and-shoulders close-up of Konda at ten and at thirty.',
  [CH['konda'], CH['konda-man'], CH['dadi'], CH['konda-son']], 'Konda is in {n} of the 46 pictures; the edge of the village is seen through his family.'),
 ('vasu', 'Reference sheet: Vasu, his father the singer, and the elder', ['style-s1'],
  'Three standing figures in a row, front view, same scale, on a plain ground: (left) VASU at ten, (centre) his FATHER the singer-priest, (right) the village ELDER; above them, a head-and-shoulders close-up of the father.',
  [CH['vasu'], CH['purohit'], CH['elder']], 'The boy, his father and the elder (in {n} pictures): the people at the fire.'),
 ('village', 'Reference sheet: the village, the fire-ground and the edge', ['style-s1'],
  'Three views of the SAME place on a plain ground: (top) the whole village seen from a little height, the fire-ground ring in the middle and the dry channel and poor huts at the far edge; (bottom left) the fire-ground close, a shallow fire-pit in beaten earth with a row of ladles and clay pots; (bottom right) the last, smallest hut at the edge with its doorstep. No people, no animals.',
  [VILLAGE], 'The village is in {n} of the 46 pictures; the fixed place of the fire against the edge depends on it.'),
]

REF_DESC = {
    'konda': 'character sheet: copy the identity of this boy at ten and at thirty, his grandmother and his son; ignore its layout',
    'vasu': 'character sheet: copy the identity of this boy, his father the singer and the elder; ignore its layout',
    'village': 'location sheet: copy the huts, the fire-ground ring, the dry channel and the edge huts; ignore its layout and viewpoint',
    'cart': 'the small mended clay toy cart from Episode 1: copy this cart exactly, its shape and the thick patched joint of its wheel',
    'sakshi': 'Sakshi at three ages: copy her anatomy and her three marks exactly at the age shown in the scene; ignore its layout',
    'style-s1': L.REF['style-s1'],
    'sakshi-s1-turn': L.REF['sakshi-s1-turn'],
}
for k in ('konda', 'vasu', 'village', 'cart', 'sakshi'):
    REF_DESC['ref-' + k] = REF_DESC[k]

_cast = {
    4: ['dadi'], 5: ['konda'], 6: ['konda', 'vasu'], 7: ['konda', 'vasu'], 9: ['dadi', 'konda', 'vasu'], 12: ['vasu', 'konda'],
    13: ['purohit'], 14: ['konda', 'vasu'], 15: ['purohit'], 17: ['purohit'], 18: ['purohit'], 19: ['konda'], 20: ['vasu'],
    21: ['elder', 'vasu', 'konda'], 22: ['konda'], 23: ['konda', 'vasu', 'villager'], 24: ['konda'], 25: ['konda'], 26: ['konda', 'vasu'],
    27: ['purohit', 'vasu'], 28: ['purohit', 'vasu'], 29: ['purohit', 'vasu'], 30: ['purohit'], 31: ['purohit', 'konda', 'dadi'],
    32: ['purohit', 'konda'], 33: ['konda'], 34: ['purohit'], 35: ['vasu'], 36: ['konda', 'vasu'], 37: ['konda', 'vasu'],
    38: ['vasu', 'purohit', 'konda'], 39: ['konda'], 40: ['konda'], 41: ['dadi'], 45: ['konda-man', 'konda-son'],
}
KEYREF = {'konda': 'konda', 'konda-man': 'konda', 'konda-son': 'konda', 'dadi': 'konda', 'vasu': 'vasu', 'purohit': 'vasu', 'elder': 'vasu'}

def build_panel(p):
    n, refs, dog, emo, cam, scene, words, neg = p
    cast_keys = _cast.get(n, [])
    refs = [r for r in dict.fromkeys(refs) if r != 'sakshi']
    # derive character sheet refs from the cast, plus lane and sakshi
    sheet_refs = list(dict.fromkeys(KEYREF[k] for k in cast_keys if k in KEYREF))
    sheet_refs += [r for r in p[1] if r not in sheet_refs and r != 'sakshi']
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
        negs = NEG + L.NEG_DOG + NEGX + neg + '.'
    else:
        negs = NEG + NEGX + neg + '.'
    parts.append(negs)
    body = head + '\n\n'.join(parts)
    return att, att_txt, body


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
        title = f'Act {act_of(n)} p{n:02d}: ' + p[7].split('.')[0][:70] if False else f'Ep 2, panel {n:02d} ({ACTS[act_of(n)]}, {p[3]})'
        md = (f'# Ep 2, panel {n:02d}: {ACTS[act_of(n)]} ({p[3]})\n\nSave as `{name}.png` (keep ChatGPT\'s file name; the ingest script renames by generation time).\n\n'
              f'New ChatGPT chat, outside any Project. Attach the images below, then copy the whole block (copy button) and paste it.\n\n'
              f'**Attach:** {att_txt}\n\n**Planned words (for context, not part of the prompt):** {p[6]}\n\n## Prompt\n```text\n{body}\n```\n')
        (OUT / f'{name}.md').write_text(md)
        items.append((name, att, title))
    order = plan(items, EXISTING)
    order = [d for d in order if d['role'] == 'ref'] + sorted((d for d in order if d['role'] == 'leaf'), key=lambda d: d['id'])
    write_manifest(OUT / 'manifest.json', 'art-inbox/s1e02', order, EXISTING)
    readme = OUT / 'README.md'
    intro = INTRO
    readme.write_text(intro + '<!-- table -->\n' + readme_table(order, EXISTING))
    plan_md()
    print(f'Wrote {len(items)} prompts ({len(SHEETS)} sheets + {len(PANELS)} panels), manifest and README to {OUT.relative_to(ROOT)}')



def act_of(n):
    return 1 if n <= 10 else 2 if n <= 26 else 3 if n <= 38 else 4


INTRO = """# Episode 2 image pack: 3 reference sheets + 46 panels

Plan: [`story/s1/ep02/PLAN-v2.md`](../../../story/s1/ep02/PLAN-v2.md). Prompts are generated by `tools/build-ep02-pack.py`; edit that file, not the prompts. The look is the approved looks-v4 S1 core (the round-2 city plate), same as Episode 1.

**You need on hand (already made):** `style-s1.png`, `sakshi-s1-turn.png` (in `app/public/art/showcase/` on the preview branch), **`ref-sakshi.png` from Episode 1** (your Ref folder), and **`ref-cart.png`**: make it by saving a copy of Episode 1's panel 39 ("Priya's Clay Cart at Dawn.png") under that name. The cart in every Ep 2 picture is copied from it.

**How:** make them in table order, **a new ChatGPT chat for each**, attaching what the row says. **Rows 1-3 are the new reference sheets: rename each one exactly as the row says**, because later prompts attach them. Rows 4-49 are the panels: **keep ChatGPT's file names**, make them in table order, and delete rejected retries (Claude matches unnamed files to panels by generation time and then checks each by eye). Put everything in your folder, or in `art-inbox/s1e02/inbox/` on the preview branch.

**Check every Sakshi:** LEFT ear folded, RIGHT ear up, pale LEFT front foot, kinked tail tip (ChatGPT often mirrors). **Check every frame against its Camera line.** Note any error you spot; Claude keeps the errors sheet (`story/s1/ep02/IMAGE-ERRORS.md`). If a sheet comes out wrong, redo that sheet before the panels that attach it.

"""

PLAN_HEAD = """# Ep 2 plan v2: the edge of the fire (for approval)

Status: plan, image pack and the full Hindi text (`pages.json`, 46 panels, checked by `tools/fact-gate.mjs`) are all written the same way as Ep 1 v2. Title changed from "The Hymn and the Hierarchy" to **आग का किनारा / The Edge of the Fire**: the hymn is not a ladder in the text, and the episode is about where people were made to stand.

Voice (decided 2026-12-11, as Ep 1 v2): an unnamed teller who speaks to you (तुम) at openings and endings, never says मैं, leads with narration; spoken bubbles only where the words are the event. Chant lines are the hymn itself. Facts are never exaggerated.

## What changed from the first Ep 2 (46 pages, old voice)
| First Ep 2 | New Ep 2 |
|---|---|
| "प्रिया के शहर का ख़ून इन दोनों लड़कों में बहता था" (a descent claim) | **Cut.** Nobody can say whose children anyone is; the teller says so about the word "दास" (panel 3) |
| Konda and Vasu appear with no background or wants | The teller gives each a background and a want before they speak (panels 5, 6, 9, 30) |
| About 20 two-line matched exchanges | **13 short exchanges**, each an event: a question, a refusal, a gift, a lesson in whispers |
| The generous priest appears only after the hymn | He is introduced as a giver (panel 30) **before** the hymn's cost lands on the next morning's gift, so there is no villain in the room |
| Ends on a Record card | Ends on **Sakshi's ear turning toward a hummed rhythm**, which hands Ep 3 its first image (the boy who learns the chant from outside the wall) |
| The date of the scene is assumed | Panel 43 tells the reader plainly: **no evidence for the evening; the hymn is what survives, in the latest layer** |
| Dasa line only in the notes | One honest line in the story (panel 3), with the contested link left open |

## Cast and what each wants
| Who | Background (tag) | Wants |
|---|---|---|
| **Konda**, 10 | son of a woman who herds the fire-ground people's cattle; milk he never drinks (invented) | to see the fire from the front, because Vasu asked |
| **Dadi**, his grandmother | keeps the first-roti habit without knowing why (invented; thread from Ep 1) | to keep Konda at the edge, for his own safety; she never says why |
| **Vasu**, 10 | son of the singer; learns verses by ear (invented) | for his friend to stand beside him; to understand a thing nobody explains |
| **The singer-priest**, Vasu's father | a giver, known for it; the verse "all guilt is he who eats with no partaker" is his own tradition (invented person; verse documented) | that not one syllable is out of place |
| **The elder** | sits first row at every rite (invented) | that what is in the hymn stay the answer |
| **Sakshi** | the line goes on at Dadi's threshold; her place is the edge (invented, as in Ep 1) | to be where Konda is |

## The four acts
1. **The edge** (panels 1-10): the smoke has arrived; a village with a fire in the middle and a rim; Konda and Vasu, the cart, the roti; the day of the gathering. *Warmth under dread.*
2. **The fire** (11-26): one evening, one crisis window. The hymn is sung, the last word turns heads, a child asks, the elder answers, Konda is moved back, Sakshi stands between and is driven off twice. *Dread to the peak (panel 24).*
3. **The generous man** (27-38): that night and the next day. The father says "I was singing"; the same man brings bread; Konda lays the first piece on the ground for the dog; Vasu creeps out and teaches him the verse by whisper. *Grief to love.*
4. **The rhythm** (39-46): Konda hums it softly so it won't reach the fire; Dadi's stone stops once; the cart on its ledge; the teller tells you the honest limits; Konda grown; the ear. *The ring.*

## Rules for the writing (from the study, applied)
- Every spoken exchange is introduced by the teller (who, where, what they want) before anyone speaks.
- Registers: प्रसाद for life, माधुर्य for love, ओज only at panels 2, 11, 18, 24.
- Prolepsis once (panel 45: Konda grown, his son listening). No hyperbole from the teller.
- No caption describes its picture; each adds smell, time, history or the future.
- No villain in the room: the man who steers Konda back is tired; the elder only repeats the hymn; the father is generous. The question is who will say "no".
- Never claim anyone descends from anyone. All people, in every group, are drawn with the same range of skin tones; no "invader" look.
- The animal sacrifice is never shown, only smelled (panel 10).
- Facts tagged `documented` go to the sources panel: RV 10.90.1, 11, 12 and 10.117.6; the oral transmission; dasa as an enemy label; cattle as wealth; the hymn in the latest layer.

## Panel list
Linked prompts below. Image numbers match the pack: panel N is `s1e02-pNN`.

"""

PLAN_TAIL = """
## Image plan
- 3 new reference sheets first (Konda's family, Vasu's family and the elder, the village), then 46 panels in story order. Reused from Ep 1: `ref-sakshi` and `style-s1`; `ref-cart` is Ep 1 panel 39 saved under that name. Index with a link for every prompt: [`style/prompt-pack/ep02/README.md`](../../../style/prompt-pack/ep02/README.md).
- Camera notes: the fire is always the one hard light after dark, so every night face is lit from the fire's side; the fire-ground is frame-left and the edge frame-right in the wide shots (panels 3, 25, 26, 39, 40, 43), so the reader always knows which side Konda stands on. The splash peaks are panels 2, 11, 18 and 24.
- Sakshi appears in {dogn} of the 46 panels; she is not hurt on screen (panel 24 ends before the log falls).

## Decisions I made (shout if you disagree)
1. Konda and Vasu stay (their names are already threaded into Ep 3's plan); the new title is mine.
2. The priest is a giver, not a villain, and uses the very hymn about sharing (RV 10.117.6) that sits beside the one that wounds. That the same man holds both verses is the episode's point.
3. The word "दास" gets one honest line (panel 3) and no claim about who anyone's ancestors were.
4. The teller admits the evening has no date and the hymn is the latest layer (panel 43). This costs some spell and buys trust.
5. The Sakshi in this episode is not hurt on screen. Her body is shown only in eps 3, 8, 23.
6. Konda's mother is only seen far away (panel 6) to keep the cast small; she is not given lines.
"""


def plan_md():
    rows = ['| # | Act | Emotion | Shot (camera) | Picture | Words planned (T = teller, B = spoken, H = hymn) |', '|---|---|---|---|---|---|']
    for p in PANELS:
        n, refs, dog, emo, cam, scene, words, neg = p
        short = scene.replace(VILLAGE + ' ', '')[:150].rsplit(' ', 1)[0].replace('|', '/') + '...'
        w = ' '.join(('H: ' if v == 'chant' else 'B: ' if v == 'people' else 'T: ') + (who + ' ' if who and v != 'narrator' else '') + t for v, who, t in TEXT[n]) or '(silence)'
        rows.append(f'| {n:02d} | {ACTS[act_of(n)]} | {emo} | {cam.split(".")[0]} | [{pid(n)}](../../../style/prompt-pack/ep02/{pid(n)}.md): {short} | {w.replace("|", "/")} |')
    PLANF.write_text(PLAN_HEAD + '\n'.join(rows) + '\n' + PLAN_TAIL.replace('{dogn}', str(sum(1 for q in PANELS if q[2]))))


def write_pages():
    pages = []
    counter = {}
    for p in PANELS:
        n, refs, dog, emo, cam, scene, _w, neg = p
        act = act_of(n)
        counter[act] = counter.get(act, 0) + 1
        lines = TEXT[n]
        tags, srcs, note = META.get(n, (['invented'], [], INV))
        page = {'id': f'p{n:02d}', 'scene': f'{act}.{counter[act]}', 'kind': 'scene' if lines else 'silence',
                'text': [t for _, _, t in lines], 'voices': [v for v, _, _ in lines], 'who': [w for _, w, _ in lines],
                'brief': cam.split('.')[0] + ': ' + scene.replace(VILLAGE + ' ', '')[:170],
                'image': 'none', 'tags': tags, 'sources': srcs, 'note': note}
        if not lines:
            for k in ('text', 'voices', 'who'):
                page[k] = []
        pages.append(page)
    (EDIR / 'pages.json').write_text(json.dumps({'pages': pages}, ensure_ascii=False, indent=1) + '\n')
    (EDIR / 'images.json').write_text(json.dumps({'_readme': 'Image plan. Panels are generated from style/prompt-pack/ep02 and ingested by tools/ingest-art.py, which adds each entry here.', 'images': {}}, ensure_ascii=False, indent=1) + '\n')
    ep = json.loads((EDIR / 'episode.json').read_text())
    ep.update({'title': 'आग का किनारा', 'titleEn': 'The Edge of the Fire', 'dates': 'ऋग्वेद, लगभग 1500–1000 ई.पू., सप्त-सिंधु (उत्तर-पश्चिम)', 'status': 'draft-v2-for-review'})
    ep['sourcesPage']['notes'] = [
        'कोंडा, वसु, दादी, गाँव का पुरोहित, बुज़ुर्ग और सारे संवाद हमारी रचना हैं (invented)। नाम पाठक की भाषा में हैं। मिट्टी की गाड़ी, ‘पहली रोटी’ और ‘साक्षी’ नाम एपिसोड 1 से आई कथा की डोर हैं, कोई ऐतिहासिक दावा नहीं।',
        'सूक्त की पंक्तियाँ (ऋग्वेद 10.90.1, 10.90.8–12, 10.117.6) ग्रिफ़िथ (1896) के अंग्रेज़ी अनुवाद से हमारा हिंदी भावानुवाद हैं। जैमिसन-ब्रेरटन (2014) का अनुवाद अभी पूरा पढ़ा नहीं गया; उसके बाद शब्द बदल सकते हैं।',
        'पुरुष सूक्त (10.90) दसवें मंडल में है, जिसे ऋग्वेद की सबसे बाद की परत माना जाता है। जैमिसन और ब्रेरटन लिखते हैं कि ऋग्वेद में ‘एक विस्तृत, बहुत-विभाजित जाति-व्यवस्था का कोई प्रमाण’ नहीं, और वर्ण ‘सामाजिक आदर्श है, सामाजिक यथार्थ नहीं’ (सार विकिपीडिया से; मूल पाठ पढ़ना बाक़ी)। इस सूक्त का किसी गाँव के यज्ञ में इस तरह गाया जाना और बच्चों पर उसका असर हमारी कल्पना है।',
        'ऋग्वेद 10.117 (दान की प्रशंसा) 10.90 का खंडन नहीं है; पुरोहित का दानी होना और उसी मंडल की ऋचा से जुड़ना हमारी रचना है।',
        '‘शूद्र’ एक ही बार: बासम और शर्मा के हवाले से (विकिपीडिया के उद्धरण के ज़रिए)। मूल पुस्तकें पढ़ने तक अपुष्ट।',
        '‘दास’ और ‘दस्यु’ ऋचाओं में शत्रु के अर्थ में आते हैं। यह स्पष्ट नहीं कि वे सिंधु सभ्यता के लोगों के वंशज थे। सिंधु सभ्यता से जुड़ी वंशावली आज दक्षिण एशिया के लगभग सभी समूहों में है (नरसिम्हन 2019, शिंदे 2019); कथा किसी परिवार या जाति को किसी प्राचीन समूह का वंशज नहीं कहती।',
        '‘कुत्ता अपवित्र’ वाला विचार इस एपिसोड में जान-बूझकर नहीं है; वह बाद के काल का है (एपिसोड 3)।',
    ]
    (EDIR / 'episode.json').write_text(json.dumps(ep, ensure_ascii=False, indent=1) + '\n')


def _words(n):
    return ' '.join(('H: ' if v == 'chant' else 'B: ' if v == 'people' else 'T: ') + (w + ' ' if w and v != 'narrator' else '') + t for v, w, t in TEXT[n]) or '(silence)'


PANELS = [q[:6] + (_words(q[0]),) + q[7:] for q in PANELS]


if __name__ == '__main__':
    build()
    write_pages()
