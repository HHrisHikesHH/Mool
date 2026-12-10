# Sakshi bible: one dog across every style (v1, for approval)

Read with `style/sakshi-fights.md` (what she does), `style/sakshi-deaths.md` (when she dies) and `style/art-direction.md` (the epic look). This file decides **how she looks and feels on the page** in every season. Prompts are generated from `style/prompt-pack/sakshi-prompts.json` by `node tools/build-prompts.mjs` (see `style/prompt-pack/SAKSHI-START.md`).

Status: permanent marks, aftermath-only wounds and "she feels every emotion" are **decided** (user, 2026-12-10). Everything else here is a **proposal**. Season style words are provisional until the season-themes thread locks `style/season-themes.md`; when it lands, only the `seasons` block in `sakshi-prompts.json` changes.

## 1. The principle
A reader who cannot read one word must find her on any page: in rock line, carved stone, woodcut or a one-line wall drawing. So she is recognised by **silhouette and three marks, never by colour or rendering**. And she is not a mascot. She plays the people: what they feel, she feels in her body, one beat before or with them, and the reader feels it through her. The people stay first (deaths rule 1): she is the doorway into a feeling, never its owner.

## 2. Who she is (all eras)
An ordinary Indian village dog, the landrace now called the Indian pariah dog or INDog: "medium-sized and wedge-shaped" head, a muzzle "of equal or slightly greater length than the head", erect ears, browns "from dark to reddish-brown"; females about 46–58 cm tall (Wikipedia, "Indian pariah dog"). A dog skull of this type at Mohenjo-daro and dogs of this type at Bhimbetka are reported there but tagged "needs better source", so we treat the dog's antiquity as `inferred`, never as a fact on the Sources page.

### Silhouette key (for any style)
| Part | Rule |
|---|---|
| Frame | Square: height at the shoulder about equal to body length. Long legs: the elbow sits at or below half her height. Deep, narrow chest; tucked belly |
| Head | Wedge. Muzzle as long as the skull, narrow. Almond eyes, dark brown, steady |
| Coat | Short, plain brown, no white except the left forepaw. Shade follows the season's palette; never a breed pattern |
| Size against people | Her back reaches a man's mid-thigh |

### The three permanent marks (approved; passed mother to daughter)
| # | Mark | How to say it to ChatGPT | Why it survives every style |
|---|---|---|---|
| 1 | **Left ear folded, right ear up** | "her LEFT ear folds over and hangs down like a flap; her RIGHT ear stands upright and pricked" (lesson from test round 2: at small sizes say "flap") | Reads in pure silhouette |
| 2 | **Lean, long-legged, narrow-muzzle silhouette** | as the key above | Reads at thumbnail size and in friezes |
| 3 | **Pale left forepaw + kinked tail tip** | "her LEFT front foot is pale cream up to the wrist, like a sock; the other three feet are brown. The last part of her tail bends sharply at an angle, a crooked kinked tip, visible whether the tail is up, level or tucked" | Line styles keep it as an unfilled area and a sharp angle; colour is not needed |

**Two rules that make the marks work:**
1. **The left ear never moves; the right ear is her expression ear** (decided by the user, 2026-12-10). In every emotion the left flap stays down (it may lift a little at the base in alarm). All ear language (pricked, swivelled, flattened) is done with the right ear. This keeps the mark constant and gives her a readable face.
2. **Her left side faces the camera at the moments that matter.** In profile she faces frame-left, so the folded ear, the pale paw and the tail are all visible. In any frame that shows her whole body, all three marks must be visible; in a close-up, the ear; in a tiny frieze figure, the silhouette and the ear.

**Recognition check (add to `style/visual-guide.md` use):** shrink the picture to about 120 px wide. Can you still find her? If the ear is wrong (both up or both down) or the paw is on the wrong leg, regenerate. ChatGPT often mirrors; check left and right every time.

## 3. Sakshi in each season's art
Every season keeps the **epic weight** from the art direction (hard light, big dark masses, monumental framing, painted, never photoreal), expressed through **that season's people's art**. The marks are translated, never dropped.

| Season | Her drawing | Pale left forepaw becomes | Kinked tail becomes | Her condition across the season |
|---|---|---|---|---|
| **S1** The Construction | Red-ochre line and soot-black flat masses on grainy rock, drawn with the economy of a Bhimbetka animal; bone-white highlights; backlit | Bare rock left unpainted inside the line | One sharp angle at the end of the stroke | Pup, fed adult (Ep 1), lean (Eps 3–5) |
| **S2** The Refusals, eps 6–9 | A carved stone relief in the manner of the Sanchi and Bharhut donor railings: firm profile, rounded solid body raised from sandstone, lime wash, indigo shadows instead of black, a small saffron accent | A smooth, lighter band of polished stone at the wrist, like a carved anklet | A crisp carved angle | Fed and calm in the Sangha years; the body weathers, dust-pale |
| **S2** eps 10–12 | Bengal patua scroll: fluid brush outline, flat colour on cloth, simple ground (`tradition`) | Plain cloth left uncoloured | A brushed hook | Thinner, scarred (see ledger) |
| **S3** The Modern Battle | Kalighat bazaar painting: one bold sweeping outline that swells and thins, flat colour, plain ground; Battala woodcut cross-hatching in the shadows; newsprint grain; a red-brown accent | The one area left unhatched, plain paper | A hard angle in the outline | Wary, quick, a street dog; the most wounds |
| **S4** The Unfinished War | One continuous line drawn with a brush or finger on a rough mud or lime wall, one dark earth colour, chalk-white touches, the warm window-yellow as the only accent. Epic weight from scale and close framing; she meets our eye | A chalk-white fill, or a break in the line | A single sharp corner in the line | An ordinary healthy dog. The final dog carries **only** the three permanent marks |

**Sheets per season** (generated): one **turnaround** (five figures in a 19.5:9 row: left profile, front, three-quarter from behind showing the tail, right profile, head close-up), and two **emotion sheets** (four warm feelings, five dark ones). S1 also has the **lineage sheet** (mother and litter). S1–S3 have an **aftermath sheet** for the temporary marks. The S1 turnaround is the **identity master**: every later sheet attaches it and copies her anatomy and marks, not its painting style.

**Canvas: 19.5:9.** ChatGPT's widest canvas is 3:2 (1536 × 1024). Every Sakshi prompt asks for the whole subject inside the middle 70 percent of the height (full width), with the top and bottom 15 percent plain background, so the app can crop to 19.5:9 (1536 × 709) without cutting her.

## 4. The emotion grammar (dog body language, never human)
Built on real canine signals: the "canine ladder" by the behaviourist Kendal Shepherd (as listed by PDSA: yawning and nose licking, looking away, turning away, walking away, creeping with ears back, crouching with the tail tucked, lying down with the belly exposed, stiffening and staring, growl, snap, bite). Shame and disgust are not standard dog terms, so we draw them with the nearest real behaviour (appeasement and avoidance) and let the scene give the meaning. That is an `inferred` artistic choice.

| Feeling | Body | Right ear | Tail (kink visible) | Eyes and mouth | Camera (design bible v1) | A scene that calls for it |
|---|---|---|---|---|---|---|
| Love, trust | Leans her weight into a hand or a leg, head pressed in | Soft, relaxed sideways | Low, slow sweep | Half-closed, mouth soft | Knee height, warm, close | Ep 1, the naming |
| Calm | Lying on a threshold, chin on paws, slow breath | Relaxed, turning to sounds | Resting on the ground | Open, slow blink | Wide, steady, long hold | Ep 1, the lane at dusk |
| Joy | Loose bouncing run, play bow | Up and loose | High, wagging wide | Mouth open, tongue out | Moving wide frame | Ep 7, the Sangha gate opens to Upali |
| Hope | Head lifts, weight shifts forward, one first step | Pricked, forward | Rising from tucked to level | Fixed on the light | Light enters from the edge | Ep 14, the school door; Ep 19, the tank |
| Fear, terror | Body low, creeping or frozen, trembling, fur lifted along the back | Flattened back hard | Tucked tight under the belly | Whites of the eyes showing, nose licking | Very low, tilted, tight | Ep 2, the burning stick |
| Anger, hatred | Legs stiff, weight forward, hackles up from neck to tail, still | Hard forward | Stiff, high, quivering | Hard stare; lips lifting off the teeth; a held growl | Straight at the wrong-doer; the frame narrows | Ep 1, the man at the lane; Ep 4, the stolen bread |
| Grief | Lies pressed against the dead or their things; will not eat or leave | Flat and still | Limp on the ground | Open, unfocused, not blinking | Long still wide; the light fades | Ep 19, the lost pup; Ep 23 |
| Shame | Makes herself small: crouched, head below the shoulders, looks away, licks her lips; then walks off along the wall | Back and down | Tucked | Eyes turned away from camera | She looks away from the lens | Ep 13, the road by shadow; Ep 16, the water |
| Disgust | Turns her whole head away, nose wrinkled, backs off a step, sneezes or shakes off | Turned away | Low, still | Lips tight, nose wrinkled | Holds on the thing she avoids | Ep 19, the 108 pots poured into the tank to "purify" it (Wikipedia, "Mahad Satyagraha") |

**Hatred without revenge.** Her hatred is a held stance aimed at one act or one wrong-doer, never at a crowd or a community. She may bite a hand or a heel (fights rule); she never kills and is never shown winning by violence.

**Never humanised (hard rules):** no tears, no human smile, no raised eyebrows, no nodding or shaking her head, no standing on hind legs, no human hand gestures, no thought bubbles, no speech. She barks only when threatened. Dog-eye pages show what she sees; pictures of her use the epic eye (art direction).

## 5. Temporary marks: the ledger
**Rules (decided: aftermath only, never taking all attention):**
1. A mark comes only from a scene in the story and is tied to a documented act done to **people** in that era. The dog's scene is always `invented`; the act it echoes carries its own tag.
2. We never see the blow land. We see the aftermath: the limp, the singed fur, the healed scar, and the faces of the people around her.
3. **No close-up of a wound.** A fresh mark is shown at mid or far distance, in at most three panels of the episode; after that it becomes a thin healed scar.
4. **Never on the left ear, the left forepaw or the tail tip,** so the permanent marks stay readable. Never across her eyes.
5. At most two temporary marks on one dog at a time. Wounds are never inherited.
6. Her body after a death: shown only in eps 3, 8 and 23 (approved), whole, still, no injuries drawn. In eps 13 and 20 she is gone the next morning.

| Ep | Mark (aftermath) | Her scene (`invented`) | The people's act it echoes (tag, source) | Heals? | Status |
|---|---|---|---|---|---|
| 2 | Singed patch on the RIGHT shoulder | The burning stick sweeps past her at the fire (p25–27) | Konda pushed from the fire's ring; the hymn that ranks people (RV 10.90, `documented-text`) | Yes, by Ep 3 a darker patch | In the written Ep 2 |
| 3 | (death, body shown) | Guards the Shudra woman's doorway | Gautama 12.4–6, `documented (prescribed)` | — | Approved |
| 4 | Ribs showing; hind limp from a kick | Outside the village, takes back the bread | Manu 10.50–56: the outcastes live outside the village, dogs and donkeys their wealth, `documented (prescribed)` | Limp heals; ribs stay while she lives outside | Matches seasons/s1/ep04.md |
| 8 | (death, body shown) | Guards a monk's door when soldiers come | Rock Edict XIII; Harshacharita VI (`documented` / `tradition`) | — | Approved |
| 10 | Notch in the RIGHT ear | Driven from the monastery gate by stones, returns | The counter-revolution era (season map) | Permanent for this dog only | Proposal (S2 not rebuilt) |
| 13 | Rope gall round the neck | Tied away from the Peshwa road | AoC §2: the untouchable carried "an earthen pot hung around his neck… for holding his spit" (Ambedkar's account) | — (gone next morning) | Proposal; a visual rhyme with the pot's string |
| 14 | Cut on the brow; foreleg limp (RIGHT) | Barks at the stone-throwers on the school road; Fatima Sheikh gives her water | Savitribai Phule attacked with "stones, dung, and verbal abuse"; carried an extra sari (Mint, 2019, via Wikipedia), `tradition` until a primary account is read | Scar stays; limp heals | Matches sakshi-fights.md |
| 19 | Welts along the flank; an empty space beside her where a pup was | Drinks at the Chavdar tank; hit in the riot | Mahad, 20 Mar 1927: "A riot broke out following a rumour that Ambedkar and his followers were planning to enter a Hindu temple" (Wikipedia, "Mahad Satyagraha"), `documented` | Welts heal; the empty space is the grief | Matches sakshi-fights.md |
| 20 | (gone next morning) | Loses her place in a jail yard | Poona Pact, `documented` | — | Approved |
| 23 | (death, body shown far, among the dead; no burns drawn) | Kilvenmani hut | 25 Dec 1968, `documented (observed)` | — | Approved, provisional vs Sankar |
| 25 | None. Only the three permanent marks | Found | — | — | Proposal: reads design bible "old scars of her mother's line" as "her mother's marks, not her wounds", because wounds are not inherited (rule 5) |

Fixed in this PR: the S1 lean sheet asked for a missing front tooth. v3 replaced the Ep 3 tooth loss with her death, so the tooth is removed from `s1-prompts.json`.

## 6. The lineage: pups
1. **Mother to daughter, always female, always the same name.** Ep 1 sets it: "फिर वही नाम?" / "वही।" (p34).
2. **The name follows the ear.** The pup who is named is the one born with the folded left ear (Ep 3 p39 shows it). She also has the pale left forepaw and the kinked tail tip from birth.
3. **Siblings may carry one mark, never all three,** and may be other colours, so the reader always knows which pup carries the line.
4. **Wounds are never passed on.** Marks of the line are; marks of what was done are not.
5. **Pups appear at risings, never in a death scene** (deaths rule 5): eps 7, 9, 14, 21 and 25 per v3.
6. **Ages on the page:** newborn (eyes shut), pup (about 4 months, round belly), young adult, adult, lean, old (grey muzzle, cloudy eyes, stiff hips). Old age is shown only in a dog who dies of age (Ep 1, p33).
7. **Lineage shown once per season** (seasons/s1/threads.md, item 8): a mother and the named pup together, in that season's style.

## 7. Open questions for you
1. ~~Right ear as her expression ear~~ Decided 2026-12-10: yes, left ear fixed.
2. **The ledger's proposals** for eps 10, 13 and 25 (rope gall as a rhyme with the spit-pot string; a clean final dog).
3. **S2 split** into relief (eps 6–9) and scroll (eps 10–12) sheets, following the art direction. One extra sheet.

## Sources checked for this file (2026-12-10)
Indian pariah dog: en.wikipedia.org/wiki/Indian_pariah_dog · Canine ladder (Kendal Shepherd): pdsa.org.uk, "canine ladder of communication" · Savitribai Phule: en.wikipedia.org/wiki/Savitribai_Phule (citing Kandukuri, Mint, 11 Jan 2019) · Mahad: en.wikipedia.org/wiki/Mahad_Satyagraha · All other sources as already cited in `sakshi-deaths.md` and `art-direction.md`.
