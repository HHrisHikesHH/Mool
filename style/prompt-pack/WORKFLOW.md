# Image workflow: references first, leaves last (from 2026-12-11)

Every prompt pack (season showcase, a season's sheets, an episode's panels) is planned as a dependency graph before any image is made.

1. **Plan the references up front.** For each pack, list every image other prompts will attach: style plates, Sakshi sheets, character sheets, location sheets. A prompt may only attach images that come earlier in the pack (or from an earlier pack).
2. **Order by dependency.** `tools/packorder.py` sorts each pack: references first, by tier (an image comes after everything it attaches) and then by how many prompts use it; leaves (images nobody attaches, such as panels) last. The order is saved in the pack's `manifest.json` and shown in its README with a "Name it?" column.
3. **Packs go in the same order.** Series references (S1 Sakshi identity master, season plates) → season references (Sakshi turnaround per season, recurring people and places) → episode references (that episode's new people and places) → episode panels.
4. **You rename only references,** exactly as the README says. Leaves keep ChatGPT's names.
5. **Ingest from any folder.** Give Claude the folder (on your Mac or the repo inbox). `tools/ingest-pack.py --pack <pack> --from <folder>` puts named files in place and matches unnamed ones to the remaining rows by generation time (the time ChatGPT writes into the PNG), so make leaves in table order and delete rejected retries.
6. **Claude reviews** each image against its prompt (Sakshi's marks, the Camera line, the season look) before it goes live on the preview.

Packs using this so far: [`looks-v4`](looks-v4/README.md). New packs (episode panels) must be built with `packorder.plan()` so they get a manifest.
