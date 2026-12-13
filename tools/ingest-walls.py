#!/usr/bin/env python3
"""Season walls: app/public/art/app/walls-inbox/*  ->  app/public/art/app/wall-s2|s3|s4.webp (2000px wide, q80).
Names containing s2/s3/s4 map directly; otherwise files are matched to remaining slots in file-time order."""
import re, sys
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / 'app/public/art/app'; INBOX = APP / 'walls-inbox'
files = sorted([f for f in INBOX.glob('*') if f.suffix.lower() in {'.png', '.jpg', '.jpeg', '.webp'}], key=lambda f: f.stat().st_mtime)
slots = ['s2', 's3', 's4']; out = {}
for f in list(files):
    m = re.search(r'wall-(s[234])', f.name)
    if m: out[m.group(1)] = f; files.remove(f)
free = [s for s in slots if s not in out]
if len(files) > len(free): sys.exit(f'{len(files)} unnamed files but only {len(free)} free slots; delete retries')
out.update(dict(zip(free, files)))
for s, f in out.items():
    im = Image.open(f).convert('RGB'); im = im.resize((2000, int(im.height * 2000 / im.width)), Image.LANCZOS)
    im.save(APP / f'wall-{s}.webp', 'WEBP', quality=80); print(f.name, '->', f'wall-{s}.webp'); f.unlink()
