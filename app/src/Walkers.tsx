// Progress as a line of walking figures (Bhimbetka manner). The red walker is where you are.
export function Walkers({ i, n }: { i: number; n: number }) {
  const pct = n <= 1 ? 0 : Math.min(i / (n - 1), 1) * 100;
  return (
    <div className="walkers" aria-hidden>
      <div className="walk-line" style={{ ['--p' as any]: `${pct}%` }} />
      <svg className="walker" style={{ left: `${pct}%` }} viewBox="-6 -10 12 16"><g stroke="currentColor" strokeWidth="1.1" strokeLinecap="round" fill="none"><path d="M0 -6 V1 M0 -3.5 L-3 -1 M0 -3.5 L3 -1.5 M0 1 L-2 5 M0 1 L2.2 5" /><circle cx="0" cy="-7.4" r="1.6" fill="currentColor" /></g></svg>
    </div>
  );
}
