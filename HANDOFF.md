# MOOL handoff: read this first (for any new Claude, any account)

Written 2026-12-15 so the project can move to a different Claude account with **zero inconsistency**. A new account has none of the old project memory, threads, Claude Docs or artifacts. Everything that matters is either in this file or in the repo files it points to. If something here conflicts with an older repo file, **this file wins** (section 7 lists the files that are known to be out of date).

Owner: Hrishikesh (GitHub `HHrisHikesHH`). Repo: `HHrisHikesHH/Mool` (private).

---

## 0. Paste-ready project instructions (put this in the new account's project settings)

```
MOOL (मूल, "Root. Origin.") is a Hindi graphic-novel series (reading app) on 5,000 years of Indian civilisation and how caste was built and kept. Slogan: "Propaganda against propaganda." Owner: Hrishikesh.

BEFORE ANY WORK: read HANDOFF.md at the root of the GitHub repo HHrisHikesHH/Mool. It holds the vision, every standing rule, the current state and a file map. If an older repo file disagrees with HANDOFF.md, HANDOFF.md wins. Never make me repeat a rule that is in it.

Non-negotiables (details in HANDOFF.md):
1. Vision: tell Bahujan readers their hidden and rewritten history and the exploitation done to them, as Phule and Babasaheb exposed it. Masterpiece storytelling as an experience: readers feel what people then felt (no gore). Fiction carries it, every key detail is from history. Dig deep, never box-ticking. Readers leave able to sense the propaganda of those who gain from keeping common people poor, helpless and illiterate, and carry what Babasaheb, Phule, Kabir, Buddha and other thinkers wanted people to hear, see, feel and be. Never mediocre.
2. Sources: never cite Wikipedia; never cite Dhananjay Keer; never ship "unverified/original not read" notes; every reference has book, edition, page and verse/paragraph (plus exact link where one exists). Babasaheb is the most credible source: quote him directly, still cross-check. My books are on my Mac in ~/Downloads/mool-sources.
3. Voice: one unnamed teller (speaks to तुम only at openings and endings, never मैं) plus characters' dialogue. No spoon-feeding, no AI slop, adult readers. Raw spoken Hindi.
4. Sakshi: ordinary dog lineage and a fighter; fixed marks; deaths only when they pass the 7-point test; pups survive when people rise; the girl named Sakshi is revealed only at the very end.
5. Each episode is a full story with its own feeling, and sets up the next. Violence implied plus aftermath. Epic camera, story and dialogue.
6. Planning, research and audit on Opus. Sonnet only writes from precise instructions. Free tools only (images: my ChatGPT).
7. I review on the live preview URL, not in PRs. You merge, deploy and verify. Never remove an app feature without asking.
8. Keep a THINKING.md for every episode and season. Ask me when unsure; give a recommendation, not a survey.
9. IMAGES: you, not I, must catch image errors. Before ingesting any picture I generate, check it strictly against the reference sheets and the prompt (locations, camera, characters, Sakshi's marks, the red-only-for-lac rule); fail it if inconsistent and tell me exactly what is wrong. Every prompt must attach the Sakshi sheet whenever a dog is in the scene, the location sheet whenever a place is shown, state the exact camera station and give full scene detail. Never be lazy here: I am angry when I catch what you missed.
```

---

## 1. The vision (the user's own words, 2026-12-15, firm; applies to every episode)

> "this is to let readers from bahujan know, what thier history is, what exploitation has been done to them in past, how we are livign previously, as bahujans history is rewrttein, hidden to spread prapoganda, highlighted by phule and babasaheb and other thinkers, so this is prapoganda against propoganda, this is to let everythign hidden understand the soil, resurface and resurface like sun from the cloud, readers just connot take thier eyes of that or even ignore, thats how powerfull i want the stories to be, i have done all the reserach for it, and all the materail you asked i have given, you dont dare to give me mediocre story, this is project is important, i can change peoples lives if someone reads it, it can bring out generations scarifces their struggles to life, though we are using fictions here to show some detials but every details must from history, the key details from that time, we need to dig deep, we dont wanna just check boxes, to tell this and this and this happended, we want give them a masterpiece story with master piece story telling, it must a experience, readers must feel how the people at that time must have felt, we dont wanna show gore here, but we must make them feel in other ways, but people must get invested with such a appealing stories, that they indrectly got a history lesson and now is history informed people who can sense the prapoganda spreaded by peoples (who babasaheb and phule and other thinkers calls out) who benifits us the common people by staying poor, help less, illietrate, i want this story to convey what babasaheb, what to tell people to be, and hear, what phule, kabir, buddha, and other thinker what user to hear, look ,feel and be after the series end"
>
> "i dont wanna repeat this fro every episode, the camera angles then story the dailogs everyhting must feel liek a part of epic which it is, and history must be retold by it, (though i know there not much eveidence of that time, but i think we have enough to create and image story of what must have happened there)"

What this means in practice:
- **Who it is for:** Bahujan readers first; everyone welcome. Tone, not labels, decides the audience.
- **Why:** propaganda against propaganda. The history was hidden and rewritten; MOOL brings it back up "like sun from the cloud".
- **What the reader gets:** an experience so gripping they cannot look away, and, without a lecture, a history education that lets them recognise the propaganda of those who benefit from common people staying poor, helpless and illiterate.
- **What they leave with:** what Babasaheb Ambedkar, Jotirao Phule, Kabir, the Buddha and other thinkers wanted people to hear, see, feel and be (our short reading: educate yourself, think for yourself, refuse graded inequality, live with dignity and compassion).
- **How:** fiction carries it; every key detail is from history. Where evidence is thin (Indus, Vedic eras), build an imagined but defensible picture from what we do have. Never "this happened, then this happened". Camera, story and dialogue all epic. **Never mediocre.**
- **Stance:** openly "our propaganda, for humanity" (the user cites Orwell), honouring Babasaheb, Phule, Kabir, Buddha. Show real atrocities from sources without stirring revenge, and never blame a whole caste.

---

## 2. Standing rules and decisions (all from the user; newest wins)

### 2.1 Sources (firm, 2026-12-12 and 2026-12-13)
- Never cite Wikipedia or any encyclopedia/blog/AI summary, not even "via". Use it only to find the real source.
- **Never cite Dhananjay Keer** (user: "he is fraud"). Never use BAWS vol 17's editors' narrative (it leans on Keer and police reports); Ambedkar's own words in it are fine.
- Never ship "unverified", "original not read", "to be checked" in any reader-facing note. If it can't be checked, cut or soften the claim.
- Every reference: book, edition, page, and paragraph/verse/section; exact online link where one exists. In `pages.json` a source is `{ "id", "loc", "url"? }`. Full rules: [`style/source-rules.md`](style/source-rules.md). Enforced by [`tools/fact-gate.mjs`](tools/fact-gate.mjs) (the build fails if it fails).
- **Babasaheb is the most credible source: quote him directly**, still cross-check. Cite as "BAWS vol N (Govt of Maharashtra 1979), printed page". His arguments (not his records) are labelled **"Babasaheb's reading"**. His Manu verse numbers can be wrong: cite Bühler/Olivelle for verse numbers. Map of what's in BAWS: [`research/ambedkar/BAWS-MAP.md`](research/ambedkar/BAWS-MAP.md), [`research/ambedkar/STORY-IDEAS.md`](research/ambedkar/STORY-IDEAS.md).
- If Brahmin actions are **recorded and source-backed** (e.g. Pushyamitra), show them; unbacked claims are labelled "Babasaheb's reading" (2026-12-13, replaces the old blanket "no Brahmin plot" rule).
- Tags on every scene and note: `documented-text` (what a text says), `documented (observed)`, `documented (prescribed)`, `inferred`, `invented`, `tradition` (epics, Puranas, hagiographies).
- Add a source or a figure only if it carries real story impact, never as a mention.
- Translation of record for the Rigveda: Jamison & Brereton 2014 (Griffith only as a second).
- **Where the books are:** the user's Mac, `~/Downloads/mool-sources` (Bühler Manu + Gautama, Olivelle, Sharma 1958, Shinde 2019, Chakravarti, Müller Upanishads, Legge Fa-Hien, **all BAWS volumes**, and more). Read them with `pdftotext -layout` on the device; page numbers from the printed running heads. BAWS vols 14 and 16 are scans: stage the PDFs to the cloud container and OCR there (`apt-get install tesseract-ocr`). The cloud sandbox cannot reach archive.org or Commons; the user's built-in browser can. Still missing from the user's library: Basham 1989, Ratnagar 2001.

### 2.2 Writing voice and craft
- **One narrator + characters' dialogue** (like 300). The narrator is an **unnamed teller who speaks to the reader as तुम only at the opening and the close, and never says मैं** (gendered Hindi verbs could hint at the ep 25 girl). Narration-led; spoken bubbles only where the words are the event. (Decided 2026-12-11; supersedes the older "four voices" and "never हम/तुम" rules in `style/craft-bible.md`.)
- Epic narration model: Zack Snyder's *300* (Dilios) above all; also *Watchmen*, *Man of Steel*, *BvS*. Three registers प्रसाद/माधुर्य/ओज, ओज only at peaks. Epithets for common people. Facts never exaggerated.
- **No spoon-feeding:** never explain the name "Sakshi", never explain symbols. Mature, adult readers. **No AI slop** (banned patterns: [`style/craft-bible.md`](style/craft-bible.md) section 5b).
- Hindi: spoken, raw. Story base docs in English; reader text Hindi first, English later. App admin UI in English.
- Sakshi never speaks; she barks when threatened. She plays the people: every emotion, no filter.
- **Each episode is a full story of its own with its OWN feeling** (repeat a feeling only if it fits, decided at approval), and it must **connect to and set up the next episode**, as Ep 1 did for Ep 2. Story is driven by characters and human connection, not topic boxes.
- **No gore.** Violence implied, then the aftermath; make readers feel it other ways. People first, the system shown (who ordered, who looked away), never a whole caste. Invent nothing about named recent victims; real victims' faces never shown without family consent.
- Panel count is free (even 100) if the story is superb and never stretched.
- Every episode and season gets a creator's **THINKING.md** (what it conveys, inspirations, craft choices, Recorded vs Reconstruction, shared-universe seeds table). Template: [`story/THINKING-TEMPLATE.md`](story/THINKING-TEMPLATE.md).
- Ep 1 epithets stay. Ep 2's singer-priest stays a kind giver (some were kind yet stuck in the system; a possible second face is not revealed for now).

### 2.3 Sakshi (the dog lineage)
- An ordinary, non-magical brown dog family, mother to daughter, across 5,000 years. **A fighter**, not a passive witness (like Dalits in Phule's and Ambedkar's telling: innocent, they resisted, often lost). She stands, guards, takes back. [`style/sakshi-fights.md`](style/sakshi-fights.md)
- Permanent marks: **left ear always folded and still** (the right ear carries all expression), lean long-legged narrow-muzzle silhouette, **pale left forepaw**, **kinked tail tip**. Temporary wounds tied to documented events, shown via aftermath. [`style/sakshi-bible.md`](style/sakshi-bible.md)
- **Deaths:** no death "for its own sake". Every death must pass the **7-point justification test** and stand for a fundamental human loss (can be symbolic). Plan v3: ep 3 knowledge, ep 8 compassion as law, ep 13 touch even by shadow, ep 20 a voice of one's own, one S4 death (**Kilvenmani ep 23, PROVISIONAL**; Sankar ep 24 is the alternative). Keep deaths spread across seasons. Body shown only in 3, 8 and the S4 one. Her **pups survive and appear when people rise again**. [`style/sakshi-deaths.md`](style/sakshi-deaths.md)
- **The ending:** a modern girl, also named Sakshi, finds the last dog and says "Hello. I'm Sakshi" (without naming the dog); the reader realises they are the next witness. **Never show or hint the girl early.**
- Prompts with Sakshi in a scene must attach `ref-sakshi` plus her description paragraph (lint: [`tools/check-prompt-refs.py`](tools/check-prompt-refs.py)).

### 2.4 Art and images
- Look v4 (approved 2026-12-11): core = the S1 painted epic look (300 / BvS / Justice League energy but **painted, not photoreal**): one hard light, flat black masses, silhouettes, one accent colour, visible brushwork. S1 bronze-sepia + brick red; S2 Ajanta manner + lapis; S3 three acts; S4 painterly realism to portrait. Heroes never alone at a low angle (no saviours). [`style/season-looks.md`](style/season-looks.md), [`style/cinematography.md`](style/cinematography.md), style plate [`style/test-v3/r2-t1-city.png`](style/test-v3/r2-t1-city.png).
- App decoration comes only from **common people's / Bahujan / Adivasi / folk art**, never oppressors' court art. [`style/art-direction.md`](style/art-direction.md)
- Images are generated by the user in **their ChatGPT** (Go plan). ChatGPT takes max 4 attachments. New chat per image works best. **No text in images**; captions and bubbles are live text.
- Every prompt index/README links each prompt file (click-through).
- **Workflow per episode:** plan (`story/s1/epNN/PLAN-*.md`) → prompt pack generated by `tools/build-epNN-pack.py` into `style/prompt-pack/epNN/` → user generates → files dropped in their Mac folder (e.g. `/Users/kshitijkalekinge/Downloads/s01e01`, `.../s02e02`) → match by eye (first batches are often out of order) → rename to `art-inbox/s1eNN/s1eNN-pNN.png` → [`tools/ingest-art.py`](tools/ingest-art.py) → `app/public/art/s1eNN/pNN.webp`. **Do not rerun a build-epNN-pack.py after panels are ingested or text was hand-edited** (it overwrites them).
- **Every image must have its blur preview (LQIP)** as soon as it reaches main ([`tools/make-lq.py`](tools/make-lq.py); build gate [`tools/check-lq.mjs`](tools/check-lq.mjs)).
- **IMAGE CHECKING RULES (user, 2026-12-15, firm; he was angry that he caught errors Claude passed):** (1) Claude checks every delivered picture itself, panel by panel, against the references and prompt, BEFORE ingesting: wall side, hole (ONE, ground level, gate side of the neem), neem, gate distance (~4 paces), workshop side, camera viewpoint, courtyard interior, character age and clothes, Sakshi's marks (LEFT ear folded, RIGHT ear up, pale LEFT front foot, kinked tail tip), pup count (four), red only on lac. Do not pass on a single test. Un-ingest any that fail and report ONE table: panel, verdict, exact problem, fix. (2) Prompts: every prompt with a dog attaches `ref-sakshi`; every prompt showing a place attaches its location sheet (`ref-town2`, `ref-ghat`, `ref-square`) and carries a CAMERA STATION line plus the fixed-map block; every character attaches its sheet (max 4 attachments: order = Sakshi, location, characters, style plate last; dropped ones are listed in the prompt file and described in the text). Add enough scene detail for ChatGPT to be accurate. (3) For layout errors, RE-ROLL from the corrected prompt rather than editing. (4) Lint: `python3 tools/check-prompt-refs.py style/prompt-pack/ep03` (Ep 3 prompts are rebuilt by `tools/ep03-prompts.py`, which edits prompts only and never touches `pages.json` or `images.json`).
- **STANDING IMAGE RULES (user approved 2026-12-15; every prompt and every check must pass these, from Ep 3 on):**
  1. **Location first:** attach the location sheet; CAMERA STATION line plus the fixed-map block, with the hole described outside AND inside.
  2. **Camera must match the geography:** state what is left and right and what is not in frame; never put the hole in frame when the camera is the hole.
  3. **Sakshi:** attach `ref-sakshi` whenever a dog appears, plus the SIDE RULE: facing frame-right shows her right side (near ear upright, near front foot brown; folded left ear and pale left foot on the far side); facing frame-left shows the folded ear and the pale foot on the near side; marks large enough to check; only the left front foot is pale.
  4. **Characters:** attach each character's sheet and state age and cloth in the text; a sheet that shows only the back needs the face described in text.
  5. **Text area:** every prompt asks for one calm, low-detail area that suits the composition (any place) for a caption or bubble. No fixed bottom-left zone (text is placed per picture; the admin editor snaps captions and bubbles to a grid of marks).
  6. **Panel job:** one line: what the reader must feel and the one thing readable at a glance.
  7. **Performance, not labels:** posture, hands, where the eyes look.
  8. **Extras rule:** only the figures named in the scene; count them; no stray people or animals.
  9. **Continuity ledger per episode** (`story/s1/epNN/CONTINUITY.md`): age, cloth, marks, time of day, weather, places. Check each picture against it.
  10. **Storytelling checks on every picture:** shot size matches the emotion (`style/cinematography.md` section 8), who stands higher, screen direction against the previous panel, the lit side is the side of hope.
  11. **Red** in Ep 3 only on the lac and the red brick (Ep 1 and 2 accepted small red cloths as accents; Ep 3 is stricter).
  From 2026-12-23 every Ep 3 prompt is generated from shot records (`story/PIPELINE.md`); `tools/shotcheck.py` and `tools/check-prompt-refs.py` must both pass.
- **Edits (user, 2026-12-17):** Edits lower image quality: prefer a fresh re-roll from the updated prompt; allow at most ONE edit pass per image, and only for small fixes (colour, one object, a foot).
- **Panel count is free** (even 100) as long as the story is superb and never stretched; add a source or figure only if it carries real story impact.
- **Improvement sheet:** one row per flagged image (id as a direct link to `/art/s1eNN/pNN.webp` on the preview site, problem, fix, paste-ready ChatGPT edit prompt, priority). Repo copy [`story/s1/IMPROVEMENTS.md`](story/s1/IMPROVEMENTS.md) is the one to keep; update it after every batch. Minor errors are fixed later; major (story-changing) at once.

### 2.5 The app
- Graphic-novel reader, **landscape only** (portrait shows a "rotate / witness it widescreen" gate, no upright escape), 19.5:9 paintings with quiet zones for text. Narration = caption box over the image; dialogue = speech bubbles. Each season its own full theme (painting style, UI, colours, type) like a film. Home = palimpsest wall of four season bands.
- **No sound, ever.** Saving on the reader's device only. Subtle photo credits. Phone first.
- **Admin editor** at `/#/admin`: in-place text editing, bubble position, left/right tail, press-and-hold hides text; dragging a caption or bubble shows a grid and snaps it to marks; icon-only compact menu (user rejected text labels); page-level Commit/Reset. Saves go to the fixed branch **`text-edits`** using the user's fine-grained GitHub token (Mool only, Contents read/write); **the user raises that PR himself**. Flags go to `issues/<episode>.json`.
- **Never remove an existing feature without asking.**
- Stack: Vite + React + TS static SPA in [`app/`](app/README.md). Hosting: Cloudflare Workers Builds, same Cloudflare account as the user's Betal app; [`app/HOSTING.md`](app/HOSTING.md), root [`wrangler.jsonc`](wrangler.jsonc).

### 2.6 How we work
- **Models:** planning, research and audits on **Opus** (Sonnet gave mediocre results). Sonnet only writes Hindi text from a precise Opus plan. Prefer fresh short threads; read only the files needed.
- **Free tools only** (ChatGPT images are the one paid tool the user already has). NotebookLM's paid tools were dropped.
- **Review:** the user reviews on the **live preview URL**, not in PRs. Verify a deliverable renders exactly as the user will open it before posting (embed images, don't hotlink).
- **Never push directly to `main`; always raise a pull request** (user, 2026-12-15: "we dont push directly to main we raise PR always"): branch, commit, push the branch, open a PR with the attribution header, assign and request review from the user. Proper engineering standards apply to every change: small focused commits, lint and gates run before pushing, a clear PR description. Only merge when the user's ask covers it.
- **Merging and deploy:** the user trusts Claude to merge to `main` and handles nothing in Cloudflare. After every merge, verify the live site actually changed (use the user's built-in browser; the cloud sandbox gets 403 from workers.dev).
- Plans and story decisions go to the user for approval before text is written. Ask when unsure, with a recommendation. Don't make the user repeat rules: if a new one appears, add it to this file.
- Preview branch rule: push preview work only to `claude/project-thread-cygvfa` (pushing the same sha to two branches broke its build). Fetch first; other sessions push there too. Every other branch's Cloudflare build shows "failure"; that is expected.

---

### 2.7 THE PANEL PIPELINE (user, 2026-12-17: errors must be impossible; AI-agnostic) **Read [`story/PIPELINE.md`](story/PIPELINE.md) before making ANY image prompt or checking ANY picture.**
Facts (places, cast, props, per-panel positions, doors, events, years) live in files (`story/world/`, `story/s1/epNN/shots.md`); prompts, QA files and maps are generated from them; `tools/shotcheck.py` fails on contradictions (run `--selftest` first in any new session); no picture is ingested without a passing QA on that exact file (`tools/ingest-gate.py`); at most ONE edit per image, otherwise regenerate; no sheet or prompt is made while its plan or sheet is unapproved. This supersedes hand-written prompts (`tools/ep03-prompts.py`) for any panel that has a record.

---

## 3. Where things are live

| What | URL / place |
|---|---|
| Live site (from `main`) | https://mool.gather-family.workers.dev/ (reader: `/#/s1/1` ... `/#/s1/5`; admin: `/#/admin`) |
| Preview (branch `claude/project-thread-cygvfa`; needs `"previews": {}` in wrangler.jsonc) | https://claude-project-thread-cygvfa-mool.gather-family.workers.dev/ |
| Admin edits branch | `text-edits` |
| User's books | Mac: `~/Downloads/mool-sources` |
| User's image drops | Mac: `~/Downloads/s01e01`, `~/Downloads/s02e02`, `~/Downloads/s01ep02-new-edits`, **`~/Downloads/s01e03-v4`** (first Ep 3 batch + its `ref/` folder with all reference sheets); reference images `~/Downloads/Mool/Images/Ref/s-1` |
| How a session reaches the Mac | A cloud session sees the user's Mac only through connected folders (device tools). The user connects a folder with "Add folder" in the Claude desktop app, or the session calls `device_request_folder_access` (user approves). Then `device_list_dir`, `device_stage_files` (copies into `/mnt/user-data/uploads/<folder>/`), view the PNGs with the Read tool. `pdftotext -layout` works on the Mac (`device_bash`) for the books in `mool-sources`. The sandbox cannot reach sacred-texts.com or archive.org (proxy 403): use the user's built-in browser pane with a JavaScript fetch. |
| Image ingest steps | 1) copy the files to `art-inbox/s1eNN/s1eNN-pNN.png` (match to prompts by eye); 2) `python3 tools/ingest-art.py s1eNN` (makes `app/public/art/s1eNN/pNN.webp` + `lq/` blur preview, sets `page.image`, updates `images.json`); 3) `node tools/check-lq.mjs` and `node tools/fact-gate.mjs story/s1/epNN`; 4) move the PNGs out of the repo; commit, push to the preview branch, wait ~2.5 min, verify in the built-in browser with `cache:'no-store'`. Reference sheets go to `style/prompt-pack/sheets/epNN/`. |

---

## 4. Current state (2026-12-15)

`main` = `312e057` (preview branch merged in PR 62). The app loads every `story/s*/ep*/` folder, so Ep 1-5 are all readable live.

| Ep | Title | State |
|---|---|---|
| 1 | ईंटों की गली / The Lane of Bricks | v2 done, approved, all panels in. Priya's life. The user's favourite. |
| 2 | आग का किनारा / The Edge of the Fire | v2 + revision ("secret between children"), 48 pages, all panels in. Small image fixes listed in IMPROVEMENTS. |
| 3 | बची हुई आवाज़ / The Leftover Sound (v4) | **LOCKED by the user 2026-12-15** (`story/s1/ep03/PLAN-v4.md`; v2/v3 plans kept for history). Three punishments of the lac law as three acts (listen / recite / remember): 60 Hindi panels in `pages.json` (fact gate passes), sources verified (Gautama 10.56-61 p. 230, 12.4-6 p. 236 Oxford 1879 = p. 239 sacred-texts reprint, 16.8 p. 257; Āpastamba 1.3.9.6-9 p. 34; Phule 1883 via Patil 1991 vol. II p. 94; DN 2; Mahābhārata 12.39), `THINKING.md` with Recorded/Reconstruction labels and shared-universe seeds. Branch `claude/project-thread-61fv5g` (merged to main with this file), preview = `cygvfa`. **Images (status 2026-12-15):** in app now p01, p07 + 8 kept v2 pictures (p02, p04, p22, p26, p28, p30, p31, p57, p60; 9 kept in all, p04/p31 need edits). First batch checked strictly: p03, p05, p06, p08, p09, p10 FAILED and must be RE-ROLLED from the rebuilt prompts (reasons in `style/prompt-pack/ep03/EDITS.md` Round 4). **Make these reference sheets first, exactly named:** `ref-town2`, `ref-wanderer`, `ref-ghat`, `ref-square` (two of them, town2 and wanderer, already exist in the user's `s01e03-v4/ref/` folder; ghat and square are new). Do not rerun `tools/build-ep03v4-pack.py`; use `tools/ep03-prompts.py` for prompts. |
| 4 | उनका धन / Their Wealth | **v3 text written 2026-12-18** (`story/s1/ep04/PLAN-v3.md`, `THINKING.md`, `CONTINUITY.md`, 58 Hindi panels in `pages.json`, fact gate passes). Rebuilt on revised Ep 3: Punna, Bhuri, Manu 10.54-55 side by side. Awaiting the user's read on the preview and the 9 decisions in PLAN-v3 section 13. No images, no prompts yet (the old `style/prompt-pack/ep04` pack belongs to v2 and is obsolete). |
| 5 | किसकी / Whose | **v3 text written 2026-12-18** (`story/s1/ep05/PLAN-v3.md`, `THINKING.md`, `CONTINUITY.md`, 58 Hindi panels, fact gate passes). Full redesign: Revati, the mortar, the nun, the overturned pot, the road east; S1 finale. Awaiting the user's read and the decisions in PLAN-v3 section 13. No images, no prompts yet (the old `style/prompt-pack/ep05` pack is v2 and obsolete). |
| 6-25 | | Not written. Episode map in [`spine/SPINE.md`](spine/SPINE.md); S2-S4 are outlines only (`seasons/s2..s4/season.md`). "Step 8" (restructure S2-S4 with the S1 template) not done. |

### Open items
1. Ep 3 images: follow [`style/prompt-pack/ep03/README.md`](style/prompt-pack/ep03/README.md) in order. The user makes the round 1 sheets, Claude checks each, then `ref-lane-after`, then 27 panels and 16 single edits. Status and rules: [`story/PIPELINE.md`](story/PIPELINE.md) section 6. `ref-town2` is replaced by `ref-lane` and `ref-courtyard`.
2. Re-check Ep 4 and Ep 5 against the new Ep 3 and rewrite to the vision (Opus plan first): they repeat Ep 3's devices (a time frieze, Tulsi's roti on the threshold, Revati listening through an inner wall).
3. [`research/ambedkar/S1-PLAN.md`](research/ambedkar/S1-PLAN.md): source fixes F1-F6 and Babasaheb additions for S1 were proposed; approval not recorded. Done 2026-12-15: the Gautama locator now gives both paginations (Oxford 1879 first edition p. 236; the sacred-texts.com reprint p. 239).
4. S4 Sakshi death: Kilvenmani (ep 23) is provisional, user has not picked vs Sankar (ep 24).
5. Spine ep 8 note and `style/sakshi-deaths.md` row 8 still say "no Brahmin plot"; update when Ep 8 is planned (see 2.1).
6. Sakshi bible open questions (ep 10 ear notch, ep 13 rope gall, a clean final dog in ep 25).
7. Season theme tokens (`design/season-themes.json`) predate looks v4; may need updating before S2.
8. A 2026-12-07 research finding: the Ep 10 Devadasi story conflicts with Orr (Chola temple women had status and property): resolve when Ep 10 is planned.
9. Spin-offs: shared universe log (section 6).

---

## 5. File map

| Need | File |
|---|---|
| This handoff | `HANDOFF.md` |
| Decision log | [`decisions/DECISIONS.md`](decisions/DECISIONS.md), canon D1-D12 [`decisions/step-2-canon-proposals.md`](decisions/step-2-canon-proposals.md) |
| 25-episode map | [`spine/SPINE.md`](spine/SPINE.md) |
| Season 1 beats, threads between eps | [`seasons/s1/season.md`](seasons/s1/season.md), [`seasons/s1/threads.md`](seasons/s1/threads.md), [`seasons/s1/THINKING.md`](seasons/s1/THINKING.md) |
| Episode files (text, images, sources) | `story/s1/epNN/pages.json`, `episode.json`, `images.json`, `PLAN-v2.md`, `THINKING.md` |
| Ep 2 revision reasoning | [`story/s1/ep02/ANALYSIS-AND-PROPOSAL.md`](story/s1/ep02/ANALYSIS-AND-PROPOSAL.md) |
| Source registry | [`story/sources.json`](story/sources.json); rules [`style/source-rules.md`](style/source-rules.md) |
| Babasaheb research | [`research/ambedkar/`](research/ambedkar/BAWS-MAP.md) |
| Older audits | [`research/S1-AUDIT.md`](research/S1-AUDIT.md), [`research/S1-PRIMARY-CHECKS.md`](research/S1-PRIMARY-CHECKS.md), [`research/VERIFICATION.md`](research/VERIFICATION.md) |
| Craft rules | [`style/craft-bible.md`](style/craft-bible.md) (read with section 2.2 above), [`style/tone-guide.md`](style/tone-guide.md) |
| Sakshi | [`style/sakshi-bible.md`](style/sakshi-bible.md), [`style/sakshi-deaths.md`](style/sakshi-deaths.md), [`style/sakshi-fights.md`](style/sakshi-fights.md) |
| Art | [`style/season-looks.md`](style/season-looks.md), [`style/cinematography.md`](style/cinematography.md), [`style/art-direction.md`](style/art-direction.md), [`style/season-themes.md`](style/season-themes.md) |
| Prompt packs | `style/prompt-pack/epNN/README.md`, start guide [`style/prompt-pack/START.md`](style/prompt-pack/START.md), Sakshi sheets [`style/prompt-pack/SAKSHI-START.md`](style/prompt-pack/SAKSHI-START.md), looks [`style/prompt-pack/looks-v4/README.md`](style/prompt-pack/looks-v4/README.md) |
| Image fixes | [`story/s1/IMPROVEMENTS.md`](story/s1/IMPROVEMENTS.md) |
| Tools | `tools/build-epNN-pack.py`, [`tools/ingest-art.py`](tools/ingest-art.py), [`tools/fact-gate.mjs`](tools/fact-gate.mjs), [`tools/check-prompt-refs.py`](tools/check-prompt-refs.py), [`tools/make-lq.py`](tools/make-lq.py) |
| App | [`app/README.md`](app/README.md), [`app/HOSTING.md`](app/HOSTING.md), [`design/APP-DESIGN.md`](design/APP-DESIGN.md), admin `app/src/Admin.tsx` |
| First drafts (frozen) | [`originals/`](originals/README.md) |
| Plain-language notes for the user | [`series-notes/`](series-notes/00-start-here.md) |

---

## 6. Shared universe and spin-offs (later)
Spin-off series for individual figures come later, as a **shared universe** with MOOL (recurring characters, easter eggs, hidden details), released in **timeline order**: Buddha → Basavanna → Chokhamela → Kabir, Ravidas → Tukaram → Jotirao and Savitribai Phule with Fatima Sheikh → Narayana Guru, Ayyankali, Birsa Munda → Periyar → Babasaheb Ambedkar (more welcome). Same source rules; honour, not hagiography; no saviours. Log seeds in each episode's THINKING.md (a table: ep, panel, detail, links to). The log is empty so far.

---

## 7. Known out-of-date files (don't follow them over this file)
- `README.md` "Ground rules" and `PLAN.md` describe the early rebuild steps; the steps are long past.
- `style/craft-bible.md` sections 2 and 7: the "four voices" and the old Ep 1-5 beat map are superseded by section 2.2 here and by each episode's PLAN.
- `series-notes/00-start-here.md` "Where we are" says Step 0.
- `originals/` cite Dhananjay Keer: never carry those citations forward.
- Old Claude Docs/artifact links in repo files belong to the old account and may not open from a new one; the repo copies are the source of truth.


---

## 8. First message for the new account's first session (paste this)

```
Read HANDOFF.md at the root of the GitHub repo HHrisHikesHH/Mool (branch main) completely, then story/PIPELINE.md, story/s1/ep03/PLAN-v4.md and style/prompt-pack/ep03/README.md. Confirm to me in 5 lines: (1) you can read the repo and see the preview https://claude-project-thread-cygvfa-mool.gather-family.workers.dev/#/s1/3 ; (2) which standing rules you will not make me repeat; (3) the Ep 3 image status. Then connect my Mac folder ~/Downloads/s01e03-v4 (ask me to approve it; it has the new images and a ref/ folder of reference sheets), and check EVERY image in it strictly against the reference sheets and its prompt (HANDOFF 2.4 image checking rules): give me one table (panel, verdict, exact problem). Ingest only the ones that pass. Do not start Ep 4 or Ep 5.
```

Project-instructions block (section 0): still valid; item 9 (image checking) was added on 2026-12-15.
