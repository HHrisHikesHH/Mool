import { useState } from 'react';
import type { ImageMeta } from './content';
import { T } from './ui';

// Looks for app/public/art/<dir>/<id>.webp, then .jpg, .png. If none exists, shows a placeholder.
const EXT = ['webp', 'jpg', 'png'];
export function Art({ dir, id, meta, className = '' }: { dir: string; id: string; meta?: ImageMeta; className?: string }) {
  const [i, setI] = useState(0);
  const real = meta?.kind === 'real';
  if (i >= EXT.length)
    return (
      <div className={`art placeholder ${real ? 'is-real' : ''} ${className}`} role="img" aria-label={id}>
        <svg viewBox="0 0 100 125" preserveAspectRatio="xMidYMid slice" aria-hidden>
          <path className="ph-line" d="M0 95 C25 80 40 100 60 88 S90 78 100 84 V125 H0Z" />
          <path className="ph-line" d="M0 70 C20 60 45 75 65 62 S92 55 100 60" />
          <circle className="ph-sun" cx="72" cy="30" r="9" />
        </svg>
        <span className="ph-label">{real ? T.photoSoon : T.imageSoon}</span>
        {real && (meta?.sourceUrl || meta?.findAt) && (
          <a className="ph-link" href={meta.sourceUrl ?? meta.findAt} target="_blank" rel="noopener noreferrer">{meta.sourceUrl ? T.credit : T.findPhoto} ↗</a>
        )}
        <span className="ph-id">{id}</span>
      </div>
    );
  return <img key={i} className={`art ${className}`} src={`/art/${dir}/${id}.${EXT[i]}`} alt="" onError={() => setI(i + 1)} loading="lazy" draggable={false} />;
}
