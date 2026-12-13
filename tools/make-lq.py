#!/usr/bin/env python3
"""Tiny blurred previews: app/public/art/<ep>/lq/<id>.webp (96px wide, ~1 KB). Usage: python3 tools/make-lq.py [ep ...]"""
import sys
from pathlib import Path
from PIL import Image
art = Path(__file__).resolve().parent.parent / 'app' / 'public' / 'art'
for d in [art / e for e in sys.argv[1:]] or sorted(p for p in art.glob('s[0-9]e[0-9]*') if p.is_dir()):
    (d / 'lq').mkdir(exist_ok=True); n = 0
    for f in d.glob('p*.webp'):
        im = Image.open(f).convert('RGB'); im.thumbnail((96, 96)); im.save(d / 'lq' / f.name, 'WEBP', quality=40, method=6); n += 1
    print(d.name, n)
