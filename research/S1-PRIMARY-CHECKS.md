# Season 1 primary-text checks (Step 5e)

Follow-up to `S1-AUDIT.md`. Goal: close the "unchecked" items. Method: public-domain translations read through mirrors (a fetch tool that summarises pages), plus scans where reachable. **Still not possible from this environment:** sacred-texts.com is blocked, the archive.org scan text is truncated after about 120,000 characters (Beal's Xuanzang section did not load), and Olivelle, Jamison/Brereton, Kenoyer and Ratnagar are in copyright and not online. Anything depending on those stays open.

## Checked and closed
| Item | Result | Source |
|---|---|---|
| Manu 4.80 | Bühler: a twice-born must not give a Shudra advice, leftovers or consecrated food, nor teach him the *sacred law* (dharma) or impose a penance. **It is not a Veda-hearing ban.** Use Gautama 12.4–6 for that | [swaveda Manu 4](https://www.swaveda.com/texts/manusmriti/4/) (credits Bühler 1886, SBE 25) |
| Manu 2.31 | Naming rule (confirmed again) | [2.31](https://enjoylearningsanskrit.com/scriptures/manu-smriti/chapter-2/verse-31) |
| Cowell, Charvaka verses | **Confirmed:** "all the obscene rites for the queen commanded in the Asvamedha, / These were invented by buffoons … while the eating of flesh was … commanded by night-prowling demons"; and "The three authors of the Vedas were buffoons, knaves, and demons". "Idle prattle of knaves" is not in Cowell. This **resolves audit B3's open question: the Ashvamedha link is in the source**, as Charvaka's polemic | [Gutenberg 34125](https://gutenberg.org/cache/epub/34125/pg34125-images.html) |
| BU 3.2.13 | Müller: Yajnavalkya and Artabhaga discuss in private; "a man becomes good by good work, and bad by bad work". Supports the karma scene's textual root | [Müller, Upanishads II](https://www.universalfreemasonry.org/en/library/the-upanishads-part-II/brihadâranyaka-upanishad-III-2) |
| RV 10.117 (Griffith) | v.4 "No friend is he who to his friend and comrade who comes imploring food, will offer nothing"; v.5 "Let the rich satisfy the poor implorer"; v.6 "The foolish man wins food with fruitless labour … All guilt is he who eats with no partaker". The bible's wording ("guest departs ungiven") is **not** in the hymn | [Griffith via Wikisource mirror](https://kwx.liehendr.com/content/wikisource_en_all_maxi_2022-09/A/The_Rig_Veda/Mandala_10/Hymn_117) |
| RV 10.90 (Griffith) | v.11 is the *question* ("how many portions"); the caste line "The Brahman was his mouth, of both his arms was the Rajanya made" is **v.12**; v.13 is the moon, sun, Indra, Agni. Cite 10.90.12 for the quote | [Griffith via Wikisource mirror](https://kwx.liehendr.com/content/wikisource_en_all_maxi_2022-09/A/The_Rig_Veda/Mandala_10/Hymn_90) |
| Draupadi, Sabha Parva (Ganguli, vulgate numbering) | Her question is in **Sections LXVI–LXVIII**, not "67–72": "whom he hath lost first, himself, or me" (LXVI), and she asks the kings to say whether she is "won or unwon" (LXVIII). Bhishma: "the course of morality is subtle", he cannot answer "with certitude", and defers to Yudhishthira. Vidura urges an answer (LXVI). Dhritarashtra offers boons (LXX); she frees Yudhishthira, then her other husbands, and refuses a third boon. Her question is therefore answered by Dhritarashtra's boons, not by any argument: the epic does not leave her *enslaved*, so "never answered" must mean the **legal question** | [Ganguli LXVI](https://www.ibiblio.org/sripedia/ebooks/mb/m02/m02066.htm), [LXVIII](https://www.ibiblio.org/sripedia/ebooks/mb/m02/m02067.htm), [LXX](https://www.ibiblio.org/sripedia/ebooks/mb/m02/m02069.htm) |
| Vikarna | Confirmed by two sources that he protests, Karna rebukes him, and the elders stay silent ([Wikipedia: Vikarna](https://en.wikipedia.org/wiki/Vikarna); Sabha Parva adhyaya 68 verse 31 is Karna speaking, [vedapath](https://vedapath.app/en/mahabharata/sabha-parva/68/31)). Exact Ganguli section for Vikarna's own speech not located. Edition used (vulgate or critical) not confirmed | as listed |
| Faxian | "When they enter the gate of a city or a market-place, they strike a piece of wood to make themselves known" ([ch. XVI](https://books.lakdiva.org.lk/fahsin/c16.html)). Wording looks like Legge's 1886 translation, but the page names no translator. Cite "Faxian, c. 399–414 CE" and name the edition only after a catalogue check |

## Still open (cannot be closed from here)
| Item | Why | Where to get it |
|---|---|---|
| Xuanzang on untouchables (marked houses, left side, any bell) | Beal's scan text did not load past the first 120,000 characters; Watters not reached | Beal, *Si-Yu-Ki* Book II "Castes"; Watters, *On Yuan Chwang's Travels*, vol. 1 |
| Al-Biruni chapter numbers | not reached | Sachau 1888 |
| Olivelle on BU 3.6 and 3.8, Gautama, Manu | copyright | library copy |
| Jamison/Brereton on RV 10.90 and 10.117 | copyright | library copy |
| Critical edition of the Mahabharata (Sabha Parva) | not online here; vulgate numbers used above | BORI critical edition |
| Valmiki 7.43 (washerman or gossip) | not reached | Baroda critical edition |
| Manu 2.213–214 | not reached | Bühler |
| Kenoyer, Ratnagar, Possehl, Narasimhan (ancestry by caste), page ranges | copyright or not reached | libraries; Narasimhan supplement is free on *Science* |

## Changes in this PR
Small edits in `seasons/s1/ep02–ep05.md` closing the items above. No story text.
