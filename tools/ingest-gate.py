#!/usr/bin/env python3
"""Gate for tools/ingest-art.py. Usage: ingest-gate.py <ep e.g. s1e03> <panel e.g. p09> <png file> [--replace "reason"] [--strict]
A panel that has a shot record may be ingested only if: its QA file says 'verdict: pass', has no open or failed line, and records this exact file's sha1.
It also logs the version in story/s1/epNN/versions.md, sets the record's status to live, and refuses to replace a live image unless --replace "reason" is given.
Panels without a record (episodes not yet converted) pass with a warning, or fail with --strict."""
import hashlib, re, sys, datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import shotlib as S, shotcheck as C

def mark_live(sp, pid):
    """The record says so itself, so no list can go on asking for a finished picture. The used-up edit text goes with it (git keeps it)."""
    t = sp.read_text(encoding='utf-8'); m = re.search(r'## %s\n.*?(?=\n## |\Z)' % re.escape(pid), t, re.S); b = re.sub(r'^edit: .*\n?', '', m.group(0), flags=re.M)
    b = re.sub(r'^status: .*$', 'status: live', b, flags=re.M) if re.search(r'^status:', b, re.M) else b.replace('\n', '\nstatus: live\n', 1)
    sp.write_text(t[:m.start()] + b + t[m.end():], encoding='utf-8')

def main():
    a = sys.argv[1:]; replace = None
    if '--replace' in a: i = a.index('--replace'); replace = a[i+1]; del a[i:i+2]
    strict = '--strict' in a; a = [x for x in a if x != '--strict']
    ep, pid, f = a[0], a[1], Path(a[2]); sp, pp = C.paths(ep)
    if not sp.exists():
        print(f'gate: {ep} has no shots.md (legacy episode): not gated'); return 0
    w = C.world(ep); shots = {s.id: s for s in S.load_episode(w, sp, pp)}
    sha = hashlib.sha1(f.read_bytes()).hexdigest()
    if pid not in shots:
        print(f'gate: {pid} has no shot record yet: {"REFUSED (--strict)" if strict else "passing with a warning; write the record, run shotcheck and QA"}'); return 1 if strict else 0
    qa = sp.parent / 'qa' / f'{pid}.md'
    if not qa.exists(): print(f'gate REFUSED: no QA file {qa.relative_to(S.ROOT)} (run tools/qa-make.py)'); return 1
    t = qa.read_text(encoding='utf-8')
    open_lines = [l for l in t.splitlines() if l.startswith('- [ ]') or l.startswith('- [!]')]
    if 'verdict: pass' not in t: print('gate REFUSED: QA verdict is not "pass"'); return 1
    if open_lines: print(f'gate REFUSED: {len(open_lines)} QA line(s) open or failed, first: {open_lines[0][:90]}'); return 1
    m = re.search(r'^image_sha1:\s*(\w+)', t, re.M)
    if not m or m.group(1) != sha: print(f'gate REFUSED: QA was done on a different image (QA sha1 {m.group(1) if m else "none"}, this file {sha[:10]}...)'); return 1
    vf = sp.parent / 'versions.md'
    rows = vf.read_text(encoding='utf-8').splitlines() if vf.exists() else ['# Image versions (append-only). status: live | superseded', '', '| panel | version | sha1 | date | status | note |', '|---|---|---|---|---|---|']
    live = [i for i, r in enumerate(rows) if r.startswith(f'| {pid} |') and '| live |' in r]
    if live and not replace: print(f'gate REFUSED: {pid} already has a live approved image; re-run with --replace "reason" to supersede it'); return 1
    n = 1 + sum(1 for r in rows if r.startswith(f'| {pid} |'))
    for i in live: rows[i] = rows[i].replace('| live |', '| superseded |')
    rows.append(f'| {pid} | v{n} | {sha} | {datetime.date.today()} | live | {replace or "first approved image"} |')
    vf.write_text('\n'.join(rows) + '\n', encoding='utf-8')
    mark_live(sp, pid); print(f'gate OK: {pid} v{n} logged'); return 0
sys.exit(main())
