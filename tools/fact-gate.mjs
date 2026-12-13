#!/usr/bin/env node
// MOOL fact gate. Fails (exit 1) if any page breaks a rule. No dependencies.
// Usage: node tools/fact-gate.mjs [story/s1/ep01]
import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const dir = process.argv[2] ?? 'story/s1/ep01';
const sources = JSON.parse(readFileSync('story/sources.json', 'utf8'));
const pages = JSON.parse(readFileSync(join(dir, 'pages.json'), 'utf8')).pages;
const images = JSON.parse(readFileSync(join(dir, 'images.json'), 'utf8')).images;
const epId = JSON.parse(readFileSync(join(dir, 'episode.json'), 'utf8')).id;

const TAGS = new Set(['documented-prescribed', 'documented-observed', 'documented-text', 'inferred', 'invented', 'tradition']);
const NEEDS_SOURCE = new Set(['documented-prescribed', 'documented-observed', 'documented-text', 'inferred', 'tradition']);
// Phrases that must never reach reader text (audit B13, J2, A5, reveal rule 9).
const FORBIDDEN = ['Priest-King', 'पुरोहित-राजा', 'पुजारी-राजा', 'College of Priests', 'शूद्रों के पूर्वज',
  'आक्रमण', 'Sahni', 'साहनी'];
// Standing rule (2026-12-12): never cite Wikipedia; never ship "unverified / original not read" notes.
const BANNED_SOURCE_TALK = ['wikipedia', 'विकिपीडिया', 'अपुष्ट', 'पढ़ना बाक़ी', 'पढ़ना बाकी', 'पूरा पढ़ा नहीं', 'original not read', 'not yet read', 'unverified', 'via-wikipedia', 'pages-unchecked'];
const REVEAL = ['2026', 'मोबाइल', 'छात्रा'];

const errors = [];
const warnings = [];
const audited = JSON.parse(readFileSync(join(dir, 'episode.json'), 'utf8')).sourcesAudited === true;
const seen = new Set();
for (const p of pages) {
  const at = `${p.id} (scene ${p.scene})`;
  if (seen.has(p.id)) errors.push(`${at}: duplicate id`);
  seen.add(p.id);
  if (!p.tags?.length) errors.push(`${at}: no tags`);
  for (const t of p.tags ?? []) if (!TAGS.has(t)) errors.push(`${at}: unknown tag "${t}"`);
  const needs = (p.tags ?? []).some((t) => NEEDS_SOURCE.has(t));
  if (needs && !p.sources?.length) errors.push(`${at}: tagged ${p.tags} but cites no source`);
  for (const s of p.sources ?? []) {
    const id = typeof s === 'string' ? s : s.id;
    if (!sources[id]) errors.push(`${at}: source "${id}" is not in story/sources.json`);
    if (typeof s === 'string' || !s.loc) (audited ? errors : warnings).push(`${at}: source "${id}" has no locator (page, verse or section); every reference needs one${audited ? '' : ' (episode not yet audited; becomes an error once episode.json has sourcesAudited:true)'}`);
  }
  if (p.image && p.image !== 'none' && !images[p.image]) errors.push(`${at}: image "${p.image}" is not in images.json`);
  if (p.kind !== 'silence' && !(p.text?.length)) errors.push(`${at}: empty text on a non-silent page`);
  const blob = (p.text ?? []).join(' ') + ' ' + (p.note ?? '');
  const refBlob = JSON.stringify(p.sources ?? []);
  for (const b of BANNED_SOURCE_TALK) if ((blob + refBlob).toLowerCase().includes(b.toLowerCase())) (audited ? errors : warnings).push(`${at}: banned source wording "${b}" (no Wikipedia, no unverified notes)`);
  for (const f of [...FORBIDDEN, ...REVEAL]) if (blob.includes(f)) errors.push(`${at}: forbidden phrase "${f}"`);
  const img = images[p.image];
  if (img?.kind === 'real' && p.kind !== 'find' && p.kind !== 'reveal' && p.kind !== 'source')
    errors.push(`${at}: real photo used on a story page; real photos belong on find or reveal pages`);
}
for (const [id, img] of Object.entries(images)) {
  if (img.kind === 'real' && !img.findAt && !img.sourceUrl) errors.push(`image ${id}: real image has no findAt or sourceUrl link`);
  if (img.kind === 'real' && img.status === 'ready' && !img.credit) errors.push(`image ${id}: ready real image has no credit`);
  if (img.status === 'ready' && !existsSync(join('app/public/art', epId, `${id}.webp`))) errors.push(`image ${id}: marked ready but file is missing`);
}
const ep = JSON.parse(readFileSync(join(dir, 'episode.json'), 'utf8'));
for (const n of ep.sourcesPage?.notes ?? []) for (const b of BANNED_SOURCE_TALK) if (n.toLowerCase().includes(b.toLowerCase())) (audited ? errors : warnings).push(`sourcesPage note: banned source wording "${b}"`);
for (const rf of ep.sourcesPage?.refs ?? []) {
  if (!sources[rf.id]) errors.push(`sourcesPage ref "${rf.id}" is not in story/sources.json`);
  if (!rf.loc) errors.push(`sourcesPage ref "${rf.id}" has no locator`);
}
for (const [id, rec] of Object.entries(sources)) if (!id.startsWith('_')) for (const b of BANNED_SOURCE_TALK.slice(0, 6)) if (JSON.stringify(rec).toLowerCase().includes(b.toLowerCase()) && !String(rec.citation).includes('sacred-texts')) errors.push(`source ${id}: banned wording "${b}"`);
const warn = Object.entries(images).filter(([, i]) => i.status !== 'ready').length;
if (errors.length) {
  console.error(`FACT GATE FAILED (${errors.length})`);
  for (const e of errors) console.error(' - ' + e);
  process.exit(1);
}
if (warnings.length) console.warn(`${warnings.length} source-locator warning(s) in ${dir}: ` + warnings.slice(0, 3).join('; ') + (warnings.length > 3 ? ' ...' : ''));
console.log(`Fact gate passed: ${pages.length} pages, ${Object.keys(sources).length} sources. ${warn} images still to supply (placeholders are shown in the app).`);
