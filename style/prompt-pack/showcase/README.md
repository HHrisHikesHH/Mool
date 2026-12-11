# Showcase images for the live theme preview (12 images: 4 style plates, 4 Sakshi turnarounds, 4 heroes)

> **Superseded 2026-12-11** by [looks v4](../looks-v4/README.md). The pictures below are kept in `app/public/art/showcase/old-v3/`.

**Upload folder (all files, same place):** `app/public/art/showcase/inbox/` on the branch `claude/project-thread-cygvfa`. **No renaming needed**: upload the images with the names ChatGPT gave them, then tell Claude "ingested". `tools/ingest-showcase.py` sorts them by the timestamp in the file name and renames them to the names in the table, in table order. Keep only one picture per step (delete rejected retries), and generate in table order. The "Save as" names below are only what each step becomes.

Make them in this order, a new ChatGPT chat for each, attaching what the file says. Check every result: LEFT ear folded, RIGHT ear up, pale LEFT front foot, kinked tail tip (ChatGPT often mirrors).

| # | Prompt file | Attach | Save as |
|---|---|---|---|
| 1 | [`style-s1.md`](style-s1.md) (new) | nothing | `style-s1.png` |
| 2 | [`sakshi-s1-turn.md`](../ready-sakshi/sakshi-s1-turn.md) | style-s1 | `sakshi-s1-turn.png` |
| 3 | [`s1-hero.md`](s1-hero.md) | sakshi-s1-turn, style-s1 | `s1-hero.png` |
| 4 | [`style-s2.md`](style-s2.md) (new) | nothing | `style-s2.png` |
| 5 | [`sakshi-s2-turn.md`](../ready-sakshi/sakshi-s2-turn.md) | sakshi-s1-turn, style-s2 | `sakshi-s2-turn.png` |
| 6 | [`s2-hero.md`](s2-hero.md) | sakshi-s1-turn, sakshi-s2-turn, style-s2 | `s2-hero.png` |
| 7 | [`style-s3.md`](style-s3.md) (new) | nothing | `style-s3.png` |
| 8 | [`sakshi-s3-turn.md`](../ready-sakshi/sakshi-s3-turn.md) | sakshi-s1-turn, style-s3 | `sakshi-s3-turn.png` |
| 9 | [`s3-hero.md`](s3-hero.md) | sakshi-s1-turn, sakshi-s3-turn, style-s3 | `s3-hero.png` |
| 10 | [`style-s4.md`](style-s4.md) (new) | nothing | `style-s4.png` |
| 11 | [`sakshi-s4-turn.md`](../ready-sakshi/sakshi-s4-turn.md) | sakshi-s1-turn, style-s4 | `sakshi-s4-turn.png` |
| 12 | [`s4-hero.md`](s4-hero.md) | sakshi-s1-turn, sakshi-s4-turn, style-s4 | `s4-hero.png` |

The old `plates/style.png` is the earlier sepia and bronze oil-wash look, not today's ochre rock-wall line, so S1 gets its own style plate like the other seasons. Each season is a block of (style plate, turnaround, hero); do them in order.
