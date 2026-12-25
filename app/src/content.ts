/** Optional per-line placement set in the admin page: x,y = top-left as % of the frame; tail = bubble tail side. */
export interface Layout { x?: number; y?: number; tail?: 'left' | 'right' }
/** focus: which part of a tall painting a wide screen keeps, 0 = top, 50 = middle (default), 100 = bottom. */
export interface Page {
  id: string; scene: string; kind: 'scene' | 'silence' | 'find' | 'source' | 'reveal';
  text: string[]; voices?: string[]; who?: string[]; layout?: (Layout | null)[]; focus?: number; brief?: string; image: string; tags: string[]; sources: (string | SourceRef)[]; note?: string;
}
export interface Episode {
  id: string; season: number; episode: number; title: string; titleEn: string; dates: string; status: string;
  sourcesPage?: { heading: string; notes: string[]; refs?: SourceRef[] };
}
export interface ImageMeta {
  kind: 'ai' | 'real'; status?: string; why?: string; credit?: string; sourceUrl?: string; findAt?: string; target?: string; licence?: string;
}
export interface SourceRec { citation: string; kind: string; status: string; url?: string }
export interface SourceRef { id: string; loc?: string; url?: string }
export interface Ep extends Episode { pages: Page[]; images: Record<string, ImageMeta>; artDir: string }

const mods = import.meta.glob('../../story/s*/ep*/*.json', { eager: true, import: 'default' }) as Record<string, any>;
export const SOURCES = (Object.values(import.meta.glob('../../story/sources.json', { eager: true, import: 'default' }))[0] ?? {}) as Record<string, SourceRec>;

const byEp: Record<string, any> = {};
for (const [path, data] of Object.entries(mods)) {
  const m = path.match(/story\/s(\d+)\/ep(\d+)\/(\w+)\.json$/);
  if (!m) continue;
  (byEp[`${+m[1]}-${+m[2]}`] ??= { s: +m[1], e: +m[2] })[m[3]] = data;
}
export const EPISODES: Ep[] = Object.values(byEp)
  .filter((x: any) => x.episode && x.pages)
  .map((x: any) => ({
    ...x.episode, pages: x.pages.pages, images: x.images?.images ?? {},
    artDir: x.episode.id, // e.g. s1e01 -> app/public/art/s1e01/
  }))
  .sort((a: Ep, b: Ep) => a.season - b.season || a.episode - b.episode);

export const SEASONS = [
  { n: 1, name: 'निर्माण', en: 'Construction', era: 'सिंधु घाटी से मौर्य तक', line: 'वह शहर, जहाँ ऊँच-नीच का कोई चिह्न नहीं मिलता। और फिर उसकी शुरुआत।' },
  { n: 2, name: 'इनकार', en: 'Refusals', era: 'बुद्ध से भक्ति तक', line: 'जिन्होंने कहा: नहीं।' },
  { n: 3, name: 'आधुनिक संग्राम', en: 'The Modern Battle', era: 'फुले से संविधान तक', line: 'छापाख़ाने, स्कूल और क़लम की लड़ाई।' },
  { n: 4, name: 'अधूरी लड़ाई', en: 'The Unfinished War', era: 'आज', line: 'जो अब भी जारी है।' },
];
export const epsOf = (s: number) => EPISODES.filter((e) => e.season === s);
