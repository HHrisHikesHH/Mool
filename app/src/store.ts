import { useEffect, useState } from 'react';
// Everything is saved on this device only (localStorage). No accounts, no tracking.
const K = 'mool.v1';
type S = { size: number; pos: Record<string, number>; last?: string };
const read = (): S => { try { return { size: 1, pos: {}, ...JSON.parse(localStorage.getItem(K) ?? '{}') }; } catch { return { size: 1, pos: {} }; } };
let state = read();
const subs = new Set<() => void>();
export const save = (p: Partial<S>) => { state = { ...state, ...p }; try { localStorage.setItem(K, JSON.stringify(state)); } catch {} subs.forEach((f) => f()); };
export const savePos = (ep: string, i: number) => save({ pos: { ...state.pos, [ep]: i }, last: ep });
export function useStore() {
  const [, tick] = useState(0);
  useEffect(() => { const f = () => tick((n) => n + 1); subs.add(f); return () => { subs.delete(f); }; }, []);
  return state;
}
export const SIZES = [17, 19, 21, 24];
export const go = (p: string) => { location.hash = p; };
