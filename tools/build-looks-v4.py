#!/usr/bin/env python3
"""Build the looks-v4 showcase prompts (style/prompt-pack/looks-v4/*.md + README.md).

Source of truth: style/season-looks.md (manners) and style/cinematography.md (Camera line).
Edit the dicts below and re-run:  python3 tools/build-looks-v4.py
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from packorder import plan, write_manifest, readme_table

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'style/prompt-pack/looks-v4'

CORE = ("MOOL core look (keep in every image): an epic painted graphic-novel frame in the spirit of the film 300. "
        "ONE hard light source, usually behind or above the subject; the light source or the sky is the brightest thing in the frame. "
        "At least a third of the frame falls into pure flat black shadow with no detail. Every figure reads first as a clean silhouette with a thin rim of light. "
        "Restricted palette with ONE accent colour, used once or twice, only on what matters. "
        "Painted by hand: dry-brush strokes, heavy grain, ink spatter, visible brushwork. "
        "Monumental framing: very far or very close. The moment is frozen: dust, smoke, sparks or ash hang still in the air. "
        "Bodies have weight like sculpture; nobody poses prettily. Raw, bold and confident, never pretty or sentimental. "
        "Never photographic, not 3D, not glossy CGI, not anime, not a cartoon.")

MANNER = {
    's1': ("Season manner (c. 3300 BCE to 200 CE): bronze and sepia oil-wash over bold black brush-ink shapes on rough paper. "
           "Almost monochrome: bleached ivory sky, bronze and umber earth, huge masses of pure black. "
           "ACCENT: one small touch of deep brick-red ochre, never orange or saffron."),
    's2': ("Season manner (c. 560 BCE to 1650 CE): painted in the manner of the Ajanta cave murals of the 5th century: "
           "every figure first outlined in a fine red-brown line, then modelled with soft shaded contours and pale highlights so bodies look rounded; "
           "graceful bending postures, heavy-lidded lowered eyes, long curved brows, expressive hands; "
           "earth pigments on lime plaster: red and yellow ochre, terre-verte green, lamp black, lime white, pulled toward bronze. "
           "The plaster surface is visible: fine cracks, small flaked patches, grain. "
           "But it is lit and framed like a film: one hard shaft of light from a cave mouth, a lamp or a low sun, half the wall swallowed in black. "
           "ACCENT: one small area of deep lapis-lazuli blue, used sparingly like a precious pigment."),
    's3a': ("Season manner (1818 to 1916, night): tenebrist oil painting in the tradition of the great 17th-century European night painters: "
            "one oil lamp or one window carves faces and hands out of near-total darkness; warm skin, deep umber and black; "
            "thick paint in the light, thin glazes in the dark; visible brushwork. "
            "ACCENT: the gold of the lamp flame, the only warm bright colour."),
    's3b': ("Season manner (1913 to 1927, the rising): monumental mural realism like the political murals of the 1920s and 30s: "
            "crowds painted as one massive body, strong diagonals, simplified heavy forms, faces carved in planes, fire and water as huge shapes; "
            "earth colours, burnt sienna, charcoal black, painted with broad confident strokes on a rough wall surface. "
            "ACCENT: fire red."),
    's3c': ("Season manner (1932 to 1956): intimate chiaroscuro oil portraiture in the manner of late 17th-century Dutch portraits: "
            "half the face in deep shadow, the light side built up in thick warm paint, background lost in brown-black, "
            "a quiet, heavy, thinking stillness; brushwork loose at the edges. "
            "ACCENT: a single small note of royal movement blue (about #2f56a8)."),
    's4': ("Season manner (1956 to today): realist portrait painting in oil, faces painted with full truth, weight and skin, "
           "but always clearly a painting: broad visible strokes, the backgrounds and edges dissolving into loose brushwork, "
           "and here and there raw canvas and charcoal under-drawing left showing at the edges, as if the painting is still being painted. "
           "Natural colour graded warm and dark. ACCENT: the gold of early morning light."),
}

CANVAS = ("Canvas: a 3:2 landscape image (1536 x 1024 pixels), composed for a 19.5:9 cinema crop: keep every figure and anything important "
          "inside the full width and the middle 70 percent of the height. The top 15 percent and bottom 15 percent are plain continuation "
          "of the background, because they will be cropped away.")

SAKSHI = ("Sakshi: an ordinary Indian village dog (pariah type), FEMALE (no male genitals anywhere, in any view), NOT a breed and NOT cute. Square frame: height at the shoulder about equal to body length; "
          "long legs, the elbow at or below half her height; deep narrow chest, tucked belly. Wedge-shaped head, a narrow muzzle as long as the skull, "
          "almond dark-brown steady eyes. Short plain brown coat. Three marks that must ALWAYS be correct: (1) her LEFT ear folds over and hangs down "
          "like a flap, her RIGHT ear stands upright and pricked; the left flap never lifts; (2) her LEFT FRONT FOOT is pale cream up to the wrist like a sock, "
          "the other three feet are brown; (3) her tail is NOT curled into a ring: it is a plain dog tail whose last few inches bend sharply sideways at one hard angle, like a broken twig, a crooked kinked tip that reads as a sharp corner in silhouette. Only her LEFT front foot is pale; the hind feet are brown. Check left and right carefully: "
          "do not mirror the marks. She is a dog, never humanised: no human smile, no tears, no eyebrows, never on hind legs.")

TURN = ("Character turnaround on the season's own plain ground (evenly lit by the season's light, no scenery), no text, no labels. Five figures of the SAME dog "
        "in one row at the same scale, adult and healthy: (1) left profile facing left, standing, so the folded left ear and pale left forepaw face us; "
        "(2) front view, standing; (3) three-quarter view from behind, tail held straight out and level so the sharp kinked corner near its tip is clear; (4) right profile facing right; "
        "(5) a large head-and-shoulders close-up, three-quarter left, rim-lit.")

NEG = ("Do not include: text, lettering, labels, numbers, signatures, watermarks, borders or frames, orange or pink sunset colours, glowing digital effects, "
       "lens flare, glossy CGI, photographic look, cartoon or anime style, 3D rendering, blood, open wounds, gore")
NEG_DOG = ", a cute dog, a breed dog, a dog with both ears up, a dog with both ears down, extra legs, soft pet-portrait lighting"

REF = {
    'style-s1': 'style reference for the MOOL core: copy its light, black masses, grain and brushwork; ignore its content, colours and layout',
    'sakshi-s1-turn': 'IDENTITY MASTER for the dog Sakshi: copy her anatomy, proportions and her three marks exactly; ignore its painting style and layout',
}

# name: (title, season-manner, attach, kind, camera, scene, extra negatives, why)
ITEMS = [
    ('sakshi-s1-turn', 'Sakshi turnaround, S1 (identity master, redo in the round-2 look)', 's1', ['style-s1'], 'turn', None, None, '',
     'Every later Sakshi sheet attaches this one.'),
    ('s1-hero', 'S1 hero: the lane at dawn, Ep 1', 's1', ['sakshi-s1-turn', 'style-s1'], 'dog',
     'EWS, low camera at dog height, 24mm. Light: low white sun directly behind the lane. Blocking: Sakshi foreground right of centre, left side to camera; townspeople far away, small, walking left to right. Quiet zone: the bleached sky, upper left.',
     'A brick city on the Indus, about 2500 BCE, first light. A narrow lane of fired-brick houses with a covered drain down the middle, hearth smoke rising and hanging still. In the foreground SAKSHI, adult, well fed, lies on a house threshold with her chin on her paws, her LEFT side toward us, watching the lane. Far down the lane, a few small black silhouettes of people carrying pots. The one brick-red accent: a red cloth drying on a doorway.',
     ', temples, palaces, weapons, modern objects', 'Wonder, then calm: the city before the hierarchy.'),
    ('style-s2', 'S2 style plate: Ajanta manner, people of the Jataka walls', 's2', ['style-s1'], 'plate',
     'WS frieze, eye level, long lens compressing the crowd. Light: one hard shaft of late sun from frame left, as through a cave mouth. Blocking: the people move left to right across the frame like a mural band. Quiet zone: the black upper right.',
     'A crowded street outside a monastery gate, about 300 BCE, painted like a story wall: a potter at his wheel, a woman carrying water, a barber shaving a man, ferrymen with oars, children, a monk in an ochre robe holding an alms bowl. Ordinary working people only, no kings, no processions. The lapis accent: the blue of the monk\'s bowl cloth or a single woman\'s scarf.',
     ', kings, crowns, jewels, palaces, gold, any dog or animal', 'Tests the Ajanta outline and shading under the core light. Ordinary people only (the patronage caution).'),
    ('sakshi-s2-turn', 'Sakshi turnaround, S2 Ajanta', 's2', ['sakshi-s1-turn', 'style-s2'], 'turn', None, None, '',
     'Pale forepaw becomes lime-white; the red contour keeps the tail angle crisp.'),
    ('s2-hero', 'S2 hero: Upali the barber joins the Sangha, Ep 7', 's2', ['sakshi-s1-turn', 'sakshi-s2-turn', 'style-s2'], 'dog',
     'WS, eye level, 35mm. Light: shaft of evening sun from a cave mouth frame left. Blocking: monks seated in a half circle; Upali, newly shaved, kneels at its open side, center-left; Sakshi at the threshold in the foreground, left side to camera, looking at him. Quiet zone: the dark rock, upper right.',
     'Inside a rock-cut monastery hall at dusk. UPALI, a barber from a low-ranked family, now in a plain ochre robe, head newly shaved, kneels and is received into a half circle of seated monks of every rank; their faces are calm, one older monk leans toward him with an open hand. His old razor and cloth lie set aside on the floor. SAKSHI, adult, fed and calm, sits at the threshold in the light. The lapis accent: one small blue cloth on the older monk\'s shoulder.',
     ', kings, crowns, gold, halos, glowing auras', 'Exhilaration: the gate opens. Tradition-tagged scene (Vinaya, Cullavagga VII).'),
    ('style-s3a', 'S3 Act A style plate: lamp in the dark (eps 13-16)', 's3a', ['style-s1'], 'plate',
     'MS, eye level, 50mm. Light: one oil lamp on the floor, frame left. Blocking: a family close around the lamp; an open door frame right, black. Quiet zone: the black upper half.',
     'Pune, about 1840, night. Inside a one-room house of a labouring family: a mother, a father and two children sit close around a single clay oil lamp on the floor; the lamplight carves their faces and hands out of darkness; the rest of the room is black. A child traces a shape in the dust with one finger. The lamp-gold accent: the flame.',
     ', any dog or animal, portraits of real people', 'Dread and the first lamp.'),
    ('style-s3b', 'S3 Act B style plate: the rising crowd (eps 17-19)', 's3b', ['style-s1'], 'plate',
     'EWS, low camera, 24mm. Light: hard sun behind the crowd. Blocking: a great crowd marches diagonally from lower left to upper right, one body, faces forward. Quiet zone: sky, upper left.',
     'The 1920s, western India. A vast crowd of working men and women in rough cotton, barefoot and in sandals, carrying staffs and plain cloth banners with no writing, marching up a dusty road toward the light; dust hangs still; their faces are carved in strong planes, determined. The fire-red accent: one woman\'s red sari in the front rank.',
     ', any dog or animal, weapons, flags with writing', 'Power and rage as one body.'),
    ('style-s3c', 'S3 Act C style plate: the man alone with paper (eps 20-22)', 's3c', ['style-s1'], 'plate',
     'MCU, eye level, 85mm. Light: one desk lamp, frame right. Blocking: hands and paper in the light, the face half in shadow. Quiet zone: the black left third.',
     'The 1930s. A study at night: a man\'s hands rest on a desk stacked with books and handwritten pages, a fountain pen set down; we see his face only from the mouth down, half lost in shadow; tired, thinking. The blue accent: the cloth binding of one book.',
     ', any dog or animal, recognisable real person, readable writing', 'Betrayal, defiance, thought. Generic: no likeness in the plate.'),
    ('sakshi-s3-turn', 'Sakshi turnaround, S3 Act A (tenebrist)', 's3a', ['sakshi-s1-turn', 'style-s3a'], 'turn', None, None, '',
     'Lean street dog of the 1840s; the lamp catches the pale forepaw.'),
    ('s3-hero', 'S3 hero: the girls\' school by lamplight, Pune 1848, Ep 14', 's3a', ['sakshi-s1-turn', 'sakshi-s3-turn', 'style-s3a'], 'dog',
     'WS, eye level, 35mm. Light: one hanging oil lamp, center. Blocking: girls seated on the floor in a half circle, facing frame right; Savitribai stands frame right teaching, slate in hand; Jyotirao in the doorway behind; Sakshi lies across the threshold in the foreground, left side to camera, facing out into the dark lane like a guard. Quiet zone: the black upper left.',
     'Pune, 1848, a plain room in a house (Bhide Wada), night. About eight girls of different castes, aged six to twelve, sit on a mat with slates. SAVITRIBAI PHULE, age 17: slim, round face, large calm eyes, a plain cotton nine-yard sari drawn over her head, writing a letter on a slate held up to them. JYOTIRAO PHULE, age 21: slim, thin moustache, a white Maharashtrian turban (pheta), white angarkha, stands in the doorway behind, half in shadow. FATIMA SHEIKH, who taught with them (no portrait of her survives, so seen from behind, a shawl over her head, helping a small girl hold her chalk). Outside, the lane is black. SAKSHI, lean, alert, lies across the threshold. The lamp-gold accent: the flame.',
     ', glowing auras, halos, saint-like poses', 'Defiance. Heroes among the girls, not as icons.'),
    ('hero-mahad', 'S3 hero study, Act B: Mahad, 20 March 1927, Ep 19', 's3b', ['sakshi-s1-turn', 'sakshi-s3-turn', 'style-s3b'], 'dog',
     'EWS, low camera from inside the crowd, 24mm. Light: hard noon sun behind the tank. Blocking: the crowd in the foreground fills the lower third, backs to us; on the stone steps of the tank, among them and not above them, Ambedkar bends and cups water in his hands; Sakshi drinks at the water\'s edge, left side to camera. Quiet zone: the sky, upper left.',
     'The Chavdar tank at Mahad, 20 March 1927. Thousands of Mahar and other Dalit men and women in rough cotton fill the stone steps down to the water. Among them DR B. R. AMBEDKAR, age 36: heavy build, round face, round wire-rimmed spectacles, short side-parted black hair, clean-shaven, in a dark Western suit and tie, crouches on the lowest step and lifts water to his mouth in his cupped hands. Others around him are cupping water too. SAKSHI drinks from the tank beside them. The fire-red accent: one red turban in the crowd.',
     ', glowing auras, halos, heroic poses above the crowd, weapons', 'Power, without a saviour: the act is shared.'),
    ('hero-ambedkar', 'S3 hero study, Act C: Ambedkar writing, 1936, Ep 20', 's3c', ['style-s3c'], 'plate',
     'CU, eye level, 85mm. Light: one desk lamp, frame right. Blocking: the face turns toward the lamp; the left half falls into black; books rise behind him like a wall. Quiet zone: the black left third.',
     'Bombay, 1936, night. DR B. R. AMBEDKAR, age 45: heavy build, round face, round wire-rimmed spectacles, receding black hair combed back, clean-shaven, white shirt with the collar open, sleeves rolled, writing at a desk crowded with books and handwritten pages. His face is set, tired and unbroken. The blue accent: the cloth binding of the book under his hand.',
     ', glowing auras, halos, any dog or animal, readable writing', 'The speech he was not allowed to give. Likeness test for the heroes.'),
    ('style-s4', 'S4 style plate: toward the portrait', 's4', ['style-s1'], 'plate',
     'CU portrait, eye level, 85mm. Light: low morning sun from frame left. Blocking: the face center-left, eyes to the lens; the right side dissolves into loose brushwork and raw canvas. Quiet zone: the right third.',
     'Today. An old woman farm labourer in rural Maharashtra, in a worn cotton sari, a lifetime of sun in her face, looks straight at us; steady, unafraid, unsmiling. The edges of the painting dissolve into loose strokes and charcoal under-drawing on raw canvas. The morning-gold accent: the light on her cheek.',
     ', any dog or animal, logos, phones', 'A generic person (no real victim). Faces we can no longer look away from.'),
    ('sakshi-s4-turn', 'Sakshi turnaround, S4 portrait realism', 's4', ['sakshi-s1-turn', 'style-s4'], 'turn', None, None, '',
     'The most realistic Sakshi; still painted, edges loose.'),
    ('s4-hero', 'S4 hero: the night the posters went up, Bombay 1972, Ep 23', 's4', ['sakshi-s1-turn', 'sakshi-s4-turn', 'style-s4'], 'dog',
     'MS, low camera at dog height, 35mm. Light: one street lamp, frame right, and the first grey of morning. Blocking: three young men paste a poster on a chawl wall, left to right; Sakshi sits in the foreground left, left side to camera, watching them. Quiet zone: the dark wall, upper left.',
     'Bombay, 1972, before dawn. Three young Dalit men in their twenties, in cheap shirts and trousers, paste a large hand-painted poster with no readable writing onto the wall of a chawl, a bucket of paste and a brush at their feet; their faces are tired and fierce. Behind them the chawl balconies rise into the dark. SAKSHI, an ordinary healthy street dog, sits and watches. The morning-gold accent: the first light on one man\'s face. No real person\'s likeness.',
     ', readable writing, slogans, logos, recognisable real people, weapons', 'Complex truth: the anger finds its voice. Generic young men, not portraits of real Panthers.'),
]


def attach_lines(att):
    if not att:
        return '', 'nothing'
    lines = ['Attach these images to the chat, in this order:']
    for i, a in enumerate(att, 1):
        what = REF.get(a) or ('Sakshi in this season\'s style: copy how she is painted here, but her marks come from the identity master'
                              if a.startswith('sakshi-') else 'style reference for this season: copy its painting manner, palette, light and grain; ignore its content and layout')
        lines.append(f'Image {i}: {a}.png, {what}.')
    return '\n'.join(lines) + '\n\n', ', '.join(a + '.png' for a in att)


def build(item):
    name, title, s, att, kind, cam, scene, neg, why = item
    head, att_txt = attach_lines(att)
    parts = [CORE, MANNER[s], CANVAS]
    if kind == 'turn':
        parts += [TURN, SAKSHI]
        negs = NEG + NEG_DOG + ', people, scenery.'
    else:
        parts += [f'Camera: {cam}', f'Scene: {scene}']
        if kind == 'dog':
            parts.append(SAKSHI)
            negs = NEG + NEG_DOG + neg + '.'
        else:
            negs = NEG + neg + '.'
    parts.append(negs)
    body = head + '\n\n'.join(parts)
    return (f'# {title}\n\nSave as `{name}.png` (upload to `app/public/art/showcase/inbox/`; the ingest script names it).\n\n'
            f'New ChatGPT chat, outside any Project. Attach the images below, then copy the whole block (copy button) and paste it.\n\n'
            f'**Attach:** {att_txt}\n\n**Why this image:** {why}\n\n## Prompt\n```text\n{body}\n```\n')


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for it in ITEMS:
        (OUT / f'{it[0]}.md').write_text(build(it))
    existing = ['style-s1']
    order = plan([(it[0], it[3], it[1]) for it in ITEMS], existing)
    write_manifest(OUT / 'manifest.json', 'app/public/art/showcase', order, existing)
    readme = OUT / 'README.md'
    intro = readme.read_text().split('<!-- table -->')[0] if readme.exists() else '# Looks v4 prompts\n\n'
    readme.write_text(intro + '<!-- table -->\n' + readme_table(order, existing))
    print(f'Wrote {len(ITEMS)} prompts + manifest.json to {OUT.relative_to(ROOT)}')


if __name__ == '__main__':
    main()
