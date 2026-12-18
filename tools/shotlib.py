"""Shared library for the MOOL panel pipeline: parser, geometry, state engine, checks.
Pure standard library. Read story/PIPELINE.md first."""
import hashlib, json, math, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MOVE_VERBS = {'walks', 'runs', 'steps', 'emerges', 'turns', 'crouches', 'lies', 'rises', 'stands', 'sits', 'kneels', 'leaves', 'enters', 'trots', 'crawls'}
PROP_VERBS = {'throws', 'drops', 'lifts', 'carries', 'sets', 'plants', 'hands', 'picks', 'lands', 'places', 'pulls'}
FIX_VERBS = {'opens': 'open', 'shuts': 'shut'}

# ---------- parsing ----------
def parse_blocks(path):
    """'## id' blocks of 'key: value' lines. Repeated keys keep order. Returns [(id, {key: [values]})]."""
    out, cur = [], None
    for raw in Path(path).read_text(encoding='utf-8').splitlines():
        line = raw.strip()
        if not line or line.startswith('#') and not line.startswith('## '):
            continue
        if line.startswith('## '):
            cur = (line[3:].strip(), {}); out.append(cur); continue
        if cur is None or ':' not in line:
            continue
        k, v = line.split(':', 1)
        cur[1].setdefault(k.strip(), []).append(v.strip())
    return out

def kv(s):
    """'pos=hole+0,-0.5 pose=lying face=hole' -> dict (a leading bare word is stored as '_')."""
    d = {}
    for i, tok in enumerate(s.split()):
        if '=' in tok:
            a, b = tok.split('=', 1); d[a] = b
        elif i == 0:
            d['_'] = tok
    return d

# ---------- world ----------
class World:
    def __init__(self, root=ROOT / 'story' / 'world'):
        self.anchors, self.stations, self.cast, self.props, self.fixtures, self.places = {}, {}, {}, {}, {}, {}
        for f in sorted(root.glob('*.md')):
            if f.name in ('sheets.md', 'plates.md'): continue
            for bid, b in parse_blocks(f):
                typ, _, name = bid.partition(' ')
                one = lambda k, d='': (b.get(k) or [d])[0]
                if typ == 'place': self.places[name] = {'era': one('era'), 'note': one('note')}
                elif typ == 'anchor': self.anchors[name] = {'hide': one('hide_geo'), 'r': float(one('occlude_r', 0)), 'place': one('place'), 'u': float(one('u', 0)), 'v': float(one('v', 0)), 'note': one('note')}
                elif typ == 'station':
                    self.stations[name] = {'place': one('place'), 'u': float(one('u')), 'v': float(one('v')), 'face': float(one('face')),
                                           'fov': float(one('fov', 42)), 'sees': one('sees', 'lane'), 'height': one('height', 'eye'), 'note': one('note')}
                elif typ == 'cast':
                    self.cast[name] = {k: v[0] for k, v in b.items()}
                elif typ == 'prop': self.props[name] = {k: v[0] for k, v in b.items()}
                elif typ == 'fixture': self.fixtures[name] = {k: v[0] for k, v in b.items()}
        self.finish()
    def finish(self):
        self.occluders = [(n, a['u'], a['v'], a['r']) for n, a in self.anchors.items() if a.get('r')]
        return self
    def ents(self): return set(self.cast) | set(self.props)

def resolve_pos(world, s):
    """'hole' | 'hole+0,-0.5' | '3.7,-0.5' -> (u, v) or None"""
    if not s: return None
    m = re.match(r'^([A-Za-z_][\w]*)(?:\+(-?[\d.]+),(-?[\d.]+))?$', s)
    if m:
        a = world.anchors.get(m.group(1))
        if not a: return None
        return (a['u'] + float(m.group(2) or 0), a['v'] + float(m.group(3) or 0))
    m = re.match(r'^(-?[\d.]+),(-?[\d.]+)$', s)
    return (float(m.group(1)), float(m.group(2))) if m else None

# ---------- geometry (north = the wall side; u east; camera angle 0=east, 90=north) ----------
def project(st, p):
    th = math.radians(st['face'])
    fwd = (math.cos(th), math.sin(th)); right = (math.sin(th), -math.cos(th))
    d = (p[0] - st['u'], p[1] - st['v'])
    depth = d[0] * fwd[0] + d[1] * fwd[1]; lat = d[0] * right[0] + d[1] * right[1]
    return depth, lat

def occluded(world, st, p):
    for (n, ou, ov, r) in getattr(world, 'occluders', []):
        if math.hypot(p[0]-ou, p[1]-ov) <= r: continue   # the thing itself
        dx, dy = p[0]-st['u'], p[1]-st['v']; L2 = dx*dx + dy*dy
        if L2 == 0: continue
        t = ((ou-st['u'])*dx + (ov-st['v'])*dy) / L2
        if not 0 < t < 1: continue
        cx, cy = st['u'] + t*dx, st['v'] + t*dy
        if math.hypot(cx-ou, cy-ov) < r: return True
    return False

def visible(st, p, on_wall=False, world=None):
    if world is not None and occluded(world, st, p): return False
    side_ok = on_wall or st['sees'] == 'both' or (st['sees'] == 'court') == (p[1] > 0.05)
    depth, lat = project(st, p)
    if depth < 0.3: return False
    return side_ok and abs(math.degrees(math.atan2(lat, depth))) <= st['fov']

def xnorm(st, p):
    depth, lat = project(st, p)
    if depth <= 0.01: return None
    return lat / (depth * math.tan(math.radians(st['fov'])))

def where_words(st, p):
    x = xnorm(st, p); depth, _ = project(st, p)
    if x is None: return 'behind the camera'
    h = 'at the far LEFT edge' if x < -0.6 else 'left of centre' if x < -0.2 else 'near the centre' if x <= 0.2 else 'right of centre' if x <= 0.6 else 'at the far RIGHT edge'
    d = 'foreground' if depth < 3 else 'midground' if depth < 8 else 'background'
    return f'{h}, {d}'

def facing_words(st, p, tgt):
    """frame direction an entity at p faces when it looks at point tgt"""
    if tgt is None: return ''
    th = math.radians(st['face']); right = (math.sin(th), -math.cos(th)); fwd = (math.cos(th), math.sin(th))
    d = (tgt[0] - p[0], tgt[1] - p[1])
    lat = d[0] * right[0] + d[1] * right[1]; dep = d[0] * fwd[0] + d[1] * fwd[1]
    if abs(lat) < abs(dep) * 0.5: return 'AWAY from the camera' if dep > 0 else 'TOWARD the camera'
    return 'frame-RIGHT' if lat > 0 else 'frame-LEFT'

# ---------- records and state ----------
def caption_sha(page):
    return hashlib.sha1(json.dumps(page.get('text'), ensure_ascii=False).encode()).hexdigest()[:8]

class Shot:
    pass

def load_episode(world, shots_path, pages_path=None):
    """Return [Shot] with carried-forward state and the list of raw errors found while building."""
    pages = {}
    if pages_path and Path(pages_path).exists():
        pages = {p['id']: p for p in json.loads(Path(pages_path).read_text(encoding='utf-8'))['pages']}
    shots, errors = [], []
    prev = None
    for sid, b in parse_blocks(shots_path):
        s = Shot(); s.id = sid; s.raw = b
        one = lambda k, d='': (b.get(k) or [d])[0]
        s.station = one('station'); s.size = one('size'); s.beat = one('beat'); s.job = one('job'); s.caption_ref = one('caption_ref', sid)
        s.caption_sha = one('caption_sha'); s.plate = one('plate'); s.note = one('note')
        s.year = float(one('year', prev.year if prev else 0))
        s.light = one('light', prev.light if prev else '')
        s.sun = one('sun', prev.sun if prev else '')
        s.focus = one('focus')
        s.page = pages.get(s.caption_ref)
        # carried state
        new_scene = one('scene') == 'new' or prev is None
        s.present = set() if new_scene else set(prev.present)
        s.pos = {} if new_scene else {k: dict(v) for k, v in prev.pos.items()}
        s.fix = {k: v for k, v in (prev.fix.items() if prev and not new_scene else [])}
        for f, fx in world.fixtures.items(): s.fix.setdefault(f, fx.get('default', 'shut'))
        s.enter, s.exit, s.events, s.off = {}, {}, [], {}
        for v in b.get('enter', []):
            name, _, rest = v.partition(' '); s.enter[name] = kv(rest); s.present.add(name)
        for v in b.get('exit', []):
            name, _, rest = v.partition(' '); s.exit[name] = kv(rest); s.present.discard(name)
        for k, vals in b.items():
            if k.startswith('at.'):
                e = k[3:]
                for v in vals:
                    d = kv(v); cur = s.pos.setdefault(e, {})
                    if ('pos' in d or 'pose' in d) and 'carried_by' not in d: cur.pop('carried_by', None)
                    cur.update({a: z for a, z in d.items() if a != '_'})
                s.present.add(e)
            elif k.startswith('state.'):
                s.fix[k[6:]] = vals[0]
            elif k.startswith('off.'):
                s.off[k[4:]] = vals[0]
        for v in b.get('event', []):
            toks = v.split()
            ev = {'agent': toks[0], 'verb': toks[1] if len(toks) > 1 else '', 'object': toks[2] if len(toks) > 2 and '=' not in toks[2] else '', 'kv': kv(' '.join(t for t in toks[2:] if '=' in t))}
            s.events.append(ev)
        s.new_scene = new_scene
        s.prev = prev; prev = s; shots.append(s)
    return shots

def entity_xy(world, shot, e):
    p = shot.pos.get(e, {}).get('pos')
    return resolve_pos(world, p) if p else None

def visible_entities(world, shot):
    st = world.stations.get(shot.station)
    if not st: return []
    out = []
    for e in sorted(shot.present):
        xy = entity_xy(world, shot, e)
        if xy and e not in shot.off and visible(st, xy, world=world): out.append(e)
    return out

def count_figures(world, shot, vis):
    n = {'people': 0, 'dogs': 0}
    for e in vis:
        c = world.cast.get(e)
        if not c: continue
        k = int(c.get('count', 1))
        n['dogs' if c.get('kind', '').startswith('dog') else 'people'] += k
    return n

# ---------- checks ----------
def check(world, shots, strict_captions=True):
    errs = []
    E = lambda s, code, msg: errs.append(f'{s.id}: {code}: {msg}')
    for s in shots:
        st = world.stations.get(s.station)
        if not st: E(s, 'E_STATION', f'unknown or missing station "{s.station}"'); continue
        for need in ('beat', 'job', 'size'):
            if not getattr(s, need): E(s, 'E_FIELD', f'missing field {need}')
        # unknown entities, anchors
        for e, d in s.pos.items():
            if e not in world.ents(): E(s, 'E_ENTITY', f'"{e}" is not in cast.md or props.md')
            if 'pos' not in d or resolve_pos(world, d['pos']) is None: E(s, 'E_ANCHOR', f'{e}: pos "{d.get("pos")}" does not resolve'); continue
            f = d.get('face')
            if f and f not in ('camera', 'away', 'up') and f not in world.ents() and resolve_pos(world, f) is None: E(s, 'E_ANCHOR', f'{e}: face "{f}" does not resolve')
        # presence must be positioned
        for e in s.present:
            if e not in s.pos or 'pos' not in s.pos[e]: E(s, 'E_NOPOS', f'{e} is present but has no position')
        p = None if s.new_scene else s.prev
        vis = visible_entities(world, s)
        # hidden but not declared
        for e in sorted(s.present):
            xy = entity_xy(world, s, e)
            if xy and e not in vis and e not in s.off: E(s, 'E_HIDDEN', f'{e} is present at {s.pos[e]["pos"]} but station {s.station} cannot see it; say off.{e}: <where and why> or change the station')
        for e, why in s.off.items():
            if e in vis: E(s, 'E_OFF_VISIBLE', f'{e} is declared off-frame ({why}) but station {s.station} sees it')
        if p:
            # arrivals and exits
            for e in sorted(s.present - p.present):
                if e not in s.enter: E(s, 'E_ARRIVE', f'{e} appears with no enter: line (from where?)')
            for e in sorted(p.present - s.present):
                if e not in s.exit: E(s, 'E_EXIT', f'{e} vanishes with no exit: line (to where?)')
            # movement needs a cause
            for e in sorted(s.present & p.present):
                a, b = entity_xy(world, p, e), entity_xy(world, s, e)
                if not a or not b: continue
                dist = math.hypot(a[0] - b[0], a[1] - b[1])
                is_prop = e in world.props
                agent_ok = any(ev['agent'] == e and ev['verb'] in MOVE_VERBS | PROP_VERBS for ev in s.events)
                prop_ok = any(ev['object'] == e and ev['verb'] in PROP_VERBS for ev in s.events) or any(ev['agent'] == e and ev['verb'] == 'lands' for ev in s.events)
                carried = s.pos[e].get('carried_by')
                if dist > 0.6 and not (prop_ok if is_prop else agent_ok) and not carried:
                    E(s, 'E_MOVE', f'{e} moved {dist:.1f} paces with no event naming the mover ({"throws/lifts/..." if is_prop else "walks/runs/..."})')
                if is_prop and s.pos[e].get('pose') != p.pos.get(e, {}).get('pose') and not prop_ok:
                    E(s, 'E_PROP_POSE', f'{e} changed pose {p.pos[e].get("pose")} -> {s.pos[e].get("pose")} with no event')
        # airborne props need a thrower
        for e, d in s.pos.items():
            if e in world.props and d.get('pose') == 'air':
                thrown_now = any(ev['object'] == e and ev['verb'] == 'throws' for ev in s.events)
                was_air = bool(p and p.pos.get(e, {}).get('pose') == 'air')
                if not (thrown_now or was_air): E(s, 'E_AIR', f'{e} is in the air with nobody throwing it (add "event: <who> throws {e}")')
            if e in world.props and d.get('pose') == 'standing' and p and p.pos.get(e, {}).get('pose') == 'air' and not any(ev['verb'] == 'plants' for ev in s.events):
                E(s, 'E_LAND_POSE', f'{e} comes down from the air and stands upright with no "plants" event (a thrown stick lies flat)')
            if e in world.props and d.get('pose') == 'lying' and p and p.pos.get(e, {}).get('pose') == 'air' and not any(ev['verb'] == 'lands' and ev['agent'] == e for ev in s.events):
                E(s, 'E_LAND', f'{e} comes down from the air with no "event: {e} lands"')
        # thrower must be present and positioned within reach
        for ev in s.events:
            if ev['verb'] == 'throws' and ev['agent'] not in s.present: E(s, 'E_AGENT', f'{ev["agent"]} throws but is not present')
            if ev['verb'] in FIX_VERBS and ev['object'] in world.fixtures:
                fx = world.fixtures[ev['object']]; a = entity_xy(world, s, ev['agent']) or entity_xy(world, p, ev['agent']) if p else entity_xy(world, s, ev['agent'])
                anc = world.anchors.get(fx.get('anchor', ''))
                if a and anc and math.hypot(a[0] - anc['u'], a[1] - anc['v']) > 2.0: E(s, 'E_REACH', f'{ev["agent"]} {ev["verb"]} {ev["object"]} from {math.hypot(a[0]-anc["u"], a[1]-anc["v"]):.1f} paces away')
            # direction of travel
            to = ev['kv'].get('to')
            if ev['verb'] in MOVE_VERBS and to and p:
                a, b, t = entity_xy(world, p, ev['agent']), entity_xy(world, s, ev['agent']), resolve_pos(world, to)
                if a and b and t and math.hypot(b[0]-t[0], b[1]-t[1]) >= math.hypot(a[0]-t[0], a[1]-t[1]) - 0.2:
                    E(s, 'E_DIRECTION', f'{ev["agent"]} {ev["verb"]} to={to} but ends no closer to it')
        # fixtures
        if p:
            for f in world.fixtures:
                if s.fix.get(f) != p.fix.get(f):
                    ok = any(ev['object'] == f and FIX_VERBS.get(ev['verb']) == s.fix[f] for ev in s.events)
                    if not ok: E(s, 'E_FIXTURE', f'{f} goes {p.fix.get(f)} -> {s.fix.get(f)} with no event ({"opens" if s.fix.get(f)=="open" else "shuts"} {f})')
        # time
        if p and s.year < p.year and s.raw.get('flashback') != ['yes']: E(s, 'E_TIME', f'year {s.year:g} is before the previous panel ({p.year:g}); add "flashback: yes" if intended')
        # age
        for e in s.present:
            c = world.cast.get(e, {})
            if 'born' in c:
                age = s.year - float(c['born'])
                if age < 0: E(s, 'E_AGE', f'{e} is not born yet at year {s.year:g}')
                declared = s.pos.get(e, {}).get('age')
                if declared and abs(float(declared) - age) > 0.5: E(s, 'E_AGE', f'{e} declared age {declared} but year {s.year:g} and born {c["born"]} give {age:g}')
        # caption
        if strict_captions and s.page is not None:
            if not s.caption_sha: E(s, 'E_CAPTION', f'no caption_sha (run: python3 tools/shotcheck.py --stamp)')
            elif s.caption_sha != caption_sha(s.page): E(s, 'E_CAPTION', f'caption of {s.caption_ref} changed since the record was written ({s.caption_sha} -> {caption_sha(s.page)}); re-read beat and update')
        # pups
        for e in s.present:
            c = world.cast.get(e, {})
            if c.get('group') == 'yes' and 'count' in c and s.pos[e].get('count') and s.pos[e]['count'] != c['count']: E(s, 'E_COUNT', f'{e} count {s.pos[e]["count"]} but cast says {c["count"]}')
    return errs

# ---------- description (shared by the prompt generator, the QA maker and the storyboard) ----------
SUN = {'east': (1, 0), 'west': (-1, 0), 'north': (0, 1), 'south': (0, -1)}

def sun_words(st, sun):
    if sun not in SUN: return ''
    th = math.radians(st['face']); right = (math.sin(th), -math.cos(th)); fwd = (math.cos(th), math.sin(th))
    v = SUN[sun]; lat = v[0]*right[0] + v[1]*right[1]; dep = v[0]*fwd[0] + v[1]*fwd[1]
    if abs(lat) < abs(dep) * 0.5: return 'from BEHIND the camera (the subjects are front-lit)' if dep < 0 else 'from IN FRONT of the camera (the subjects are backlit, low against the light)'
    return 'from frame-RIGHT' if lat > 0 else 'from frame-LEFT'

def describe(world, shot):
    st = world.stations[shot.station]; d = {'station': st}
    anchors = []
    for n, a in world.anchors.items():
        if a.get('hide') == 'yes': continue
        if a['place'] != st['place'] and not (a['place'] in ('lane', 'courtyard') and st['place'] in ('lane', 'courtyard') and n in ('gate', 'hole')): continue
        p = (a['u'], a['v'])
        if visible(st, p, on_wall=True) and n not in ('lane_mouth',):
            anchors.append((xnorm(st, p), n, where_words(st, p)))
    d['anchors'] = [(n, w) for x, n, w in sorted(anchors)]
    vis = visible_entities(world, shot); d['vis'] = vis
    ents = []
    for e in vis:
        xy = entity_xy(world, shot, e); pd = shot.pos[e]; c = world.cast.get(e, {}); pr = world.props.get(e, {})
        tgt = resolve_pos(world, pd.get('face', '')) if pd.get('face') not in (None, 'camera', 'away', 'up') else None
        if tgt is None and pd.get('face') in world.ents(): tgt = entity_xy(world, shot, pd['face'])
        age = None
        if 'born' in c and not c.get('group'): age = shot.year - float(c['born'])
        ents.append({'id': e, 'x': xnorm(st, xy) or 0, 'where': where_words(st, xy), 'pose': pd.get('pose', ''), 'face': pd.get('face', ''),
                     'facing': facing_words(st, xy, tgt) if tgt else ('toward the camera' if pd.get('face') == 'camera' else 'away from the camera' if pd.get('face') == 'away' else ''),
                     'eyes': pd.get('eyes', ''), 'age': age, 'look': c.get('look') or pr.get('size', ''), 'kind': c.get('kind', 'prop' if e in world.props else ''), 'xy': xy,
                     'carried_by': pd.get('carried_by', ''), 'count': int(c.get('count', 1))})
    d['ents'] = sorted(ents, key=lambda z: z['x'])
    d['off'] = {e: shot.off[e] for e in shot.off}
    d['counts'] = count_figures(world, shot, vis)
    d['sun'] = sun_words(st, shot.sun)
    d['fix'] = dict(shot.fix)
    return d
