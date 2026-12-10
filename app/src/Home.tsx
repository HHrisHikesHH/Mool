import { useState } from 'react';
import { EPISODES, SEASONS, epsOf, type Ep } from './content';
import { Dog } from './Panel';
import { Sheet } from './Sheet';
import { SizeControl } from './SizeControl';
import { go, useStore } from './store';
import { T } from './ui';

// The palimpsest wall: a wall painted, plastered over and painted again, four times. Tap a band and its layer widens.
export function Home() {
  const st = useStore();
  const [open, setOpen] = useState<number | null>(null);
  const [about, setAbout] = useState(false);
  const last = EPISODES.find((e) => e.id === st.last);
  return (
    <main className="home">
      <div className="wall">
        {SEASONS.map((s) => {
          const has = epsOf(s.n).length > 0;
          const on = open === s.n;
          return (
            <section key={s.n} className={`band ${on ? 'on' : ''} ${open && !on ? 'off' : ''}`} data-season={s.n} onClick={() => !on && setOpen(s.n)}>
              <i className="grain" />
              <div className="band-in">
                <span className="band-n">{s.n}</span>
                <h2>{s.name}</h2>
                <p className="band-e">{s.era}</p>
                <svg className="band-dog" viewBox="-2 -34 70 36" aria-hidden><Dog x={0} y={0} s={1} season={s.n} /></svg>
                <div className="band-more">
                  <p>{s.line}</p>
                  <div className="band-btns">
                    {has && <button className="b-main" onClick={(e) => { e.stopPropagation(); go(`/s${s.n}`); }}>{T.openEps}</button>}
                    <button className={has ? 'b-ghost' : 'b-main'} onClick={(e) => { e.stopPropagation(); go(`/preview/${s.n}`); }}>{T.openPreview}</button>
                    <button className="b-ghost" onClick={(e) => { e.stopPropagation(); setOpen(null); }}>✕</button>
                  </div>
                </div>
                {!on && <small className="band-tap">{T.tapWide}</small>}
              </div>
            </section>
          );
        })}
      </div>
      <header className="home-top">
        <b className="brand">{T.appName}</b><span className="tag-line">{T.tagline}</span>
        <span className="sp" />
        {last && <button className="pill" onClick={() => go(`/s${last.season}/${last.episode}`)}>{T.continue} · {last.title}</button>}
        <button className="pill" onClick={() => setAbout(true)}>{T.seriesNotes}</button>
      </header>
      {about && <Sheet title={T.appName} onClose={() => setAbout(false)}><p>{T.statement}</p></Sheet>}
    </main>
  );
}

export function SeasonPage({ n }: { n: number }) {
  const s = SEASONS.find((x) => x.n === n)!;
  const st = useStore();
  return (
    <main className="spage" data-season={n}>
      <i className="grain" />
      <div className="sp-hero">
        <button className="link" onClick={() => go('/')}>← {T.back}</button>
        <span className="band-n">{n}</span><h1>{s.name}</h1><p>{s.era}</p><p className="muted">{s.line}</p>
        <SizeControl />
      </div>
      <div className="sp-list">
        <h2 className="h-sm">{T.episodes}</h2>
        <ul className="eps">
          {epsOf(n).filter((e) => e.episode < 90).map((e: Ep) => {
            const p = st.pos[e.id];
            return (
              <li key={e.id}><button onClick={() => go(`/s${n}/${e.episode}`)}>
                <span className="ep-no">{e.episode}</span>
                <span className="ep-t"><b>{e.title}</b><small>{e.dates}</small>{p != null && p > 0 && <small className="muted">{p + 1} / {e.pages.length}</small>}</span>
              </button></li>
            );
          })}
        </ul>
        <p className="muted small">{T.draft}</p>
      </div>
    </main>
  );
}

export function PreviewIndex() {
  return (
    <main className="spage pv" data-season="1">
      <div className="sp-hero"><button className="link" onClick={() => go('/')}>← {T.back}</button><h1>{T.preview}</h1><p className="muted">{T.previewBadge}</p></div>
      <div className="sp-list pv-grid">
        {SEASONS.map((s) => (
          <button key={s.n} className="pv-card" data-season={s.n} onClick={() => go(`/preview/${s.n}`)}>
            <i className="grain" /><span className="band-n">{s.n}</span><b>{s.name}</b><small>{s.en}</small>
          </button>
        ))}
      </div>
    </main>
  );
}
