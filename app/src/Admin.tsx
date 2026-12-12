import { useEffect, useMemo, useState } from 'react';
import { EPISODES, type Page } from './content';
import { Panel } from './Panel';
import { Overlay } from './Overlay';

// Admin: edit captions, dialogue, bubble position and tail side. Saves go to ONE fixed branch via the GitHub API,
// using a fine-grained token that lives only in this browser (localStorage). Nothing here touches main.
const REPO = 'hhrishikeshh/mool';
const BRANCH = 'text-edits';
const TOKEN_KEY = 'mool.admin.token';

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

interface Doc { data: { pages: Page[] }; base: Page[]; nl: boolean; from: string }
type Msg = { ok: boolean; t: string } | null;
const sig = (p: Page | undefined, k: number) => JSON.stringify([p?.text[k], p?.voices?.[k] || (p?.kind === 'source' ? 'record' : 'narrator'), p?.who?.[k] ?? '', p?.layout?.[k] ?? null]);
// Lines changed since load/last save. If lines were added or deleted, every line on the page counts as changed (revert restores the page).
const pendingOf = (d: Doc | undefined, pi: number) => {
  const s = new Set<number>(); const p = d?.data.pages[pi], b = d?.base[pi]; if (!p) return s;
  const struct = p.text.length !== b?.text.length;
  p.text.forEach((_, k) => { if (struct || sig(p, k) !== sig(b, k)) s.add(k); }); return s;
};

// The reader, as readers see it, edited in place. Click a caption/bubble to type; drag its handle (grid appears, snaps to marks).
export default function Admin() {
  const [token, setToken] = useState(() => localStorage.getItem(TOKEN_KEY) ?? '');
  const [draftTok, setDraftTok] = useState('');
  const [epId, setEpId] = useState(EPISODES[0].id);
  const [docs, setDocs] = useState<Record<string, Doc>>({});
  const [pi, setPi] = useState(0);
  const [sel, setSel] = useState(0);
  const [rev, setRev] = useState(0);
  const [msg, setMsg] = useState<Msg>(null);
  const [busy, setBusy] = useState(false);
  const ep = EPISODES.find((e) => e.id === epId)!;

  useEffect(() => {
    if (docs[epId] || !token) return;
    let live = true;
    (async () => {
      let data: { pages: Page[] } = JSON.parse(JSON.stringify({ pages: ep.pages })), nl = true, from = 'bundled copy (view only)';
      if (token !== 'view') {
        try {
          const path = pathOf(epId);
          let f = await readFile(token, path, BRANCH); from = `branch ${BRANCH}`;
          if (!f) { f = await readFile(token, path, 'main'); from = 'main'; }
          if (f) { data = JSON.parse(f.text); nl = f.text.endsWith('\n'); }
        } catch (e: any) { setMsg({ ok: false, t: `Could not load: ${e.message}` }); }
      }
      if (live) setDocs((s) => ({ ...s, [epId]: { data, base: JSON.parse(JSON.stringify(data.pages)), nl, from } }));
    })();
    return () => { live = false; };
  }, [epId, token, docs, ep]);

  const doc = docs[epId];
  const pages = doc?.data.pages ?? [];
  const page: Page | undefined = pages[Math.min(pi, Math.max(pages.length - 1, 0))];
  const pending = useMemo(() => pendingOf(doc, pi), [doc, pi]);
  const changedIdx = (d?: Doc) => (d ? d.data.pages.map((p, i) => (JSON.stringify(p) !== JSON.stringify(d.base[i]) ? i : -1)).filter((i) => i >= 0) : []);
  const pageChanged = changedIdx(doc);
  const totalChanged = Object.values(docs).reduce((n, d) => n + changedIdx(d).length, 0);
  useEffect(() => { const f = (e: BeforeUnloadEvent) => { if (totalChanged) e.preventDefault(); }; addEventListener('beforeunload', f); return () => removeEventListener('beforeunload', f); }, [totalChanged]);

  const edit = (fn: (p: Page) => void) => setDocs((s) => {
    const d = s[epId]; const data = JSON.parse(JSON.stringify(d.data)); const p = data.pages[pi]; fn(p);
    return { ...s, [epId]: { ...d, data } };
  });
  const lay = (p: Page) => { p.layout ??= []; for (let k = 0; k < p.text.length; k++) p.layout[k] ??= null; return p.layout; };
  const onText = (k: number, t: string) => edit((p) => { p.text[k] = t; });
  const onMove = (k: number, x: number, y: number) => edit((p) => { const l = lay(p); l[k] = { ...(l[k] ?? {}), x, y }; });
  const onTail = (k: number, t: 'left' | 'right') => edit((p) => { const l = lay(p); l[k] = { ...(l[k] ?? {}), tail: t }; });
  const arrs = (p: Page) => { lay(p); p.voices ??= []; p.who ??= []; for (let k = 0; k < p.text.length; k++) { p.voices[k] ??= p.kind === 'source' ? 'record' : 'narrator'; p.who[k] ??= ''; } };
  const onVoice = (k: number, v: string) => edit((p) => { arrs(p); p.voices![k] = v; });
  const onWho = (k: number, w: string) => edit((p) => { arrs(p); p.who![k] = w; });
  const onResetPos = (k: number) => edit((p) => { const l = lay(p); const c = { ...(l[k] ?? {}) }; delete c.x; delete c.y; l[k] = c.tail ? c : null; });
  const onAdd = (after: number) => { edit((p) => { arrs(p); const at = after + 1; p.text.splice(at, 0, 'नई पंक्ति'); p.voices!.splice(at, 0, 'narrator'); p.who!.splice(at, 0, ''); p.layout!.splice(at, 0, null); }); setSel(after + 1); setRev((r) => r + 1); };
  const onDel = (k: number) => { edit((p) => { arrs(p); p.text.splice(k, 1); p.voices!.splice(k, 1); p.who!.splice(k, 1); p.layout!.splice(k, 1); }); setSel(Math.max(0, k - 1)); setRev((r) => r + 1); };
  // Page-level reset: put this page back to its last committed state.
  const resetPage = () => { if (!doc) return; edit((p) => { Object.assign(p, JSON.parse(JSON.stringify(doc.base[pi]))); if (!doc.base[pi].layout) delete p.layout; }); setRev((r) => r + 1); setMsg(null); };

  // Page-level commit: only THIS page's change goes into a single commit on the edits branch (other pages' edits stay local).
  const commitPage = async () => {
    if (!token || token === 'view' || !page || !doc) return;
    const pid = page.id, mine = JSON.parse(JSON.stringify(page)) as Page;
    setBusy(true); setMsg(null);
    try {
      const r = await gh(token, `git/ref/heads/${BRANCH}`);
      if (r.status === 404) {
        const m = await (await gh(token, 'git/ref/heads/main')).json();
        const c = await gh(token, 'git/refs', { method: 'POST', body: JSON.stringify({ ref: `refs/heads/${BRANCH}`, sha: m.object.sha }) });
        if (!c.ok) throw new Error(`Could not create the branch (${c.status})`);
      }
      const path = pathOf(epId);
      const cur = (await readFile(token, path, BRANCH)) ?? (await readFile(token, path, 'main'));
      if (!cur) throw new Error('Could not read the episode file from GitHub');
      const remote = JSON.parse(cur.text) as { pages: Page[] };
      const at = remote.pages.findIndex((p) => p.id === pid);
      if (at < 0) throw new Error(`Page ${pid} not found on GitHub`);
      remote.pages[at] = mine;
      const text = JSON.stringify(remote, null, 1) + (cur.text.endsWith('\n') ? '\n' : '');
      const onBranch = await readFile(token, path, BRANCH);
      const put = await gh(token, `contents/${path}`, { method: 'PUT', body: JSON.stringify({ message: `Text edit: ${epId} ${pid} (admin page)`, content: enc(text), branch: BRANCH, ...(onBranch ? { sha: onBranch.sha } : {}) }) });
      if (!put.ok) throw new Error(`Could not commit (${put.status}): ${(await put.text()).slice(0, 160)}`);
      setDocs((s) => { const d = s[epId]; const base = JSON.parse(JSON.stringify(d.base)); base[d.data.pages.findIndex((p) => p.id === pid)] = mine; return { ...s, [epId]: { ...d, base, from: `branch ${BRANCH}` } }; });
      setMsg({ ok: true, t: `Committed ${epId} ${pid} to ${BRANCH}` });
    } catch (e: any) { setMsg({ ok: false, t: e.message }); }
    setBusy(false);
  };

  const go = (k: number) => { setPi(Math.min(Math.max(k, 0), pages.length - 1)); setSel(0); setRev((r) => r + 1); };
  useEffect(() => {
    const f = (e: KeyboardEvent) => { if ((e.target as HTMLElement).isContentEditable) return; if (e.key === 'ArrowRight') go(pi + 1); if (e.key === 'ArrowLeft') go(pi - 1); };
    addEventListener('keydown', f); return () => removeEventListener('keydown', f);
  });

  if (!token) return (
    <div className="adm-full"><div className="adm-box">
      <h1>MOOL · Admin</h1>
      <p>Paste a GitHub fine-grained token once. It stays only in this browser. Grant it access to this repo only (<code>{REPO}</code>) with <b>Contents: Read and write</b>.</p>
      <input type="password" value={draftTok} onChange={(e) => setDraftTok(e.target.value)} placeholder="github_pat_…" />
      <button className="primary" disabled={!draftTok.trim()} onClick={() => { localStorage.setItem(TOKEN_KEY, draftTok.trim()); setToken(draftTok.trim()); setDocs({}); }}>Save token and open</button>
      <button onClick={() => setToken('view')}>View only, no token</button>
    </div></div>
  );

  return (
    <div className="adm-full" data-season={ep.season}>
      <div className="adm-hot" aria-hidden />
      <header className="adm-bar">
        <select value={epId} onChange={(e) => { setEpId(e.target.value); setPi(0); setSel(0); setRev((r) => r + 1); }}>{EPISODES.map((e) => <option key={e.id} value={e.id}>{e.id} — {e.title}{changedIdx(docs[e.id]).length ? ' •' : ''}</option>)}</select>
        <button disabled={pi <= 0} onClick={() => go(pi - 1)}>←</button>
        <select value={pi} onChange={(e) => go(+e.target.value)}>{pages.map((p, k) => <option key={p.id} value={k}>{k + 1}. {(p.text[0] ?? '').slice(0, 30)}{pageChanged.includes(k) ? ' •' : ''}</option>)}</select>
        <button disabled={pi >= pages.length - 1} onClick={() => go(pi + 1)}>→</button>
        <span className="sp" />
        {token === 'view' && <span className="msg bad">Committing disabled (no token)</span>}
        <span>{doc?.from}{totalChanged ? ` · ${totalChanged} page(s) with uncommitted changes` : ''}</span>
        <a href={`https://github.com/${REPO}/compare/main...${BRANCH}?expand=1`} target="_blank" rel="noopener noreferrer">Open PR page ↗</a>
        <button onClick={() => { localStorage.removeItem(TOKEN_KEY); setToken(''); setDocs({}); }}>Remove token</button>
      </header>
      {pageChanged.includes(pi) && (
        <div className="adm-pill" role="group" aria-label="Page changes">
          <span>Page {pi + 1} has unsaved changes</span>
          <button onClick={resetPage} disabled={busy}>Reset page</button>
          <button className="primary" onClick={commitPage} disabled={busy || token === 'view'}>{busy ? 'Committing…' : 'Commit page'}</button>
        </div>
      )}
      {msg && <div className={`adm-toast ${msg.ok ? 'ok' : 'bad'}`} onClick={() => setMsg(null)}>{msg.t}</div>}
      {page && page.text.length === 0 && <button className="adm-addfirst" onClick={() => onAdd(-1)}>＋ Add line</button>}
      {!page ? null : (
        <div className="stage" key={page.id}>
          <div className="panel-clip"><Panel dir={ep.artDir} page={page} meta={ep.images[page.image]} season={ep.season} /></div>
          <i className="vig" /><i className="frame" />
          {page.kind === 'silence' ? <div className="silent"><p>{page.text.join(' ')}</p></div> :
            <Overlay page={page} edit={{ sel, rev, pending, onSel: setSel, onMove, onText, onTail, onVoice, onWho, onResetPos, onAdd, onDel }} />}
        </div>
      )}
    </div>
  );
}
