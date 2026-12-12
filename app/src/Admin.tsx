import { useEffect, useMemo, useState } from 'react';
import { EPISODES, type Page } from './content';
import { Panel } from './Panel';
import { Overlay, linesOf } from './Overlay';

// Admin: edit captions, dialogue, bubble position and tail side. Saves go to ONE fixed branch via the GitHub API,
// using a fine-grained token that lives only in this browser (localStorage). Nothing here touches main.
const REPO = 'hhrishikeshh/mool';
const BRANCH = 'text-edits';
const TOKEN_KEY = 'mool.admin.token';
const VOICES = ['narrator', 'people', 'sakshi', 'record', 'chant', 'refrain'];
const VOICE_HI: Record<string, string> = { narrator: 'कथावाचक', people: 'लोग (संवाद)', sakshi: 'साक्षी (संवाद)', record: 'अभिलेख', chant: 'मंत्र/टेक (संवाद)', refrain: 'टेक' };

const dec = (b64: string) => new TextDecoder().decode(Uint8Array.from(atob(b64.replace(/\n/g, '')), (c) => c.charCodeAt(0)));
const enc = (s: string) => { const b = new TextEncoder().encode(s); let r = ''; b.forEach((c) => (r += String.fromCharCode(c))); return btoa(r); };
const pathOf = (id: string) => { const m = id.match(/s(\d+)e(\d+)/)!; return `story/s${+m[1]}/ep${m[2].padStart(2, '0')}/pages.json`; };

async function gh(token: string, path: string, init?: RequestInit) {
  const r = await fetch(`https://api.github.com/repos/${REPO}/${path}`, { ...init, headers: { Authorization: `Bearer ${token}`, Accept: 'application/vnd.github+json', 'Content-Type': 'application/json', ...(init?.headers ?? {}) } });
  if (!r.ok && r.status !== 404) throw new Error(`GitHub ${r.status}: ${(await r.text()).slice(0, 200)}`);
  return r;
}
async function readFile(token: string, path: string, ref: string) {
  const r = await gh(token, `contents/${path}?ref=${encodeURIComponent(ref)}`);
  if (r.status === 404) return null;
  const j = await r.json();
  return { text: dec(j.content), sha: j.sha as string };
}

interface Doc { data: { pages: Page[] }; nl: boolean; dirty: boolean; from: string }
type Msg = { ok: boolean; t: string } | null;

export default function Admin() {
  const [token, setToken] = useState(() => localStorage.getItem(TOKEN_KEY) ?? '');
  const [draftTok, setDraftTok] = useState('');
  const [epId, setEpId] = useState(EPISODES[0].id);
  const [docs, setDocs] = useState<Record<string, Doc>>({});
  const [pi, setPi] = useState(0);
  const [sel, setSel] = useState(0);
  const [msg, setMsg] = useState<Msg>(null);
  const [busy, setBusy] = useState(false);
  const ep = EPISODES.find((e) => e.id === epId)!;

  // Load the episode: from the edits branch if it has it, else main (needs the token); without a token, the bundled copy (view only).
  useEffect(() => {
    if (docs[epId]) return;
    let live = true;
    (async () => {
      const bundled = () => ({ data: JSON.parse(JSON.stringify({ pages: ep.pages })), nl: true, dirty: false, from: 'अंतर्निहित प्रति (केवल देखने के लिए)' });
      let d: Doc = bundled();
      if (token) {
        try {
          const path = pathOf(epId);
          let f = await readFile(token, path, BRANCH); let from = `शाखा ${BRANCH}`;
          if (!f) { f = await readFile(token, path, 'main'); from = 'main'; }
          if (f) d = { data: JSON.parse(f.text), nl: f.text.endsWith('\n'), dirty: false, from };
        } catch (e: any) { setMsg({ ok: false, t: `लोड नहीं हुआ: ${e.message}` }); }
      }
      if (live) setDocs((s) => ({ ...s, [epId]: d }));
    })();
    return () => { live = false; };
  }, [epId, token, docs, ep]);

  const doc = docs[epId];
  const pages = doc?.data.pages ?? [];
  const page: Page | undefined = pages[Math.min(pi, Math.max(pages.length - 1, 0))];
  const dirtyIds = useMemo(() => Object.keys(docs).filter((k) => docs[k].dirty), [docs]);

  const edit = (fn: (p: Page) => void) => setDocs((s) => {
    const d = s[epId]; const data = JSON.parse(JSON.stringify(d.data)); const p = data.pages[pi]; fn(p);
    return { ...s, [epId]: { ...d, data, dirty: true } };
  });
  const ensure = (p: Page) => { const n = p.text.length; p.voices ??= []; p.who ??= []; p.layout ??= []; for (let k = 0; k < n; k++) { p.voices[k] ??= 'narrator'; p.who[k] ??= ''; p.layout[k] ??= null; } };
  const setText = (k: number, v: string) => edit((p) => { p.text[k] = v; });
  const setVoice = (k: number, v: string) => edit((p) => { ensure(p); p.voices![k] = v; });
  const setWho = (k: number, v: string) => edit((p) => { ensure(p); p.who![k] = v; });
  const setTail = (k: number, t: 'left' | 'right') => edit((p) => { ensure(p); p.layout![k] = { ...(p.layout![k] ?? {}), tail: t }; });
  const move = (k: number, x: number, y: number) => edit((p) => { ensure(p); p.layout![k] = { ...(p.layout![k] ?? {}), x, y }; });
  const resetPos = (k: number) => edit((p) => { ensure(p); const l = { ...(p.layout![k] ?? {}) }; delete l.x; delete l.y; p.layout![k] = l.tail ? l : null; });
  const addLine = () => edit((p) => { ensure(p); p.text.push('नई पंक्ति'); p.voices!.push('narrator'); p.who!.push(''); p.layout!.push(null); });
  const delLine = (k: number) => { if (!confirm('यह पंक्ति हटाएँ?')) return; edit((p) => { ensure(p); p.text.splice(k, 1); p.voices!.splice(k, 1); p.who!.splice(k, 1); p.layout!.splice(k, 1); }); setSel(0); };

  const save = async () => {
    if (!token) return;
    setBusy(true); setMsg(null);
    try {
      // 1. make sure the edits branch exists (created from main the first time)
      let r = await gh(token, `git/ref/heads/${BRANCH}`);
      if (r.status === 404) {
        const m = await (await gh(token, 'git/ref/heads/main')).json();
        const c = await gh(token, 'git/refs', { method: 'POST', body: JSON.stringify({ ref: `refs/heads/${BRANCH}`, sha: m.object.sha }) });
        if (!c.ok) throw new Error(`शाखा नहीं बनी (${c.status})`);
      }
      // 2. one commit per changed episode
      for (const id of dirtyIds) {
        const path = pathOf(id), d = docs[id];
        const cur = await readFile(token, path, BRANCH);
        const text = JSON.stringify(d.data, null, 1) + (d.nl ? '\n' : '');
        const put = await gh(token, `contents/${path}`, { method: 'PUT', body: JSON.stringify({ message: `Text edits: ${id} (admin page)`, content: enc(text), branch: BRANCH, ...(cur ? { sha: cur.sha } : {}) }) });
        if (!put.ok) throw new Error(`${id} सहेजा नहीं (${put.status}): ${(await put.text()).slice(0, 160)}`);
      }
      setDocs((s) => Object.fromEntries(Object.entries(s).map(([k, v]) => [k, { ...v, dirty: false, from: `शाखा ${BRANCH}` }])));
      setMsg({ ok: true, t: `सहेजा गया: ${dirtyIds.join(', ')} → शाखा ${BRANCH}` });
    } catch (e: any) { setMsg({ ok: false, t: e.message }); }
    setBusy(false);
  };

  if (!token) return (
    <div className="adm"><div className="adm-box">
      <h1>MOOL · संपादन पन्ना</h1>
      <p>GitHub का fine-grained token एक बार यहाँ चिपकाएँ। वह सिर्फ़ इसी ब्राउज़र में रहेगा, कहीं और नहीं जाएगा। केवल इस repo (<code>{REPO}</code>) पर <b>Contents: Read and write</b> की अनुमति दें।</p>
      <input type="password" value={draftTok} onChange={(e) => setDraftTok(e.target.value)} placeholder="github_pat_…" />
      <div className="row"><button className="primary" disabled={!draftTok.trim()} onClick={() => { localStorage.setItem(TOKEN_KEY, draftTok.trim()); setToken(draftTok.trim()); setDocs({}); }}>सहेजें और खोलें</button>
        <button onClick={() => setToken('view')}>बिना token, सिर्फ़ देखूँगा</button></div>
    </div></div>
  );

  const readOnly = token === 'view';
  const lines = page ? linesOf(page) : [];
  return (
    <div className="adm">
      <header className="adm-top">
        <b>MOOL संपादन</b>
        <select value={epId} onChange={(e) => { setEpId(e.target.value); setPi(0); setSel(0); }}>{EPISODES.map((e) => <option key={e.id} value={e.id}>{e.id} — {e.title}{docs[e.id]?.dirty ? ' •' : ''}</option>)}</select>
        <span className="muted small">{doc?.from}</span>
        <span className="sp" />
        <button className="primary" disabled={busy || readOnly || !dirtyIds.length} onClick={save}>{busy ? 'सहेज रहा…' : `सहेजें (${dirtyIds.length})`}</button>
        <a href={`https://github.com/${REPO}/compare/main...${BRANCH}?expand=1`} target="_blank" rel="noopener noreferrer">PR बनाएँ ↗</a>
        <button onClick={() => { localStorage.removeItem(TOKEN_KEY); setToken(''); setDocs({}); }}>token हटाएँ</button>
      </header>
      {msg && <div className={`adm-msg ${msg.ok ? 'ok' : 'bad'}`}>{msg.t}</div>}
      {readOnly && <div className="adm-msg bad">बिना token के सहेजना बंद है।</div>}
      {!page ? <p className="adm-pad">लोड हो रहा…</p> : (
        <div className="adm-body">
          <div className="adm-left">
            <div className="adm-stagewrap" data-season={ep.season}>
              <div className="stage" key={page.id}>
                <div className="panel-clip"><Panel dir={ep.artDir} page={page} meta={ep.images[page.image]} season={ep.season} /></div>
                <i className="vig" /><i className="frame" />
                {page.kind === 'silence' ? <div className="silent"><p>{page.text.join(' ')}</p></div> :
                  <Overlay page={page} edit={{ sel, onSel: setSel, onMove: move }} />}
              </div>
            </div>
            <div className="adm-nav">
              <button disabled={pi <= 0} onClick={() => { setPi(pi - 1); setSel(0); }}>← पीछे</button>
              <select value={pi} onChange={(e) => { setPi(+e.target.value); setSel(0); }}>{pages.map((p, k) => <option key={p.id} value={k}>{k + 1}. {p.id} — {(p.text[0] ?? '').slice(0, 40)}</option>)}</select>
              <button disabled={pi >= pages.length - 1} onClick={() => { setPi(pi + 1); setSel(0); }}>आगे →</button>
            </div>
            <p className="muted small">बबल/कैप्शन को खींचकर सही जगह रखें। चुनी हुई पंक्ति पीली बिंदीदार रेखा से घिरी दिखती है।</p>
          </div>
          <div className="adm-right">
            {lines.map((l) => (
              <div key={l.k} className={`adm-line ${sel === l.k ? 'on' : ''}`} onClick={() => setSel(l.k)}>
                <textarea rows={3} value={l.t} onChange={(e) => setText(l.k, e.target.value)} />
                <div className="row">
                  <select value={l.v} onChange={(e) => setVoice(l.k, e.target.value)}>{VOICES.map((v) => <option key={v} value={v}>{VOICE_HI[v]}</option>)}</select>
                  {(l.v === 'people' || l.v === 'sakshi' || l.v === 'chant') && <input value={l.who} placeholder="बोलने वाला" onChange={(e) => setWho(l.k, e.target.value)} />}
                </div>
                <div className="row">
                  {(l.v === 'people' || l.v === 'sakshi' || l.v === 'chant') && <>
                    <span className="small">पूँछ:</span>
                    {(['left', 'right'] as const).map((t) => {
                      const bubs = lines.filter((x) => x.v === 'people' || x.v === 'sakshi' || x.v === 'chant'); const cur = l.lay?.tail ?? (bubs.indexOf(l) % 2 ? 'left' : 'right');
                      return <button key={t} className={cur === t ? 'on' : ''} onClick={() => setTail(l.k, t)}>{t === 'left' ? '◀ बाएँ' : 'दाएँ ▶'}</button>;
                    })}
                  </>}
                  {l.lay?.x != null && <button onClick={() => resetPos(l.k)}>जगह रीसेट</button>}
                  <button className="danger" onClick={() => delLine(l.k)}>हटाएँ</button>
                </div>
              </div>
            ))}
            <button onClick={addLine}>+ पंक्ति जोड़ें</button>
          </div>
        </div>
      )}
    </div>
  );
}
