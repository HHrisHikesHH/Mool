import { useState } from 'react';
import type { ImageMeta, Page } from './content';
import { T } from './ui';

// A panel is one painting. Real file: app/public/art/<epId>/<panelId>.(webp|jpg|png), where panelId is
// page.image when set, otherwise the page id (p01, p02 ...). Until the file exists, a drawn stand-in shows.
export type Layout = 'portrait' | 'wide' | 'strip' | 'silent';
export const layoutOf = (p: Page): Layout => {
  const b = (p.brief ?? '').toUpperCase();
  if (p.kind === 'silence' || b.startsWith('SILENCE')) return 'silent';
  if (/EXTREME CLOSE|EYES/.test(b)) return 'strip';
  if (/^(SPLASH|CLOSE|MEDIUM|DOG EYE)|PORTRAIT/.test(b)) return 'portrait';
  return 'wide';
};
export const panelId = (p: Page) => (p.image && p.image !== 'none' ? p.image : p.id);

const EXT = ['webp', 'jpg', 'png'];
const hash = (s: string) => { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; };
const rng = (seed: number) => () => { seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0; return seed / 4294967296; };

export function Panel({ dir, page, meta, layout, onRatio }: { dir: string; page: Page; meta?: ImageMeta; layout: Layout; onRatio?: (r: number) => void }) {
  const [i, setI] = useState(0);
  const id = panelId(page);
  const real = meta?.kind === 'real';
  if (i >= EXT.length) return <Stand page={page} real={real} meta={meta} layout={layout} />;
  return <img key={i} className="panel-img" src={`/art/${dir}/${id}.${EXT[i]}`} alt="" onError={() => setI(i + 1)} onLoad={(e) => onRatio?.(e.currentTarget.naturalWidth / e.currentTarget.naturalHeight)} draggable={false} />;
}

// Stand-in painting: bleached sky, black ink ridge, a frieze of ochre figures (Bhimbetka manner). Deterministic per page.
function Stand({ page, real, meta, layout }: { page: Page; real: boolean; meta?: ImageMeta; layout: Layout }) {
  const r = rng(hash(page.id + page.scene));
  const b = (page.brief ?? '').toUpperCase();
  const dog = b.startsWith('DOG EYE');
  const night = /NIGHT|FIRE|DARK/.test(b);
  const W = 100, H = layout === 'wide' ? 66 : layout === 'strip' ? 34 : 150;
  const horizon = H * (0.55 + r() * 0.2);
  const sunX = 15 + r() * 70, sunY = H * (0.18 + r() * 0.2);
  const n = layout === 'strip' ? 0 : 3 + Math.floor(r() * 6);
  let ridge = `M0 ${horizon}`; for (let x = 0; x <= W; x += 10) ridge += ` L${x} ${horizon + (r() - 0.5) * H * 0.07}`;
  ridge += ` V${H} H0Z`;
  const figs = Array.from({ length: n }, (_, k) => {
    const x = 8 + (k * (W - 16)) / Math.max(n - 1, 1) + (r() - 0.5) * 4, s = 0.8 + r() * 0.5, y = horizon + 0.5;
    return { x, y, s, arms: r() > 0.5, k };
  });
  const sky0 = dog ? '#cfd7e0' : night ? '#2a211a' : '#efe3c8', sky1 = dog ? '#8fa0b6' : night ? '#14100c' : '#b99a6c';
  const gid = 'g' + page.id;
  return (
    <div className={`panel-stand ${real ? 'is-real' : ''}`} role="img" aria-label={page.brief ?? ''}>
      <svg viewBox={`0 0 ${W} ${H}`} preserveAspectRatio="xMidYMid slice" aria-hidden>
        <defs>
          <linearGradient id={gid} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={sky0} /><stop offset="1" stopColor={sky1} /></linearGradient>
          <filter id={gid + 'n'}><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed={hash(page.id) % 90} /><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .5 0" /></filter>
        </defs>
        <rect width={W} height={H} fill={`url(#${gid})`} />
        {!night && <circle cx={sunX} cy={sunY} r={H * 0.08} fill={dog ? '#e8e4c8' : '#fff7e2'} opacity=".95" />}
        {layout === 'strip' ? (
          <>
            <rect width={W} height={H} fill="#0c0907" />
            <g fill={dog ? '#9db4d4' : '#e9dcc0'}>
              <path d={`M8 17 Q22 ${H * 0.2} 40 17 Q22 ${H * 0.8} 8 17Z`} /><path d={`M60 17 Q78 ${H * 0.2} 92 17 Q78 ${H * 0.8} 60 17Z`} />
            </g>
            <g fill="#0c0907"><circle cx="24" cy="17" r="5.2" /><circle cx="76" cy="17" r="5.2" /></g>
            <g fill={dog ? '#e4d27a' : '#b0452c'}><circle cx="25" cy="16" r="1.3" /><circle cx="77" cy="16" r="1.3" /></g>
          </>
        ) : (
          <>
            <path d={ridge} fill="#120d0a" />
            <path d={`M0 ${H} V${horizon + H * 0.14} Q50 ${horizon + H * 0.08} 100 ${horizon + H * 0.16} V${H}Z`} fill="#0a0706" />
            {figs.map((f) => (
              <g key={f.k} transform={`translate(${f.x} ${f.y}) scale(${f.s})`} stroke={dog ? '#9db4d4' : '#b0452c'} strokeWidth=".7" strokeLinecap="round" fill="none">
                <path d="M0 -7 V-1 M0 -5 L-2.2 -2.6 M0 -5 L2.2 -2.6" opacity=".9" />
                <path d={f.arms ? 'M0 -5 L-2.6 -8.4 M0 -5 L2.6 -8.4' : 'M0 -1 L-1.5 2.4 M0 -1 L1.5 2.4'} />
                <circle cx="0" cy="-8.2" r="1.1" fill="#120d0a" />
                <path d="M-1.4 -5.6 L1.4 -2.4 M1.4 -5.6 L-1.4 -2.4" strokeWidth=".35" opacity=".55" />
              </g>
            ))}
          </>
        )}
        <rect width={W} height={H} filter={`url(#${gid}n)`} opacity=".35" style={{ mixBlendMode: 'multiply' }} />
      </svg>
      <span className="ph-label">{real ? T.photoSoon : T.imageSoon}</span>
      {real && (meta?.sourceUrl || meta?.findAt) && <a className="ph-link" href={meta.sourceUrl ?? meta.findAt} target="_blank" rel="noopener noreferrer">{meta.sourceUrl ? T.credit : T.findPhoto} ↗</a>}
    </div>
  );
}
