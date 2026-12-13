import { useEffect, useState } from 'react';
// What a season shows when its wall opens: a hook, a timeline and three pieces of the season's own painting.
// Nothing here is clickable. It is part of the wall.
export interface Beat { y: string; t: string }
export interface StageData { hook: string; beats: Beat[]; imgs: string[]; soon?: boolean }
const B = import.meta.env.BASE_URL;

export const STAGE: Record<number, StageData> = {
  1: {
    hook: 'एक शहर था, जहाँ ऊँच-नीच का कोई निशान नहीं मिलता। फिर किसी ने पहली लकीर खींची, और वह लकीर पत्थर बन गई।',
    beats: [
      { y: 'लगभग 3300 ई.पू.', t: 'सिंधु घाटी के शहर' },
      { y: 'लगभग 1400–1000 ई.पू.', t: 'ऋग्वेद के सूक्त' },
      { y: '900–200 ई.पू.', t: 'धर्मसूत्रों का युग' },
      { y: 'ईसा के बाद दूसरी–तीसरी सदी', t: 'मनुस्मृति' },
    ],
    imgs: ['s1a', 's1law', 's1b', 's1e2p11', 's1e1p35'],
  },
  2: {
    hook: 'जब हर दरवाज़ा बंद किया जा रहा था, कुछ लोगों ने साफ़ कहा: नहीं। उस एक शब्द की क़ीमत उन्होंने सदियों तक चुकाई।',
    beats: [
      { y: 'लगभग 560 ई.पू.', t: 'बुद्ध' },
      { y: 'लगभग 268 ई.पू.', t: 'अशोक' },
      { y: 'लगभग 185 ई.पू.', t: 'मौर्य साम्राज्य का अंत' },
      { y: '14वीं–17वीं सदी', t: 'कबीर, रैदास, चोखामेळा, तुकाराम' },
    ],
    imgs: ['s2door', 's2edict', 's2nal', 's2a', 's2b'], soon: true,
  },
  3: {
    hook: 'छापाख़ाना, पाठशाला और क़लम। जिन्हें अछूत कहा गया, उन्होंने पहली बार अपनी क़िस्मत ख़ुद लिखने की ठानी।',
    beats: [
      { y: '1 जनवरी 1848', t: 'पुणे में लड़कियों की पाठशाला' },
      { y: '20 मार्च 1927', t: 'महाड़ का चवदार तालाब' },
      { y: '24 सितंबर 1932', t: 'पूना पैक्ट' },
      { y: '14 अक्टूबर 1956', t: 'नागपुर की दीक्षा' },
    ],
    imgs: ['s3a', 's3press', 's3c', 's3b', 's3vai'], soon: true,
  },
  4: {
    hook: 'क़ानून बदल गया। क्या गाँव बदला? जो लड़ाई काग़ज़ पर जीती गई, वह आज भी गलियों में लड़ी जा रही है।',
    beats: [
      { y: '1972', t: 'दलित पैंथर्स' },
      { y: '2006', t: 'खैरलांजी' },
      { y: '2016', t: 'रोहित वेमुला' },
      { y: '2020', t: 'हाथरस' },
    ],
    imgs: ['s4a', 's4circle', 's4bag', 's4win'], soon: true,
  },
};

// Three frames on the wall. Frame 0 and 1 slowly trade places with a second painting, frame 2 stays.
const SLOTS: number[][] = [[0, 3], [1, 4], [2]];

function Frame({ imgs, cls, delay }: { imgs: string[]; cls: string; delay: number }) {
  const [k, setK] = useState(0);
  useEffect(() => {
    if (imgs.length < 2 || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    let t: number;
    const tick = () => { setK((n) => (n + 1) % imgs.length); t = window.setTimeout(tick, 9000); };
    t = window.setTimeout(tick, 5000 + delay);
    return () => clearTimeout(t);
  }, [imgs.length, delay]);
  return (
    <figure className={`sw-f ${cls}`}>
      {imgs.map((m, i) => <img key={m} className={i === k ? 'on' : ''} src={`${B}art/app/stage/${m}.webp`} alt="" draggable={false} loading="lazy" />)}
    </figure>
  );
}

export function Stage({ n }: { n: number }) {
  const d = STAGE[n];
  return (
    <div className="stage-w sw-a" aria-hidden>
      <div className="sw-imgs">
        {SLOTS.map((sl, i) => { const im = sl.map((j) => d.imgs[j]).filter(Boolean); return im.length ? <Frame key={i} imgs={im} cls={`f${i}`} delay={i * 3000} /> : null; })}
      </div>
      <ol className="sw-line">
        {d.beats.map((b) => <li key={b.y}><b>{b.y}</b><span>{b.t}</span></li>)}
      </ol>
    </div>
  );
}
