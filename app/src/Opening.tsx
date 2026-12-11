import { useState } from 'react';
import { T } from './ui';

const EXT = ['webp', 'jpg', 'png'];
// Opening: an AI-generated image of a tree root (app/public/art/opening/root.webp|jpg|png)
// with live layers on top: slow camera drift, breathing amber glow along the roots, drifting dust, title reveal.
// If the image is not there yet, a drawn-in SVG root stands in.
export function Opening({ onEnter }: { onEnter: () => void }) {
  const [i, setI] = useState(0);
  const [leaving, setLeaving] = useState(false);
  const go = () => { setLeaving(true); setTimeout(onEnter, 700); };
  return (
    <div className={`opening ${leaving ? 'leaving' : ''}`} onClick={go} role="button" tabIndex={0} onKeyDown={(e) => (e.key === 'Enter' || e.key === ' ') && go()}>
      <div className="op-stage">
        {i < EXT.length ? (
          <img className="op-img" src={`${import.meta.env.BASE_URL}art/opening/root.${EXT[i]}`} alt="" onError={() => setI(i + 1)} draggable={false} />
        ) : (
          <svg className="op-svg" viewBox="0 0 400 600" preserveAspectRatio="xMidYMax slice" aria-hidden>
            {['M200 0 V210', 'M200 210 C150 250 110 320 70 470 C60 510 40 560 20 600', 'M200 210 C250 250 290 320 330 470 C340 510 360 560 380 600',
              'M200 210 C195 300 185 400 170 600', 'M200 210 C210 300 225 420 240 600', 'M120 330 C90 350 60 380 30 440', 'M290 340 C320 360 350 400 375 450'].map((d, k) => (
              <path key={k} d={d} pathLength={1} style={{ animationDelay: `${0.2 + k * 0.35}s` }} />
            ))}
          </svg>
        )}
        <div className="op-glow" />
        <div className="op-dust">{Array.from({ length: 22 }, (_, k) => <i key={k} style={{ left: `${(k * 37) % 100}%`, animationDelay: `${(k * 1.3) % 9}s`, animationDuration: `${9 + (k % 6)}s` }} />)}</div>
        <div className="op-vignette" />
      </div>
      <div className="op-title">
        <h1>{T.appName}</h1>
        <p>{T.tagline}</p>
        <small>{T.enter}</small>
      </div>
    </div>
  );
}
