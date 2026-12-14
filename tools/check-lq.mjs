// Build gate: every full panel app/public/art/<ep>/pNN.webp must have a blurred preview lq/pNN.webp.
// Fix with: python3 tools/make-lq.py   (ingest-art.py also makes it on ingest)
import { readdirSync, existsSync } from 'node:fs';
const art = new URL('../app/public/art/', import.meta.url).pathname;
const missing = [];
for (const ep of readdirSync(art).filter((d) => /^s\d+e\d+$/.test(d)))
  for (const f of readdirSync(art + ep).filter((f) => /^p\d+\.webp$/.test(f)))
    if (!existsSync(`${art}${ep}/lq/${f}`)) missing.push(`${ep}/${f}`);
if (missing.length) { console.error(`Missing blur previews (${missing.length}): ${missing.slice(0, 10).join(', ')}\nRun: python3 tools/make-lq.py`); process.exit(1); }
console.log('blur previews: all present');
