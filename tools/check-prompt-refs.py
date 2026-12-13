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
        has_desc = 'Sakshi: an ordinary Indian village dog' in t or 'In this picture Sakshi' in t
        if has_ref != has_desc:
            bad += 1; print(f'{f.relative_to(root)}: ref-sakshi attached={has_ref}, Sakshi description={has_desc}')
print('OK: Sakshi refs consistent' if not bad else f'{bad} problem(s)')
sys.exit(1 if bad else 0)
