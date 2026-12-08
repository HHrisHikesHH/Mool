import { useEffect, useState } from 'react';
import { EPISODES, SEASONS, epsOf, type Ep } from './content';
import { Opening } from './Opening';
import { Reader } from './Reader';
import { SizeControl } from './SizeControl';
import { SIZES, go, useStore } from './store';
import { Sheet } from './Sheet';
import { T } from './ui';

function useHash() {
  const [h, setH] = useState(location.hash.slice(1) || '/');
  useEffect(() => { const f = () => { setH(location.hash.slice(1) || '/'); window.scrollTo(0, 0); }; addEventListener('hashchange', f); return () => removeEventListener('hashchange', f); }, []);
  return h;
}

export default function App() {
  const route = useHash();
  const st = useStore();
  const [opened, setOpened] = useState(() => sessionStorage.getItem('mool.opened') === '1' || route !== '/');
  const parts = route.split('/').filter(Boolean); // [] | ['s1'] | ['s1','1']
  const sNo = parts[0] ? +parts[0].slice(1) : 0;
  const eNo = parts[1] ? +parts[1] : 0;
  const ep = EPISODES.find((e) => e.season === sNo && e.episode === eNo);
  const season = sNo || 1;
  useEffect(() => { document.documentElement.style.setProperty('--fs', SIZES[st.size] + 'px'); }, [st.size]);
  useEffect(() => { document.documentElement.dataset.season = String(season); }, [season]);

  if (!opened) return <Opening onEnter={() => { sessionStorage.setItem('mool.opened', '1'); setOpened(true); }} />;
  if (ep) return <Reader key={ep.id} ep={ep} />;
  if (sNo) return <SeasonPage n={sNo} />;
  return <Gateway />;
}

function Gateway() {
  const st = useStore();
  const last = EPISODES.find((e) => e.id === st.last);
  const [about, setAbout] = useState(false);
  return (
    <main className="page gateway">
      <header className="top"><b className="brand">{T.appName}</b><SizeControl /></header>
      <p className="lead">{T.tagline}</p>
      {last && (
        <button className="continue" onClick={() => go(`/s${last.season}/${last.episode}`)}>
          {T.continue} <small>{last.title}</small>
        </button>
      )}
      <div className="gates">
        {SEASONS.map((s) => {
          const has = epsOf(s.n).length > 0;
          return (
            <button key={s.n} className="gate" data-season={s.n} disabled={!has} onClick={() => go(`/s${s.n}`)}>
              <span className="gate-n">{s.n}</span>
              <span className="gate-t">{s.name}</span>
              <span className="gate-e">{s.era}</span>
              <span className="gate-l">{has ? s.line : T.soon}</span>
            </button>
          );
        })}
      </div>
      <button className="link" onClick={() => setAbout(true)}>{T.seriesNotes}</button>
      {about && <Sheet title={T.appName} onClose={() => setAbout(false)}><p>{T.statement}</p></Sheet>}
    </main>
  );
}

function SeasonPage({ n }: { n: number }) {
  const s = SEASONS.find((x) => x.n === n)!;
  const st = useStore();
  return (
    <main className="page season" data-season={n}>
      <header className="top"><button className="link" onClick={() => go('/')}>← {T.back}</button><SizeControl /></header>
      <div className="season-hero"><span className="gate-n">{n}</span><h1>{s.name}</h1><p>{s.era}</p><p className="muted">{s.line}</p></div>
      <div className="rule" />
      <h2 className="h-sm">{T.episodes}</h2>
      <ul className="eps">
        {epsOf(n).filter((e) => e.episode < 90).map((e: Ep) => {
          const p = st.pos[e.id];
          return (
            <li key={e.id}>
              <button onClick={() => go(`/s${n}/${e.episode}`)}>
                <span className="ep-no">{e.episode}</span>
                <span className="ep-t"><b>{e.title}</b><small>{e.dates}</small>
                  {p != null && p > 0 && <small className="muted">{p + 1} / {e.pages.length}</small>}
                </span>
              </button>
            </li>
          );
        })}
      </ul>
      {epsOf(n).some((e) => e.episode >= 90) && (<>
        <h2 className="h-sm">परीक्षण: एक दृश्य, तीन आवाज़ें</h2>
        <ul className="eps">
          {epsOf(n).filter((e) => e.episode >= 90).map((e: Ep) => (
            <li key={e.id}><button onClick={() => go(`/s${n}/${e.episode}`)}><span className="ep-no">{String.fromCharCode(65 + e.episode - 91)}</span><span className="ep-t"><b>{e.title}</b><small>{e.pages.length} पैनल</small></span></button></li>
          ))}
        </ul>
      </>)}
      <p className="muted small">{T.draft}</p>
    </main>
  );
}
