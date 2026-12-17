#!/usr/bin/env python3
"""Lint image prompts: a prompt that puts Sakshi in the scene must attach ref-sakshi and carry her description (and the reverse).
Run: python3 tools/check-prompt-refs.py [folder ...]   (default: every pack under style/prompt-pack/ep*)"""
import re, sys
from pathlib import Path
root = Path(__file__).resolve().parent.parent
dirs = [Path(a) for a in sys.argv[1:]] or sorted((root / 'style/prompt-pack').glob('ep*'))
bad = 0
for d in dirs:
    for f in sorted(d.glob('*.md')):
        t = f.read_text()
        if 'Attach:**' not in t or f.name.startswith('ref-sakshi'): continue
        att = re.search(r'\*\*Attach:\*\*(.*)', t).group(1)
        has_ref = 'ref-sakshi' in att
        has_desc = 'Sakshi: an ordinary Indian village dog' in t or 'In this picture Sakshi' in t or 'THE LAST DOG (NOT Sakshi)' in t
        if has_ref != has_desc:
            bad += 1; print(f'{f.relative_to(root)}: ref-sakshi attached={has_ref}, Sakshi description={has_desc}')
# --- strict Ep 3 checks (dog words, place words, character sheets, camera station)
ep3 = root / 'style/prompt-pack/ep03'
if ep3 in dirs or any('ep03' in str(d) for d in dirs):
    PEOPLE = [(r'\bHARI\b|HARI at|HARI\'s', 'ref-hari'), (r'\bBHIMA\b|\bRADHA\b', 'ref-bhima'), (r'VASUDATTA|PUPIL|ELDER', 'ref-teacher'), (r'HAIR-BLANKET', 'ref-wanderer')]
    for f in sorted(ep3.glob('s1e03-p*.md')):
        t = f.read_text(); att = re.search(r'\*\*Attach:\*\*(.*)', t).group(1)
        nd = re.search(r'\*\*Not attached[^\n]*', t); nd = nd.group(0) if nd else ''
        body = t.split('## Prompt', 1)[1]
        cs = ' '.join(re.findall(r'^(?:Camera|Scene): .*$', body, re.M)).lower()
        if re.search(r'\b(dog|sakshi|pups?)\b', cs) and 'ref-sakshi' not in att: bad += 1; print(f'{f.name}: dog in scene but ref-sakshi not attached')
        if re.search(r'\b(neem|lane|courtyard|hole)\b', cs) and 'ref-square' not in att:
            if 'ref-town2' not in att: bad += 1; print(f'{f.name}: lane/courtyard words but ref-town2 not attached')
            # p04 is an extreme close-up of an eye at the hole: there is no camera station to give it
            if 'CAMERA STATION' not in body and f.name != 's1e03-p04.md': bad += 1; print(f'{f.name}: no CAMERA STATION line')
        who = body.split('Who is in it', 1)[1].split('\n', 1)[0] if 'Who is in it' in body else ''
        for rx, ref in PEOPLE:
            if re.search(rx, who) and ref not in att and ref not in nd: bad += 1; print(f'{f.name}: character needs {ref}, neither attached nor listed as dropped')
        # standing rules (2026-12-15): text area, panel job, side rule for every dog
        for tag in ('TEXT AREA:', 'PANEL JOB:'):
            if tag not in body: bad += 1; print(f'{f.name}: missing {tag}')
        if 'Sakshi: an ordinary Indian village dog' in body and 'SIDE RULE for Sakshi' not in body: bad += 1; print(f'{f.name}: dog prompt without SIDE RULE')
        if 'CAMERA STATION' in body and 'THE HOLE, outside and inside' not in body and 'ref-square' not in att: bad += 1; print(f'{f.name}: lane prompt without the HOLE description')
    for f in sorted(ep3.glob('s1e03-p*.md')):
        m = re.match(r's1e03-p(\d+)\.md', f.name); n = int(m.group(1)) if m else 0
        t = f.read_text(); body = t.split('## Prompt', 1)[1] if '## Prompt' in t else ''
        att = re.search(r'\*\*Attach:\*\*(.*)', t).group(1) if 'Attach:**' in t else ''
        if n in (51, 52, 54, 56, 59):
            if 'THE LAST DOG (NOT Sakshi)' not in body: bad += 1; print(f'{f.name}: last-dog panel without THE LAST DOG block')
            if 'SIDE RULE for the last dog' not in body: bad += 1; print(f'{f.name}: last-dog panel without the last-dog SIDE RULE')
            if "Sakshi's line continues" in body or 'FEMALE' in body or 'Sakshi: an ordinary' in body: bad += 1; print(f'{f.name}: last-dog panel still carries the Sakshi block')
            if 'a DIFFERENT dog' not in body: bad += 1; print(f'{f.name}: last-dog panel without the different-dog Image 1 line')
        if n in (53, 55, 58) and ('ref-sakshi' in att or 'Sakshi:' in body or 'THE LAST DOG' in body): bad += 1; print(f'{f.name}: no-dog panel mentions or attaches Sakshi')
    p04 = ep3 / 's1e03-p04.md'
    if not p04.exists() or 'NOT an ear-to-the-wall picture' not in p04.read_text() or 'THE HOLE, outside and inside' not in p04.read_text():
        bad += 1; print('s1e03-p04.md: missing, or without the peeping correction / HOLE description')
print('OK: Sakshi refs consistent' if not bad else f'{bad} problem(s)')
sys.exit(1 if bad else 0)
