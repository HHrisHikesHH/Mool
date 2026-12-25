#!/usr/bin/env python3
"""Draw a top-down map of every panel (camera, field of view, who and what stands where) into one HTML page.
  python3 tools/storyboard.py [s1e03]  ->  story/s1/ep03/storyboard.html   (open it in any browser)
If a character stands where the picture should not show them, you see it here before any image is made."""
import html, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import shotlib as S, shotcheck as C

SC = 9; U0, U1, V0, V1 = -20, 18, -12, 16
X = lambda u: (u - U0) * SC; Y = lambda v: (V1 - v) * SC
COL = {'person': '#2a5d9f', 'dog': '#a05a1c', 'prop': '#555'}

def bounds(w, place):
    """Ep 3's lane keeps its fixed frame; any other place is framed around its own anchors and stations."""
    global U0, U1, V0, V1, SC
    if place in ('lane', 'courtyard'): U0, U1, V0, V1, SC = -20, 18, -12, 16, 9; return
    pts = [(a['u'], a['v']) for a in w.anchors.values() if a['place'] == place] + [(x['u'], x['v']) for x in w.stations.values() if x['place'] == place]
    us, vs = [p[0] for p in pts], [p[1] for p in pts]
    U0, U1, V0, V1 = min(us) - 5, max(us) + 5, min(vs) - 5, max(vs) + 5
    SC = max(1.0, min(9, 340 / max(U1 - U0, V1 - V0)))

def svg(w, s):
    st = w.stations[s.station]; bounds(w, st['place']); o = [f'<svg width="{(U1-U0)*SC}" height="{(V1-V0)*SC}" style="background:#f4efe6;border:1px solid #999">']
    if st['place'] in ('lane', 'courtyard'):
        o.append(f'<line x1="0" x2="{(U1-U0)*SC}" y1="{Y(0)}" y2="{Y(0)}" stroke="#222" stroke-width="5"/>')
        gate_open = s.fix.get('gate') == 'open'
        o.append(f'<line x1="{X(-1)}" x2="{X(1)}" y1="{Y(0)}" y2="{Y(0)}" stroke="{"#f4efe6" if gate_open else "#7a4a1a"}" stroke-width="6"/>')
        o.append(f'<text x="{X(0)-10}" y="{Y(0)+14}" font-size="9">gate {"OPEN" if gate_open else "shut"}</text>')
    for n, a in w.anchors.items():
        if n == 'gate' or a['place'] != st['place']: continue
        cx, cy = X(a['u']), Y(a['v'])
        if a['r']: o.append(f'<circle cx="{cx}" cy="{cy}" r="{a["r"]*SC}" fill="#5b8c3a" opacity=".7"/>')
        elif n == 'hole': o.append(f'<circle cx="{cx}" cy="{cy}" r="3" fill="#000"/>')
        else: o.append(f'<circle cx="{cx}" cy="{cy}" r="2" fill="#bbb"/>')
        o.append(f'<text x="{cx+4}" y="{cy-4}" font-size="8" fill="#777">{n}</text>')
    if st.get('overhead'):
        h = st['fov']; o.append(f'<rect x="{X(st["u"]-h)}" y="{Y(st["v"]+h*.72)}" width="{2*h*SC}" height="{2*h*.72*SC}" fill="#e8c14a" opacity=".25"/>')
    th = math.radians(st['face']); f = math.radians(st['fov'])
    R = max(25, (U1 - U0) * 0.6)
    pts = [(st['u'], st['v'])] + [(st['u'] + R*math.cos(th+k*f), st['v'] + R*math.sin(th+k*f)) for k in (-1, 0, 1)]
    if not st.get('overhead'): o.append('<polygon points="' + ' '.join(f'{X(a)},{Y(b)}' for a, b in pts) + '" fill="#e8c14a" opacity=".25"/>')
    o.append(f'<circle cx="{X(st["u"])}" cy="{Y(st["v"])}" r="5" fill="#c00"/><text x="{X(st["u"])+7}" y="{Y(st["v"])+3}" font-size="10" fill="#c00">cam {s.station}</text>')
    vis = set(S.visible_entities(w, s))
    for e in sorted(s.present):
        xy = S.entity_xy(w, s, e)
        if not xy: continue
        kind = 'prop' if e in w.props else ('dog' if w.cast[e]['kind'].startswith('dog') else 'person')
        if not (U0 <= xy[0] <= U1 and V0 <= xy[1] <= V1): continue
        shown = e in vis
        o.append(f'<circle cx="{X(xy[0])}" cy="{Y(xy[1])}" r="5" fill="{COL[kind]}" opacity="{1 if shown else .35}" stroke="{"#000" if shown else "none"}"/>')
        o.append(f'<text x="{X(xy[0])+6}" y="{Y(xy[1])+3}" font-size="9">{e}{"" if shown else " (off)"}</text>')
    return '\n'.join(o) + '</svg>'

def st_place(w, s): return w.stations[s.station]['place']

def main():
    ep = next((a for a in sys.argv[1:] if not a.startswith('-')), 's1e03'); sp, pp = C.paths(ep)
    w = C.world(ep); shots = S.load_episode(w, sp, pp)
    cells = []
    for s in shots:
        cap = ' / '.join(s.page['text']) if s.page and s.page.get('text') else '(silence)'
        pic = '<i>no map: montage or macro</i>' if s.montage else svg(w, s); tag = {'keep': '#3a7d3a', 'live': '#3a7d3a', 'edit': '#b8860b', 'reroll': '#b03030', 'new': '#6a3fa0'}.get(s.status, '#555')
        cells.append(f'<div style="display:inline-block;vertical-align:top;margin:8px;max-width:420px"><b>{s.id}</b> <span style="background:{tag};color:#fff;padding:0 5px">{s.status}</span> station {s.station} ({html.escape(st_place(w, s))}), {s.size}, year {s.year:g}<br>{pic}<br><small><b>beat:</b> {html.escape(s.beat)}<br><b>blocking:</b> {html.escape(s.blocking)}<br><b>caption:</b> {html.escape(cap)}</small></div>')
    out = sp.parent / 'storyboard.html'
    out.write_text('<!doctype html><meta charset="utf-8"><title>storyboard</title><body style="font-family:sans-serif"><h2>Top-down map per panel (north = the wall; camera in red, yellow = field of view; faded = present but out of frame)</h2>' + '\n'.join(cells), encoding='utf-8')
    print('wrote', out.relative_to(S.ROOT))
main() if __name__ == '__main__' else None
