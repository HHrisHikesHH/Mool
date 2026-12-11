// Full screen and landscape lock (pattern copied from Betall-Pacchisi src/pothi/immersive.ts).
// Both are requests: browsers may refuse, and iPhone supports neither lock, so the gate card invites a manual turn.
type Lockable = ScreenOrientation & { lock?: (o: 'landscape') => Promise<void> };

/** Must be called from a tap or click. */
export async function enterFullscreen(): Promise<void> {
  try { await document.documentElement.requestFullscreen?.({ navigationUI: 'hide' }); } catch { /* refused */ }
  try { await (window.screen.orientation as Lockable | undefined)?.lock?.('landscape'); } catch { /* refused */ }
}

export const canFullscreen = () => Boolean(document.fullscreenEnabled && document.documentElement.requestFullscreen);
export const isFullscreen = () => Boolean(document.fullscreenElement);
export async function toggleFullscreen(): Promise<void> {
  if (isFullscreen()) { try { (screen.orientation as any)?.unlock?.(); await document.exitFullscreen(); } catch { /* already left */ } return; }
  await enterFullscreen();
}
