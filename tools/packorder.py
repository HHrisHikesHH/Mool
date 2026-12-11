"""Dependency order for image prompt packs (shared by build scripts and tools/ingest-pack.py).

Rule (user, 2026-12-11): make reference images first, most-referenced first; leaves (images nobody attaches) last.
The user renames ONLY reference images (because later prompts attach them by name). Leaves keep ChatGPT's names;
tools/ingest-pack.py renames them from the generation time, in manifest order.
"""
import json


def plan(items, existing=()):
    """items: list of (id, refs, title). existing: ids already made (count as tier 0, not to generate).
    Returns ordered list of dicts: id, title, refs, tier, dependents, role ('ref' | 'leaf')."""
    ids = {i for i, _, _ in items} | set(existing)
    for i, refs, _ in items:
        for r in refs:
            if r not in ids:
                raise SystemExit(f'{i}: unknown reference {r}')
    refs_of = {i: list(refs) for i, refs, _ in items}
    dependents = {i: 0 for i in ids}
    for i, refs, _ in items:
        for r in refs:
            dependents[r] += 1
    tier = {e: 0 for e in existing}

    def t(i, seen=()):
        if i in tier:
            return tier[i]
        if i in seen:
            raise SystemExit(f'reference cycle at {i}')
        tier[i] = 1 + max((t(r, seen + (i,)) for r in refs_of[i]), default=-1) if refs_of[i] else 1
        return tier[i]

    for i in refs_of:
        t(i)
    pos = {i: n for n, (i, _, _) in enumerate(items)}
    out = [dict(id=i, title=title, refs=refs_of[i], tier=tier[i], dependents=dependents[i],
                role='ref' if dependents[i] else 'leaf') for i, _, title in items]
    # refs first (by tier, then most-referenced, then authoring order); leaves last (by tier, then authoring order)
    out.sort(key=lambda d: (d['role'] == 'leaf', d['tier'], -d['dependents'], pos[d['id']]))
    return out


def write_manifest(path, dest, order, existing=()):
    path.write_text(json.dumps({'dest': dest, 'existing': list(existing), 'order': order}, indent=1, ensure_ascii=False) + '\n')


def readme_table(order, existing=()):
    rows = ['| # | Prompt file | What | Attach | Name it? |', '|---|---|---|---|---|']
    for n, d in enumerate(order, 1):
        att = ', '.join(d['refs']) or 'nothing'
        name = f"**rename to `{d['id']}.png`** (used by {d['dependents']})" if d['role'] == 'ref' else 'no, keep ChatGPT name'
        rows.append(f"| {n} | [`{d['id']}.md`]({d['id']}.md) | {d['title']} | {att} | {name} |")
    nref = sum(d['role'] == 'ref' for d in order)
    head = (f"**Order is by dependency:** rows 1-{nref} are reference images (other prompts attach them), most-used first; "
            f"rows {nref + 1}-{len(order)} are leaves. Rename only the reference images, exactly as shown; leave the rest with ChatGPT's names."
            + (f" Already made: {', '.join(f'`{e}`' for e in existing)}." if existing else '') + '\n\n')
    return head + '\n'.join(rows) + '\n'
