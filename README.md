# MŪL — Root. Origin.

*Propaganda against propaganda.* A story of 5,000 years of Indian civilisation and how caste was built, told from primary sources, with the force of an epic.

This repo is the **story base**: the single versioned source of truth for the spine, episodes, research, style, and (later) the finished story text and the reading app.

> **New Claude session or new account? Read [`HANDOFF.md`](HANDOFF.md) first.** It holds the vision, every standing rule, the current state and a file map, and it wins over older files.

## Current phase
Season 1 is being written and illustrated (Ep 1-2 done, Ep 3 being rebuilt). Live status: [`HANDOFF.md`](HANDOFF.md) section 4. The early rebuild steps are in [`PLAN.md`](PLAN.md) (done).

## Ground rules
- Everything free except ChatGPT image generation (user has ChatGPT Go).
- Medium for now: **reading app only**. Video and other media are revisited later.
- Language: story base in English, reading text **Hindi first**, English later.
- Audience: Bahujan readers first, everyone welcome.
- Every scene is tagged `documented`, `inferred`, or `invented`. Emotion leads; sources make it hit harder, never softer.
- Sakshi is an ordinary, non-magical dog lineage and a **fighter**, not a passive witness. The final reveal (the last dog found by a girl also named Sakshi) is never shown early.

## The thinking behind the stories
For each episode and season: what it set out to convey, who the characters are and why, where it came from, and what is recorded versus reconstructed. Template: [`story/THINKING-TEMPLATE.md`](story/THINKING-TEMPLATE.md).
- Season 1: [`seasons/s1/THINKING.md`](seasons/s1/THINKING.md)
- Ep 1, *ईंटों की गली*: [`story/s1/ep01/THINKING.md`](story/s1/ep01/THINKING.md)
- Ep 2, *आग का किनारा*: [`story/s1/ep02/THINKING.md`](story/s1/ep02/THINKING.md)

## Structure
| Folder | What lives there |
|---|---|
| `series-notes/` | **Plain-language notes for you.** Start with `00-start-here.md` |
| `decisions/` | Decision log: what was decided, when, why |
| `originals/` | Frozen conversions of the first drafts |
| `spine/` | The locked skeleton (v2), Sakshi, story rules |
| `seasons/s1..s4/` | One file per episode, plus a season overview |
| `research/` | Source library, gap list, unknown figures, fact-fix log |
| `style/` | Tone guide, visual guide, ChatGPT prompt pack, character sheets, [source rules](style/source-rules.md) |
| `story/hi/`, `story/en/` | Finished reading text (later) |
| `app/` | The reading app (later, own stack) |

## How changes are tracked
One topic per branch, one PR per step, merged only after your approval. Each merge adds a plain line to `series-notes/changelog.md`.
