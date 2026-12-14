#!/usr/bin/env python3
"""Build the Ep 3 (v2, epic teller) pack: 3 new reference sheets + 46 panels, PLAN-v2.md and the Hindi pages.json.

Single source of truth: PANELS (picture, camera) and TEXT (Hindi lines) below.
Writes:  style/prompt-pack/ep03/*.md, README.md, manifest.json,
         story/s1/ep03/PLAN-v2.md, pages.json (text only; ingest-art.py adds images), episode.json notes
Run:     python3 tools/build-ep03-pack.py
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

OUT = ROOT / 'style/prompt-pack/ep03'
PLANF = ROOT / 'story/s1/ep03/PLAN-v2.md'
EDIR = ROOT / 'story/s1/ep03'
# already made: the style plate, Sakshi's turn sheet and sheet (Ep 1), and Ep 1 panel 39 (the mended clay cart) saved as ref-cart.png
EXISTING = ['style-s1', 'sakshi-s1-turn', 'ref-sakshi', 'ref-cart']

CLOTH = ("Everyone is fully clothed in opaque plain cotton wraps in earth colours (the carpenter's family in undyed, patched cloth; the teacher and his pupils in clean white cotton); "
         "bare feet; no gold, no armour, no weapons, no turbans, no sacred thread, no forehead marks. "
         "ALL people have the same range of South Asian brown skin tones in every group: do not make any group lighter or darker than another, and no ethnic caricature. "
         "Adults look clearly adult, children look like children.")
NEGX = (', temples, idols, gods or deities, palaces, weapons, swastikas, a child being hurt, an animal being killed, blood, modern objects, gold')

CH = {
    'hari': "HARI at nine: a wiry boy, brown skin, a short undyed wrap held by a waist-cord, hair cropped with one tuft, wood-shavings in his hair, bare feet, big listening eyes",
    'hari-man': "HARI at about thirty-five: lean, strong forearms, a short beard, the same big listening eyes, a plain carpenter's wrap, an old chisel scar across the back of one hand",
    'hari-old': "HARI at about seventy: thin, white hair and a short white beard, a deeply lined face, a slightly bent back, a plain undyed wrap, the same big listening eyes",
    'girl': "HARI's granddaughter, about seven: thin, bright watchful eyes, hair in two plaits, a short plain wrap, bare feet",
    'bhima': "BHIMA, Hari's father, about thirty-eight: short and broad, thick arms, a cloth tied round his head against sawdust, a plain patched wrap, calloused square hands, tired worried eyes",
    'radha': "RADHA, Hari's mother, about thirty-three: slim, her hair in a knot, a plain wrap pulled over one shoulder, strong thin hands, a quiet face",
    'teacher': "VASUDATTA, the teacher, about fifty: tall and lean, a shaved head with a top-knot, a clean white cotton wrap, a calm generous face with kind tired eyes, the bearing of a man used to being listened to",
    'pupil': "about fifteen PUPILS, boys of ten to fourteen, in clean white cotton wraps, shaved heads with top-knots",
}

TOWN = ("The town (identical in every picture): a small town on a low river bank in the plains: flat-roofed houses of plastered mud-brick, packed-earth lanes, a few palms and the river beyond the roofs. "
        "ONE lane: along the RIGHT side of the lane (looking down it) runs a tall, plain, windowless plastered mud-brick wall around a teacher's courtyard, with a heavy wooden gate; "
        "at the foot of that wall, a few steps from the gate, one brick is missing: a dark fist-sized hole. "
        "On the LEFT side, directly opposite the hole, is a carpenter's house with an open-fronted workshop: a plank bench, stacks of planks, a clay brazier with a pot of red lac, a low doorstep.")

ACTS = {1: 'Behind the wall', 2: 'The teacher comes', 3: "The father's night", 4: 'The long quiet'}

# n, extra refs (sheets), dog, emotion, camera, scene, (unused), extra negative
PANELS = [
 (1, ['hari'], None, 'dread',
  "ECU, eye level, macro 100mm. Light: low dawn sun grazing from frame left across the wall's rough surface. Blocking: a nine-year-old boy's ear and cheek pressed flat against a rough mud-brick wall at frame right, his eye shut, a grain of dust on his lashes; the wall's texture fills frame left. Quiet zone: the black lower left.",
  "Extreme close-up of a thin boy's ear and cheek pressed flat against a rough plastered mud-brick wall at dawn, eye closed, listening; the wall surface fills the frame.", '', ', other people'),
 (2, [], None, 'wonder',
  "EWS splash, low camera, 24mm. Light: low sun from behind the roofs, the sky bleached. Blocking: a small plains town as a dark band along the lower third by a river; one tall plain wall rising above the roofs at frame right; thin smoke columns. Quiet zone: the bleached sky, upper half.",
  "A small town of flat-roofed plastered mud-brick houses on a low river bank at first light, about 250 BCE, seen from across the river: one tall plain windowless wall of a courtyard rising above the roofs, thin hearth-smoke, a few palms; no people close up.", '', ', people close up'),
 (3, ['town', 'bhima'], None, 'calm',
  "WS, eye level, 35mm, THE FIXED CAMERA: standing at the lane's mouth looking straight down it. Light: low sun from behind us. Blocking: the tall plain wall along the right, the carpenter's open workshop at frame left with planks stacked; RADHA at the workshop's low doorstep setting down a torn flatbread; BHIMA small inside at his bench. Quiet zone: sky.",
  TOWN + " Early morning: a woman lays one torn piece of flatbread on her doorstep; a carpenter works at his bench inside.", '', ''),
 (4, ['bhima'], None, 'calm',
  "Insert CU, eye level, 85mm. Light: warm glow from the brazier at frame right, daylight from frame left. Blocking: a carpenter's big square hands run a plane along a plank, curls of wood falling; at frame right, in soft focus, a clay pot of molten red lac on a brazier. Quiet zone: the black lower left.",
  "Close view of a carpenter's big square calloused hands running a plane along a plank, pale wood curls falling; at the right edge, out of focus, a clay pot of molten deep-red lac on a small glowing brazier. THE RED LAC IS THE ONLY RED IN THE PICTURE.", '', ', faces'),
 (5, ['hari'], 'old', 'wonder',
  "CU two-shot, dog height, 50mm. Light: low dawn sun from frame left. Blocking: HARI lying on his belly at the foot of the tall wall, his ear to the dark fist-sized hole, eyes shut; SAKSHI lying beside him with her folded LEFT ear toward the camera and her pricked RIGHT ear to the hole. Quiet zone: the wall, upper right.",
  "At the foot of a tall plain mud-brick wall, a nine-year-old boy lies on his belly with his ear to a dark fist-sized hole in the wall, eyes shut; beside him an old brown dog lies with her head turned the same way, listening to the same hole.", '', ''),
 (6, ['town'], None, 'wonder',
  "ECU, eye level, 100mm. Light: a thin shaft of light through the hole, from within. Blocking: the dark fist-sized hole at the foot of the plastered wall, filling the lower right; a few grains of dust drifting in the shaft of light; the wall's texture above. Quiet zone: the black left third.",
  "Extreme close-up of a fist-sized hole where one brick is missing at the foot of a plastered mud-brick wall, a thin shaft of pale light from within and grains of dust hanging in it; no people, no animals.", '', ', people, animals'),
 (7, ['cart'], None, 'love',
  "Insert CU, eye level, 85mm. Light: a shaft from a small window frame left. Blocking: the small clay toy cart on a wooden shelf in a poor house, its mended wheel and thick clay joint in the foreground, dust; a carpenter's chisels blurred behind it. Quiet zone: the black right.",
  "The small hand-made clay toy cart on a wooden shelf among a carpenter's chisels (match the attached cart exactly), its mended wheel in the foreground, dust lit by a shaft of light; no people.", '', ', people'),
 (8, ['town'], 'old', 'calm',
  "MS, dog height, 35mm. Light: low sun from frame left. Blocking: SAKSHI, old and thin with a grey muzzle, lying at the foot of the tall wall frame centre-right, her head toward the hole; HARI's bare feet at frame left; the carpenter's doorstep behind. Quiet zone: the wall, upper right.",
  TOWN + " An old thin brown dog with a grey muzzle lies at the foot of the tall wall by the hole, her head toward it; a boy's bare feet at the edge of the frame.", '', ''),
 (9, ['hari', 'bhima'], None, 'calm',
  "MS two-shot, eye level, 35mm. Light: soft morning light from the doorway. Blocking: RADHA at frame left holding out an empty clay water-pot, looking at HARI at frame right, who has dust on his cheek and his shirt-front, standing in the workshop door; the workbench behind. Quiet zone: the black upper right.",
  "In a carpenter's workshop doorway a slim young mother holds out an empty clay water-pot to her nine-year-old son, who has wall-dust on his cheek and looks up at her; the bench and planks behind them.", '', ''),
 (10, ['hari', 'teacher'], None, 'calm',
  "WS, eye level, 35mm. Light: low sun from frame left. Blocking: HARI small at frame left with a pot on his hip, walking past the heavy gate of the teacher's courtyard at frame right; the gate half open, boys' white backs in rows glimpsed inside; VASUDATTA at the gate frame right, watching him pass. Quiet zone: sky.",
  "A nine-year-old boy with a clay pot on his hip walks past the heavy wooden gate of a courtyard at the lane's edge; the gate stands half open, rows of boys in white seen from behind inside; a tall lean teacher in white stands in the gateway, watching him go by.", '', ''),
 (11, ['teacher', 'hari'], None, 'dread',
  "MS two-shot, low camera at boy height, 35mm. Light: sun from behind them, rim light. Blocking: HARI frame left, frozen mid-step, his mouth still open from the hum; VASUDATTA frame right at the gate, one hand lifted slightly as if he has just spoken; the half-open gate dark behind them. Quiet zone: sky.",
  "A boy with a pot on his hip stops mid-step, mouth still half open from a hum, his eyes wide; a tall teacher in white at the gate beside him has one hand lifted as if he has just spoken.", '', ''),
 (12, ['teacher'], None, 'dread',
  "CU, eye level, 85mm. Light: low sun from frame left. Blocking: VASUDATTA's face frame centre, eyes widened a little, the lips just closed, as if he has heard his own words; the dark gate behind him out of focus. Quiet zone: the black right.",
  "Close view of a tall lean teacher's face in low sunlight, eyes slightly widened, lips just closed, the look of a man who has said something he cannot take back.", '', ''),
 (13, ['teacher'], None, 'dread',
  "MS, eye level, 35mm. Light: one small clay lamp on a low stool at frame left. Blocking: VASUDATTA sitting upright on a rope cot in a dark room, hands on his knees, eyes open and fixed on nothing, the lamp-flame beside him; the room's walls in black. Quiet zone: the black right half.",
  "Night in a plain room lit by one small clay lamp: a tall lean teacher in white sits upright on a rope cot with open, unseeing eyes, his hands on his knees, unable to sleep.", '', ''),
 (14, ['teacher'], None, 'calm',
  "WS, low camera, 35mm. Light: first light from frame right. Blocking: VASUDATTA small at frame left walking down the empty lane with a sack of grain on his shoulder, the tall wall along the right; the carpenter's doorstep far ahead. Quiet zone: sky.",
  TOWN + " Dawn: a tall lean teacher in white walks alone down the empty lane carrying a sack of grain on his shoulder.", '', ''),
 (15, ['bhima', 'teacher', 'radha'], None, 'dread',
  "WS, eye level, 35mm. Light: the brazier's glow from frame left, daylight from the doorway. Blocking: BHIMA frame left rising from his bench wiping his hands on a cloth; VASUDATTA frame right on the threshold with the sack at his feet; RADHA a pale shape behind a hanging cloth in the far doorway. Quiet zone: the dark roof, upper.",
  "In a carpenter's workshop a short broad carpenter rises from his bench, wiping his hands on a cloth; a tall teacher in white stands at the threshold with a sack of grain at his feet; behind a hanging cloth in the far doorway a woman is a pale shape.", '', ''),
 (16, ['teacher', 'bhima'], None, 'dread',
  "MS two-shot, eye level, 50mm. Light: window light from frame left. Blocking: BHIMA and VASUDATTA sit facing each other on low stools, a plank between them; Bhima's brow creased in blankness, Vasudatta's hands open on his knees. Quiet zone: the black upper right.",
  "Two men sit facing each other on low stools in a workshop, a plank between them: a short broad carpenter with a blank, creased brow, and a tall lean teacher in white with his open hands on his knees, speaking low.", '', ''),
 (17, ['bhima'], None, 'dread',
  "CU, eye level, 85mm. Light: brazier glow from frame left on his face. Blocking: BHIMA's face frame centre, the understanding arriving in his eyes; his jaw tightening; at the frame edge, out of focus, the teacher's white shoulder. Quiet zone: the black right.",
  "Close view of a carpenter's tired face lit by a brazier's glow as understanding arrives in his eyes, his jaw tightening; at the edge of the frame, out of focus, a teacher's white shoulder.", '', ''),
 (18, ['teacher', 'bhima'], None, 'dread',
  "MS, low camera, 50mm. Light: the brazier from frame left, rim light on both. Blocking: VASUDATTA frame centre-right leaning toward Bhima, speaking quietly, his hand open and still; BHIMA frame left motionless, eyes lowered; the brazier glow between them. Quiet zone: the black above.",
  "A tall teacher in white leans toward a seated carpenter and speaks quietly, one hand open and still; the carpenter sits motionless, his eyes lowered; between them a faint red brazier glow.", '', ''),
 (19, [], None, 'dread',
  "Insert CU, eye level, 85mm. Light: the molten lac's own glow. Blocking: a clay pot on a glowing brazier, molten deep-red lac bubbling slowly at its lip, one thread of it clinging to a wooden ladle; behind it out of focus two men's knees. Quiet zone: the black above and right.",
  "Close view of a clay pot on a small glowing brazier, molten deep-red lac bubbling slowly, one thread of it clinging to a wooden ladle; behind it, out of focus, the knees of two seated men. THE RED LAC IS THE ONLY RED IN THE PICTURE.", '', ', faces'),
 (20, ['bhima', 'teacher'], None, 'dread',
  "MS two-shot, eye level, 50mm. Light: the brazier from frame left. Blocking: BHIMA frame left looking up sharply at VASUDATTA, who sits frame right with lowered eyes, his open hands now closed on his knees. Quiet zone: the black upper.",
  "A short broad carpenter looks up sharply at a tall lean teacher who sits with lowered eyes, his hands now closed on his knees; brazier light on both faces.", '', ''),
 (21, ['hari'], 'old', 'dread',
  "CU, low camera at boy height, 50mm. Light: dim, a slit of light between planks. Blocking: HARI crouched behind a tall stack of planks at frame right, his ear against the plank, eyes wide and wet; SAKSHI's old grey muzzle beside his knee at frame bottom. Quiet zone: the black left.",
  "A nine-year-old boy crouches behind a tall stack of planks, his ear pressed against the wood, eyes wide; an old grey-muzzled dog's head rests against his knee.", '', ''),
 (22, ['teacher', 'hari'], None, 'grief',
  "MS two-shot, low camera at boy height, 35mm. Light: low sun from frame left. Blocking: HARI frame left, standing straight, pot in both hands, looking up; VASUDATTA frame right, half turned away on the lane, his head lowered toward the boy; the tall wall behind. Quiet zone: sky.",
  "On the lane beside a tall plain wall a nine-year-old boy stands straight, holding a clay pot in both hands, looking up at a tall teacher in white who stands half turned away with his head lowered toward him.", '', ''),
 (23, ['teacher'], None, 'grief',
  "EWS silence, low camera, 35mm. Light: sun from behind, long shadows toward us. Blocking: VASUDATTA small and alone at frame right walking away down the lane toward his gate, his hands empty; at frame left in the foreground the carpenter's doorstep with the sack of grain left standing unopened. Quiet zone: sky.",
  TOWN + " A tall teacher in white walks away alone down the lane with empty hands; in the foreground at the carpenter's doorstep a sack of grain stands unopened.", '', ''),
 (24, ['radha'], 'old', 'love',
  "Insert CU, dog height, 50mm. Light: low dawn sun from frame left. Blocking: RADHA's hand laying a torn flatbread on the doorstep; SAKSHI's grey muzzle at the foot of the frame not reaching for it, her head turned toward the wall; the bread untouched. Quiet zone: the black upper right.",
  "Close view of a woman's thin hand laying a torn piece of flatbread on a packed-earth doorstep; an old grey-muzzled dog beside it does not reach for it, her head turned toward the wall.", '', ', face'),
 (25, ['bhima', 'radha'], None, 'dread',
  "MS two-shot, eye level, 35mm. Light: only the brazier's glow from frame left. Blocking: BHIMA sitting on the floor facing the brazier, his back half to us; RADHA standing frame right behind him with her hand at her mouth, both lit red-gold from one side; the rest black. Quiet zone: the black upper.",
  "Night in a poor house lit only by a small glowing brazier: a carpenter sits on the floor facing it, his back half to us; his wife stands behind him with her hand at her mouth.", '', ''),
 (26, ['bhima'], None, 'dread',
  "ECU silence, eye level, 100mm. Light: the lac's red-gold glow on one side of his face only. Blocking: BHIMA's eyes and brow in extreme close-up, the glow in one eye, the other in black; a bead of sweat. Quiet zone: the black lower half.",
  "Extreme close-up of a carpenter's eyes and brow lit from one side by a dim red-gold glow; a bead of sweat; no mouth.", '', ', mouth'),
 (27, ['bhima', 'hari'], None, 'dread',
  "MS two-shot, low camera, 35mm. Light: the brazier from frame left, first grey dawn at the door frame right. Blocking: BHIMA frame left seated at the brazier, one hand on his sleepy son's shoulder; HARI frame right, in a blanket, rubbing his eyes, being seated on a low stool opposite. Quiet zone: the black upper.",
  "Before dawn in a poor workshop: a carpenter seats his sleepy nine-year-old son on a low stool opposite himself at a glowing brazier, one hand on the boy's shoulder; the boy is in a blanket, rubbing his eyes.", '', ''),
 (28, ['bhima'], None, 'dread',
  "Insert CU, eye level, 85mm. Light: the lac's glow from above-right. Blocking: a wooden ladle tilted above the packed-earth floor, one thick drop of molten red lac falling and one already cooling on the dust in a dark-red coin; at frame left, out of focus, the boy's small bare feet; the ladle in a man's thick hand. Quiet zone: the black above.",
  "Close view of a wooden ladle in a carpenter's thick hand tilted above a packed-earth floor, one thick drop of molten red lac falling from it and one already cooled on the dust like a dark-red coin; at the left edge, out of focus, a small boy's bare feet. THE RED LAC IS THE ONLY RED IN THE PICTURE.", '', ', faces, any lac near a person, a child hurt'),
 (29, ['hari', 'bhima'], None, 'grief',
  "CU two-shot, eye level, 85mm. Light: the brazier from frame left. Blocking: HARI's face frame right, dry-eyed, lips pressed, looking at his father; BHIMA's profile frame left, out of focus, looking at the floor. Quiet zone: the black upper.",
  "Close view of a nine-year-old boy's face, dry-eyed, lips pressed, looking at his father, whose profile is out of focus at the edge of the frame, looking at the floor; brazier light.", '', ''),
 (30, ['bhima', 'hari'], None, 'grief',
  "MS two-shot, low camera, 50mm. Light: first grey light from the doorway frame right, the brazier fading. Blocking: BHIMA frame left crouched to his son's height, holding a clay pot out to him; HARI frame right taking it with both hands, not looking at it. Quiet zone: the black upper left.",
  "A carpenter crouches to his nine-year-old son's height and holds out a clay water-pot; the boy takes it with both hands without looking at it; grey dawn light from the doorway.", '', ''),
 (31, ['town', 'hari'], 'old', 'grief',
  "WS, low camera, 35mm, THE FIXED CAMERA down the lane. Light: low sun from behind us. Blocking: HARI small in the middle distance walking away to the left toward the river, a pot on his hip; at frame right in the foreground SAKSHI, old, lying at the foot of the tall wall by the hole, her head lifted, not following him. Quiet zone: sky.",
  TOWN + " A small boy with a pot on his hip walks away down the lane toward the river; in the foreground an old grey-muzzled dog lies at the foot of the tall wall by the hole, her head lifted, staying where she is.", '', ''),
 (32, ['hari'], 'old', 'love',
  "CU two-shot, dog height, 85mm. Light: one small clay lamp far at frame left; moon through the doorway. Blocking: HARI lying beside Sakshi on straw at night, his lips at her pricked RIGHT ear, humming; her folded LEFT ear toward us; her eyes half closed. Quiet zone: the black right.",
  "Night on straw in a poor house: a nine-year-old boy lies beside an old brown dog with his lips close to her ear, humming very softly; her eyes are half closed; one small lamp far away.", '', ''),
 (33, [], 'old', 'love',
  "ECU, dog height, 100mm. Light: a thin moonbeam from frame right. Blocking: Sakshi's two ears in the foreground: her pricked RIGHT ear turned toward the sound, her folded LEFT ear hanging dark beside it; grey hairs along the rims. Quiet zone: the black left.",
  "Extreme close-up of an old brown dog's two ears at night in a moonbeam: the right ear upright and turned toward a sound, the left folded and hanging; grey hairs along the rims; nothing else.", '', ', people'),
 (34, ['town'], 'old', 'grief',
  "EWS, high camera, 24mm. Light: cold grey dawn, a low mist. Blocking: the lane in winter with mist at ankle height; the tall wall at frame right; on the carpenter's doorstep at frame left a torn flatbread lying untouched and SAKSHI, tiny, curled on the threshold beside it. Quiet zone: the grey sky.",
  TOWN + " Winter dawn, a low mist along the lane: on the carpenter's doorstep a torn piece of flatbread lies untouched, and an old thin brown dog is curled beside it.", '', ''),
 (35, ['hari'], 'old', 'grief',
  "CU two-shot, dog height, 85mm. Light: one small clay lamp from frame left. Blocking: HARI kneeling over Sakshi who lies on straw frame right, his hand on her ribs, his mouth shaping the hum, breath showing in the cold; her eyes open, on him. Quiet zone: the black upper right.",
  "Night in the cold: a nine-year-old boy kneels over an old thin brown dog lying on straw, one hand on her ribs, his mouth shaping a hum, his breath showing; her eyes are open, resting on him.", '', ''),
 (36, [], 'old', 'grief',
  "ECU silence, dog height, 100mm. Light: a single thread of lamp glow from frame left. Blocking: an old dog's grey muzzle and closed eyes resting on straw, the last breath-mist rising and thinning above her nose; her folded LEFT ear flat on the straw. Quiet zone: the black right two thirds.",
  "Extreme close-up of an old brown dog's grey muzzle and closed eyes resting on straw, the last mist of her breath thinning above her nose; no people.", '', ', people'),
 (37, ['town', 'hari', 'radha', 'bhima'], 'dead', 'grief',
  "WS, low camera, 35mm. Light: cold sunrise from frame right. Blocking: SAKSHI lying dead on her right side across the carpenter's doorstep frame centre, her folded LEFT ear and pale left front foot on top; HARI kneeling at her head frame left, RADHA with a hand on his shoulder, BHIMA standing back at frame right, his head bowed; the tall wall behind. Quiet zone: the sky.",
  TOWN + " Cold sunrise: an old thin brown dog lies dead on her side across the carpenter's doorstep, peaceful, eyes closed, no wounds; a boy kneels at her head, his mother's hand on his shoulder, his father standing back with his head bowed.", '', ', blood, wounds'),
 (38, ['bhima', 'hari'], 'dead', 'grief',
  "MS two-shot, low camera, 35mm. Light: low sun from frame left. Blocking: BHIMA frame left, digging a grave with a short spade at the very foot of the tall wall, directly under the dark fist-sized hole; HARI frame right holding the old dog's body wrapped in a cloth, only the folded LEFT ear showing. Quiet zone: sky.",
  "At the foot of a tall plain wall, directly beneath a dark fist-sized hole, a carpenter digs a small grave with a short spade; his nine-year-old son stands beside him holding an old dog wrapped in a cloth, only her folded ear showing.", '', ', blood'),
 (39, ['hari-man', 'town'], None, 'grief',
  "WS, eye level, 35mm, THE FIXED CAMERA down the lane. Light: low sun from behind us. Blocking: HARI at thirty-five small at frame left walking away toward the river with a pot on his hip; at frame right the tall wall; a faint gold glow of voices implied by nothing but the open gate and white backs of boys in the gateway; the workshop's doorstep at frame left foreground. Quiet zone: sky.",
  TOWN + " Morning, thirty years later: a lean bearded man of about thirty-five with a pot on his hip walks away down the lane toward the river; the half-open gate of the courtyard shows rows of boys in white seen from behind.", '', ''),
 (40, ['town'], None, 'grief',
  "ECU, eye level, 85mm. Light: low sun from frame left. Blocking: the foot of the tall wall: the hole is gone, a new brick set in straight and plastered; on the ground below it a small patch of green grass growing from dark earth; one dry leaf. Quiet zone: the black upper right.",
  "Close view of the foot of a tall plastered mud-brick wall: where a hole once was, a new brick sits straight and neatly plastered; on the earth below it, a small patch of green grass; no people, no animals.", '', ', people, animals'),
 (41, [], None, 'calm',
  "Insert CU, eye level, 85mm. Light: a shaft from a high window frame right. Blocking: a bundle of old palm-leaf manuscripts tied with cord on a wooden shelf, the top leaf curling; dust in the light; no readable writing. Quiet zone: the black left.",
  "A bundle of old palm-leaf manuscripts tied with cord on a wooden shelf, the top leaf curling at its edge, dust lit by a shaft of light; the leaves show only abstract lines, no readable writing.", '', ', people, readable writing'),
 (42, [], None, 'dread',
  "Insert CU, eye level, 85mm. Light: a single lamp from frame left. Blocking: a scribe's hand drawing a reed pen across a palm leaf, copying a line; another leaf beside it with a line struck through; nothing else. Quiet zone: the black right.",
  "Close view of a scribe's hand copying with a reed pen on a palm leaf by the light of one lamp; beside it a second leaf with one line struck through; abstract marks only, no readable writing; hands only.", '', ', faces, readable writing'),
 (43, ['hari-old', 'girl', 'town'], None, 'love',
  "MS two-shot, low camera at the child's height, 35mm. Light: golden dusk from behind them. Blocking: HARI at seventy seated on the carpenter's low doorstep frame left; his granddaughter, about seven, standing close at frame right, her head cocked, listening; the tall wall far behind. Quiet zone: sky.",
  TOWN + " Dusk: a thin white-bearded old man sits on a carpenter's low doorstep; his seven-year-old granddaughter with two plaits stands close by, head cocked, looking at him.", '', ''),
 (44, ['hari-old', 'girl'], None, 'love',
  "CU two-shot, eye level, 85mm. Light: dusk rim-light from frame right. Blocking: HARI's lips at the small girl's ear frame centre, his big old hand lying lightly over her mouth; her eyes wide and steady; the sky behind. Quiet zone: the black upper left.",
  "Close view of an old man's lips at a seven-year-old girl's ear and his big hand lying lightly over her mouth; her eyes are wide and steady; dusk light from behind.", '', ''),
 (45, ['town'], None, 'love',
  "WS, low camera, 35mm. Light: the last light behind the wall. Blocking: the carpenter's low doorstep frame left with a torn flatbread laid on it; the tall plain wall in black silhouette along the right; at the far end of the lane a faint ember of hearth light. Quiet zone: sky.",
  TOWN + " Dusk: on the carpenter's low doorstep a torn piece of flatbread has been laid; the tall wall stands in black silhouette; far down the lane a faint ember of hearth-fire.", '', ', people'),
 (46, [], 'young', 'dread',
  "WS, dog height, 35mm. Light: dusk sun from behind her, rim light. Blocking: a thin young brown dog at frame centre at the lane's bend, standing in black silhouette with her folded LEFT ear and kinked tail tip clear, looking away from us toward thin smoke rising from low huts beyond the last houses. Quiet zone: sky.",
  "Dusk at the edge of a town: a thin young brown dog stands at the bend of a lane, seen from behind in black silhouette, looking toward thin smoke rising from a cluster of low reed huts beyond the last houses.", '', ', people'),
]

N, P, C = 'narrator', 'people', 'chant'
TEXT = {
 1: [(N, '', "तुम आज जो चाहो, सुन सकते हो।"), (N, '', "यह एक दीवार की कथा है, जिसके पार का सुनना एक क़ानून की किताब में जुर्म लिखा गया था।")],
 2: [(N, '', "आग वाली उस शाम को बहुत सदियाँ बीत चुकी थीं। ऋचाएँ अब भी लिखी नहीं जाती थीं, सिखाई जाती थीं: गुरु के आँगन में, कान से कान।"), (N, '', "इस क़स्बे का कोई साल नहीं मिलता। नदी थी, कच्ची ईंटों के घर थे, और एक आँगन की ऊँची दीवार।")],
 3: [(N, '', "दीवार के सामने बढ़ई भीमा का घर था। उसकी पत्नी राधा हर सुबह पहली रोटी चौखट पर रखती थी।"), (N, '', "क्यों, यह उसे भी नहीं पता था। उसकी सास भी रखती थी।")],
 4: [(N, '', "भीमा की बनाई चौखटों में दीमक नहीं लगती, ऐसा क़स्बा कहता था।"), (N, '', "कोने की अंगीठी पर लाख हर समय पिघलती रहती: चौखटों पर चढ़ाने के लिए।")],
 5: [(N, '', "हरि, भीमा का इकलौता बेटा, नौ बरस का। बाप की छेनी अभी उसके हाथ में बड़ी पड़ती थी।"), (N, '', "कान उसके बाप से भी तेज़ निकले थे।")],
 6: [(N, '', "दीवार के पाँव में एक ईंट खिसकी हुई थी। मुट्ठी भर जगह।"), (N, '', "अंदर पंद्रह लड़के हर सुबह एक ही पंक्ति दोहराते थे। बाहर, उस मुट्ठी भर जगह पर, एक कान था।")],
 7: [(N, '', "ताक पर मिट्टी की एक गाड़ी रखी थी, जिसका एक पहिया कभी जोड़ा गया था। किसने जोड़ा, घर में कोई नहीं जानता था।"), (N, '', "हरि के दादा एक लय गुनगुनाते थे, इतना धीमे कि बाहर न जाए। शब्द उन्हें नहीं आते थे। एक सुबह हरि ने वही लय दीवार के उस पार से सुनी, और उसके शब्द भी।")],
 8: [(N, '', "साक्षी बूढ़ी हो चली थी। दीवार के पाँव में वह उसी जगह लेटती, जहाँ आवाज़ सबसे साफ़ आती थी।"), (N, '', "इस चौखट पर भी वही नाम पुकारा जाता था।")],
 9: [(N, '', "राधा को ऋचाओं से कुछ लेना नहीं था। उसे बस इतना पता था कि दीवार के उस पार वालों के पास इस पार वालों का कम जाना भला है।"), (P, 'राधा', "फिर दीवार से चिपका था?"), (P, 'हरि', "साक्षी वहाँ लेटती है, अम्मा।"), (P, 'राधा', "साक्षी को कोई नहीं पूछता। पानी ला।")],
 10: [(N, '', "उस आँगन के गुरु वासुदत्त थे। क़स्बे में उनसे ज़्यादा अन्न कोई नहीं बाँटता था: हर पूर्णिमा नदी-पार की बस्ती के लिए अनाज की गाड़ी निकलती।")],
 11: [(N, '', "उस सुबह हरि घड़ा लिए फाटक के पास से गुज़रा, और जो लय उसके भीतर बैठ गई थी, वह उसके होंठों से निकल पड़ी।"), (P, 'वासुदत्त', "तीसरे पद पर तेरा सुर उतर जाता है।")],
 12: [(N, '', "कह देने के बाद उन्हें याद आया कि वे क्या कह गए।"), (N, '', "सुर की चूक पकड़ लेना ही वह चीज़ थी, जो उन्होंने जीवन भर सबसे अच्छी तरह सिखाई थी।")],
 13: [(N, '', "उस रात वासुदत्त देर तक जागे। धर्म के सूत्र उन्होंने भी बचपन में रटे थे, कान से कान।"), (N, '', "एक सूत्र बार-बार लौटा, और उसमें एक शब्द: जानबूझकर। वे उस शब्द को देर तक पकड़े रहे। फिर सो गए, या सोने का बहाना किया।")],
 14: [(N, '', "सुबह वे ख़ाली हाथ नहीं गए। वे कभी ख़ाली हाथ नहीं जाते थे: कंधे पर अनाज की बोरी थी।")],
 15: [(N, '', "गुरुजी को चौखट पर देख भीमा उठ खड़ा हुआ, हाथ कपड़े से पोंछता हुआ। इस घर में ऐसा पहले कभी नहीं हुआ था।"), (P, 'भीमा', "गुरुजी! आप मेरे द्वार पर?"), (P, 'वासुदत्त', "एक चौखट बनवानी है। और एक बात कहनी है।")],
 16: [(P, 'वासुदत्त', "कल सुबह तुम्हारे लड़के ने तीसरे पद पर सुर गिरा दिया।"), (P, 'भीमा', "कौन-से पद पर?"), (P, 'वासुदत्त', "यही तो मैं कह रहा हूँ।")],
 17: [(N, '', "भीमा ने कभी कोई सूत्र नहीं सुना था। उसे सूत्र की ज़रूरत भी नहीं पड़ी: उसने गुरुजी का चेहरा देख लिया।")],
 18: [(N, '', "जो कहा गया, वह वासुदत्त का अपना नहीं था। वह एक सूत्र था, जो उन्होंने बचपन में रटा था।"), (P, 'वासुदत्त', "सुने तो कानों में पिघला रांगा या लाख। बोले तो जीभ कटे। याद रखे तो शरीर दो फाँक। ऐसा लिखा है, भीमा। मैंने नहीं लिखा।")],
 19: [(N, '', "कोने की अंगीठी पर लाख उबल रही थी, लाल। भीमा ने सारी बातचीत में उसकी ओर एक बार नहीं देखा।")],
 20: [(P, 'भीमा', "कौन करता है यह? राजा? गाँव?"), (P, 'वासुदत्त', "मैंने नहीं सुना कि किसी ने किया हो।"), (P, 'भीमा', "तो?"), (P, 'वासुदत्त', "तो इसीलिए मैं ख़ुद आया।")],
 21: [(N, '', "हरि ने सब सुना, तख़्तों के ढेर के पीछे से, कान लकड़ी से लगाए। इस बार दीवार के इस ओर, अपने ही घर में।")],
 22: [(N, '', "लौटते हुए गुरुजी के सामने हरि निकल आया। वह डरा हुआ भी था, और सुन भी चुका था।"), (P, 'हरि', "गुरुजी, हम दीवार के इस तरफ़ क्यों हैं?"), (P, 'वासुदत्त', "जैसा आचरण, वैसा जन्म, बेटा। उपनिषद यही कहते हैं।"), (P, 'हरि', "मैं नौ बरस का हूँ। मेरा कौन-सा आचरण?"), (N, '', "गुरुजी ने उत्तर नहीं दिया। जो पंक्ति उन्हें याद थी, उसमें अच्छे जन्मों की गिनती में उसके लिए जगह नहीं थी।")],
 23: [],
 24: [(N, '', "उस दोपहर राधा ने फिर पहली रोटी चौखट पर रखी। साक्षी ने उसे उठाया नहीं। उसका मुँह दीवार की ओर था।")],
 25: [(N, '', "उस रात भीमा ने अंगीठी बुझने नहीं दी।"), (P, 'राधा', "सच में कोई करता है यह?"), (P, 'भीमा', "गुरुजी ने कहा, उन्होंने नहीं सुना कि किसी ने किया हो।"), (P, 'राधा', "तो डर किसका?")],
 26: [],
 27: [(N, '', "पौ फटने से पहले भीमा ने हरि को जगाया और अंगीठी के सामने बिठा लिया।"), (P, 'भीमा', "देख।")],
 28: [(N, '', "उसने कलछी से लाख उठाई और ज़मीन पर एक बूँद गिरने दी।"), (P, 'भीमा', "ठंडी होने में कितनी देर?"), (P, 'हरि', "थोड़ी।"), (P, 'भीमा', "कान में जमे तो फिर निकलती नहीं।")],
 29: [(P, 'हरि', "गुरुजी ने कहा, किसी ने किया नहीं।"), (P, 'भीमा', "कहा।"), (P, 'हरि', "तो फिर आप..."), (P, 'भीमा', "इसीलिए।")],
 30: [(N, '', "फिर उसने वह सिखाया, जो उसके अपने बाप ने उसे बिना बताए सिखाया था: बहरा बनना।"), (P, 'भीमा', "जब उस तरफ़ आवाज़ उठे, घड़ा उठा और नदी चला जा। जितनी देर लगे, लगा।"), (P, 'हरि', "और जो सुन चुका?"), (P, 'भीमा', "भूल जा।")],
 31: [(N, '', "हरि रोज़ नदी गया। साक्षी रोज़ दीवार के पास रही।")],
 32: [(N, '', "रात को, जब घर सो जाता, हरि उसके कान में वही लय गुनगुनाता: दादा वाली, धीमे। अब तीसरे पद पर उसका सुर नहीं उतरता था।")],
 33: [(N, '', "साक्षी का बायाँ कान मुड़ा हुआ था। वह एक ही कान से सुनती थी। एक काफ़ी था।")],
 34: [(N, '', "जाड़ा आया। साक्षी ने खाना कम कर दिया।"), (N, '', "राधा की रखी रोटी सुबह तक चौखट पर वैसी ही पड़ी रही।")],
 35: [(N, '', "उस रात हरि ने पूरी लय गुनगुनाई, पहली बार बिना रुके, तीसरे पद के सही सुर के साथ। उसकी साँस भाप बनकर बूढ़ी कुतिया के कान पर बैठती रही।")],
 36: [],
 37: [(N, '', "सुबह साक्षी चौखट पर लेटी मिली, जैसे सुन रही हो।")],
 38: [(N, '', "भीमा ने गड्ढा दीवार के पाँव में खोदा, उस खिसकी हुई ईंट के ठीक नीचे।"), (P, 'हरि', "यहीं सबसे साफ़ सुनाई देता था।"), (N, '', "भीमा ने कुछ नहीं कहा। उसने गड्ढा और गहरा किया।")],
 39: [(N, '', "हरि बढ़ई बना, बाप की तरह। अंगीठी उसकी हो गई, लाख उसकी।"), (N, '', "सुबह जब दीवार के उस पार आवाज़ उठती, वह घड़ा उठाकर नदी चला जाता। तीस बरस।")],
 40: [(N, '', "खिसकी हुई ईंट किसी ने सीधी कर दी थी। उसके नीचे की मिट्टी पर घास उग आई थी।")],
 41: [(N, '', "यह सूत्र गौतम के धर्मसूत्र का है। इसका पक्का साल कोई नहीं बताता; विद्वान इसे ऋग्वेद से लगभग हज़ार बरस बाद, और ईसा से कुछ सदियाँ पहले के आसपास रखते हैं।"), (N, '', "सूत्र नियम है, फ़ैसला नहीं: उसमें लिखा है कि क्या किया जाए, यह नहीं कि किसी ने किया।")],
 42: [(N, '', "इसी ज़मीन पर एक उलटा स्वर भी उठा था, जो हमें आज विरोधी की किताब से मिलता है।"), (N, '', "माधव ने उसे काटने के लिए दोहराया: ‘वेदों के तीनों रचयिता भाँड, धूर्त और निशाचर थे।’")],
 43: [(N, '', "हरि बूढ़ा हुआ। उसके चौखट पर सात बरस की एक पोती थी, जो हर बात में ‘क्यों’ पूछती।"), (P, 'पोती', "बाबा, रात को आप क्या गुनगुनाते हैं?"), (P, 'हरि', "कान इधर ला। होंठ बंद रखना।")],
 44: [(N, '', "उसने जो कुछ दिया, कान में दिया, ज़ुबान पर कभी नहीं।")],
 45: [(N, '', "चौखट पर पहला टुकड़ा रखा गया।"), (N, '', "तुम्हें आज कोई नहीं रोकता। उन्हें रोका गया था, लिखकर।")],
 46: [(N, '', "गली के मोड़ पर एक दुबली भूरी कुतिया रुकी। उसका बायाँ कान मुड़ा हुआ था।"), (N, '', "उसे किसी ने नाम से नहीं पुकारा। वह उस ओर चली, जहाँ धुआँ दीवारों के बाहर उठता था।")],
}


INV = 'यह दृश्य और इसके संवाद हमारी रचना हैं।'
GAU = {'id': 'gautama-buhler1879', 'loc': 'अध्याय 12, सूत्र 4–6, पृ. 239–40', 'url': 'https://sacred-texts.com/hin/sbe02/sbe0276.htm'}
CHA = {'id': 'chandogya-muller1879', 'loc': 'V, 10, 7, पृ. 82', 'url': 'https://sacred-texts.com/hin/sbe01/sbe01104.htm'}
OLI = {'id': 'olivelle1999', 'loc': 'भूमिका, पृ. xxxii–xxxiii'}
B3 = {'id': 'baws3', 'loc': 'Philosophy of Hinduism, पृ. 43–44: गौतम XII.4 का उद्धरण; ‘Manu is the only devine law giver who has denied the common man the right to knowledge’; पठन-लेखन का वेद-अध्ययन से जुड़ना, ‘illeteracy has become the destiny of the low class many’'}
B7 = {'id': 'baws7', 'loc': 'The Shudras: Brahmanic Status of the Shudras, पृ. 49 (गौतम धर्मसूत्र का उद्धरण), पृ. 63 (‘Can anything be more barbarous than preventing a man to grow out of his disability?’)'}
COW = {'id': 'cowell1882', 'loc': 'अध्याय I (चार्वाक दर्शन), पृ. 10', 'url': 'https://gutenberg.org/files/34125/34125-h/34125-h.htm'}
JB13 = {'id': 'rigveda-jb2014', 'loc': 'भूमिका §II.A, पृ. 13–14: ‘composed entirely orally and transmitted entirely orally for a very long time’', 'url': 'https://archive.org/details/the-rigveda-1'}
META = {
 1: (['documented-prescribed', 'invented'], [GAU], 'गौतम धर्मसूत्र 12.4: शूद्र यदि वेद जानबूझकर सुने तो उसके कानों में पिघला रांगा (टिन) या लाख भरी जाए (ब्यूलर, 1879)। यह एक विधान है; कथा का क़स्बा, दीवार और पात्र हमारी रचना हैं।'),
 2: (['documented-text', 'invented'], [JB13], 'ऋचाएँ बहुत लंबे समय मौखिक रूप से ही सँभाली गईं। क़स्बा, उसका साल और आँगन हमारी रचना हैं; ‘लगभग 250 ई.पू.’ केवल चित्र की सुविधा के लिए है, किसी स्रोत का दावा नहीं।'),
 7: (['invented'], [], 'गाड़ी और ‘दादा की लय’ एपिसोड 1–2 से आई कथा की डोर हैं। उस लय का इस पंक्ति से जुड़ना हमारी रचना है; कोई ऐतिहासिक दावा नहीं।'),
 13: (['documented-prescribed', 'invented'], [GAU], 'गौतम धर्मसूत्र 12.4 में शर्त है ‘जानबूझकर’ (intentionally) सुनना: ब्यूलर, 1879। उस शब्द पर वासुदत्त का उलझना हमारी रचना है।'),
 18: (['documented-prescribed', 'invented'], [GAU, B7, B3], 'गौतम धर्मसूत्र 12.4–6: सुनने पर कानों में पिघला रांगा या लाख, पाठ करने पर जीभ काटी जाए, याद रखने पर शरीर दो फाँक किया जाए (ब्यूलर, 1879)। हिंदी भावानुवाद हमारा है। अध्याय 12 की शुरुआत उन अपराधों से होती है जो शूद्र द्विजों के विरुद्ध करे (सूत्र 1–3)। यह विधान है; इसे किसी पर लागू किए जाने का उल्लेख हमें नहीं मिलता। आंबेडकर ने इसी सूत्र को उद्धृत कर इसे ‘बर्बर’ कहा (Writings and Speeches खंड 7, पृ. 49, 63; खंड 3, पृ. 43)।'),
 22: (['documented-text', 'invented'], [CHA], 'छांदोग्य 5.10.7 (मैक्स मूलर, 1879): अच्छे आचरण वाले ‘ब्राह्मण, क्षत्रिय या वैश्य’ का जन्म पाते हैं; बुरे आचरण वाले ‘कुत्ते, सूअर या चांडाल’ का। अच्छे जन्मों की गिनती में शूद्र का नाम नहीं है। बालक और गुरु का संवाद हमारी रचना है।'),
 41: (['documented-prescribed', 'inferred'], [GAU, OLI], 'ओलिवेल (1999) के अनुसार गौतम की तारीख़ केवल अनुमान है (केन के ‘600–400 ई.पू.’ को वे ‘शिक्षित अटकल’ कहते हैं), और ‘यवन’ का उल्लेख इसे तीसरी सदी ई.पू. के मध्य के आसपास बाँधता है। ऋग्वेद से ‘लगभग हज़ार बरस’ हमारी गिनती है। सूत्र विधान है; लागू होने का प्रमाण हमें नहीं मिलता।'),
 42: (['tradition', 'documented-text'], [COW], 'माधव (14वीं सदी) की ‘सर्वदर्शनसंग्रह’ चार्वाक मत को विरोधी की ओर से दोहराती है; बृहस्पति के नाम की पंक्ति ‘The three authors of the Vedas were buffoons, knaves, and demons’ (कॉवेल और गफ़, 1882, पृ. 10)। बृहस्पति नाम परंपरा का है; उनकी अपनी कोई रचना हमारे सामने नहीं।'),
 43: (['invented'], [], 'हरि का होंठ बंद रखने को कहना हमारी रचना है: बेटे को चुप कराने वाला बाप, पोती को सुनना सिखाने वाला दादा।'),
}

NEG = L.NEG
SHEET_CANVAS = ('Canvas: a 3:2 landscape image (1536 x 1024 pixels). A reference sheet, not a scene: plain dark charcoal-grey ground, evenly lit by one soft light '
                '(the core hard-light rule is relaxed for sheets), no text, no labels, no frames.')


def pid(n):
    return f's1e03-p{n:02d}'


def attach(refs):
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
    'adult': 'In this picture Sakshi is a healthy ADULT.',
    'young': 'In this picture Sakshi is a thin YOUNG adult of about two years, lean and long-legged; her marks are the same: LEFT ear folded, RIGHT ear up, pale cream LEFT front foot, kinked tail tip.',
    'old': 'In this picture Sakshi is OLD: a grey muzzle and grey around the eyes, a thin body with visible ribs, a slightly sagging back; her marks are the same: LEFT ear folded, RIGHT ear up, pale cream LEFT front foot, kinked tail tip.',
    'dead': 'In this picture Sakshi is OLD (grey muzzle, thin, visible ribs) and has died peacefully: she lies on her RIGHT side so that her folded LEFT ear and pale LEFT front foot are on top and visible; eyes closed, mouth closed, no blood, no wounds, no flies; she looks asleep. Her marks are the same: LEFT ear folded, RIGHT ear up, pale cream LEFT front foot, kinked tail tip.',
}

SHEETS = [
 ('hari', 'Reference sheet: Hari at nine, thirty-five and seventy, and his granddaughter', ['style-s1'],
  'A group of four standing figures in a row, front view, same scale (the children smaller), on a plain ground: (left) HARI at nine, (second) HARI at about thirty-five, (third) HARI at about seventy, (right) his GRANDDAUGHTER at seven; above them, a head-and-shoulders close-up of Hari at nine and at seventy.',
  [CH['hari'], CH['hari-man'], CH['hari-old'], CH['girl']], 'Hari or his granddaughter is in {n} of the 46 pictures: the boy who listens, the man who walks away, the old man who whispers.'),
 ('bhima', 'Reference sheet: Bhima the carpenter and Radha', ['style-s1'],
  'Two standing figures side by side, front view, same scale, on a plain ground: (left) BHIMA, (right) RADHA; above them, a head-and-shoulders close-up of Bhima.',
  [CH['bhima'], CH['radha']], "Bhima and Radha are in {n} pictures: Hari's father and mother."),
 ('teacher', 'Reference sheet: Vasudatta the teacher and his pupils', ['style-s1'],
  'One standing figure at the left, VASUDATTA, front view; to the right, a row of about six PUPILS standing in a line, seen from behind, same scale; above them, a head-and-shoulders close-up of Vasudatta.',
  [CH['teacher'], CH['pupil']], 'The teacher and his pupils are in {n} pictures.'),
 ('town', 'Reference sheet: the town, the wall and the carpenter\'s workshop', ['style-s1'],
  "Three views of the SAME place on a plain ground: (top) the lane seen from its mouth: the tall plain wall along the right with its heavy gate and the dark fist-sized hole at its foot, the carpenter's open workshop on the left; (bottom left) the carpenter's workshop close, with the plank bench, planks and the brazier with a pot of red lac; (bottom right) the hole at the foot of the wall, close, a few steps from the gate. No people, no animals.",
  [TOWN], 'The place is in {n} of the 46 pictures; the fixed place of the wall (right) and the workshop (left) depends on it.'),
]

REF_DESC = {
    'hari': 'character sheet: copy the identity of this boy at nine, thirty-five and seventy, and his granddaughter; ignore its layout',
    'bhima': 'character sheet: copy the identity of this carpenter and his wife; ignore its layout',
    'teacher': 'character sheet: copy the identity of this teacher and the look of his white-clad pupils; ignore its layout',
    'town': 'location sheet: copy the lane, the tall wall with the hole at its foot, the gate and the carpenter\'s workshop; ignore its layout and viewpoint',
    'cart': 'the small mended clay toy cart from Episode 1: copy this cart exactly, its shape and the thick patched joint of its wheel',
    'sakshi': 'Sakshi at three ages: copy her anatomy and her three marks exactly at the age shown in the scene; ignore its layout',
    'style-s1': L.REF['style-s1'],
    'sakshi-s1-turn': L.REF['sakshi-s1-turn'],
}
for k in ('hari', 'bhima', 'teacher', 'town', 'cart', 'sakshi'):
    REF_DESC['ref-' + k] = REF_DESC[k]

_cast = {
    1: ['hari'], 3: ['radha', 'bhima'], 4: ['bhima'], 5: ['hari'], 9: ['radha', 'hari'], 10: ['hari', 'teacher'], 11: ['teacher', 'hari'],
    12: ['teacher'], 13: ['teacher'], 14: ['teacher'], 15: ['bhima', 'teacher', 'radha'], 16: ['teacher', 'bhima'], 17: ['bhima'],
    18: ['teacher', 'bhima'], 20: ['bhima', 'teacher'], 21: ['hari'], 22: ['teacher', 'hari'], 23: ['teacher'], 24: ['radha'],
    25: ['bhima', 'radha'], 26: ['bhima'], 27: ['bhima', 'hari'], 28: ['bhima'], 29: ['hari', 'bhima'], 30: ['bhima', 'hari'],
    31: ['hari'], 32: ['hari'], 35: ['hari'], 37: ['hari', 'radha', 'bhima'], 38: ['bhima', 'hari'], 39: ['hari-man'],
    43: ['hari-old', 'girl'], 44: ['hari-old', 'girl'],
}
KEYREF = {'hari': 'hari', 'hari-man': 'hari', 'hari-old': 'hari', 'girl': 'hari', 'bhima': 'bhima', 'radha': 'bhima', 'teacher': 'teacher', 'pupil': 'teacher'}


def build_panel(p):
    n, refs, dog, emo, cam, scene, words, neg = p
    cast_keys = _cast.get(n, [])
    refs = [r for r in dict.fromkeys(refs) if r != 'sakshi']
    # derive character sheet refs from the cast, plus lane and sakshi
    sheet_refs = list(dict.fromkeys(KEYREF[k] for k in cast_keys if k in KEYREF))
    sheet_refs += [r for r in p[1] if r in ('town', 'cart') and r not in sheet_refs]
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
        title = f'Act {act_of(n)} p{n:02d}: ' + p[7].split('.')[0][:70] if False else f'Ep 3, panel {n:02d} ({ACTS[act_of(n)]}, {p[3]})'
        md = (f'# Ep 3, panel {n:02d}: {ACTS[act_of(n)]} ({p[3]})\n\nSave as `{name}.png` (keep ChatGPT\'s file name; the ingest script renames by generation time).\n\n'
              f'New ChatGPT chat, outside any Project. Attach the images below, then copy the whole block (copy button) and paste it.\n\n'
              f'**Attach:** {att_txt}\n\n**Planned words (for context, not part of the prompt):** {p[6]}\n\n## Prompt\n```text\n{body}\n```\n')
        (OUT / f'{name}.md').write_text(md)
        items.append((name, att, title))
    order = plan(items, EXISTING)
    order = [d for d in order if d['role'] == 'ref'] + sorted((d for d in order if d['role'] == 'leaf'), key=lambda d: d['id'])
    write_manifest(OUT / 'manifest.json', 'art-inbox/s1e03', order, EXISTING)
    readme = OUT / 'README.md'
    intro = INTRO
    readme.write_text(intro + '<!-- table -->\n' + readme_table(order, EXISTING))
    plan_md()
    print(f'Wrote {len(items)} prompts ({len(SHEETS)} sheets + {len(PANELS)} panels), manifest and README to {OUT.relative_to(ROOT)}')




def act_of(n):
    return 1 if n <= 12 else 2 if n <= 24 else 3 if n <= 38 else 4


INTRO = """# Episode 3 image pack: 4 reference sheets + 46 panels

Plan: [`story/s1/ep03/PLAN-v2.md`](../../../story/s1/ep03/PLAN-v2.md). Prompts are generated by `tools/build-ep03-pack.py`; edit that file, not the prompts. Same approved looks-v4 S1 core as Episodes 1 and 2.

**You need on hand (already made):** `style-s1.png`, `sakshi-s1-turn.png` (in `app/public/art/showcase/` on the preview branch), `ref-sakshi.png` from Episode 1, and `ref-cart.png` (Episode 1 panel 39 saved under that name).

**How:** make them in table order, **a new ChatGPT chat for each**, attaching what the row says. **Rows 1-4 are the new reference sheets: rename each one exactly as the row says**, because later prompts attach them. The rest are panels: **keep ChatGPT's file names**, in table order.

**Every panel with Sakshi attaches `ref-sakshi.png` and carries her description** (checked by `tools/check-prompt-refs.py`). Check every Sakshi: LEFT ear folded, RIGHT ear up, pale LEFT front foot, kinked tail tip. She is OLD (grey muzzle) in panels 5, 8, 21, 24, 31-36; **dead in 37 and 38 (peaceful, no blood)**; a thin YOUNG dog in 46.

**The red:** the molten lac is the one red accent in panels 4, 19, 26, 28 (and the glow on faces in 25-27). Keep every other red out.

"""

PLAN_HEAD = """# Ep 3 plan v2: The Lock on the Ear (approved 2026-12-13)

Status: approved by the user on 2026-12-13. Plan, image pack and the full Hindi text (`pages.json`, 46 panels, checked by `tools/fact-gate.mjs`) are written the Ep 1 / Ep 2 way. Title **कान पर ताला / The Lock on the Ear**. The old Ep 3 map (`seasons/s1/ep03.md`: three pillars, Ashvamedha, a dog-and-Brahmin-boy scene) is **replaced by one story**; the middleman fees and the Ashvamedha are not in the story.

Voice (as Ep 1-2): an unnamed teller who speaks to you (तुम) at the opening and close, never says मैं, leads with narration; spoken bubbles only where the words are the event. Sakshi never speaks; her death is a body shown, no blood.

## The one story
Hari, a carpenter's boy, learns the chant through a hole in the teacher's wall. The teacher, Vasudatta, is kind and corrects his tune before he thinks. That night he remembers the law (Gautama 12.4-6) and its word *"intentionally"*. He goes himself to Hari's father, Bhima, and recites it. Bhima, who has lac boiling in his own brazier, silences his own son out of love. Sakshi, the only listener left, dies that winter; Hari buries her under the hole. Thirty years later Hari still walks to the river when the chant starts. At seventy he whispers the hum into his granddaughter's ear with his hand over her mouth. The last picture is a thin young dog with a folded ear walking to the smoke outside the town.

## Feeling
| Ep | Feeling | Shape |
|---|---|---|
| 1 | Wonder, love, grief | A wide ring: a lane and a city |
| 2 | Cold dread | An outsider at the fire |
| **3** | **Held breath, then a tender horror** | One lane, one wall, one hole; night and dawn; the person who protects is the one who closes the mouth |

## Cast and what each wants
| Who | Background (tag) | Wants |
|---|---|---|
| **Hari**, 9 / 35 / 70 | carpenter's only son; his grandfather hummed a tune without words (invented; thread from Ep 2) | to hear the chant to the end |
| **Bhima**, his father | carpenter, lac on the brazier (invented) | for Hari to grow up whole |
| **Radha**, his mother | keeps the first-roti habit without knowing why (invented; thread) | quiet |
| **Vasudatta**, the teacher | the biggest giver of grain in town (invented) | to keep the law and not hurt the boy; he manages one of the two |
| **Sakshi** | old, thin, sleeps where the sound is best (invented line) | the hole in the wall |
| **The granddaughter**, 7 | the girl Ep 4's wall scene will use (invented) | to ask |

## The four acts
1. **Behind the wall** (panels 1-12): the town and the hole; Hari hears; the tune his grandfather hummed turns out to have words; the teacher corrects his tune by reflex. *Wonder to a held breath.*
2. **The teacher comes** (13-24): the sleepless night and the word "intentionally"; the visit with grain; "which verse?"; the law spoken quietly; the lac boiling unlooked-at; "I came myself"; the karma exchange; the empty-handed walk. *Dread.*
3. **The father's night** (25-38): the brazier all night; the single drop of lac on the floor; "go to the river"; Hari hums into Sakshi's ear; winter; her death (body shown); the grave under the hole. *Tender horror to grief.*
4. **The long quiet** (39-46): thirty years in two panels; the wall mended over the grave; the honest panel about the law; the line that survives only in an opponent's book; the whisper; the dusk; the dog leaving. *The ring: ear to wall, ear to ear.*

## Rules for the writing (from the study, applied)
- Every spoken exchange is introduced by the teller before anyone speaks. 14 exchanges, nearly all two or three lines.
- ओज only at panels 2, 18, 28, 37; no prolepsis except the flat "तीस बरस" (panel 39).
- No caption describes its picture; no line explains Sakshi's name.
- No villain: Vasudatta is a giver; Bhima is a father; the law is the only cruelty, and it is never shown carried out.
- The punishment is only ever a **rule read aloud** and **a drop of lac on a floor**; no child is touched.
- Facts go to the sources panel: Gautama Dharmasutra 12.4-6 (a rule, with the word "intentionally"), Chandogya 5.10.7, Olivelle on the date, the Charvaka line in Madhava (Cowell & Gough p. 10).

## Panel list
Linked prompts below. Image numbers match the pack: panel N is `s1e03-pNN`.

"""

PLAN_TAIL = """
## Image plan
- 4 new reference sheets first (Hari and granddaughter, Bhima and Radha, the teacher and pupils, the town), then 46 panels. Reused from Ep 1: `ref-sakshi`, `ref-cart`, `style-s1`. Index with a link for every prompt: [`style/prompt-pack/ep03/README.md`](../../../style/prompt-pack/ep03/README.md).
- Camera: the wall is always frame-right and the workshop frame-left in the lane views (panels 3, 8, 14, 23, 31, 34, 37, 39, 43, 45); the lac is the one red (4, 19, 26, 28).
- Sakshi appears in {dogn} of the 46 panels; her body is shown in 37 and 38 only.

## Decisions I made (shout if you disagree)
1. The teacher is the one who goes to the father, and the law is only a thing said: no punishment is carried out anywhere.
2. The word "जानबूझकर" (intentionally) in Gautama 12.4 is the teacher's loophole and the hole in the wall is Hari's intention.
3. Bhima's cruelty is a single drop of lac on a floor. No child's ear is ever shown near it.
4. The old Ep 4 scene "the daughter at the wall, the tutor tells her father" is now Ep 3 panels 15-20, so Ep 4 needs a new wall scene for the girl (open item, not changed yet).
5. Panel 46 shows one thin young dog of the line leaving for the smoke outside town. This is the thin outside Sakshi Ep 4's map needs; she is not a "pup" shown being born. Open: the user has not yet answered whether this is OK.
6. Panels 41-42 are the honest panels (the date and the rule/judgement line; the Charvaka line quoted from the enemy's book). Cut either if the ending feels crowded.
"""


def plan_md():
    rows = ['| # | Act | Emotion | Shot (camera) | Picture | Words planned (T = teller, B = spoken) |', '|---|---|---|---|---|---|']
    for p in PANELS:
        n, refs, dog, emo, cam, scene, words, neg = p
        short = scene.replace(TOWN + ' ', '')[:150].rsplit(' ', 1)[0].replace('|', '/') + '...'
        w = ' '.join(('H: ' if v == 'chant' else 'B: ' if v == 'people' else 'T: ') + (who + ' ' if who and v != 'narrator' else '') + t for v, who, t in TEXT[n]) or '(silence)'
        rows.append(f'| {n:02d} | {ACTS[act_of(n)]} | {emo} | {cam.split(".")[0]} | [{pid(n)}](../../../style/prompt-pack/ep03/{pid(n)}.md): {short} | {w.replace("|", "/")} |')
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
                'brief': cam.split('.')[0] + ': ' + scene.replace(TOWN + ' ', '')[:170],
                'image': 'none', 'tags': tags, 'sources': srcs, 'note': note}
        if not lines:
            for k in ('text', 'voices', 'who'):
                page[k] = []
        pages.append(page)
    (EDIR / 'pages.json').write_text(json.dumps({'pages': pages}, ensure_ascii=False, indent=1) + '\n')
    (EDIR / 'images.json').write_text(json.dumps({'_readme': 'Image plan. Panels are generated from style/prompt-pack/ep03 and ingested by tools/ingest-art.py, which adds each entry here.', 'images': {}}, ensure_ascii=False, indent=1) + '\n')
    ep = json.loads((EDIR / 'episode.json').read_text())
    ep.update({'title': 'कान पर ताला', 'titleEn': 'The Lock on the Ear', 'dates': 'कोई साल नहीं मिलता; ऋग्वेद के बहुत बाद, गंगा के मैदान का एक क़स्बा', 'status': 'draft-v2-for-review', 'sourcesAudited': True})
    ep['sourcesPage'] = {
        'heading': 'स्रोत और टिप्पणियाँ',
        'notes': [
            'हरि, भीमा, राधा, वासुदत्त, उनकी पोती, क़स्बा, दीवार और सारे संवाद हमारी रचना हैं (invented)। मिट्टी की गाड़ी, ‘पहली रोटी’, दादा की लय और ‘साक्षी’ एपिसोड 1–2 से आई कथा की डोर हैं, कोई ऐतिहासिक दावा नहीं।',
            'दंड की पंक्तियाँ गौतम धर्मसूत्र 12.4–6 की हैं (ब्यूलर, 1879): यदि शूद्र जानबूझकर वेद सुने तो उसके कानों में पिघला रांगा (टिन) या लाख भरी जाए; पाठ करे तो जीभ काटी जाए; याद रखे तो शरीर दो फाँक किया जाए। हिंदी भावानुवाद हमारा है। ये पंक्तियाँ एक विधान हैं: उनमें लिखा है कि क्या किया जाए, यह नहीं कि किसी के साथ किया गया। किसी पर इसके लागू होने का उल्लेख हमें नहीं मिलता, और कथा में भी यह कहीं लागू नहीं होता।',
            'गौतम की तारीख़ केवल अनुमान है: ओलिवेल (1999) के अनुसार ‘यवन’ का उल्लेख इसकी ऊपरी सीमा तीसरी सदी ई.पू. के मध्य के आसपास रखता है (केन के ‘600–400 ई.पू.’ को वे ‘शिक्षित अटकल’ कहते हैं)। ‘ऋग्वेद से लगभग हज़ार बरस बाद’ हमारी गिनती है।',
            'आंबेडकर ने इसी विधान को ‘Philosophy of Hinduism’ में उद्धृत किया है और लिखा है कि पढ़ना-लिखना भी वेद-अध्ययन से जुड़कर ‘उच्च वर्ग के थोड़े लोगों का अधिकार’ और ‘निम्न वर्ग के बहुतों की नियति निरक्षरता’ बन गया (खंड 3, पृ. 43)। यह उनका विश्लेषण है, किसी अभिलेख का प्रमाण नहीं। एक उद्धरण-चूक: खंड 7 की पाद-टिप्पणी में गौतम का अध्याय ‘XX’ छपा है; ब्यूलर के अनुवाद में यह अध्याय 12 है, और हम वही देते हैं।',
            'छांदोग्य उपनिषद 5.10.7 (मैक्स मूलर, 1879): अच्छे आचरण वाले ‘ब्राह्मण, क्षत्रिय या वैश्य’ का जन्म पाते हैं, बुरे आचरण वाले ‘कुत्ते, सूअर या चांडाल’ का। अच्छे जन्मों की सूची में शूद्र का नाम नहीं है। गुरु और बालक का संवाद हमारी रचना है।',
            'चार्वाक पंक्ति: माधव की ‘सर्वदर्शनसंग्रह’ में, विरोधी की ओर से दोहराई गई, बृहस्पति के नाम पर: ‘वेदों के तीनों रचयिता भाँड, धूर्त और निशाचर थे’ (कॉवेल और गफ़, 1882, पृ. 10)। बृहस्पति नाम परंपरा का है।',
            'अंतिम चित्र की दुबली कुतिया एपिसोड 4 की ओर जाती कथा की डोर है; उसका कोई ऐतिहासिक दावा नहीं।',
        ],
        'refs': [dict(GAU), dict(B3), dict(B7), dict(CHA), dict(OLI), dict(COW), dict(JB13)],
    }
    (EDIR / 'episode.json').write_text(json.dumps(ep, ensure_ascii=False, indent=1) + '\n')


def _words(n):
    return ' '.join(('H: ' if v == 'chant' else 'B: ' if v == 'people' else 'T: ') + (w + ' ' if w and v != 'narrator' else '') + t for v, w, t in TEXT[n]) or '(silence)'


PANELS = [q[:6] + (_words(q[0]),) + q[7:] for q in PANELS]


if __name__ == '__main__':
    build()
    write_pages()
