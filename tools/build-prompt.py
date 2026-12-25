#!/usr/bin/env python3
"""Build image prompts from the shot records ONLY. Never hand-edit a generated prompt: edit shots.md / the world files and rebuild.
  python3 tools/build-prompt.py s1e03 [p09 ...] [--allow-pending]   -> style/prompt-pack/ep03/gen/s1e03-pNN.md
What is built follows the record's status: reroll / new = a full prompt; edit = the one small edit; keep and live = nothing.
Fails if a sheet is not approved (unless --allow-pending), if more than 4 attachments are needed, or if the records do not check."""
import sys, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import shotlib as S
import shotcheck as C

R = S.ROOT; B = R / 'style/prompt-pack/blocks'
EPB = None   # the episode's own block folder (style/prompt-pack/epNN/blocks): a block there replaces the shared one
def blk(n):
    for d in ([EPB] if EPB else []) + [B]:
        if (d / n).exists(): return (d / n).read_text(encoding='utf-8').strip()
    raise FileNotFoundError(n)
SIDE = ("SIDE RULE for Sakshi: {facing} " 
        "If she faces frame-RIGHT we see her RIGHT side: the near ear is her upright RIGHT ear and her near front foot is plain brown; her folded LEFT ear and pale LEFT foot are on the far side (hidden or barely seen); never draw a folded ear or a pale foot on the near side. "
        "If she faces frame-LEFT we see her LEFT side: the near ear is the folded flap and the near front foot is the pale cream one. Facing toward or away from the camera, the folded ear is still on HER left. Make the visible marks large enough to read, even in shadow; only the one left front foot is pale.")
TEXT_AREA = "TEXT AREA: leave one calm, low-detail area (sky, wall, dark mass, still water or ground) where a caption box or speech bubble can sit without covering a face or the key action; choose the area that suits this composition."
SAFE = "Crop safety: keep every figure and everything the reader must see inside the full width and the middle 70 percent of the height (the top and bottom 15 percent are cropped away)."

WORLD = None
def sheets():
    """The episode's own sheets.md files first (so they win a tie), then the shared one."""
    out = {}
    files = [d / 'sheets.md' for d in (WORLD.dirs[1:] if WORLD else [])] + [R / 'story/world/sheets.md']
    for sid, b in [x for f in files if f.exists() for x in S.parse_blocks(f)]:
        if sid.split(' ', 1)[1] in out: continue
        n = sid.split(' ', 1)[1]; out[n] = {'file': b['file'][0], 'covers': [c.strip() for c in b['covers'][0].split(',')], 'status': b['status'][0], 'note': (b.get('note') or [''])[0]}
    return out

def plates():
    out = {}
    for p in [d / 'plates.md' for d in (WORLD.dirs[1:] if WORLD else [])] + [R / 'story/world/plates.md']:
        if p.exists():
            for sid, b in S.parse_blocks(p): out.setdefault(b['station'][0], {'file': b['file'][0], 'status': b['status'][0], 'name': sid.split(' ', 1)[1]})
    return out

def pick_attachments(world, shot, d, allow_pending):
    sh = sheets(); need, errs = [], []
    dogs = [e['id'] for e in d['ents'] if e['kind'].startswith('dog') and S.is_sakshi(world, e['id'])]
    covered = {c for s in sh.values() for c in s['covers']}
    plain = lambda e: world.cast.get(e['id'], {}).get('nosheet') == 'yes' or shot.pos[e['id']].get('nosheet') == 'yes'
    chars = [e['cover'] if e['cover'] in covered else e['id'] for e in d['ents'] if (e['kind'].startswith('person') or e['kind'].startswith('dog')) and e['id'] not in dogs and not plain(e)]
    if 'sakshi' in dogs and 'pups' in chars: chars.remove('pups')
    props = [e['id'] for e in d['ents'] if e['kind'] == 'prop' and (e['id'] == 'clay_cart' or world.props.get(e['id'], {}).get('sheet') == 'yes')]
    place = d['station']['place']
    placekey = 'place:' + place + ('@sealed' if shot.fix.get('wallhole') == 'sealed' and f'place:{place}@sealed' in covered else '')
    wants = dogs + ([] if world.places.get(place, {}).get('nosheet') == 'yes' else [placekey]) + chars + props
    chosen = []
    for w in wants:
        if any(w in sh[c]['covers'] for c in chosen): continue
        cand = [n for n, s in sh.items() if w in s['covers']]
        if not cand: errs.append(f'no sheet covers "{w}"'); continue
        # prefer a sheet that covers the most still-unmet wants
        cand.sort(key=lambda n: -sum(1 for x in wants if x in sh[n]['covers']))
        chosen.append(cand[0])
    if shot.raw.get('match'): chosen.append('@match')
    chosen.append('style-s1')
    pl = plates().get(shot.station)
    if pl and pl['status'] == 'approved' and len(chosen) < 4: chosen.insert(len(chosen) - 1, '@plate')
    for c in chosen:
        if c in ('@plate', '@match'): continue
        if c in sh and sh[c]['status'] != 'approved':
            (print if allow_pending else errs.append)(f'WARNING: sheet {c} is {sh[c]["status"]}') if allow_pending else errs.append(f'sheet {c} is {sh[c]["status"]}, not approved')
    if len(chosen) > 4: errs.append(f'needs {len(chosen)} attachments ({", ".join(chosen)}); ChatGPT takes 4. Make a composite sheet covering more of these, or reduce who is in frame')
    return chosen, sh, errs

def words(s): return s.replace('-', ' ')

def cap(s): return s[:1].upper() + s[1:]

def aname(world, n): return world.anchors[n]['name'] or n.replace('_in', '').replace('_', ' ')

def ref_role(c, sh, world):
    if c == 'style-s1': return 'STYLE only: copy its light, black masses, grain and brushwork; ignore its content.'
    out = []
    for x in sh[c]['covers']:
        base, _, band = x.partition('@')
        if x.startswith('place:'): out.append('the place (copy its walls, openings, tree and materials; take the viewpoint from the text below, not from the sheet)')
        elif base in world.cast:
            nm = world.cast[base].get('name', base); out.append(nm + (f' at {band} and older' if band and band.isdigit() else ''))
        elif base in world.props: out.append(world.props[base].get('name', base))
    out = list(dict.fromkeys(out))
    return 'look of ' + '; '.join(out) + '. Use only what this scene needs; ignore the sheet\'s layout and background.'

def geography(world, d, fix):
    """The place as this camera sees it, from the plan. Shared with tools/build-sheets.py."""
    L = []; pl = world.places.get(d['station']['place'], {})
    if pl.get('look'): L.append('THE PLACE: ' + cap(pl['look']) + '.')
    walls = S.wall_words(d['station'], pl.get('walls'), fix) if d['anchors'] else []
    if walls: L.append('THE WALLS, from left to right (computed): ' + '; '.join(walls) + '.')
    if any(world.anchors[n]['extent'] for n, _ in d['anchors']):
        a = S.aisle_words(d['station'], pl.get('aisle'), pl.get('aisle_ends'))
        if a: L.append(a)
    if d['anchors']:
        L.append('WHAT STANDS WHERE, from the LEFT edge of the picture to the RIGHT edge (computed from the plan of the place; obey it exactly):')
        for n, w in d['anchors']: L.append(f'- {w}: {S.anchor_look(world.anchors[n], fix)}.')
    inframe = {x for x, _ in d['anchors']}
    for f, fx in world.fixtures.items():
        if f in ('wallhole', 'graveplot', 'trade'): continue   # already said by the anchor's own look
        if set(x.strip() for x in fx.get('anchor', '').split(',')) & inframe: L.append(f'{fx.get("say", f)} is {fix.get(f, fx.get("default", "shut")).upper()}.')
    return L

def build_edit(world, shot):
    return f"""# {shot.id}: ONE small edit (generated; edit story/s1/.../shots.md and rebuild)

Open a new chat, attach the current picture of {shot.id} (app/public/art/{EP}/{shot.id}.webp, or your original PNG) and paste this. One edit only: if the result is not right, do not edit again, tell Claude and it becomes a re-roll.

**Attach:** the current picture of {shot.id}

## Prompt
```text
Edit this image. {shot.raw['edit'][0]} Keep everything else exactly as it is: the composition, every face and pose, the light, the colours, the brushwork and the grain. Add nothing. No text.
```
""", []

EP = 's1e03'
def build(world, shot, allow_pending):
    if shot.status == 'edit' and shot.raw.get('edit'): return build_edit(world, shot)
    d = S.describe(world, shot); st = d['station']; chosen, sh, errs = pick_attachments(world, shot, d, allow_pending)
    L = [f'# {shot.id}: {shot.beat}', '', f'Save as `{EP}-{shot.id}.png`. New ChatGPT chat, outside any Project. Attach the images in this order, then paste the whole block.', '',
         '(Generated from the shot record. DO NOT HAND-EDIT: edit shots.md or the world files and rebuild.)', '',
         '**Attach (in this order):** ' + ', '.join(('plate-' + shot.station) if c == '@plate' else f'your finished {EP}-{shot.raw["match"][0]}.png' if c == '@match' else c for c in chosen), '']
    if shot.page and shot.page.get('text'): L += ['**Planned words (context, not part of the prompt):** ' + ' / '.join(shot.page['text']), '']
    L += ['## Prompt', '```text']
    L.append('Paint ONE picture: a single full-bleed frame of an epic painted graphic novel. No panels, no text.')
    L.append('')
    L.append('Images attached, in this order:')
    for i, c in enumerate(chosen, 1):
        if c == '@plate': L.append(f'Image {i}: plate-{shot.station}: the EMPTY place from exactly this camera; copy its geography exactly.'); continue
        if c == '@match': L.append(f'Image {i}: the earlier picture of this same view: copy its framing, lens, horizon and the shape of the land exactly; change only what the text below changes, and take its people, buildings and light from the text, not from that picture.'); continue
        L.append(f'Image {i}: {c}: ' + ref_role(c, sh, world))
    L.append('')
    L.append('THE MOMENT: ' + shot.beat)
    if shot.blocking: L.append(cap(shot.blocking) + ('' if shot.blocking.endswith('.') else '.'))
    if shot.raw.get('scene_note'): L.append(' '.join(shot.raw['scene_note']))
    L.append(f'The reader must feel: {shot.job}. Show it through posture, hands and where the eyes look, never through a grimace.')
    L.append('')
    sizes = {'ecu': 'extreme close-up', 'cu': 'close-up', 'mcu': 'medium close-up', 'ins': 'insert', 'ms': 'medium shot, full figures readable', 'ws': 'wide shot', 'ews': 'extreme wide shot', 'splash': 'big dramatic wide shot'}
    h = '' if shot.camera else {'low': ', at ground level', 'high': ', from high up'}.get(st['height'], ', at eye level')
    L.append(f'CAMERA: {sizes.get(shot.size, shot.size)}{h}{", " + shot.camera if shot.camera else ""}. The camera is {st["note"]}.')
    lamp = f' The {shot.source}light comes {d["sun"]}.' if d['sun'] else ''
    L.append(f'LIGHT: {shot.light}.{lamp}')
    L.append('')
    tight = shot.size in ('ecu', 'cu', 'ins')
    if not shot.montage:
        if tight: L.append('This is a tight crop: of the place, only what lies next to the subject is seen.')
        L += geography(world, d, d['fix'])
    if shot.raw.get('show'): L.append('MUST BE TRUE: ' + shot.raw['show'][0] + '.')
    L.append('')
    ppl = [e for e in d['ents'] if e['kind'] != 'prop' and not e['kind'] == '']
    if ppl:
        L.append('WHO IS WHERE, from left to right in the picture:')
        for e in ppl:
            c = world.cast.get(e['id'], {})
            part = f'ONLY THE {e["part"].upper().replace("-", " ")} {"ARE" if e["part"].endswith(("s", "feet", "teeth")) else "IS"} SEEN' if e['part'] else ''
            bits = [part, ('seen through the opening' if e['through'] else e['where']), sided(words(e['pose']), e['facing'], errs, e['name'], shot.beat + ' ' + ' '.join(shot.raw.get('show', [])))]
            if e['facing'] and not e['through']: bits.append(('bodies face ' if e['count'] > 1 or c.get('group') else 'body faces ') + e['facing'].replace('camera', 'viewer'))
            if e['eyes']: bits.append('eyes on ' + words(e['eyes']))
            if e['age'] is not None and e['id'] not in ('hari', 'pupil1') : bits.append(f'age {round(e["age"]):g}')
            L.append(f'- {cap(e["name"])}: ' + '; '.join(b for b in bits if b) + f'. LOOK: {e["look"]}.')
    else: L.append('WHO IS WHERE: nobody. No person and no animal anywhere in the picture.')
    pr = [e for e in d['ents'] if e['kind'] == 'prop']
    if pr:
        L.append('OBJECTS:')
        for e in pr:
            who = world.cast.get(e['carried_by'], {}).get('name', e['carried_by'])
            L.append(f'- {cap(e["name"])}: {e["where"]}; {words(e["pose"])}{(" by " + who) if who else ""}. SIZE: {e["look"]}.')
    nm = lambda k: world.cast.get(k, {}).get('name') or world.props.get(k, {}).get('name') or k
    if d['off']: L.append('NOT in the picture: ' + '; '.join(nm(k) for k in d['off']) + '.')
    n = d['counts']; crowd = [e for e in d['ents'] if world.cast.get(e['id'], {}).get('crowd') == 'yes']
    P = lambda k, one, many: f'{k} {one if k == 1 else many}'
    ani = f', {n["animals"]} other animals as listed' if n.get('animals') else ''
    cnt = f'{P(n["people"], "person", "people")}, {(P(n["dogs"], "dog", "dogs") + (" (pups included)" if n["dogs"] > 1 else "")) if n["dogs"] else "no dog"}{ani}'
    parts = [e for e in d['ents'] if e['part'] and e['kind'] != 'prop']
    if shot.raw.get('count'): L.append('COUNT: ' + shot.raw['count'][0])   # said by hand when the picture holds only shadows or signs
    elif parts:
        whole = [e for e in d['ents'] if e['kind'] != 'prop' and not e['part'] and world.cast.get(e['id'], {}).get('crowd') != 'yes']
        seen = [f'{e["name"]}\'s {words(e["part"])}' for e in parts]
        L.append('COUNT: ' + (f'exactly {", ".join(cap(e["name"]) for e in whole)} in full, and ' if whole else 'what is seen is ONLY ') + '; '.join(seen) + '. No other person, face, child or animal, not even small in the background.')
    else: L.append(f'COUNT: {"besides " + ", ".join(nm(c["id"]) for c in crowd) + ", " if crowd else ""}exactly {cnt}. No other person, child or animal, not even small in the background.')
    L.append('')
    dogs = [e for e in d['ents'] if e['kind'].startswith('dog')]
    sk = next((e for e in dogs if S.is_sakshi(world, e['id'])), None)
    if sk and sk['part'] == 'shadow':
        L.append(f'{cap(sk["name"])} is seen ONLY as a shadow: no dog\'s body, fur or colour anywhere; the shadow\'s head shows one ear standing and one ear folded over.')
    elif sk:
        L.append(blk('sakshi-core.txt'))
        if world.cast.get(sk['id'], {}).get('this_ep'): L.append('In this picture: ' + world.cast[sk['id']]['this_ep'])
        L.append(side_rule(world, sk, 'she', 'her'))
    gd = next((e for e in dogs if world.cast.get(e['id'], {}).get('marks') == 'sakshi' and e is not sk), None)
    if gd: L.append(side_rule(world, gd, 'he', 'his'))
    L += ['', blk('core-look.txt'), blk('manner-s1.txt'), blk('clothes.txt'), blk('canvas.txt'), TEXT_AREA, '']
    red = [x for x in L[L.index('```text'):] if re.search(r'\bred\b', re.sub(r'\b(?:no|never|not)\s+red\b', '', x))]   # 'no red cloth' does not put red in the picture
    if EP == 's1e03': L.append('RED: ' + ('the ONLY red in the whole picture is the lac or the lac-red brick named above; every cloth, cord, flame and roof is free of red (flames are amber gold).' if red else 'there is NO red anywhere in this picture; every cloth is undyed cream, grey or earth-brown; flames are amber gold.'))
    elif shot.raw.get('red'): L.append('RED: ' + shot.raw['red'][0])
    elif EPB and (EPB / 'red.txt').exists(): L.append('RED: ' + blk('red.txt'))
    L += ['', blk('donot.txt'), '```']
    return '\n'.join(L) + '\n', errs

SIDED = re.compile(r'\b(her|his|its) (left|right) (\w+)', re.I)
def sided(text, facing, errs, who, point=''):
    """'mud on her RIGHT shoulder' -> where that side falls in this picture, from the computed facing. A body turned frame-RIGHT (in
    profile or three-quarter) shows its RIGHT side and hides its LEFT; frame-LEFT the reverse; straight toward or away shows both.
    A hidden side is an error when the beat or the MUST BE TRUE line names that body part (the point would be hidden)."""
    f = facing.lower()
    def one(m):
        side = m.group(2).upper(); said = f'{m.group(1)} {side} {m.group(3)}'
        if not f: return said
        seen = {'RIGHT'} if 'frame-right' in f else {'LEFT'} if 'frame-left' in f else {'LEFT', 'RIGHT'}
        if side not in seen:
            if re.search(r'\b' + m.group(3) + r'\b', point, re.I): errs.append(f'{who}: "{said}" is on the far side, hidden from this camera (body faces {facing}); turn the body or drop it')
            return f'{said} (on the far side, hidden from us)'
        if 'toward' in f: where = 'on the ' + ('LEFT' if side == 'RIGHT' else 'RIGHT') + ' side of the picture'
        elif 'away' in f: where = f'on the {side} side of the picture'
        else: where = 'on the side turned to us'
        return f'{said} ({where})'
    return SIDED.sub(one, text)

def side_rule(world, e, he, his):
    """Only the half of the rule that applies to this picture, so the model gets one instruction and not two."""
    f = e['facing']; nm = cap(e['name'])
    near = f'the ear nearest to us is {his} upright RIGHT ear and the front foot nearest to us is plain BROWN; the folded LEFT ear and the pale LEFT foot are on the far side, hidden or barely seen'
    far = f'the ear nearest to us is {his} folded LEFT ear, hanging like a flap, and the front foot nearest to us is the PALE cream one; the upright RIGHT ear stands behind it'
    if e.get('part') == 'head':
        sd = 'on the RIGHT side of the picture' if 'toward' in f.lower() else 'on the LEFT side of the picture' if 'away' in f.lower() else 'on the near side' if f.startswith('frame-LEFT') else 'on the far side'
        return f'MARKS IN THIS PICTURE: only {his} head is seen: the folded LEFT ear is {sd}, the other ear stands upright. No feet, tail or body.'
    if e.get('head'):
        h = e['head'].upper(); feet = f'the pale LEFT front foot is on the near side' if f.startswith('frame-LEFT') else f'the pale LEFT front foot is on the far side, hardly seen' if f.startswith('frame-RIGHT') else f'the pale LEFT front foot is on the LEFT side of the picture' if f.upper().startswith('AWAY') else 'the pale LEFT front foot is on the RIGHT side of the picture'
        ears = 'we see the face, so the folded LEFT ear is on the RIGHT side of the picture and the upright RIGHT ear on the left' if 'TOWARD' in h else 'the head is in profile to the right: the near ear is the upright RIGHT one' if h.startswith('FRAME-RIGHT') else 'the head is in profile to the left: the near ear is the folded LEFT one' if h.startswith('FRAME-LEFT') else 'the head is seen from behind: folded LEFT ear on the LEFT side of the picture, upright RIGHT ear on the right'
        return f'MARKS IN THIS PICTURE: {nm}: the BODY faces {f.replace("camera", "viewer")} and {feet}. Only the HEAD is turned back: {ears}. The tail and hindquarters are toward us.' if 'away' in f.lower() else f'MARKS IN THIS PICTURE: {nm}: the BODY faces {f.replace("camera", "viewer")} and {feet}. Only the HEAD is turned: {ears}.'
    if e.get('through'): return f'MARKS IN THIS PICTURE: only {his} head is seen, through the opening, facing us: the folded LEFT ear is on the RIGHT side of the picture, the upright RIGHT ear on the left. {cap(his)} feet, tail and body are not seen.'
    if f.startswith('frame-RIGHT'): return f'MARKS IN THIS PICTURE: {nm} faces frame-RIGHT, so we see {his} RIGHT side: {near}.'
    if f.startswith('frame-LEFT'): return f'MARKS IN THIS PICTURE: {nm} faces frame-LEFT, so we see {his} LEFT side: {far}.'
    if f.upper().startswith('AWAY'): return f'MARKS IN THIS PICTURE: {nm} is seen from behind: the folded LEFT ear and the pale LEFT front foot are on the LEFT side of the picture, the upright RIGHT ear on the right.'
    if f.upper().startswith('TOWARD'): return f'MARKS IN THIS PICTURE: {nm} faces us: {his} folded LEFT ear and pale LEFT front foot appear on the RIGHT side of the picture, {his} upright RIGHT ear on the left.'
    return SIDE.format(facing='')

def main():
    a = sys.argv[1:]; allow = '--allow-pending' in a; a = [x for x in a if not x.startswith('--')]
    ep = a[0] if a else 's1e03'; only = set(a[1:])
    global EPB, WORLD, EP
    EP = ep; todo = []
    EPB = R / 'style/prompt-pack' / f'ep{ep.split("e")[-1]}' / 'blocks'
    sp, pp = C.paths(ep); w = C.world(ep); WORLD = w; shots = S.load_episode(w, sp, pp)
    rc = 0
    import json
    ej = sp.parent / 'episode.json'
    strict = ej.exists() and json.loads(ej.read_text(encoding='utf-8')).get('strict_framing')
    if S.check(w, shots) or (strict and S.framing(w, shots)): print('records do not check: run tools/shotcheck.py'); sys.exit(1)
    out = R / 'style/prompt-pack' / f'ep{ep.split("e")[-1]}' / 'gen'; out.mkdir(parents=True, exist_ok=True)
    for s in shots:
        if only and s.id not in only: continue
        f = out / f'{ep}-{s.id}.md'
        if s.status in ('keep', 'live'):
            if f.exists(): f.unlink()   # a picture that stays needs no prompt
            if only: print(f'{s.id}: status {s.status}, nothing to build (to make it again, set status: reroll in shots.md first)')
            continue
        text, errs = build(w, s, allow)
        if errs: rc = 1; print(f'{s.id}: NOT BUILT: ' + '; '.join(errs)); continue
        f.write_text(text, encoding='utf-8'); print(f'{s.id}: built'); todo.append(s)
    sys.exit(rc)
main() if __name__ == '__main__' else None
