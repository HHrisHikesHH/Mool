#!/usr/bin/env python3
"""Build image prompts from the shot records ONLY. Never hand-edit a generated prompt: edit shots.md / the world files and rebuild.
  python3 tools/build-prompt.py s1e03 [p09 ...] [--allow-pending]   -> style/prompt-pack/ep03/gen/s1e03-pNN.md
Fails if a sheet is not approved (unless --allow-pending), if more than 4 attachments are needed, or if the records do not check."""
import sys, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import shotlib as S
import shotcheck as C

R = S.ROOT; B = R / 'style/prompt-pack/blocks'
blk = lambda n: (B / n).read_text(encoding='utf-8').strip()
SIDE = ("SIDE RULE for Sakshi: {facing} " 
        "If she faces frame-RIGHT we see her RIGHT side: the near ear is her upright RIGHT ear and her near front foot is plain brown; her folded LEFT ear and pale LEFT foot are on the far side (hidden or barely seen); never draw a folded ear or a pale foot on the near side. "
        "If she faces frame-LEFT we see her LEFT side: the near ear is the folded flap and the near front foot is the pale cream one. Facing toward or away from the camera, the folded ear is still on HER left. Make the visible marks large enough to read, even in shadow; only the one left front foot is pale.")
TEXT_AREA = "TEXT AREA: leave one calm, low-detail area (sky, wall, dark mass, still water or ground) where a caption box or speech bubble can sit without covering a face or the key action; choose the area that suits this composition."
SAFE = "Crop safety: keep every figure and everything the reader must see inside the full width and the middle 70 percent of the height (the top and bottom 15 percent are cropped away)."

def sheets():
    out = {}
    for sid, b in S.parse_blocks(R / 'story/world/sheets.md'):
        n = sid.split(' ', 1)[1]; out[n] = {'file': b['file'][0], 'covers': [c.strip() for c in b['covers'][0].split(',')], 'status': b['status'][0], 'note': (b.get('note') or [''])[0]}
    return out

def plates():
    out = {}
    p = R / 'story/world/plates.md'
    if p.exists():
        for sid, b in S.parse_blocks(p): out[b['station'][0]] = {'file': b['file'][0], 'status': b['status'][0], 'name': sid.split(' ', 1)[1]}
    return out

def pick_attachments(world, shot, d, allow_pending):
    sh = sheets(); need, errs = [], []
    dogs = [e['id'] for e in d['ents'] if e['kind'].startswith('dog')]
    chars = [e['id'] for e in d['ents'] if e['kind'].startswith('person') or e['kind'].startswith('prop') and False]
    props = [e['id'] for e in d['ents'] if e['kind'] == 'prop' and e['id'] == 'clay_cart']
    wants = (['sakshi'] if 'sakshi' in dogs else []) + ['place:' + d['station']['place']] + chars + props
    chosen = []
    for w in wants:
        if any(w in sh[c]['covers'] for c in chosen): continue
        cand = [n for n, s in sh.items() if w in s['covers']]
        if not cand: errs.append(f'no sheet covers "{w}"'); continue
        # prefer a sheet that covers the most still-unmet wants
        cand.sort(key=lambda n: -sum(1 for x in wants if x in sh[n]['covers']))
        chosen.append(cand[0])
    chosen.append('style-s1')
    pl = plates().get(shot.station)
    if pl and pl['status'] == 'approved' and len(chosen) < 4: chosen.insert(len(chosen) - 1, '@plate')
    for c in chosen:
        if c == '@plate': continue
        if c in sh and sh[c]['status'] != 'approved':
            (print if allow_pending else errs.append)(f'WARNING: sheet {c} is {sh[c]["status"]}') if allow_pending else errs.append(f'sheet {c} is {sh[c]["status"]}, not approved')
    if len(chosen) > 4: errs.append(f'needs {len(chosen)} attachments ({", ".join(chosen)}); ChatGPT takes 4. Make a composite sheet covering more of these, or reduce who is in frame')
    return chosen, sh, errs

def build(world, shot, allow_pending):
    d = S.describe(world, shot); st = d['station']; chosen, sh, errs = pick_attachments(world, shot, d, allow_pending)
    L = []
    L.append(f'# {shot.id}: generated prompt (DO NOT HAND-EDIT: edit story/s1/.../shots.md or story/world/*.md and rebuild)\n')
    L.append('**Attach (in this order):** ' + ', '.join(('plate-' + shot.station) if c == '@plate' else c for c in chosen) + '\n')
    L.append('## Prompt\n```text')
    L.append('Attach these images to the chat, in this order:')
    for i, c in enumerate(chosen, 1):
        if c == '@plate': L.append(f'Image {i}: plate-{shot.station}, the EMPTY location seen from exactly this camera: copy its geography (what is left, right, near and far) exactly; the people and animals are added by the scene below.'); continue
        cv = sh[c]['covers']; L.append(f'Image {i}: {c}, ' + ('style reference: copy its light, black masses, grain and brushwork; ignore its content.' if c == 'style-s1' else 'reference for ' + ', '.join(cv) + ': copy these exactly; ignore its layout and viewpoint.'))
    L += ['', blk('core-look.txt'), '', blk('manner-s1.txt'), '', blk('canvas.txt'), '']
    L.append(f'Camera: {shot.size.upper()} shot, {"at ground level" if st["height"] == "low" else "eye level"}. Light: {shot.light}. The sun is {d["sun"]}.' if d['sun'] else f'Camera: {shot.size.upper()} shot. Light: {shot.light}.')
    L.append(f'CAMERA STATION {shot.station}: {st["note"]}')
    if d['anchors']: L.append('GEOGRAPHY IN FRAME, from the frame\'s LEFT to its RIGHT: ' + '; '.join(f'{n} ({w})' for n, w in d['anchors']) + '. Nothing else of the place is visible; everything not listed is OUT of frame.')
    L.append('FIXED MAP: ' + ' '.join(f'{n}: {a["note"].rstrip(".")}.' for n, a in world.anchors.items() if n in {x for x, _ in d['anchors']} and a['note']))
    gate = d['fix'].get('gate')
    if gate and any(n == 'gate' for n, _ in d['anchors']): L.append(f'The courtyard GATE is {gate.upper()} in this picture.')
    L.append('')
    L.append('WHO IS WHERE (the only living figures in the picture, left to right in the frame; count them):')
    for e in d['ents']:
        if e['kind'] == 'prop': continue
        age = f', reads exactly {e["age"]:g} years old' if e['age'] is not None else ''
        cnt = f' (x{e["count"]})' if e['count'] > 1 else ''
        L.append(f'- {e["id"]}{cnt}: {e["where"]}; {e["pose"].replace("-", " ")}; {("facing " + e["facing"] + ";") if e["facing"] else ""} {("eyes on " + e["eyes"] + ";") if e["eyes"] else ""} {e["look"]}{age}'.replace('  ', ' '))
    pr = [e for e in d['ents'] if e['kind'] == 'prop']
    if pr:
        L.append('PROPS: ' + ' '.join(f'{e["id"]}: {e["where"]}; {e["pose"]}{(" in the hands of " + e["carried_by"]) if e["carried_by"] else ""}. SIZE: {e["look"]}.' for e in pr))
    if d['off']: L.append('NOT IN FRAME (do not draw them): ' + '; '.join(f'{k} ({v})' for k, v in d['off'].items()) + '.')
    n = d['counts']; L.append(f'EXTRAS RULE: exactly {n["people"]} people and {n["dogs"]} dogs in the picture; no other person, child or animal, not even small in the background. Count them before you finish.')
    L.append('')
    L.append(f'EVENT: {shot.beat}')
    for ev in shot.events: L.append(f'(what happens: {ev["agent"]} {ev["verb"]} {ev["object"]})'.replace(' )', ')'))
    L.append(f'PANEL JOB: the reader must feel: {shot.job}. Show it through posture, hands and where the eyes look, never through a grin or frown label.')
    L.append(TEXT_AREA); L.append(SAFE); L.append('')
    L.append('Everyone is plainly clothed: ' + blk('clothes.txt').split(':', 1)[-1].strip() if False else blk('clothes.txt'))
    dogs = [e for e in d['ents'] if e['kind'].startswith('dog')]
    if any(e['id'] == 'sakshi' for e in dogs):
        sk = next(e for e in dogs if e['id'] == 'sakshi')
        L.append(blk('sakshi-core.txt'))
        L.append(SIDE.format(facing=f'In this picture she faces {sk["facing"] or "an unspecified direction (state it before drawing)"}.'))
    if any(e['id'] == 'pups' for e in dogs): L.append('Her litter: exactly FOUR small brown pups of about four weeks; the smallest has its LEFT ear folded; none has her pale paw.')
    L.append(''); L.append(blk('donot.txt')); L.append('```')
    return '\n'.join(L) + '\n', errs

def main():
    a = sys.argv[1:]; allow = '--allow-pending' in a; a = [x for x in a if not x.startswith('--')]
    ep = a[0] if a else 's1e03'; only = set(a[1:])
    sp, pp = C.paths(ep); w = S.World(); shots = S.load_episode(w, sp, pp)
    rc = 0
    if S.check(w, shots): print('records do not check: run tools/shotcheck.py'); sys.exit(1)
    out = R / 'style/prompt-pack' / f'ep{ep.split("e")[-1]}' / 'gen'; out.mkdir(parents=True, exist_ok=True)
    for s in shots:
        if only and s.id not in only: continue
        text, errs = build(w, s, allow)
        if errs: rc = 1; print(f'{s.id}: NOT BUILT: ' + '; '.join(errs)); continue
        (out / f'{ep}-{s.id}.md').write_text(text, encoding='utf-8'); print(f'{s.id}: built')
    sys.exit(rc)
main() if __name__ == '__main__' else None
