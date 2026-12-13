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
      { y: 'लगभग 1500 ई.पू.', t: 'ऋग्वेद के सूक्त' },
      { y: '900–200 ई.पू.', t: 'धर्मसूत्रों का युग' },
      { y: '200 ई.पू.–200 ई.', t: 'मनुस्मृति का दौर' },
    ],
    imgs: ['s1a', 's1b'],
  },
  2: {
    hook: 'जब हर दरवाज़ा बंद किया जा रहा था, कुछ लोगों ने साफ़ कहा: नहीं। उस एक शब्द की क़ीमत उन्होंने सदियों तक चुकाई।',
    beats: [
      { y: 'लगभग 560 ई.पू.', t: 'बुद्ध' },
      { y: 'लगभग 268 ई.पू.', t: 'अशोक' },
      { y: 'लगभग 185 ई.पू.', t: 'मौर्य साम्राज्य का अंत' },
      { y: '14वीं–17वीं सदी', t: 'कबीर, रैदास, चोखामेळा, तुकाराम' },
    ],
    imgs: ['s2a', 's2b'], soon: true,
  },
  3: {
    hook: 'छापाख़ाना, पाठशाला और क़लम। जिन्हें अछूत कहा गया, उन्होंने पहली बार अपनी क़िस्मत ख़ुद लिखने की ठानी।',
    beats: [
      { y: '1 जनवरी 1848', t: 'पुणे में लड़कियों की पाठशाला' },
      { y: '20 मार्च 1927', t: 'महाड़ का चवदार तालाब' },
      { y: '24 सितंबर 1932', t: 'पूना पैक्ट' },
      { y: '14 अक्टूबर 1956', t: 'नागपुर की दीक्षा' },
    ],
    imgs: ['s3a', 's3b', 's3c'], soon: true,
  },
  4: {
    hook: 'क़ानून बदल गया। क्या गाँव बदला? जो लड़ाई काग़ज़ पर जीती गई, वह आज भी गलियों में लड़ी जा रही है।',
    beats: [
      { y: '1972', t: 'दलित पैंथर्स' },
      { y: '2006', t: 'खैरलांजी' },
      { y: '2016', t: 'रोहित वेमुला' },
      { y: '2020', t: 'हाथरस' },
    ],
    imgs: ['s4a', 's4b'], soon: true,
  },
};

export const stageOpt = () => (new URLSearchParams(location.search).get('opt') || 'a').slice(0, 1);

export function Stage({ n }: { n: number }) {
  const d = STAGE[n];
  return (
    <div className={`stage-w sw-${stageOpt()}`} aria-hidden>
      <div className="sw-imgs">
        {d.imgs.map((m, i) => <figure key={m} className={`sw-f f${i}`}><img src={`${B}art/app/stage/${m}.webp`} alt="" draggable={false} loading="lazy" /></figure>)}
      </div>
      <ol className="sw-line">
        {d.beats.map((b) => <li key={b.y}><b>{b.y}</b><span>{b.t}</span></li>)}
      </ol>
    </div>
  );
}
