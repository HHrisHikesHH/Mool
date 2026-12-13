# Source rules (standing, from 2026-12-12)

MOOL is a source-grounded, intellectual project. A weak citation costs more credibility than a missing one.

1. **Never cite Wikipedia** (or any encyclopedia, blog or AI summary), not even "via". Use it only to find the real source, then read that source.
2. **Never ship "unverified", "original not read", "to be checked" or similar in a reader-facing note.** If a claim cannot be checked against the source itself, rewrite or soften the story text and the note, or cut the claim.
3. **Check every claim against the primary or scholarly source itself**: the Rigveda text and a scholarly translation (Jamison & Brereton 2014 is the translation of record; Griffith is only a second translation), the excavation report, the paper.
4. **Every reference carries a locator**: book, edition, page, and paragraph, verse or section. Add an exact online link where one exists (archive.org item, PMC/PubMed/DOI page, sacred-texts verse page, Cologne dictionary entry). In `pages.json` a source is `{ "id", "loc", "url"? }`; a bare id is rejected by the fact gate.
5. **Keep working remarks out of reader notes** ("not yet read", "to do", "via Wikipedia"). Notes say what the evidence is, who says it, and what is our invention.
6. **Distinguish** documented-text / documented-observed / inferred / invented / tradition; a story detail that no source supports is tagged `invented`, never dressed as fact.
7. `node tools/fact-gate.mjs story/s1/epNN` enforces rules 1, 2 and 4 (banned wording, missing locator, unknown id).
