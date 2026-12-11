# MOOL season themes v1: research, fonts, colours, slow change (PROPOSED 2026-12-10)

Builds on design bible v1 (https://claude.ai/artifact/31fNt2WkAXn7GfwcLgtMgU), `style/art-direction.md` and `style/craft-bible.md`. Tokens the app reads: `design/season-themes.json`. Specimens: `style/season-themes/`.

**Status:** proposed. The user approves the four themes after seeing them live (preview thread). Nothing already decided in the design bible is changed here; where research suggests a change, it is listed under "Changes for you to approve" below.

Tags: **documented** (a source says so, checked), **inferred** (our reasoning from sources), **tradition** (community memory, thin written record), **design** (our choice, no claim about history).

---

## Changes for you to approve

| # | Bible v1 said | This proposes | Why |
|---|---|---|---|
| 1 | S3 movement blue from **ep 17** | From **ep 21** (after 1942), strongest in ep 22 | The earliest sourced blue is the Scheduled Castes Federation flag of 1942, "blue in colour and had an Ashok Chakra in the centre", later carried by the RPI (1956) (S. R. Darapuri via PTI, Business Standard, 15 Apr 2018). Nothing found ties a blue to 1913–1923 (ep 17). Ep 17 keeps its own change: the paper turns fresh (Mooknayak, 1920) |
| 2 | Speaker names in accent colour | Speaker names in a darker "accent ink" in S1, S4; indigo in S2 | Ochre on bone measured 4.42:1 and saffron on lime 1.71:1, below the 4.5:1 needed for small text |
| 3 | S1 caption border #b0452c | Border #c4593b (lighter ochre); accent #b0452c kept for fills and art | #b0452c on the dark clay slab is 2.85:1, too faint to read as an edge |
| 4 | S2 / S3 / S4 fonts "test first" | S2 Tiro Devanagari Hindi + Eczar; S3 Rozha One + Martel + Palanquin Dark; S4 Hind + Yatra One | Tested below |

---

## 1. Provenance: is each tradition the people's art?

Rule (art-direction.md): who made it, who it was for, how we know. Court or priestly art is out. Re-checked 2026-12-10 where marked; the rest stands on the 2026-12-08 checks in art-direction.md.

| Season | Tradition | Makers / users | Tag | Re-check today |
|---|---|---|---|---|
| S1 | Harappan painted pottery (black on red slip, intersecting circles) | Pottery from ordinary contexts; the specific potters are unknown | documented (motif), inferred (makers were craft workers) | harappa.com, "Painted pot sherds" (Kenoyer 2023 caption): confirms "black paint and red slip", interlocking circles. Does not say who made it |
| S1 | Bhimbetka rock paintings | Hunter-gatherer, later farming and herding groups | documented | Not re-read; art-direction.md (Wikipedia, UNESCO). Note: Bhimbetka is in central India, not the Indus; used as the subcontinent's people's earliest art, not as Indus art |
| S1 | Clay toys and figurines | Indus households and craftspeople | documented | Not re-read (harappa.com "Toys of the Indus Valley") |
| S2 | Sanchi / Bharhut reliefs (eps 6–9) | Hundreds of donors, monastic and lay, including merchants and a householder's wife; carving by guild artisans (the "ivory workers of Vidisha"). Some panels are royal gifts, and one Sanchi gateway names Ananda, foreman of artisans (*āvesani*) of the Satavahana king Siri Satakarni | documented, **mixed patronage** | Sahapedia, "Donative Epigraphy in Ancient South Asia"; Würzburg Indoskript entry 95. Rule kept: use only common-life panels (villagers, animals, trees), never royal processions |
| S2 | Handloom cloth (eps 11–12) | Kabir a weaver, Ravidas a leatherworker | tradition (life stories) | Not re-read |
| S2 | Scroll showmen / patuas (eps 10–12) | Bengal patuas are Hindu and Muslim, outside caste rank. **New:** scroll-showing itself is attested in the 7th century: Bana's *Harshacharita* mentions artists exhibiting scrolls of Yama's punishments | documented (7th-c. scroll showing), tradition (Bengal lineage) | UCLA South Asia, "Pats: Bengali scroll paintings". This strengthens the scroll for ep 10 (300–1200) |
| S3 | Kalighat painting | Patuas, "members of an artisan community from West Bengal", cheap works for a mass market and pilgrims, 1830s–1930s | documented | V&A, "Kalighat painting". **Caution:** the V&A does not say the works satirise the babu; that claim and Kramrisch's "low-caste" quote come from Wikipedia only (secondary). Keep "the powerful drawn small" as a design choice, tagged inferred |
| S3 | Battala woodcuts | Metalworking castes, cheap prints | documented | Not re-read |
| S3 | Movement press (*Mooknayak* 1920, *Bahishkrit Bharat* 1927) | Ambedkar's own papers | documented | Not re-read |
| S3 | Sohrai / Khovar (ep 15 Birsa thread) | Adivasi women of Hazaribagh | documented | Not re-read |
| S4 | Godna (Dalit Dusadh women, 1970s), Warli, Pardhan Gond | Living Dalit and Adivasi communities | documented | Not re-read. Living-tradition rule stands: our own patterns, credited, no artist names in prompts |
| S4 | Painted wall strip (caption) | Village wall writing and painted slogans | **inferred, unsourced** | No source checked. It is an everyday sight, but if we credit it on the "How we know" page we need one |

Sources: Business Standard / PTI, "How colour blue got associated with Ambedkar" (2018); Sahapedia, "Donative Epigraphy in Ancient South Asia"; Universität Würzburg, Indoskript, "Sanchi torana inscription of Ananda"; UCLA Center for India and South Asia, "Pats"; V&A, "Kalighat painting"; harappa.com, "Painted pot sherds". All secondary.

---

## 2. Fonts (tested on real Ep 1 lines)

**Method:** 27 free Google Fonts with Devanagari, rendered in Chromium on each season's caption and bubble material at phone size (16 px caption, 17 px bubble). Lines: Ep 1 p43 narration ("शहर सिकुड़ने लगा… ख़ाली घरों की ईंटें…": nukta, chandrabindu), p19 speech ("मिट्टी… समुद्र… माँगेगा": conjuncts), and a stress line (शूद्र · ब्राह्मण · क्षत्रिय · द्विज · कृष्ण · 1920 · ई.पू.). Candidate sheets: `style/season-themes/candidates-s1..s4.png`. Locked pairs: `locked-specimen.png`.

| Season | Narration (caption) | Speech (bubble) | Display / titles | Why |
|---|---|---|---|---|
| S1 | **Kadwa** 400 | **Kalam** 400 | Kadwa 700 | Already live and read well; Kadwa is steady and slightly blocky like carved clay, Kalam is a hand. Gotu and Amita looked striking but broke rhythm at 16 px |
| S2 | **Tiro Devanagari Hindi** 400 | **Eczar** 400 | Tiro | Tiro has the cut, classical stroke of an inscription; Eczar is calm and distinct from S1's hand. Jaini Purva was too small and dense |
| S3 | **Martel** 400 | **Palanquin Dark** 500 | **Rozha One** | Martel is a newspaper body serif; Palanquin Dark has the punch of comic-strip lettering; Rozha One is a true masthead face |
| S4 | **Hind** 400 | **Yatra One** | Yatra One | Hind is the plain sans of today's print and phones; Yatra One reads as brush lettering on a wall. Tillana was too thin at phone size |

All nine are SIL Open Font License (OFL.txt present in google/fonts/ofl for each, checked). One Google Fonts URL loads all of them (in the JSON).

---

## 3. Colours and contrast

WCAG 2.x ratios, measured. Body text needs 4.5:1, large titles and UI edges 3:1.

| Season | Pair | Ratio | Result |
|---|---|---|---|
| S1 | caption bone #efe3c8 on clay #2b1f17 | 12.6 | pass |
| S1 | bubble #1a120c on bone #efe3c8 | 14.5 | pass |
| S1 | speaker label ochre-ink #963a23 on bone | 5.6 | pass (was 4.4 with #b0452c) |
| S1 | caption border #c4593b on clay | 3.7 | pass (was 2.9) |
| S2 | caption #1e2236 on lime slab #d9d2bd | 10.4 | pass |
| S2 | bubble #1a120c on #e6e0cf | 14.0 | pass |
| S2 | speaker label indigo #3b4a7a on #e6e0cf | 6.5 | pass (saffron was 1.7) |
| S2 | muted text #474b5e on sandstone | 4.7 | pass |
| S3 | ink #14120f on newsprint #e3dcc4 | 13.6 | pass |
| S3 | red-brown #8a3b22 on newsprint | 5.6 | pass |
| S3 | movement blue #2f56a8 on caption paper #e8e2cd | 5.4 | pass. **Never on black** (2.7) |
| S4 | caption #2a1708 on chalk #f3e3b8 | 13.5 | pass |
| S4 | speaker label #8a5410 on #f6ecd0 | 5.3 | pass |
| S4 | warm window #e8b04a on chalk | 1.5 | decorative underline only, never text |

Rules that follow: accents are fills and art, not small text; S4 has no text straight on the mud wall (3.5:1), only on the chalk strip; saffron (S2) and window yellow (S4) appear on dark grounds or as fills.

**Movement blue #2f56a8:** kept from the bible. No official hex exists for the 1942 flag (the source gives only "blue"); this is a design choice in the royal-blue range of today's Ambedkarite flags and statues, tagged design.

---

## 4. Slow change inside each season (the app tells the story)

Driven by `evolution.byEpisode` in the JSON, so the app needs one number or two per episode.

| Season | Change | Episode by episode | Story reason |
|---|---|---|---|
| S1 | The wall weathers: pigment flakes from frame, captions and ground; ochre fades | 1: fresh · 2: 0.15 · 3: 0.35 · 4: 0.6 · 5: 0.85 | The city's decay and the hardening of rank are felt, never explained. The crooked brick appears once, in ep 1 |
| S2 | Plaster crazes as faiths are absorbed or refused; then the ground becomes cloth | 6–9: crazing grows · 10: caption becomes a scroll, cloth fades in · 11: all cloth · 12: weave tightens | Stone is the empty-seat age; cloth is the weavers' and leatherworkers' age |
| S3 | Paper yellows, then a fresh print run; then blue | 13–16: yellowing · 17: fresh paper (*Mooknayak*) · 18–20: ages slowly · 21: blue enters · 22: blue at full | The movement starts printing its own word; the blue arrives when the movement takes it, not before |
| S4 | The mud wall is painted over, one layer per episode | 23: one layer (Godna-style lines) · 24: two (white dance circle on mud) · 25: back to almost bare wall, the warm window lit | Each age paints over the last; today is unfinished |

S4 ornaments per episode are a design proposal (Godna in ep 23 because it began among Dalit women in the 1970s; the dance circle in ep 24 because it is painted on mud walls). Easy to change.

---

## 5. Notes for the build

- Fonts load from Google Fonts; preload the current season's two faces only.
- Speaker label size 11 px bold, in the season's `bubble.speakerLabel`.
- `prefers-reduced-motion`: every motion becomes a 200 ms fade.
- No sound, ever.
- Season names in the JSON are placeholders until the user names them.
