# Ep 4 and Ep 5 pictures: start here

Everything below is generated from the shot records (`story/s1/ep04/shots.md`, `story/s1/ep05/shots.md`) and the place plans (`story/s1/ep04/world/`, `story/s1/ep05/world/`). Never hand-edit a prompt: change the record or the plan and rebuild.

## Order of work
1. **Ep 4 sheets, round 1** (`style/prompt-pack/ep04/README.md`): ref-sakshi4, ref-cast4, ref-young4, ref-ground4, ref-lane4. Send each one back for a strict check before going on.
2. **Ep 4 sheets, round 2**: ref-gate4 (it attaches the approved ref-ground4).
3. **Ep 5 sheets** (`style/prompt-pack/ep05/README.md`): ref-cast5 (attaches ref-cast4), ref-house5, ref-road5 (attaches ref-ground4), then ref-front5 (attaches ref-house5).
4. When a sheet passes, its `status:` in the episode's `world/sheets.md` becomes `approved`. Then rebuild the panel prompts without `--allow-pending` (below). A panel prompt is final only when that build succeeds with no warnings.
5. **Panels**, in README order. Each one: new ChatGPT chat, the attachments in the order given (never more than 4), paste the whole block, save under the name given.
6. Every picture comes back for QA against `story/s1/epNN/qa/pNN.md` and the storyboard map (`story/s1/epNN/storyboard.html`) before it goes into the app. At most one edit per picture; otherwise re-roll.

## Rebuild
```
python3 tools/shotcheck.py s1e04 && python3 tools/shotcheck.py s1e05
python3 tools/build-sheets.py s1e04 && python3 tools/build-sheets.py s1e05
python3 tools/build-prompt.py s1e04 && python3 tools/build-prompt.py s1e05      # add --allow-pending only for drafts
python3 tools/qa-make.py s1e04 && python3 tools/qa-make.py s1e05
python3 tools/storyboard.py s1e04 && python3 tools/storyboard.py s1e05
python3 tools/prompt-index.py s1e04 && python3 tools/prompt-index.py s1e05
python3 tools/check-prompt-refs.py
```

## Colour rule (checked in every prompt)
- Ep 4: no red at all except the lac bangles on the child's wrist in p58. Fire and lamps are amber gold.
- Ep 5: the bride's lac bangles until p16 (and in the brass bowl at p20); from p31 only the nun's dull ochre-red robe. Nothing else is red.

## Old prompts
`style/prompt-pack/ep04/old-v2/` and `style/prompt-pack/ep05/old-v2/` hold the hand-written v2 packs. The v3 story replaced them; do not use them.
