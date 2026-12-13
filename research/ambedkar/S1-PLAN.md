# Season 1: what Ambedkar's writings (and the other sources we now hold) can add

Status: **PLAN for approval. No episode text changed.** Companion to `BAWS-MAP.md` (page-level quotes) and `STORY-IDEAS.md`.

## Answer to "is there something we can add in Season 1?"

**Yes. Nothing from Ambedkar is in Season 1 yet** (no S1 file or source entry mentions him). Ep 1–3 are written; Ep 4–5 are still first-pass drafts in the old multi-voice style and are due a rewrite anyway. So the cheapest, safest additions go into the sources panels and a few teller lines; the larger ones go into the Ep 4–5 rewrites.

Rule used throughout: his *arguments* are shown as **"Babasaheb's reading"**; only what he quotes or records is shown as documented. Hindi text quotes his English through a translation, with the English original and the page in the sources panel.

## Fix-ups we owe regardless (source hygiene, found while checking)

| # | Where | Problem | Fix |
|---|---|---|---|
| F1 | Ep 4 `episode.json` header | Dates read "लगभग 200 ई.पू.–200 ई."; Olivelle 2005 p. 25 gives the 2nd–3rd century CE (already used on the season wall) | Change to Olivelle's range |
| F2 | Ep 4 sources note | Fa-Hien note says "we have not read his text except this page": banned wording. We now hold Legge 1886 | Cite Legge, *A Record of Buddhistic Kingdoms* (1886), ch. XIII "Customs of Mid-India", **p. 43**: Chandalas "live apart from others", strike a piece of wood at the gate "so that men know and avoid them". Register as `fahien-legge1886` with the page |
| F3 | `sources.json` `manu-buhler1886` | Says "read on online mirrors" | Replace by our own copy, with pages: Bühler SBE 25 **p. 302** (VIII.270–272), **p. 326** (VIII.413–416), **p. 414** (X.51–54); Olivelle 2005 **p. 182** (8.270–272), **p. 210** (10.51–54) |
| F4 | `sources.json` `gautama-buhler1879` | Cites **p. 239** (online mirror). In the copy you gave us, Gautama XII.4–7 is on **p. 236** | Check against your copy and use its page, or state the edition |
| F6 | Ep 2 header and season wall | Both say 1500–1000 BCE. Jamison & Brereton (Intro, §I.B, pp. 5–7, read 2026-12-13 on archive.org) say the hymns were composed "within the period 1400-1000 BCE", and "the latest portions" are "not likely to be very much earlier than 1200-1000 BCE". The Purusha Sukta is in the latest layer | Header: "ऋग्वेद, लगभग 1400–1000 ई.पू.; यह सूक्त सबसे बाद की परत, लगभग 1200–1000"; wall label 1400–1000 |
| F5 | Ep 3 `p41` honest panel | Uses Olivelle 1999 intro; fine, but no Ambedkar | See A2 below |

## A. Notes only (no story change; lowest risk)

| # | Ep | Add to the sources panel | Source |
|---|---|---|---|
| A1 | 2 | One note: "Babasaheb Ambedkar argued the *Purusha Sukta* is a late addition: 'That it is a late production is the opinion of all scholars' (vol. 7 p. 134; 'an addition to the Rig Veda made at a later stage', p. 139). Jamison & Brereton place Mandala X as the youngest layer." Label: **Babasaheb's reading, consistent with J&B** | BAWS vol. 7 pp. 134, 139; J&B 2014 (already in registry) |
| A2 | 3 | One note on the honest panel (p41): Gautama's rule is the first of a line that Manu carries on. "Babasaheb Ambedkar called this the one place in world religion where the common man is denied knowledge: 'Manu is the only devine law giver who has denied the common man the right to knowledge' (vol. 3 p. 43)." The *written* word "illeteracy has become the destiny of the low class many" is his bridge from the Veda ban to the loss of reading itself | BAWS vol. 3 p. 43; vol. 7 p. 49 (he quotes Gautama XII.4–6 as Bühler has it) |
| A3 | 1 | Optional: one note after the "no outright invasion" line: "Babasaheb read the hymns and found 'no evidence in the Vedas of any invasion' (vol. 7 p. 85). Genetics (Narasimhan 2019) points to *migration* in the 2nd millennium BCE; both are on the table." | BAWS 7 p. 85; `narasimhan2019` |

## B. Small story edits (a teller line or a panel; needs your approval each)

| # | Ep | Idea | Tag |
|---|---|---|---|
| B1 | 3 | Do **not** name Ambedkar in the story panels: a time jump would spoil the ring. Ambedkar goes only in the sources panel (A2). | none |
| B2 | 2 | The "doubt" idea: when the child of the singer asks which hymn names the four brothers, the elders cannot place it in the older hymns they know. **One quiet panel**, no debate. Needs J&B X.90 and Ambedkar 7 p. 134 as its note. | `inferred` |

I recommend **A1–A3 now, B1 as written (no story change), B2 optional**. The story you already like stays untouched.

## C. Where Season 1 gains most: the Ep 4 and Ep 5 rewrites

These two are still first drafts. When we rewrite them the Ep 1–3 way (plan, then pack), I propose:

**Ep 4, The Law.** Keep the one-village shape; build the climax on the primary verses:
- **"Their wealth shall be dogs and donkeys."** Manu 10.51–52 (Bühler p. 414; Olivelle p. 210; Ambedkar quotes it, vol. 7 p. 200). A scene in which the law is *read aloud* and the dog is counted as property; Sakshi stays when people are told to go outside. **D** for the verse, **V** for the scene.
- **Hot oil** (Manu 8.272, Bühler p. 302, Olivelle p. 182) and **"who can set him free from it?"** (8.414, Bühler p. 326) as two of the *rules read aloud*, never carried out, same discipline as Ep 3 (a drop of lac, no body harmed).
- **Fa-Hien** (Legge p. 43) for the "strike a piece of wood" detail already in the draft; re-date the episode to Olivelle (F1).
- Ambedkar's compilation (vol. 7 pp. 46–62) is the **map**, not a scene: it tells us which verses exist, and Bühler/Olivelle are what the story cites.
- Teller's honest panel: "Babasaheb dated this book to after 185 BCE; Olivelle puts it in the 2nd–3rd century CE" (vol. 3 p. 240; Olivelle p. 25). One panel, both dates.

**Ep 5, What They Did to Women.** Keep Gargi and Maitreyi (BU 3.6, 3.8, 2.4). Add:
- **Gargi/Maitreyi as Ambedkar's evidence**: vol. 3 p. 432 names exactly this pair as proof of women's standing "in pre-Manu's time". Put this in the sources panel, not the story.
- **The ledger voice**: Ambedkar's 1916 reasoning (vol. 1 pp. 10–12): a caste that must stay closed has a "surplus woman": burn her or enforce widowhood. One elder says it in plain household terms ("what is to be done with her?"). This is the sharpest *system-is-the-villain* beat we have. **Label strictly as Babasaheb's argument, not as a record of a village**; tag `inferred`.
- **Manu on women** (8.416 "a wife, a son, and a slave... no property", Bühler p. 326; 5.154 "constantly worshipped as a god", quoted in vol. 3 p. 432) as the law the elder consults. Pair with Ep 4's "wealth" line so Ep 5 *opens* where Ep 4 ends.

## D. Setups across the season (continuity)

- Ep 3 ends on a young dog walking toward the smoke outside town; Ep 4 can open with the law that counts such a dog as a person's *wealth* (10.51), which is the next link in the chain.
- S1 as a whole then reads: *knowledge withheld (3) → a person priced (4) → a woman's mind and body priced (5)*, each with a source Ambedkar himself linked: the Veda-ban → Manu → women (vol. 3 pp. 43, 431–32).

## E. Not for Season 1 (parked, with reasons)

- His **"Shudras were Kshatriyas / only three varnas"** thesis (vol. 7 chs. VII–VIII): his own argument, contested; put only in a note if Ep 2 ever needs it.
- His **Pushyamitra thesis** belongs to Ep 8 (Season 2).
- **Vol. 14** (OCR finished, 1,420 pages): it is the **Hindu Code Bill** debates, 1947–1951, and his resignation statement (10 Oct 1951, part II, "Annexure I"). Season 4 (Ep 23), not S1.

## Decisions for you

1. Approve **F1–F4** (pure source fixes) and **A1–A3** (notes only)? I'd do them in one small PR.
2. **B2** (the one quiet "doubt" panel in Ep 2): yes or leave Ep 2 alone?
3. Start the **Ep 4 plan** (it builds on idea 2 in `STORY-IDEAS.md`), then Ep 5?
