import { useEffect, useState } from 'react';
import type { ImageMeta, Page } from './content';
import { T } from './ui';

// A panel is one 19.5:9 painting, full-bleed. Real file: app/public/art/<epId>/<panelId>.(webp|jpg|png).
// Until it exists, a season-styled stand-in is drawn (deterministic per page). Text is never baked into art.
export const panelId = (p: Page) => (p.image && p.image !== 'none' ? p.image : p.id);
export const isSilent = (p: Page) => p.kind === 'silence' || (p.brief ?? '').toUpperCase().startsWith('SILENCE');
/** The page's picture is in the repo and marked ready in images.json. */
export const hasArt = (p: Page, meta?: ImageMeta) => !!p.image && p.image !== 'none' && meta?.status === 'ready';
/** A silent page with no picture: the black screen. A silent page WITH a picture shows it, wordless. */
export const isBlackSilence = (p: Page, meta?: ImageMeta) => isSilent(p) && !hasArt(p, meta);

const EXT = ['webp', 'jpg', 'png'];
const BASE = import.meta.env.BASE_URL;
const hash = (s: string) => { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; };
const rng = (seed: number) => () => { seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0; return seed / 4294967296; };

// Loading strategy (slow links matter: workers.dev can crawl at ~100 KB/s from some networks):
//  1. a tiny blurred preview (lq/<id>.webp, ~1 KB) for every page in the window, fetched first, so a panel is never black;
//  2. the current page's full image gets the whole pipe: background preloads pause until it has arrived;
//  3. preloads go forward-first (readers go forward), one or two at a time, each with a stall watchdog that restarts it.
const FWD = 4, BACK = 1;
const MAXC = 2;
const STALL_MS = 8000; // no bytes for this long: drop the connection and RESUME (Range) from where it stopped
const blobs = new Map<string, string>();
const inflight = new Map<string, Promise<string>>();
let queue: string[] = [];
let active = 0;
let current = 0; // full images the reader is waiting on right now
const lqOf = (u: string) => u.replace(/\/([^/]+)\.webp$/, '/lq/$1.webp');
const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms));
export const setCurrentLoading = (d: number) => { current = Math.max(0, current + d); if (!current) pump(); };

/** Download an image as a blob, never giving up on a slow link: a stalled connection is dropped and resumed with a Range request, so progress is kept. Rejects only if the file does not exist. */
function download(u: string): Promise<string> {
  const have = blobs.get(u); if (have) return Promise.resolve(have);
  const run = inflight.get(u); if (run) return run;
  const p = (async () => {
    let chunks: Uint8Array[] = [], got = 0, fails = 0;
    for (;;) {
      const ctrl = new AbortController(); let timer = 0;
      const arm = () => { clearTimeout(timer); timer = window.setTimeout(() => ctrl.abort(), STALL_MS); };
      try {
        arm();
        const r = await fetch(u, { signal: ctrl.signal, headers: got ? { Range: `bytes=${got}-` } : {} });
        if (r.status === 404) throw 'missing';
        if (!r.ok) throw new Error('http ' + r.status);
        const ct = r.headers.get('content-type') ?? '';
        if (!ct.startsWith('image/')) throw 'missing'; // SPA fallback page for a file that is not there
        if (got && r.status !== 206) { chunks = []; got = 0; } // server ignored Range: start over
        const rd = r.body!.getReader();
        for (;;) { const { done, value } = await rd.read(); if (done) break; chunks.push(value); got += value.length; arm(); }
        clearTimeout(timer);
        const url = URL.createObjectURL(new Blob(chunks as BlobPart[], { type: 'image/webp' }));
        blobs.set(u, url); return url;
      } catch (e) {
        clearTimeout(timer);
        if (e === 'missing') throw e;
        fails++; await sleep(Math.min(400 * fails, 3000));
      }
    }
  })();
  inflight.set(u, p);
  p.then(() => inflight.delete(u), () => inflight.delete(u));
  return p;
}
export const useImage = (u: string | null, on: boolean) => {
  const [src, setSrc] = useState<string | null>(u ? blobs.get(u) ?? null : null);
  const [failed, setFailed] = useState(false);
  useEffect(() => {
    setFailed(false); setSrc(u ? blobs.get(u) ?? null : null);
    if (!u || !on) return;
    let live = true;
    download(u).then((b) => live && setSrc(b), () => live && setFailed(true));
    return () => { live = false; };
  }, [u, on]);
  return { src, failed };
};
function pump() {
  if (current) return;
  while (active < MAXC && queue.length) {
    const u = queue.shift()!;
    if (blobs.has(u) || inflight.has(u)) continue;
    active++;
    download(u).catch(() => {}).finally(() => { active--; pump(); });
  }
}
const lqSeen = new Set<string>();
export function usePanelWindow(dir: string, pages: Page[], images: Record<string, ImageMeta>, idx: number, off?: boolean) {
  useEffect(() => {
    if (off) return;
    const want: [string, number][] = [];
    for (let k = Math.max(0, idx - BACK); k <= Math.min(pages.length - 1, idx + FWD); k++) {
      const p = pages[k]; if (!p || isBlackSilence(p, images[p.image])) continue;
      want.push([`${BASE}art/${dir}/${panelId(p)}.webp`, k >= idx ? k - idx : 1000 + idx - k]);
    }
    // tiny previews for a wider window, all at once (they are ~1 KB)
    for (let k = Math.max(0, idx - 3); k <= Math.min(pages.length - 1, idx + 12); k++) {
      const p = pages[k]; if (!p || isBlackSilence(p, images[p.image])) continue;
      const u = lqOf(`${BASE}art/${dir}/${panelId(p)}.webp`);
      if (!lqSeen.has(u)) { lqSeen.add(u); new Image().src = u; }
    }
    const keep = new Set(want.map(([u]) => u));
    want.sort((a, b) => a[1] - b[1]);
    queue = want.map(([u]) => u).filter((u) => !blobs.has(u) && !inflight.has(u));
    pump();
  }, [dir, pages, images, idx, off]);
}

// `showcase`: in the theme preview, try these files in art/showcase/ first (uploaded ChatGPT pictures), then the stand-in.
export function Panel({ dir, page, meta, season, showcase }: { dir: string; page: Page; meta?: ImageMeta; season: number; showcase?: string[] }) {
  const [i, setI] = useState(0);
  const id = panelId(page);
  const srcs = showcase ? showcase.flatMap((n) => EXT.map((e) => `${BASE}art/showcase/${n}.${e}`)) : EXT.map((e) => `${BASE}art/${dir}/${id}.${e}`);
  const real = !showcase && i === 0;
  // the reader's own page downloads through download(): stalls resume instead of restarting, and it owns the connection until it arrives
  const { src: blob, failed } = useImage(real ? srcs[0] : null, real);
  useEffect(() => { if (real && !blob && !failed) { setCurrentLoading(1); return () => setCurrentLoading(-1); } }, [real, blob, failed]);
  useEffect(() => { if (failed) setI(1); }, [failed]);
  const y = page.focus == null ? undefined : `${page.focus}%`;
  const style = y ? { objectPosition: `50% ${y}`, transformOrigin: `50% ${y}` } : undefined;
  if (i >= srcs.length) return <Stand page={page} season={season} real={meta?.kind === 'real'} />;
  return (
    <>
      {real && !blob && <img className="panel-img panel-lq" style={style} src={lqOf(srcs[0])} alt="" draggable={false} onError={(e) => (e.currentTarget.style.display = 'none')} />}
      {real ? (blob && <img className="panel-img" style={style} src={blob} alt="" draggable={false} />)
        : <img key={i} className="panel-img" style={style} src={srcs[i]} alt="" draggable={false} onError={() => setI(i + 1)} />}
    </>
  );
}

/** Sakshi in four hands. Permanent marks: folded LEFT ear, right ear up, lean long legs, narrow muzzle, pale LEFT forepaw, kinked tail tip. */
export function Dog({ x, y, s, season }: { x: number; y: number; s: number; season: number }) {
  const col = ['#c4593b', '#e6e0cf', '#c9552f', '#f3e3b8'][season - 1];
  const paw = ['#efe3c8', '#fff', '#fff', '#fff'][season - 1];
  const sw = [1.4, 1.1, 1.9, 0.8][season - 1];
  const fill = 'none';
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`} stroke={col} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" fill="none">
      <path d="M12 -15 Q26 -19 40 -15 L46 -22 L52 -22" fill={fill} stroke={season === 4 ? col : col} />
      <path d="M12 -15 Q22 -12 40 -14" />
      <path d="M13 -14 L10 0 M19 -13 L21 0 M38 -14 L36 0 M43 -15 L47 0" />
      <path d="M47 -2 L47 0" stroke={paw} strokeWidth={sw + 1.2} />
      <path d="M12 -15 Q5 -19 6 -26 L9 -24 L8 -29" />
      <path d="M51 -22 Q56 -22 61 -19" />
      <path d="M49 -23 L47 -29 L52 -25" />
      <path d="M52 -25 Q56 -22 54 -18" stroke={season === 3 ? col : col} />
      <circle cx="55" cy="-21" r=".9" fill={col} stroke="none" />
    </g>
  );
}

function Stand({ page, season, real }: { page: Page; season: number; real: boolean }) {
  const r = rng(hash(page.id + page.scene + season));
  const b = (page.brief ?? '').toUpperCase();
  const dogEye = b.startsWith('DOG EYE');
  const night = /NIGHT|FIRE|DARK/.test(b);
  const W = 195, H = 90, hz = 58 + r() * 8;
  const n = 3 + Math.floor(r() * 5);
  const figs = Array.from({ length: n }, (_, k) => ({ x: 14 + (k * (W - 60)) / Math.max(n - 1, 1) + (r() - 0.5) * 6, s: 0.85 + r() * 0.4, k }));
  const dogX = 20 + r() * 110;
  const gid = 'g' + page.id + season;
  let bg: React.ReactNode;
  if (season === 1) {
    const sky0 = dogEye ? '#cfd7e0' : night ? '#2a211a' : '#efe3c8', sky1 = dogEye ? '#8fa0b6' : night ? '#14100c' : '#b99a6c';
    let ridge = `M0 ${hz}`; for (let x = 0; x <= W; x += 15) ridge += ` L${x} ${hz + (r() - 0.5) * 5}`; ridge += ` V${H} H0Z`;
    bg = (<>
      <defs><linearGradient id={gid} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={sky0} /><stop offset="1" stopColor={sky1} /></linearGradient></defs>
      <rect width={W} height={H} fill={`url(#${gid})`} />
      {!night && <circle cx={30 + r() * 130} cy={20 + r() * 8} r="6" fill="#fff7e2" />}
      <path d={ridge} fill="#120d0a" />
      {figs.map((f) => (<g key={f.k} transform={`translate(${f.x} ${hz + 1}) scale(${f.s})`} stroke="#b0452c" strokeWidth="1.3" strokeLinecap="round" fill="none"><path d="M0 -14 V-2 M0 -10 L-4 -5 M0 -10 L4 -5 M0 -2 L-3 5 M0 -2 L3 5" /><circle cx="0" cy="-16.5" r="2.2" fill="#120d0a" /></g>))}
    </>);
  } else if (season === 2) {
    bg = (<>
      <rect width={W} height={H} fill="#c8bfa4" />
      <rect width={W} height="8" fill="#3b4a7a" /><rect y={H - 8} width={W} height="8" fill="#3b4a7a" />
      {Array.from({ length: 24 }, (_, k) => <g key={k}><circle cx={4 + k * 8.2} cy="4" r="1.5" fill="#8c8466" /><circle cx={4 + k * 8.2} cy={H - 4} r="1.5" fill="#8c8466" /></g>)}
      <path d={`M0 ${hz + 8} H${W} V${H} H0Z`} fill="#2c2a3a" />
      <path d={`M${W - 64} ${hz + 8} V${hz - 30} Q${W - 44} ${hz - 52} ${W - 24} ${hz - 30} V${hz + 8}Z`} fill="#e6e0cf" stroke="#3b4a7a" strokeWidth="1.8" />
      <rect x={W - 52} y={hz - 8} width="16" height="8" fill="#e0a04a" />
      {figs.slice(0, 4).map((f) => (<g key={f.k} transform={`translate(${f.x * 0.8} ${hz + 8}) scale(${f.s})`}><path d="M0 -26 Q4 -24 4 -14 L5 0 H-5 L-4 -14 Q-4 -24 0 -26Z" fill="#e6e0cf" stroke="#3b4a7a" strokeWidth="1.3" /><path d="M2 -26 Q6 -24 6 -14 L7 0" stroke="#8c8466" strokeWidth="1.2" fill="none" /><circle cx="0" cy="-29" r="3.6" fill="#e6e0cf" stroke="#3b4a7a" strokeWidth="1.3" /></g>))}
    </>);
  } else if (season === 3) {
    bg = (<>
      <rect width={W} height={H} fill="#e3dcc4" />
      <g stroke="#14120f" strokeWidth=".5" opacity=".35">{Array.from({ length: 18 }, (_, k) => <path key={k} d={`M0 ${hz + 4 + k * 3} l${W} -${22}`} />)}</g>
      <path d={`M0 ${hz} Q50 ${hz - 14} 100 ${hz - 2} T${W} ${hz - 6} V${H} H0Z`} fill="#14120f" />
      {figs.slice(0, 5).map((f, k) => (<g key={f.k} transform={`translate(${f.x} ${hz - 2}) scale(${f.s})`} stroke="#14120f" strokeWidth="2" strokeLinejoin="round"><path d="M-6 0 Q-9 -26 0 -30 Q9 -26 6 0Z" fill={k % 3 === 1 ? '#2f56a8' : '#8a3b22'} /><circle cx="0" cy="-35" r="5.4" fill="#e3dcc4" /></g>))}
    </>);
  } else {
    bg = (<>
      <defs><pattern id={gid} width="5" height="5" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r=".7" fill="#6a4a30" opacity=".55" /></pattern></defs>
      <rect width={W} height={H} fill="#8a6a4c" /><rect width={W} height={H} fill={`url(#${gid})`} />
      <rect x={W - 62} y="12" width="26" height="34" fill="#e8b04a" />
      <path d={`M16 ${hz + 14} H${W - 16}`} stroke="#f3e3b8" strokeWidth="1.5" strokeDasharray=".5 4.5" strokeLinecap="round" />
      {figs.slice(0, 3).map((f) => (<path key={f.k} d={`M${f.x} ${hz + 12} V${hz - 14} M${f.x} ${hz - 6} l-5 9 M${f.x} ${hz - 6} l5 9`} stroke="#f3e3b8" strokeWidth="1.5" strokeLinecap="round" fill="none" />))}
    </>);
  }
  return (
    <div className="panel-stand" role="img" aria-label={page.brief ?? ''}>
      <svg viewBox={`0 0 ${W} ${H}`} preserveAspectRatio="xMidYMid slice" aria-hidden>{bg}<Dog x={dogX} y={H - 6} s={0.55} season={season} /></svg>
      <span className="ph-label">{real ? T.photoSoon : T.imageSoon}</span>
    </div>
  );
}
