#!/usr/bin/env python3
"""Build the Ep 5 (v2, Season 1 finale) pack: 5 new reference sheets + 53 panels, PLAN-v2.md and the Hindi pages.json.

Single source of truth: PANELS (picture, camera) and TEXT (Hindi lines) below.
Writes:  style/prompt-pack/ep05/*.md, README.md, manifest.json,
         story/s1/ep05/PLAN-v2.md, pages.json (text only; ingest-art.py adds images), images.json, episode.json
Run:     python3 tools/build-ep05-pack.py
Do NOT rerun after panels are ingested or the text is edited in the admin page: it overwrites pages.json and images.json.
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

OUT = ROOT / 'style/prompt-pack/ep05'
PLANF = ROOT / 'story/s1/ep05/PLAN-v2.md'
EDIR = ROOT / 'story/s1/ep05'
# Ep 4 reference sheets this pack attaches (names from the Ep 4 pack; see EP4 below)
EP4 = {'family': 'ref-madhu', 'kesi': 'ref-punna', 'reciter': 'ref-reader', 'gate': 'ref-gate'}
# already made before this pack: the style plate, Sakshi's sheet (Ep 1), Ep 3's town sheet, and the Ep 4 sheets
EXISTING = ['style-s1', 'sakshi-s1-turn', 'ref-sakshi'] + list(EP4.values())

CLOTH = ("Everyone is fully clothed in opaque plain cotton wraps in earth colours (the carpenter's family in undyed, patched cloth; "
         "the teacher's household in clean white cotton; the young bride in a plain ochre-yellow wrap, the widow in a plain undyed wrap); "
         "bare feet; no gold, no armour, no weapons, no turbans, no sacred thread, no forehead marks, no vermilion in the hair parting. "
         "ALL people have the same range of South Asian brown skin tones in every group: do not make any group lighter or darker than another, and no ethnic caricature. "
         "Adults look clearly adult, children and girls look their age; nobody is sexualised.")
NEGX = ', temples, idols, gods or deities, palaces, weapons, swastikas, a child being hurt, an animal being killed, blood, modern objects'
GOLD = ', gold'
RED = 'THE RED LAC OF THE LATTICE IS THE ONLY RED IN THE PICTURE.'
LEGEND = {27, 28, 29, 31, 32, 23.2, 23.3, 23.4}
LEGEND_LOOK = ("This panel is the TOLD LEGEND, a story inside the story: same core look, but composed as a frieze, figures in strict profile or "
               "frontal like an ancient relief come alive, a haze of pale dust in the hard light, the far background dissolving into bleached sky.")

CH = {
    'gauri': "GAURI at fifteen: a wiry carpenter's daughter, sun-dark brown skin, one thick plait, sawdust on her forearms, a short undyed patched wrap, bare feet, a quick bold look and a wide mouth that laughs easily",
    'tulsi': "TULSI, Gauri's mother, about thirty-five: thin, a few grey strands in a knotted bun, a plain undyed wrap over one shoulder, spinner's fingers, a closed quiet mouth and watchful eyes",
    'madhu': "MADHU, Gauri's father, about forty: a broad carpenter, thick forearms, a short beard going grey, a cloth tied round his head against sawdust, a plain patched wrap",
    'revati': "REVATI at twelve: a slight Brahmin girl, large serious eyes, a long single oiled braid, a plain ochre-yellow wrap, one string of small clay beads at her throat",
    'revati-w': "REVATI at thirteen, widowed: the same slight girl, thinner, cheekbones showing, her hair loose and unoiled down her back, a plain undyed wrap, no beads, the same large serious eyes",
    'shruta': "SHRUTADEVA, about fifty-eight: a tall learned Brahmin teacher, a shaved head with a grey top-knot, a clean white cotton wrap, a calm grave face, unhurried hands, the bearing of a man who has never had to raise his voice",
    'uncle': "BHAVADATTA, Shrutadeva's elder brother, about sixty-five: heavy-set, a white top-knot, a white wrap, a slow counting manner",
    'pupil': "about a dozen PUPILS, boys of ten to fourteen in clean white cotton wraps, shaved heads with top-knots",
    'kesi': "KESI at about seventeen: a lean corpse-burner's daughter from outside the town walls, very dark-brown sunburnt skin (the same brown range as everyone, only weathered), an old faded wrap, a ring of black iron on one wrist, steady eyes",
    'gargi': "GARGI VACHAKNAVI, a woman of about forty in the told legend: tall, upright, a plain unbleached wrap drawn over one shoulder, her hair in a heavy knot, a face of great stillness",
    'yajna': "YAJNAVALKYA in the told legend: a lean sage of about fifty, a dark beard, matted hair knotted high, a bark-cloth wrap, sharp amused eyes",
    'janaka': "KING JANAKA in the told legend: a heavy calm man on a low plain wooden seat, in a fine white wrap, no crown, no jewels",
    'draupadi': "DRAUPADI in the told legend: a queen of about thirty, tall, dark-brown skin, in ONE plain unbleached cloth, her long black hair loose and dishevelled, standing upright, her face fierce and dry-eyed",
    'bhishma': "BHISHMA in the told legend: a very old tall warrior-elder, a long white beard, a white wrap, seated, eyes lowered",
    'vikarna': "VIKARNA in the told legend: a young prince of about twenty, slim, a plain fine wrap, half risen from his seat, one hand out",
    'karna': "KARNA in the told legend: a powerful man of about thirty-five, a heavy jaw, a plain fine wrap, seated, one fist on his knee",
    'kings': "the HALL of the told legend: rows of seated men in fine plain wraps, most looking down or away",
    'assembly': "the ASSEMBLY of the told legend: rows of seated learned men in white, seen as a frieze",
}

HOUSE = ("Shrutadeva's BACK ROOM (identical in every picture): a small dim room of plastered mud-brick in a large house; packed-earth floor, a rope cot, a clay water pot; "
         "ONE small square window in the outer wall at the height of a standing girl's face, fitted with a carved wooden lattice of small square holes, varnished deep red with lac; "
         "the room's INNER wall is shared with the teacher's courtyard, where boys chant. Outside, the window gives on a narrow SIDE LANE of plain plastered walls.")
LANE = ("The SIDE LANE (identical in every picture): a narrow packed-earth lane between plain plastered mud-brick walls; in the left-hand wall, at a standing girl's face height, "
        "a small square window with a carved wooden lattice varnished deep red with lac.")
WORKSHOP = ("The carpenter's house (identical in every picture): an open-fronted workshop on a lane, a plank bench, stacks of planks, a clay brazier with a pot of lac, a low doorstep; "
            "a spindle and a basket of cotton in the corner where the mother spins.")

ACTS = {1: 'The window', 2: 'The ledger', 3: 'Two arrows', 4: 'The knot'}


def act_of(n):
    return ACT[n]


# n, location refs, dog, emotion, camera, scene, (words, filled below), extra negative
PANELS = [
 (1, [], None, 'grief',
  "ECU, eye level, macro 100mm. Light: low morning sun from frame left through a doorway. Blocking: a thin woman's hands spinning cotton on a hand spindle, the thread rising out of frame, frame right; the dark of a poor room at frame left. Quiet zone: the black left third.",
  "Extreme close-up of a thin woman's hands spinning cotton thread on a simple hand spindle, the fingers sure and tense, morning light on them.", ', faces'),
 (2, ['town'], None, 'calm',
  "EWS splash, low camera, 24mm. Light: low sun from behind the roofs, the sky bleached. Blocking: a small plains town as a dark band along the lower third by a river; a tall plain courtyard wall and the roof of one large house rising above the others at frame right; thin smoke. Quiet zone: the bleached sky, upper half.",
  "A small town of flat-roofed plastered mud-brick houses on a low river bank at first light, seen from across the river, five years later than the town gate scene: one large house with a walled courtyard rises above the others; thin hearth smoke; no people close up.", ', people close up'),
 (3, ['workshop'], 'adult', 'love',
  "WS, eye level, 35mm. Light: low dawn sun from frame left. Blocking: GAURI crouched on the low doorstep of the workshop frame left, laying a torn flatbread on it; MADHU small at his bench inside; SAKSHI standing in the lane frame right, waiting, her LEFT side toward us. Quiet zone: the dark roof, upper.",
  WORKSHOP + " Dawn: a fifteen-year-old girl lays one torn piece of flatbread on the doorstep; her father works at his bench inside; a brown dog waits in the lane.", ''),
 (4, [], 'scar', 'love',
  "CU, dog height, 85mm. Light: low sun from frame right, raking across her RIGHT shoulder. Blocking: SAKSHI's head and RIGHT shoulder fill frame right, a torn flatbread held in her mouth, her eyes steady; on the RIGHT shoulder the pale hairless healed burn scar catches the light. Quiet zone: the black left.",
  "Close view of a brown village dog's head and right shoulder as she carries a torn piece of flatbread in her mouth; an old healed burn scar, a pale smooth hairless patch, shows on her right shoulder.", ''),
 (5, ['workshop'], None, 'calm',
  "MS two-shot, eye level, 35mm. Light: daylight from the lane frame right. Blocking: MADHU frame left in his workshop, wiping his hands; a SERVANT of the big house in a white wrap frame right at the threshold, speaking, one hand describing a small square in the air. Quiet zone: the black upper left.",
  WORKSHOP + " A servant in a clean white wrap stands at the carpenter's threshold describing a small square window with his hands; the carpenter listens, wiping his hands.", ''),
 (6, [], None, 'calm',
  "Insert CU, eye level, 85mm. Light: warm glow of a brazier from frame right, daylight from frame left. Blocking: a carpenter's thick hands brushing deep-red lac onto a small square wooden lattice of square holes on the bench; the lac pot steaming at frame right. Quiet zone: the black lower left.",
  "Close view of a carpenter's thick hands brushing molten deep-red lac onto a small carved square wooden window lattice lying on a bench, the lac pot steaming beside it. " + RED, ', faces'),
 (7, ['house'], None, 'wonder',
  "WS, eye level, 35mm. Light: noon sun straight down, hard shadows. Blocking: GAURI small at frame left in the narrow side lane, a cloth-wrapped bundle of bread in her hand, stopped; at frame right, in the plastered wall, the small red lattice window; in one square hole of it, a dark girl's eye. Quiet zone: the strip of bleached sky.",
  LANE + " Noon: a fifteen-year-old girl carrying a cloth bundle has stopped in the lane and looks at the small red lattice window, behind which one dark eye is watching her. " + RED, ''),
 (8, ['house'], None, 'wonder',
  "MS two-shot, eye level, 50mm, from INSIDE the dim room. Light: the bright lane beyond the lattice, the room dark. Blocking: REVATI frame left in the dim room, her face close to the red lattice, lit in small squares; outside, through the holes, GAURI's face frame right, looking in. Quiet zone: the black room, left and upper.",
  HOUSE + " From inside the dim back room: a twelve-year-old bride stands at the red lattice, her face lit in small squares of light; through the holes a carpenter's daughter's face looks in from the lane. " + RED, ''),
 (9, ['house'], None, 'wonder',
  "MS, eye level, 35mm. Light: thin bands of daylight from the lattice frame left. Blocking: REVATI sitting on the floor frame right with her ear pressed to the bare inner wall, eyes shut, listening; the red lattice small at frame left. Quiet zone: the black upper right.",
  HOUSE + " A twelve-year-old girl in an ochre wrap sits on the floor of the dim room with her ear pressed to the inner wall, eyes shut, listening to chanting beyond it. " + RED, ''),
 (10, ['house'], 'adult', 'love',
  "CU two-shot, low camera, 50mm, outside in the lane. Light: hard sun from above. Blocking: GAURI's hand frame left pushing half a flatbread through the lowest hole of the red lattice; REVATI's thin fingers frame right taking it from inside; SAKSHI's head below at the foot of the wall, looking up. Quiet zone: the wall, upper right.",
  LANE + " A girl's hand pushes half a flatbread through the lowest hole of the red lattice; thin fingers inside take it; a brown dog sits at the foot of the wall looking up. " + RED, ''),
 (11, ['house'], 'adult', 'love',
  "WS, eye level, 35mm. Light: late afternoon sun, long shadows. Blocking: GAURI sitting with her back against the wall of the side lane under the red lattice, knees up, head tilted back toward it, listening; SAKSHI asleep across her feet; the lane empty. Quiet zone: sky.",
  LANE + " Afternoon: a girl sits in the empty lane with her back against the wall under the red lattice window, head tilted back to listen to a voice inside; a dog sleeps across her feet. " + RED, ''),
 (12, ['house'], None, 'love',
  "MS two-shot, eye level, 50mm, from the lane. Light: soft late sun. Blocking: GAURI frame right outside, laughing openly, her head thrown back; through the red lattice frame left REVATI's face, eyes bright, telling a story with one raised hand. Quiet zone: the wall, upper left.",
  LANE + " Two girls talk through the red lattice window: the one outside laughs with her head thrown back; the one inside tells a story with one raised hand. " + RED, ''),
 (13, ['house'], None, 'love',
  "CU, eye level, 85mm, from INSIDE. Light: squares of daylight from the lattice. Blocking: REVATI's face frame centre, laughing with a hand pressed hard over her mouth, eyes wet with laughter, glancing sideways at the inner wall. Quiet zone: the black right.",
  HOUSE + " Close view of a twelve-year-old girl laughing with her hand pressed hard over her mouth, eyes wet with laughter, glancing sideways at the wall behind which people may hear. " + RED, ''),
 (14, ['house'], 'adult', 'love',
  "ECU silence, eye level, 100mm. Light: hard sun on the lattice. Blocking: two girls' fingertips touching through one square hole of the red lattice, one hand from each side; below, out of focus, a dog's nose. Quiet zone: the plastered wall around.",
  "Extreme close-up of two girls' fingertips touching through one square hole of a red-lacquered wooden lattice, one hand from each side; below it, out of focus, a brown dog's nose. " + RED, ', faces'),
 (15, ['town'], None, 'grief',
  "EWS, low camera, 24mm. Light: grey monsoon sky, a band of light low on the horizon. Blocking: outside the town, at a burning ground by the river, a funeral pyre burning small in the middle distance; a lean corpse-burner tending it with a pole; a group of men in white standing far apart from him at frame right. Quiet zone: the heavy sky.",
  "Outside a small town in the monsoon, by the river: a funeral pyre burns in the middle distance; a lean corpse-burner tends it with a long pole; a group of men in white stand far apart from him. No body visible, only flames and smoke.", ', a visible body'),
 (16, ['house'], None, 'grief',
  "MS, eye level, 35mm. Light: grey light through the red lattice frame left. Blocking: REVATI sitting alone on the floor frame right, untying the string of clay beads at her throat with both hands, her face blank; distant wailing implied by women's shapes in a far doorway. Quiet zone: the black upper.",
  HOUSE + " A thirteen-year-old girl sits alone on the floor of the dim room untying the string of small clay beads at her throat, her face blank. " + RED, ''),
 (17, [], None, 'dread',
  "WS, eye level, 35mm. Light: one clay lamp on the ground between them, night. Blocking: in a courtyard at night four men in white sit in a ring on mats around one lamp: SHRUTADEVA frame right, BHAVADATTA frame left, two kinsmen between; behind them a dark doorway to a back room. Quiet zone: the black above.",
  "Night in a walled courtyard: four men in white sit in a ring on mats around one small clay lamp, talking low; behind them, a dark doorway leads to a back room.", ''),
 (18, [], None, 'dread',
  "MS, low camera, 50mm. Light: the lamp from below. Blocking: BHAVADATTA frame left, heavy and calm, counting on the fingers of one hand, speaking; SHRUTADEVA at the edge of frame right, listening, eyes lowered. Quiet zone: the black upper right.",
  "Lamplight from below on a heavy old man in white who counts on the fingers of one hand as he speaks, calm as a man reckoning grain; a tall man beside him listens with lowered eyes.", ''),
 (19, [], None, 'dread',
  "CU, eye level, 85mm. Light: the lamp from frame left. Blocking: SHRUTADEVA's face frame centre-right, speaking softly, gently, eyes half closed as if reciting; his open hand lifted a little. Quiet zone: the black left.",
  "Close view of a tall grave teacher's face in lamplight, speaking softly with half-closed eyes as if reciting a remedy, one open hand lifted a little.", ''),
 (20, ['house'], None, 'dread',
  "CU, eye level, 85mm. Light: almost none: a thread of lamplight under the door. Blocking: REVATI's face frame left, her cheek pressed to the inner wall, eyes wide open in the dark, listening to her own sentence. Quiet zone: the black right.",
  "Close view in near darkness of a thirteen-year-old girl's face, her cheek pressed against a plastered wall, eyes wide open, listening.", ''),
 (21, ['house'], None, 'grief',
  "Insert CU, eye level, 85mm. Light: grey daylight from the lattice. Blocking: a small clay bowl on the packed-earth floor holding two boiled roots and one small fruit; beside it, a broken string of clay beads; a thin hand resting near it, not taking. Quiet zone: the black upper.",
  "Close view of a small clay bowl on an earth floor holding two boiled roots and one small fruit; beside it a broken string of clay beads; a thin girl's hand rests near it without taking.", ', faces'),
 (22, ['house'], 'adult', 'love',
  "CU two-shot, eye level, 50mm, from the lane. Light: dusk. Blocking: GAURI frame right tearing a flatbread into small pieces and pushing them one by one through the holes of the red lattice; inside frame left, a thin hand receiving them; SAKSHI pressed against Gauri's leg, watching the lane's end. Quiet zone: the wall, upper.",
  LANE + " Dusk: a girl tears a flatbread into small pieces and pushes them one by one through the holes of the red lattice; a thin hand inside takes them; a dog presses against her leg, watching the end of the lane. " + RED, ''),
 (23, ['house'], None, 'grief',
  "CU, eye level, 85mm, from the lane through the lattice. Light: dusk light in squares. Blocking: REVATI's thinned face frame centre behind the red lattice, hair loose and unoiled, speaking steadily, her eyes dry and very old. Quiet zone: the plastered wall around.",
  LANE + " Close view through the red lattice of a thin thirteen-year-old widow's face, hair loose and unoiled, speaking steadily, dry-eyed. " + RED, ''),
 (23.1, ['house'], None, 'love',
  "CU two-shot, eye level, 50mm, from the lane. Light: dusk. Blocking: GAURI frame right, close to the red lattice, telling a story with both hands moving like a singer's; REVATI's eyes frame left through the holes, listening hard. Quiet zone: the wall, upper.",
  LANE + " Dusk: the girl outside tells a story through the red lattice with both hands moving like a singer's; the thin girl inside listens hard. " + RED, ''),
 (23.2, [], None, 'anger',
  "WS, low camera, 35mm. Light: hard light from high windows, shafts in dust. Blocking: DRAUPADI standing alone frame centre in a long pillared hall, in one cloth, her loose hair wild, her chin up, speaking toward the far end; the HALL of seated men along both sides as a frieze, most looking down. Quiet zone: the dark roof.",
  "The told legend: a queen in a single plain cloth, her long hair loose and dishevelled from being dragged, stands upright and alone in the middle of a long pillared hall full of seated men, and asks her question toward the far end; most of the men look down or away. No one touches her.", ', anyone touching her, nudity, a woman being dragged'),
 (23.3, [], None, 'dread',
  "MS, eye level, 50mm. Light: hard light from frame left. Blocking: BHISHMA seated frame left, eyes lowered, one hand lifted slightly and dropped; VIKARNA frame right half risen, one hand out, speaking; between them the dark rows of the HALL. Quiet zone: the black above.",
  "The told legend: in a pillared hall a very old white-bearded elder sits with lowered eyes, one hand half lifted; across from him a young prince has half risen from his seat, one hand out, protesting; the seated rows behind are silent.", ''),
 (23.4, [], None, 'dread',
  "CU, low camera, 85mm. Light: hard light from frame right. Blocking: KARNA frame right, seated, heavy jaw, one fist on his knee, speaking flatly; the young prince sitting back down, out of focus, frame left. Quiet zone: the black left.",
  "The told legend: a powerful seated man with a heavy jaw speaks flatly, one fist on his knee; behind him, out of focus, a young man sits back down.", ''),
 (23.5, ['house'], None, 'grief',
  "CU two-shot, eye level, 85mm, from the lane. Light: last dusk. Blocking: REVATI's face frame left behind the red lattice, very still; GAURI frame right, her face changing as she understands. Quiet zone: the wall, upper.",
  LANE + " Last dusk: through the red lattice a thin girl's face is very still; the girl outside looks at her, her own face changing as she understands. " + RED, ''),
 (24, ['workshop'], None, 'calm',
  "MS two-shot, eye level, 35mm. Light: one lamp on the floor. Blocking: TULSI sitting frame left spinning, eyes on the thread; GAURI frame right sitting close, knees up, asking; MADHU asleep in the dark background. Quiet zone: the black above.",
  WORKSHOP + " Night: a mother sits spinning thread by one lamp without looking up; her fifteen-year-old daughter sits close beside her, asking something.", ''),
 (25, ['workshop'], None, 'grief',
  "WS silence, eye level, 35mm. Light: one guttering lamp. Blocking: the dark room; TULSI's spindle still turning frame left; GAURI lying awake on a mat frame right, eyes open, staring at the roof. Quiet zone: the black upper half.",
  WORKSHOP + " Late night: a woman's spindle still turns by a guttering lamp; her daughter lies awake on a mat with open eyes.", ''),
 (26, ['house'], None, 'wonder',
  "CU two-shot, eye level, 50mm, from the lane. Light: last dusk. Blocking: REVATI behind the red lattice frame left, her face close to it, one finger raised like a teacher marking time; GAURI frame right with her ear to the lattice, eyes closed, lips moving. Quiet zone: the wall, upper.",
  LANE + " Dusk: through the red lattice a thin girl inside marks time with one raised finger like a teacher; the girl outside has her ear to the lattice, eyes closed, lips moving as she repeats. " + RED, ''),
 (27, [], None, 'wonder',
  "EWS splash, low camera, 24mm. Light: hard sun from behind, figures backlit. Blocking: a great open assembly ground; a thousand cows fenced in a vast herd filling the middle band, small pale gold glints at their horns; KING JANAKA small and seated on a low wooden seat at frame left; the ASSEMBLY of learned men as a long frieze in the foreground in silhouette. Quiet zone: the bleached sky.",
  "The told legend: an ancient open assembly ground at a king's sacrifice; a vast herd of a thousand cows penned together, each pair of horns tied with small pale gold ornaments that glint; a calm king on a low wooden seat; rows of learned men in white in the foreground.", ''),
 (28, [], None, 'wonder',
  "WS, low camera, 35mm. Light: hard side light from frame left. Blocking: GARGI standing frame right among the seated ASSEMBLY, the only woman, one hand open in a question; YAJNAVALKYA seated frame left facing her; the men's heads turned toward her as a frieze. Quiet zone: the sky.",
  "The told legend: in an assembly of seated learned men, one tall upright woman stands among them, one hand open, asking a question of a lean sage who sits facing her; every head is turned to her.", ''),
 (29, [], None, 'dread',
  "MS two-shot, eye level, 50mm. Light: hard light from above, deep shadows. Blocking: YAJNAVALKYA frame left, one hand raised flat in warning, his eyes hard; GARGI frame right, standing still, her face half in shadow, lips closed. Quiet zone: the black upper right.",
  "The told legend: a lean sage raises one flat hand toward a standing woman in warning, his eyes hard; she stands still, half in shadow, her lips closed.", ''),
 (30, ['house'], None, 'calm',
  "CU two-shot, eye level, 50mm, from the lane. Light: dusk. Blocking: GAURI frame right, frowning, her face close to the red lattice, asking; REVATI's eyes frame left through the holes, steady. Quiet zone: the wall, upper.",
  LANE + " Two girls at the red lattice at dusk: the one outside frowns and asks; the one inside answers with steady eyes. " + RED, ''),
 (31, [], None, 'wonder',
  "EWS splash, low camera, 24mm, ओज. Light: the sun directly behind her, she is a pure black silhouette with a rim of fire. Blocking: GARGI standing alone frame centre, rising from the seated ASSEMBLY, her chin up; behind her, cast on the bleached haze, her long shadow takes the shape of a warrior stringing a bow with two arrows in his hand. Quiet zone: the sky.",
  "The told legend, the great moment: a tall woman rises alone from an assembly of seated men, backlit, a pure black silhouette with a rim of light; behind her, on the bright haze, her shadow is a warrior stringing a bow and holding two arrows.", ''),
 (32, [], None, 'calm',
  "WS, eye level, 35mm. Light: late sun from frame right. Blocking: GARGI frame right, turned to the ASSEMBLY with an open palm toward YAJNAVALKYA, who sits frame left; then sitting down again, half done; the men looking at one another. Quiet zone: sky.",
  "The told legend: a tall woman turns to an assembly of seated men and, with an open palm, presents the sage seated opposite her; the men look at one another.", ''),
 (33, ['house'], None, 'calm',
  "CU, eye level, 85mm, from the lane. Light: night, one far lamp. Blocking: REVATI's face behind the red lattice frame centre, close, speaking quietly and firmly; a glint of lamplight in her eyes. Quiet zone: the black around.",
  LANE + " Night: close view of a thin girl's face behind the red lattice, speaking quietly and firmly. " + RED, ''),
 (34, ['house'], None, 'love',
  "CU two-shot, eye level, 50mm, from the lane. Light: last light. Blocking: GAURI frame right reciting with her chin lifted, one hand marking the beat in the air; REVATI behind the red lattice frame left, one finger raised to correct the pitch, almost smiling. Quiet zone: the wall, upper.",
  LANE + " At the red lattice a girl outside recites with her chin lifted, marking the beat with one hand; the girl inside raises one finger to correct her pitch, almost smiling. " + RED, ''),
 (35, ['house'], None, 'dread',
  "WS, eye level, 35mm. Light: dusk, the lane in blue shadow. Blocking: at the far end of the side lane frame left, SHRUTADEVA has stopped mid-step, his head turned toward the red lattice; GAURI small at the lattice frame right, reciting, her back to him. Quiet zone: sky.",
  LANE + " Dusk: at the far end of the narrow lane a tall teacher in white has stopped mid-step, his head turned; near the red lattice window a girl recites with her back to him. " + RED, ''),
 (36, ['house'], 'adult', 'dread',
  "MS, low camera at dog height, 35mm. Light: dusk. Blocking: GAURI a blur running out of frame left; SAKSHI frame centre standing four-square under the red lattice, hackles up, barking at SHRUTADEVA, who stands frame right, still, looking down at her. Quiet zone: the wall, upper.",
  LANE + " Dusk: a girl runs off out of the frame; a brown dog stands four-square under the red lattice with her hackles up, barking at a tall teacher in white who stands still and looks down at her. " + RED, ', a dog attacking or biting'),
 (37, ['house'], None, 'dread',
  "MS two-shot, eye level, 35mm. Light: one lamp in the teacher's hand. Blocking: SHRUTADEVA frame left in the low doorway of the back room, lamp raised, bending his head under the lintel; REVATI frame right standing against the far wall by the red lattice, thin, her hands at her sides. Quiet zone: the black above.",
  HOUSE + " Night: a tall teacher in white bends his head under the lintel of the back room, a lamp in his hand; a thin thirteen-year-old widow stands against the far wall by the red lattice. " + RED, ''),
 (38, ['house'], None, 'dread',
  "CU, eye level, 85mm. Light: the lamp from below. Blocking: SHRUTADEVA's face frame right, calm and grave, speaking low, eyes on the girl; the lamp flame in the lower corner. Quiet zone: the black left.",
  "Close view of a tall grave teacher's face lit from below by the lamp in his hand, speaking low and evenly.", ''),
 (39, ['house'], None, 'anger',
  "MS, low camera, 35mm, ओज. Light: the lamp at frame left throws her shadow huge on the wall behind her. Blocking: REVATI frame centre-right standing fully upright, chin up, thin as a reed, speaking; her shadow on the plastered wall behind her is twice her size; SHRUTADEVA's white shoulder at the frame edge left. Quiet zone: the wall above.",
  HOUSE + " Night: a thin thirteen-year-old widow stands fully upright with her chin up and speaks to a tall man at the edge of the frame; the lamp throws her shadow huge on the wall behind her. " + RED, ''),
 (40, ['house'], None, 'dread',
  "CU two-shot, eye level, 85mm. Light: the lamp between them. Blocking: SHRUTADEVA frame left, his mouth just closing on an unfinished sentence, his eyes troubled; REVATI's face frame right, unmoving, looking straight at him. Quiet zone: the black above.",
  "Close two-shot by lamplight: a tall old teacher's mouth just closing on an unfinished sentence, his eyes troubled; a thin girl's face looks straight back at him, unmoving.", ''),
 (39.5, ['house'], None, 'dread',
  "MS two-shot, eye level, 50mm. Light: the lamp between them. Blocking: SHRUTADEVA frame left, turning his face half away toward the doorway, one hand lifting slightly and dropping; REVATI frame right, standing, waiting. Quiet zone: the black above.",
  "By lamplight a tall old teacher turns his face half away toward the doorway, one hand lifting slightly and dropping; a thin girl stands waiting for an answer.", ''),
 (41, ['house'], None, 'grief',
  "WS silence, eye level, 35mm. Light: the lamp gone; only a little moonlight through the red lattice. Blocking: REVATI sitting on the floor frame right, small, hands in her lap, eyes open; the doorway at frame left empty. Quiet zone: the black upper half.",
  HOUSE + " Night: a thin girl sits small on the floor of the dark room, hands in her lap, eyes open; the doorway is empty; moonlight falls through the red lattice. " + RED, ''),
 (42, ['workshop'], None, 'dread',
  "MS, eye level, 35mm. Light: the brazier from frame left. Blocking: MADHU frame left half risen, his open hand lifted high above GAURI, who sits frame right, not flinching, looking up at him; TULSI in the shadow behind. Quiet zone: the black above.",
  WORKSHOP + " Night by a brazier: a carpenter, half risen, lifts his open hand high above his fifteen-year-old daughter, who sits looking up at him without flinching; his wife in the shadow behind. The hand has not come down; nobody is struck.", ', anyone being struck'),
 (43, [], None, 'anger',
  "ECU, eye level, 100mm. Light: the brazier's red-gold glow. Blocking: a woman's thin spinner's hand clamped round a man's thick wrist, holding it in the air; nothing else. Quiet zone: the black around.",
  "Extreme close-up of a thin woman's hand clamped hard round a man's thick raised wrist, holding it in the air; brazier glow.", ', faces'),
 (44, ['workshop'], 'scar', 'grief',
  "WS, eye level, 35mm. Light: the brazier, low. Blocking: MADHU sitting down heavily on his bench frame left, his hands hanging; TULSI frame centre standing; GAURI frame right; SAKSHI lying in the doorway, head up, her RIGHT shoulder scar toward us. Quiet zone: the black above.",
  WORKSHOP + " A carpenter sits down heavily on his bench, hands hanging; his wife stands; his daughter watches; a dog lies in the doorway with her head up.", ''),
 (45, ['house'], None, 'grief',
  "MS, eye level, 35mm, from the lane. Light: flat morning light. Blocking: MADHU frame centre nailing a rough plank across the red lattice window with a mallet, two planks already in place; a SERVANT of the house watching frame right; at the lane's end frame left, small, GAURI watching. Quiet zone: the wall, upper.",
  LANE + " Morning: a carpenter nails rough planks across the small red lattice window with a mallet, two already in place; a servant of the house watches; far down the lane a girl watches too. " + RED, ''),
 (46, ['house'], 'scar', 'anger',
  "WS, low camera at dog height, 35mm. Light: morning. Blocking: a SERVANT frame left dragging SAKSHI away down the lane by the scruff, her legs braced, her head turned back toward the planked window frame right; nobody strikes her. Quiet zone: the wall, upper.",
  LANE + " Morning: a servant drags a brown dog away down the lane by the scruff of her neck; her legs are braced and her head is turned back toward the planked-over window. Nobody strikes her.", ', a dog being beaten, a stick'),
 (47, ['house'], None, 'love',
  "ECU, eye level, 100mm. Light: hard morning light raking across the wood. Blocking: a carpenter's thumb resting on a loose dark knot in a rough plank; through the hairline gap round the knot, a sliver of red lac lattice behind. Quiet zone: the plank's grain.",
  "Extreme close-up of a carpenter's thumb resting on a loose dark knot in a rough new plank nailed over a window; through the thin gap around the knot a sliver of the red lacquered lattice behind shows. " + RED, ', faces'),
 (48, [], None, 'calm',
  "Insert CU, eye level, 85mm. Light: one clay lamp. Blocking: a palm-leaf account book open on a low desk, rows of tally marks, a little heap of grain counted into small piles beside it, a reed pen laid across. Quiet zone: the black above.",
  "Close view by lamplight of an old palm-leaf account book open on a low desk, rows of tally marks, small counted piles of grain beside it and a reed pen laid across; no people.", ', people, readable writing'),
 (49, [], None, 'calm',
  "WS, eye level, 35mm. Light: morning sun from frame left. Blocking: in a walled courtyard rows of boys in white chant facing a teacher, seen from far; in the foreground frame right the plain plastered back wall of a room, close and out of focus. Quiet zone: sky.",
  "A walled courtyard in morning sun: rows of boys in white sit chanting before a teacher, seen from far; in the foreground, out of focus, the plain plastered back wall of a closed room.", ''),
 (50, ['house'], 'scar', 'love',
  "CU two-shot, eye level, 85mm. Light: moonlight on the planks. Blocking: GAURI frame left with her lips at the knot-hole in the planks, whispering; through the hole frame right, one dark eye inside; SAKSHI's upright RIGHT ear at the bottom of frame, turned to the wood. Quiet zone: the planks, upper.",
  "Night: a girl's lips at a small knot-hole in rough planks nailed over a window, whispering; through the hole one dark eye looks out from inside; a brown dog's upright ear at the bottom of the frame is turned to the wood.", ''),
 (51, ['town'], None, 'wonder',
  "WS, low camera, 35mm. Light: dusk, smoke catching the last light. Blocking: outside the town walls by the burning ground, GAURI frame left and KESI frame right sitting on the ground facing each other, knees almost touching; Kesi speaking with her chin lifted, one hand marking the beat; smoke rising behind them. Quiet zone: the sky.",
  "Dusk outside a town wall near a burning ground: two young women sit on the ground face to face, knees almost touching; the darker, older one recites with her chin lifted and one hand marking the beat; the other listens, lips moving; smoke rises behind.", ', a visible body'),
 (52, ['house'], 'scar', 'love',
  "ECU, eye level, 100mm, split by the plank. Light: moonlight. Blocking: a rough planked window in a plastered wall; on the OUTSIDE a girl's palm lies flat on the planks at frame left; below, SAKSHI lies against the wall, her ear to it; through the knot-hole a sliver of red lattice. Quiet zone: the wall above.",
  "Night: a girl's palm lies flat on rough planks nailed over a small window; below, a brown dog lies against the wall with her ear to it; through a knot-hole in the planks a sliver of red lacquered lattice shows. " + RED, ', faces'),
 (53, ['town'], 'scar', 'wonder',
  "EWS, low camera, 24mm. Light: dawn, the sky bleached, sun low behind the far bank. Blocking: SAKSHI small at frame right on the river bank, seen from behind in black silhouette, looking upriver to where a road leaves the plain toward far low hills; the town a dark band behind at frame left. Quiet zone: the sky.",
  "Dawn on a wide river: a brown dog stands small on the bank, seen from behind as a black silhouette, looking upriver to where a road leaves the plain toward far low hills; the town lies as a dark band behind her.", ''),
]

N, P, C = 'narrator', 'people', 'chant'
TEXT = {
 1: [(N, '', "तुम्हें फाटक याद है। एक औरत को उसके आदमी की बाँह ने पीछे रोक लिया था, और उसने फिर भी सब सुना था।"), (N, '', "उसके बाद तुलसी कम बोली। उसकी उँगलियाँ तकली पर दिन भर चलती रहीं।")],
 2: [(N, '', "पाँच बरस बीते। क़स्बा वही था, नदी वही।"), (N, '', "विधान अब फाटक पर पढ़ा नहीं जाता था। वह घरों के भीतर उतर चुका था, जैसे पानी नींव में उतरता है।")],
 3: [(N, '', "माधु बढ़ई की बेटी गौरी पंद्रह की हो गई थी। बाप की छेनी अब उसके हाथ में बड़ी नहीं पड़ती थी।"), (N, '', "पहली रोटी अब वही चौखट पर रखती।")],
 4: [(N, '', "साक्षी रोटी उठाती, और वहाँ ले जाती जहाँ उसे ले जाना होता।"), (N, '', "दाएँ कंधे का जला भर गया था, पर वहाँ बाल नहीं लौटे थे। खाल चिकनी और पीली थी, जैसे किसी ने मुहर लगा दी हो।")],
 5: [(N, '', "उस बरस श्रुतदेव के घर से बुलावा आया: वही श्रुतदेव, जिनकी आवाज़ फाटक पर गूँजी थी।"), (N, '', "पिछवाड़े के कमरे की खिड़की पर जाली चाहिए थी। घर में नई बहू आई थी।")],
 6: [(N, '', "माधु ने जाली ऐसी काटी कि हवा भीतर आए, नज़र नहीं।"), (N, '', "फिर उस पर लाख चढ़ाई। लाल।")],
 7: [(N, '', "दोपहर को गौरी बाप की रोटी लेकर पिछली गली में आई। जाली के पीछे से एक आँख उसे देख रही थी।")],
 8: [(N, '', "रेवती बारह बरस की थी। ब्याह को तीन महीने हुए थे; दूल्हा तीस का था। विधान में यही जोड़ी गिनाई गई थी।"), (P, 'गौरी', "तू दिन भर यहाँ अकेली क्या करती है?"), (P, 'रेवती', "सुनती हूँ।")],
 9: [(N, '', "कमरे की भीतरी दीवार के उस पार श्रुतदेव का आँगन था। सुबह वहाँ लड़के पाठ दोहराते, और रेवती दीवार से कान लगाए बैठी रहती।"), (N, '', "स्त्री के लिए मंत्र नहीं, ऐसा विधान था। दीवार को किसी ने नहीं बताया था।")],
 10: [(N, '', "अगले दिन गौरी आधी रोटी लाई और जाली के सबसे नीचे वाले छेद से भीतर सरका दी।"), (P, 'रेवती', "बढ़ई के घर की? किसी ने देख लिया तो?"), (P, 'गौरी', "तो कहना, कुतिया लाई थी।")],
 11: [(N, '', "फिर यह रोज़ का हुआ। रोटी भीतर जाती, बाहर एक कथा आती।"), (N, '', "जो रेवती दीवार से सुनती, वह जाली से निकल जाता।")],
 12: [(P, 'रेवती', "एक ऋषि घर छोड़ने लगे, तो पत्नी से बोले: जो है, उसका बँटवारा कर देता हूँ। मैत्रेयी ने पूछा, धन से भरी पूरी धरती मेरी हो जाए, तो क्या मैं अमर हो जाऊँगी? नहीं? तो जिससे अमर न होऊँ, उसका मैं क्या करूँ?"), (P, 'गौरी', "हमें कोई आधी रोटी नहीं देता, और वह पूरी धरती लौटा रही थी!")],
 13: [(N, '', "रेवती हँसी, मुँह पर हाथ दबाकर। उस घर में हँसी की भी आवाज़ होती थी, और आवाज़ों पर कान।")],
 14: [],
 15: [(N, '', "उस बरसात बुख़ार आया। श्रुतदेव का बेटा सोमदत्त सात दिन में चला गया।"), (N, '', "चिता क़स्बे के बाहर जली। उसे पुन्ना ने सँभाला: आख़िरी हाथ उसी के थे।")],
 16: [(N, '', "रेवती तेरह की थी। अपने आदमी को उसने चार बार देखा था।")],
 17: [(N, '', "तेरहवें दिन आँगन में घर के मर्द बैठे। बात रेवती की थी। रेवती वहाँ नहीं थी।")],
 18: [(N, '', "श्रुतदेव के बड़े भाई भवदत्त ने हिसाब रखा, जैसे बही में अनाज रखा जाता है।"), (P, 'भवदत्त', "जवान है। बेऔलाद है। मायका दूर है।"), (P, 'भवदत्त', "किसी दूसरे घर गई, तो हमारा ख़ून कहाँ-कहाँ जाएगा, कौन गिनेगा?")],
 19: [(N, '', "श्रुतदेव ने वही किया जो वे जानते थे: विधान दोहराया। धीमे, जैसे कोई वैद्य परहेज़ बताता है।"), (P, 'श्रुतदेव', "फूल, कंद और फल खाकर देह सुखाए। किसी दूसरे पुरुष का नाम तक मुँह पर न लाए। मरने तक सहे, संयम से।"), (P, 'श्रुतदेव', "यही उसकी रक्षा है।")],
 20: [(N, '', "दीवार ने यह भी पहुँचा दिया, जैसे पाठ पहुँचाती थी।")],
 21: [(N, '', "उस दिन से रेवती की थाली में कंद और फल आए। दिन में एक बार।"), (N, '', "श्लोक में एक छोटा-सा शब्द था: ‘चाहे तो’। आँगन में वह किसी को याद नहीं रहा।")],
 22: [(N, '', "गौरी रोटी के टुकड़े करती और जाली के छेदों से एक-एक भीतर सरकाती। रेवती अँधेरे में खाती, चबाने की आवाज़ भी दबाकर।")],
 23: [(P, 'रेवती', "पति को देवता मानना है, गुण हों या न हों। ऐसा लिखा है।"), (P, 'रेवती', "चार बार देखा था उन्हें, गौरी। चार बार के देवता के लिए उम्र भर का उपवास।")],
 23.1: [(N, '', "उस शाम गौरी ने बदले में एक कथा दी। मेले में एक सूत गाता था, और उसकी कथा के आगे कोई दीवार नहीं थी।"), (P, 'गौरी', "एक राजा जुए में सब हार गया: राज, भाई, फिर ख़ुद को। फिर उसने पत्नी को दाँव पर लगाया।")],
 23.2: [(N, '', "द्रौपदी को बालों से खींचकर सभा में लाया गया, एक ही वस्त्र में।"), (P, 'द्रौपदी', "जाकर उस जुआरी से पूछो: पहले किसे हारा, ख़ुद को या मुझे?")],
 23.3: [(N, '', "सभा में बड़े-बूढ़े बैठे थे। सबसे बड़े ने इतना कहा: धर्म सूक्ष्म है; मैं तेरे प्रश्न का ठीक उत्तर नहीं दे सकता।"), (N, '', "एक ही युवक बोला, विकर्ण: जो ख़ुद को पहले हार चुका, वह पत्नी को दाँव पर नहीं लगा सकता; वह जीती नहीं गई। उसे चुप करा दिया गया।")],
 23.4: [(P, 'कर्ण', "तीन के पास अपना धन नहीं होता: दास, शिष्य, और वह स्त्री जो स्वतंत्र नहीं।")],
 23.5: [(P, 'रेवती', "हमारे आँगन में भी यही पढ़ाया जाता है: पत्नी, बेटा और दास, तीनों का अपना कुछ नहीं।"), (P, 'गौरी', "फाटक पर भी चिल्लाया गया था। अम्मा ने सुना था।")],
 24: [(N, '', "घर लौटकर गौरी ने माँ से पूछा। तुलसी कातती रही।"), (P, 'गौरी', "अम्मा, बापू न रहे, तो तू भी कंद खाएगी?"), (P, 'तुलसी', "हमारे यहाँ औरत फिर घर बसा लेती है।"), (P, 'गौरी', "उनके यहाँ क्यों नहीं?"), (P, 'तुलसी', "उनकी औरत के भीतर उनकी जात रहती है। उसे वे बाहर नहीं जाने देते।")],
 25: [(N, '', "उस रात तकली देर तक चली।")],
 26: [(N, '', "एक शाम रेवती ने कथा नहीं सुनाई। उसने पाठ सिखाना शुरू किया, जैसे आँगन में लड़कों को सिखाया जाता था: पद-पद, सुर के साथ।"), (P, 'रेवती', "यह पूरा याद रखना। मेरे बाद भी।")],
 27: [(N, '', "विदेह के राजा जनक ने हज़ार गायें घेरीं, और हर एक के सींगों पर सोना बँधवाया। कहा: तुममें जो सबसे बड़ा ज्ञानी हो, ले जाए।"), (N, '', "याज्ञवल्क्य ने अपने शिष्य से कहा: हाँक ले चल। सभा भड़क उठी।")],
 28: [(N, '', "प्रश्न करने वालों में एक स्त्री थी: गार्गी वाचक्नवी।"), (P, 'गार्गी', "यह सब जल में ताने-बाने-सा बुना है। तो जल किसमें बुना है?"), (N, '', "वह पूछती गई, लोक के पार लोक, जब तक ब्रह्म तक न पहुँची।")],
 29: [(P, 'याज्ञवल्क्य', "गार्गी, अति-प्रश्न मत कर, कहीं तेरा सिर न गिर पड़े।"), (N, '', "उसके बाद गार्गी वाचक्नवी चुप हो गई।")],
 30: [(P, 'गौरी', "बस? चुप हो गई?"), (P, 'रेवती', "उस दिन। फिर वह लौटी।")],
 31: [(N, '', "सभा फिर बैठी, और गार्गी फिर खड़ी हुई।"), (P, 'गार्गी', "जैसे काशी या विदेह का कोई योद्धा-पुत्र उतरा हुआ धनुष फिर चढ़ाए, और बेधने वाले दो नुकीले तीर हाथ में लेकर उठे, वैसे ही मैं दो प्रश्न लेकर तुम्हारे सामने उठी हूँ।")],
 32: [(N, '', "उसने दोनों तीर छोड़े। याज्ञवल्क्य ने उत्तर दिए।"), (P, 'गार्गी', "आदरणीय ब्राह्मणो, इन्हें प्रणाम करके छूट जाओ, तो इसे भी बड़ी बात समझना।"), (N, '', "उसके बाद वाचक्नवी फिर चुप हो गई।")],
 33: [(P, 'गौरी', "हारी या जीती?"), (P, 'रेवती', "ग्रंथ नहीं बताता। पढ़ने वाले आज तक झगड़ते हैं।"), (P, 'रेवती', "पर वह उस सभा में खड़ी हुई थी, गौरी। दो बार।")],
 34: [(P, 'गौरी', "...वैसे ही मैं दो प्रश्न लेकर तुम्हारे सामने उठी हूँ।"), (P, 'रेवती', "‘दो प्रश्न’ पर तेरा सुर गिरता है। ऊपर रख।"), (N, '', "रेवती ने उसे वैसे ही टोका, जैसे आँगन में श्रुतदेव टोकते थे। यह भी उसने दीवार से सीखा था।")],
 35: [(N, '', "उसी शाम श्रुतदेव पिछली गली से लौट रहे थे। उन्होंने अपना पाठ सुना: बढ़ई की लड़की के मुँह से, सही सुर में।")],
 36: [(N, '', "गौरी भागी। साक्षी नहीं भागी। वह जाली के नीचे खड़ी रही, गर्दन के बाल खड़े, और भौंकती रही।")],
 37: [(N, '', "उस रात श्रुतदेव पहली बार उस कमरे में आए, जहाँ उनके बेटे की विधवा रहती थी।"), (P, 'श्रुतदेव', "किसने सिखाया उसे?"), (P, 'रेवती', "मैंने।"), (P, 'श्रुतदेव', "और तुझे?"), (P, 'रेवती', "आपकी दीवार ने।")],
 38: [(N, '', "उन्होंने ऊँचा नहीं बोला। उन्हें कभी ऊँचा बोलने की ज़रूरत नहीं पड़ी थी।"), (P, 'श्रुतदेव', "जो शूद्र को धर्म समझाए, वह उसके साथ असंवृत नरक में डूबता है। ऐसा लिखा है।"), (P, 'श्रुतदेव', "और स्त्री के लिए मंत्र नहीं। यह भी लिखा है।")],
 39: [(N, '', "तेरह बरस की विधवा उठकर खड़ी हुई।"), (P, 'रेवती', "आप गार्गी को पढ़ाते हैं। उसने कहा था, मैं दो प्रश्न लेकर उठी हूँ। मेरे भी दो हैं।"), (P, 'रेवती', "पहला: गार्गी आज इस घर में होती, तो किस कमरे में रहती?"), (P, 'रेवती', "दूसरा द्रौपदी का है: आपका बेटा पहले ख़ुद को हार गया। जो ख़ुद को हार चुका, उसका मुझ पर क्या दाँव बचा? मैं अब किसकी हूँ?")],
 39.5: [(P, 'श्रुतदेव', "धर्म सूक्ष्म है, रेवती।"), (N, '', "उस सभा में भीष्म ने भी यही कहा था, और यह भी कि वे उत्तर नहीं दे सकते।"), (P, 'रेवती', "तो पहला?")],
 40: [(P, 'श्रुतदेव', "अति-प्रश्न मत कर। कहीं..."), (N, '', "बाक़ी पंक्ति उन्होंने नहीं कही। दोनों जानते थे कि वह कहाँ ख़त्म होती है।")],
 41: [(N, '', "उसके बाद रेवती चुप हो गई।")],
 42: [(N, '', "उस रात श्रुतदेव का आदमी माधु के घर आया, और चला गया। उसके जाते ही माधु ने गौरी पर हाथ उठाया।")],
 43: [(N, '', "हाथ उतरा नहीं। तुलसी ने कलाई पकड़ ली थी।"), (P, 'तुलसी', "उस दिन फाटक पर तुमने मुझे रोका था। आज मैं रोकती हूँ।"), (N, '', "माधु ने कलाई छुड़ाई नहीं।")],
 44: [(P, 'माधु', "कल सुबह बुलाया है। जाली पर तख़्ते ठोकने।"), (N, '', "किसी ने कुछ नहीं कहा। अंगीठी चटकती रही।")],
 45: [(N, '', "जो जाली माधु ने हवा के लिए काटी थी, उस पर उसने अपने हाथों से तख़्ते ठोके। मज़दूरी पूरी मिली।")],
 46: [(N, '', "साक्षी को दो बार घसीटकर गली के बाहर छोड़ा गया। दोनों बार वह लौट आई, और तख़्तों के नीचे लेट गई।")],
 47: [(N, '', "आख़िरी तख़्ते में एक गाँठ थी, जो उँगली से दबाओ तो निकल जाती। माधु ने उसे भरा नहीं।")],
 48: [(N, '', "उन्नीस सौ सोलह में बाबासाहेब आंबेडकर ने यही हिसाब लिखा: जो जाति अपने भीतर बंद रहना चाहे, उसके पास पति खो चुकी स्त्री के लिए दो ही रास्ते बचते हैं। पति की चिता पर जला दो, या उम्र भर विधवा रखो।"), (N, '', "यह उनका तर्क है, किसी घर का अभिलेख नहीं। इस घर ने दूसरा रास्ता चुना, और उसे रक्षा कहा।")],
 49: [(N, '', "गार्गी की सभा का कोई साल नहीं मिलता। बाबासाहेब ने गार्गी और मैत्रेयी की कथाओं को इसका प्रमाण माना कि मनु से पहले के समय में स्त्री विद्या की सबसे ऊँची चोटी तक जा सकती थी।"), (N, '', "गार्गी का नाम उसी ग्रंथ में बचा रहा, जिसके मंत्र उसकी बेटियों के लिए बंद कर दिए गए।")],
 50: [(N, '', "रात को गौरी गाँठ के छेद पर होंठ रखती और पहला तीर भीतर भेजती। भीतर से दूसरा लौटता।"), (N, '', "रेवती उस कमरे में कितने बरस रही, यह किसी बही में नहीं लिखा।")],
 51: [(N, '', "गौरी ने दोनों तीर केसी को दिए, क़स्बे के बाहर, जहाँ धुआँ उठता था।"), (P, 'केसी', "...वैसे ही मैं दो प्रश्न लेकर तुम्हारे सामने उठी हूँ।"), (N, '', "विधान फाटक तक पहुँचा था। सवाल फाटक के बाहर तक।")],
 52: [(N, '', "तुमने अब तक दीवारें बाहर से देखीं: गली की, आँगन की, फाटक की। यह दीवार घर के भीतर उठी थी, औरत की देह पर।"), (N, '', "पर बढ़ई जानते हैं: हर तख़्ते में कहीं न कहीं गाँठ होती है।")],
 53: [(N, '', "अगली कथा पीछे लौटती है: इस किताब से सदियों पहले, जब इसी धरती पर कोई घर छोड़कर निकला था, यह पूछने कि दुख किसमें बुना है।")],
}

INV = 'यह दृश्य और इसके संवाद हमारी रचना हैं।'
ST15 = 'https://sacred-texts.com/hin/sbe15/'
BU31 = {'id': 'bu-muller1884', 'loc': 'बृहदारण्यक III, 1, 1–2 (जनक की हज़ार गायें, ‘Drive them away, my dear’), पृ. 121', 'url': ST15 + 'sbe15064.htm'}
BU36 = {'id': 'bu-muller1884', 'loc': 'बृहदारण्यक III, 6, 1 (‘Do not ask too much, lest thy head should fall off’; ‘After that Gârgî Vâkaknavî held her peace’), पृ. 130–131', 'url': ST15 + 'sbe15069.htm'}
BU38 = {'id': 'bu-muller1884', 'loc': 'बृहदारण्यक III, 8, 1–2 (‘I shall ask him two questions’; योद्धा-पुत्र और ‘two pointed foe-piercing arrows’), पृ. 136; III, 8, 12 (‘you may consider it a great thing, if you get off by bowing before him’; ‘held her peace’), पृ. 139', 'url': ST15 + 'sbe15071.htm'}
BU24 = {'id': 'bu-muller1884', 'loc': 'बृहदारण्यक II, 4, 1–3 (‘if this whole earth, full of wealth, belonged to me’; ‘What should I do with that by which I do not become immortal?’), पृ. 108–109', 'url': ST15 + 'sbe15061.htm'}
MANU = 'https://sacred-texts.com/hin/manu/'
M994 = {'id': 'manu-buhler1886', 'loc': 'IX.94 (‘A man, aged thirty years, shall marry a maiden of twelve...’)', 'url': MANU + 'manu09.htm'}
M918 = {'id': 'manu-buhler1886', 'loc': 'IX.18 (‘For women no (sacramental) rite (is performed) with sacred texts’)', 'url': MANU + 'manu09.htm'}
M93 = {'id': 'manu-buhler1886', 'loc': 'IX.3 (‘Her father protects (her) in childhood...’); V.147–148', 'url': MANU + 'manu09.htm'}
M5 = {'id': 'manu-buhler1886', 'loc': 'V.157–158 (‘let her emaciate her body by (living on) pure flowers, roots, and fruit’; ‘she must never even mention the name of another man’; ‘Until death let her be patient’)', 'url': MANU + 'manu05.htm'}
M5154 = {'id': 'manu-buhler1886', 'loc': 'V.154 (‘a husband must be constantly worshipped as a god by a faithful wife’)', 'url': MANU + 'manu05.htm'}
M480 = {'id': 'manu-buhler1886', 'loc': 'IV.80–81 (‘he who explains the sacred law (to a Sudra)... will sink together with that (man) into the hell (called) Asamvrita’)', 'url': MANU + 'manu04.htm'}
M8416 = {'id': 'manu-buhler1886', 'loc': 'VIII.416 (‘A wife, a son, and a slave, these three are declared to have no property’), पृ. 326', 'url': MANU + 'manu08.htm'}
GG = 'https://sacred-texts.com/hin/m02/'
CE = 'https://sanskritdocuments.org/mirrors/mahabharata/mahabharata-bori.html'
CE60 = {'id': 'mbh-ce-sabha', 'loc': '2.60.7 (‘किं नु पूर्वं पराजैषीर् आत्मानं मां नु भारत’), 2.60.22 (दुःशासन ‘जग्राह केशेषु’), 2.60.40 (भीष्म: ‘न धर्मसौक्ष्म्यात् सुभगे विवेक्तुं शक्नोमि ते प्रश्नम् इमं यथावत्’)', 'url': CE}
CE61 = {'id': 'mbh-ce-sabha', 'loc': '2.61.12 (विकर्ण बोलता है), 2.61.17 (राजा ‘साधु या असाधु’ कुछ नहीं बोले), 2.61.23–24 (‘जितेन पूर्वं चानेन पाण्डवेन कृतः पणः’; ‘मन्ये न विजिताम् इमाम्’), 2.61.26 (कर्ण क्रोध में)', 'url': CE}
CE63 = {'id': 'mbh-ce-sabha', 'loc': '2.63.1 (कर्ण: ‘त्रयः किलेमे अधना भवन्ति दासः शिष्यश् चास्वतन्त्रा च नारी’)', 'url': CE}
CHK = {'id': 'chakravarti1993', 'loc': 'पृ. 579: ‘The purity of women has a centrality in brahmanical patriarchy, as we shall see, because the purity of caste is contingent upon it.’'}
MB66 = {'id': 'mbh-ganguli', 'loc': 'सभा पर्व, Section LXVI: ‘whom he hath lost first, himself, or me’ (पृ. 126), ‘seized the queen by her locks’ (पृ. 128), ‘morality is subtle’ (पृ. 129)', 'url': GG + 'm02066.htm'}
MB67 = {'id': 'mbh-ganguli', 'loc': 'सभा पर्व, Section LXVII (पृ. 130–135): विकर्ण, ‘having first lost himself offered her as a stake… I regard Draupadi as not won’; राजा चुप; कर्ण की फटकार', 'url': GG + 'm02067.htm'}
MB70 = {'id': 'mbh-ganguli', 'loc': 'सभा पर्व, Section LXX, पृ. 137: ‘the slave, the son, and the wife are always dependent. They cannot earn wealth, for whatever they earn belongeth to their master’', 'url': GG + 'm02070.htm'}
B1 = {'id': 'baws1', 'loc': 'Castes in India (1916), पृ. 11: ‘First: burn her on the funeral pyre of her deceased husband and get rid of her.’ / ‘The second remedy is to enforce widowhood on her for the rest of her life.’'}
B3W = {'id': 'baws3', 'loc': 'Revolution and Counter-Revolution, ‘Woman and the Counter-Revolution’, पृ. 431 (‘Women have no knowledge of religion because they have no right to know the Vedas’) और पृ. 432 (गार्गी, मैत्रेयी: ‘Indian women in pre-Manu\'s time could rise to the highest pinnacle of learning and education’)'}

META = {
 1: (['documented-prescribed', 'invented'], [M8416], 'एपिसोड 4 में फाटक पर मनु 8.416 पढ़ा गया था: ‘पत्नी, पुत्र और दास, इन तीनों के पास अपनी कोई संपत्ति नहीं’ (ब्यूलर, 1886)। तुलसी, उसकी चुप्पी और तकली हमारी रचना हैं।'),
 2: (['invented'], [], 'क़स्बा और ‘पाँच बरस’ हमारी रचना हैं। कथा का समय वही है जो एपिसोड 4 का: मनुस्मृति का समय, जिसे ओलिवेल ईसा की दूसरी-तीसरी सदी में रखते हैं।'),
 8: (['documented-prescribed', 'invented'], [M994], 'मनु 9.94 (ब्यूलर, 1886): तीस बरस का पुरुष बारह बरस की कन्या से, या चौबीस का आठ बरस की से ब्याह करे। यह विधान है; रेवती का ब्याह हमारी रचना है।'),
 9: (['documented-prescribed', 'documented-text', 'invented'], [M918, B3W], 'मनु 9.18 (ब्यूलर, 1886): स्त्रियों के संस्कार मंत्रों के साथ नहीं होते, यही नियम है। आंबेडकर: ‘स्त्रियों को धर्म का ज्ञान नहीं, क्योंकि उन्हें वेद जानने का अधिकार नहीं’ (खंड 3, पृ. 431)। दीवार से सुनना हमारी रचना है।'),
 12: (['documented-text', 'invented'], [BU24], 'बृहदारण्यक उपनिषद 2.4.1–3 (मैक्स मूलर, 1884): याज्ञवल्क्य घर छोड़ते हुए संपत्ति बाँटना चाहते हैं; मैत्रेयी पूछती है कि धन से भरी पूरी धरती से क्या वह अमर होगी, और कहती है, ‘जिससे मैं अमर न होऊँ, उसका मैं क्या करूँ?’ रेवती का सुनाना और गौरी की हँसी हमारी रचना हैं।'),
 15: (['invented'], [], 'सोमदत्त की मृत्यु और चिता हमारी रचना हैं। पुन्ना एपिसोड 4 का पात्र है।'),
 18: (['inferred', 'invented'], [B1], 'भवदत्त का ‘हिसाब’ आंबेडकर के 1916 के तर्क से बना है: जो जाति अपने भीतर ही ब्याह करे, उसे पति खो चुकी स्त्री को ‘ठिकाने लगाना’ पड़ता है, ताकि वह जाति के बाहर न जाए (खंड 1, पृ. 11)। यह उनका विश्लेषण है, किसी घर का अभिलेख नहीं। संवाद हमारे हैं।'),
 19: (['documented-prescribed', 'invented'], [M5, M93], 'मनु 5.157–158 (ब्यूलर, 1886): पति के मरने पर स्त्री ‘चाहे तो’ (at her pleasure) फूल, कंद और फल खाकर देह सुखाए; किसी दूसरे पुरुष का नाम तक न ले, मरने तक सहनशील, संयमी और पवित्र रहे। ‘रक्षा’ मनु 9.3 और 5.147–148 से है: बचपन में पिता, यौवन में पति, बुढ़ापे में पुत्र रक्षा करें; स्त्री कभी स्वतंत्र न रहे। हिंदी भावानुवाद हमारा है।'),
 21: (['documented-prescribed', 'invented'], [M5], 'मनु 5.157 (ब्यूलर, 1886) देह सुखाने को विधवा की इच्छा पर छोड़ता है: ‘At her pleasure let her emaciate her body by (living on) pure flowers, roots, and fruit’। दूसरे पुरुष का नाम न लेना (5.157) और मरने तक संयम (5.158) ‘must’ हैं। घर का ‘चाहे तो’ भूल जाना, और ‘दिन में एक बार’, हमारी रचना है।'),
 23: (['documented-prescribed', 'invented'], [M5154], 'मनु 5.154 (ब्यूलर, 1886): पति गुणहीन हो, तब भी पतिव्रता पत्नी उसे सदा देवता की तरह पूजे। आंबेडकर इसी श्लोक को उद्धृत करते हैं (खंड 3, पृ. 432)। रेवती के शब्द हमारे हैं।'),
 23.1: (['invented'], [], 'गौरी का कथा सुनाना और मेले का सूत हमारी रचना हैं। महाभारत की कथा मंदिर-आँगन के बाहर गाई-सुनाई जाती रही; यहाँ यह केवल कथा की बात है, किसी तारीख़ का दावा नहीं।'),
 23.2: (['tradition', 'documented-text'], [CE60, MB66], 'महाभारत, सभा पर्व, पुणे आलोचनात्मक संस्करण (एजर्टन, 1944) 2.60.7: द्रौपदी पूछती है, ‘पहले किसे हारा, ख़ुद को या मुझे?’; 2.60.22: दुःशासन उसे बालों से पकड़ता है। गांगुली के अनुवाद (प्रचलित पाठ) में यह Section LXVI है, जहाँ वह ‘एक ही वस्त्र’ में है (पृ. 127)। यह महाकाव्य की परंपरा है, इतिहास नहीं। हिंदी भावानुवाद हमारा है।'),
 23.3: (['tradition', 'documented-text'], [CE60, CE61, MB66, MB67], 'आलोचनात्मक संस्करण 2.60.40: भीष्म, ‘धर्म की सूक्ष्मता के कारण मैं तेरे प्रश्न का ठीक-ठीक निर्णय नहीं कर सकता’ (गांगुली LXVI: ‘morality is subtle’, पृ. 129)। 2.61.12–24: विकर्ण का तर्क कि पांडव ख़ुद हारने के बाद दाँव लगा रहा था, इसलिए वह उसे जीती हुई नहीं मानता; 2.61.17: राजा कुछ नहीं बोले (गांगुली LXVII)। फिर कर्ण उसे झिड़कता है (2.61.26 आगे)। हिंदी भावानुवाद हमारा है।'),
 23.4: (['tradition', 'documented-text'], [CE63, MB70, M8416], 'आलोचनात्मक संस्करण 2.63.1, कर्ण: ‘तीन के पास धन नहीं होता: दास, शिष्य, और अस्वतंत्र स्त्री’। गांगुली के प्रचलित पाठ (Section LXX, पृ. 137) में ‘the slave, the son, and the wife’ है। मनु 8.416 में यही विधान ‘पत्नी, पुत्र और दास’ के रूप में है (ब्यूलर, 1886, पृ. 326)।'),
 23.5: (['documented-prescribed', 'invented'], [M8416, CE63], 'एक ही बात तीन जगह: महाकाव्य की सभा में (कर्ण, 2.63.1: दास, शिष्य, अस्वतंत्र स्त्री), धर्मशास्त्र में (मनु 8.416: पत्नी, पुत्र, दास), और एपिसोड 4 में फाटक पर। रेवती और गौरी के शब्द हमारे हैं।'),
 24: (['inferred', 'invented'], [B1, CHK], 'तुलसी की बात आंबेडकर के तर्क की छाया है: बंद जाति के लिए विधवा का पुनर्विवाह ख़तरा है, क्योंकि वह जाति की सीमा तोड़ सकता है (खंड 1, पृ. 11)। उमा चक्रवर्ती (EPW, 3 अप्रैल 1993, पृ. 579): ब्राह्मणवादी पितृसत्ता में स्त्री की ‘पवित्रता’ केंद्र में है, ‘because the purity of caste is contingent upon it’। ‘हमारे यहाँ औरत फिर घर बसा लेती है’ एक पात्र का कथन है, किसी ख़ास जाति का ऐतिहासिक दावा नहीं।'),
 27: (['documented-text', 'tradition'], [BU31], 'बृहदारण्यक उपनिषद 3.1.1–2 (मैक्स मूलर, 1884): विदेह के जनक ने हज़ार गायें घेरीं, हर जोड़ी सींग पर दस पाद सोना बँधा; याज्ञवल्क्य ने शिष्य से कहा, ‘हाँक ले चल’, और ब्राह्मण भड़क उठे। यह उपनिषद की कथा है; सभा का कोई ऐतिहासिक साल नहीं मिलता।'),
 28: (['documented-text', 'tradition'], [BU36], 'बृहदारण्यक 3.6.1: गार्गी वाचक्नवी पूछती है, ‘यह सब जल में ताने-बाने की तरह बुना है, तो जल किसमें?’ और फिर हवा, आकाश, लोक-लोक होते हुए ब्रह्म तक। भावानुवाद हमारा है।'),
 29: (['documented-text', 'tradition'], [BU36], 'बृहदारण्यक 3.6.1 (मैक्स मूलर, 1884, पृ. 131): ‘Do not ask too much, lest thy head should fall off’, और ‘उसके बाद गार्गी वाचक्नवी चुप हो गई।’'),
 31: (['documented-text', 'tradition'], [BU38], 'बृहदारण्यक 3.8.1–2 (मैक्स मूलर, 1884, पृ. 136): गार्गी सभा से कहती है कि वह दो प्रश्न पूछेगी, और स्वयं को काशी या विदेह के उस योद्धा-पुत्र जैसा बताती है जो धनुष चढ़ाकर ‘दो नुकीले, शत्रु-भेदी तीर’ लिए उठता है। भावानुवाद हमारा है।'),
 32: (['documented-text', 'tradition'], [BU38], 'बृहदारण्यक 3.8.12 (मैक्स मूलर, 1884, पृ. 139): ‘इन्हें प्रणाम करके छूट जाओ, तो बड़ी बात समझना’, और ‘उसके बाद वाचक्नवी चुप हो गई।’ ग्रंथ इस चुप्पी का कारण नहीं देता; पढ़ने वाले इसे हार, आदर या चतुराई, अलग-अलग पढ़ते हैं। हम नहीं चुनते।'),
 33: (['documented-text', 'invented'], [BU38], 'ग्रंथ गार्गी की हार या जीत नहीं कहता: वह दो बार चुप होती है (3.6.1 और 3.8.12)। रेवती और गौरी का संवाद हमारी रचना है।'),
 38: (['documented-prescribed', 'invented'], [M480, M918], 'मनु 4.80–81 (ब्यूलर, 1886): जो शूद्र को धर्म समझाए या उसे प्रायश्चित्त बताए, वह उसके साथ ‘असंवृत’ नाम के नरक में डूबता है। मनु 9.18: स्त्रियों के लिए मंत्र नहीं। श्रुतदेव का उद्धरण देना हमारी रचना है।'),
 39: (['invented', 'tradition'], [BU38, CE60, MB66], 'रेवती के दोनों प्रश्न हमारी रचना हैं: पहला गार्गी के ‘दो प्रश्न’ (बृहदारण्यक 3.8.1–2) के ढाँचे पर, दूसरा द्रौपदी के प्रश्न ‘पहले किसे हारा, ख़ुद को या मुझे?’ (महाभारत, सभा पर्व 2.60.7; गांगुली Section LXVI) के तर्क पर।'),
 39.5: (['tradition', 'invented'], [CE60, MB66], 'भीष्म का उत्तर: ‘धर्म की सूक्ष्मता के कारण मैं तेरे प्रश्न का ठीक निर्णय नहीं कर सकता’ (सभा पर्व 2.60.40; गांगुली Section LXVI, पृ. 129: ‘morality is subtle’)। श्रुतदेव का उसे दोहराना हमारी रचना है।'),
 40: (['documented-text', 'invented'], [BU36], 'श्रुतदेव गार्गी को दी गई चेतावनी दोहराते हैं (बृहदारण्यक 3.6.1): ‘अति-प्रश्न मत कर, कहीं तेरा सिर न गिर पड़े।’ उनका पंक्ति अधूरी छोड़ना हमारी रचना है।'),
 41: (['invented'], [BU36], 'उपनिषद का वाक्य ‘उसके बाद वह चुप हो गई’ यहाँ रेवती पर लौटता है। दृश्य हमारी रचना है।'),
 43: (['invented'], [M8416], 'तुलसी का कलाई पकड़ना हमारी रचना है; ‘उस दिन फाटक पर’ एपिसोड 4 का दृश्य है, जहाँ मनु 8.416 पढ़ा गया।'),
 48: (['documented-text', 'inferred'], [B1], 'आंबेडकर, ‘Castes in India’ (1916), Writings and Speeches खंड 1, पृ. 11: ‘First: burn her on the funeral pyre of her deceased husband and get rid of her.’ / ‘The second remedy is to enforce widowhood on her for the rest of her life.’ यह उनका तर्क है कि जाति अपने भीतर बंद कैसे रहती है; यह किसी एक घर या साल का अभिलेख नहीं। मनुस्मृति विधवा के लिए दूसरा रास्ता लिखती है (5.157–158)।'),
 49: (['documented-text', 'documented-prescribed'], [B3W, M918], 'आंबेडकर, खंड 3, पृ. 432: जनक-सुलभा, याज्ञवल्क्य-गार्गी, याज्ञवल्क्य-मैत्रेयी के संवाद दिखाते हैं कि ‘मनु से पहले के समय में भारतीय स्त्रियाँ विद्या की सबसे ऊँची चोटी तक जा सकती थीं।’ (उनकी सूची में शंकराचार्य-विद्याधरी भी है, जो मनु के बहुत बाद के हैं; हम केवल गार्गी और मैत्रेयी लेते हैं।) ‘मंत्र बंद’ मनु 9.18 है।'),
 51: (['documented-text', 'invented'], [BU38], 'केसी एपिसोड 4 की पात्र है। गार्गी की पंक्ति बृहदारण्यक 3.8.2 से; दृश्य हमारी रचना है।'),
 53: (['invented'], [], 'अगली कथा का संकेत, कोई ऐतिहासिक दावा नहीं। सीज़न 2 बुद्ध के समय से शुरू होता है।'),
}

NEG = L.NEG
SHEET_CANVAS = ('Canvas: a 3:2 landscape image (1536 x 1024 pixels). A reference sheet, not a scene: plain dark charcoal-grey ground, evenly lit by one soft light '
                '(the core hard-light rule is relaxed for sheets), no text, no labels, no frames.')

DOG = {
    'adult': 'In this picture Sakshi is a healthy ADULT. On her RIGHT shoulder there is an old healed burn scar, a pale smooth hairless patch the size of a palm (show it only if her right side is visible; it is not a wound and never bleeds).',
    'scar': 'In this picture Sakshi is a healthy ADULT, and her RIGHT side shows: on her RIGHT shoulder an old healed burn scar, a pale smooth hairless patch the size of a palm, clearly visible (not a wound, no blood). Her marks are the same: LEFT ear folded, RIGHT ear up, pale cream LEFT front foot, kinked tail tip.',
}

# sid, title, attachments, spec, subject descriptions, why
SHEETS = [
 ('gauri', 'Sheet: Gauri at fifteen, Tulsi and Madhu, five years after Ep 4', ['style-s1', EP4['family']],
  'Three standing figures side by side, front view, same scale, on a plain ground: (left) MADHU, (centre) TULSI, (right) GAURI at fifteen; above them, head-and-shoulders close-ups of Gauri and Tulsi. They are the SAME family as in the attached Ep 4 sheet, five years older: Gauri has grown from ten to fifteen.',
  [CH['madhu'], CH['tulsi'], CH['gauri']], 'Gauri, Tulsi or Madhu are in {n} of the 53 pictures.'),
 ('revati', 'Sheet: Revati at twelve (bride) and thirteen (widow)', ['style-s1'],
  'Two standing figures side by side, front view, same scale, on a plain ground: (left) REVATI at twelve, a young bride, (right) REVATI at thirteen, widowed, thinner, hair loose; above them, head-and-shoulders close-ups of both, so her face reads as the SAME girl.',
  [CH['revati'], CH['revati-w']], 'Revati is in {n} pictures; the bride and the widow must read as one girl.'),
 ('teacher', 'Sheet: Shrutadeva, his brother Bhavadatta and the pupils', ['style-s1', EP4['reciter']],
  'Two standing figures at the left, SHRUTADEVA and BHAVADATTA, front view, same scale; to the right a row of about six PUPILS seen from behind; above them, a head-and-shoulders close-up of Shrutadeva. Shrutadeva is the SAME man as the reciter in the attached Ep 4 sheet, five years older.',
  [CH['shruta'], CH['uncle'], CH['pupil']], 'The teacher, his brother and the pupils are in {n} pictures.'),
 ('house', 'Sheet: the back room, its red lattice window and the side lane', ['style-s1'],
  'Three views of the SAME place on a plain ground: (top) the back room from inside: the rope cot, the water pot, the small square window with the red lac lattice in the outer wall, the bare inner wall; (bottom left) the side lane outside: the plain plastered wall with the small red lattice window at a standing girl\'s face height; (bottom right) the same window closed with three rough planks nailed across it, one plank with a dark knot. No people, no animals.',
  [HOUSE, LANE], 'The room and the lane are in {n} of the 53 pictures; every view of the window depends on it. ' + RED),
 ('sabha', 'Sheet: the sung legend (Draupadi, Bhishma, Vikarna, Karna)', ['style-s1'],
  'Four standing figures side by side, front view, same scale, on a plain ground: (left) BHISHMA, (second) VIKARNA, (third) DRAUPADI, (right) KARNA; above them, a head-and-shoulders close-up of Draupadi in strict profile, like a figure on an ancient relief. Draupadi is fully covered by her single cloth.',
  [CH['bhishma'], CH['vikarna'], CH['draupadi'], CH['karna']], 'The figures of the sung legend are in {n} pictures (the hall, Gauri\'s story).'),
 ('gargi', 'Sheet: the told legend (Gargi, Yajnavalkya, Janaka)', ['style-s1'],
  'Three standing figures side by side, front view, same scale, on a plain ground: (left) KING JANAKA, (centre) GARGI VACHAKNAVI, (right) YAJNAVALKYA; above them, a head-and-shoulders close-up of Gargi in strict profile, like a figure on an ancient relief.',
  [CH['janaka'], CH['gargi'], CH['yajna']], 'The legend figures are in {n} pictures (panels 27-32).'),
]

REF_DESC = {
    'gauri': 'character sheet: copy the identity of this carpenter, his wife and their fifteen-year-old daughter; ignore its layout',
    'revati': 'character sheet: copy the identity of this girl as a twelve-year-old bride and as a thirteen-year-old widow; ignore its layout',
    'teacher': 'character sheet: copy the identity of this teacher, his elder brother and the look of the pupils; ignore its layout',
    'house': 'location sheet: copy the back room, the small square red lac lattice window and the side lane outside it; ignore its layout and viewpoint',
    'sabha': 'character sheet for the sung legend: copy the identity of the old elder, the young prince, the queen Draupadi and the heavy-jawed man; ignore its layout',
    'gargi': 'character sheet for the told legend: copy the identity of the king, the woman Gargi and the sage; ignore its layout',

    'sakshi': 'Sakshi at three ages: copy her anatomy and her three marks exactly at the age shown in the scene; ignore its layout',
    'style-s1': L.REF['style-s1'],
    'sakshi-s1-turn': L.REF['sakshi-s1-turn'],
    EP4['family']: 'Episode 4 character sheet: the same carpenter family five years younger (Gauri at ten); copy their faces, ignore the grandfather',
    EP4['kesi']: 'Episode 4 character sheet (Punna and Kesi): the same Kesi at twelve; paint her five years older',
    EP4['reciter']: 'Episode 4 character sheet: the same reciter Shrutadeva five years younger; copy his face only',
    EP4['gate']: 'Episode 4 location sheet: copy the walled town, the lane from the gate with the carpenter\'s workshop on its LEFT, and the burning ground outside by the river; ignore its layout and viewpoint',
}
for k in ('gauri', 'revati', 'teacher', 'house', 'gargi', 'sabha', 'sakshi'):
    REF_DESC['ref-' + k] = REF_DESC[k]

_cast = {
    23.1: ['gauri', 'revati-w'], 23.2: ['draupadi', 'kings'], 23.3: ['bhishma', 'vikarna', 'kings'], 23.4: ['karna', 'vikarna'], 23.5: ['revati-w', 'gauri'], 39.5: ['shruta', 'revati-w'],
    1: ['tulsi'], 3: ['gauri', 'madhu'], 5: ['madhu'], 6: ['madhu'], 7: ['gauri'], 8: ['revati', 'gauri'], 9: ['revati'], 10: ['gauri', 'revati'],
    11: ['gauri'], 12: ['gauri', 'revati'], 13: ['revati'], 14: ['gauri', 'revati'], 16: ['revati-w'], 17: ['shruta', 'uncle'],
    18: ['uncle', 'shruta'], 19: ['shruta'], 20: ['revati-w'], 21: ['revati-w'], 22: ['gauri', 'revati-w'], 23: ['revati-w'],
    24: ['tulsi', 'gauri', 'madhu'], 25: ['tulsi', 'gauri'], 26: ['revati-w', 'gauri'], 27: ['janaka', 'assembly'], 28: ['gargi', 'yajna', 'assembly'],
    29: ['yajna', 'gargi'], 30: ['gauri', 'revati-w'], 31: ['gargi', 'assembly'], 32: ['gargi', 'yajna', 'assembly'], 33: ['revati-w'],
    34: ['gauri', 'revati-w'], 35: ['shruta', 'gauri'], 36: ['gauri', 'shruta'], 37: ['shruta', 'revati-w'], 38: ['shruta'], 39: ['revati-w', 'shruta'],
    40: ['shruta', 'revati-w'], 41: ['revati-w'], 42: ['madhu', 'gauri', 'tulsi'], 43: ['tulsi', 'madhu'], 44: ['madhu', 'tulsi', 'gauri'],
    45: ['madhu', 'gauri'], 47: ['madhu'], 49: ['shruta', 'pupil'], 50: ['gauri'], 51: ['gauri', 'kesi'], 52: ['gauri'],
}
KEYREF = {'gauri': 'ref-gauri', 'tulsi': 'ref-gauri', 'madhu': 'ref-gauri', 'revati': 'ref-revati', 'revati-w': 'ref-revati',
          'shruta': 'ref-teacher', 'uncle': 'ref-teacher', 'pupil': 'ref-teacher', 'kesi': EP4['kesi'],
          'gargi': 'ref-gargi', 'yajna': 'ref-gargi', 'janaka': 'ref-gargi', 'assembly': None,
          'draupadi': 'ref-sabha', 'bhishma': 'ref-sabha', 'vikarna': 'ref-sabha', 'karna': 'ref-sabha', 'kings': None}
LOCREF = {'house': 'ref-house', 'town': EP4['gate'], 'workshop': EP4['gate']}


def pid(n):
    return f's1e05-p{n:02d}'


def attach_text(att):
    if not att:
        return '', 'nothing'
    lines = ['Attach these images to the chat, in this order:']
    for i, a in enumerate(att, 1):
        lines.append(f'Image {i}: {a}.png, {REF_DESC.get(a, "reference")}.')
    return '\n'.join(lines) + '\n\n', ', '.join(a + '.png' for a in att)


def build_panel(p):
    n, locs, dog, emo, cam, scene, words, neg = p
    cast_keys = _cast.get(n, [])
    refs = [KEYREF[k] for k in cast_keys if KEYREF.get(k)]
    refs += [LOCREF[l] for l in locs]
    refs = list(dict.fromkeys(refs))
    att = ['style-s1'] + (['ref-sakshi'] if dog else []) + refs
    if len(att) > 4:  # ChatGPT takes 4: drop the style plate first, then the least important refs at the end
        att = [a for a in att if a != 'style-s1']
    att = att[:4]
    head, att_txt = attach_text(att)
    cast = [CH[k] for k in cast_keys]
    parts = [L.CORE, L.MANNER['s1'], L.CANVAS]
    if n in LEGEND:
        parts.append(LEGEND_LOOK)
    parts += ['Camera: ' + cam.replace(', ओज', ''), 'Scene: ' + scene]
    if cast:
        parts.append('Who is in it (match the attached sheets): ' + '; '.join(cast) + '.')
    parts.append(CLOTH)
    negx = NEGX + ('' if n in LEGEND else GOLD)
    if dog:
        parts += [L.SAKSHI, DOG[dog]]
        negs = NEG + L.NEG_DOG + negx + neg + '.'
    else:
        negs = NEG + negx + ', any dog' + neg + '.'
    parts.append(negs)
    return att, att_txt, head + '\n\n'.join(parts)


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
        if sid == 'house':
            parts.append('The place: ' + ' '.join(descs))
            negs = NEG + ', people, any dog or animal, temples, palaces, weapons, modern objects.'
        else:
            parts.append('The subjects: ' + ' '.join(d + '.' for d in descs) + ' Fictional people, painted as real faces, never idealised.')
            parts.append(CLOTH)
            negs = NEG + ', any dog or animal, scenery, props other than described, weapons, modern objects, nudity' + ('' if sid == 'gargi' else ', gold') + '.'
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
        title = f'Ep 5, panel {n:02d} ({ACTS[act_of(n)]}, {p[3]})'
        md = (f'# Ep 5, panel {n:02d}: {ACTS[act_of(n)]} ({p[3]})\n\nSave as `{name}.png` (keep ChatGPT\'s file name; the ingest script renames by generation time).\n\n'
              f'New ChatGPT chat, outside any Project. Attach the images below, then copy the whole block (copy button) and paste it.\n\n'
              f'**Attach:** {att_txt}\n\n**Planned words (for context, not part of the prompt):** {p[6]}\n\n## Prompt\n```text\n{body}\n```\n')
        (OUT / f'{name}.md').write_text(md)
        items.append((name, att, title))
    order = plan(items, EXISTING)
    order = [d for d in order if d['role'] == 'ref'] + sorted((d for d in order if d['role'] == 'leaf'), key=lambda d: d['id'])
    write_manifest(OUT / 'manifest.json', 'art-inbox/s1e05', order, EXISTING)
    (OUT / 'README.md').write_text(INTRO + '<!-- table -->\n' + readme_table(order, EXISTING))
    plan_md()
    print(f'Wrote {len(items)} prompts ({len(SHEETS)} sheets + {len(PANELS)} panels), manifest and README to {OUT.relative_to(ROOT)}')


INTRO = """# Episode 5 image pack: 6 reference sheets + 59 panels

Plan: [`story/s1/ep05/PLAN-v2.md`](../../../story/s1/ep05/PLAN-v2.md). Prompts are generated by `tools/build-ep05-pack.py`; edit that file, not the prompts. Same approved looks-v4 S1 core as Episodes 1-4.

**You need on hand (already made):** `style-s1.png`, `sakshi-s1-turn.png` (in `app/public/art/showcase/` on the preview branch), `ref-sakshi.png` (Episode 1), and the Episode 4 sheets `ref-madhu`, `ref-punna`, `ref-reader`, `ref-gate` named in the table below (they are made in the Episode 4 pack first).

**How:** make them in table order, **a new ChatGPT chat for each**, attaching what the row says. **The first rows are the new reference sheets: rename each one exactly as the row says**, because later prompts attach them. The rest are panels: **keep ChatGPT's file names**, in table order.

**Every panel with Sakshi attaches `ref-sakshi.png` and carries her description** (checked by `tools/check-prompt-refs.py`). Check every Sakshi: LEFT ear folded, RIGHT ear up, pale LEFT front foot, kinked tail tip, and from Episode 4 on a **pale hairless burn scar on her RIGHT shoulder** (panels 4, 50, 52, 56, 58, 59 show it).

**The red:** the window lattice is varnished with red lac (the same lac that waited on the brazier in Episode 3). It is the one red in the episode. Keep every other red out.

**The two legends** (panels 25-27: Draupadi's hall, the story Gauri heard from a singer; panels 32-37: Janaka's cows, Gargi, the two arrows, the text Revati heard through a wall) are the same painted look, composed like an ancient relief come alive.

"""

PLAN_HEAD = """# Ep 5 plan v2: Two Arrows (Season 1 finale)

Status: **written for review, 2026-12-13.** The user asked that Ep 4-5 get climax treatment and said no input was needed before writing. Plan, image pack and full Hindi text (`pages.json`, 59 panels, checked by `tools/fact-gate.mjs`) are written the Ep 1-3 way. Title **दो तीर / Two Arrows**. The old Ep 5 map (`seasons/s1/ep05.md`: Gargi in her own time, a Rig Veda verse, Sita, Draupadi) is **replaced by one story** set in Ep 4's town and era; Gargi and Maitreyi come in as the text one girl teaches another, and Draupadi as the song the other girl gives back. Sita and RV 8.33.17 are dropped (see decisions).

Voice (as Ep 1-3): one unnamed teller who speaks to you (तुम) only at the opening (panel 1) and the close (panel 58), never says मैं, leads with narration; spoken bubbles only where the words are the event. Sakshi never speaks. No Sakshi death (Ep 5 fails the death test: `style/sakshi-deaths.md`).

## The one story
Five years after the gate. Madhu the carpenter (Hari's line) is hired by Shrutadeva, the reciter who read the law at the gate, to make a lattice for the back room of his son's 12-year-old bride, Revati. Madhu varnishes it red with lac. Gauri, 15, brings her father's bread and meets the eye behind the lattice. Bread goes in, stories come out: Revati hears the courtyard lessons through her inner wall. The groom dies of fever; the men of the house reckon the widow like grain (Babasaheb's 1916 "ledger") and Shrutadeva gently recites Manu 5.157-158 as her "protection". Gauri gives back the story a singer sings at the fair: Draupadi in the dice hall asking "whom did he lose first, himself or me?", the elder's "dharma is subtle", and Karna's "the slave, the son and the wife own nothing", the very sentence taught in Revati's courtyard and shouted at Ep 4's gate. Revati, starving on roots, decides to teach Gauri the forbidden text in return: Gargi's two stands in Janaka's assembly (BU 3.6, 3.8), the warning "lest your head fall off", the return "like a warrior with two arrows". Shrutadeva hears his own text in a carpenter's girl's mouth, in tune. In the back room Revati answers "your wall taught me" and asks him two questions: Gargi's (where would she live in this house?) and Draupadi's (your son lost himself first; whose am I now?). He answers the second with Bhishma's "dharma is subtle" and starts Yajnavalkya's warning against the first, and cannot finish it. She falls silent, as Gargi did. That night Madhu raises his hand to Gauri and Tulsi, who was held back from the gate by his arm, holds his wrist. Next morning Madhu nails planks over his own lattice for full wages, and leaves one knot loose. Gauri gives the two arrows to Kesi outside the walls. The law reached the gate; the question went beyond it.

## Feeling
| Ep | Feeling | Shape |
|---|---|---|
| 1 | Wonder, love, grief | A wide ring: a lane and a city |
| 2 | Cold dread | An outsider at the fire |
| 3 | Held breath, then a tender horror | One lane, one wall, one hole |
| 4 | Anger, then dignity | The gate: the hall reads, the herald shouts |
| **5** | **Warmth, then slow suffocation, then defiance: the season's first stand** | A window between two girls; a house in which the wall runs through a woman; the legend bursts open in the middle |

## Cast and what each wants
| Who | Background (tag) | Wants |
|---|---|---|
| **Gauri**, 15 | Madhu and Tulsi's daughter, Hari's line; lays the first roti (invented; from Ep 4) | a friend, and the end of every story |
| **Revati**, 12-13 | Brahmin bride married at 12 to a man of 30 (Manu 9.94), widowed at 13 (invented) | to be a person and not a room |
| **Shrutadeva**, ~58 | the reciter of Ep 4's gate; a calm teacher (invented) | to keep his house within the law, kindly |
| **Bhavadatta**, ~65 | his elder brother; reckons people like grain (invented; Babasaheb's argument) | the blood kept inside the house |
| **Tulsi**, ~35 | Gauri's mother; held back at the gate in Ep 4, silent since (invented) | for her daughter not to be stopped as she was |
| **Madhu**, ~40 | carpenter, Hari's line (invented) | to eat, and for his daughter to be safe |
| **Draupadi, Bhishma, Vikarna, Karna** | the sung legend (Mahabharata, Sabha Parva, Ganguli's translation) | (3 panels) the open story set against the locked one |
| **Kesi**, ~17 | corpse-burner's daughter outside the walls (Ep 4) | (1 panel) to receive the question |
| **Sakshi** | adult, the burn scar from Ep 4 on her right shoulder | the window |

## The four acts
1. **The window** (1-14): Tulsi's hands; the town five years on; the first roti; the order for a lattice; the red lac; the eye; "I listen"; bread in, a story out; Maitreyi and a laugh; fingertips through the lattice. *Warmth.*
2. **The ledger** (15-30): the fever and the pyre (Punna); four times she saw him; the council without her; the reckoning; Manu 5.157-158 recited as care; the wall carries the sentence; roots and fruit; bread in pieces; "a god I saw four times"; Gauri's story in return: Draupadi's question, "dharma is subtle", Vikarna silenced, Karna's "slave, son and wife own nothing", the same sentence as the courtyard and the gate; Tulsi: "their woman carries their caste inside her". *Suffocation.*
3. **Two arrows** (31-47): the lesson begins; the legend (Janaka's cows, Gargi's questions, the warning, the silence, the return with two arrows, the second silence); "lost or won?"; Revati corrects Gauri's pitch as the teacher would; Shrutadeva hears; Sakshi stands; "your wall taught me"; Manu 4.80-81 and 9.18; Revati's two questions (Gargi's and Draupadi's); "dharma is subtle"; the warning left unfinished; "after that Revati held her peace". *Defiance, peak.*
4. **The knot** (48-59): the raised hand and Tulsi's grip; the planks for full wages; Sakshi dragged away twice, returning; the loose knot; the honest panels (Babasaheb's 1916 ledger; Gargi as his evidence and Manu 9.18); arrows through the knot-hole; Kesi; the season close; the hook to Season 2. *The question outlives the law.*

## Rules for the writing (from the study, applied)
- Every spoken exchange is introduced by the teller. Most are two or three lines; Revati's two questions (44) are the one long speech, and they are questions, not a speech at anyone.
- ओज only at panels 25, 32, 36, 44, 49; the teller addresses you only at 1 and 58.
- No villain: Shrutadeva quotes, Bhavadatta counts, Madhu obeys for wages. The cruelty is the law and the arithmetic, and nobody is struck (48-49 the hand never comes down; 52 Sakshi is dragged, not beaten; Draupadi is never shown being dragged, only standing after it, 25).
- The refrain is the Upanishad's own: "उसके बाद वह चुप हो गई" (34, 37, 47).
- Facts go to the sources panel; Babasaheb's argument is labelled as his reading (18, 29, 54).

## Panel list
Linked prompts below. Image numbers match the pack: panel N is `s1e05-pNN`.

"""

PLAN_TAIL = """
## Image plan
- 6 new reference sheets first (Gauri's family at 15, Revati bride and widow, Shrutadeva and his brother, the back room and lane, the Gargi legend, the Draupadi legend), then 59 panels. Reused: `style-s1`, `ref-sakshi` (Ep 1), and the Ep 4 sheets `ref-madhu` (family), `ref-punna` (Kesi), `ref-reader` (Shrutadeva), `ref-gate` (town, workshop, burning ground). Index with a link for every prompt: [`style/prompt-pack/ep05/README.md`](../../../style/prompt-pack/ep05/README.md).
- The red lac lattice is the one red (from panel 6 to 58, glimpsed through the knot in 53 and 58).
- Sakshi appears in {dogn} of the 59 panels, always an adult with the healed burn on her right shoulder.

## Decisions I made (shout if you disagree)
1. **Gargi is told, not visited.** Season 1 ends in Manu's time; the Upanishad comes in as the text the house teaches and a widow passes on. Babasaheb used exactly this pair, Gargi and Maitreyi, as his evidence of women before Manu (vol. 3 p. 432).
2. **Draupadi is in; Sita and RV 8.33.17 are out.** The user's rule (2026-12-13): add them only if they carry real story impact. Draupadi does: her question is the same logic as Revati's case, Karna's line is Manu 8.416 in other words, and hers is the story a Shudra girl could hear openly, against Gargi's locked text. Read in the Pune critical edition (Sabhaparvan, ed. Edgerton 1944: 2.60.7, 2.60.22, 2.60.40, 2.61.12-26, 2.63.1) and in Ganguli's English (vulgate, Sections LXVI-LXX, pp. 126-137). Karna's list in the critical text is slave, pupil and dependent woman (Ganguli: slave, son, wife; Manu 8.416: wife, son, slave), so Revati says Manu's version as the courtyard's. Sita (Uttara Kanda) and RV 8.33.17 would only be mentions, so they stay out.
3. **The ledger is Babasaheb's argument, staged as a family council** and labelled so (panels 18, 54). Burning is only named in his words (48), never shown and never said to have happened in this town.
4. **Shrutadeva is the reciter of Ep 4's gate**, so the law comes home to the house that read it out. He is not a villain: he quotes, gently.
5. **Tulsi's grip (49)** answers Ep 4's last image (her held back by Madhu's arm). It is the season's first refusal inside a Shudra house; Revati's questions (44) are the first inside a Brahmin house.
6. **Madhu planks his own lattice** for full wages, and leaves one knot loose: a carpenter's silent refusal, echoing Ep 3's loose brick.
7. **No pups, no death.** Sakshi's fight is to stand under the window and come back after being dragged off.
8. **Panel 59** points the reader back in time to Season 2 (the Buddha's age) with no factual claim.
"""


def plan_md():
    rows = ['| # | Act | Emotion | Shot (camera) | Picture | Words planned (T = teller, B = spoken) |', '|---|---|---|---|---|---|']
    for p in PANELS:
        n, locs, dog, emo, cam, scene, words, neg = p
        short = scene
        for loc in (HOUSE, LANE, WORKSHOP):
            short = short.replace(loc + ' ', '')
        short = short[:150].rsplit(' ', 1)[0].replace('|', '/') + '...'
        rows.append(f'| {n:02d} | {ACTS[act_of(n)]} | {emo} | {cam.split(".")[0]} | [{pid(n)}](../../../style/prompt-pack/ep05/{pid(n)}.md): {short} | {words.replace("|", "/")} |')
    PLANF.write_text(PLAN_HEAD + '\n'.join(rows) + '\n' + PLAN_TAIL.replace('{dogn}', str(sum(1 for q in PANELS if q[2]))))


def write_pages():
    pages = []
    counter = {}
    for p in PANELS:
        n, locs, dog, emo, cam, scene, _w, neg = p
        act = act_of(n)
        counter[act] = counter.get(act, 0) + 1
        lines = TEXT[n]
        tags, srcs, note = META.get(n, (['invented'], [], INV))
        short = scene
        for loc in (HOUSE, LANE, WORKSHOP):
            short = short.replace(loc + ' ', '')
        page = {'id': f'p{n:02d}', 'scene': f'{act}.{counter[act]}', 'kind': 'scene' if lines else 'silence',
                'text': [t for _, _, t in lines], 'voices': [v for v, _, _ in lines], 'who': [w for _, w, _ in lines],
                'brief': cam.split('.')[0].replace(', ओज', '') + ': ' + short[:170],
                'image': 'none', 'tags': tags, 'sources': srcs, 'note': note}
        pages.append(page)
    (EDIR / 'pages.json').write_text(json.dumps({'pages': pages}, ensure_ascii=False, indent=1) + '\n')
    (EDIR / 'images.json').write_text(json.dumps({'_readme': 'Image plan. Panels are generated from style/prompt-pack/ep05 and ingested by tools/ingest-art.py, which adds each entry here.', 'images': {}}, ensure_ascii=False, indent=1) + '\n')
    ep = json.loads((EDIR / 'episode.json').read_text())
    ep.update({'title': 'दो तीर', 'titleEn': 'Two Arrows', 'dates': 'मनुस्मृति का समय (ओलिवेल: ईसा की दूसरी-तीसरी सदी); एपिसोड 4 के पाँच बरस बाद, वही क़स्बा',
               'status': 'draft-v2-for-review', 'sourcesAudited': True})
    ep['sourcesPage'] = {
        'heading': 'स्रोत और टिप्पणियाँ',
        'notes': [
            'गौरी, रेवती, श्रुतदेव, भवदत्त, तुलसी, माधु, केसी, क़स्बा, खिड़की और सारे संवाद हमारी रचना हैं (invented)। ‘पहली रोटी’, लाख और ‘साक्षी’ पिछले एपिसोडों से आई कथा की डोर हैं, कोई ऐतिहासिक दावा नहीं।',
            'स्त्रियों के विधान मनुस्मृति के हैं (ब्यूलर, 1886): ब्याह की उम्र 9.94; स्त्री के लिए मंत्र नहीं 9.18; रक्षा और स्वतंत्र न होना 9.3, 5.147–148; पति देवता 5.154; विधवा का कंद-फल, दूसरे पुरुष का नाम तक नहीं, मरने तक संयम 5.157–158; शूद्र को धर्म समझाने वाला नरक में 4.80–81; पत्नी, पुत्र, दास की संपत्ति नहीं 8.416 (पृ. 326)। ये विधान हैं: उनमें लिखा है कि क्या किया जाए, यह नहीं कि किसी घर में कब किया गया। हिंदी भावानुवाद हमारा है।',
            'गार्गी और मैत्रेयी बृहदारण्यक उपनिषद से हैं (मैक्स मूलर, SBE 15, 1884): जनक की सभा 3.1.1–2 (पृ. 121); गार्गी के प्रश्न और चेतावनी 3.6.1 (पृ. 130–131); ‘दो तीर’ 3.8.1–2 (पृ. 136) और अंत 3.8.12 (पृ. 139); मैत्रेयी 2.4.1–3 (पृ. 108–109)। ग्रंथ गार्गी की चुप्पी का कारण नहीं देता: उसे हार, आदर या चतुराई, अलग-अलग पढ़ा गया है। हम नहीं चुनते।',
            'द्रौपदी की सभा महाभारत (सभा पर्व) की परंपरा है, इतिहास नहीं। संस्कृत पाठ पुणे के आलोचनात्मक संस्करण (सभापर्व, सं. फ़्रैंकलिन एजर्टन, BORI 1944) से पढ़ा: द्रौपदी का प्रश्न 2.60.7; भीष्म, ‘धर्म की सूक्ष्मता के कारण मैं ठीक उत्तर नहीं दे सकता’ 2.60.40; विकर्ण 2.61.12–24 और राजाओं की चुप्पी 2.61.17; कर्ण, ‘तीन के पास धन नहीं: दास, शिष्य और अस्वतंत्र स्त्री’ 2.63.1। अंग्रेज़ी में गांगुली का अनुवाद (1883–96, प्रचलित पाठ) Sections LXVI–LXX, पृ. 126–137; वहाँ कर्ण की सूची ‘slave, son, wife’ है। सीता और ऋग्वेद 8.33.17 इस कथा में नहीं लिए गए।',
            'आंबेडकर, ‘Castes in India’ (1916), Writings and Speeches खंड 1, पृ. 11: बंद जाति के सामने पति खो चुकी स्त्री के लिए दो ‘उपाय’, चिता पर जलाना या उम्र भर का वैधव्य। यह उनका तर्क है कि जाति अपने भीतर ब्याह से कैसे बँधी रहती है; कथा का ‘हिसाब’ उसी तर्क पर बना है और उसी नाम से बताया गया है। कथा में किसी को जलाया नहीं जाता।',
            'आंबेडकर, खंड 3, पृ. 431–432 (‘Woman and the Counter-Revolution’): स्त्रियों से वेद का अधिकार लिया गया; और गार्गी, मैत्रेयी जैसे संवाद ‘मनु से पहले’ स्त्रियों की विद्या का प्रमाण हैं। यह उनका पढ़ना है। उनकी सूची में शंकराचार्य-विद्याधरी भी है, जो मनु के बहुत बाद के हैं, इसलिए हम केवल गार्गी और मैत्रेयी लेते हैं। आंबेडकर 8.416 को ‘IX. 416’ छापते हैं; ब्यूलर में यह 8.416 है, और हम वही देते हैं।',
            'मनुस्मृति की तारीख़: ओलिवेल ईसा की दूसरी-तीसरी सदी रखते हैं; बाबासाहेब ने इसे 185 ई.पू. के बाद का माना (खंड 3, पृ. 240)। तारीख़ का पूरा नोट एपिसोड 4 में है।',
        ],
        'refs': [dict(M994), dict(M918), dict(M93), dict(M5154), dict(M5), dict(M480), dict(M8416), dict(BU31), dict(BU36), dict(BU38), dict(BU24), dict(CE60), dict(CE61), dict(CE63), dict(MB66), dict(MB67), dict(MB70), dict(CHK), dict(B1), dict(B3W)],
    }
    (EDIR / 'episode.json').write_text(json.dumps(ep, ensure_ascii=False, indent=1) + '\n')


def _words(n):
    return ' '.join(('H: ' if v == 'chant' else 'B: ' if v == 'people' else 'T: ') + (w + ' ' if w and v != 'narrator' else '') + t for v, w, t in TEXT[n]) or '(silence)'


# Renumber: panels were authored with fractional keys for inserted scenes (e.g. 23.1); number them 1..N in order.
def _act_key(k):
    return 1 if k <= 14 else 2 if k <= 25 else 3 if k <= 41 else 4


_keys = sorted(q[0] for q in PANELS)
_new = {k: i + 1 for i, k in enumerate(_keys)}
ACT = {_new[k]: _act_key(k) for k in _keys}
PANELS = sorted(PANELS, key=lambda q: q[0])
PANELS = [(_new[q[0]],) + q[1:] for q in PANELS]
TEXT = {_new[k]: v for k, v in TEXT.items()}
META = {_new[k]: v for k, v in META.items()}
_cast = {_new[k]: v for k, v in _cast.items()}
LEGEND = {_new[k] for k in LEGEND}
PANELS = [q[:6] + (_words(q[0]), q[6]) for q in PANELS]


if __name__ == '__main__':
    build()
    write_pages()
