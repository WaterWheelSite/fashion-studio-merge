# Game Profile — Fashion Studio Merge: The Threads of Memory

Schema: `schemas/game-profile.schema.json` (skill template `templates/game-profile-template.md`).
Profile version: 1.0 · Status: approved at design level (design package complete; build verification HOLD) · Date: 2026-12-30.

## Identity

- **Working title:** Fashion Studio Merge — The Threads of Memory
- **One-line concept:** A 2.5D story-driven creative merge-puzzle adventure in which Mira, an apprentice designer in the city of Veloria, combines fashion materials whose "aura" colours follow a simple Weave Law to rediscover lost patterns, fulfil 24 memory-blueprint commissions for the city's people, and bring colour back during the Grey Season.
- **Source material / reference:** the user's game idea "Fashion Studio Merge — The Threads of Memory" (`FACT-USER`, 2026-12-30). The idea supplied the premise, Mira, Veloria, the Grey Season, the merge-and-discover concept, the four chapter titles, the Retired Pilot, Lonely Musician, Forgotten Queen and Little Inventor examples, the 2.5D visual direction and the closing line "Every thread has a story. Every outfit has a personality."
- **Profile version:** 1.0
- **Status:** in design (complete Standard-preset design and implementation plan)

## Experience

- **Player fantasy:** "I am a designer who can read the colours of a person's memory and weave them back into cloth — and my studio is bringing a grey city back to life."
- **Player promise:** every outfit I make is a puzzle and a story: I read a customer's memory brief, deduce which aura colours their garment and accessory must carry, experiment with materials whose colours combine by a clear law, feel the "aha" when the right pair blooms into a new piece, and watch the customer's colour return on a fashion-show reveal.
- **Core action:** choose two fashion items and **Weave** them on the Loom Bench; the result is a new item whose aura colours are the union of its ingredients (when a recipe exists), then dress the customer's blueprint on the Mannequin (garment + accessory + keepsake) and **Present Outfit**.
- **Core rule (the Weave Law):** every item carries 0, 1 or 2 aura colours from seven auras (Sky, Ember, Bloom, Tide, Melody, Crown, Spark); a valid weave combines two different items of matching needle-shapes (Blend: cloth + cloth; Tailor: cloth + trim; Adorn: trim + trim; Scarf: cloth + keepsake) and the result carries exactly the union of both auras, never more than two. Grey items carry no aura: grey cloth or thread can be "rekindled" by pairing it with one coloured item, which becomes the result's aura. An item paired with itself is a knot, not a seam. A blueprint socket accepts only the exact kind and the exact aura set it asks for.
- **Core loop (action → feedback → consequence → next decision):** drag two items onto the Loom pins → press Weave → threads spin, the result pedestal reveals either a new discovery (petal burst, chime pitched up the pentatonic ladder, card flies to the tray and is recorded in the Swatch Book) or a gentle soft response (no pattern yet / too many colours / a knot) with no loss → the new aura-bearing cloth, garment or accessory opens the next deduction → place matching pieces on the Mannequin sockets → press Present Outfit → the fashion show plays, the customer's memory returns, the district gets its colour back → next commission or a natural stop.
- **Win / fail / stopping conditions:** a commission is won when the Mannequin's three sockets hold a garment with the blueprint's exact aura set, an accessory with its exact aura set, and the customer's keepsake; pressing Present Outfit then records the outfit. **There is no fail state:** no timer, no lives, no move limit, no currency cost for weaving; wrong pairs return their items with a gentle explanation. The player may stop at any time; progress saves after every action. Session stop: after a commission result and the map's "colour returned" beat.
- **Session length (target):** 20-45 minutes (`ASM`); one commission takes about 4-9 minutes (expected time 3-10.5 min by tier).
- **Intended emotional / cognitive experience:** calm focus, curiosity, creative delight, gentle pride, warmth and closure; mild productive confusion that resolves into a clear "aha".
- **Natural stopping point:** the Commission Complete screen (afterglow: outfit card, discoveries, Sparks count-up, story beat, a calm "next" preview); the map after colour returns; the chapter Memory Page.
- **Audience:** cozy-puzzle and creative players, families and teens 8+, fashion-curious casual players; no reading fluency beyond short lines (English launch, simple sentences) (`ASM-004`).
- **Accessibility:** colour is never the only signal (aura chips carry colour + icon + pattern); a colour-blind-safe palette is a core constraint; sound-off, reduced-motion, 150% text, keyboard play and high contrast are specified in `accessibility-localization.md`.
- **Platform and input:** mobile landscape first (Android 8.0+, iOS 15+) and desktop (Windows 10+, macOS 11+), touch and mouse/keyboard (`ASM-002`).
- **Business model (`ASM-003`, pending confirmation `OQ-001`):** premium one-time purchase (USD 9.99 planning tier on mobile, USD 14.99 on desktop); no ads, no IAP, no subscriptions, no live ops, no notifications.
- **Team / budget (`ASM-030`):** 5-6 FTE for about 46 weeks: designer/product owner, 2 Unity developers, 1 artist/UI designer, 0.5 audio, 0.5 QA, producer/owner shared.
- **Technical constraints:** Unity 6 LTS with URP 2D renderer, 2D sprites and Canvas UI only (no runtime 3D meshes); data-driven items/recipes/commissions validated before build; 60 FPS target, 30 FPS floor on low-end Android; offline single-player.
- **Reuse opportunities:** the organisation's `game-dev-unity-skills` repository (gameplay design skill, production-readiness tooling, Unity smoke-test templates, platform research handbook) is reused for process and QA scaffolding; no reusable Unity runtime code, art or audio exists in the organisation, so all game components are NEW (`reuse-register.csv`).

## Classification (axes kept separate)

| Axis | Primary value | Secondary values |
|---|---|---|
| Experience / genre | puzzle (recipe-deduction combination) | narrative adventure, casual creative |
| Session model | level session (one commission 4-9 min) | long session (20-45 min) |
| Content structure | chapters with commissions (4 chapters x 6 = 24) | Free Weave sandbox after Chapter 2 |
| Dimension | 2.5D | — |
| Camera | fixed side-view orthographic diorama | 4-layer parallax (far 0.15, mid 0.40, near 0.80, foreground 1.20) |
| Art style / representation | 2D pre-rendered sprites and layered 2D backgrounds with a soft 3D look ("2.5D look") | storybook hand-crafted, toy-like |
| Interaction | drag, tap, drop (input-intent layer) | keyboard focus / controller-ready navigation |
| Narrative | character-led, linear with skippable beats | world restoration as story |
| Complexity | layered (aura algebra + blueprint deduction + collection + restoration economy) | — |
| Platform and input | mobile landscape (Android 8+, iOS 15+) + desktop (Windows 10+, macOS 11+) | touch, mouse/keyboard |
| Business model | premium one-time purchase (`ASM-003`) | none (no ads, IAP, live ops) |
| Production scale | small-medium (5-6 FTE, ~46 weeks, `ASM-030`) | — |

**Preset:** **Standard** (`ASM-001`, default selection rule; unconfirmed `OQ-002`) — full design plan for a small team, full ethics audit, Standard-depth economy simulator (10,000 runs), Standard traceability (core requirements + entity families), asset prompts for every asset.

## Player Needs Profile (from `references/player-experience-principles.md`)

- **Primary player types:** relaxer / creative self-expression seeker; puzzle solver who enjoys gentle deduction (mastery-lite); secondary: collector (Swatch Book, Outfit Gallery), narrative explorer.
- **Top three needs served:** (1) **Curiosity** — every commission hides a small deduction and a discovery; (2) **Competence** — the Weave Law gives a learnable, predictable skill the player visibly gets better at; (3) **Autonomy / self-expression** — the player chooses the order of work, performs bonus discoveries, restores rooms and decorates the studio, and the wardrobe is theirs.
- **Needs also lightly served:** relatedness (recurring customers whose memories return), completion (Swatch Book 143/143, 24 outfits, 7 rooms).
- **Needs intentionally not targeted:** competitive comparison, time pressure, fear of missing out, social status, gambling-style excitement, long-session compulsion.
- **Why this player chooses this game:** it is a calm, beautiful puzzle about clothes and memory where nothing is timed and nothing is lost for trying; the reward is understanding a small rule and seeing a person light up.
- **Thank You Test sentence:** *Would the player be glad tomorrow that they played and spent what they spent?* — expected **yes**: a quiet, satisfying discovery loop, a finished outfit the player can remember, and a fair one-time price with no hidden pressure.

## Experience Hypothesis (falsifiable)

> **For** a cozy-puzzle player who likes craft, colour and gentle stories, **this game delivers** the feeling of being a designer who reads a customer's memory in aura colours and weaves it back into cloth, **through** combining pairs of fashion items on a Loom Bench whose aura colours combine by the Weave Law and dressing a customer's memory blueprint, **and succeeds if** at least 4 of 5 target players, without help, can (a) explain why a candidate pair will carry the aura colours a socket asks for, (b) discover the intended garment and accessory within the expected path (≤ 2 failed attempts per commission in the prototype), (c) rate enjoyment ≥ 4/5 and perceived fairness ≥ 4/5, and (d) say they want to weave more commissions — within a 15-minute prototype session.

## Risks and unknowns

- **The one thing that must be fun:** the deduction → experiment → discovery moment: reading the aura clue, predicting that two items carry the right colours, pressing Weave, and watching the new component bloom on the pedestal.
- **Largest design risk:** the aura algebra reads as either guesswork (brute-force all pairs) or trivially easy; and the brief clues may be too riddle-like for the cozy audience (`RSK-001`, `RSK-002`).
- **Largest technical risk:** content scale and consistency — 143 items, 69 recipes, 24 commissions, 543 generated asset outputs must stay coherent and performant on low-end phones (`RSK-003`, `RSK-004`).
- **Assumptions (`ASM`):** see `registers/assumptions.md` (ASM-001..ASM-024).
- **Open questions (`OQ`):** see `registers/open-questions.md` (OQ-001..OQ-018; `OQ-010` blocks Gate 4 until a prototype is tested).

## Smallest prototype (Gate 4)

- **What it tests:** the fun of the deduction-discovery loop (`RSK-001`), whether aura clues are understandable without help (`RSK-002`), and whether the studio HUD (brief, pins, pedestal, mannequin, tray) fits and reads on a 6-inch phone screen and 1080p desktop (`RSK-004`).
- **Scope (Unity greybox, 2 days, `ASM-021`):** 3 commissions — `CMS-01-01` (tutorial, BLOOM garment + EMBER accessory), `CMS-01-03` (Retired Pilot: SKY+EMBER garment, SKY accessory) and `CMS-02-01` (Lonely Musician, unlocked immediately for the test: EMBER+MELODY garment, MELODY accessory). Grey cards with item names and aura chips, 14 base materials, 3 keepsakes, 9 recipes, 3 outfits, system beeps for chimes, 1 background layer.
- **Success criteria:** the Gate 4 prototype pass test in `references/quality-gates-and-validation.md` (5 target players: ≥ 4 of 5 understand the goal unaided, ≥ 4 of 5 want to play more, median enjoyment ≥ 4, median fairness ≥ 4, no crashes/P0 blockers) plus the two hypothesis checks above.
- **Test method:** moderated 15-minute sessions on one mid-range Android phone (landscape) and one Windows laptop; observation sheet in `test-notes.md` §5; notes stored without personal data.

## Template compliance

`templates/game-profile-template.md` sections (Identity, Experience, Classification, Audience and constraints, Experience Hypothesis, Risks and unknowns, Smallest prototype) are all present; the schema-required fields (`title`, `experience`, `classification`, `experience_hypothesis`, `preset`) are recorded above and in `data/catalog.json` (`schema: fsm-catalog/1`) and `GAME-DESIGN.md`.
