import { memo, useEffect, useLayoutEffect, useRef, useState } from 'react';
import type { Layout, Page } from './content';

export const isSpeech = (v?: string) => v === 'people' || v === 'sakshi';

export interface Line { k: number; t: string; v: string; who: string; lay: Layout | null }
export const linesOf = (page: Page): Line[] =>
  page.text.map((t, k) => ({ k, t, v: page.voices?.[k] || (page.kind === 'source' ? 'record' : 'narrator'), who: page.who?.[k] ?? '', lay: page.layout?.[k] ?? null }));

export const GRID = 5; // admin snap step, in % of the frame (both axes)

export interface EditApi {
  sel: number; rev: number; pending: Set<number>;
  onSel: (k: number) => void; onMove: (k: number, x: number, y: number) => void; onText: (k: number, t: string) => void;
  onTail: (k: number, t: 'left' | 'right') => void;
  onVoice: (k: number, v: string) => void; onWho: (k: number, w: string) => void; onResetPos: (k: number) => void;
  onAdd: (after: number) => void; onDel: (k: number) => void;
}
export const VOICES: [string, string][] = [['narrator', 'Narrator (caption)'], ['people', 'People (speech bubble)'], ['sakshi', 'Sakshi (speech bubble)'], ['record', 'Record (caption)'], ['chant', 'Chant (speech bubble)'], ['refrain', 'Refrain (caption)']];

// Editable text that React never re-renders (so the caret never jumps). A new `key` remounts it with fresh text.
const Ed = memo(function Ed({ init, onChange, onFocus }: { init: string; onChange: (t: string) => void; onFocus: () => void }) {
  const first = useRef(init).current;
  return <span className="ed" contentEditable="plaintext-only" suppressContentEditableWarning spellCheck={false}
    onFocus={onFocus} onInput={(e) => onChange(e.currentTarget.textContent ?? '')}
    onKeyDown={(e) => { if (e.key === 'Enter') { e.preventDefault(); (e.target as HTMLElement).blur(); } e.stopPropagation(); }}>{first}</span>;
}, () => true);

/** Captions + speech bubbles. Used by the reader and by the admin page, so what you edit is what readers see. */
export function Overlay({ page, hidden, edit }: { page: Page; hidden?: boolean; edit?: EditApi }) {
  const all = linesOf(page);
  const bubs = all.filter((l) => isSpeech(l.v));
  const caps = all.filter((l) => !isSpeech(l.v));
  const tail = (l: Line) => l.lay?.tail ?? (bubs.indexOf(l) % 2 ? 'left' : 'right');
  const free = all.filter((l) => l.lay && l.lay.x != null && l.lay.y != null);
  const flow = (l: Line) => !free.includes(l);
  const flowBubs = bubs.filter(flow), flowCaps = caps.filter(flow);
  const els = useRef<Record<number, HTMLElement | null>>({});
  const root = useRef<HTMLDivElement>(null);
  const drag = useRef<{ dx: number; dy: number } | null>(null);
  const [dragging, setDragging] = useState(false);
  const [more, setMore] = useState(false);
  const menu = useRef<HTMLDivElement>(null);
  const [ctl, setCtl] = useState<{ left: number; top: number } | null>(null);

  // A placed caption or bubble that would run past the frame is moved back inside it. `translate` is separate from the
  // entrance animation's `transform`, and offsetLeft/offsetWidth ignore both, so this can run at any time.
  const keepInside = () => {
    const box = root.current; if (!box) return;
    for (const el of [...box.querySelectorAll('.free-item')] as HTMLElement[]) {
      const dx = Math.min(0, box.clientWidth * 0.99 - el.offsetLeft - el.offsetWidth), dy = Math.min(0, box.clientHeight * 0.97 - el.offsetTop - el.offsetHeight);
      el.style.translate = dx || dy ? `${dx}px ${dy}px` : '';
    }
  };
  useLayoutEffect(keepInside);
  useEffect(() => {
    const ro = new ResizeObserver(keepInside); ro.observe(root.current!);
    document.fonts?.ready.then(keepInside);
    return () => ro.disconnect();
  }, []);

  // Context-menu behaviour: sit beside the selected line, but always stay fully inside the screen (flip left/up, then clamp).
  useLayoutEffect(() => {
    if (!edit) return;
    const el = els.current[edit.sel], st = root.current?.parentElement, m = menu.current;
    if (!el || !st) return setCtl(null);
    const r = el.getBoundingClientRect(), s = st.getBoundingClientRect();
    const w = m?.offsetWidth ?? 40, h = m?.offsetHeight ?? 200, pad = 8;
    let left = r.right - s.left + 6; if (left + w > s.width - pad) left = r.left - s.left - w - 6;
    left = Math.min(Math.max(left, pad), s.width - w - pad);
    let top = r.top - s.top; top = Math.min(Math.max(top, pad), s.height - h - pad);
    setCtl((c) => (c && c.left === left && c.top === top ? c : { left, top }));
  });

  const node = (l: Line, abs: boolean, d: number) => {
    const sp = isSpeech(l.v);
    const cls = sp ? `bub ${tail(l) === 'left' ? 'bl' : 'br'} ${l.v === 'chant' ? 'chant' : ''}` : `cap v-${l.v}`;
    const style: any = { ['--d' as any]: `${d}s` };
    if (abs) { style.left = `${l.lay!.x}%`; style.top = `${l.lay!.y}%`; }
    const pend = edit?.pending.has(l.k), on = edit?.sel === l.k;
    return (
      <p key={l.k} ref={(el) => { els.current[l.k] = el; }} className={`${cls} ${abs ? 'free-item' : ''} ${edit ? 'editable' : ''} ${on ? 'selected' : ''} ${pend ? 'pend' : ''}`} style={style}
        onPointerDown={edit ? () => edit.onSel(l.k) : undefined}>
        {l.who && sp && <b contentEditable={false}>{l.who}</b>}
        {edit ? <Ed key={`${page.id}-${l.k}-${edit.rev}`} init={l.t} onChange={(t) => edit.onText(l.k, t)} onFocus={() => edit.onSel(l.k)} /> : l.t}
      </p>
    );
  };

  const startDrag = (e: React.PointerEvent<HTMLButtonElement>) => {
    const el = els.current[edit!.sel]; if (!el) return;
    const r = el.getBoundingClientRect();
    drag.current = { dx: e.clientX - r.left, dy: e.clientY - r.top };
    e.currentTarget.setPointerCapture(e.pointerId); setDragging(true); e.preventDefault();
  };
  const moveDrag = (e: React.PointerEvent) => {
    if (!drag.current || !edit) return;
    const el = els.current[edit.sel], st = root.current!.parentElement!; if (!el) return;
    const s = st.getBoundingClientRect(), r = el.getBoundingClientRect();
    const snap = (v: number) => Math.round(v / GRID) * GRID;
    const x = Math.min(Math.max(snap(((e.clientX - drag.current.dx - s.left) / s.width) * 100), 0), 100 - Math.ceil((r.width / s.width) * 100 / GRID) * GRID);
    const y = Math.min(Math.max(snap(((e.clientY - drag.current.dy - s.top) / s.height) * 100), 0), 100 - Math.ceil((r.height / s.height) * 100 / GRID) * GRID);
    edit.onMove(edit.sel, x, y);
  };
  const endDrag = () => { drag.current = null; setDragging(false); };
  const selLine = edit ? all[edit.sel] : undefined;
  
  return (
    <div ref={root} className={`ovl ${hidden ? 'hidden' : ''}`}>
      {dragging && <div className="grid" style={{ ['--g' as any]: `${GRID}%` }} />}
      {flowBubs.length > 0 && <div className="bubs">{flowBubs.map((l, n) => node(l, false, 0.5 + n * 0.9))}</div>}
      {flowCaps.length > 0 && <div className={`caps ${bubs.length ? 'low' : ''}`}>{flowCaps.map((l, n) => node(l, false, 0.3 + n * 0.8))}</div>}
      {free.length > 0 && <div className="free">{free.map((l, n) => node(l, true, 0.3 + n * 0.5))}</div>}
      {edit && selLine && (
        <div ref={menu} className="ctl" style={{ left: ctl?.left ?? 0, top: ctl?.top ?? 0, visibility: ctl ? 'visible' : 'hidden' }} onPointerDown={(e) => e.stopPropagation()}>
          <button className="mv" title="Move (drag)" aria-label="Move" onPointerDown={startDrag} onPointerMove={moveDrag} onPointerUp={endDrag} onPointerCancel={endDrag}>✥</button>
          {isSpeech(selLine.v) && (
            <div className="tails">
              <button title="Bubble tail: left" aria-label="Bubble tail left" className={tail(selLine) === 'left' ? 'on' : ''} onClick={() => edit.onTail(selLine.k, 'left')}>◀</button>
              <button title="Bubble tail: right" aria-label="Bubble tail right" className={tail(selLine) === 'right' ? 'on' : ''} onClick={() => edit.onTail(selLine.k, 'right')}>▶</button>
            </div>
          )}
          <button title="Speaker & voice" aria-label="Speaker and voice" className={more ? 'on' : ''} onClick={() => setMore((m) => !m)}>🗣</button>
          {more && (
            <div className="more">
              <select value={selLine.v} onChange={(e) => edit.onVoice(selLine.k, e.target.value)}>{VOICES.map(([v, h]) => <option key={v} value={v}>{h}</option>)}</select>
              <input value={selLine.who} placeholder="Speaker name" onChange={(e) => edit.onWho(selLine.k, e.target.value)} onKeyDown={(e) => e.stopPropagation()} />
            </div>
          )}
          <button title="Add line below" aria-label="Add line below" onClick={() => edit.onAdd(selLine.k)}>＋</button>
          <button title="Delete line" aria-label="Delete line" onClick={() => edit.onDel(selLine.k)}>🗑</button>
          {selLine.lay?.x != null && <button title="Reset position" aria-label="Reset position" onClick={() => edit.onResetPos(selLine.k)}>⌖</button>}
        </div>
      )}
    </div>
  );
}
