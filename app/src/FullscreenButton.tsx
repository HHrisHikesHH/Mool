import { useEffect, useState } from 'react';
import { canFullscreen, isFullscreen, toggleFullscreen } from './immersive';
import { T } from './ui';

// A visible way in and out of full screen (Esc leaves it; this brings it back). Hidden where the browser has no fullscreen (iPhone Safari).
export function FullscreenButton({ className = 'icon' }: { className?: string }) {
  const [on, setOn] = useState(isFullscreen());
  useEffect(() => { const f = () => setOn(isFullscreen()); document.addEventListener('fullscreenchange', f); return () => document.removeEventListener('fullscreenchange', f); }, []);
  if (!canFullscreen()) return null;
  return <button className={className} onClick={(e) => { e.stopPropagation(); toggleFullscreen(); }} aria-label={on ? T.fsExit : T.fsEnter} title={on ? T.fsExit : T.fsEnter}>{on ? '⤡' : '⤢'}</button>;
}
