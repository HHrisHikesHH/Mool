import { useRef } from 'react';
import type { Layout, Page } from './content';

export const isSpeech = (v?: string) => v === 'people' || v === 'sakshi';

export interface Line { k: number; t: string; v: string; who: string; lay: Layout | null }
export const linesOf = (page: Page): Line[] =>
  page.text.map((t, k) => ({ k, t, v: page.voices?.[k] || (page.kind === 'source' ? 'record' : 'narrator'), who: page.who?.[k] ?? '', lay: page.layout?.[k] ?? null }));

/** Captions + speech bubbles. Used by the reader and by the admin page, so what you edit is what readers see. */
export function Overlay({ page, hidden, edit }: {
  page: Page; hidden?: boolean;
  edit?: { sel: number; onSel: (k: number) => void; onMove: (k: number, x: number, y: number) => void };
}) {
  const all = linesOf(page);
  const bubs = all.filter((l) => isSpeech(l.v));
  const caps = all.filter((l) => !isSpeech(l.v));
  const bi = (l: Line) => bubs.indexOf(l);
  const tail = (l: Line) => l.lay?.tail ?? (bi(l) % 2 ? 'left' : 'right');
  const free = all.filter((l) => l.lay && l.lay.x != null && l.lay.y != null);
  const flow = (l: Line) => !free.includes(l);
  const flowBubs = bubs.filter(flow), flowCaps = caps.filter(flow);
  const drag = useRef<{ k: number; dx: number; dy: number } | null>(null);

  const node = (l: Line, abs: boolean, d: number) => {
    const sp = isSpeech(l.v);
    const cls = sp ? `bub ${tail(l) === 'left' ? 'bl' : 'br'} ${l.v === 'chant' ? 'chant' : ''}` : `cap v-${l.v}`;
    const style: any = { ['--d' as any]: `${d}s` };
    if (abs) { style.left = `${l.lay!.x}%`; style.top = `${l.lay!.y}%`; }
    const props: any = {};
    if (edit) {
      props.onPointerDown = (e: React.PointerEvent<HTMLElement>) => {
        edit.onSel(l.k);
        const stage = e.currentTarget.closest('.stage') as HTMLElement, sr = stage.getBoundingClientRect(), r = e.currentTarget.getBoundingClientRect();
        drag.current = { k: l.k, dx: e.clientX - r.left, dy: e.clientY - r.top };
        e.currentTarget.setPointerCapture(e.pointerId); e.preventDefault(); void sr;
      };
      props.onPointerMove = (e: React.PointerEvent<HTMLElement>) => {
        if (!drag.current || drag.current.k !== l.k) return;
        const stage = e.currentTarget.closest('.stage') as HTMLElement, sr = stage.getBoundingClientRect(), r = e.currentTarget.getBoundingClientRect();
        const x = Math.min(Math.max(((e.clientX - drag.current.dx - sr.left) / sr.width) * 100, 0), 100 - (r.width / sr.width) * 100);
        const y = Math.min(Math.max(((e.clientY - drag.current.dy - sr.top) / sr.height) * 100, 0), 100 - (r.height / sr.height) * 100);
        edit.onMove(l.k, Math.round(x * 10) / 10, Math.round(y * 10) / 10);
      };
      props.onPointerUp = () => { drag.current = null; };
    }
    return (
      <p key={l.k} className={`${cls} ${abs ? 'free-item' : ''} ${edit ? 'editable' : ''} ${edit?.sel === l.k ? 'selected' : ''}`} style={style} {...props}>
        {l.who && sp && <b>{l.who}</b>}{l.t}
      </p>
    );
  };

  return (
    <div className={`ovl ${hidden ? 'hidden' : ''}`}>
      {flowBubs.length > 0 && <div className="bubs">{flowBubs.map((l, n) => node(l, false, 0.5 + n * 0.9))}</div>}
      {flowCaps.length > 0 && <div className={`caps ${bubs.length ? 'low' : ''}`}>{flowCaps.map((l, n) => node(l, false, 0.3 + n * 0.8))}</div>}
      {free.length > 0 && <div className={`free ${edit ? 'editing' : ''}`}>{free.map((l, n) => node(l, true, 0.3 + n * 0.5))}</div>}
    </div>
  );
}
