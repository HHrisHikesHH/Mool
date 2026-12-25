#!/usr/bin/env python3
"""Pre-fill the image QA file for each panel from its record AND its neighbours. Never overwrites a file a reviewer has started (use --force).
  python3 tools/qa-make.py [s1e03] [p09 ...]  ->  story/s1/ep03/qa/pNN.md
Reviewer: put previous, this, next picture and the storyboard map side by side. Mark every line [x] pass or [!] fail (note after '--').
Set 'verdict: pass' only when no line is open or failed. tools/ingest-gate.py refuses anything else."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import shotlib as S, shotcheck as C

EP = 's1e03'
def order(d): return [e['id'] for e in d['ents']]

def make(w, s):
    d = S.describe(w, s); st = d['station']; L = []
    A = lambda t: L.append(f'- [ ] {t}')
    L += [f'# QA {s.id} (station {s.station}, {s.size})', '', 'verdict: open', 'reviewer: ', 'image_file: ', 'image_sha1: ', '', '## Geography (this picture against the plan)']
    if s.status in ('keep', 'edit', 'live'): A('This is an EXISTING picture kept from before the plan. It gets no exemption: if a line below fails, set status: reroll in shots.md and rebuild the prompt.')
    A(f'Camera is where the plan puts it: {st["note"]}' + (f'; {s.camera}' if s.camera else ''))
    if s.montage: A('This picture is a montage or a macro without a place: only the blocking text below counts for the layout.')
    pl = w.places.get(st['place'], {})
    for x in (S.wall_words(st, pl.get('walls'), d['fix']) if d['anchors'] else []): A(f'Wall {x}')
    if any(w.anchors[n]['extent'] for n, _ in d['anchors']) and S.aisle_words(st, pl.get('aisle'), pl.get('aisle_ends')): A(S.aisle_words(st, pl['aisle'], pl['aisle_ends']))
    for n, wd in d['anchors']: A(f'{S.where_label(w, n)} is {wd} and looks like this: {S.anchor_look(w.anchors[n], d["fix"])}')
    A('No other wall, opening, tree or building that contradicts this is in frame. Anything unlisted that appears (a second hole, a second gate, a tree on the wrong wall) fails.')
    for n, a in w.anchors.items():
        if n in {x for x, _ in d['anchors']} and a['note'] and a['look']: A(f'{n}: {a["note"].rstrip(".")}')
    if 'gate' in {x for x, _ in d['anchors']}: A(f'The gate is {d["fix"].get("gate","shut").upper()}.')
    for f, fx in w.fixtures.items():
        if f not in ('gate', 'trade') and set(x.strip() for x in fx.get('anchor', '').split(',')) & {x for x, _ in d['anchors']}: A(f'{fx.get("say", f)} is {d["fix"].get(f, fx.get("default","shut")).upper()}.')
    if s.raw.get('show'): A('Visible: ' + s.raw['show'][0])
    L += ['', '## People and animals (count them; left to right)']
    n = d['counts']; crowd = [e['id'] for e in d['ents'] if w.cast.get(e['id'], {}).get('crowd') == 'yes']
    if s.blocking: A(f'Everything in the blocking text is there: {s.blocking}')
    A(f'Exactly {n["people"]} named people, {n["dogs"]} dogs' + (f', {n["animals"]} other animals' if n.get('animals') else '') + (f', plus only the crowd ({", ".join(crowd)})' if crowd else '') + ' are in the picture, no extras.')
    for e in d['ents']:
        if e['kind'] == 'prop': continue
        age = f' Reads {round(e["age"]):g} years old next to the others (height {w.cast[e["id"]].get("height_m","?")} m).' if e['age'] is not None else ''
        A(f'{e["name"]}: {e["where"]}; {S.unhyph(e["pose"])}; faces {e["facing"] or "n/a"}; eyes on {e["eyes"] or "n/a"}.{age}')
    ents = [e['id'] for e in d['ents'] if e['kind'] != 'prop']
    if len(ents) > 1: A('Left-to-right order is exactly: ' + ' < '.join(ents))
    if any(S.is_sakshi(w, e['id']) for e in d['ents']):
        sk = next(e for e in d['ents'] if S.is_sakshi(w, e['id']))
        A(f'Sakshi faces {sk["facing"]}: marks on the NEAR side are correct (frame-RIGHT: near ear upright, near front foot brown; frame-LEFT: near ear folded, near front foot pale). Tail tip kinked.' + (f' Her HEAD is turned and faces {sk["head"]}: judge the ears by the head and the feet by the body.' if sk['head'] else ''))
    if d['off']:
        for k, v in d['off'].items(): A(f'{k} is NOT in the picture ({v}).')
    L += ['', '## Props and fixtures']
    for e in d['ents']:
        if e['kind'] == 'prop': A(f'{e["name"]}: {e["where"]}; {S.unhyph(e["pose"])}{(", held by " + e["carried_by"]) if e["carried_by"] else ""}. Size: {e["look"]}')
    L += ['', '## Story (picture against caption and beat)']
    A(f'Beat is readable at a glance: {s.beat}')
    A(f'Panel job: {s.job}')
    for ev in s.events: A(f'The event is visible: {ev["agent"]} {ev["verb"]} {ev["object"]}. Who did it is clear; where it ends is clear.')
    if s.page and s.page.get('text'): A('Caption does not contradict the picture: ' + ' / '.join(s.page['text']))
    L += ['', '## Neighbours (look at the previous and next pictures)']
    p = None if s.new_scene else s.prev
    if p:
        pd = S.describe(w, p); common = [e for e in order(d) if e in order(pd)]
        A(f'Previous panel {p.id}: same light and time unless the record says otherwise ({p.light}).')
        if p.station == s.station and len(common) > 1:
            A('Same camera as the previous panel: shared figures keep their left-to-right order: ' + ' < '.join(e for e in order(pd) if e in common))
        for e in sorted(s.present & p.present):
            if e in w.cast and w.cast[e].get('kind') != 'dog-group': A(f'{e} looks like the same person/animal as in {p.id} (face, build, cloth, age).')
        if p.fix.get('gate') != s.fix.get('gate'): A(f'Gate changed {p.fix.get("gate")} -> {s.fix.get("gate")}: shown by the event.')
    else: A('First panel of a scene: nothing carried over; establishing details are all in the lines above.')
    L += ['', '## House rules', ]
    rules = ['No text, letters or numbers anywhere in the picture.', 'Red only on lac (pot, ladle, the lump, coated wood) and, from p50, the red brick; flames are amber gold; every cloth undyed cream, grey or earth-brown.', 'No gore, no wound; violence implied only.', 'One calm area exists for a caption or bubble that covers no face or key action.', 'Everything that matters sits inside the middle 70 percent of the height (19.5:9 crop).', 'Style matches the style plate (one hard light, flat black masses, visible brushwork, not photographic).']
    hr = S.ROOT / 'style/prompt-pack' / f'ep{EP.split("e")[-1]}' / 'blocks' / 'house-rules.txt'
    if hr.exists(): rules = [x.strip() for x in hr.read_text(encoding='utf-8').splitlines() if x.strip()]
    for t in rules: A(t)
    return '\n'.join(L) + '\n'

def main():
    a = sys.argv[1:]; force = '--force' in a; a = [x for x in a if not x.startswith('--')]
    ep = a[0] if a else 's1e03'; only = set(a[1:]); sp, pp = C.paths(ep)
    global EP; EP = ep; w = C.world(ep); shots = S.load_episode(w, sp, pp)
    d = sp.parent / 'qa'; d.mkdir(exist_ok=True)
    for s in shots:
        if only and s.id not in only: continue
        f = d / f'{s.id}.md'
        if f.exists() and not force and 'verdict: open' not in f.read_text(): print(s.id, 'reviewed: kept'); continue
        f.write_text(make(w, s), encoding='utf-8'); print(s.id, 'qa written')
main() if __name__ == '__main__' else None
