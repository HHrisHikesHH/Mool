import { useCallback, useEffect, useRef, useState } from 'react';
import { SOURCES, epsOf, type Ep, type Page, type SourceRef } from './content';
import { Panel, isBlackSilence, usePanelWindow } from './Panel';
import { Sheet } from './Sheet';
import { Overlay } from './Overlay';
import { SizeControl } from './SizeControl';
import { FullscreenButton } from './FullscreenButton';
import { go, savePos, useStore } from './store';
import { T, TAG_HELP, TAG_LABEL } from './ui';

const ringOf = (tags: string[]) => (tags.some((t) => t.startsWith('documented')) ? 'doc' : tags.includes('inferred') || tags.includes('tradition') ? 'inf' : 'inv');

// A film frame: one 19.5:9 painting full-bleed. Narration = caption boxes over the image; dialogue = comic bubbles.
// `theme` is the season whose look is applied (a preview shows Ep 1 in another season's film stock). No sound, ever.
export function Reader({ ep, theme, preview }: { ep: Ep; theme: number; preview?: boolean }) {
  const st = useStore();
  const n = ep.pages.length;
  const posKey = preview ? `preview-${theme}` : ep.id;
  const [i, setI] = useState(() => (preview ? 0 : Math.min(Math.max(st.pos[ep.id] ?? 0, 0), n)));
  const [sheet, setSheet] = useState<null | 'src' | 'size'>(null);
  const touch = useRef<number | null>(null);
  const done = i >= n;
  const page: Page | undefined = ep.pages[i];
  const exit = preview ? '/preview' : `/s${ep.season}`;

  const to = useCallback((k: number) => {
    const j = Math.min(Math.max(k, 0), n);
    setI(j); if (!preview) savePos(ep.id, j === n ? 0 : j);
  }, [n, ep.id, preview]);
  useEffect(() => {
    const f = (e: KeyboardEvent) => { if (sheet) return; if (e.key === 'ArrowRight' || e.key === ' ') to(i + 1); if (e.key === 'ArrowLeft') to(i - 1); };
    addEventListener('keydown', f); return () => removeEventListener('keydown', f);
  }, [to, i, sheet]);
  void posKey;
  usePanelWindow(ep.artDir, ep.pages, ep.images, i, preview);

  const nextEp = epsOf(ep.season).find((e) => e.episode === ep.episode + 1);
  const meta = page ? ep.images[page.image] : undefined;
  const silent = page ? isBlackSilence(page, meta) : false;

  // Press and hold (mouse or touch) hides captions and bubbles so the painting shows clean; release brings them back.
  const [hidden, setHidden] = useState(false);
  const hold = useRef<{ t: number; x: number; y: number; fired: boolean } | null>(null);
  const noHold = (el: EventTarget) => (el as HTMLElement).closest?.('.r-top, a, .sheet-wrap, .sheet, .endcard, .tag');
  const holdDown = (e: React.PointerEvent) => {
    if (noHold(e.target)) return;
    const h = { t: 0, x: e.clientX, y: e.clientY, fired: false };
    h.t = window.setTimeout(() => { h.fired = true; setHidden(true); }, 350);
    hold.current = h;
  };
  const holdEnd = () => { const h = hold.current; if (!h) return; clearTimeout(h.t); setHidden(false); if (h.fired) { suppress.current = Date.now(); } hold.current = null; };
  const holdMove = (e: React.PointerEvent) => { const h = hold.current; if (h && !h.fired && Math.hypot(e.clientX - h.x, e.clientY - h.y) > 12) { clearTimeout(h.t); hold.current = null; } };
  const suppress = useRef(0);
  const tapTo = (k: number) => { if (Date.now() - suppress.current < 400) return; to(k); };

  return (
    <div className={`reader ${hidden ? 'peek' : ''}`} data-season={theme} onPointerDown={holdDown} onPointerUp={holdEnd} onPointerCancel={holdEnd} onPointerMove={holdMove} onContextMenu={(e) => e.preventDefault()} data-kind={done ? 'end' : page!.kind}
      onTouchStart={(e) => { touch.current = e.touches[0].clientX; }}
      onTouchEnd={(e) => { if (touch.current == null) return; const d = e.changedTouches[0].clientX - touch.current; touch.current = null; if (Math.abs(d) > 60) to(i + (d < 0 ? 1 : -1)); }}>
      <div className="stage" key={page?.id ?? 'end'}>
        {page && !silent && <div className="panel-clip"><Panel dir={ep.artDir} page={page} meta={meta} season={theme} showcase={preview ? [...(page.id === 'p01' ? [`sakshi-s${theme}-turn`] : []), `s${theme}-hero`] : undefined} /></div>}
        <i className="vig" /><i className="frame" />
        {page && silent && <div className="silent"><p>{page.text.join(' ')}</p></div>}
        {page && !silent && (
          <>
            <Overlay page={page} hidden={hidden} />
          </>
        )}
        {done && (
          <div className="endcard">
            <p className="end-t">{T.finishedEp}</p>
            {ep.sourcesPage && (<><h3>{ep.sourcesPage.heading}</h3><ul className="notes">{ep.sourcesPage.notes.map((x, k) => <li key={k}>{x}</li>)}</ul>{ep.sourcesPage.refs && <RefList refs={ep.sourcesPage.refs} />}</>)}
            <div className="end-actions">
              {nextEp && !preview && <button className="primary" onClick={() => go(`/s${ep.season}/${nextEp.episode}`)}>{T.nextEp} →</button>}
              <button className="link" onClick={() => go(exit)}>{T.toSeason}</button>
            </div>
          </div>
        )}
        {!done && <><button className="tap l" onClick={() => tapTo(i - 1)} aria-label={T.prev} tabIndex={-1} /><button className="tap r" onClick={() => tapTo(i + 1)} aria-label={T.next} tabIndex={-1} /></>}
        <header className="r-top">
          <button className="icon" onClick={() => go(exit)} aria-label={T.back}>←</button>
          <span className="r-title">{ep.title}</span>
          <FullscreenButton />
          <button className="icon" onClick={() => setSheet('size')} aria-label={T.textSize}>अ</button>
          {page && <button className={`ring ${ringOf(page.tags)}`} onClick={() => setSheet('src')} aria-label={T.sources}><span>{T.sources}</span></button>}
        </header>
        {preview && <div className="badge">{T.previewBadge}</div>}
        <div className="prog" aria-hidden><i style={{ width: `${(Math.min(i + 1, n) / n) * 100}%` }} /></div>
        <span className="count">{Math.min(i + 1, n)} / {n}</span>
        {!silent && meta?.credit && <span className="credit">{T.credit}: {meta.credit}</span>}
      </div>
      {sheet === 'size' && <Sheet title={T.textSize} onClose={() => setSheet(null)}><SizeControl /></Sheet>}
      {sheet === 'src' && page && <SourcesSheet page={page} meta={meta} onClose={() => setSheet(null)} />}
    </div>
  );
}

function RefList({ refs }: { refs: SourceRef[] }) {
  return (
    <ul className="src-list">
      {refs.map((r, k) => {
        const rec = SOURCES[r.id];
        const url = r.url ?? rec?.url;
        return (
          <li key={r.id + k}>
            {rec?.citation ?? r.id}
            {r.loc && <span className="src-loc"> — {r.loc}</span>}
            {url && <> <a href={url} target="_blank" rel="noopener noreferrer" aria-label="स्रोत खोलें">↗</a></>}
          </li>
        );
      })}
    </ul>
  );
}

function SourcesSheet({ page, meta, onClose }: { page: Page; meta?: any; onClose: () => void }) {
  return (
    <Sheet title={T.sourcesTitle} onClose={onClose}>
      <div className="tags">{page.tags.map((t) => <div key={t} className={`tag t-${t}`}><b>{TAG_LABEL[t] ?? t}</b><span>{TAG_HELP[t]}</span></div>)}</div>
      {page.note && <><h3>{T.noteTitle}</h3><p>{page.note}</p></>}
      {page.brief && <><h3>{T.panelTitle}</h3><p className="small muted">{page.brief}</p></>}
      {page.sources.length > 0 && <RefList refs={page.sources.map((s) => (typeof s === 'string' ? { id: s } : s))} />}
      {meta?.kind === 'real' && (
        <p className="small">{meta.credit ? <>{T.credit}: {meta.credit} {meta.sourceUrl && <a href={meta.sourceUrl} target="_blank" rel="noopener noreferrer">↗</a>}</> : meta.findAt && <a href={meta.findAt} target="_blank" rel="noopener noreferrer">{T.findPhoto} ↗</a>}</p>
      )}
    </Sheet>
  );
}
