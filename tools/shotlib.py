"""Shared library for the MOOL panel pipeline: parser, geometry, state engine, checks.
Pure standard library. Read story/PIPELINE.md first."""
import hashlib, json, math, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MOVE_VERBS = {'walks', 'runs', 'steps', 'emerges', 'turns', 'crouches', 'lies', 'rises', 'stands', 'sits', 'kneels', 'leaves', 'enters', 'trots', 'crawls', 'swims', 'drags'}
PROP_VERBS = {'throws', 'drops', 'lifts', 'carries', 'sets', 'plants', 'hands', 'picks', 'lands', 'places', 'pulls', 'tips', 'pours'}
FIX_VERBS = {'opens': 'open', 'shuts': 'shut', 'seals': 'sealed', 'digs': 'present'}
HANDED = re.compile(r'\b(?:frame[- ](?:left|right)|(?:on|at|to|from|in) (?:the )?(?:far |lower |upper |near )?(?:left|right)\b(?! (?:ear|hand|foot|paw|side of (?:his|her)|front))|(?:left|right) (?:edge|half|third|foreground|of (?:the )?frame))', re.I)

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

def parse_wall(s):
    """'wall: u0,v0,u1,v1 | what it is | fixture=state: what it is in that state' -> (four numbers, words, {'fixture=state': words})."""
    a, what, *alts = [x.strip() for x in s.split('|')]
    return [float(x) for x in a.split(',')], what, {k.strip(): v.strip() for k, _, v in (x.partition(':') for x in alts)}

# ---------- world ----------
class World:
    def __init__(self, root=ROOT / 'story' / 'world', extra=()):
        """extra: further world directories (an episode's own world, listed in its episode.json "world"); loaded after
        the shared one, so an entry with the same name replaces the shared entry for that episode only."""
        self.anchors, self.stations, self.cast, self.props, self.fixtures, self.places = {}, {}, {}, {}, {}, {}
        self.dirs = [Path(root)] + [Path(d) for d in extra]
        files = [f for d in self.dirs for f in sorted(d.glob('*.md'))]
        for f in files:
            if f.name in ('sheets.md', 'plates.md'): continue
            for bid, b in parse_blocks(f):
                typ, _, name = bid.partition(' ')
                one = lambda k, d='': (b.get(k) or [d])[0]
                if typ == 'place': self.places[name] = {'era': one('era'), 'look': one('look'), 'note': one('note'), 'nosheet': one('nosheet'), 'walls': [parse_wall(x) for x in b.get('wall', [])], 'aisle': [float(x) for x in one('aisle').split('|')[0].split(',')] if one('aisle') else None, 'aisle_ends': [x.strip() for x in one('aisle').split('|')[1:]]}
                elif typ == 'anchor': self.anchors[name] = {'look': one('look'), 'name': one('name'), 'show_if': one('show_if'), 'alts': {k[5:]: v[0] for k, v in b.items() if k.startswith('look@')}, 'hide': one('hide_geo'), 'extent': [float(x) for x in one('extent').split(',')] if one('extent') else None, 'r': float(one('occlude_r', 0)), 'place': one('place'), 'u': float(one('u', 0)), 'v': float(one('v', 0)), 'note': one('note')}
                elif typ == 'station':
                    self.stations[name] = {'place': one('place'), 'u': float(one('u')), 'v': float(one('v')), 'face': float(one('face')),
                                           'fov': float(one('fov', 42)), 'sees': one('sees', 'lane'), 'overhead': one('overhead') == 'yes', 'height': one('height', 'eye'), 'note': one('note'), 'shows': one('shows')}
                elif typ == 'cast':
                    self.cast[name] = {k: v[0] for k, v in b.items()}
                elif typ == 'prop': self.props[name] = {k: v[0] for k, v in b.items()}
                elif typ == 'fixture': self.fixtures[name] = {k: v[0] for k, v in b.items()}
        self.finish()
    def finish(self):
        self.occluders = [(n, a['u'], a['v'], a['r'], a['place']) for n, a in self.anchors.items() if a.get('r')]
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
    if st.get('overhead'): return 5.0, p[0] - st['u']   # straight down, north at the top of the frame
    th = math.radians(st['face'])
    fwd = (math.cos(th), math.sin(th)); right = (math.sin(th), -math.cos(th))
    d = (p[0] - st['u'], p[1] - st['v'])
    depth = d[0] * fwd[0] + d[1] * fwd[1]; lat = d[0] * right[0] + d[1] * right[1]
    return depth, lat

def occluded(world, st, p):
    same = lambda pl: pl == st['place'] or {pl, st['place']} <= {'lane', 'courtyard'}
    for (n, ou, ov, r, pl) in getattr(world, 'occluders', []):
        if not same(pl): continue   # a tree in another place never hides anything here
        if math.hypot(p[0]-ou, p[1]-ov) <= r: continue   # the thing itself
        dx, dy = p[0]-st['u'], p[1]-st['v']; L2 = dx*dx + dy*dy
        if L2 == 0: continue
        t = ((ou-st['u'])*dx + (ov-st['v'])*dy) / L2
        if not 0 < t < 1: continue
        cx, cy = st['u'] + t*dx, st['v'] + t*dy
        if math.hypot(cx-ou, cy-ov) < r: return True
    return False

def visible(st, p, on_wall=False, world=None):
    if st.get('overhead'): return abs(p[0] - st['u']) <= st['fov'] and abs(p[1] - st['v']) <= st['fov'] * 0.72   # fov = half-width in paces
    if world is not None and occluded(world, st, p): return False
    side_ok = on_wall or st['sees'] == 'both' or (st['sees'] == 'court') == (p[1] > 0.05)
    depth, lat = project(st, p)
    if depth < 0.3: return False
    return side_ok and abs(math.degrees(math.atan2(lat, depth))) <= st['fov']

def xnorm(st, p):
    if st.get('overhead'): return (p[0] - st['u']) / st['fov']
    depth, lat = project(st, p)
    if depth <= 0.01: return None
    return lat / (depth * math.tan(math.radians(st['fov'])))

def where_words(st, p):
    x = xnorm(st, p); depth, _ = project(st, p)
    if x is None: return 'behind the camera'
    h = 'at the far LEFT edge' if x < -0.6 else 'left of centre' if x < -0.2 else 'near the centre' if x <= 0.2 else 'right of centre' if x <= 0.6 else 'at the far RIGHT edge'
    h += f' (about {round((max(-1, min(1, x)) + 1) * 50)}% across)'
    if st.get('overhead'):
        y = (p[1] - st['v']) / (st['fov'] * 0.72)
        return h + ', ' + ('at the TOP of the picture' if y > 0.5 else 'upper half' if y > 0.15 else 'middle height' if y >= -0.15 else 'lower half' if y >= -0.5 else 'at the BOTTOM of the picture')
    d = 'foreground' if depth < 3 else 'midground' if depth < 8 else 'background'
    return f'{h}, {d}'

def wall_words(st, walls, fix=None):
    """Which wall of an enclosed place fills which part of the picture, and which way it runs. Computed by looking along every column of the frame."""
    if st.get('overhead') or not walls: return []
    th = math.radians(st['face']); fw = (math.cos(th), math.sin(th)); rt = (math.sin(th), -math.cos(th)); t = math.tan(math.radians(st['fov'])); seen = []
    for c in range(101):
        k = (c / 50 - 1) * t; dx, dy = fw[0] + rt[0] * k, fw[1] + rt[1] * k; hit = None
        for i, ((u0, v0, u1, v1), _, _) in enumerate(walls):
            ex, ey = u1 - u0, v1 - v0; den = dx * ey - dy * ex
            if abs(den) < 1e-9: continue
            s = ((u0 - st['u']) * ey - (v0 - st['v']) * ex) / den; q = ((u0 - st['u']) * dy - (v0 - st['v']) * dx) / den
            if s > 0.3 and -1e-6 <= q <= 1 + 1e-6 and (hit is None or s < hit[1]): hit = (i, s)
        if hit is None: continue
        if seen and seen[-1][0] == hit[0]: seen[-1][2] = c; seen[-1][4] = hit[1]
        else: seen.append([hit[0], c, c, hit[1], hit[1]])
    look = lambda w: next((v for k, v in w[2].items() if (fix or {}).get(k.partition('=')[0]) == k.partition('=')[2]), w[1])
    out = []
    for i, a, b, da, db in seen:
        if b - a < 4: continue
        run = ', running away from us toward the right' if db > 1.6 * da else ', coming toward us as it goes right' if da > 1.6 * db else ''
        out.append(f'from {"the LEFT edge" if a == 0 else f"about {a}%"} to {"the RIGHT edge" if b == 100 else f"about {b}%"}: {look(walls[i])}{run}')
    return out

def aisle_words(st, aisle, ends):
    if not aisle or st.get('overhead'): return ''
    a, b = (aisle[0], aisle[1]), (aisle[2], aisle[3]); da, db = project(st, a)[0], project(st, b)[0]; xa, xb = xnorm(st, a), xnorm(st, b); pct = lambda x: round((max(-1, min(1, x)) + 1) * 50)
    side = lambda x: 'near the centre' if abs(x) <= 0.2 else 'on the LEFT' if x < 0 else 'on the RIGHT'
    if da < 0.5 and db < 0.5: return ''
    if da < 0.5 or db < 0.5: x, e = (xb, ends[1]) if da < 0.5 else (xa, ends[0]); return f'The bare aisle starts beside us and runs straight away from us to {e} (about {pct(x)}% across, {side(x)}).'
    if abs(xa - xb) < 0.25 or max(da, db) > 2.5 * min(da, db):
        (n, xn), (f, xf) = ((ends[1], xb), (ends[0], xa)) if da > db else ((ends[0], xa), (ends[1], xb))
        return f'The bare aisle runs in DEPTH, from {n} close to us (about {pct(xn)}% across) to {f} far away (about {pct(xf)}% across); the rows of mats lie to the left and right of it.'
    (x0, e0, d0), (x1, e1, d1) = sorted([(xa, ends[0], da), (xb, ends[1], db)]); far = lambda d, o: ', farther from us' if d > 1.25 * o else ', nearer to us' if o > 1.25 * d else ''
    return f'The bare aisle CROSSES the picture sideways, from {e0} (about {pct(x0)}% across{far(d0, d1)}) to {e1} (about {pct(x1)}% across{far(d1, d0)}); the rows of mats lie on both sides of it, one side beyond it and one side nearer to us.'

def spread_words(st, p, extent):
    """A thing that covers ground (rows of mats) is placed by its whole width, not by its centre. Returns (middle of what is seen, words)."""
    u0, u1, v0, v1 = extent; xs = []
    for i in range(17):
        for j in range(17):
            q = (u0 + (u1 - u0) * i / 16, v0 + (v1 - v0) * j / 16)
            if project(st, q)[0] > 0.5 and visible(st, q): xs.append(xnorm(st, q))
    if not xs: return xnorm(st, p), where_words(st, p)
    a, b = max(-1, min(xs)), min(1, max(xs)); pct = lambda x: round((x + 1) * 50)
    if b - a < 0.4: return xnorm(st, p), where_words(st, p)
    return (a + b) / 2, f'spread across the ground from about {pct(a)}% to about {pct(b)}% across' + ('' if st.get('overhead') else ', ' + where_words(st, p).rsplit(', ', 1)[1])

def facing_words(st, p, tgt):
    """frame direction an entity at p faces when it looks at point tgt"""
    if tgt is None: return ''
    if st.get('overhead'):
        dx, dy = tgt[0] - p[0], tgt[1] - p[1]
        return ('the TOP of the picture' if dy > 0 else 'the BOTTOM of the picture') if abs(dy) >= abs(dx) else ('frame-RIGHT' if dx > 0 else 'frame-LEFT')
    th = math.radians(st['face']); right = (math.sin(th), -math.cos(th)); fwd = (math.cos(th), math.sin(th))
    d = (tgt[0] - p[0], tgt[1] - p[1])
    lat = d[0] * right[0] + d[1] * right[1]; dep = d[0] * fwd[0] + d[1] * fwd[1]
    side = 'frame-RIGHT' if lat > 0 else 'frame-LEFT'
    if abs(lat) < abs(dep) * 0.35: return 'AWAY from the camera' if dep > 0 else 'TOWARD the camera'
    if abs(lat) < abs(dep) * 1.1: return side + (' and away from the camera (three-quarter back view)' if dep > 0 else ' and toward the camera (three-quarter front view)')
    return side

def is_sakshi(world, e):
    """True for any dog of Sakshi's line (cast 'line: sakshi' or the id 'sakshi'): gets the Sakshi sheet, marks and side rule."""
    c = world.cast.get(e, {})
    return e == 'sakshi' or c.get('line') == 'sakshi'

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
        s.pos = {} if new_scene else {k: {a: z for a, z in v.items() if a != 'part'} for k, v in prev.pos.items()}   # part= (only hands, feet...) holds for its own panel only
        s.fix = {k: v for k, v in (prev.fix.items() if prev else []) if not new_scene or world.fixtures.get(k, {}).get('persist') == 'yes'}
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
        s.new_scene = new_scene; s.montage = one('montage') == 'yes'; s.blur = one('backdrop') == 'blur'; s.blocking = ' '.join(b.get('blocking', [])); s.camera = one('camera'); s.status = one('status', 'reroll'); s.source = one('source', prev.source if prev and not new_scene else 'sun')
        s.prev = prev; prev = s; shots.append(s)
    return shots

def entity_xy(world, shot, e):
    p = shot.pos.get(e, {}).get('pos')
    return resolve_pos(world, p) if p else None

def visible_entities(world, shot, ignore_off=False):
    st = world.stations.get(shot.station)
    if not st: return []
    out = []
    for e in sorted(shot.present):
        xy = entity_xy(world, shot, e)
        thr = world.anchors.get(shot.pos.get(e, {}).get('through', ''))   # seen through an opening (the dog's head in the hole)
        if xy and (ignore_off or e not in shot.off) and (shot.montage or (thr and visible(st, (thr['u'], thr['v']), on_wall=True)) or visible(st, xy, world=world)): out.append(e)
    return out

def count_figures(world, shot, vis):
    n = {'people': 0, 'dogs': 0, 'animals': 0}
    for e in vis:
        c = world.cast.get(e)
        if not c or c.get('crowd') == 'yes': continue
        k = int(c.get('count', 1)); kind = c.get('kind', '')
        n['dogs' if kind.startswith('dog') else 'animals' if kind.startswith('animal') else 'people'] += k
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
        for f in ('blocking', 'camera'):
            m = HANDED.search(' '.join(s.raw.get(f, [])))
            if m and not s.montage: E(s, 'E_HANDED', f'{f} says "{m.group(0)}": left and right are computed from the plan, never typed; give the position instead')
        # unknown entities, anchors
        for e, d in s.pos.items():
            if e not in world.ents(): E(s, 'E_ENTITY', f'"{e}" is not in cast.md or props.md')
            if 'pos' not in d or resolve_pos(world, d['pos']) is None: E(s, 'E_ANCHOR', f'{e}: pos "{d.get("pos")}" does not resolve'); continue
            f = d.get('face')
            if f and f not in ('camera', 'away', 'up') and f not in world.ents() and resolve_pos(world, f) is None: E(s, 'E_ANCHOR', f'{e}: face "{f}" does not resolve')
        # presence must be positioned
        for e in s.present:
            if e not in s.pos or 'pos' not in s.pos[e]: E(s, 'E_NOPOS', f'{e} is present but has no position')
        p = None if s.new_scene or s.montage or (s.prev and s.prev.montage) else s.prev
        vis = visible_entities(world, s)
        # hidden but not declared
        for e in sorted(s.present):
            xy = entity_xy(world, s, e)
            if xy and e not in vis and e not in s.off: E(s, 'E_HIDDEN', f'{e} is present at {s.pos[e]["pos"]} but station {s.station} cannot see it; say off.{e}: <where and why> or change the station')
        seen = set(visible_entities(world, s, ignore_off=True)) if s.off and not s.montage and not s.blur else set()
        for e, why in s.off.items():
            # a close shot crops what the station could see, so there only 'behind the camera' can be proved wrong; 'hidden: ...' names something the plan does not model (a crowd, a gate leaf)
            if e in seen and not why.startswith('hidden:') and (s.size not in ('ecu', 'cu', 'mcu', 'ins') or 'behind the camera' in why):
                E(s, 'E_OFF_VISIBLE', f'{e} is declared off-frame ({why}) but station {s.station} sees it {where_words(st, entity_xy(world, s, e))}; move it, make it part of the picture, or say off.{e}: hidden: <by what>')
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
                if dist > 0.6 and world.cast.get(e, {}).get('crowd') != 'yes' and not (prop_ok if is_prop else agent_ok) and not carried:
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
        # a held thing is in the holder's hand
        for e, d in s.pos.items():
            c = d.get('carried_by')
            if c and e in s.present and c in s.present and not s.montage:
                a, b = entity_xy(world, s, e), entity_xy(world, s, c)
                if a and b and math.hypot(a[0] - b[0], a[1] - b[1]) > 0.9: E(s, 'E_HELD', f'{c} holds {e} but stands {math.hypot(a[0]-b[0], a[1]-b[1]):.1f} paces from it')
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

def pct(st, xy):
    x = xnorm(st, xy); return None if x is None else round((max(-1, min(1, x)) + 1) * 50)

def framing(world, shots):
    """Picture-level checks that need the computed layout. Run when the episode's episode.json sets "strict_framing": true.
    E_STACK: two figures closer across the picture than their two half-widths (at least 3% of the width): the nearer hides the
    farther, or the two merge. Allow with
    'overlap: a b <why>' when one is meant to touch or hold the other. E_EDGE: a figure (not a crowd) beyond 6% from an edge is
    cut by the frame; allow with 'edge: a <why>'. E_FOCUS: a close shot whose 'focus:' entity is not in the middle half."""
    errs = []
    E = lambda s, code, msg: errs.append(f'{s.id}: {code}: {msg}')
    for s in shots:
        st = world.stations.get(s.station)
        if not st or s.montage: continue
        vis = visible_entities(world, s)
        fig = [e for e in vis if world.cast.get(e, {}).get('kind', '').split('-')[0] in ('person', 'dog', 'animal', 'figures') and world.cast[e].get('crowd') != 'yes']
        ok = [set(v.split()[:2]) for v in s.raw.get('overlap', [])]
        edge = {v.split()[0] for v in s.raw.get('edge', [])}
        P = {e: (pct(st, entity_xy(world, s, e)), project(st, entity_xy(world, s, e))[0]) for e in fig}
        for i, a in enumerate(fig):
            for b in fig[i + 1:]:
                if {a, b} in ok or s.pos[a].get('carried_by') == b or s.pos[b].get('carried_by') == a: continue
                if P[a][0] is None or P[b][0] is None: continue
                near, far = (a, b) if P[a][1] < P[b][1] else (b, a)
                if s.pos[a].get('part') or s.pos[b].get('part'): continue   # only hands, feet or a shadow: meant to meet
                tan = math.tan(math.radians(st['fov'])) if not st.get('overhead') else None
                half = lambda e: 0.2 if world.cast[e].get('kind', '').startswith('dog') else 0.3   # half a body, in paces
                w = lambda e: min(5, half(e) * 50 / (P[e][1] * tan)) if tan else 0   # ... in percent of the width, at most 5
                if abs(P[a][0] - P[b][0]) < max(3, w(near) + w(far)):
                    E(s, 'E_STACK', f'{near} ({P[near][0]}%, {P[near][1]:.1f} paces) and {far} ({P[far][0]}%, {P[far][1]:.1f} paces) stand in one column: the nearer hides the farther. Move one, or say "overlap: {a} {b} <why>"')
        for e in fig:
            if P[e][0] is not None and (P[e][0] < 6 or P[e][0] > 94) and e not in edge: E(s, 'E_EDGE', f'{e} is at {P[e][0]}%, cut by the edge of the picture; bring it in or say "edge: {e} <why>"')
        for en in describe(world, s)['ents']:   # a pose that names the camera side must agree with the computed facing
            pose = en['pose'].lower(); fc = en['facing'].lower()
            back = re.search(r'backs?-to-(?:the-)?(?:camera|us|viewer)|seen-from-behind', pose); front = re.search(r'(?:toward|facing)-(?:the-)?(?:camera|us|viewer)', pose)
            if fc and ((back and 'toward' in fc) or (front and 'away' in fc)): E(s, 'E_POSE_FACING', f'{en["id"]}: pose "{en["pose"]}" but the body faces {en["facing"]}; give the pose for this camera')
        for e in vis:
            pt = s.pos[e].get('part', '')
            if pt and pt != 'shadow' and s.size in ('ms', 'ws', 'ews', 'splash'): E(s, 'E_PART', f'{e} is only "{pt}" in a {s.size} shot; a part is for close shots (ins, ecu, cu, mcu)')
        if s.focus and s.size in ('ecu', 'cu', 'mcu', 'ins') and s.focus in s.pos and s.focus in vis:
            f = pct(st, entity_xy(world, s, s.focus))
            if f is not None and not 25 <= f <= 75: E(s, 'E_FOCUS', f'{s.focus}, the subject of this close shot, is at {f}%; centre it')
    return errs

# ---------- description (shared by the prompt generator, the QA maker and the storyboard) ----------
SUN = {'east': (1, 0), 'west': (-1, 0), 'north': (0, 1), 'south': (0, -1)}

def sun_words(st, sun):
    if sun not in SUN: return ''
    th = math.radians(st['face']); right = (math.sin(th), -math.cos(th)); fwd = (math.cos(th), math.sin(th))
    v = SUN[sun]; lat = v[0]*right[0] + v[1]*right[1]; dep = v[0]*fwd[0] + v[1]*fwd[1]
    if abs(lat) < abs(dep) * 0.5: return 'from BEHIND the camera (the subjects are front-lit)' if dep < 0 else 'from IN FRONT of the camera (the subjects are backlit)'
    return 'from frame-RIGHT' if lat > 0 else 'from frame-LEFT'

def aged(c, prefix, age):
    """'look@30: ...' replaces 'look: ...' from age 30 on. Returns (threshold or None, text)."""
    best = None
    for k in c:
        m = re.match(prefix + r'@(\d+)$', k)
        if m and age is not None and age >= int(m.group(1)) and (best is None or int(m.group(1)) > best): best = int(m.group(1))
    return best, c.get(f'{prefix}@{best}' if best is not None else prefix, '')

def unhyph(s): return s.replace('-', ' ')

def where_label(world, n):
    a = world.anchors[n]; return a['name'] or n.replace('_in', ' (seen from inside)').replace('_', ' ')

def anchor_look(a, fix):
    for cond, txt in a['alts'].items():
        f, _, v = cond.partition('=')
        if fix.get(f) == v: return txt
    return a['look'] or a['note']

def describe(world, shot):
    st = world.stations[shot.station]; d = {'station': st}
    anchors = []
    for n, a in world.anchors.items():
        if a.get('hide') == 'yes': continue
        if a['show_if'] and shot.fix.get(a['show_if'].partition('=')[0]) != a['show_if'].partition('=')[2]: continue
        if a['place'] != st['place']: continue   # the inside and the outside of the gate wall have their own anchors (gate / gate_in)
        p = (a['u'], a['v'])
        if st.get('shows') and n not in [x.strip() for x in st['shows'].split(',')]: continue   # walls hide every other anchor from this station
        if visible(st, p, on_wall=True) and n not in ('lane_mouth',):
            x, words = spread_words(st, p, a['extent']) if a['extent'] else (xnorm(st, p), where_words(st, p))
            anchors.append((x, n, words))
    if shot.montage or getattr(shot, 'blur', False): anchors = []   # nothing of the place can be read
    d['anchors'] = [(n, w) for x, n, w in sorted(anchors)]
    vis = visible_entities(world, shot); d['vis'] = vis
    ents = []
    for e in vis:
        xy = entity_xy(world, shot, e); pd = shot.pos[e]; c = world.cast.get(e, {}); pr = world.props.get(e, {})
        tgt = resolve_pos(world, pd.get('face', '')) if pd.get('face') not in (None, 'camera', 'away', 'up') else None
        if tgt is None and pd.get('face') in world.ents(): tgt = entity_xy(world, shot, pd['face'])
        age = None
        if 'born' in c and not c.get('group'): age = shot.year - float(c['born'])
        band, look = aged(c, 'look', age)
        if pd.get('state') and pr.get('size@' + pd['state']): look = pr['size@' + pd['state']]   # a prop in another state (an emptied pot)
        ents.append({'name': c.get('name') or pr.get('name') or e, 'cover': f'{e}@{band}' if band is not None else e, 'id': e, 'x': xnorm(st, xy) or 0, 'where': where_words(st, xy), 'pose': pd.get('pose', ''), 'face': pd.get('face', ''),
                     'facing': facing_words(st, xy, tgt) if tgt else ('toward the camera' if pd.get('face') == 'camera' else 'away from the camera' if pd.get('face') == 'away' else ''),
                     'eyes': pd.get('eyes', ''), 'through': pd.get('through', ''), 'head': facing_words(st, xy, resolve_pos(world, pd['head'])) if pd.get('head') and xy else '', 'age': age, 'look': look or pr.get('size', ''), 'kind': c.get('kind', 'prop' if e in world.props else ''), 'xy': xy,
                     'carried_by': pd.get('carried_by', ''), 'count': int(c.get('count', 1)), 'part': pd.get('part', '')})
    d['ents'] = sorted(ents, key=lambda z: z['x'])
    d['off'] = {e: shot.off[e] for e in shot.off}
    d['counts'] = count_figures(world, shot, vis)
    d['sun'] = sun_words(st, shot.sun)
    d['fix'] = dict(shot.fix)
    return d
