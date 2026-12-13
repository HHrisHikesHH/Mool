#!/usr/bin/env python3
"""Wall hero prompts: 'trailer' paintings that sit on each season's opened wall (layout A). Reuses the looks-v4 building blocks.
Output: style/prompt-pack/walls/heroes/*.md + README table. Edit this file, not the prompts."""
import importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('lv4', ROOT / 'tools/build-looks-v4.py'); lv4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(lv4)
OUT = ROOT / 'style/prompt-pack/walls/heroes'

# id, title, season key, attach, kind, camera, scene, extra negatives, why
NEW = [
 ('wh-s1-law', 'S1 wall hero: the Law is written (Ep 4)', 's1', ['sakshi-s1-turn', 'style-s1'], 'dog',
  'MS, low camera, 35mm. Light: one oil lamp on the scribe\'s desk, frame left. Blocking: the scribe\'s hands and a palm-leaf strip in the light, foreground left; in the open doorway frame right, a long line of small black silhouettes standing in the dark; Sakshi in the foreground right, outside the doorway, left side to camera, looking in. Quiet zone: the black upper half.',
  'A scribe\'s room at night, about 100 CE. A scribe\'s hands, in the lamplight, draw a stylus across a strip of palm leaf; the strips are stacked beside him. We do not see his face. In the doorway to the right, outside the lamp\'s reach, a long line of waiting people stand as black silhouettes, heads bowed. SAKSHI, thin, sits outside the doorway on the bare ground, watching the writing. The brick-red accent: the scribe\'s cloth.',
  ', readable script, faces of the scribe, weapons, kings', 'Trailer for the season end: the rule is written while the people stand outside.'),
 ('wh-s2-edict', 'S2 wall hero: the edict-cutter (Ep 8)', 's2', ['sakshi-s1-turn', 'sakshi-s2-turn', 'style-s2'], 'dog',
  'WS, low camera, 28mm. Light: two hand lamps held by helpers, frame right, over a huge rock face. Blocking: a stonemason on a bamboo scaffold chiselling lines into the rock, centre; two helpers with lamps beside him; Sakshi at the foot of the scaffold, left side to camera, looking up. Quiet zone: the black rock, upper left.',
  'A great grey boulder at dusk, about 250 BCE. A stonemason, working man in a plain loincloth, chisels rows of small letters into its face; the letters are only abstract marks, no readable script. Two helpers hold clay lamps. Rock dust hangs still. No king, no soldiers, no court. SAKSHI, adult, sits at the foot of the scaffold. The lapis accent: a blue cloth wound on the mason\'s head.',
  ', kings, crowns, soldiers, readable script, gold, halos', 'Trailer: whose hands carved the empire\'s words. Ordinary workers only.'),
 ('wh-s2-nalanda', 'S2 wall hero: dawn at Nalanda (Ep 9)', 's2', ['sakshi-s1-turn', 'sakshi-s2-turn', 'style-s2'], 'dog',
  'EWS, eye level, 28mm, deep perspective. Light: low sun at the far end of a long colonnade. Blocking: monks and lay helpers cross the red-brick courtyard carrying bundles of palm-leaf manuscripts, small in the frame; Sakshi sits by a well in the foreground right, left side to camera. Quiet zone: the shadowed wall, upper left.',
  'A great brick monastery courtyard at dawn, about 700 CE: long colonnades of red brick, many storeys, a stepped brick shrine in the far distance. Monks in ochre and bare-shouldered lay helpers carry bundles of palm-leaf manuscripts across the court; a boy sweeps; mist hangs still. SAKSHI, fed and calm, sits by a well. The lapis accent: one blue cloth on a bundle.',
  ', kings, crowns, armies, fire, gold, modern objects', 'Trailer: awe, the world that could have been.'),
 ('wh-s2-door', 'S2 wall hero: the door that stays shut (Ep 10-12)', 's2', ['sakshi-s1-turn', 'sakshi-s2-turn', 'style-s2'], 'dog',
  'MS, low camera, 35mm. Light: a thin line of lamplight leaking through the crack of a great closed wooden door, centre. Blocking: the door fills the frame centre; five or six poor people sit and kneel on the dust in front of it, backs mostly to us; Sakshi lies among them, left side to camera. Quiet zone: the black stone gateway, upper half.',
  'Night outside the stone gateway of a temple, about 1300 CE. The huge wooden doors are shut; only a line of warm light leaks through the crack. Outside, on the bare ground, men, women and a child of the lowest castes sit and kneel, hands folded toward the door, not allowed in. A man beats a small drum softly. SAKSHI lies among them, chin on paws. The lapis accent: one woman\'s blue shawl.',
  ', gods, idols, priests with faces, gold, halos, readable script', 'Trailer: the counter-revolution closes the door; the poets answer.'),
 ('wh-s3-press', 'S3 wall hero: the press runs at night (Ep 17)', 's3b', ['sakshi-s1-turn', 'sakshi-s3-turn', 'style-s3b'], 'dog',
  'MS, eye level, 35mm. Light: a single bare bulb and the glow of a stove, frame right. Blocking: two men work a hand press, centre; printed sheets hang on a line across the frame like washing; Sakshi sleeps near the stove, foreground left, left side to camera. Quiet zone: the dark wall, upper left.',
  'A tiny printing room in a Bombay chawl, 1920, night. Two working men in rough cotton pull the lever of a hand press, ink on their forearms and faces; a boy sorts metal type; freshly printed sheets hang on a string, all printing illegible. SAKSHI lies near the stove. The fire-red accent: the red glow of the stove on one man\'s face.',
  ', readable lettering, recognisable real people, weapons', 'Trailer: the community gets its own voice.'),
 ('wh-s3-vaikom', 'S3 wall hero: the rope at Vaikom, 1924 (Ep 18)', 's3b', ['style-s3b'], 'plate',
  'WS, low camera, 28mm. Light: hard grey monsoon sun breaking behind a temple wall. Blocking: a long row of seated men faces a rope barrier across the road; the road runs diagonally to the temple wall; rain streaks. Quiet zone: the sky, upper left.',
  'A road beside a temple in Kerala, 1924, monsoon. A single rope is stretched across the road. In front of it a long row of men of different castes sit quietly, calm and determined, rain on their shoulders; across the rope, a few uniformed guards stand stiff and small. The road is flooded ankle-deep. No violence, no raised weapons. The fire-red accent: one man\'s red towel.',
  ', any dog or animal, weapons drawn, readable writing, recognisable real people', 'Trailer: the first lines drawn in the road.'),
 ('wh-s4-bag', 'S4 wall hero: the school bag on the fence (Ep 24)', 's4', ['sakshi-s1-turn', 'sakshi-s4-turn', 'style-s4'], 'dog',
  'WS, low camera at dog height, 35mm. Light: low morning sun from frame left, mist in the field. Blocking: a small cloth school bag hangs on a wooden fence post, centre-right; the field and a few distant roofs behind; Sakshi sits in the foreground left, left side to camera, looking at the bag. Quiet zone: the misty sky, upper right.',
  'A village at dawn in Maharashtra, today. A child\'s small cloth school bag hangs from a fence post at the edge of a field. Nobody is in the picture. Mist lies low; a few tile roofs far away; a pair of small sandals sits under the post. SAKSHI, ordinary and healthy, sits and watches the bag. The morning-gold accent: sun on the bag.',
  ', any people, bodies, blood, readable writing, logos', 'Trailer: witness by absence; no real victim shown.'),
 ('wh-s4-circle', 'S4 wall hero: the women\'s circle (Ep 24)', 's4', ['sakshi-s1-turn', 'sakshi-s4-turn', 'style-s4'], 'dog',
  'MS, eye level, 50mm. Light: early sun through a neem tree, frame left. Blocking: eight women sit in a circle on a courtyard floor; one reads aloud from a paper file; Sakshi lies at the circle\'s edge, foreground right, left side to camera. Quiet zone: the whitewashed wall, upper right.',
  'A village courtyard in the morning, today. Eight Dalit women of different ages, in cotton saris, sit in a close circle under a neem tree, going through a bundle of legal papers; one reads aloud, another holds a stamped affidavit, an older woman listens with her arms folded, steady. Their faces are painted with full truth and weight. SAKSHI lies at the edge of the circle. The morning-gold accent: sun on the papers.',
  ', real victims, recognisable real people, readable writing, logos, phones', 'Trailer: what is still being done: ordinary people doing the law\'s work.'),
 ('wh-s4-window', 'S4 wall hero: the hostel window at dawn (Ep 24)', 's4', ['style-s4'], 'plate',
  'MS, eye level, 50mm. Light: the first morning sun through a barred hostel window, frame left. Blocking: an iron-frame bed, a table with a few books and a small lamp, a blue flag hung to dry on the window bars; no one in the room. Quiet zone: the plain wall, right third.',
  'A university hostel room at dawn, today: an iron cot with a folded blanket, a plain table with a few books and a switched-off lamp, a small blue flag hanging on the window bars, sun just reaching it. Nobody is in the room. The painting dissolves at its edges into loose strokes and charcoal on raw canvas. The morning-gold accent: the sun on the flag.',
  ', any person, any dog or animal, readable writing, logos, real person\'s belongings by name', 'Trailer: the empty room; no one\'s face is used.'),
]

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for it in NEW:
        (OUT / f'{it[0]}.md').write_text(lv4.build(it).replace('Save as `' + it[0] + '.png` (upload to `app/public/art/showcase/inbox/`; the ingest script names it).',
            f'Save as `{it[0]}.png` and put it in `app/public/art/app/walls-inbox/` on branch `claude/project-thread-cygvfa`.'))
    print(f'Wrote {len(NEW)} prompts to {OUT.relative_to(ROOT)}')

if __name__ == '__main__':
    main()
