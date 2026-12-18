#!/usr/bin/env python3
"""Turn uploaded panels in art-inbox/<ep>/<ep>-pNN.png into app art.
Usage: python3 tools/ingest-art.py [s1e01 s1e02 ...]   (default: every folder in art-inbox)
For each PNG: resize to 1600px on the long side, save app/public/art/<ep>/pNN.webp,
set that page's image to pNN, drop its brief, and add an images.json entry (ai, ready)."""
import json, sys, re
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent.parent
inbox = root / 'art-inbox'
eps = sys.argv[1:] or sorted(p.name for p in inbox.iterdir() if p.is_dir())
for ep in eps:
    season = ep[1]; num = ep.split('e')[-1]
    edir = root / 'story' / f's{season}' / f'ep{num}'
    pj = edir / 'pages.json'; ij = edir / 'images.json'
    pages = json.loads(pj.read_text()); images = json.loads(ij.read_text())
    done = 0
    for f in sorted((inbox / ep).glob(f'{ep}-p*.png')):
        pid = f.stem.split('-', 1)[1]
        page = next((p for p in pages['pages'] if p['id'] == pid), None)
        if not page:
            print('no such page', f.name); continue
        gate = root / 'tools' / 'ingest-gate.py'
        if gate.exists():
            import subprocess
            if subprocess.run([sys.executable, str(gate), ep, pid, str(f)]).returncode:
                print('NOT ingested (gate):', f.name); continue
        out = root / 'app' / 'public' / 'art' / ep; out.mkdir(parents=True, exist_ok=True)
        im = Image.open(f).convert('RGB'); im.thumbnail((1600, 1600))
        im.save(out / f'{pid}.webp', 'WEBP', quality=82, method=6)
        (out / 'lq').mkdir(exist_ok=True); sm = im.copy(); sm.thumbnail((96, 96)); sm.save(out / 'lq' / f'{pid}.webp', 'WEBP', quality=40, method=6)
        page['image'] = pid; page.pop('brief', None)
        images['images'][pid] = {'kind': 'ai', 'status': 'ready', 'alt': page.get('alt', '')}
        done += 1
    pj.write_text(json.dumps(pages, ensure_ascii=False, indent=1) + '\n')
    ij.write_text(json.dumps(images, ensure_ascii=False, indent=1) + '\n')
    print(ep, done, 'panels ingested')
