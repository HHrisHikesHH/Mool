import { useEffect, useState } from 'react';
import { EPISODES } from './content';
import { Opening } from './Opening';
import { Gate } from './Gate';
import { Home, SeasonPage } from './Home';
import { Reader } from './Reader';
import Admin from './Admin';
import { SIZES, useStore } from './store';

function useHash() {
  const [h, setH] = useState(location.hash.slice(1) || '/');
  useEffect(() => { const f = () => { setH(location.hash.slice(1) || '/'); window.scrollTo(0, 0); }; addEventListener('hashchange', f); return () => removeEventListener('hashchange', f); }, []);
  return h;
}

export default function App() {
  const route = useHash();
  const st = useStore();
  const [opened, setOpened] = useState(() => sessionStorage.getItem('mool.opened') === '1' || route !== '/');
  const parts = route.split('/').filter(Boolean); // [] | ['s1'] | ['s1','1'] | ['preview'] | ['preview','2']
  const isPreview = parts[0] === 'preview';
  const pvN = isPreview && parts[1] ? Math.min(Math.max(+parts[1] || 1, 1), 4) : 0;
  const sNo = !isPreview && parts[0] ? +parts[0].slice(1) : 0;
  const eNo = parts[1] && !isPreview ? +parts[1] : 0;
  const ep = EPISODES.find((e) => e.season === sNo && e.episode === eNo);
  const season = isPreview ? pvN : sNo;
  useEffect(() => { document.documentElement.style.setProperty('--k', String(SIZES[st.size] / 19)); }, [st.size]);
  useEffect(() => { document.documentElement.dataset.season = String(season); }, [season]);

  if (parts[0] === 'admin') return <Admin />; // hidden tool: not linked from anywhere; useless without the owner's GitHub token
  let view;
  if (!opened) view = <Opening onEnter={() => { sessionStorage.setItem('mool.opened', '1'); setOpened(true); }} />;
  else if (pvN) view = <Reader key={'pv' + pvN} ep={EPISODES.find((e) => e.season === 1 && e.episode === 1)!} theme={pvN} preview />;
  else if (ep) view = <Reader key={ep.id} ep={ep} theme={ep.season} />;
  else if (sNo) view = <SeasonPage n={sNo} />;
  else view = <Home />;
  return <Gate>{view}</Gate>;
}
