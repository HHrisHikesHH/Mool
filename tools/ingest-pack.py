#!/usr/bin/env python3
"""Ingest generated images for any prompt pack that has a manifest.json (built by tools/packorder.py).

Usage:
  python3 tools/ingest-pack.py --pack style/prompt-pack/looks-v4 [--from FOLDER] [--dry-run] [--force]

FOLDER defaults to <dest>/inbox (the repo upload folder). It can also be a folder staged from the user's Mac
(e.g. /mnt/user-data/uploads/looks-v4). Files are COPIED from an outside folder and MOVED from the inbox.

1. A file already named like a manifest id (e.g. sakshi-s1-turn.png) goes to <dest>/<id>.<ext>. The user names
   reference images this way, because later prompts attach them.
2. Every other file keeps ChatGPT's name; they are sorted by generation time (C2PA data in the PNG, else the time in
   the file name) and matched, in manifest order, to the ids that still have no image.
3. Refuses if there are more unnamed files than missing ids (a rejected retry was left in), so nothing is mislabelled.
   An id that already has an image in <dest> is skipped unless --force.
"""
import json, re, shutil, sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXTS = {'.png', '.webp', '.jpg', '.jpeg'}
MON = {m: i for i, m in enumerate(['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'], 1)}


def c2pa_time(path):
    """Creation time from the C2PA manifest ChatGPT embeds in PNGs (UTC, to the nanosecond). None if absent."""
    try:
        d = path.read_bytes()
    except OSError:
        return None
    m = re.search(rb'(20\d\d-\d\d-\d\dT\d\d:\d\d:\d\d\.\d+)Z', d)
    if m:
        t = m.group(1).decode()
        return datetime.fromisoformat(t[:26])
    return None


def stamp(name: str):
    """Timestamp from names like 'ChatGPT Image Dec 10, 2026, 06_30_12 PM.png' or 'ChatGPT_Image_Dec_10_2026_06_30_12_PM.png'."""
    s = re.sub(r'[_,\s]+', ' ', Path(name).stem)
    m = re.search(r'([A-Za-z]{3})[a-z]* (\d{1,2}) (\d{4}) (\d{1,2}) (\d{2}) (\d{2})\s*([AaPp][Mm])?', s)
    if m:
        h = int(m.group(4)) % 12 + (12 if (m.group(7) or '').lower() == 'pm' else 0) if m.group(7) else int(m.group(4))
        try:
            return datetime(int(m.group(3)), MON[m.group(1).lower()], int(m.group(2)), h, int(m.group(5)), int(m.group(6)))
        except (KeyError, ValueError):
            pass
    m = re.search(r'(\d{4})-(\d{2})-(\d{2})[ T_-](\d{2})[-_:.](\d{2})[-_:.](\d{2})', s)
    if m:
        return datetime(*map(int, m.groups()))
    return None



def arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def main():
    pack = arg('--pack')
    if not pack:
        print(__doc__); return 2
    man = json.loads((ROOT / pack / 'manifest.json').read_text())
    dest = ROOT / man['dest']
    src = Path(arg('--from', dest / 'inbox'))
    dry, force = '--dry-run' in sys.argv, '--force' in sys.argv
    inside = src.resolve() == (dest / 'inbox').resolve()
    order = [d['id'] for d in man['order']]
    have = {p.stem for p in dest.glob('*') if p.suffix.lower() in EXTS}
    files = sorted(f for f in src.glob('*') if f.suffix.lower() in EXTS) if src.exists() else []
    if not files:
        print('Nothing in', src); return 0
    plan, unnamed = [], []
    for f in files:
        (plan.append((f, f.stem)) if f.stem in order else unnamed.append(f))
    named = {s for _, s in plan}
    if unnamed:
        ts = {f: (c2pa_time(f) if f.suffix.lower() == '.png' else None) or stamp(f.name) for f in unnamed}
        unnamed.sort(key=lambda f: (ts[f] or datetime.max, f.name))
        slots = [i for i in order if i not in named and (force or i not in have)]
        if len(unnamed) > len(slots):
            print(f'ERROR: {len(unnamed)} unnamed files but only {len(slots)} ids without an image: {slots}')
            print('Delete rejected retries (one file per step), or name the file after its id.'); return 1
        plan += list(zip(unnamed, slots))
    done = 0
    for f, i in sorted(plan, key=lambda p: order.index(p[1])):
        target = dest / (i + f.suffix.lower())
        if target.exists() and not force and not (f.stem == i and f.parent.resolve() == dest.resolve()):
            print(f'skip {i}: {target.relative_to(ROOT)} exists (use --force to replace)'); continue
        print(f'{f.name}  ->  {target.relative_to(ROOT)}')
        if not dry:
            dest.mkdir(parents=True, exist_ok=True)
            (shutil.move if inside else shutil.copy2)(str(f), str(target))
        done += 1
    left = [i for i in order if i not in have and i not in {p[1] for p in plan}]
    print(f"{'Would ingest' if dry else 'Ingested'} {done} file(s). Still missing: {left or 'none'}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
