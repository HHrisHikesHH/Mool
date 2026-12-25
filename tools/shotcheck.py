#!/usr/bin/env python3
"""Check an episode's shot records against the world files (and the captions in pages.json).
  python3 tools/shotcheck.py [s1e03]        check (default s1e03); exit 1 on any error
  python3 tools/shotcheck.py --stamp        write caption_sha into every record (do this after you re-read the captions)
  python3 tools/shotcheck.py --selftest     prove the checker still catches the known Ep 3 errors
Read story/PIPELINE.md."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import shotlib as S

def paths(ep):
    n = ep.split('e')[-1]
    d = S.ROOT / 'story' / f's{ep[1]}' / f'ep{n}'
    return d / 'shots.md', d / 'pages.json'

def world(ep):
    """The shared world plus the episode's own world directories (episode.json "world": [paths from the repo root])."""
    import json
    sp, _ = paths(ep); ej = sp.parent / 'episode.json'
    extra = json.loads(ej.read_text(encoding='utf-8')).get('world', []) if ej.exists() else []
    return S.World(extra=[S.ROOT / d for d in extra])

def stamp(ep):
    sp, pp = paths(ep); w = world(ep); shots = S.load_episode(w, sp, pp)
    text = sp.read_text(encoding='utf-8')
    for s in shots:
        if s.page is None: continue
        sha = S.caption_sha(s.page)
        blk = re.search(r'(## %s\n)(.*?)(?=\n## |\Z)' % re.escape(s.id), text, re.S)
        body = re.sub(r'^caption_sha:.*\n?', '', blk.group(2), flags=re.M).rstrip('\n') + f'\ncaption_sha: {sha}\n'
        text = text[:blk.start(2)] + body + text[blk.end(2):]
    sp.write_text(text, encoding='utf-8'); print('stamped', len(shots), 'records')

def run(ep):
    sp, pp = paths(ep); w = world(ep); shots = S.load_episode(w, sp, pp)
    errs = S.check(w, shots)
    import json
    ej = sp.parent / 'episode.json'
    if ej.exists() and json.loads(ej.read_text(encoding='utf-8')).get('strict_framing'): errs += S.framing(w, shots)
    for e in errs: print(e)
    print(f'{len(shots)} records, ' + ('OK' if not errs else f'{len(errs)} problem(s)'))
    return 1 if errs else 0

# ---------- selftest: each mutation reproduces a real Ep 3 error and must be caught with the stated code ----------
def selftest(ep='s1e03'):
    import tempfile
    _, pp = paths(ep); w = S.World()
    base = (S.ROOT / 'tools/selftest/ep03-pilot.md').read_text(encoding='utf-8')   # a frozen copy: editing the live records never breaks the test
    w.stations['EAST'] = dict(w.stations['F'], u=14, v=-4, face=180, fov=42)       # a camera from which the neem trunk hides the hole
    def edit(pid, old, new):
        m = re.search(r'## %s\n.*?(?=\n## |\Z)' % pid, base, re.S); blk = m.group(0)
        assert old in blk, f'selftest fixture text not found in {pid}: {old!r}'
        return base[:m.start()] + blk.replace(old, new, 1) + base[m.end():]
    def errors(text):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / 'shots.md'; f.write_text(text, encoding='utf-8')
            return S.check(w, S.load_episode(w, f, pp), strict_captions=False)
    cases = [
      ('valid pilot records pass', base, None),
      ('gate goes open to shut between panels with nobody moving it', edit('p10', 'event: stick1 lands', 'event: stick1 lands\nstate.gate: shut'), 'E_FIXTURE'),
      ('user p09: the stick flies and nobody threw it', edit('p09', 'event: pupil1 throws stick1 to=hari\n', ''), 'E_AIR'),
      ('user p10: the stick is on the ground with no landing', edit('p10', 'event: stick1 lands\n', ''), 'E_LAND'),
      ('user p10: the stick stands upright after being thrown', edit('p10', 'pos=hole+-0.5,-1.2 pose=lying', 'pos=hole+-0.5,-1.2 pose=standing'), 'E_LAND_POSE'),
      ('user p10: the pupil is suddenly far on the other side of Hari with no movement', edit('p10', 'pos=gate+0.8,-0.9', 'pos=hole+3,-0.9'), 'E_MOVE'),
      ('user p11: Sakshi leaves the scene in p10 and is simply there in p11', edit('p10', 'at.sakshi: pose=lying face=pupil1', 'exit: sakshi to=den'), 'E_ARRIVE'),
      ('p05: Hari is at the hole but the camera cannot see him and nothing says so', edit('p05', 'off.hari: outside the wall, behind the camera (his eye is the camera)\n', ''), 'E_HIDDEN'),
      ('scan p03: Hari at the hole shot from a camera where the neem trunk hides the hole', edit('p03', 'station: W', 'station: EAST'), 'E_HIDDEN'),
      ('scan p03/p08: Hari declared 5 years old', edit('p03', 'eyes=hole age=11', 'eyes=hole age=5'), 'E_AGE'),
      ('scan row 46: time runs backwards', edit('p05', 'station: H', 'station: H\nyear: -3'), 'E_TIME'),
      ('scan row 49: a panel with no station', edit('p04', 'station: N\n', ''), 'E_STATION'),
      ('scan row 42: a character runs the wrong way (to the gate but ends farther)', edit('p11', 'pos=gate+0.2,-0.9 pose=backing', 'pos=gate+3,-0.9 pose=backing'), 'E_DIRECTION'),
      ('p05: a character is on the wrong side of the wall (pupils placed in the lane)', edit('p05', 'at.pupils: pos=mats', 'at.pupils: pos=workshop'), 'E_HIDDEN'),
      ('a typed "on the left" in the blocking text can contradict the plan', edit('p10', 'size: ms', 'size: ms\nblocking: the pupil stands on the left'), 'E_HANDED'),
      ('image check p46: a held thing lies paces away from the hand that holds it', edit('p07', 'at.stick1: pos=workshop+0,-0.7 pose=held carried_by=bhima', 'at.stick1: pos=hole+-2,-3 pose=held carried_by=bhima'), 'E_HELD'),
      ('someone the camera plainly sees is written off as out of the frame', edit('p10', 'size: ms', 'size: ms\noff.sakshi: outside the frame'), 'E_OFF_VISIBLE'),
      ('scan rows 18/43: the hole turns into a brick with nobody sealing it', edit('p10', 'size: ms', 'size: ms\nstate.wallhole: sealed'), 'E_FIXTURE'),
    ]
    bad = 0
    for name, text, want in cases:
        try: errs = errors(text)
        except AssertionError as e: print('FIXTURE BROKEN:', name, e); bad += 1; continue
        codes = {re.search(r'(E_[A-Z_]+)', e).group(1) for e in errs}
        ok = (not errs) if want is None else want in codes
        print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else f'   expected {want}, got {sorted(codes) or errs}'))
        bad += (not ok)
    # part= (only hands, feet...) must not carry into the next panel
    w2 = S.World(); txt = edit('p09', 'at.pupil1: ', 'at.pupil1: part=hands ')
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / 'shots.md'; f.write_text(txt, encoding='utf-8'); sh = S.load_episode(w2, f, pp)
    i = next(k for k, x in enumerate(sh) if x.id == 'p09'); nxt = sh[i + 1]
    ok = sh[i].pos['pupil1'].get('part') == 'hands' and not nxt.pos.get('pupil1', {}).get('part')
    print(('PASS ' if ok else 'FAIL ') + 'part= holds for its own panel only'); bad += (not ok)
    print('selftest:', 'all caught' if not bad else f'{bad} NOT caught'); return 1 if bad else 0

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--selftest' in a: sys.exit(selftest())
    ep = next((x for x in a if not x.startswith('-')), 's1e03')
    if '--stamp' in a: stamp(ep); sys.exit(0)
    sys.exit(run(ep))
