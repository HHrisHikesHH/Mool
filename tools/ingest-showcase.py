#!/usr/bin/env python3
"""DEPRECATED 2026-12-11: use tools/ingest-pack.py --pack style/prompt-pack/looks-v4 (dependency-ordered manifest).

Rename ChatGPT downloads in app/public/art/showcase/inbox/ to the showcase names, in generation order.

Usage:  python3 tools/ingest-showcase.py [--dry-run] [--start N]
Order of names = ORDER below (same as style/prompt-pack/looks-v4/README.md).
Files are sorted by the creation time in ChatGPT's embedded C2PA data (fallback: the timestamp in the file name) (fallback: file name), then matched to ORDER from step --start (default: the first
name that does not exist yet). Refuses when there are more files than free slots (a retry the user did not delete), so nothing is mislabelled.
Moves files to app/public/art/showcase/<name>.<ext>. """
import re, sys, shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEST = ROOT / 'app/public/art/showcase'
INBOX = DEST / 'inbox'
ORDER = ['sakshi-s1-turn', 's1-hero', 'style-s2', 'sakshi-s2-turn', 's2-hero',
         'style-s3a', 'style-s3b', 'style-s3c', 'sakshi-s3-turn', 's3-hero', 'hero-mahad', 'hero-ambedkar',
         'style-s4', 'sakshi-s4-turn', 's4-hero']  # looks v4: style/prompt-pack/looks-v4/README.md (style-s1 = round-2 city, already in place)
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


def main():
    dry = '--dry-run' in sys.argv
    files = [f for f in INBOX.glob('*') if f.suffix.lower() in EXTS] if INBOX.exists() else []
    if not files:
        print('Nothing in', INBOX); return 0
    ts = {f: (c2pa_time(f) if f.suffix.lower() == '.png' else None) or stamp(f.name) for f in files}
    missing = [f.name for f in files if ts[f] is None]
    if missing:
        print('Could not read a timestamp from:', *missing, '(falling back to file-name order for these)', sep='\n  ')
    files.sort(key=lambda f: (ts[f] or datetime.max, f.name))
    existing = {p.stem for p in DEST.glob('*') if p.suffix.lower() in EXTS}
    start = int(sys.argv[sys.argv.index('--start') + 1]) - 1 if '--start' in sys.argv else next((i for i, n in enumerate(ORDER) if n not in existing), len(ORDER))
    slots = ORDER[start:]
    if len(files) > len(slots):
        print(f'ERROR: {len(files)} files in inbox but only {len(slots)} free slots starting at step {start + 1} ({slots[0] if slots else "none"}).')
        print('Delete the retries you rejected from the inbox (keep one file per step, in order) and run again.'); return 1
    for f, name in zip(files, slots):
        target = DEST / (name + f.suffix.lower())
        print(f'{f.name}  ->  {target.relative_to(ROOT)}')
        if not dry:
            shutil.move(str(f), str(target))
    print(f'{"Would rename" if dry else "Renamed"} {len(files)} file(s). Next free step: {start + len(files) + 1 if start + len(files) < len(ORDER) else "all done"}.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
