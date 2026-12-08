import { useCallback, useEffect, useRef, useState } from 'react';
import { SOURCES, epsOf, type Ep, type Page } from './content';
import { Panel, layoutOf } from './Panel';
import { Walkers } from './Walkers';
import { Sheet } from './Sheet';
import { SizeControl } from './SizeControl';
import { go, savePos, useStore } from './store';
import { T, TAG_HELP, TAG_LABEL } from './ui';


const ringOf = (tags: string[]) => (tags.some((t) => t.startsWith('documented')) ? 'doc' : tags.includes('inferred') || tags.includes('tradition') ? 'inf' : 'inv');

export function Reader({ ep }: { ep: Ep }) {
  const st = useStore();
  const n = ep.pages.length;
  const [i, setI] = useState(() => Math.min(Math.max(st.pos[ep.id] ?? 0, 0), n));
  const [dir, setDir] = useState(1);
  const [sheet, setSheet] = useState<null | 'src' | 'size'>(null);
  const [ratios, setRatios] = useState<Record<string, number>>({});
  const touch = useRef<number | null>(null);
  const done = i >= n;
  const page: Page | undefined = ep.pages[i];

  const to = useCallback((k: number) => {
    const j = Math.min(Math.max(k, 0), n);
    setDir(j >= i ? 1 : -1); setI(j); savePos(ep.id, j === n ? 0 : j);
    document.querySelector('.reader-scroll')?.scrollTo(0, 0);
  }, [i, n, ep.id]);
  useEffect(() => {
    const f = (e: KeyboardEvent) => { if (sheet) return; if (e.key === 'ArrowRight' || e.key === ' ') to(i + 1); if (e.key === 'ArrowLeft') to(i - 1); };
    addEventListener('keydown', f); return () => removeEventListener('keydown', f);
  }, [to, i, sheet]);
  useEffect(() => { savePos(ep.id, i === n ? 0 : i); }, []); // mark as "last read"

  const nextEp = epsOf(ep.season).find((e) => e.episode === ep.episode + 1);
  const meta = page ? ep.images[page.image] : undefined;

  return (
    <div className="reader" data-season={ep.season} data-kind={done ? 'end' : page!.kind}
      onTouchStart={(e) => { touch.current = e.touches[0].clientX; }}
      onTouchEnd={(e) => { if (touch.current == null) return; const d = e.changedTouches[0].clientX - touch.current; touch.current = null; if (Math.abs(d) > 60) to(i + (d < 0 ? 1 : -1)); }}>
      <header className="r-top">
        <button className="icon" onClick={() => go(`/s${ep.season}`)} aria-label={T.back}>←</button>
        <span className="r-title">{ep.title}</span>
        <button className="icon" onClick={() => setSheet('size')} aria-label={T.textSize}>अ</button>
        {page && <button className={`ring ${ringOf(page.tags)}`} onClick={() => setSheet('src')} aria-label={T.sources}><span>{T.sources}</span></button>}
      </header>
      <Walkers i={Math.min(i, n - 1)} n={n} />

      <div className="reader-scroll">
        {page && (() => { const layout = layoutOf(page); return (
          <section key={page.id} className={`pg ${dir > 0 ? 'fwd' : 'back'} k-${page.kind} l-${layout}`}>
            {layout !== 'silent' && (
              <figure className="panel-wrap" style={ratios[page.id] ? { aspectRatio: String(Math.min(Math.max(ratios[page.id], 0.5), 3.2)) } : undefined}>
                <div className="panel-clip"><Panel dir={ep.artDir} page={page} meta={meta} layout={layout} onRatio={(x) => setRatios((m) => ({ ...m, [page.id]: x }))} /></div>
                <i className="ink" />
                <i className="shade" />
                <button className="tap l" onClick={() => to(i - 1)} aria-label={T.prev} tabIndex={-1} />
                <button className="tap r" onClick={() => to(i + 1)} aria-label={T.next} tabIndex={-1} />
                {page.kind === 'find' && <figcaption className="stamp">{meta?.kind === 'real' ? 'असली खोज' : 'खोज'}</figcaption>}
                {meta?.credit && <figcaption className="credit">{T.credit}: {meta.credit}</figcaption>}
              </figure>
            )}
            <div className="caps">
              {page.kind === 'source' && <span className="qmark" aria-hidden>“</span>}
              {page.text.map((t, k) => { const v = page.voices?.[k] || (page.kind === 'source' ? 'record' : 'storyteller'); return (
                <p key={k} className={`cap v-${v}`} style={{ ['--d' as any]: `${0.35 + k * 0.8}s` }}>{page.who?.[k] && <span className="who">{page.who[k]}</span>}{t}</p>
              ); })}
            </div>
          </section>
        ); })()}
        {done && (
          <section className="pg k-end">
            <div className="caps">
              <p className="end-t">{T.finishedEp}</p>
              {ep.sourcesPage && (<><h3>{ep.sourcesPage.heading}</h3><ul className="notes">{ep.sourcesPage.notes.map((x, k) => <li key={k}>{x}</li>)}</ul></>)}
              <p className="muted small">{T.statement}</p>
              <div className="end-actions">
                {nextEp && <button className="primary" onClick={() => go(`/s${ep.season}/${nextEp.episode}`)}>{T.nextEp} →</button>}
                <button className="link" onClick={() => go(`/s${ep.season}`)}>{T.toSeason}</button>
              </div>
            </div>
          </section>
        )}
      </div>

      <footer className="r-nav">
        <button onClick={() => to(i - 1)} disabled={i === 0} aria-label={T.prev}>←</button>
        <span>{Math.min(i + 1, n)} / {n}</span>
        <button onClick={() => to(i + 1)} disabled={done} aria-label={T.next}>→</button>
      </footer>

      {sheet === 'size' && <Sheet title={T.textSize} onClose={() => setSheet(null)}><SizeControl /></Sheet>}
      {sheet === 'src' && page && <SourcesSheet page={page} meta={meta} onClose={() => setSheet(null)} />}
    </div>
  );
}

function SourcesSheet({ page, meta, onClose }: { page: Page; meta?: any; onClose: () => void }) {
  return (
    <Sheet title={T.sourcesTitle} onClose={onClose}>
      <div className="tags">{page.tags.map((t) => <div key={t} className={`tag t-${t}`}><b>{TAG_LABEL[t] ?? t}</b><span>{TAG_HELP[t]}</span></div>)}</div>
      {page.note && <><h3>{T.noteTitle}</h3><p>{page.note}</p></>}
      {page.brief && <><h3>{T.panelTitle}</h3><p className="small muted">{page.brief}</p></>}
      {page.sources.length > 0 && <ul className="src-list">{page.sources.map((s) => <li key={s}>{SOURCES[s]?.citation ?? s}</li>)}</ul>}
      {meta?.kind === 'real' && (
        <p className="small">{meta.credit ? <>{T.credit}: {meta.credit} {meta.sourceUrl && <a href={meta.sourceUrl} target="_blank" rel="noopener noreferrer">↗</a>}</> : meta.findAt && <a href={meta.findAt} target="_blank" rel="noopener noreferrer">{T.findPhoto} ↗</a>}</p>
      )}
    </Sheet>
  );
}
