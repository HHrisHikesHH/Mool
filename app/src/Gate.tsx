import { useEffect, useState, type ReactNode } from 'react';
import { enterFullscreen } from './immersive';
import { T } from './ui';

const mq = () => window.matchMedia('(orientation: portrait)');
// Landscape only. In portrait the story is never shown, only this invitation. No "stay upright" escape.
export function Gate({ children }: { children: ReactNode }) {
  const [portrait, setPortrait] = useState(() => mq().matches);
  useEffect(() => { const m = mq(); const f = () => setPortrait(m.matches); m.addEventListener('change', f); return () => m.removeEventListener('change', f); }, []);
  // The first tap anywhere asks for fullscreen + landscape lock (the browser only allows it from a tap).
  useEffect(() => { const f = () => { enterFullscreen(); removeEventListener('pointerdown', f); }; addEventListener('pointerdown', f); return () => removeEventListener('pointerdown', f); }, []);
  return (
    <>
      {children}
      {portrait && (
        <div className="gate-card" role="alertdialog" aria-live="polite">
          <div className="gate-grain" />
          <div className="turn-phone" aria-hidden><i /></div>
          <h2>{T.turnTitle}</h2>
          <p>{T.turnLine}</p>
          <small>{T.turnEn}</small>
        </div>
      )}
    </>
  );
}
