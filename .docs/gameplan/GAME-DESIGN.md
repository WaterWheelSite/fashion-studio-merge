# Fashion Studio Merge — The Threads of Memory · Game Design Master Document

## Document control

| Field | Value |
|---|---|
| Game | Fashion Studio Merge — The Threads of Memory |
| Version | 1.0 (design baseline) — generated 2026-12-30 |
| Preset | Standard (`ASM-001`) — one-go mode, Checkpoints 1-3 completed in one run |
| Repository | https://github.com/WaterWheelSite/fashion-studio-merge |
| Output root | `.docs/gameplan/` (absolute: `C:\Work\Game-dev\fashion-studio-merge\.docs\gameplan\`) |
| Status | Design package complete at Standard depth (Gates 1, 2, 3, 5 pass at design level). **Gate 4: `HOLD — awaiting prototype test results`. Gate 6: `HOLD — verification pending`.** No Unity project or build exists. |
| Master rule | This document is rebuilt by `tools/build_master.py`; every section below is embedded from its owning file, which remains the single source for that rule. `asset-engine.md` (543 generated prompts) is referenced, not embedded (its summary is in §18). |
| Single sources of truth | `tools/fsm_data.py` (catalog, recipes, commissions, economy) · `tools/fsm_story.py` (cast, beats, mystery) · `tools/spec_assets.py` / `spec_anim.py` / `spec_audio.py` (asset, animation, audio registers) |
| Register counts | REQ 36 · ASM 24 · DEC 26 · OQ 18 · RSK 16 · POL 14 · ETH 46 · DM 27 · ANL 34 · TC 112 |
| Content counts | Commissions 24 · Items 143 · Recipes 69 · Characters 24 · Story beats 57 · Screens 20 · ANM 113 · SFX bases 80 · MUS 16 · HAP 7 |

### Contents

1. Game Profile and classification — `profile.md`
2. Module Activation Report — `module-activation.md`
3. Reuse audit summary — `reuse-register.csv`
4. Mechanics and interaction — `mechanics.md`
5. Reward map — `reward-map.md`
6. Levels and content design — `levels.md`
7. Narrative and world — `narrative.md`
8. Progression and economy — `economy.md`
9. Screens and UI — `screens-and-ui.md`
10. Art direction, 2.5D look and asset register — `art-assets.md`
11. Animation and audio — `animation-audio.md`
12. Technical plan (Unity) — `technical-plan.md`
13. Accessibility and localization — `accessibility-localization.md`
14. Analytics and privacy — `analytics-privacy.md`
15. Test notes and playtest plan — `test-notes.md`
16. Release, legal and production — `release-legal.md`
17. Ethics audit — `ethics-audit.md`
18. Asset prompt pack (summary) — `asset-engine.md`
19. Register snapshots — `registers/*`
20. Traceability summary — `registers/traceability.csv`
21. Deliverable manifest — `deliverable-manifest.md`
22. Final self-check — `this document`

## 3. Reuse audit summary

`reuse-register.csv` holds **30 components**: CONFIGURE 2 · NEW 25 · REUSE 3. Org components (REUSE/CONFIGURE): `ORG-01` gameplay design skill, `ORG-02` GPRS readiness checks, `ORG-03` Unity smoke/save test templates (configure), `ORG-04` platform research handbook. All runtime game components are NEW because the organisation has no reusable Unity runtime code, art or audio (checked `WaterWheelSite/game-dev-unity-skills` on 2026-12-30).

| Component | Name | Decision | Category | Effort saved | Rationale |
|---|---|---|---|---|---|
| `ORG-01` | WaterWheel gameplay design skill | REUSE | process/design | ~40 h of process design | The skill is the organisation's standard design process and is used unchanged to structure this package. |
| `ORG-02` | GPRS production-readiness standards and checks | REUSE | process/CI | ~6 h | Use the readiness gate vocabulary (P0/P1, evidence) and check structure; game-specific validation stays in tools/validate_package.py. |
| `ORG-03` | Unity smoke-test templates | CONFIGURE | code-test scaffolding | ~8 h | Adapt the existing smoke and save round-trip templates rather than writing new test harnesses. |
| `ORG-04` | Platform research handbook | REUSE | reference/policy | ~4 h | Used as a starting reference for the policy register; every row is still verified against the live source URL where reachable. |
| `GAME-WEAVE-01` | Weave Law rules engine | NEW | gameplay rules | N/A | Core to the game's identity; must be authored and unit-tested specifically. |
| `GAME-RECIPE-02` | Recipe book data | NEW | data | N/A | Game-specific content; no existing recipe database exists. |
| `GAME-COMMISSION-03` | Commission flow controller | NEW | gameplay flow | N/A | No reusable quest/order system exists in the organisation. |
| `GAME-SOCKET-04` | Blueprint and mannequin socket matcher | NEW | gameplay rules | N/A | Game-specific rule; simple and testable. |
| `GAME-HINT-05` | Pattern Notes hint engine | NEW | gameplay support | N/A | Ensures hints can never be wrong; ties hint content to validated data. |
| `GAME-DISCOVERY-06` | Swatch Book discovery ledger | NEW | gameplay collection | N/A | Core collection layer of the discovery game. |
| `GAME-ECONOMY-07` | Spark ledger | NEW | economy | N/A | Small deterministic ledger; the economy is part of the progression promise. |
| `GAME-RESTORE-08` | Studio restoration and décor shop | NEW | progression | N/A | Game-specific restoration tree. |
| `GAME-INPUT-09` | Input intent layer | NEW | interaction | N/A | No shared interaction package exists in the org; keep intents device-independent. |
| `GAME-UI-10` | UI screen stack and popup manager | NEW | UI | N/A | Game-specific navigation matrix. |
| `GAME-UI-11` | 2.5D UI component kit | NEW | UI presentation | N/A | The 2.5D look is game-specific; no existing kit. |
| `GAME-ANIM-12` | Animation and VFX driver | NEW | presentation | N/A | Small deterministic player for the game's animation register. |
| `GAME-AUDIO-13` | Audio manager | NEW | presentation | N/A | Game-specific audio behaviour. |
| `GAME-SAVE-14` | Save system | CONFIGURE | platform | ~4 h (template) | Adapt the org save-test template; write game save schema new. |
| `GAME-TUTORIAL-15` | Tutorial system | NEW | gameplay support | N/A | Game-specific onboarding. |
| `GAME-STORY-16` | Story beat player | NEW | narrative | N/A | Simple linear beat player. |
| `GAME-LOCALE-17` | Localization string table | NEW | platform | N/A | Keyed strings are mandatory for accessibility/localization; no existing table. |
| `GAME-ANALYTICS-18` | Analytics wrapper | NEW | platform | N/A | Privacy-first wrapper; the game runs fully without it. |
| `GAME-CONSENT-19` | Consent service | NEW | platform | N/A | Required by ethics rule 14. |
| `GAME-CAMERA-20` | Studio parallax camera | NEW | presentation | N/A | Fixed diorama with controlled parallax. |
| `GAME-CONTENT-21` | Content loader and validator | NEW | platform | N/A | Data-driven content with a single validated source of truth. |
| `GAME-PRESENT-23` | Presentation sequence controller | NEW | presentation | N/A | Game-specific payoff sequence. |
| `GAME-MAP-24` | Studio map controller | NEW | UI/gameplay | N/A | Game-specific map screen. |
| `GAME-ACCESS-25` | Accessibility settings service | NEW | platform | N/A | Measurable accessibility rules need a single settings owner. |
| `GAME-DIAG-26` | Debug/QA overlay and cheat menu | NEW | tooling | N/A | Needed for QA speed; must be proven stripped. |
| `GAME-ASSETS-22` | Addressables asset loader | NEW | platform | N/A | Keeps memory within mobile budgets. |

## 1. Game Profile and classification

## Game Profile — Fashion Studio Merge: The Threads of Memory

Schema: `schemas/game-profile.schema.json` (skill template `templates/game-profile-template.md`).
Profile version: 1.0 · Status: approved at design level (design package complete; build verification HOLD) · Date: 2026-12-30.

### Identity

- **Working title:** Fashion Studio Merge — The Threads of Memory
- **One-line concept:** A 2.5D story-driven creative merge-puzzle adventure in which Mira, an apprentice designer in the city of Veloria, combines fashion materials whose "aura" colours follow a simple Weave Law to rediscover lost patterns, fulfil 24 memory-blueprint commissions for the city's people, and bring colour back during the Grey Season.
- **Source material / reference:** the user's game idea "Fashion Studio Merge — The Threads of Memory" (`FACT-USER`, 2026-12-30). The idea supplied the premise, Mira, Veloria, the Grey Season, the merge-and-discover concept, the four chapter titles, the Retired Pilot, Lonely Musician, Forgotten Queen and Little Inventor examples, the 2.5D visual direction and the closing line "Every thread has a story. Every outfit has a personality."
- **Profile version:** 1.0
- **Status:** in design (complete Standard-preset design and implementation plan)

### Experience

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

### Classification (axes kept separate)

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

### Player Needs Profile (from `references/player-experience-principles.md`)

- **Primary player types:** relaxer / creative self-expression seeker; puzzle solver who enjoys gentle deduction (mastery-lite); secondary: collector (Swatch Book, Outfit Gallery), narrative explorer.
- **Top three needs served:** (1) **Curiosity** — every commission hides a small deduction and a discovery; (2) **Competence** — the Weave Law gives a learnable, predictable skill the player visibly gets better at; (3) **Autonomy / self-expression** — the player chooses the order of work, performs bonus discoveries, restores rooms and decorates the studio, and the wardrobe is theirs.
- **Needs also lightly served:** relatedness (recurring customers whose memories return), completion (Swatch Book 143/143, 24 outfits, 7 rooms).
- **Needs intentionally not targeted:** competitive comparison, time pressure, fear of missing out, social status, gambling-style excitement, long-session compulsion.
- **Why this player chooses this game:** it is a calm, beautiful puzzle about clothes and memory where nothing is timed and nothing is lost for trying; the reward is understanding a small rule and seeing a person light up.
- **Thank You Test sentence:** *Would the player be glad tomorrow that they played and spent what they spent?* — expected **yes**: a quiet, satisfying discovery loop, a finished outfit the player can remember, and a fair one-time price with no hidden pressure.

### Experience Hypothesis (falsifiable)

> **For** a cozy-puzzle player who likes craft, colour and gentle stories, **this game delivers** the feeling of being a designer who reads a customer's memory in aura colours and weaves it back into cloth, **through** combining pairs of fashion items on a Loom Bench whose aura colours combine by the Weave Law and dressing a customer's memory blueprint, **and succeeds if** at least 4 of 5 target players, without help, can (a) explain why a candidate pair will carry the aura colours a socket asks for, (b) discover the intended garment and accessory within the expected path (≤ 2 failed attempts per commission in the prototype), (c) rate enjoyment ≥ 4/5 and perceived fairness ≥ 4/5, and (d) say they want to weave more commissions — within a 15-minute prototype session.

### Risks and unknowns

- **The one thing that must be fun:** the deduction → experiment → discovery moment: reading the aura clue, predicting that two items carry the right colours, pressing Weave, and watching the new component bloom on the pedestal.
- **Largest design risk:** the aura algebra reads as either guesswork (brute-force all pairs) or trivially easy; and the brief clues may be too riddle-like for the cozy audience (`RSK-001`, `RSK-002`).
- **Largest technical risk:** content scale and consistency — 143 items, 69 recipes, 24 commissions, 543 generated asset outputs must stay coherent and performant on low-end phones (`RSK-003`, `RSK-004`).
- **Assumptions (`ASM`):** see `registers/assumptions.md` (ASM-001..ASM-024).
- **Open questions (`OQ`):** see `registers/open-questions.md` (OQ-001..OQ-018; `OQ-010` blocks Gate 4 until a prototype is tested).

### Smallest prototype (Gate 4)

- **What it tests:** the fun of the deduction-discovery loop (`RSK-001`), whether aura clues are understandable without help (`RSK-002`), and whether the studio HUD (brief, pins, pedestal, mannequin, tray) fits and reads on a 6-inch phone screen and 1080p desktop (`RSK-004`).
- **Scope (Unity greybox, 2 days, `ASM-021`):** 3 commissions — `CMS-01-01` (tutorial, BLOOM garment + EMBER accessory), `CMS-01-03` (Retired Pilot: SKY+EMBER garment, SKY accessory) and `CMS-02-01` (Lonely Musician, unlocked immediately for the test: EMBER+MELODY garment, MELODY accessory). Grey cards with item names and aura chips, 14 base materials, 3 keepsakes, 9 recipes, 3 outfits, system beeps for chimes, 1 background layer.
- **Success criteria:** the Gate 4 prototype pass test in `references/quality-gates-and-validation.md` (5 target players: ≥ 4 of 5 understand the goal unaided, ≥ 4 of 5 want to play more, median enjoyment ≥ 4, median fairness ≥ 4, no crashes/P0 blockers) plus the two hypothesis checks above.
- **Test method:** moderated 15-minute sessions on one mid-range Android phone (landscape) and one Windows laptop; observation sheet in `test-notes.md` §5; notes stored without personal data.

### Template compliance

`templates/game-profile-template.md` sections (Identity, Experience, Classification, Audience and constraints, Experience Hypothesis, Risks and unknowns, Smallest prototype) are all present; the schema-required fields (`title`, `experience`, `classification`, `experience_hypothesis`, `preset`) are recorded above and in `data/catalog.json` (`schema: fsm-catalog/1`) and `GAME-DESIGN.md`.

## 2. Module Activation Report

## Module Activation Report — Fashion Studio Merge: The Threads of Memory

- **Preset:** Standard (`ASM-001`)
- **Classification summary:** puzzle + narrative adventure / level session (commission) / chapters (4 x 6 commissions) + Free Weave sandbox / 2.5D / fixed side-view diorama with 4-layer parallax / 2D pre-rendered sprites with soft 3D look / drag-tap-drop / character-led linear narrative / layered complexity / mobile landscape + desktop / premium one-time purchase (`ASM-003`).
- **Experience Hypothesis:** "For a cozy-puzzle player who likes craft, colour and gentle stories, this game delivers the feeling of being a designer who reads a customer's memory in aura colours and weaves it back into cloth, through combining pairs of fashion items on a Loom Bench whose aura colours combine by the Weave Law and dressing a customer's memory blueprint, and succeeds if at least 4 of 5 target players, without help, can explain why a candidate pair will carry the required aura colours, discover the intended garment and accessory within the expected path, and want to weave more commissions."
- **Active module count / N/A count / blocked count:** **19 ACTIVE / 4 NOT APPLICABLE / 0 BLOCKED**

Status definitions: `ACTIVE`, `OPTIONAL`, `NOT APPLICABLE`, `BLOCKED`.

| Module | Status | Reason | Inputs / dependencies | Deliverables | Validation |
|---|---|---|---|---|---|
| Game understanding and profile | ACTIVE | Core — Gate 1 profile and hypothesis required | User idea (`FACT-USER`) | `profile.md` | Review; Gate 1 pass |
| Mechanics and interaction | ACTIVE | Core — Weave Law, controls, sockets, hints, tutorial, soft responses, no-fail design | `data/catalog.json`, `data/commissions.json` | `mechanics.md` | `tools/verify_game_data.py`; TC-GP/TUT |
| UI and screens | ACTIVE | Core — 20 screens incl. studio HUD, brief, presentation, Swatch Book, map | `profile.md`, `mechanics.md` | `screens-and-ui.md` | UI acceptance checklist; TC-UI |
| Player experience | ACTIVE | Always-loaded lens; rationale for every mechanic and need | `references/player-experience-principles.md` | Profile Needs Profile; Psych Rationale columns; `reward-map.md` | Review |
| Prototype and validation | ACTIVE | Always-loaded gates; Gate 4 protocol | `references/quality-gates-and-validation.md` | `test-notes.md` §5 | Gate 4 `HOLD` until a build is tested |
| Reuse audit | ACTIVE | Always-loaded; org repo inspected | `references/reuse-first-architecture.md`; `WaterWheelSite/game-dev-unity-skills` | `reuse-register.csv` | Gate 2 pass |
| Technical architecture (Unity) | ACTIVE | Unity 6 LTS project, save, performance budgets, CI | `references/unity-production-standards.md` | `technical-plan.md` | Technical checklist; TC-PRF/PLT/SAV |
| Art and asset pipeline | ACTIVE | 2.5D look, 281 base visual assets / 392 outputs | `modules/art-and-asset-pipeline.md` | `art-assets.md`, `data/asset-register.csv` | Art checklist; TC-ART |
| QA and playtesting | ACTIVE | Test cases, playtest rounds, simulators | `modules/qa-and-playtesting.md` | `test-notes.md`, `tools/verify_game_data.py`, `tools/simulate_economy.py` | Coverage per Standard traceability |
| Accessibility and localization | ACTIVE | Colour-blind, sound-off, reduced motion, 150% text, keyboard, contrast | `modules/accessibility-and-localization.md` | `accessibility-localization.md`, `tools/check_contrast.py` | Measurable rules; TC-A11Y |
| Ethics | ACTIVE | Always loaded; full audit (Standard) | `references/ethics.md` | `ethics-audit.md` | All `ETH` PASS; 0 open FIX |
| Game feel and reward | ACTIVE | Always loaded; colour combo ladder and reward map | `references/game-feel-and-reward.md` | `reward-map.md` | Reward checklist; TC-ANI/AUD |
| Level and content design | ACTIVE | 24 commissions, 8 full samples, data format, difficulty curve | `modules/level-content-design.md` | `levels.md`, `data/commissions.json` | `tools/verify_game_data.py` PASS |
| Narrative and world | ACTIVE | Character-led story, 24 characters, 57 beats, 4 mystery boxes | `modules/narrative-and-world.md` | `narrative.md` (data in `tools/fsm_story.py`) | Narrative checklist; TC-DAT |
| Progression and economy | ACTIVE | Sparks currency, 7 restorations, 12 décor items, unlocks | `modules/progression-and-economy.md` | `economy.md`, `tools/simulate_economy.py` | Economy simulator 10,000 runs PASS |
| Simulation and systems | NOT APPLICABLE | The Weave Law and socket matching are deterministic rule lookups, not a time-stepped system; there are no autonomous agents, schedules or resource flows to simulate. The economy is covered by the progression module and its simulator. | — | — | — |
| AI and procedural systems | NOT APPLICABLE | All 24 commissions, 69 recipes, 143 items and all narrative are handcrafted and validated by a deterministic solver; no procedural generation, adaptive difficulty or opponent AI exists. | — | — | — |
| Animation and audio | ACTIVE | 113 animations, 80 SFX bases / 125 variants, 16 music cues / 19 outputs, 7 haptics | `modules/animation-and-audio.md` | `animation-audio.md` (generated) | Register checks; TC-ANI/AUD |
| Monetization and live ops | NOT APPLICABLE | Premium one-time purchase (`ASM-003`): no ads, no IAP, no subscriptions, no live ops; therefore no ad placements, IAP catalog or live calendar exist. | — | — | — |
| Retention | NOT APPLICABLE | Single-player premium story with a definite ending and no daily return loop requested; no streaks, daily puzzles, events or notifications are designed. Free Weave is a sandbox, not a retention layer. | — | — | — |
| Analytics and privacy | ACTIVE | Minimal opt-in (consent-gated) analytics for onboarding, commission funnel, frustration and quality; no PII. | `modules/analytics-and-privacy.md` | `analytics-privacy.md` | Event schema checks; TC-ANL |
| Release and legal | ACTIVE | Standard checklist: store assets, age rating, privacy, licences, production plan, risks | `modules/release-and-legal.md` | `release-legal.md`, `registers/policy-register.md` | Release checklist; TC-REL |
| Asset prompts | ACTIVE | Mandatory for every preset: every generated asset prompt plus source-only table | `modules/asset-prompts.md` | `asset-engine.md` (generated) | Coverage audit PASS — zero missing prompts |

### Routing notes

- **Preset drivers:** the game has a currency and an unlock economy, so the economy simulator is required at Standard depth (run at 10,000 sessions, `tools/simulate_economy.py`). No ads exist, so no ad-rule simulator is required.
- **Story/creative routing:** a story-driven creative puzzle activates narrative and level/content design together with mechanics; the narrative module's "merge + orders" blueprint (recurring clients with mini-arcs, studio restoration) is used directly.
- **Blocked items:** none. Multiplayer/network was not requested and is not designed.
- **Conditional modules evaluated and not needed:** simulation, AI/procedural, monetization, retention — reasons above, copied into `deliverable-manifest.md` and `GAME-DESIGN.md`.

## 4. Mechanics and interaction

## Mechanics and Interaction — Fashion Studio Merge: The Threads of Memory

Owner: game designer. Feedback timings, intensity ladder and reward-map IDs are owned by `references/game-feel-and-reward.md` and `reward-map.md`; measurable accessibility rules by `accessibility-localization.md`; content data by `data/catalog.json` and `data/commissions.json` (validated by `tools/verify_game_data.py`, 2,305 checks PASS).

### 1. Core loop and play layers

**Core loop statement:** *intention → action → system response → feedback → consequence → next decision.*

```text
Read the Memory Brief + Blueprint (aura clues)
        │
        ▼
Choose two items whose kinds fit a Weave shape and whose aura colours can make the socket's colours
        │
        ▼
Drag them to the two Loom pins  ──▶  Press WEAVE
        │
        ├─ recipe exists ──▶ DISCOVERY: petal pop + chime (pentatonic step up) + item flies to tray & Swatch Book
        │                         │
        │                         ▼
        │                    New cloth / garment / accessory carries the union aura ──▶ next deduction
        │
        └─ no recipe / 3 auras / same item ──▶ gentle soft response (items return, plain-language reason, no loss)
                                    │
                                    ▼
                    Drag garment + accessory + keepsake onto the Mannequin sockets
                                    │
                                    ▼
                            Press PRESENT OUTFIT ──▶ fashion show ──▶ customer's memory returns
                                    │
                                    ▼
        Result: outfit card, discoveries, Sparks count-up, badges, story beat ──▶ Map: district colour returns
                                    │
                                    ▼
                 Next commission  |  Restore a studio room  |  Visit Swatch Book / Gallery  |  Stop here
```

| Layer | Time scale | Goal | Core action | Feedback / reward | Needs served | Psych rationale and evidence strength |
|---|---|---|---|---|---|---|
| Micro | 0.1-3 s | Feel the cloth: every touch answers | Pick up, drag, drop, press Weave | Card lift 120 ms, pin ring glow, weave charge 900 ms, discovery burst 720 ms | Competence, calm | Immediate cause-and-effect feedback (self-determination theory — competence — Research; game-feel latency rule, Heuristic) |
| Level / round (one commission) | 4-9 min | Satisfy the blueprint and present the outfit | Deduce → weave 2-3 times → dress the mannequin → Present | Discovery chimes, outfit reveal, colour bloom, story beat | Curiosity, competence, relatedness | Small closed puzzle with a visible "aha" and a warm closure (peak-end rule, Heuristic; curiosity/information-gap, Limited) |
| Session | 20-45 min | 3-6 commissions + a room restoration | Repeat commissions, spend Sparks, read Memory Pages | Chapter beats, district colour, restored rooms | Completion, autonomy | Clear stopping point at every result screen (closure / Zeigarnik balance, Limited) |
| Daily | 1 day | N/A — no daily loop (`retention` module NOT APPLICABLE) | — | — | — | Single-player premium story; no return pressure is designed |
| Long-term | weeks | Finish the Last Collection, fill the Swatch Book (143/143), 24 outfits, 7 restorations, 12 décor items | Story progress, bonus discoveries, Free Weave | Gallery pages, finale, post-game studio | Completion, ownership, self-expression | Ownership and visible progress (endowment / goal-gradient, Limited-Heuristic) |

**Second-by-second loop:** notice a socket's aura chips → scan the tray/Swatch Book for candidate kind + colours → pick up a card (lift 120 ms) → drag to a pin (follow with 40 ms lag) → drop (squash, ring glow) → second card → press Weave (70 ms press travel) → 900 ms charge → result: discovery burst (720 ms) or soft response (320-360 ms).

**Minute-by-minute loop:** read brief (20-40 s) → deduce garment recipe (1-2 min) → weave garment (10 s) → deduce accessory (40-90 s) → weave accessory (10 s) → dress mannequin (20 s) → Present Outfit (3.2 s; 4.5 s for story commissions) → result and story beat (20-40 s) → map (10-20 s).

**Session loop:** 4-6 commissions (about 30 min) → a restoration when Sparks allow → chapter finale fashion show every 6 commissions → stop at the result screen or map.

**Natural stopping point:** the Commission Complete screen and the map after a district colour returns; the game saves after every action, so closing the app there loses nothing.

### 2. Controls

Input is mapped to **intents** (pick up, drag, drop, activate, back, focus), never to device events directly (`GAME-INPUT-09`).

| Control ID | Action | Touch input | Mouse / keyboard / controller equivalent | Tolerance | Feedback | Edge case |
|---|---|---|---|---|---|---|
| `CTRL-01` | Pick up an item card | Touch down and hold 0 ms; tap selects | Left click; Tab/arrows move focus, Enter/Space picks up; A button | Hit box 1.15× card; 48 dp minimum | Card lifts 10 px + `ANM-GP-001` + `SFX-GP-001` + `HAP-001` | Two fingers on two cards: only the first pointer owns the drag; second is ignored until release |
| `CTRL-02` | Drag a card | Drag from a card to a pin, socket or tray slot | Click-drag; or pick up then move focus and confirm (tap-tap mode) | 12 px drag threshold before a card leaves its slot; drop snaps within 96 px of a valid target centre | Card follows with 40 ms lag + thread trail (`ANM-GP-002`) | Leaving the screen cancels the drag and returns the card; backgrounding cancels drag |
| `CTRL-03` | Drop on a Loom pin | Release over a pin | Release mouse; Enter on a focused pin | Drop accepts within a 120 px radius around the pin centre | `ANM-GP-003` + ring glow `ANM-GP-005` + `SFX-GP-002` | Dropping on a filled pin swaps the old item back to its tray slot |
| `CTRL-04` | Drop on a Mannequin socket | Release over a socket | Release mouse; Enter on a focused socket | 110 px radius; nearest valid socket wins if two overlap (never overlaps by layout) | Valid: `ANM-GP-014` + `SFX-GP-014`; invalid: `ANM-GP-015` + `SFX-GP-015` + reason caption | Dropping a garment on the heart socket gives `WrongKind` feedback; item returns |
| `CTRL-05` | Tap-tap alternative | Tap card, then tap target | Pick up, move focus with arrows/Tab, confirm | Same thresholds as drag | Same as `CTRL-01`/`CTRL-03`/`CTRL-04` | Tapping the same card again deselects it |
| `CTRL-06` | Weave | Tap primary button | Space or Enter when Weave is focused; controller X | Button hit box 512x160 px; 300 ms activation debounce | Press travel 10 px (`ANM-UI-004`) + `SFX-GP-005` + charge `ANM-GP-006` | Enabled only when both pins hold different items and both are valid kinds; pressing with one empty pin gives a soft toast "Place two items on the pins" |
| `CTRL-07` | Present Outfit | Tap hero button | P, or Enter when focused | 640x200 px; 300 ms debounce | Press travel 12 px + `SFX-GP-017` | Enabled (ready glow `ANM-GP-017`) only when all three sockets are valid; otherwise shows the first unmet socket with a gentle toast |
| `CTRL-08` | Clear Bench | Tap secondary button | C | 300 ms debounce | `ANM-GP-018` + `SFX-GP-020` | Returns all pinned/dragged cards to the tray; no cost, no confirmation |
| `CTRL-09` | Pattern Notes (hint) | Tap hint icon button | H | 300 ms debounce | Popup `ANM-UI-002` + `SFX-UI-007`; hint card `AST-UI-042` | Free and unlimited; does not pause discovery or reset the chain |
| `CTRL-10` | Swatch Book | Tap book icon | B | 300 ms debounce | Screen `SCR-SWATCH-01` | Opening the Swatch Book is allowed mid-commission; bench state is preserved |
| `CTRL-11` | Pause | Tap pause icon / Android back | Esc | 300 ms debounce | `SCR-PAUSE-01` popup | Android back in gameplay opens Pause, never quits; back on the map goes to the menu |
| `CTRL-12` | Move focus | Swipe/scroll navigates; keyboard only via focus | Tab / arrows / D-pad | Visible ring 6 px pale-gold | `ANM-UI-006` + `SFX-UI-019` | Focus loops inside the top popup; no focus trap behind modals |
| `CTRL-13` | Confirm / activate | Tap | Enter / Space / A | — | Button states (`ANM-UI-004/005`) | Focused disabled controls wiggle `ANM-UI-008` + `SFX-UI-010` |
| `CTRL-14` | Scroll tray or Swatch grid | Drag on a scroll area, or flick | Mouse wheel, PageUp/PageDown, shoulder buttons | 8 px threshold; momentum capped | `AST-UI-014` thumb follows | Tray auto-fits up to 12 cards without scrolling on 1080p; scrolls above that (late-game tray up to 18 items) |
| `CTRL-15` | Advance or skip story beat | Tap anywhere / Skip button | Space / Enter / Esc | Skip button 320x96 px | `ANM-UI-001`; `SFX-UI-002` | Each beat is at most two short lines and can always be skipped |
| `CTRL-16` | Back / close popup | Android back, close icon | Esc | 300 ms debounce | `ANM-UI-003` + `SFX-UI-008` | Back closes the top popup first, then returns to the parent screen; in gameplay back opens Pause |

**One-hand reachability (mobile):** primary actions (Weave, Present Outfit, hint, clear) sit in the bottom half on phones; the brief card and blueprint sit in the upper-left (read-only). The drag gesture is a short 200-500 px travel from tray to bench on a 6-inch landscape screen (`ASM-025`).

### 3. Rules

#### 3.1 Items and auras

- Every item has a **kind** (`CLOTH`, `TRIM`, `KEEPSAKE`, `GARMENT`, `ACCESSORY`, `OUTFIT`), a **tier** (`BASE`, `REFINED`, `KEEPSAKE`, `GARMENT`, `ACCESSORY`, `OUTFIT`) and an **aura set** of 0, 1 or 2 colours from seven auras: Sky, Ember, Bloom, Tide, Melody, Crown, Spark. Grey items carry the empty set.
- Item names, auras and counts are owned by `data/catalog.json`: 143 items = 26 base materials, 24 keepsakes, 21 blended cloths, 24 garments, 24 accessories and 24 outfits.

#### 3.2 The Weave Law (testable definition)

A weave attempt with two different items `a`, `b` is evaluated in this order:

1. **Same item** (`a == b`): **Knot** — "A thread paired with itself makes a knot, not a seam." No cost.
2. **Kind shape:** only these pairs can weave (`shape(a.kind, b.kind)`): **Blend** `CLOTH + CLOTH → CLOTH`; **Tailor** `CLOTH + TRIM → GARMENT`; **Adorn** `TRIM + TRIM → ACCESSORY`; **Scarf** `CLOTH + KEEPSAKE → ACCESSORY`. Any other pair is **InvalidShape** — "These two don't sit on the same bench seat." No cost.
3. **Aura law:** `U = aura(a) ∪ aura(b)`. If `|U| > 2` the pair is **Fray** — "Too many voices fray — two colours at most." No cost.
4. **Recipe lookup:** if `{a, b}` is one of the 69 recipes the result is **Discovery** (or **Known** if the result is already in the Swatch Book — the same pair can be woven again at any time; it just shows a short "already in your book" tag). Otherwise **NoResonance** — "No pattern yet — the threads part gently." No cost.
5. **Grey rekindle:** falls out of rule 3 — a grey item has an empty aura, so `U = aura(other)`; a recipe involving grey therefore returns an item carrying only the coloured ingredient's aura.

Invariants (checked by `tools/verify_game_data.py` over all 69 recipes): result aura equals the sorted union of ingredient auras; `|union| ≤ 2`; no recipe combines an item with itself; no two recipes share an ingredient pair; shape kinds match.

**Boundary examples:** (a) *Aviator Twill {SKY, EMBER} + Sailcloth {TIDE}* → union has 3 → Fray. (b) *Mulberry Silk {BLOOM} + Mulberry Silk {BLOOM}* → Knot. (c) *Standard-Issue Flannel {} + Brass Button {EMBER}* → union {EMBER} → `Rekindled Work Apron {EMBER}` (Discovery). (d) *Ribbon {SKY} + Brass Button {EMBER}* → union {SKY, EMBER} ≤ 2 but no authored recipe → NoResonance (items return).

#### 3.3 Blueprint sockets and win condition

- A commission shows a **Blueprint** with three sockets: **Garment** (`GARMENT` with exact aura set `G`), **Accessory** (`ACCESSORY` with exact aura set `A`) and **Heart** (the customer's keepsake item `K`). Each requirement is unique in the whole catalog: exactly one garment and one accessory carry that exact aura set (`verify_game_data.py` checks uniqueness for all 24 commissions).
- **Win condition (exact):** the Mannequin's garment socket holds an item where `kind == GARMENT` and `aura(item) == G` (set equality, not subset); the accessory socket holds `kind == ACCESSORY` and `aura(item) == A`; the heart socket holds item `K`; and Present Outfit is pressed. Then the outfit record `outfit_item` is added to the Gallery, and the commission is marked complete.
- **Lose condition:** none. There is no timer, life, move cap, score or currency sunk into weaving. Wrong pairs cost nothing (soft response, no Sparks deducted).
- **Partial success:** n/a — a commission is either completed or in progress; any valid progress (discoveries) is kept permanently in the Swatch Book even if a commission is abandoned.
- **Socket match feedback codes:** `Ok`, `WrongKind` ("The garment socket takes a garment"), `WrongAura` ("This piece carries {actual}; the socket wants exactly {required}"), `KeepsakeOnly` ("The heart socket takes the customer's keepsake").

#### 3.4 Rewards, stars and combos

- **No stars.** A completed commission awards **Sparks** (`CUR-01`): base by chapter (Ch1 30, Ch2 40, Ch3 50, Ch4 60) + **Discovery bonus** +4 for each first-time discovery (recipe result or outfit, each counted once ever) + **Clean Weave** +10 if the commission had zero soft responses (`NoResonance`, `Fray`, `Knot`, `InvalidShape` drops) + **Unaided** +10 if Pattern Notes was not opened during the commission. Bonuses are positive-only; the base is always paid on first completion (`first_clear_only`). Replaying a completed commission pays nothing (Free Weave is free).
- **Discovery chain (combo):** within one commission each discovery increments the chain: chime steps 1-5 use `SFX-GP-007-v1..v5` (C5 D5 E5 G5 A5), steps 6-8 use `SFX-GP-008-v1..v3` (C6 D6 E6), capped at step 8 (beyond that the last step repeats). A soft response, Clear Bench or presenting resets the chain. The chain does not affect Spark awards.
- **Simultaneous win/lose:** n/a (no lose condition). If a socket is filled and Present is pressed in the same input burst, the 300 ms debounce ignores the second event.
- **Boundary examples:** Clean Weave counts `NoResonance`, `Fray`, `Knot` and invalid socket drops (not invalid-shape drops from just picking up and returning a card). A commission with 3 canonical discoveries and 1 bonus discovery awards `base + 4×4` (4 discoveries incl. outfit) `+ 10 + 10`.

#### 3.5 State model and transitions

| State | Entry condition | Exit / event | Notes |
|---|---|---|---|
| `BOOT` | App start | → `MENU` after load; → `CONSENT` on very first launch | Waits for save load and content validation (`GAME-CONTENT-21`) |
| `CONSENT` | First launch only | Choice saved → `MENU`; either choice is identical in weight | Re-openable from Settings |
| `MENU` | Boot / back from map | Play/Continue → `MAP`; Swatch → `SWATCH`; Settings → `SETTINGS`; Credits → `CREDITS` | Continue resumes the last map/commission state |
| `STORY` | Chapter open/close or Memory Page | Tap/skip → next beat or `MAP`/`BRIEF` | Every beat skippable; replays from `STORYREPLAY` |
| `MAP` | Menu, result, story end | Select node → `BRIEF` (if available) / `RESULT` replay (if completed); restore card → `RESTORE`; décor → `DECOR` | 24 commission nodes + 7 restoration nodes |
| `BRIEF` | Commission node selected | Start → `STUDIO`; back → `MAP` | Shows Memory Brief, blueprint sockets and customer portrait |
| `STUDIO` | Brief start or Continue | Weave → `WEAVING`; Present (all valid) → `PRESENTING`; hint → `HINT`; swatch → `SWATCH`; pause → `PAUSED` | Sub-states: idle, dragging, two pins filled |
| `WEAVING` | Weave pressed with two valid pins | 900 ms charge → `STUDIO` with Discovery/Known/NoResonance/Fray/Knot result | Input locked except tap-to-skip after 200 ms; skip jumps to the committed result |
| `PRESENTING` | Present pressed with all sockets valid | Sequence end or skip → `RESULT` | Commission state already committed at press |
| `RESULT` | Presentation end | Continue → `MAP` (with colour-return state) or next `BRIEF`; Replay story → `STORY` | Afterglow: outfit card, Sparks, badges, discoveries, story beat |
| `SWATCH` | From studio, map, menu or result | Back → previous state | Bench state preserved if opened mid-commission |
| `HINT` | Pattern Notes pressed | Shows tier 1 → 2 (next nudge line) → 3 (answer); close → `STUDIO` | Free, unlimited; `unaided_bonus` flag cleared on first open |
| `PAUSED` | Pause / Android back in studio | Resume → `STUDIO`; Settings; Leave → `MAP` (progress saved, no penalty) | Dim overlay 30% |
| `FREEWEAVE` | Unlocked after `CMS-02-06` from map | Same bench rules, no blueprint, no rewards, no Sparks | Sandbox |
| `RESTORE` | From map or result | Restore pressed → `ANM-END-004` reveal → `MAP` | Costs Sparks; fixed order gates |
| `ERROR` | Storage write failure or content validation error | Retry; Continue offline | Friendly text, no raw codes |

#### 3.6 Edge cases

- **Rapid taps:** every screen transition, purchase, claim (Sparks, hint, restore) and button is debounced 300 ms; claims are idempotent (a commission's Sparks are granted once via `first_clear_only`).
- **Zero pins / one pin:** Weave disabled; pressing gives a soft toast, never an error sound.
- **Same item both pins:** allowed to drop; Weave returns Knot with the knot VFX; no state change.
- **Invalid drop:** card returns via `ANM-GP-004`; no message for empty space.
- **Pause / background during weaving:** the rules commit the result immediately at press; returning from background shows the committed result (no half-finished animation state).
- **App killed mid-commission:** progress saved after every discovery and placement; the commission reloads in its current state from the last save.
- **Storage full / read-only:** `SCR-ERROR-01` appears, save retry offered; gameplay continues in memory for the session; a P1 bug is logged if a write fails twice.
- **No valid moves:** impossible — any two tray items can be tried and nothing is consumed; hints always exist from the canonical path.
- **Duplicate Present press / double Weave press:** debounced; second ignored.
- **Rotation lock:** landscape only on phones (portrait shows a polite rotate prompt).

#### 3.7 Restart and quit

- Commission has no "restart": Clear Bench resets the bench for free; leaving via Pause → Leave saves all discoveries and returns to the map.
- Quit to menu from Pause needs no confirmation because nothing is lost (state saved continuously).
- Settings "Reset progress" requires a confirmation dialog (`AST-UI-015-warning`) with a typed-free double confirm, never a default action.

### 4. Objects, power-ups and obstacles

| Object ID | Name | Category | First commission | Behaviour and states | Physics values | Counter-play | Earning / use / limit | Psych rationale | Animation / sound IDs |
|---|---|---|---|---|---|---|---|---|---|
| `OBJ-001` | Cloth item (base or blended) | Resource / ingredient | CMS-01-01 | Base cloths: infinite in the tray once unlocked; blended cloths: infinite once discovered (Swatch Book) | N/A — 2D card, no physics | Fits Blend (with cloth) or Tailor (with trim) or Scarf (with keepsake) | 9 base + 21 blended cloths | Competence: ingredient for two shapes | `ANM-GP-001`, `ANM-GP-003`, `SFX-GP-001`, `SFX-GP-002` |
| `OBJ-002` | Trim item | Resource / ingredient | CMS-01-01 | Infinite once unlocked; never consumed | N/A | Fits Tailor (with cloth) or Adorn (with trim) | 17 base trims | Competence | `ANM-GP-001`, `ANM-GP-003` |
| `OBJ-003` | Keepsake (memory impression) | Resource / memory token | CMS-01-01 | Appears in the tray at the commission's start; can be woven as a Scarf ingredient with a cloth AND pinned in the Heart socket (unlimited impressions) | N/A | Fits Scarf (with cloth) or the Heart socket | 24 keepsakes, one per commission | Relatedness: the customer's memory is part of the craft | `ANM-GP-003`, `ANM-GP-016`, `SFX-GP-016` |
| `OBJ-004` | Garment item | Output / clothing piece | CMS-01-01 | Produced by Tailor; stays in Swatch Book for the Mannequin garment socket | N/A | Matches garment socket by exact aura | 24 garments | Competence, ownership | `ANM-GP-007`, `SFX-GP-007` |
| `OBJ-005` | Accessory item | Output / accessory piece | CMS-01-01 | Produced by Adorn or Scarf; stays in Swatch Book for the accessory socket | N/A | Matches accessory socket by exact aura | 24 accessories | Competence, self-expression | `ANM-GP-007`, `SFX-GP-007` |
| `OBJ-006` | Outfit record | Collection | CMS-01-01 | Created by Present Outfit; immutable gallery entry; replayable presentation | N/A | — | 24 outfits | Completion, ownership | `ANM-END-001`, `SFX-GP-018` |
| `OBJ-007` | Loom pin (x2) | Bench slot | CMS-01-01 | Holds one item each; states empty / hover / filled; swapping returns the old item to the tray | N/A | — | Always 2 | Calm clarity | `ANM-GP-005`, `SFX-GP-004` |
| `OBJ-008` | Result pedestal | Bench output | CMS-01-01 | Empty / charging / revealed; shows the last result | N/A | — | 1 | Anticipation | `ANM-GP-006`, `ANM-GP-007`, `SFX-GP-009` |
| `OBJ-009` | Mannequin garment socket | Goal socket | CMS-01-01 | Empty / valid / invalid / filled | N/A | Exact kind + aura | 1 | Clear goals | `ANM-GP-014`, `ANM-GP-015` |
| `OBJ-010` | Mannequin accessory socket | Goal socket | CMS-01-01 | Same as OBJ-009 | N/A | Exact kind + aura | 1 | Clear goals | `ANM-GP-014`, `ANM-GP-015` |
| `OBJ-011` | Mannequin heart socket | Goal socket | CMS-01-01 | Accepts only the commission keepsake | N/A | Exact item | 1 | Relatedness ritual | `ANM-GP-016`, `SFX-GP-016` |
| `OBJ-012` | Material tray | UI container | CMS-01-01 | Shows unlocked base materials for the commission (4-18 cards); scrolls when needed | N/A | — | Up to 19 cards incl. keepsake | Calm overview | `ANM-GP-020`, `SFX-GP-021` |
| `OBJ-013` | Swatch Book tray filter | UI container | CMS-01-01 | Tabbed view of discovered items (Cloths, Trims, Keepsakes, Garments, Accessories, Outfits, Recipes); items can be dragged from here to pins/sockets | N/A | — | 143 entries | Ownership, curiosity | `ANM-GP-022`, `SFX-GP-022` |
| `OBJ-014` | Aura chip | UI token | CMS-01-01 | Colour + icon + pattern for each aura (and grey); shown on cards, pins, sockets and hints | N/A | — | 8 chips | Non-colour-signal accessibility | `ANM-GP-019`, `AST-UI-008-*` |
| `OBJ-015` | Blueprint board | UI panel | CMS-01-01 | Holds the three requirement sockets with clue lines | N/A | — | 1 | Goal clarity | `ANM-UI-015` |
| `OBJ-016` | Memory Brief card | UI card | CMS-01-01 | Customer's request text and clues | N/A | — | 1 | Narrative transport | `ANM-CHAR-006` |
| `OBJ-017` | Pattern Notes button | Assist | CMS-01-01 | Opens the 3-tier free hint popup | N/A | — | Unlimited | Autonomy-supportive help | `ANM-UI-002`, `SFX-UI-007` |
| `OBJ-018` | Standard-Issue grey cloth / thread | Special material | CMS-03-02 | Grey (aura `[]`), unlocked after `RST-06`; pairs with one coloured item to "rekindle" it | N/A | Must pair with an aura item to carry colour | 2 grey base items | Theme: grey is a canvas | `ANM-GP-013`, `SFX-GP-013` |
| `OBJ-019` | Sparks (`CUR-01`) | Currency | CMS-01-01 | Earned on first completion and bonuses; spent on restorations and décor | N/A | — | Cap 9,999 | Goal gradient, progress | `ANM-UI-012`, `SFX-UI-013` |
| `OBJ-020` | Restoration room cards | Unlock | after CMS-01-02 | 7 rooms in fixed story order; each shows cost, unlock list and the world change | N/A | — | 7 | Ownership, visible world change | `ANM-END-004`, `SFX-UI-015` |
| `OBJ-021` | Weave Law card ("The Four Stitches") | Reference | CMS-01-01 | Always-available reference of the four shapes with pictograms | N/A | — | 1 | Learning support | `AST-UI-049-default` |
| `OBJ-022` | Outfit Gallery card | Collection | CMS-01-01 | 24 cards, locked/unlocked, opens presentation replay | N/A | — | 24 | Completion | `ANM-UI-015` |

**Power-ups:** none exist (no boosters, no consumables, no paid help). **Obstacles:** none in the hazard sense; the only "obstacle" is the deduction itself (aura requirements and the two-colour cap).

### 5. Physics and determinism

`N/A — not a physics game.` Aura sets, recipe lookup, socket matching and economy awards are deterministic pure functions over data; there is no rigidbody, no timer-driven simulation and no random outcome. Discovery chime pitch variation (2-4% SFX random pitch, `SFX-GP-007`) is audio-only and never affects rules. The rules layer is mirrored by `tools/verify_game_data.py` (2,305 checks) and a PlayMode replay test (`TC-GP-024`) must confirm the Unity implementation matches the JSON solutions.

### 6. Tutorial and onboarding

The tutorial lives inside `CMS-01-01` ("The Apprentice's Apron") and is built from 14 atomic steps. Every step highlights one control with a spotlight ring (`ANM-TUT-003`), a gloved hand (`ANM-TUT-001/002`) and one short line. The player can skip the tutorial from step 1 ("Skip tutorial"); returning players have a saved `tutorial_complete` flag and are offered a "Replay tutorial" entry in Settings. No pressure timer, no ads, no purchase prompts, and a wrong tap only gives a gentle ring wobble (`ANM-TUT-004`).

| Step | Target | Exact prompt text | One idea taught | Safe practice | Exit condition |
|---|---|---|---|---|---|
| `TUT-001` | Memory Brief card | "Grandma's letter: wear something of your own at the door." | A commission starts with a customer's memory | Read-only; nothing to fail | Tap Continue |
| `TUT-002` | Garment socket (aura chip Bloom) | "This socket wants a garment that carries Bloom - and only Bloom." | Sockets ask for an exact kind and exact aura | Look at the chip's icon and pattern | Tap the socket (shows tooltip) or Continue |
| `TUT-003` | Tray cards Mulberry Silk + Lace Trim | "Two Bloom items: a cloth and a trim. Cloth + trim makes a garment." | The Tailor shape | Hover/tap each card to see its aura | Player picks up Mulberry Silk |
| `TUT-004` | Drag path to the left pin | "Drag Mulberry Silk to a loom pin." | Pick up and drag | Wrong drop just returns the card | Mulberry Silk on a pin |
| `TUT-005` | Right pin | "Now the Lace Trim on the other pin." | Two pins make one weave | Can move cards freely | Lace Trim on the other pin |
| `TUT-006` | Weave button | "Press Weave." | Committing a weave | Button is ready; nothing is consumed | Weave pressed |
| `TUT-007` | Result pedestal + new card | "New pattern: Blossom Apron. It carries Bloom." | Discovery and the Swatch Book | Card flies to the tray; inspect freely | Tap the new card |
| `TUT-008` | Accessory socket (aura chip Ember) | "Now something warm: the accessory socket wants Ember." | Reading a second socket | — | Tap Continue |
| `TUT-009` | Lambswool + Grandma's Sewing Thimble | "Cloth + keepsake makes an accessory. Try Lambswool with the thimble." | The Scarf shape | Wrong pairs return gently | Both items on pins |
| `TUT-010` | Weave button | "Press Weave." | Second discovery | — | Discovery of Thimble-Warm Scarf |
| `TUT-011` | Mannequin garment socket | "Dress the mannequin: Blossom Apron on the garment socket." | Assembly | Can move pieces freely | Apron in socket |
| `TUT-012` | Mannequin accessory + heart sockets | "Thimble-Warm Scarf on the accessory socket. Pin Grandma's thimble in the heart." | Three parts make an outfit | — | All three sockets valid |
| `TUT-013` | Present Outfit button | "Press Present Outfit." | Presenting is the win moment | — | Presentation starts |
| `TUT-014` | Result screen | "Every first discovery gives Sparks. Try a commission on the map!" | Rewards and the map | — | Continue to the map; tutorial flag saved |

**Accessibility variants for every prompt:** text at 150% on the card; captions of every chime ("New pattern" label); reduced motion replaces hand travel with a static hand + arrow; sound-off uses captions and the VFX; keyboard equivalents (Tab/arrows + Enter) are shown when a keyboard is detected (`TUT-001..014` each have a keyboard path).

### 7. Hints, undo and assist

- **Pattern Notes (free, unlimited, no ads):** tapping the hint button (or pressing H) opens a popup with the next hint tier for the current commission:
  - **Tier 1 — Aura reading:** names the exact aura set of both sockets ("Garment socket wants exactly Sky + Ember. Accessory socket wants exactly Sky. Only one garment and one accessory in Veloria carry exactly those colours."). Always available; one tap shows it without advancing the counter until the player taps "Another note".
  - **Tier 2 — Ingredient nudge:** for the first canonical step whose result is not yet discovered, names the first ingredient and the kind + aura of the second ("Step 1: blend Homespun Linen with a cloth that carries Ember."). If everything is discovered it describes the mannequin placement.
  - **Tier 3 — Answer:** exact pair and result ("Weave Homespun Linen + Lambswool = Aviator Twill."), then the placement line.
  - All hint text is generated from the validated canonical solution in `data/commissions.json` (`hints.aura`, `hints.nudge`, `hints.answer`) so a hint can never be wrong. The engine skips lines whose step is already done.
- **Assist rules:** after **3 soft responses** in the same commission, offer quietly once: "Grandma's pencil taps the margin - want a nudge?" (accepting opens Tier 2; declining is remembered and never re-asked in that commission). After 3 more soft responses, offer Tier 3 once. Never a purchase prompt, never a modal, never repeated.
- **Unaided badge:** opening Pattern Notes in a commission clears its Unaided bonus (+10 Sparks); hints never block anything else.
- **Undo:** placements are reversible by dragging a card off a pin or socket (returns to its slot); **Clear Bench** returns every card to the tray for free; nothing is consumed, so there is no move counter to undo. The Swatch Book is append-only.

### 8. Failure and recovery

- There is **no fail screen**. The "failure" experience is the **soft response**: the two pinned cards part with a gentle VFX (`AST-VFX-015/016/017`), the plain-language caption explains the rule (No pattern yet / Too many colours - two at most / A thread paired with itself makes a knot / These two don't sit on the same bench seat), and the cards return to where they came from.
- **Recovery time:** the bench is interactive again as soon as the 320-360 ms soft-response animation ends (tap skips it instantly). There is no restart cost because nothing was lost.
- **Near-miss feedback:** never used, because there is no fail state and no chance outcome (`references/ethics.md` rule 9).
- **Leave and come back:** Pause → Leave saves all progress; the map node shows an "in progress" ribbon.
- **Storage error:** `SCR-ERROR-01` with Retry and Continue offline; never raw codes.

### 9. Mechanic list and rationale

| Mechanic ID | Name | Description and rules | Introduced | Mastery arc (learn → practice → expert) | Psych rationale (need, principle, evidence strength) | UX risk and mitigation |
|---|---|---|---|---|---|---|
| `MECH-001` | The Weave Law | Two different items of matching shape weave into a new item whose aura is the union (≤2) | CMS-01-01 | Learn the 4 shapes → predict which pairs can carry a socket's colours → plan multi-step chains in one pass | Competence, curiosity; self-determination theory (competence) — **Research**; information gap — **Limited** | Risk: looks like a black box → mitigation: aura chips on every card, `AST-UI-049` shape chart, Tier-1 hint |
| `MECH-002` | Discovery and Swatch Book | First-time recipe results are permanent; 143 entries; recipe cards fill in | CMS-01-01 | Discover 3 per commission → seek bonus discoveries → complete 143/143 | Curiosity, ownership; completion (endowment) — **Limited** | Risk: overwhelm → tabs + counts + "new" badges |
| `MECH-003` | Blueprint deduction | Sockets ask for exact kind + exact aura; shown with chips + clue lines | CMS-01-01 | Read literal clues → read riddles → deduce aura sets without the hint | Competence; goal clarity — **Heuristic** | Risk: clues too opaque → Tier 1 names the exact auras in plain words |
| `MECH-004` | Keepsake memory weaving | Keepsakes act as a Scarf ingredient and as the Heart socket token | CMS-01-01 | One scarf in the tutorial → keepsakes woven in later commissions → understands the memory-as-material idea | Relatedness (the customer's memory), meaning | Risk: confusion about re-using the keepsake → label "memory impression: can be woven and pinned" |
| `MECH-005` | Mannequin assembly and Present | Three sockets → Present Outfit → fashion show | CMS-01-01 | First assembly → quick assembly → presentation is the reward moment | Competence, pride; peak-end — **Heuristic** | Risk: anticlimax → reveal sequence + colour bloom + story beat |
| `MECH-006` | Grey rekindling | Grey items carry no aura; pairing with one coloured item results in that colour | CMS-03-02 | Learn that grey+colour keeps colour → use grey as canvas in outfits → final-chapter mastery with grey cloths | Curiosity, thematic meaning (sameness vs choice) | Risk: reading grey as "bad" → copy and art present grey as a canvas, not an enemy |
| `MECH-007` | Soft responses (no-fail) | NoResonance / Fray / Knot / InvalidShape; no cost, caption explains why | CMS-01-01 | Understand each caption → avoid the three limits → zero soft responses (Clean Weave) | Autonomy, safety; competence without punishment | Risk: brute force → aura chips make prediction easy; Clean Weave rewards thinking |
| `MECH-008` | Pattern Notes hints | Free 3-tier hints generated from the canonical solution; auto-assist nudge after 3 soft responses | CMS-01-01 | Tier 1 → Tier 2 → Tier 3; expert players never open it (Unaided badge) | Autonomy support; scaffolding — **Limited** | Risk: hints feel punitive → free, unlimited, never penalised; only the positive Unaided badge changes |
| `MECH-009` | Discovery chain | Consecutive discoveries raise the chime pitch up the pentatonic ladder (steps 1-8) | CMS-01-02 | Feels the chime climb → chains 3 discoveries in one commission → bonus discoveries extend chains | Competence feedback; reward prediction error — **Research** | Risk: pressure to chain → chain affects feedback only, never rewards |
| `MECH-010` | Sparks and badges | Base Sparks + discovery + Clean Weave + Unaided | CMS-01-01 | Earns first Sparks → sees spending choices → optimises only by choice | Progress; goal gradient — **Limited** | Risk: grind → base rewards alone fund every room (verified by the simulator) |
| `MECH-011` | Studio restoration | 7 rooms in fixed order cost Sparks; each unlocks base materials and visibly restores the studio | after CMS-01-02 | First room → routine → all 7 restored (studio whole) | Ownership, visible progress — **Heuristic** | Risk: spend regret → rooms are fixed order, no choice that can dead-end; décor only unlocks after the 7th room |
| `MECH-012` | Collections (Swatch Book and Gallery) | 143 items, 69 recipes, 24 outfits with presentation replay | CMS-01-01 | Fills a few pages → completes a chapter's outfits → 100% | Completion, ownership | Risk: "checklist fatigue" → collections are optional; no notification nagging |
| `MECH-013` | Free Weave sandbox | Unlocked after CMS-02-06; no blueprint, no rewards; every unlocked material and discovery available | after CMS-02-06 | Play → experiment with new combinations → test grey-then-colour recipes freely | Autonomy, curiosity | Risk: no goals → explicit "sandbox: no rewards" banner (`AST-UI-057`) |
| `MECH-014` | Memory Pages (story) | 57 beats, max two short lines, skippable, replayable | CMS-01-01 | Watches → skips → replays in the Story Replay archive | Relatedness, narrative transportation — **Heuristic** | Risk: interrupting flow → beats appear only at brief, result, chapter boundaries; always skippable |

### 10. Prototype acceptance criteria

- [x] Core mechanic (Weave Law + blueprint + present) can be explained in one sentence and is playable in the 3-commission prototype (CMS-01-01, CMS-01-03, CMS-02-01).
- [x] Player goal, rules, feedback and consequence are clear (aura chips, Weave Law card, clue lines, captions).
- [x] Win path and pause/exit paths work where applicable; there is no fail state, by design.
- [x] The one thing that must be fun (deduction → experiment → discovery) is the first thing the tutorial tests.
- [x] Every mechanic has a Psych Rationale and edge cases recorded.
- [x] No unsupported feature is included only because it is common in the genre (no boosters, lives, timers, energy, ads, gacha).
- [x] Prototype gate passes per `references/quality-gates-and-validation.md` — outcome recorded as `HOLD — awaiting prototype test results` in `test-notes.md` until a real build is played (never claimed PASS without evidence).

**Compliance note:** rules are deterministic and mirrored by `tools/verify_game_data.py`; all object/control/mechanic IDs are defined here and reused in `screens-and-ui.md`, `reward-map.md`, `test-notes.md`, `animation-audio.md` and `registers/traceability.csv`.

## 5. Reward map

## Reward Map — Fashion Studio Merge: The Threads of Memory

Owner: game designer + art/audio lead. The intensity ladder, sound-reward psychology, colour-combo rules and reward template are owned by `references/game-feel-and-reward.md`. Animation IDs live in `animation-audio.md`; sound IDs in `animation-audio.md`; reward text and numbers are wired in `mechanics.md` §3.4.

### 1. Visual dopamine-hit colour ladder (6 steps)

The base gameplay palette is calm: navy #26324A, cream paper #F6EEDC, oak #8A5A36 and aura chips at 70% saturation. The brightest colour is never a resting background; it appears only as a localised glow on the result pedestal, the outfit or the colour-bloom wave, and resets to calm when the chain ends.

| Step | Trigger | Base hex | Glow / flash hex | Particle / sprite | Scale or screen impulse | Duration (ms) | Sound pitch note | Haptic | Reward map row | Shape / pattern backup | Reduced-motion alternative |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | First weave press / pin fill | #F6EEDC thread cream | #FFE9A8 pale gold | 3 thread motes (`AST-VFX-001`, `ANM-FX-001`) | Pedestal ring scale 1.00 → 1.03 | 120 | C5 | `HAP-001` light | `DM-003` | Ring widens; "Weaving" text caption | Static ring, caption text, single chime |
| 2 | Discovery pop | #FFD98A warm lamp gold | #FFF3C4 | 8 petals (`AST-VFX-002`, `ANM-FX-002`) + ring burst (`AST-VFX-005`) | Card scale 1.00 → 1.06 → 1.02; pedestal glow +15% | 260 | D5 (or next pentatonic step) | `HAP-003` medium | `DM-007` | Petal shape burst + "New pattern" ribbon | Card appears with gold outline pulse and banner text |
| 3 | Strong chain (2nd+ consecutive discovery) | #F7A8CB blossom rose | #FFB86B | 16 petals + spiral ribbon (`AST-VFX-003`, `ANM-FX-003`) | Card scale 1.00 → 1.08; halo ring 1.10 | 340 | G5 → A5 (chain steps 4-5) | `HAP-003` medium | `DM-008` | Spiral ribbon shape + bigger star burst | Bigger static ribbon + "Chain x2" text badge |
| 4 | Grey rekindle / all sockets valid | #7FD8D2 tide teal → #FFD34D gold | #FFF0A8 | Rekindle wave (`AST-VFX-004`, `ANM-FX-004`), heart glow (`AST-VFX-012`) | Wave sweep from coloured item to grey item; socket ring scale 1.04 | 420 | A5 → C6 | `HAP-004` medium | `DM-010`, `DM-012` | Wave direction + stitched heart outline | Item card shows gold rim and caption "Grey rekindled"; static heart outline |
| 5 | Present Outfit payoff / Colour Bloom | #FFC94A full warm gold centre with aura colours radiating | #FFF6D0 | Confetti 48 (`AST-VFX-007`, `ANM-FX-007`) + bloom wave (`AST-VFX-008`, `ANM-FX-008`) + ribbon swirl (`ANM-FX-009`) | Outfit scale 1.00 → 1.05 → 1.00; camera push 3% | 900 (within the 3.2 s sequence) | G5-C6-E6 chord (`SFX-GP-018` after 250 ms quiet dip) | `HAP-006` | `DM-013`, `DM-014`, `DM-015` | Confetti shapes + stamp + "Colour returned" banner | Outfit art static, stamp + banner text, soft chime only |
| 6 | Chapter finale milestone / ending | #FFF0A8 hottest gold with all seven aura colours | #FFFFFF-free warm bloom (#FFF3C4 core, no white flash) | Confetti 96 + fireflies (`ANM-FX-011`) + full bloom wave | Chapter banner unfurl; no camera shake beyond 2 px | 2400-6000 | Full fanfare `MUS-012` / ending theme `MUS-015` | `HAP-007` double pulse | `DM-018`, `DM-019`, `DM-020`, `DM-022`, `DM-026` | Banner + stamp + tableau text caption | Static tableau card with chapter banner, caption and stamp; no confetti or wave |

Rules honoured: escalate within a chain then reset; never stack intensity 4-6 back to back (after every presentation the next discovery returns to step 1-2); no flash exceeds 3 per second; every step has a shape/pattern and text backup; the hottest colours belong to skilled play and discovery, never to payment or chance (there is none in the game).

### 2. Reward map

| ID | Moment | Trigger | Player expectation | Skill-based surprise | Visual | Sound | Haptic | Timing | Level (1-6) | Frequency | Need served (need, principle, evidence strength) | Reduced-motion version | Colour-combo step (1-6 or N/A) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `DM-001` | Item card pickup | Player picks up any card | Card lifts and follows the finger | None (baseline tick) | Card lift 10 px, 3 degree tilt (`ANM-GP-001`) | `SFX-GP-001` (3 variants) | `HAP-001` | ≤100 ms from input; 120 ms lift | 1 | Every pickup (hundreds per session) | Competence — immediate feedback (self-determination, Research) | Card rim highlight only | N/A |
| `DM-002` | Drop on a Loom pin | Card released on a pin | Card sits on the pin, ring glows | Swapping a filled pin keeps the old card at hand | Pin ring glow in aura colours (`ANM-GP-003/005`) | `SFX-GP-002` | `HAP-001` | 180 ms settle | 1 | Every placement | Competence (competence, Limited) | Ring lights instantly, no squash | N/A |
| `DM-003` | Weave pressed and charging | Weave pressed with two valid pins | Threads spin and something will happen | Charge shows a small aura-tinted thread twist | Magic circle (`ANM-FX-006`), threads spiral (`ANM-GP-006`), pedestal ring scale 1.03 | `SFX-GP-005` + `SFX-GP-006` loop | `HAP-001` | 70 ms press travel, 900 ms charge | 1 | Every weave | Competence; anticipation (reward prediction error, Research) | Static pedestal ring + "Weaving..." caption | 1 |
| `DM-004` | No-resonance soft response | Valid-shape pair with no recipe | Items return gently, nothing lost | None — comfort beat | Pale thread puff (`ANM-FX-015`), cards arc back | `SFX-GP-010` (3 variants, descending muted pluck) | N/A | 360 ms; bench live again on tap | 1 | Frequent early, rare later | Autonomy — failure without punishment (competence-supportive, Limited) | Caption "No pattern yet - the threads part gently" + static puff icon | N/A |
| `DM-005` | Fray soft response | Pair whose aura union has 3 colours | Gentle explanation of the two-colour cap | None — learning cue | Three coloured threads spring apart (`ANM-FX-016`) | `SFX-GP-011` | N/A | 360 ms | 1 | Occasional | Competence — teaches the cap (competence, Limited) | Caption "Too many voices - two colours at most" | N/A |
| `DM-006` | Knot soft response | Same item on both pins | "A thread paired with itself makes a knot" | None — reinforces non-identical merge | Knot loop ties/unties (`ANM-FX-017`) | `SFX-GP-012` | N/A | 320 ms | 1 | Occasional | Competence (competence, Limited) | Caption + static knot icon | N/A |
| `DM-007` | Discovery burst | A recipe resolves to a new item | A new item appears and flies to the tray | Extra aura trail for Spark/Sky results; keepsake scarf adds a heart glow | Ring burst (`ANM-FX-005`) + petal pop (`ANM-FX-002`) + banner sweep (`ANM-GP-012`) | `SFX-GP-007` (pentatonic step) + `SFX-GP-009` after 250 ms quiet dip | `HAP-003` | Reveal 720 ms; quiet dip 250 ms | 2 | 3-5 per commission | Curiosity, competence — discovery reward (information gap, Limited; reward prediction error, Research) | Card appears with gold outline pulse, banner text "New pattern: {name}" | 2 |
| `DM-008` | Chain discovery | 2nd and later consecutive discovery in one commission | Chime climbs with each discovery | Higher pitch step and bigger petal spiral than the previous one | Petal spiral (`ANM-FX-003`), halo ring | `SFX-GP-007-v2..v5`, then `SFX-GP-008-v1..v3` (C5 to E6, cap 8) | `HAP-003` | 340 ms per step | 3 | Up to 6 per commission (cap at step 8) | Competence — visible skill escalation (Limited) | Bigger ribbon + "Chain x{n}" text badge | 3 |
| `DM-009` | Keepsake scarf discovery | A Scarf-shape recipe (cloth + keepsake) is discovered | The keepsake becomes part of a wearable piece | Soft heart-shaped glow appears behind the card | Heart glow (`ANM-FX-012`) + petal pop | `SFX-GP-007` + `SFX-GP-016` | `HAP-002` | 720 ms | 2 | 3 commissions have canonical scarf accessories; bonus discoveries possible | Relatedness — the customer's memory is worn (narrative transportation, Heuristic) | Card with heart outline and caption | 2 |
| `DM-010` | Grey rekindle | A recipe's result carries an aura inherited from a grey + coloured pair | Grey turns colourful | The wave travels from the coloured ingredient into the grey one | Rekindle wave (`ANM-FX-004`) + gold rim | `SFX-GP-013` | `HAP-004` | 820 ms | 3 | 2 canonical commissions + bonus discoveries | Curiosity, meaning — "grey is a canvas" (autonomy, Limited) | Result card shown with gold rim and caption "Grey rekindled" | 4 |
| `DM-011` | Socket fill | Garment or accessory dropped on a matching mannequin socket | The piece clips in | Aura-matched sparkle | Socket ring closes (`ANM-GP-014`) | `SFX-GP-014` | `HAP-002` | 300 ms | 2 | Twice per commission | Competence (competence, Limited) | Ring closes with stitched check seam, no sparkle | N/A |
| `DM-012` | All sockets valid (heart pin) | Third socket becomes valid | Present Outfit lights up | Heart glow breathes if the keepsake is pinned | Heart glow loop (`ANM-FX-012`) + button ready glow (`ANM-GP-017`) | `SFX-GP-016` | `HAP-004` | 500 ms chime + 1400 ms breathing loop | 3 | Once per commission | Competence, relatedness (competence and relatedness, Limited) | Static gold heart outline + bright button rim | 4 |
| `DM-013` | Present Outfit reveal | Present Outfit pressed with three valid sockets | A celebration for the finished outfit | Outfit aura colours swirl through the ribbon and confetti | Outfit reveal (`ANM-END-001`), ribbon swirl (`ANM-FX-009`), confetti (`ANM-FX-007`), Mira cheer (`ANM-CHAR-003`) | `SFX-GP-017`, 250 ms quiet dip, `SFX-GP-018` fanfare, `SFX-GP-019` shimmer | `HAP-006` | 3.2 s sequence (4.5 s story) | 4 | Once per commission | Pride, competence — peak-end (Heuristic) | Outfit art static with stamp and caption; soft chime | 5 |
| `DM-014` | Colour Bloom | First completion of a commission in a still-grey district | The district gets its colour back | Colour wave sweeps wider as the chapter fills | Bloom wave (`ANM-END-002`, `ANM-FX-008`) across the backdrop | `SFX-GP-013` + `SFX-GP-019` | `HAP-004` | 1600 ms | 4 | Once per commission (24 ever) | Ownership, meaning — visible world change (Heuristic) | Backdrop swaps to the coloured version with banner "Colour returned" | 5 |
| `DM-015` | Result afterglow | Commission Complete screen opens | Sparks count up, badges, outfit card | Discovery bonus rows appear one by one as they are counted | Spark count-up (`ANM-UI-012`), stamp press (`ANM-UI-019`), badges (`ANM-UI-017`) | `SFX-UI-013` ticks, `SFX-UI-015` stamp, `MUS-013` sting | `HAP-005` | Count-up 600 ms; total screen dwell unlimited | 4 | Once per commission | Completion, pride — closure (Zeigarnik balance, Limited) | Numbers shown at final value; stamp static; same text | 5 |
| `DM-016` | Clean Weave badge | Commission had zero soft responses | A badge for careful thinking | Small extra star burst on the badge | Badge stamp (`ANM-UI-017`) + star burst (`ANM-FX-018`) | `SFX-UI-012` | `HAP-005` | 340 ms | 3 | Positive-only; at most once per commission | Competence — mastery signal (Limited) | Badge appears static with check emblem | 4 |
| `DM-017` | Unaided badge | Commission completed without opening Pattern Notes | A badge for solving it alone | Star twinkle | Badge stamp + star burst | `SFX-UI-012` | `HAP-005` | 340 ms | 3 | Positive-only; at most once per commission | Competence, autonomy (competence and autonomy, Limited) | Badge appears static | 4 |
| `DM-018` | Studio restoration reveal | Sparks spent on a room restoration | A room comes back to life | New materials slide onto the shelf with the light sweep | Room light sweep (`ANM-END-004`), vignette reveal | `SFX-UI-015`, `SFX-UI-016` | `HAP-004` | 2600 ms | 5 | 7 times per playthrough | Ownership — visible progress (endowment, Limited) | Static restored vignette with caption "The Cutting Room is restored" | 6 |
| `DM-019` | Chapter finale fashion show | Story commission presented (CMS-01-06, CMS-02-06, CMS-03-06, CMS-04-06) | A bigger show than usual | The whole district colour flood with supporting portraits reacting | Extended presentation (`ANM-END-003`), banner unfurl (`ANM-MAP-007`) | `MUS-012`, `SFX-GP-018`, `SFX-GP-019` | `HAP-006`, `HAP-007` | 4.5 s sequence | 5 | 4 times per playthrough | Pride, relatedness — chapter climax (peak-end, Heuristic) | Static outfit card, chapter banner, caption, stamp | 6 |
| `DM-020` | New chapter unlocked | Chapter opener beat begins | A new part of the city | A chapter banner unfurls with district plate | Banner (`ANM-MAP-007`), plate slide (`ANM-MAP-006`) | `SFX-UI-016`, `MUS-014` | `HAP-007` | 480 ms banner + 6 s sting | 5 | 3 times per playthrough (CH-02..CH-04) | Curiosity, progress (curiosity and progress, Limited) | Static banner and plate | 6 |
| `DM-021` | Collection page complete | All items of a Swatch Book tab or a Gallery chapter are found | A tidy completion mark | Page gets a gold stitch ribbon | Page flip-in (`ANM-GP-022`) + ribbon stamp | `SFX-GP-022`, `SFX-UI-015` | `HAP-005` | 420 ms | 4 | Up to 11 pages (7 Swatch tabs + 4 gallery chapters) | Completion, ownership (completion and ownership, Limited) | Page shows ribbon stamp statically | 5 |
| `DM-022` | Studio fully restored | 7th room restored | The studio is whole; décor unlocks | All restored vignettes glow together once | Full studio vignette tableau + fireflies | `MUS-014` | `HAP-007` | 3 s tableau | 6 | Once per playthrough | Ownership — legacy milestone (endowment, Limited) | Static full-studio tableau with caption | 6 |
| `DM-023` | Pattern Notes hint | Player opens a hint tier | A clear, kind nudge | Tier text names exactly what to try next | Note card (`AST-UI-042-*`) + button focus | `SFX-UI-007` | N/A | 180 ms popup | 1 | Unlimited | Autonomy — help without punishment (autonomy support, Limited) | Same static note card | N/A |
| `DM-024` | Customer memory returns | Result screen after a commission | The customer smiles; a thank-you line | Portrait swaps to joy or touched with a signature motif | Portrait react (`ANM-CHAR-007/008`) + sparkles | `SFX-CHAR-030` or `SFX-CHAR-031` + character motif | `HAP-002` | 520-900 ms | 4 | Once per commission | Relatedness — the person behind the puzzle (self-determination relatedness, Research) | Joy/touched portrait static with glow | N/A |
| `DM-025` | Free Weave discovery | A new recipe is discovered in Free Weave | Discovery without Sparks | Free-weave ribbon instead of reward banner | Discovery burst (`ANM-END-006`) + teal ribbon | `SFX-GP-009` | `HAP-003` | 720 ms | 2 | Unlimited | Curiosity, autonomy (curiosity and autonomy, Heuristic) | Static card + teal ribbon | 2 |
| `DM-026` | Ending colour flood | Finale beat STB-056 after CMS-04-06 | The whole city gets its colour | All 24 outfits appear on dress forms as fireflies rise | Ending sequence (`ANM-END-005`) | `MUS-015` | `HAP-007` | 6000 ms | 6 | Once per playthrough | Meaning, pride — climax and closure (peak-end, Heuristic) | Static illustrated tableau with caption | 6 |
| `DM-027` | Commission node unlocks on the map | A commission's prerequisite completes | The next node lights | Medallion swings and settles | Node drop and swing (`ANM-MAP-001`) + path draw (`ANM-MAP-003`) | `SFX-UI-016` | `HAP-002` | 520 ms | 2 | 23 times per playthrough | Progress, curiosity (progress and curiosity, Limited) | Node lit statically with a star | N/A |

### 3. Checklist

- [x] Every key moment has a row: actions (`DM-001..003`), soft responses (`DM-004..006`), discoveries (`DM-007..010`, `DM-025`), assembly (`DM-011..013`), payoff (`DM-013..015`), badges (`DM-016..017`), milestones (`DM-018..022`, `DM-026..027`), hints (`DM-023`), character warmth (`DM-024`).
- [x] Every row has exact ms timing and a level from the 1-6 ladder.
- [x] Every row has a need + principle + evidence strength (Research / Limited / Heuristic).
- [x] Every row has a reduced-motion version.
- [x] Every row names its colour-combo step or `N/A`; no colour-only signal (every step pairs with shape, icon, pattern, text or sound).
- [x] No reward value is tied to payment or chance; previews match payoff (the map preview shows the commission's title and customer, never an inflated reward).
- [x] No intensity 4-6 rows are stacked back to back: the result screen (`DM-015`) is followed by calm map play before the next presentation.

**Compliance note:** DM rows are referenced by `animation-audio.md` (sheet triggers) and `screens-and-ui.md` (result and presentation); `tools/validate_package.py` checks all 27 IDs resolve.

## 6. Levels and content design

## Levels and Content Design — Fashion Studio Merge: The Threads of Memory

Owner: content designer. Content unit = the **commission** (`CMS-<chapter>-<nn>`). Machine-readable data: `data/commissions.json` (`schema: fsm-commission/1`) and `data/catalog.json` (`schema: fsm-catalog/1`). Ownership of the economy is in `economy.md`; story beats in `narrative.md`; rules in `mechanics.md`.

### 1. Structure

- **Launch content:** 4 chapters x 6 commissions = **24 commissions** (`CMS-01-01`..`CMS-04-06`), plus **Free Weave** sandbox mode unlocked after `CMS-02-06`.
- **Chapter titles:** CH-01 Grandma's Studio (Threadneedle Lane), CH-02 A City of Styles (Boutique Row), CH-03 The Grey Season (Evenhem Plaza), CH-04 The Last Collection (Palace Hill & the Attic).
- **Tiers:** TUTORIAL (1), EASY (5), MEDIUM (6), HARD (6), EXPERT (6).
- **Types:** `tutorial` (1: CMS-01-01), `standard` (18), `story` (5: CMS-01-06, CMS-02-06, CMS-03-06, CMS-04-05, CMS-04-06 — extended presentation, chapter or emotional climax), sandbox (Free Weave). Every commission is no-fail; there are no timed, lives or score limits anywhere.
- **Relief cadence:** a sawtooth: each new mechanic ramps over about 3 commissions and is followed by a relief commission (e.g. CMS-01-04 after two new shapes; CMS-02-04; CMS-03-02 and CMS-03-04 in the grey chapter; CMS-04-05 is an emotional story beat with familiar shapes).
- **New element cadence:** something new appears in almost every chapter cluster: new shapes (CMS-01-02 Blend, CMS-01-03 Adorn), new auras (CMS-02-01 Melody, CMS-02-03 Crown, CMS-03-01 Spark), grey rekindle (CMS-03-02), new materials via restorations (RST-01..07). No gap between new elements exceeds 3 commissions.
- **Total canonical weaves:** 69 (21 blends + 24 garments + 24 accessories); 24 outfits; 143 discoverable items.
- **Expected time (ASM):** tutorial 3 min, easy 4 min, medium 5.5 min, hard 7 min, expert 8.5 min, story commissions +1 min; full playthrough about 2.5-3 h plus collection.

### 2. Difficulty curve (all 24 commissions)

Target first-try success values are `ASM` starting values (about 90% in the first 10, 50-78% later) and are validated in the Gate 4 prototype and content-round playtests. Time is the expected completion time (ASM). Every level follows the emotional arc in `references/game-feel-and-reward.md` (setup, struggle, insight, payoff, afterglow, teaser).

| ID | Title | Ch | Tier | Type | New element | Auras (garment / accessory) | Weaves | Target first-try success (ASM) | Avg. time | Psych target | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `CMS-01-01` | The Apprentice's Apron | 01 | TUTORIAL | tutorial | Tailor + Scarf shapes; aura chips; discovery; mannequin; Present | Bloom / Ember | 2 | ~95% (guided) | 3:00 | Safety and confidence | Tutorial with 14 steps (mechanics.md §6), guided first-try ~95% |
| `CMS-01-02` | The Postman's Raincloak | 01 | EASY | standard | Blend shape (cloth + cloth); first discovery chain | Ember + Tide / Tide | 3 | ~90% | 4:00 | Curiosity and early mastery | Ramp 1 of 3 |
| `CMS-01-03` | The Retired Pilot | 01 | EASY | standard | Adorn shape (trim + trim); pair-aura accessory not yet shown | Sky + Ember / Sky | 3 | ~88% | 4:00 | Curiosity and early mastery | Ramp 2 of 3; Retired Pilot from the brief |
| `CMS-01-04` | The Flower-Seller's Festival Dress | 01 | EASY | standard | Relief: same shapes as 03, new theme and materials | Bloom + Tide / Bloom | 3 | ~92% | 4:00 | Curiosity and early mastery | Relief after ramp |
| `CMS-01-05` | The Ferrywoman's Greatcoat | 01 | EASY | standard | Pair-aura accessory (sky + tide) - accessory now needs two auras | Sky + Tide / Sky + Tide | 3 | ~85% | 4:00 | Curiosity and early mastery | Ramp 3 of 3 |
| `CMS-01-06` | The Lantern-Maker's Festival Cape | 01 | EASY | story | Story commission: pair accessory + ember+bloom garment; festival Colour Bloom | Ember + Bloom / Sky + Ember | 3 | ~85% | 4:00 +1:00 show | Curiosity and early mastery | Chapter 1 finale; unlocks RST-03 |
| `CMS-02-01` | The Lonely Musician | 02 | MEDIUM | standard | New aura Melody via RST-03 (Opera Satin, Bow Tie); Scarf accessory with the keepsake | Ember + Melody / Melody | 3 | ~78% | 5:30 | Competence through cross-aura blends | Chapter 2 opener; new aura introduced safely |
| `CMS-02-02` | The Ballet Dancer's Tutu | 02 | MEDIUM | standard | Melody + Bloom blend; Adorn pair of two new trims | Bloom + Melody / Bloom + Melody | 3 | ~75% | 5:30 | Competence through cross-aura blends | Ramp 1 of 3 |
| `CMS-02-03` | The Opera Singer's Stage Gown | 02 | MEDIUM | standard | New aura Crown via RST-04 (Midnight Velvet, Gold Thread); Adorn with a trim pair | Melody + Crown / Melody + Crown | 3 | ~72% | 5:30 | Competence through cross-aura blends | Ramp 2 of 3 |
| `CMS-02-04` | The Mayor's Ceremonial Coat | 02 | MEDIUM | standard | Relief: Crown-only accessory (Crest Chain) after RST-05 | Ember + Crown / Crown | 3 | ~78% | 5:30 | Competence through cross-aura blends | Relief after ramp |
| `CMS-02-05` | The Palace Archivist's Heritage Coat | 02 | MEDIUM | standard | Sky + Crown blend; Crest Button used as a Tailor trim | Sky + Crown / Sky + Crown | 3 | ~68% | 5:30 | Competence through cross-aura blends | Ramp 3 of 3 |
| `CMS-02-06` | The Children's Choir Parade Cape | 02 | MEDIUM | story | Story commission: Sky + Melody blend and a bell-feather pin; parade and vans | Sky + Melody / Sky + Melody | 3 | ~70% | 5:30 +1:00 show | Competence through cross-aura blends | Chapter 2 finale; unlocks RST-06 and Free Weave |
| `CMS-03-01` | The Little Inventor's Flight Suit | 03 | HARD | standard | New aura Spark via RST-06 (Tinker's Twill, Copper Wire, Gear Button); Adorn pair of spark trims | Sky + Spark / Spark | 3 | ~64% | 7:00 | Meaning and application (grey rekindle) | Chapter 3 opener; grey materials also unlocked |
| `CMS-03-02` | The Loom Operator's Rekindled Apron | 03 | HARD | standard | Grey rekindle: grey cloth + aura trim = single-aura garment (EMBER) | Ember / Ember + Bloom | 2 | ~78% | 7:00 | Meaning and application (grey rekindle) | Teaches grey rekindle; only 2 weaves (no blend) - a friendly step into Ch3 |
| `CMS-03-03` | The Lamplighter's Glow Coat | 03 | HARD | standard | Ember + Spark blend; Adorn with Brass Button + Copper Wire | Ember + Spark / Ember + Spark | 3 | ~60% | 7:00 | Meaning and application (grey rekindle) | Ramp 2 of 3 |
| `CMS-03-04` | The Evenhem Clerk's Sunday Coat | 03 | HARD | standard | Grey rekindle again (TIDE single-aura garment) + TIDE+SPARK accessory | Tide / Tide + Spark | 2 | ~74% | 7:00 | Meaning and application (grey rekindle) | Relief: 2 weaves, known shapes |
| `CMS-03-05` | The Harbour Chorister's Song Dress | 03 | HARD | standard | Tide + Melody blend; trim pairs across old and new auras | Tide + Melody / Tide + Melody | 3 | ~58% | 7:00 | Meaning and application (grey rekindle) | Ramp 3 of 3 |
| `CMS-03-06` | The Master Tailor's Reformer's Coat | 03 | HARD | story | Story commission: Crown + Spark blend, Gold Thread tailor; the Gala | Crown + Spark / Crown + Spark | 3 | ~60% | 7:00 +1:00 show | Meaning and application (grey rekindle) | Chapter 3 finale; unlocks RST-07; cliffhanger |
| `CMS-04-01` | The Schoolteacher's First-Day Dress | 04 | EXPERT | standard | RST-07 materials available (Firefly Tulle, Heirloom Lace, Star Sequins); Sky + Bloom blend with new relief trim patterns | Sky + Bloom / Bloom + Tide | 3 | ~56% | 8:30 | Mastery, empathy and closure | Chapter 4 opener; all bases on the shelf |
| `CMS-04-02` | The Admiral's Greatcoat | 04 | EXPERT | standard | Tide + Crown blend finished with Heirloom Lace (R7 trim) | Tide + Crown / Tide + Crown | 3 | ~52% | 8:30 | Mastery, empathy and closure | Ramp 1 of 3 |
| `CMS-04-03` | The Lightkeeper's Storm Coat | 04 | EXPERT | standard | Tide + Spark blend with Star Sequins (R7 trim); Sky + Spark accessory with Feather + Gear | Tide + Spark / Sky + Spark | 3 | ~50% | 8:30 | Mastery, empathy and closure | Ramp 2 of 3 |
| `CMS-04-04` | The Music-Box Maker's Waltz Coat | 04 | EXPERT | standard | Melody + Spark blend; Bow + Gear accessory | Melody + Spark / Melody + Spark | 3 | ~50% | 8:30 | Mastery, empathy and closure | Ramp 3 of 3 |
| `CMS-04-05` | Voss's Firefly Coat | 04 | EXPERT | story | Story commission: Bloom + Spark with Firefly Tulle; Voss's firefly memory | Bloom + Spark / Bloom + Spark | 3 | ~54% | 8:30 +1:00 show | Mastery, empathy and closure | Emotional turn; R7 materials |
| `CMS-04-06` | The Forgotten Queen's Childhood Dress | 04 | EXPERT | story | Story finale: Bloom + Crown blend from Midnight Velvet + Firefly Tulle, Heirloom Lace tailor, Heirloom Lace + Petal Button ribbon | Bloom + Crown / Bloom + Crown | 3 | ~52% | 8:30 +1:00 show | Mastery, empathy and closure | Final commission; ending sequence and epilogue |

**Sawtooth check:** ramp groups CMS-01-02→01-03→01-04 (relief), CMS-02-01→02-02→02-03→02-04 (relief), CMS-03-01→03-02 (taught relief) →03-03→03-04 (relief) →03-05→03-06, CMS-04-01→04-02→04-03→04-04→04-05 (emotional beat, familiar shapes) →04-06 finale. No hard ramp is followed directly by another harder step without a relief beat within 3 commissions.

### 3. Content unit data format

Schema version `fsm-commission/1`; one file `data/commissions.json` holds all 24 commissions; the catalog (items, recipes, restorations, economy) is `data/catalog.json` (`fsm-catalog/1`).

| Field | Rule |
|---|---|
| `id` | `CMS-<chapter 01-04>-<nn 01-06>`, unique, ordered |
| `n` | 1..24 global order; determines the available crate and save progress |
| `chapter` | existing chapter ID `CH-01`..`CH-04` |
| `title`, `brief` | non-empty localized strings (`strings/cms.<id>.brief`) |
| `type` | `tutorial` / `standard` / `story` |
| `tier` | `TUTORIAL` / `EASY` / `MEDIUM` / `HARD` / `EXPERT` |
| `customer` | character ID `CH-01`..`CH-24` |
| `blueprint.garment` | kind GARMENT, aura list (1-2 sorted auras), clue text, exactly one solution item whose kind and aura match exactly |
| `blueprint.accessory` | kind ACCESSORY, same rules |
| `blueprint.keepsake` | the commission's keepsake item (kind KEEPSAKE), always present in the crate |
| `outfit_item` / `outfit_name` | the OUTRO outfit record added to the Gallery on win |
| `crate` | unlocked base items at `n` (START + restorations with gate < n) + the keepsake |
| `new_bases` | base items unlocked since commission `n-1` |
| `canonical_weaves` | ordered recipe IDs: optional BLEND, then TAILOR (garment), then ADORN/SCARF (accessory); every ingredient is in the crate or produced earlier |
| `discoveries` | the canonical recipe results + outfit item |
| `hints` | `aura` (tier 1), `nudge[]` (tier 2 lines), `answer[]` (tier 3 lines), generated from the canonical path |
| `expected_time_s` | starting value by tier (+60 s for story) |
| `reward_base_sparks` | 30 / 40 / 50 / 60 by chapter |
| `story` | intro and outro beat IDs `STB-*` |
| `full_sample` | true for the 8 commissions fully written up in §5 |

**Validation rules (implemented by `tools/verify_game_data.py`, 2,305 checks PASS):** unique ordered IDs; allowed kinds/auras; the Weave Law invariant for all 69 recipes (result aura = sorted union, ≤ 2 auras, shapes match kinds, no identical pair, no duplicate pair); each commission's garment and accessory requirements are unique in the whole catalog; each canonical path replays in order from the crate and prior discoveries; target garment and accessory were not discoverable before the commission; every base unlock is gated at or before the commission that needs it; the minimum no-bonus economy funds each restoration at its gate; 143/143 items reachable.

**Example (abridged `CMS-01-03` entry from `data/commissions.json`):**

```json
{
 "id": "CMS-01-03",
 "n": 3,
 "chapter": "CH-01",
 "title": "The Retired Pilot",
 "type": "standard",
 "tier": "EASY",
 "customer": "CAST-03",
 "blueprint": {
  "garment": {
   "kind": "GARMENT",
   "aura": [
    "SKY",
    "EMBER"
   ],
   "solution_item": "ITM-057"
  },
  "accessory": {
   "kind": "ACCESSORY",
   "aura": [
    "SKY"
   ],
   "solution_item": "ITM-058"
  },
  "keepsake": {
   "item": "ITM-029"
  }
 },
 "outfit_item": "ITM-122",
 "crate": [
  "ITM-001",
  "ITM-002",
  "ITM-003",
  "ITM-004",
  "ITM-010",
  "ITM-011",
  "ITM-012",
  "ITM-013",
  "ITM-014",
  "ITM-015",
  "ITM-029"
 ],
 "canonical_weaves": [
  "ITM-001 + ITM-002 -> ITM-056",
  "ITM-056 + ITM-015 -> ITM-057",
  "ITM-014 + ITM-010 -> ITM-058"
 ],
 "hints": {
  "aura": "Garment socket wants exactly Sky + Ember. Accessory socket wants exactly Sky. On...",
  "nudge": "Step 1: blend Homespun Linen with a cloth that carries Ember."
 },
 "expected_time_s": 240,
 "reward_base_sparks": 30,
 "story": {
  "intro": "STB-006",
  "outro": "STB-007"
 },
 "full_sample": true
}
```

### 4. Eight full sample commissions

Two samples per chapter: TUTORIAL (`CMS-01-01`), EASY (`CMS-01-03`), story/EASY (`CMS-01-06`), MEDIUM (`CMS-02-01`, `CMS-02-05`), HARD with grey rekindle (`CMS-03-02`), EXPERT (`CMS-04-03`) and the story finale (`CMS-04-06`). Each sample lists layout, objects, goal, limits (none), star/badge conditions, intended solution, teaching purpose, expected time, Psych Rationale and how it follows the data format.

#### CMS-01-01 — The Apprentice's Apron (TUTORIAL, tutorial)

- **Customer:** Mira (Protagonist — apprentice designer). **Intro beat:** `STB-002`; **outro beat:** `STB-003`.
- **Goal (blueprint):** Garment socket = exactly **Bloom** — clue: "“Make it bloom when I open the studio door.”"; Accessory socket = exactly **Ember** — clue: "“And keep my thimble close, warm as her hand.”"; Heart socket = **Grandma's Sewing Thimble** (Ember). Outfit record: **Apprentice's Apron**.
- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.
- **Objects in the crate (9 cards):** Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Ribbon, Brass Button, Lace Trim, Sail Thread, Grandma's Sewing Thimble. New base materials this commission: Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Ribbon, Brass Button, Lace Trim, Sail Thread.
- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.
- **Intended solution (2 weaves):** 1) Mulberry Silk + Lace Trim = Blossom Apron (RCP-001); 2) Lambswool + Grandma's Sewing Thimble = Thimble-Warm Scarf (RCP-002). Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.
- **Hints (generated):** Tier 1 — Garment socket wants exactly Bloom. Accessory socket wants exactly Ember. Only one garment and one accessory in Veloria carry exactly those colours. Tier 2 — Step 1: tailor Mulberry Silk with a trim that carries Bloom. Step 2: fold Lambswool with the keepsake (Ember). Dress the mannequin: Blossom Apron in the garment socket, Thimble-Warm Scarf in the accessory socket, Grandma's Sewing Thimble in the heart socket, then press Present Outfit. Tier 3 — Weave Mulberry Silk + Lace Trim = Blossom Apron. Weave Lambswool + Grandma's Sewing Thimble = Thimble-Warm Scarf. Place Blossom Apron + Thimble-Warm Scarf + Grandma's Sewing Thimble on the mannequin and press Present Outfit.
- **Teaching purpose / new element:** Tailor + Scarf shapes; aura chips; discovery; mannequin; Present. Grandma's margin note: Tailor a garment from one cloth and one trim. Fold a cloth with a keepsake to make an accessory.
- **Expected difficulty and time:** ~95% (guided) target first-try success (ASM); about 3:00 expected (180 s data value).
- **Psych Rationale:** Safety and confidence — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).
- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries Bloom (`ITM-051` Blossom Apron) and exactly one accessory carries Ember (`ITM-052` Thimble-Warm Scarf); both are first obtainable in this commission.

#### CMS-01-03 — The Retired Pilot (EASY, standard)

- **Customer:** Captain Tavi (Recurring client — the Retired Pilot). **Intro beat:** `STB-006`; **outro beat:** `STB-007`.
- **Goal (blueprint):** Garment socket = exactly **Sky + Ember** — clue: "“Sky and ember - the cold blue above and the warm engine behind me.”"; Accessory socket = exactly **Sky** — clue: "“And something that flutters like my scarf in the wind - sky alone.”"; Heart socket = **First-Solo Wing Pin** (Sky). Outfit record: **Skybound Aviator**.
- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.
- **Objects in the crate (11 cards):** Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Ribbon, Brass Button, Lace Trim, Sail Thread, Feather Trim, Leather Cord, First-Solo Wing Pin. New base materials this commission: Feather Trim, Leather Cord.
- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.
- **Intended solution (3 weaves):** 1) Homespun Linen + Lambswool = Aviator Twill (RCP-006); 2) Aviator Twill + Leather Cord = Flight Jacket (RCP-007); 3) Feather Trim + Ribbon = Windblown Scarf (RCP-008). Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.
- **Hints (generated):** Tier 1 — Garment socket wants exactly Sky + Ember. Accessory socket wants exactly Sky. Only one garment and one accessory in Veloria carry exactly those colours. Tier 2 — Step 1: blend Homespun Linen with a cloth that carries Ember. Step 2: tailor Aviator Twill with a trim that carries Ember. Step 3: adorn Feather Trim with a trim that carries Sky. Dress the mannequin: Flight Jacket in the garment socket, Windblown Scarf in the accessory socket, First-Solo Wing Pin in the heart socket, then press Present Outfit. Tier 3 — Weave Homespun Linen + Lambswool = Aviator Twill. Weave Aviator Twill + Leather Cord = Flight Jacket. Weave Feather Trim + Ribbon = Windblown Scarf. Place Flight Jacket + Windblown Scarf + First-Solo Wing Pin on the mannequin and press Present Outfit.
- **Teaching purpose / new element:** Adorn shape (trim + trim); pair-aura accessory not yet shown. Grandma's margin note: Grandma's note: 'The linen that hung on the rooftop line and the wool warm as a stove make a cloth that remembers both.'
- **Expected difficulty and time:** ~88% target first-try success (ASM); about 4:00 expected (240 s data value).
- **Psych Rationale:** Curiosity and early mastery — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).
- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries Sky + Ember (`ITM-057` Flight Jacket) and exactly one accessory carries Sky (`ITM-058` Windblown Scarf); both are first obtainable in this commission.

#### CMS-01-06 — The Lantern-Maker's Festival Cape (EASY, story)

- **Customer:** Master Odo (Client — the lantern-maker). **Intro beat:** `STB-012`; **outro beat:** `STB-013`.
- **Goal (blueprint):** Garment socket = exactly **Ember + Bloom** — clue: "“A warm hearth with a garden beside it - ember and bloom.”"; Accessory socket = exactly **Sky + Ember** — clue: "“And a spark that wants to rise into the night - ember and sky.”"; Heart socket = **First Lantern Wick** (Ember). Outfit record: **Colour-Lantern Cape**.
- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.
- **Objects in the crate (13 cards):** Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Ribbon, Brass Button, Lace Trim, Sail Thread, Feather Trim, Leather Cord, Petal Button, Pearl Button, First Lantern Wick. New base materials this commission: none (all from earlier unlocks).
- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.
- **Intended solution (3 weaves):** 1) Lambswool + Mulberry Silk = Hearth-Garden Wool (RCP-015); 2) Hearth-Garden Wool + Lace Trim = Lantern-Festival Cape (RCP-016); 3) Leather Cord + Feather Trim = Flame-Feather Charm (RCP-017). Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.
- **Hints (generated):** Tier 1 — Garment socket wants exactly Ember + Bloom. Accessory socket wants exactly Sky + Ember. Only one garment and one accessory in Veloria carry exactly those colours. Tier 2 — Step 1: blend Lambswool with a cloth that carries Bloom. Step 2: tailor Hearth-Garden Wool with a trim that carries Bloom. Step 3: adorn Leather Cord with a trim that carries Sky. Dress the mannequin: Lantern-Festival Cape in the garment socket, Flame-Feather Charm in the accessory socket, First Lantern Wick in the heart socket, then press Present Outfit. Tier 3 — Weave Lambswool + Mulberry Silk = Hearth-Garden Wool. Weave Hearth-Garden Wool + Lace Trim = Lantern-Festival Cape. Weave Leather Cord + Feather Trim = Flame-Feather Charm. Place Lantern-Festival Cape + Flame-Feather Charm + First Lantern Wick on the mannequin and press Present Outfit.
- **Teaching purpose / new element:** Story commission: pair accessory + ember+bloom garment; festival Colour Bloom. Grandma's margin note: The first festival of the season. Tonight Threadneedle Lane gets its colours back.
- **Expected difficulty and time:** ~85% target first-try success (ASM); about 4:00 expected (300 s data value).
- **Psych Rationale:** Curiosity and early mastery — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).
- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries Ember + Bloom (`ITM-066` Lantern-Festival Cape) and exactly one accessory carries Sky + Ember (`ITM-067` Flame-Feather Charm); both are first obtainable in this commission.

#### CMS-02-01 — The Lonely Musician (MEDIUM, standard)

- **Customer:** Maestro Elowen (Recurring client — the Lonely Musician). **Intro beat:** `STB-016`; **outro beat:** `STB-017`.
- **Goal (blueprint):** Garment socket = exactly **Ember + Melody** — clue: "“Warm wood and singing strings - ember and melody.”"; Accessory socket = exactly **Melody** — clue: "“A sash that hums with her old tune - melody alone.”"; Heart socket = **Teacher's Violin String** (Melody). Outfit record: **Echoing Sonata**.
- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.
- **Objects in the crate (15 cards):** Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Opera Satin, Ribbon, Brass Button, Lace Trim, Sail Thread, Feather Trim, Leather Cord, Petal Button, Pearl Button, Bow Tie, Teacher's Violin String. New base materials this commission: Opera Satin, Bow Tie.
- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.
- **Intended solution (3 weaves):** 1) Opera Satin + Lambswool = Resonance Satin (RCP-018); 2) Resonance Satin + Leather Cord = Sonata Vest (RCP-019); 3) Opera Satin + Teacher's Violin String = Violin-String Sash (RCP-020). Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.
- **Hints (generated):** Tier 1 — Garment socket wants exactly Ember + Melody. Accessory socket wants exactly Melody. Only one garment and one accessory in Veloria carry exactly those colours. Tier 2 — Step 1: blend Opera Satin with a cloth that carries Ember. Step 2: tailor Resonance Satin with a trim that carries Ember. Step 3: fold Opera Satin with the keepsake (Melody). Dress the mannequin: Sonata Vest in the garment socket, Violin-String Sash in the accessory socket, Teacher's Violin String in the heart socket, then press Present Outfit. Tier 3 — Weave Opera Satin + Lambswool = Resonance Satin. Weave Resonance Satin + Leather Cord = Sonata Vest. Weave Opera Satin + Teacher's Violin String = Violin-String Sash. Place Sonata Vest + Violin-String Sash + Teacher's Violin String on the mannequin and press Present Outfit.
- **Teaching purpose / new element:** New aura Melody via RST-03 (Opera Satin, Bow Tie); Scarf accessory with the keepsake. Grandma's margin note: Melody answers to satin and to bows. The Music Room is open.
- **Expected difficulty and time:** ~78% target first-try success (ASM); about 5:30 expected (330 s data value).
- **Psych Rationale:** Competence through cross-aura blends — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).
- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries Ember + Melody (`ITM-069` Sonata Vest) and exactly one accessory carries Melody (`ITM-070` Violin-String Sash); both are first obtainable in this commission.

#### CMS-02-05 — The Palace Archivist's Heritage Coat (MEDIUM, standard)

- **Customer:** Archivist Lind (Client — the palace archivist). **Intro beat:** `STB-024`; **outro beat:** `STB-025`.
- **Goal (blueprint):** Garment socket = exactly **Sky + Crown** — clue: "“Open sky over the palace - sky and crown.”"; Accessory socket = exactly **Sky + Crown** — clue: "“A royal feather pin - sky and crown.”"; Heart socket = **Palace Archive Key** (Crown). Outfit record: **Keeper of Threads**.
- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.
- **Objects in the crate (19 cards):** Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Opera Satin, Midnight Velvet, Ribbon, Brass Button, Lace Trim, Sail Thread, Feather Trim, Leather Cord, Petal Button, Pearl Button, Bow Tie, Gold Thread, Bell Button, Crest Button, Palace Archive Key. New base materials this commission: none (all from earlier unlocks).
- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.
- **Intended solution (3 weaves):** 1) Midnight Velvet + Homespun Linen = Palace-Sky Velvet (RCP-030); 2) Palace-Sky Velvet + Crest Button = Archivist's Heritage Coat (RCP-031); 3) Crest Button + Feather Trim = Palace-Feather Pin (RCP-032). Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.
- **Hints (generated):** Tier 1 — Garment socket wants exactly Sky + Crown. Accessory socket wants exactly Sky + Crown. Only one garment and one accessory in Veloria carry exactly those colours. Tier 2 — Step 1: blend Midnight Velvet with a cloth that carries Sky. Step 2: tailor Palace-Sky Velvet with a trim that carries Crown. Step 3: adorn Crest Button with a trim that carries Sky. Dress the mannequin: Archivist's Heritage Coat in the garment socket, Palace-Feather Pin in the accessory socket, Palace Archive Key in the heart socket, then press Present Outfit. Tier 3 — Weave Midnight Velvet + Homespun Linen = Palace-Sky Velvet. Weave Palace-Sky Velvet + Crest Button = Archivist's Heritage Coat. Weave Crest Button + Feather Trim = Palace-Feather Pin. Place Archivist's Heritage Coat + Palace-Feather Pin + Palace Archive Key on the mannequin and press Present Outfit.
- **Teaching purpose / new element:** Sky + Crown blend; Crest Button used as a Tailor trim. Grandma's margin note: Feather trims carry the sky; crest buttons carry the crown.
- **Expected difficulty and time:** ~68% target first-try success (ASM); about 5:30 expected (330 s data value).
- **Psych Rationale:** Competence through cross-aura blends — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).
- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries Sky + Crown (`ITM-081` Archivist's Heritage Coat) and exactly one accessory carries Sky + Crown (`ITM-082` Palace-Feather Pin); both are first obtainable in this commission.

#### CMS-03-02 — The Loom Operator's Rekindled Apron (HARD, standard)

- **Customer:** Tomas (Client — Evenhem loom operator). **Intro beat:** `STB-032`; **outro beat:** `STB-033`.
- **Goal (blueprint):** Garment socket = exactly **Ember** — clue: "“Warm as my father's workshop - ember alone. Grey cloth can be rekindled by a colour.”"; Accessory socket = exactly **Ember + Bloom** — clue: "“And a bit of my mum's window-box - ember and bloom.”"; Heart socket = **Father's Workshop Brass Tag** (Ember). Outfit record: **Workshop Rekindled**.
- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.
- **Objects in the crate (24 cards):** Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Opera Satin, Midnight Velvet, Tinker's Twill, Standard-Issue Flannel, Ribbon, Brass Button, Lace Trim, Sail Thread, Feather Trim, Leather Cord, Petal Button, Pearl Button, Bow Tie, Gold Thread, Bell Button, Crest Button, Copper Wire, Gear Button, Standard-Issue Grey Thread, Father's Workshop Brass Tag. New base materials this commission: none (all from earlier unlocks).
- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.
- **Intended solution (2 weaves):** 1) Standard-Issue Flannel + Brass Button = Rekindled Work Apron (RCP-039); 2) Leather Cord + Petal Button = Window-Box Charm (RCP-040). Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.
- **Hints (generated):** Tier 1 — Garment socket wants exactly Ember. Accessory socket wants exactly Ember + Bloom. Only one garment and one accessory in Veloria carry exactly those colours. Tier 2 — Step 1: tailor Standard-Issue Flannel with a trim that carries Ember. Step 2: adorn Leather Cord with a trim that carries Bloom. Dress the mannequin: Rekindled Work Apron in the garment socket, Window-Box Charm in the accessory socket, Father's Workshop Brass Tag in the heart socket, then press Present Outfit. Tier 3 — Weave Standard-Issue Flannel + Brass Button = Rekindled Work Apron. Weave Leather Cord + Petal Button = Window-Box Charm. Place Rekindled Work Apron + Window-Box Charm + Father's Workshop Brass Tag on the mannequin and press Present Outfit.
- **Teaching purpose / new element:** Grey rekindle: grey cloth + aura trim = single-aura garment (EMBER). Grandma's margin note: Grey cloth has no aura. Pair it with ONE aura and the result takes that aura - grey becomes a canvas.
- **Expected difficulty and time:** ~78% target first-try success (ASM); about 7:00 expected (420 s data value).
- **Psych Rationale:** Meaning and application (grey rekindle) — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).
- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries Ember (`ITM-089` Rekindled Work Apron) and exactly one accessory carries Ember + Bloom (`ITM-090` Window-Box Charm); both are first obtainable in this commission.

#### CMS-04-03 — The Lightkeeper's Storm Coat (EXPERT, standard)

- **Customer:** Keeper Juna (Client — the North Light lightkeeper). **Intro beat:** `STB-048`; **outro beat:** `STB-049`.
- **Goal (blueprint):** Garment socket = exactly **Tide + Spark** — clue: "“Storm waves lit by lightning - tide and spark.”"; Accessory socket = exactly **Sky + Spark** — clue: "“A weather-vane pin of feather and gear - sky and spark.”"; Heart socket = **Lightning Rod Tip** (Spark). Outfit record: **Storm-Light Keeper**.
- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.
- **Objects in the crate (27 cards):** Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Opera Satin, Midnight Velvet, Tinker's Twill, Standard-Issue Flannel, Firefly Tulle, Ribbon, Brass Button, Lace Trim, Sail Thread, Feather Trim, Leather Cord, Petal Button, Pearl Button, Bow Tie, Gold Thread, Bell Button, Crest Button, Copper Wire, Gear Button, Standard-Issue Grey Thread, Heirloom Lace, Star Sequins, Lightning Rod Tip. New base materials this commission: none (all from earlier unlocks).
- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.
- **Intended solution (3 weaves):** 1) Tinker's Twill + Sailcloth = Storm-Spark Twill (RCP-058); 2) Storm-Spark Twill + Star Sequins = Lightkeeper's Storm Coat (RCP-059); 3) Feather Trim + Gear Button = Storm-Vane Pin (RCP-060). Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.
- **Hints (generated):** Tier 1 — Garment socket wants exactly Tide + Spark. Accessory socket wants exactly Sky + Spark. Only one garment and one accessory in Veloria carry exactly those colours. Tier 2 — Step 1: blend Tinker's Twill with a cloth that carries Tide. Step 2: tailor Storm-Spark Twill with a trim that carries Spark. Step 3: adorn Feather Trim with a trim that carries Spark. Dress the mannequin: Lightkeeper's Storm Coat in the garment socket, Storm-Vane Pin in the accessory socket, Lightning Rod Tip in the heart socket, then press Present Outfit. Tier 3 — Weave Tinker's Twill + Sailcloth = Storm-Spark Twill. Weave Storm-Spark Twill + Star Sequins = Lightkeeper's Storm Coat. Weave Feather Trim + Gear Button = Storm-Vane Pin. Place Lightkeeper's Storm Coat + Storm-Vane Pin + Lightning Rod Tip on the mannequin and press Present Outfit.
- **Teaching purpose / new element:** Tide + Spark blend with Star Sequins (R7 trim); Sky + Spark accessory with Feather + Gear. Grandma's margin note: Star sequins are spark. Tailor them onto a tide-and-spark cloth.
- **Expected difficulty and time:** ~50% target first-try success (ASM); about 8:30 expected (510 s data value).
- **Psych Rationale:** Mastery, empathy and closure — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).
- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries Tide + Spark (`ITM-109` Lightkeeper's Storm Coat) and exactly one accessory carries Sky + Spark (`ITM-110` Storm-Vane Pin); both are first obtainable in this commission.

#### CMS-04-06 — The Forgotten Queen's Childhood Dress (EXPERT, story)

- **Customer:** Queen Isolde (Recurring client — the Forgotten Queen). **Intro beat:** `STB-054`; **outro beat:** `STB-055`.
- **Goal (blueprint):** Garment socket = exactly **Bloom + Crown** — clue: "“A crown of flowers - bloom and crown.”"; Accessory socket = exactly **Bloom + Crown** — clue: "“The ribbon that held my flower crown - bloom and crown.”"; Heart socket = **Childhood Flower Crown** (Bloom). Outfit record: **The Flower-Crown Dress**.
- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.
- **Objects in the crate (27 cards):** Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Opera Satin, Midnight Velvet, Tinker's Twill, Standard-Issue Flannel, Firefly Tulle, Ribbon, Brass Button, Lace Trim, Sail Thread, Feather Trim, Leather Cord, Petal Button, Pearl Button, Bow Tie, Gold Thread, Bell Button, Crest Button, Copper Wire, Gear Button, Standard-Issue Grey Thread, Heirloom Lace, Star Sequins, Childhood Flower Crown. New base materials this commission: none (all from earlier unlocks).
- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.
- **Intended solution (3 weaves):** 1) Midnight Velvet + Firefly Tulle = Coronation Garden Velvet (RCP-067); 2) Coronation Garden Velvet + Heirloom Lace = Little Isolde's Flower-Crown Dress (RCP-068); 3) Heirloom Lace + Petal Button = Heirloom-Petal Ribbon (RCP-069). Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.
- **Hints (generated):** Tier 1 — Garment socket wants exactly Bloom + Crown. Accessory socket wants exactly Bloom + Crown. Only one garment and one accessory in Veloria carry exactly those colours. Tier 2 — Step 1: blend Midnight Velvet with a cloth that carries Bloom. Step 2: tailor Coronation Garden Velvet with a trim that carries Crown. Step 3: adorn Heirloom Lace with a trim that carries Bloom. Dress the mannequin: Little Isolde's Flower-Crown Dress in the garment socket, Heirloom-Petal Ribbon in the accessory socket, Childhood Flower Crown in the heart socket, then press Present Outfit. Tier 3 — Weave Midnight Velvet + Firefly Tulle = Coronation Garden Velvet. Weave Coronation Garden Velvet + Heirloom Lace = Little Isolde's Flower-Crown Dress. Weave Heirloom Lace + Petal Button = Heirloom-Petal Ribbon. Place Little Isolde's Flower-Crown Dress + Heirloom-Petal Ribbon + Childhood Flower Crown on the mannequin and press Present Outfit.
- **Teaching purpose / new element:** Story finale: Bloom + Crown blend from Midnight Velvet + Firefly Tulle, Heirloom Lace tailor, Heirloom Lace + Petal Button ribbon. Grandma's margin note: This is the dress Odette made first. The whole Last Collection is waiting for it.
- **Expected difficulty and time:** ~52% target first-try success (ASM); about 8:30 expected (570 s data value).
- **Psych Rationale:** Mastery, empathy and closure — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).
- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries Bloom + Crown (`ITM-118` Little Isolde's Flower-Crown Dress) and exactly one accessory carries Bloom + Crown (`ITM-119` Heirloom-Petal Ribbon); both are first obtainable in this commission.

### 5. Content pipeline

- **Authoring:** commissions are authored as rows in `tools/fsm_data.py` (single source of truth) and exported to `data/catalog.json` / `data/commissions.json` by `tools/build_data.py`. A designer adding a commission adds: a keepsake, 2 recipes (garment, accessory) plus an optional blend recipe, an outfit, a customer brief and clues, and sets the next restoration unlock if needed.
- **Validation:** `python tools/verify_game_data.py` runs the solver/fixpoint reachability check (simulates all 24 commissions in order on a pure rules model and replays every canonical path) and the Weave Law invariant. In Unity, `GAME-CONTENT-21` runs the same checks at import; a PlayMode replay test (`TC-GP-024`) confirms the runtime matches the JSON.
- **Human play check:** every commission is played once on a phone and once on desktop before content lock; acceptance: intended solution completes; hints match; no soft response is mandatory; time within ±25% of the expected value (`ASM`).
- **Rejection criteria:** unsolvable target; aura requirement duplicated elsewhere in the catalog; ingredient not unlocked at the commission; hint mismatch; path length > 4 weaves; duplicated teaching idea with the previous commission; breaching the two-aura cap.
- **Production rate (ASM):** about 3 commissions per designer-week once the grammar is stable (data authoring + validation + play check).
- **Versioning and rollback:** content JSON carries a schema version (`fsm-commission/1`, `fsm-catalog/1`); a bad content package can be rolled back by restoring the previous JSON and ScriptableObject set in the same build (no remote content delivery exists in this premium title).
- **Quality bar for release:** 24/24 commissions pass `verify_game_data.py`; 8/8 samples played by a human; 0 hint mismatches; 0 unreachable targets; 0 platform or accessibility defects on the sample set.

### 6. Post-launch content

`N/A — premium one-time title with no live-ops plan (`monetization` and `retention` modules are NOT APPLICABLE). A future paid expansion, if ever commissioned, would be scoped as a new chapter (6 commissions, 1 new aura, 1 restoration) and must re-run this pipeline; it is not part of this plan (see `release-legal.md` cut list).`

### 7. Acceptance checklist

- [x] Every commission has an ID, tier, type, intended solution and badge/Spark thresholds (no stars by design).
- [x] Every launch commission passes the automated solver/replay (`tools/verify_game_data.py` PASS, 24/24) or a documented manual check (pending in Unity).
- [x] The 8 sample commissions are specified in full (§4).
- [x] Every hint line matches the commission's canonical solution (generated from it).
- [x] The difficulty curve shows sawtooth ramps and relief commissions (§2).
- [x] No commission requires a paid hint or purchase (hints are free and unlimited; no purchases exist).
- [x] Every commission is no-fail; there is no timed or lives content.
- [x] Target duration values are `ASM` and will be validated in playtest within ±25%.
- [x] All commissions are checked for solvability, soft locks and broken data (`tools/verify_game_data.py`).

**Compliance note:** all tables in §2 and §4 are generated from `data/commissions.json`, so IDs, auras, solutions, hints and times are identical everywhere in the package.

## 7. Narrative and world

## Narrative and World — Fashion Studio Merge: The Threads of Memory

Owner: narrative designer. Story data (cast, 57 beats, mystery boxes) lives in `tools/fsm_story.py`; this document is generated from it on 2026-12-30 by `tools/build_narrative.py`, so every beat text matches the data exactly. Delivery anchors: commission briefs (`SCR-BRIEF-01`), results (`SCR-RESULT-01`), Memory Pages (`SCR-STORY-01`) and the presentation (`SCR-PRESENT-01`).

### 1. Premise, role, tone and world rules

- **Premise:** In the city of Veloria people once dressed their memories. Apprentice designer **Mira** inherits her grandmother Odette's abandoned attic studio on Threadneedle Lane and discovers that she can **weave**: two ordinary fashion items combine into an unexpected new cloth, accessory or garment, and the piece carries the **aura colours** of both ingredients. Odette was the last **Memory Weaver**. Ten years ago the **Grey Season** began draining colour and individuality from the city, and the **Evenhem Company** replaced unique wardrobes with identical grey "Standard Issue" coats. Mira rebuilds the studio, fulfils commissions that return people's memories, uncovers who is behind the Grey Season, and finally wakes Odette's **Last Collection** — a wardrobe holding a generation's memories — with the one missing dress: a forgotten queen's childhood flower-crown dress.
- **Player role:** Mira, 19, apprentice designer; the player is the weaver, not a fighter. Every conflict is solved by understanding someone's memory and making something for them.
- **Tone:** warm, gentle, a little funny, hopeful; never scary, never grim, never shaming. Villains are people who mistook sameness for kindness.
- **World rules:** (1) Every garment woven with a memory can carry an **aura** — Sky (flight, freedom), Ember (warmth, home), Bloom (youth, garden, play), Tide (journey, sea), Melody (music, sound-memory), Crown (heritage, ceremony), Spark (invention, curiosity). (2) The **Weave Law**: two different items of matching shape combine, and the result carries the union of their auras, never more than two. (3) **Grey** cloth and thread carry no aura: they are blank, not evil, and one coloured thread **rekindles** them. (4) **Keepsakes** are memory impressions that can be woven or pinned into the heart of an outfit. (5) **The Grey Loom** in the Evenhem tower is an old Memory Loom turned backwards to un-weave colour; it cannot be destroyed, only remembered and re-aimed toward choice.
- **Narrative delivery:** brief two-line Memory Page beats at chapter boundaries (`STB` chapter opens/closes and finale), a one-beat brief intro and thank-you outro per commission, and the presentation reveal. **Every beat can be skipped** and replayed from Story Replay (`SCR-STORYREPLAY-01`); no beat exceeds two short lines.
- **Gameplay carries the story:** each completed commission restores colour to a district; each restored room (RST-01..07) appears in the studio backdrop; the map district plates turn from muted to full colour as their six commissions complete; the ending sequence shows all 24 outfits on dress forms.

### 2. Cast

#### 2.1 Main cast (7 recurring characters)

| Character ID | Name | Role / function | Want / flaw / change | Personality | Visual description | Signature behaviour | Signature sound |
|---|---|---|---|---|---|---|---|
| `CAST-01` | Mira | Protagonist — apprentice designer | **Wants:** To prove she belongs at her grandmother's studio. **Flaw:** Freezes when her first idea is not perfect. **Change:** Learns to trust her own eye and chooses what fashion should mean next. | Earnest, curious, quietly funny | 19, chestnut hair in a loose side braid, oversized cream cardigan over a blossom-pink dress, yellow measuring tape around her neck, pencil behind her ear | Taps her pencil twice when thinking | `SFX-CHAR-001` |
| `CAST-02` | Grandma Odette | Memory guide — the last Memory Weaver | **Wants:** To pass on the Memory Weaver's craft before the city forgets it. **Flaw:** Hid her final collection instead of trusting anyone with it. **Change:** Lets go: the Last Collection belongs to the future now. | Warm, wry, patient | Older woman in memory vignettes, silver braided hair, round brass spectacles, ember-orange knitted shawl, thimble on a chain | Appears inside golden thread-light vignettes | `SFX-CHAR-002` |
| `CAST-03` | Captain Tavi | Recurring client — the Retired Pilot | **Wants:** To feel the sky again. **Flaw:** Thinks his best days were washed grey for good. **Change:** Flies the Veloria Kite-Balloon in the finale. | Gentle, boastful in a harmless way | Man in his seventies, white moustache, faded sky-blue bomber jacket, brass wing pin, flat cap | Salutes with two fingers | `SFX-CHAR-003` |
| `CAST-04` | Pip | Recurring client — the Little Inventor | **Wants:** To build a flying machine that really flies. **Flaw:** Rushes and glues before measuring. **Change:** Learns that good stitches hold better than tape and finishes the Veloria Kite-Balloon. | Chatty, excited, fearless | Child of nine, freckles, oversized sun-yellow twill flight suit, pencil behind ear, paper-bag goggles on forehead | Bounces on his toes when an idea lands | `SFX-CHAR-004` |
| `CAST-05` | Maestro Elowen | Recurring client — the Lonely Musician | **Wants:** To remember the teacher who taught him music. **Flaw:** Has not played since she passed away. **Change:** Plays her song again at the city finale. | Quiet, courtly, sad-eyed | Man in his fifties, untidy grey hair, indigo opera coat with frayed cuffs, violin case, violet bow tie | Hums two bars when he is moved | `SFX-CHAR-005` |
| `CAST-06` | Queen Isolde | Recurring client — the Forgotten Queen | **Wants:** To recover the dress she wore in the palace garden at seven. **Flaw:** Wears grey to stop missing her own colours. **Change:** Wears the flower-crown dress and opens the palace gardens to the city. | Kind, tired, unexpectedly playful | Woman in her fifties, silver-streaked dark hair, high-collared grey standard-issue coat with a faint blossom-pink petticoat hem peeking out | Folds her hands like she is holding a small bird | `SFX-CHAR-006` |
| `CAST-07` | Bennet Voss | Antagonist and mirror — Master Tailor of Evenhem | **Wants:** A city where nobody is laughed at for how they dress. **Flaw:** Believes sameness is kindness and grey is fair. **Change:** Remembers why he loved clothes and rebuilds Evenhem's loom as the Choice Loom. | Polished, soft-spoken, wounded | Man in his fifties, neat charcoal-grey suit, one antique-gold crown button on the lapel, silver hair, pinched smile | Straightens one cuff before speaking | `SFX-CHAR-007` |

#### 2.2 Supporting customers (17 clients, one commission each)

| Character ID | Name | Role / function | Want / flaw / change | Personality | Visual description | Signature behaviour | Signature sound |
|---|---|---|---|---|---|---|---|
| `CAST-08` | Mr. Pell | Client — the Harbour Postman | **Wants:** One last perfect delivery along the harbour route. **Flaw:** Refuses to admit he is ready to retire. **Change:** Passes his mail round to the Lantern School choir children. | Cheerful, weather-beaten | Round man in his sixties, teal postman's cap, sea-weathered grin, mail satchel strap | Tips his cap | `SFX-CHAR-008` |
| `CAST-09` | Miss Marigold | Client — the flower-seller | **Wants:** To make the market day feel like the first day of spring. **Flaw:** Thinks the grey season has taken her green thumb. **Change:** Plants a window box at every studio on the lane. | Bright, bossy, generous | Middle-aged woman, apron of blossoms, straw hat with a ribbon | Arranges lapels like bouquets | `SFX-CHAR-009` |
| `CAST-10` | Captain Maren | Client — the ferrywoman | **Wants:** A colour cruise for the harbour ferry's first passengers. **Flaw:** Works every crossing and rarely steps ashore. **Change:** Takes a Sunday off to ride the ferry as a passenger. | Breezy, brisk, kind | Woman in her forties, teal ferry master's coat, brass bell on a lanyard | Rings her ferry bell twice | `SFX-CHAR-010` |
| `CAST-11` | Master Odo | Client — the lantern-maker | **Wants:** To light the Colour Lanterns for the first festival in years. **Flaw:** Has stopped making lanterns since the grey rain. **Change:** Teaches the children to make paper lanterns. | Old-fashioned, theatrical | Elderly man, ember-orange waistcoat, brass spectacles on a chain, soot on his sleeves | Lifts an imaginary lantern | `SFX-CHAR-011` |
| `CAST-12` | Colette | Client — the ballet dancer | **Wants:** To dance like a garden again. **Flaw:** Forgot how to move when her costume was swapped for a grey smock. **Change:** Dances the opening solo for the reopened Velvet Opera. | Shy, precise, determined | Young woman, blossom-pink practice skirt, ribboned slippers, hair in a dancer's bun | Rises onto her toes | `SFX-CHAR-012` |
| `CAST-13` | Signora Vespera | Client — the opera singer | **Wants:** To reopen the Velvet Opera in a gown worth the chandeliers. **Flaw:** Mistakes loudness for strength. **Change:** Sings softly in the finale and fills the whole plaza. | Grand, dramatic, secretly tender | Tall woman, indigo theatre cloak, antique-gold headband, opera gloves | Throws one arm wide when she speaks | `SFX-CHAR-013` |
| `CAST-14` | Mayor Quill | Client — the Mayor of Veloria | **Wants:** To reopen Boutique Row with dignity and warmth. **Flaw:** Hates being told what to do by the Evenhem Company. **Change:** Signs the city decree that every wardrobe is a personal choice. | Pompous but well-meaning | Stout man, round glasses, embroidered civic chain, broad ceremonial sash | Clears his throat twice | `SFX-CHAR-014` |
| `CAST-15` | Archivist Lind | Client — the palace archivist | **Wants:** To record Veloria's fashion heritage before it fades. **Flaw:** Treats books more kindly than people. **Change:** Opens the archive doors to the public for the first time. | Bookish, exacting, dry | Thin woman, antique-gold cardigan, reading glasses, ink-stained cuffs | Turns a page very carefully | `SFX-CHAR-015` |
| `CAST-16` | Miss Alder | Client — the Lantern School choir teacher | **Wants:** A parade cape that flies like a kite for the children's choir. **Flaw:** Nervous about leading a public parade. **Change:** Conducts the choir from the front of the parade wearing the cape. | Earnest, encouraging | Young teacher, sky-blue jacket, whistle on a ribbon, music folder under the arm | Beats time with one finger | `SFX-CHAR-016` |
| `CAST-17` | Tomas | Client — Evenhem loom operator | **Wants:** To feel like his father's workshop again, even in grey. **Flaw:** Believes the uniform hides him from himself. **Change:** Wears his rekindled apron under the uniform and starts a Sunday weaving club. | Slow-speaking, warm, tired | Broad man, grey Evenhem work coat open at the collar over a hint of ember-orange apron | Turns his cap in his hands | `SFX-CHAR-017` |
| `CAST-18` | Brin | Client — the lamplighter | **Wants:** A coat that glows without fire. **Flaw:** Stays out in the grey dusk longer than he should. **Change:** Lights the whole plaza for the festival of returning colour. | Cheerful, practical, night-owl | Lanky young man, soot-smudged cheek, long lamp-lighter's pole with a small hook | Lifts his pole straight up | `SFX-CHAR-018` |
| `CAST-19` | Miss Henley | Client — Evenhem clerk | **Wants:** A coat that remembers who she is under the uniform. **Flaw:** Separates herself from the grey by hiding her Sunday life. **Change:** Brings her Sunday ferry photographs to the office desk. | Neat, shy, quietly brave | Young woman, neat grey Evenhem blouse with one teal ribbon tied at the wrist, brass name tag | Smooths her sleeve before shaking hands | `SFX-CHAR-019` |
| `CAST-20` | Nerissa | Client — the harbour chorister | **Wants:** A dress like waves humming a lullaby. **Flaw:** Sings only when she is sure of the note. **Change:** Leads the harbour choir at the finale. | Soft-spoken, musical | Young woman, teal choir shawl, shell-shaped hairpin, songbook in hand | Hums a rising scale | `SFX-CHAR-020` |
| `CAST-21` | Miss Petrarch | Client — the schoolteacher | **Wants:** To bring the first day of school into her new classroom. **Flaw:** Worries her pupils will not remember how to play. **Change:** Hangs kites in the classroom that the children fly from the window. | Patient, bright-eyed | Woman in her thirties, sky-blue cardigan, chalk dust on the sleeve, flowered lanyard | Claps chalk from her hands | `SFX-CHAR-021` |
| `CAST-22` | Admiral Brine | Client — the retired admiral | **Wants:** A coat of the fleet and the crown. **Flaw:** Gives long stories at the slightest invitation. **Change:** Salutes the Kite-Balloon as it rises over the harbour. | Loud, jovial, proud | White-bearded older man, teal-and-gold admiral's coat, monocle, ship-wheel walking stick | Raises a hand to a non-existent hat | `SFX-CHAR-022` |
| `CAST-23` | Keeper Juna | Client — the North Light lightkeeper | **Wants:** A lighthouse that runs on lightning instead of oil. **Flaw:** Works alone and forgets to ask for help. **Change:** Brings Tock's music-box engineering to the North Light. | Brisk, inventive, windblown | Woman in her thirties, sun-yellow storm coat, brass diving goggles on the forehead, coiled copper wire at the belt | Taps her temple when a plan clicks | `SFX-CHAR-023` |
| `CAST-24` | Tock | Client — the music-box maker | **Wants:** A song that winds itself and never stops. **Flaw:** Repeats the same three tunes because he forgets to learn new ones. **Change:** Writes a new waltz for the city's first colour festival. | Tinkering, absent-minded, kind | Small older man, indigo waistcoat, monocle-loop, tiny screwdriver behind his ear, music-box parts in his pockets | Winds an imaginary key | `SFX-CHAR-024` |

Commission-to-customer mapping: CMS-01-01 Mira (CAST-01), 01-02 Pell (CAST-08), 01-03 Tavi (CAST-03), 01-04 Marigold (CAST-09), 01-05 Maren (CAST-10), 01-06 Odo (CAST-11), 02-01 Elowen (CAST-05), 02-02 Colette (CAST-12), 02-03 Vespera (CAST-13), 02-04 Quill (CAST-14), 02-05 Lind (CAST-15), 02-06 Alder (CAST-16), 03-01 Pip (CAST-04), 03-02 Tomas (CAST-17), 03-03 Brin (CAST-18), 03-04 Henley (CAST-19), 03-05 Nerissa (CAST-20), 03-06 Voss (CAST-07), 04-01 Petrarch (CAST-21), 04-02 Brine (CAST-22), 04-03 Juna (CAST-23), 04-04 Tock (CAST-24), 04-05 Voss again (CAST-07), 04-06 Isolde (CAST-06).

### 3. Story arc

| Story ID | Beat | Level range / chapter | What changes in the game world | Emotional purpose |
|---|---|---|---|---|
| `ARC-01` | Hook | CH-01 (STB-001..STB-014) | The attic studio goes from dusty and grey to lit; Threadneedle Lane's colours return at the Colour Lantern festival (`CMS-01-06`) | Wonder, safety, first mastery |
| `ARC-02` | Rising action | CH-02 (STB-015..STB-028) | Boutique Row reopens; three boutiques restored; the parade passes; grey Evenhem vans appear at the street's edge | Joy, community, first unease |
| `ARC-03` | Midpoint turn | CH-03 (STB-029..STB-042) | Evenhem Plaza goes grey; the Grey Loom wakes; Voss is met as a person, not a monster; the city's colour is drained and the attic is revealed | Tension, empathy, a cliffhanger |
| `ARC-04` | Climax | CH-04 (STB-043..STB-056) | The Last Collection wakes; Voss remembers his mother's firefly garden; Queen Isolde wears her childhood dress; colour floods Veloria | Empathy, pride, meaning |
| `ARC-05` | Epilogue and closure | CH-04 epilogue (STB-057) | Veloria wears what it chooses, including grey; the studio stays open for Free Weave and the Gallery | Warm closure, ownership |

**Midpoint twist:** the antagonist Bennet Voss was Odette's apprentice and friend (revealed gradually from `STB-034`, confirmed by his Gala line `STB-040`/`STB-042` and his memory `STB-052`): he built Evenhem because he was laughed at for his mother's handmade coat and believed sameness would stop cruelty. The twist reframes the grey uniforms as a wound, not a crime. **Climax uses every mechanic:** the final commission combines Firefly Tulle (Bloom), Midnight Velvet (Crown), Tinker's Twill (Spark) in earlier commissions and Heirloom Lace (Crown) in the finale; the grey-rekindle idea returns in Voss's turn.

### 4. Story delivery table (57 beats)

Every beat is at most two short lines, skippable (`Yes`), stored in localization keys `strings/stb.<STB-id>.l1` and `.l2`, and anchored to a screen. `""` in line 2 means a one-line beat.

| Story beat ID | Level or screen | Character / line | Exact text (max 2 short lines) | Skippable? | Emotional purpose | Difficulty pairing |
|---|---|---|---|---|---|---|
| `STB-001` | SCR-STORY-01 (chapter opener) — CH-01 opening | Grandma Odette (letter) | *Grandma Odette (letter):* "Mira, if you are reading this, the studio has chosen you." / "Threads remember what people forget. So do I." | Yes | Hook and invitation | CH-01 opener/closer |
| `STB-002` | SCR-BRIEF-01 (commission brief) — CMS-01-01 brief | Mira | *Mira:* "Grandma's letter says to wear something of my own at the door." / "Something that blooms. Something warm." | Yes | First commission goal; teaches aura reading | CMS-01-01 TUTORIAL |
| `STB-003` | SCR-RESULT-01 (result afterglow) — CMS-01-01 result | Mira | *Mira:* "It fits. And the room feels... awake." / "Hello, Grandma's studio." | Yes | Wonder and ownership | CMS-01-01 TUTORIAL |
| `STB-004` | SCR-BRIEF-01 (commission brief) — CMS-01-02 brief | Mr. Pell | *Mr. Pell:* "Forty years of harbour mail, and the whole route has gone grey." / "One last coat for the last delivery, eh?" | Yes | Kind stakes; introduces grey | CMS-01-02 EASY |
| `STB-005` | SCR-RESULT-01 (result afterglow) — CMS-01-02 result | Mr. Pell | *Mr. Pell:* "Warm as a letter from home. The route can end happy now." | Yes | Warm closure | CMS-01-02 EASY |
| `STB-006` | SCR-BRIEF-01 (commission brief) — CMS-01-03 brief | Captain Tavi | *Captain Tavi:* "Used to fly over this city. Now I can't remember what the sky felt like." / "Could you stitch it back for me?" | Yes | Client's want voiced plainly | CMS-01-03 EASY |
| `STB-007` | SCR-RESULT-01 (result afterglow) — CMS-01-03 result | Captain Tavi | *Captain Tavi:* "Cold blue above, warm engine behind. That's it - that's the sky!" / "I'll fly a kite with the neighbour kids tomorrow." | Yes | Colour returns to memory | CMS-01-03 EASY |
| `STB-008` | SCR-BRIEF-01 (commission brief) — CMS-01-04 brief | Miss Marigold | *Miss Marigold:* "First market day since the grey rain, and I want to look like spring." / "Something that says the garden woke up." | Yes | Warm town life | CMS-01-04 EASY |
| `STB-009` | SCR-RESULT-01 (result afterglow) — CMS-01-04 result | Miss Marigold | *Miss Marigold:* "Look at that - the whole street turned to watch the flowers." | Yes | Public joy | CMS-01-04 EASY |
| `STB-010` | SCR-BRIEF-01 (commission brief) — CMS-01-05 brief | Captain Maren | *Captain Maren:* "The ferry's running again. Give me a coat for the first colour cruise?" / "Sky on open water - that's what my passengers come to see." | Yes | Tide aura introduced | CMS-01-05 EASY |
| `STB-011` | SCR-RESULT-01 (result afterglow) — CMS-01-05 result | Captain Maren | *Captain Maren:* "Sky on open water. My passengers will feel that from the pier." | Yes | Competence and pride | CMS-01-05 EASY |
| `STB-012` | SCR-BRIEF-01 (commission brief) — CMS-01-06 brief | Master Odo | *Master Odo:* "The Colour Lanterns haven't been lit in years. Tonight we light them all." / "A cape of warm hearth and garden, if you please." | Yes | Chapter finale stakes | CMS-01-06 EASY |
| `STB-013` | SCR-RESULT-01 (result afterglow) — CMS-01-06 result | Master Odo | *Master Odo:* "Look up, Mira. The whole lane is glowing again." | Yes | Chapter peak; visual world change | CMS-01-06 EASY |
| `STB-014` | SCR-STORY-01 (chapter closer) — CH-01 close | Grandma Odette (note) | *Grandma Odette (note):* "Every commission brings a little colour back - well done, little weaver." / "My last collection waits where only a memory can open the door." | Yes | Closure plus mystery recall (where is the Last Collection?) | CH-01 opener/closer |
| `STB-015` | SCR-STORY-01 (chapter opener) — CH-02 opening | Mira | *Mira:* "Boutique Row is waking up. The whole city has a wardrobe to mend." / "Three old boutiques, and a grey tower watching them." | Yes | World opens; new auras hinted | CH-02 opener/closer |
| `STB-016` | SCR-BRIEF-01 (commission brief) — CMS-02-01 brief | Maestro Elowen | *Maestro Elowen:* "My teacher taught me to hear music in everything. I stopped when she left." / "A waistcoat, I think. Warm wood and singing strings." | Yes | Emotional core of Melody | CMS-02-01 MEDIUM |
| `STB-017` | SCR-RESULT-01 (result afterglow) — CMS-02-01 result | Maestro Elowen | *Maestro Elowen:* "Her tune... I can hear it again. I'll rosin the bow tonight." | Yes | Grief turns toward action | CMS-02-01 MEDIUM |
| `STB-018` | SCR-BRIEF-01 (commission brief) — CMS-02-02 brief | Colette | *Colette:* "They gave us grey smocks at the ballet. I forgot which way my feet go." / "Something that dances. A garden, maybe." | Yes | Youth and play threatened | CMS-02-02 MEDIUM |
| `STB-019` | SCR-RESULT-01 (result afterglow) — CMS-02-02 result | Colette | *Colette:* "The garden moved with me. I didn't forget - I just needed my colours." | Yes | Confidence restored | CMS-02-02 MEDIUM |
| `STB-020` | SCR-BRIEF-01 (commission brief) — CMS-02-03 brief | Signora Vespera | *Signora Vespera:* "The Velvet Opera reopens next week, and I refuse to open it in grey." / "A gown for a voice that fills a gilded hall." | Yes | Crown aura introduced | CMS-02-03 MEDIUM |
| `STB-021` | SCR-RESULT-01 (result afterglow) — CMS-02-03 result | Signora Vespera | *Signora Vespera:* "Gilded and singing. The chandeliers will be jealous." | Yes | Humour and spectacle | CMS-02-03 MEDIUM |
| `STB-022` | SCR-BRIEF-01 (commission brief) — CMS-02-04 brief | Mayor Quill | *Mayor Quill:* "The boutiques reopen today. I need warmth for every citizen and dignity for the office." / "And a chain of office, naturally." | Yes | Civic pride | CMS-02-04 MEDIUM |
| `STB-023` | SCR-RESULT-01 (result afterglow) — CMS-02-04 result | Mayor Quill | *Mayor Quill:* "Warmth and dignity. Even the clerks stood taller at the ribbon-cutting." | Yes | Public confidence grows | CMS-02-04 MEDIUM |
| `STB-024` | SCR-BRIEF-01 (commission brief) — CMS-02-05 brief | Archivist Lind | *Archivist Lind:* "I keep the city's wardrobe records, and lately the pages look pale." / "Something of the palace sky and its long memory, please." | Yes | Heritage and record-keeping | CMS-02-05 MEDIUM |
| `STB-025` | SCR-RESULT-01 (result afterglow) — CMS-02-05 result | Archivist Lind | *Archivist Lind:* "The archive will remember this coat. And it will remember you." | Yes | Recognition | CMS-02-05 MEDIUM |
| `STB-026` | SCR-BRIEF-01 (commission brief) — CMS-02-06 brief | Miss Alder | *Miss Alder:* "The Lantern School Choir leads the parade tonight." / "We need a cape that flies like a kite and sings like a bell!" | Yes | Chapter finale setup | CMS-02-06 MEDIUM |
| `STB-027` | SCR-RESULT-01 (result afterglow) — CMS-02-06 result | Miss Alder | *Miss Alder:* "Listen - the parade is singing your cape down the whole street!" | Yes | Chapter peak; spectacle | CMS-02-06 MEDIUM |
| `STB-028` | SCR-STORY-01 (chapter closer) — CH-02 close | Narrator | *Narrator:* "At the end of the parade, grey vans unload boxes stamped EVENHEM." / "The colours fade wherever the vans have been." | Yes | Mystery recall: who is sending the grey? | CH-02 opener/closer |
| `STB-029` | SCR-STORY-01 (chapter opener) — CH-03 opening | Mira | *Mira:* "Evenhem. Standard Issue. Every box holds the same grey coat." / "And under the plaza, something huge is humming." | Yes | Threat revealed, new mystery | CH-03 opener/closer |
| `STB-030` | SCR-BRIEF-01 (commission brief) — CMS-03-01 brief | Pip | *Pip:* "Mira! I drew a flying machine on a paper bag - I need a suit that can really fly!" / "Sky and gears. Gears and sky!" | Yes | Spark aura introduced; playfulness | CMS-03-01 HARD |
| `STB-031` | SCR-RESULT-01 (result afterglow) — CMS-03-01 result | Pip | *Pip:* "I'm calling it the Veloria Kite-Balloon. You'll make the banner, right?" | Yes | Hope seeded for the finale | CMS-03-01 HARD |
| `STB-032` | SCR-BRIEF-01 (commission brief) — CMS-03-02 brief | Tomas | *Tomas:* "I run an Evenhem loom. Grey pays my rent and eats my Sundays." / "Make me something warm - like my father's workshop in autumn?" | Yes | Grey rekindle motivation | CMS-03-02 HARD |
| `STB-033` | SCR-RESULT-01 (result afterglow) — CMS-03-02 result | Tomas | *Tomas:* "Grey cloth with a warm heart. I'll wear it under the uniform. Nobody will know but me." | Yes | Quiet dignity; grey as canvas | CMS-03-02 HARD |
| `STB-034` | SCR-BRIEF-01 (commission brief) — CMS-03-03 brief | Brin | *Brin:* "I light the plaza lamps every dusk. The city looks better lit, even now." / "A coat that glows without fire - is that too much to ask?" | Yes | Everyday heroism | CMS-03-03 HARD |
| `STB-035` | SCR-RESULT-01 (result afterglow) — CMS-03-03 result | Brin | *Brin:* "Warm and never burning out. I'll light the whole plaza in this." | Yes | Warmth in dark times | CMS-03-03 HARD |
| `STB-036` | SCR-BRIEF-01 (commission brief) — CMS-03-04 brief | Miss Henley | *Miss Henley:* "I file grey invoices all week. On Sundays I ride the harbour ferry." / "A coat to remember who I am under the uniform?" | Yes | Private identity | CMS-03-04 HARD |
| `STB-037` | SCR-RESULT-01 (result afterglow) — CMS-03-04 result | Miss Henley | *Miss Henley:* "The harbour on my Sundays. I'd almost forgotten what I looked like." | Yes | Self-recognition | CMS-03-04 HARD |
| `STB-038` | SCR-BRIEF-01 (commission brief) — CMS-03-05 brief | Nerissa | *Nerissa:* "The harbour choir sings at the evening service. We want to sound like waves humming." / "Something soft, that rings a little." | Yes | Melody returns to the harbour | CMS-03-05 HARD |
| `STB-039` | SCR-RESULT-01 (result afterglow) — CMS-03-05 result | Nerissa | *Nerissa:* "The whole choir wants my collar pattern. You've started something." | Yes | Ideas spreading | CMS-03-05 HARD |
| `STB-040` | SCR-BRIEF-01 (commission brief) — CMS-03-06 brief | Bennet Voss | *Bennet Voss:* "Miss Mira. Your grandmother would have approved of this studio." / "Make me a coat for the Gala that sews the past and future together." | Yes | Antagonist meets the studio | CMS-03-06 HARD |
| `STB-041` | SCR-RESULT-01 (result afterglow) — CMS-03-06 result | Bennet Voss | *Bennet Voss:* "Heritage and invention... how did it feel to weave them, I wonder?" | Yes | Voss's doubt begins | CMS-03-06 HARD |
| `STB-042` | SCR-STORY-01 (chapter closer) — CH-03 close | Narrator | *Narrator:* "At the Gala the Grey Loom roars and pulls the colour out of Evenhem Plaza." / "Grandma's last note: Come to the attic. Bring the Queen." | Yes | Cliffhanger; Voss was Odette's apprentice | CH-03 opener/closer |
| `STB-043` | SCR-STORY-01 (chapter opener) — CH-04 opening | Grandma Odette (memory) | *Grandma Odette (memory):* "The door opens for a memory, not a key. Welcome to my Last Collection, Mira." / "I never finished it. One dress was missing." | Yes | Mystery answered: the Last Collection exists | CH-04 finale |
| `STB-044` | SCR-BRIEF-01 (commission brief) — CMS-04-01 brief | Miss Petrarch | *Miss Petrarch:* "My new classroom opens when the city colours itself again." / "Give me the first day of school - kites over the flower beds." | Yes | Looking forward | CMS-04-01 EXPERT |
| `STB-045` | SCR-RESULT-01 (result afterglow) — CMS-04-01 result | Miss Petrarch | *Miss Petrarch:* "Kites over the flower beds. My pupils will ask me to spin around." | Yes | Delight | CMS-04-01 EXPERT |
| `STB-046` | SCR-BRIEF-01 (commission brief) — CMS-04-02 brief | Admiral Brine | *Admiral Brine:* "I sailed Veloria's harbour fleet for thirty years." / "A coat of the fleet and the crown, if you please." | Yes | Heritage | CMS-04-02 EXPERT |
| `STB-047` | SCR-RESULT-01 (result afterglow) — CMS-04-02 result | Admiral Brine | *Admiral Brine:* "Now that's a greatcoat. I'll wear it to the harbour's next dawn salute." | Yes | Pride restored | CMS-04-02 EXPERT |
| `STB-048` | SCR-BRIEF-01 (commission brief) — CMS-04-03 brief | Keeper Juna | *Keeper Juna:* "The North Light runs on oil I no longer have." / "I want to light it with lightning. Make me a coat for the storm." | Yes | Invention and the future | CMS-04-03 EXPERT |
| `STB-049` | SCR-RESULT-01 (result afterglow) — CMS-04-03 result | Keeper Juna | *Keeper Juna:* "Storm waves lit by lightning. Let me climb to the lamp before the next cloud!" | Yes | Excitement | CMS-04-03 EXPERT |
| `STB-050` | SCR-BRIEF-01 (commission brief) — CMS-04-04 brief | Tock | *Tock:* "I wind the city's music boxes by hand. Each plays a little of who it belongs to." / "A coat for a song that winds itself and never stops?" | Yes | Memory of sound | CMS-04-04 EXPERT |
| `STB-051` | SCR-RESULT-01 (result afterglow) — CMS-04-04 result | Tock | *Tock:* "I'll play your waltz on every music box in Veloria." | Yes | Joy spreading by sound | CMS-04-04 EXPERT |
| `STB-052` | SCR-BRIEF-01 (commission brief) — CMS-04-05 brief | Bennet Voss | *Bennet Voss:* "I brought you a button. My mother sewed it on my first coat." / "Make me what she would have made - fireflies over her garden." | Yes | Antagonist's wound revealed | CMS-04-05 EXPERT |
| `STB-053` | SCR-RESULT-01 (result afterglow) — CMS-04-05 result | Bennet Voss | *Bennet Voss:* "She would have loved this. I think I forgot why I started. Thank you." | Yes | Turn: Voss remembers | CMS-04-05 EXPERT |
| `STB-054` | SCR-BRIEF-01 (commission brief) — CMS-04-06 brief | Queen Isolde | *Queen Isolde:* "Ten years of grey. I want the dress I wore when I was seven, in the garden." / "Nobody remembers what it looked like." | Yes | Final client and final memory | CMS-04-06 EXPERT |
| `STB-055` | SCR-RESULT-01 (result afterglow) — CMS-04-06 result | Queen Isolde | *Queen Isolde:* "A crown of flowers... I remember the grass, the bees, Odette's laugh." / "Open the garden gates. The city may wear whatever it likes." | Yes | Climax of personal memory | CMS-04-06 EXPERT |
| `STB-056` | SCR-PRESENT-01 / SCR-STORY-01 (finale) — CH-04 finale | Narrator | *Narrator:* "Mira wakes the Last Collection - a generation's memories bloom at once." / "Colour floods Veloria. Voss: Let grey be a choice. Even grey is a canvas." | Yes | Climax; theme resolved | CH-04 finale |
| `STB-057` | SCR-STORY-01 (epilogue) — CH-04 epilogue | Mira | *Mira:* "Every thread has a story. Every outfit has a personality." / "Everything I make from now on, I'll make with someone's memory in it." | Yes | Epilogue and closure | CH-04 finale |

### 5. Mystery boxes per chapter

| World | Mystery question | Planted at | Recalled at | Answered at |
|---|---|---|---|---|
| CH-01 | Why did Grandma hide her patterns - and where is the Last Collection? | `STB-001` | `STB-014` | `STB-043` |
| CH-02 | Who is sending the grey vans that drain the colour from the street? | `STB-028` | `STB-029` | `STB-042` |
| CH-03 | What happened between Odette and the Master Tailor of Evenhem? | `STB-034` | `STB-040` | `STB-052` |
| CH-04 | What should fashion mean for Veloria now? | `STB-043` | `STB-056` | `STB-057` |

### 6. World state changes at milestones

- **Per commission completed:** the district progress ribbon fills (6 segments); the commission node turns completed; the outfit card joins the Gallery.
- **After every 6th commission (story finale):** the district plate turns full colour (`ANM-MAP-004`), a chapter banner unfurls, the next chapter opens with its Memory Page beat.
- **Restorations (RST-01..07):** the restored room vignette (`AST-BG-022..028`) is added to the studio backdrop permanently; new base materials appear on the tray shelf.
- **After CMS-03-06 (Gala):** the Evenhem Plaza backdrop uses the grey Chapter 3 layers until the finale; after the ending the map uses the post-game restored palette (`MUS-016`).
- **Ending (STB-056):** all 24 outfits on dress forms, fireflies, colour flood (`ANM-END-005`); the epilogue (`STB-057`) closes the story and unlocks the post-game studio (Free Weave, Décor, Gallery).

### 7. Dialogue, localization and narrative state

- **String keys:** `strings/stb.<STB-id>.l1` / `.l2` (story beats), `strings/cms.<CMS-id>.brief`, `strings/cms.<CMS-id>.clue.g`, `.clue.a`, `.clue.k`, `strings/cms.<CMS-id>.note` (margin note), `strings/char.<CH-id>.name`, `strings/char.<CH-id>.role`, `strings/item.<ITM-id>.name`, `strings/item.<ITM-id>.flavour`, `strings/aura.<CODE>.name`, `strings/aura.<CODE>.meaning`, `strings/rst.<RST-id>.name`, `strings/rst.<RST-id>.effect`, `strings/ui.*`. No text is baked into any image.
- **Narrative state variables (saved):** `chapters_unlocked` (bitmask), `commissions_completed` (set of 24), `beats_seen` (set of STB IDs), `beats_skipped` (set), `tutorial_complete` (bool), `tutorial_skipped` (bool), `ending_seen` (bool), `free_weave_unlocked` (bool), `mystery_flags` (derived from beats seen). There are no branching choices and no consequence branches: the story is linear with skippable beats; the player's agency lives in the commissions.
- **Continuity and validation:** `tools/validate_package.py` checks that all 57 STB rows exist in `narrative.md` with the same text as `tools/fsm_story.py`, that every commission references two existing beats, that every mystery `planted/recalled/answered` beat resolves to an existing STB, and that every character has a portrait asset and a signature sound.

### 8. Narrative acceptance checklist

- [x] Every character has a want, a flaw and a change (cast tables §2.1-2.2).
- [x] Every beat maps to a screen or commission, is skippable and is at most two short lines (§4).
- [x] Each chapter's mystery box is planted, recalled and answered (§5).
- [x] Story text lives in localization keys, not baked into art (§7).
- [x] Characters appear in animation and sound tables (portraits `AST-CHAR-001..024`; motif sounds `SFX-CHAR-001..024`; portrait reactions `ANM-CHAR-*`).
- [x] No guilt, shame, panic or scary content beyond the intended family rating; Voss is treated with empathy and no character scolds the player.
- [x] Emotional beats follow difficulty: warm/funny beats follow hard ramps (e.g. `STB-003` after the tutorial, `STB-037` after grey rekindle, `STB-053` after the emotional peak), triumphant beats after chapter finals (`STB-013`, `STB-027`, `STB-056`).

**Compliance note:** this file is generated; texts are identical to `tools/fsm_story.py`, and the validator enforces it.

## 8. Progression and economy

## Progression and Economy — Fashion Studio Merge: The Threads of Memory

Owner: game designer. Currency, sources and sinks are defined in `tools/fsm_data.py` (`ECONOMY`, `RESTORATIONS`, `DECOR`) and mirrored in `data/catalog.json`. This is a **progression-only premium game**: there are no purchases, no ads, no energy, no timers and no random rewards. The economy exists to pace studio restoration and to reward discovery.

### 1. Progression goals and player choices

- **Goals:** complete 24 commissions (4 chapters), discover up to 143 items (Swatch Book), collect 24 outfits (Gallery), restore 7 studio rooms, and — after all rooms — decorate the studio with 12 optional décor items.
- **Choices:** the order of commissions inside an open chapter (the chapter's 6 nodes open progressively as the previous commission completes, so the order is guided); whether to hunt bonus discoveries (each is +4 Sparks); whether to aim for Clean Weave and Unaided (+10 each); when to spend Sparks on the next room (rooms are bought in fixed story order, so no purchase can dead-end); which décor items to buy after the 7th room (purely cosmetic, player expression).
- **No dominant strategy / no grind:** base rewards alone fund every room before it is needed (proved below); bonuses are optional positive extras, never requirements.

### 2. Currency table

| Currency ID | Name | Purpose | Sources | Sinks | Starting balance | Cap | Psych rationale |
|---|---|---|---|---|---|---|---|
| `CUR-01` | Sparks (Inspiration Sparks) | Pace studio restoration and décor; make discovery feel counted | First completion of each commission: base 30 (Ch1) / 40 (Ch2) / 50 (Ch3) / 60 (Ch4); +4 per first-time discovery (blend, garment, accessory or outfit; 93 possible = 372 max); +10 Clean Weave (zero soft responses in the commission; 240 max); +10 Unaided (no Pattern Notes in the commission; 240 max) | 7 studio restorations in fixed order (total 610); 12 décor items after the 7th room (total 900, optional) | 0 | 9,999 | Goal gradient and visible progress (`references/player-experience-principles.md`, Limited); ownership (endowment, Heuristic) |

Replaying a completed commission pays nothing (`first_clear_only = true`); Free Weave pays nothing. There is no other currency, no premium currency and no paid item.

### 3. Whole-game balance (deterministic minimum path, no bonuses)

Every commission completed once in order, no discovery/Clean Weave/Unaided bonuses, every room bought at its gate. "Discoveries" = canonical new items (blend if any + garment + accessory + outfit) that would earn +4 each in real play.

| Commission | Title | Base Sparks | Discoveries | Spent | Room restored (cost) | Balance after |
|---|---|---|---|---|---|---|
| CMS-01-01 | The Apprentice's Apron | 30 | 3 | - | - | 30 |
| CMS-01-02 | The Postman's Raincloak | 30 | 4 | 30 | The Cutting Room | 30 |
| CMS-01-03 | The Retired Pilot | 30 | 4 | 40 | The Button Tin | 20 |
| CMS-01-04 | The Flower-Seller's Festival Dress | 30 | 4 | - | - | 50 |
| CMS-01-05 | The Ferrywoman's Greatcoat | 30 | 4 | - | - | 80 |
| CMS-01-06 | The Lantern-Maker's Festival Cape | 30 | 4 | 60 | The Music Room | 50 |
| CMS-02-01 | The Lonely Musician | 40 | 4 | - | - | 90 |
| CMS-02-02 | The Ballet Dancer's Tutu | 40 | 4 | 80 | The Velvet Salon | 50 |
| CMS-02-03 | The Opera Singer's Stage Gown | 40 | 4 | 80 | The Bell Loft | 10 |
| CMS-02-04 | The Mayor's Ceremonial Coat | 40 | 4 | - | - | 50 |
| CMS-02-05 | The Palace Archivist's Heritage Coat | 40 | 4 | - | - | 90 |
| CMS-02-06 | The Children's Choir Parade Cape | 40 | 4 | 120 | The Button Archive | 10 |
| CMS-03-01 | The Little Inventor's Flight Suit | 50 | 4 | - | - | 60 |
| CMS-03-02 | The Loom Operator's Rekindled Apron | 50 | 3 | - | - | 110 |
| CMS-03-03 | The Lamplighter's Glow Coat | 50 | 4 | - | - | 160 |
| CMS-03-04 | The Evenhem Clerk's Sunday Coat | 50 | 3 | - | - | 210 |
| CMS-03-05 | The Harbour Chorister's Song Dress | 50 | 4 | - | - | 260 |
| CMS-03-06 | The Master Tailor's Reformer's Coat | 50 | 4 | 200 | Grandma's Attic | 110 |
| CMS-04-01 | The Schoolteacher's First-Day Dress | 60 | 4 | - | - | 170 |
| CMS-04-02 | The Admiral's Greatcoat | 60 | 4 | - | - | 230 |
| CMS-04-03 | The Lightkeeper's Storm Coat | 60 | 4 | - | - | 290 |
| CMS-04-04 | The Music-Box Maker's Waltz Coat | 60 | 4 | - | - | 350 |
| CMS-04-05 | Voss's Firefly Coat | 60 | 4 | - | - | 410 |
| CMS-04-06 | The Forgotten Queen's Childhood Dress | 60 | 4 | - | - | 470 |

- **Totals:** base rewards 1,080; restoration spend 610; minimum ending balance 470 ≥ 0. With all bonuses a player can earn up to 1,080 + 372 + 240 + 240 = **1,932** Sparks (ending 1,322 after rooms), enough to buy all 12 décor items (900) and still hold 422.
- **Pacing checks:** no negative balance at any step (lowest is 10 after CMS-02-03 and CMS-02-06); every room is affordable at its gate on base rewards alone (checked by `tools/verify_game_data.py` and the simulator); no soft lock (rooms are gated by story order and cost nothing else); no dead end (free weaveable pairs always exist; hints are free); no grind (no action is repeated for currency).
- **Free-player completion:** the entire game — 24 commissions, 7 restorations, 143/143 discoveries, the ending and all décor — is completable with no purchase because there is nothing to purchase.
- **Optional-spender path:** `N/A — no purchases exist`.
- **Endowed progress / visible progress:** from the first commission, 3 discoveries of 143 and 1 of 24 outfits are recorded; the map shows the next node and the next room's cost; the mid-game milestone (chapter 2 finale, CMS-02-06) unlocks Free Weave and the Button Archive and is rewarded with a story show — fighting the mid-game slump without pressure.

### 4. Unlock schedule

Commission nodes open in order (node n+1 opens when node n completes); chapters open with their story beat. Restorations open at their gate and cost Sparks. Free Weave opens after CMS-02-06. Décor opens after RST-07.

| Unlock ID | Feature / content | Unlock condition | Exact level or cost | What the player sees before unlock | Psych purpose |
|---|---|---|---|---|---|
| `UNL-01` | Commission CMS-01-01 (tutorial) | New game | Free | Tutorial node lit on the map | Safety |
| `UNL-02` | Restorations RST-01 The Cutting Room | After CMS-01-02 | 30 Sparks | Locked card with "not yet" ribbon and the two materials shown | Goal gradient |
| `UNL-03` | RST-02 The Button Tin | After CMS-01-03 | 40 Sparks | Locked card | Goal gradient |
| `UNL-04` | RST-03 The Music Room (Melody: Opera Satin, Bow Tie) | After CMS-01-06 | 60 Sparks | Locked card | Curiosity |
| `UNL-05` | RST-04 The Velvet Salon (Crown: Midnight Velvet, Gold Thread) | After CMS-02-02 | 80 Sparks | Locked card | Curiosity |
| `UNL-06` | RST-05 The Bell Loft (Bell Button, Crest Button) | After CMS-02-03 | 80 Sparks | Locked card | Goal gradient |
| `UNL-07` | RST-06 The Button Archive (Spark: Tinker's Twill, Copper Wire, Gear Button; grey cloth + grey thread) | After CMS-02-06 | 120 Sparks | Locked card with the Evenhem stamp | Anticipation |
| `UNL-08` | Free Weave sandbox | CMS-02-06 completed | Free | Free Weave banner on the map | Autonomy |
| `UNL-09` | RST-07 Grandma's Attic (Firefly Tulle, Heirloom Lace, Star Sequins; the Last Collection room) | After CMS-03-06 | 200 Sparks | Locked attic door on the studio wall | Mystery |
| `UNL-10` | Décor shelf (12 items) | RST-07 restored | 40-120 Sparks each (total 900) | Décor button with a "studio whole" hint | Self-expression |
| `UNL-11` | Story Replay archive | First beat seen | Free | Tab in the menu | Ownership |
| `UNL-12` | Outfit Gallery | First outfit completed | Free | Locked card silhouettes | Completion |

**Day 1 / Day 7 / Day 30 journey (premium, no daily systems):**

| Day | What the player likely does | What they feel | What they see | Need served | KPI to watch |
|---|---|---|---|---|---|
| Day 1 (first 45-60 min) | Tutorial, Chapter 1 (6 commissions), RST-01..03, first chapter finale show | Delight, competence, "one more commission" | Colour returning to Threadneedle Lane; 3 restored rooms | Curiosity, competence | Tutorial completion, commissions per session, session length distribution |
| Day 7 (returning by choice) | Chapter 2-3, first grey-rekindle commissions, Free Weave, Swatch Book filling | Mastery, empathy for Voss, ownership | Boutique Row parade, Evenhem Plaza, ~60-90 items discovered | Competence, relatedness | Chapter completion pace, hint rate, soft-response rate |
| Day 30 (or after ~3 h) | Chapter 4, the Last Collection, ending, 100% Swatch Book and Gallery, décor | Pride, closure, warmth | Colour flood, all 24 outfits on dress forms, restored studio | Completion, meaning | Ending completion %, 143/143 rate, Thank You Test answer, review sentiment |

### 5. Restoration and collection tree

| ID | Name | Gate (after) | Cost (Sparks) | Unlocks (base materials) | Effect and visible world change | Time to earn for a free player | Trade-off / choice |
|---|---|---|---|---|---|---|---|
| `RST-01` | The Cutting Room | CMS-01-02 | 30 | Feather Trim, Leather Cord | Cutting table, pinned patterns, shears; feather/leather trims join the tray | ~2 commissions (8 min) | Fixed order — no wrong choice possible |
| `RST-02` | The Button Tin | CMS-01-03 | 40 | Petal Button, Pearl Button | Button-jar wall shelf; two button trims | ~3 commissions | Fixed order |
| `RST-03` | The Music Room | CMS-01-06 | 60 | Opera Satin, Bow Tie | Music-room bay with playbill wall; first Melody materials | ~4 commissions | Fixed order |
| `RST-04` | The Velvet Salon | CMS-02-02 | 80 | Midnight Velvet, Gold Thread | Fitting room with mirror and drapes; first Crown materials | ~6 commissions | Fixed order |
| `RST-05` | The Bell Loft | CMS-02-03 | 80 | Bell Button, Crest Button | Rafter loft with shop-bells and signboards | ~7 commissions | Fixed order |
| `RST-06` | The Button Archive | CMS-02-06 | 120 | Tinker's Twill, Copper Wire, Gear Button, Standard-Issue Flannel, Standard-Issue Grey Thread | Card-catalogue drawers and the Evenhem grey trunk; first Spark and grey materials | ~10 commissions | Fixed order |
| `RST-07` | Grandma's Attic | CMS-03-06 | 200 | Firefly Tulle, Heirloom Lace, Star Sequins | The Last Collection room, moonlit attic and cedar wardrobe | ~17 commissions | Fixed order; unlocks Décor |
| `DCR-01`..`DCR-12` | Décor shelf (Lace Window Curtains 40, Brass Reading Lamp 40, Potted Fern 50, Woven Pattern Rug 60, Cat Cushion 60, Button-Jar Shelf 60, Stained-Glass Window 80, Little Music Box 80, Patchwork Wall Quilt 90, Firefly Lanterns 100, Gilded Dress Form 120, Family Portrait Frame 120) | RST-07 | 40-120 each (total 900) | none (cosmetic) | Visible décor pieces in the studio backdrop | post-game surplus | Real self-expression choice: pick what you like |

**Collection progress:** Swatch Book counts are visible from the first discovery (`{found}/143`, per-tab counts); Gallery shows 24 cards with locked silhouettes; the map's district ribbon shows `{done}/6` per district.

### 6. Anti-exploit and integrity

- **Device clock:** the economy has no timer, streak, daily reward or offline earning, so a clock change has no economic effect. Timestamps are only stored for save metadata and analytics; no rule depends on wall-clock time.
- **Double rewards:** `first_clear_only` — a commission's Sparks are granted exactly once, keyed by `commission_id` in the save (`commission_rewards_granted` set); claims are idempotent; the 300 ms button debounce blocks double taps; an interrupted claim at app kill resolves by granting only if the commission ID is not in the granted set.
- **Negative balance:** `Spend(cost)` returns false unless `balance ≥ cost`; balance is clamped to `[0, 9999]` on load and on every award; overflow above the cap is discarded with a toast (never a wrap-around).
- **Save tamper:** local single-player save; editing is possible but harmless (no purchases, no leaderboards, no online state). The loaded balance is clamped and impossible states are repaired (`balance ≥ 0`, counts `≤ 143`, `rooms ⊆ RST-01..07` in order).
- **Dominant strategies, inflation, grind:** no repeatable reward exists (replays pay 0); bonus caps are fixed (372 + 240 + 240); total earnable 1,932 vs total sinks 1,510 → a bounded, non-inflationary currency; there is nothing to grind.
- **Offline / interrupted claim:** all state is local; save after every award and purchase (atomic write, `GAME-SAVE-14`).

### 7. Economy simulator (Standard preset: economy exists)

`python tools/simulate_economy.py` — 10,000 simulated full playthroughs, seed 20261230. Each run samples a care level (clean/unaided bonus probability 0.25-0.98) and an exploration rate (bonus discovery probability 0.0-0.3 per eligible recipe); canonical discoveries always pay +4; restorations are bought at their gate; décor is bought after RST-07 while affordable.

| Metric | Result | Pass criterion | Status |
|---|---|---|---|
| Runs | 10,000 | 10,000 | PASS |
| Soft locks (a restoration unaffordable at its gate) | 0 | 0 | PASS |
| Negative balances | 0 | 0 | PASS |
| Runs restoring all 7 rooms | 10,000 / 10,000 | 10,000 | PASS |
| Final balance min / median / max | 2 / 302 / 422 (after décor purchases) | min ≥ 0 | PASS |
| Décor items bought (min / median / mean / max) | 11 / 12 / 11.998 / 12 | no run below 11 | PASS |
| Runs buying all 12 décor items | 9,981 / 10,000 | informational (optional sink) | PASS |
| Deterministic no-bonus minimum path | ends at 470 Sparks after all rooms | ≥ 0 | PASS |

Simulator result: **PASS — 0 soft locks, 0 negative balances, 10,000/10,000 runs restore every room.** The simulator covers free players only; there are no spender cohorts because no purchases exist.

### 8. Acceptance checklist

- [x] Every currency, source and sink has an ID (`CUR-01`; sources: commission base, discovery, clean weave, unaided; sinks: `RST-01..07`, `DCR-01..12`) and test cases (`TC-ECN-001..008`).
- [x] Whole-game balance table is complete through launch end (§3).
- [x] Free-player completion is verified per `references/ethics.md` rule 5 (no purchase exists; minimum path funds every room).
- [x] Negative balances, double claims, clock tampering and interrupted claims are handled (§6).
- [x] Unlock schedule shows Day 1, Day 7 and Day 30 (§4).
- [x] Simulator run count and pass criteria meet the Standard preset (economy exists → simulator required; 10,000 runs PASS).
- [x] Every progression mechanic has a Psych Rationale and evidence strength (§2, §4, §5).
- [x] No progression rule violates `references/ethics.md` hard rules 1-5 (no paid randomness, no gambling look-alikes, no fake urgency, no pay-to-win, no paywalled completion).

**Compliance note:** numbers in §3 and §7 come from `tools/simulate_economy.py` and `tools/verify_game_data.py`; the Unity ledger (`GAME-ECONOMY-07`) must reproduce them in EditMode tests (`TC-ECN-001..008`).

## 9. Screens and UI

## Screens and UI — Fashion Studio Merge: The Threads of Memory

Owner: UI designer + Unity UI developer. Visual depth rules (2.5D look) are owned by `art-assets.md`; motion states by `animation-audio.md`; measurable accessibility rules by `accessibility-localization.md`. Asset IDs (`AST-*`), animation IDs (`ANM-*`), sound IDs (`SFX-*`/`MUS-*`) and analytics IDs (`ANL-*`) are the real IDs from `data/asset-register.csv`, `animation-audio.md` and `analytics-privacy.md`. Reference resolution 1920x1080 landscape.

### 1. Screen map and flow

| Screen ID | Name | Type | Purpose | Entry points |
|---|---|---|---|---|
| `SCR-BOOT-01` | Splash and loading | Full screen | Load save + content validation, show emblem and progress | App launch |
| `SCR-CONSENT-01` | Privacy and consent | Modal full screen | First-launch equal-prominence analytics choice (re-openable) | First launch; Settings |
| `SCR-MENU-01` | Main menu | Full screen | Continue/Play, Studio Map, Swatch Book, Gallery, Settings, Credits; shows next reward | Boot, back from map, pause → leave |
| `SCR-STORY-01` | Memory Page | Full-screen overlay | Plays one skippable story beat with portrait and caption | Chapter open/close, finale, epilogue, result "Replay story" |
| `SCR-STORYREPLAY-01` | Story Replay archive | Panel | Lists chapter and commission beats seen; replays any beat | Menu, Pause |
| `SCR-MAP-01` | Studio Map | Full screen | 4 districts, 24 commission nodes, 7 restoration nodes, district colour states | Menu, result continue, story end, restoration result |
| `SCR-BRIEF-01` | Commission Brief | Full screen | Memory Brief, blueprint sockets with aura chips, customer portrait, Start | Map node selected |
| `SCR-STUDIO-01` | Weave Studio | Full-screen gameplay | The Loom Bench, Mannequin, tray, brief, blueprint, hint, swatch | Brief Start, Continue |
| `SCR-FREEWEAVE-01` | Free Weave Studio | Gameplay variant | Sandbox bench without blueprint or rewards | Map after CMS-02-06 |
| `SCR-HINT-01` | Pattern Notes popup | Popup | 3-tier free hints for the current commission | Studio hint button |
| `SCR-PRESENT-01` | Present Outfit (fashion show) | Full-screen overlay | Outfit reveal, customer joy, colour bloom, stamp | Present Outfit button |
| `SCR-RESULT-01` | Commission Complete | Full screen | Afterglow: outfit card, Sparks count-up, badges, discoveries, story outro | Presentation end/skip |
| `SCR-SWATCH-01` | Swatch Book | Panel | 143-item collection by tab + recipe cards | Studio, map, menu, result |
| `SCR-GALLERY-01` | Outfit Gallery | Panel | 24 outfit cards with presentation replay | Menu, map, result |
| `SCR-RESTORE-01` | Studio Restoration | Panel | 7 room cards: cost, unlock list, restore | Map restoration nodes, result |
| `SCR-DECOR-01` | Studio Décor | Panel | 12 cosmetic items (post RST-07) | Map, restoration screen |
| `SCR-PAUSE-01` | Pause | Popup | Resume, Settings, Story Replay, Leave to map | Pause button, Android back in studio |
| `SCR-SETTINGS-01` | Settings | Panel | Audio, music, haptics, reduced motion, high contrast, colour-blind palette, text size, captions, consent, replay tutorial, reset progress | Menu, Pause, Consent screen |
| `SCR-CREDITS-01` | Credits | Panel | Credits, licences, version | Menu |
| `SCR-ERROR-01` | Error / storage popup | Popup | Friendly error, Retry, Continue offline | Any save or content error |

#### Flow diagram

```mermaid
flowchart TD
  BOOT[SCR-BOOT-01] -->|first launch| CONSENT[SCR-CONSENT-01]
  BOOT -->|returning| MENU[SCR-MENU-01]
  CONSENT -->|any choice| MENU
  MENU -->|Continue / Play| MAP[SCR-MAP-01]
  MENU --> SWATCH[SCR-SWATCH-01]
  MENU --> GALLERY[SCR-GALLERY-01]
  MENU --> SETTINGS[SCR-SETTINGS-01]
  MENU --> CREDITS[SCR-CREDITS-01]
  MENU --> REPLAY[SCR-STORYREPLAY-01]
  MAP -->|node select| BRIEF[SCR-BRIEF-01]
  MAP -->|restoration node| RESTORE[SCR-RESTORE-01]
  MAP -->|Free Weave| FREE[SCR-FREEWEAVE-01]
  MAP -->|chapter open/close| STORY[SCR-STORY-01]
  STORY -->|end/skip| BRIEF
  BRIEF -->|Start| STUDIO[SCR-STUDIO-01]
  STUDIO -->|hint| HINT[SCR-HINT-01]
  STUDIO -->|swatch| SWATCH
  STUDIO -->|present valid| PRESENT[SCR-PRESENT-01]
  STUDIO -->|pause / back| PAUSE[SCR-PAUSE-01]
  PRESENT -->|end/skip| RESULT[SCR-RESULT-01]
  RESULT -->|continue| MAP
  RESULT -->|restore| RESTORE
  RESULT -->|replay beat| STORY
  PAUSE -->|resume| STUDIO
  PAUSE -->|leave| MAP
  PAUSE -->|settings| SETTINGS
  RESTORE -->|restored| MAP
  RESTORE --> DECOR[SCR-DECOR-01]
  SETTINGS -->|consent| CONSENT
  SETTINGS -->|back| MENU
  SETTINGS -->|back from pause| PAUSE
  ERROR[SCR-ERROR-01] -.->|retry| BOOT
```

#### Navigation rules

- **Android back:** closes the top popup first (`SCR-HINT-01`, `SCR-PAUSE-01`, `SCR-ERROR-01`), then returns to the parent screen; in `SCR-STUDIO-01`/`SCR-FREEWEAVE-01` back opens `SCR-PAUSE-01` and never quits; on `SCR-MAP-01` back returns to `SCR-MENU-01`; on `SCR-MENU-01` back asks "Leave the studio?" once (nothing is lost; progress is saved continuously).
- **Desktop / web focus loss:** gameplay is untimed and saves on every action, so focus loss simply pauses audio (150 ms fade), keeps state and restores on focus gain. No timers run, so nothing is "lost" while unfocused.
- **Home / quit confirmation:** closing the app loses nothing beyond the last action performed within the previous 0 ms-2 s (save is written after every action; a backgrounding event flushes immediately).
- **Purchase, consent and parent-gate paths:** no purchases exist, so no parent gate or store flow is present. Consent is reached from `SCR-CONSENT-01` (first launch) and `SCR-SETTINGS-01` (re-open); both choices have equal shape, size and position; rejecting keeps the game fully playable.
- **Deep links:** none (no notifications, no URLs). Tapping the app icon opens `SCR-BOOT-01` and resumes the last state.
- **Rate prompt:** none in game (`N/A — no in-game rating prompt; players rate through the store at will`, `references/ethics.md` rule 6).

### 2. Screen specifications

#### SCR-BOOT-01 — Splash and loading

| Field | Content |
|---|---|
| Screen ID | `SCR-BOOT-01` |
| Purpose | Show the studio emblem while the save loads and content validates |
| Requirement IDs | `REQ-010`, `REQ-017`, `REQ-024`, `REQ-031` |
| Preconditions | App launch |
| Layout | Full-screen `AST-BRAND-002` splash; emblem `AST-BRAND-001` centred at 320 px; spinner `AST-UI-017` at bottom centre (96 px above the safe bottom); version label bottom-left |
| Elements | `AST-BRAND-002`, `AST-BRAND-001`, `AST-017`-style spinner `AST-UI-017`, version text (`strings/ui.version`), loading text (`strings/ui.loading`) |
| States | loading (spinner), ready (fade out), error (go to `SCR-ERROR-01`) |
| Actions | None (no input during load); tap/key after ready continues immediately |
| Animations in/out | In: `ANM-UI-001` (220 ms). Out: `ANM-UI-001` to consent or menu |
| Sounds | `MUS-001` fades in over 800 ms |
| Back behaviour | Android back ignored during loading; after ready, back leaves the app |
| Edge cases | Load > 3 s shows "Still opening the studio…"; content validation failure goes to `SCR-ERROR-01`; corrupted save triggers backup recovery silently with a toast |
| Accessibility | Spinner is static under reduced motion with the loading text; emblem has alt text "Fashion Studio Merge emblem" (screen reader) |
| Analytics | `ANL-001` `app_open`; `ANL-002` `first_open` (once); `ANL-032` `save_migration` if a migration ran |

#### SCR-CONSENT-01 — Privacy and consent

| Field | Content |
|---|---|
| Screen ID | `SCR-CONSENT-01` |
| Purpose | Ask, once, whether anonymous play statistics may be shared; equal-prominence choice |
| Requirement IDs | `REQ-025`, `REQ-026`, `REQ-029` |
| Preconditions | First launch only, or opened from Settings |
| Layout | Modal sheet `AST-UI-023` centred; illustration `AST-UI-053` top-left; title + 3 short bullet lines (what is collected: commission progress, clicks, errors; what is never collected: name, contacts, location); two equal choice cards `AST-UI-052` side by side at the bottom: "Share anonymous play data" (quill) and "No thanks" (curtain) |
| Elements | `AST-UI-023`, `AST-UI-053`, `AST-UI-052-share`, `AST-UI-052-decline`, `AST-UI-052-chosen`, `AST-UI-005` (only in Settings re-open showing current state) |
| States | default; chosen (stitched check ribbon on chosen card); settings-reopen mode |
| Actions | Choose share → save consent → close; Choose no thanks → save consent → close; both return to the same destination; Settings re-open shows the current state with "Change anytime in Settings" |
| Animations in/out | `ANM-UI-002` open, `ANM-UI-003` close |
| Sounds | `SFX-UI-007` open, `SFX-UI-017` confirm, `SFX-UI-008` close |
| Back behaviour | Allowed; closing without choosing leaves analytics off (the conservative default) and closes to the menu |
| Edge cases | Double tap on a card debounced 300 ms; opening from Settings never re-asks on next launch |
| Accessibility | Both cards identical in size and weight; each has a text label and icon; focus starts on the question text; keyboard Tab reaches both cards; screen-reader labels read the full statement |
| Analytics | `ANL-005` `consent_shown`; `ANL-006` `consent_changed` with `choice` and `source` |

#### SCR-MENU-01 — Main menu

| Field | Content |
|---|---|
| Screen ID | `SCR-MENU-01` |
| Purpose | Continue the story or jump to collections and settings; show the next reward calmly |
| Requirement IDs | `REQ-017`, `REQ-023`, `REQ-034` |
| Preconditions | Boot complete, returning launch, back from map |
| Layout | `AST-BRAND-004` key art full-screen (calm left 40%); left column from 35% height: primary button "Continue" (largest, `AST-UI-001`), then secondary "Studio Map", "Swatch Book" (shows `{found}/143`), "Outfit Gallery" (`{done}/24`), then icon row (settings, credits, story replay); bottom-left: next-reward line "Next: {restore room name} — {cost} Sparks" or "Next: {commission title}" |
| Elements | `AST-BRAND-004`, `AST-UI-001-*`, `AST-UI-002-*`, `AST-UI-003-*`, `AST-UI-004` glyphs (settings, book, gallery, map, home), `AST-UI-011` Spark chip |
| States | Continue enabled if a save exists, else "Play"; all buttons have default/pressed/focused/hover/disabled |
| Actions | Continue → resume last state (map or studio); Studio Map → `SCR-MAP-01`; Swatch Book → `SCR-SWATCH-01`; Gallery → `SCR-GALLERY-01`; Settings → `SCR-SETTINGS-01`; Credits → `SCR-CREDITS-01`; Story Replay → `SCR-STORYREPLAY-01` |
| Animations in/out | In `ANM-UI-001`, buttons idle `ANM-UI-007`; out `ANM-UI-001` |
| Sounds | `MUS-001`; button sounds `SFX-UI-001`/`SFX-UI-002` |
| Back behaviour | Asks once "Leave the studio?" (progress is saved; Leave/Stay) |
| Edge cases | Rapid taps debounced 300 ms; very long translated labels wrap to two lines; 150% text pushes buttons into a scroll column, never off-screen |
| Accessibility | Focus order: Continue → Map → Swatch → Gallery → icon row; visible focus ring `ANM-UI-006`; contrast per §5; screen-reader labels include counts |
| Analytics | `ANL-003` `session_start`; `ANL-029`/`ANL-030` not here |

#### SCR-STORY-01 — Memory Page

| Field | Content |
|---|---|
| Screen ID | `SCR-STORY-01` |
| Purpose | Play one skippable story beat: up to two short lines with a speaker nameplate and portrait/illustration |
| Requirement IDs | `REQ-015`, `REQ-022`, `REQ-023` |
| Preconditions | Chapter opener/closer, finale, epilogue or "Replay story" from result |
| Layout | `AST-UI-043` Memory Page plate; top-left chapter banner `AST-UI-038-*` for chapter beats; speaker portrait `AST-CHAR-*` (Odette beats use `ANM-CHAR-005` vignette) right third; nameplate `AST-UI-044-*` and two caption lines centred-left; Skip control `AST-UI-046` top-right; "Tap to continue" caption bottom-centre |
| Elements | `AST-UI-043`, `AST-UI-038-*`, `AST-CHAR-*`, `AST-UI-044-*`, `AST-UI-046-*`, `AST-UI-054-tap` in tutorial beats |
| States | line 1 shown; line 2 shown (if present); finished |
| Actions | Tap/Space/Enter → next line then close; Skip → close immediately and record `beats_skipped`; Replay uses the same screen from the archive |
| Animations in/out | Portrait appear `ANM-CHAR-006`; Odette vignette `ANM-CHAR-005`; texture page fade 180 ms; out `ANM-UI-001` |
| Sounds | `MUS-010`; `SFX-CHAR-029` appear; character motif `SFX-CHAR-001..024` (e.g. `SFX-CHAR-002` for Odette) |
| Back behaviour | Equals Skip: closes the beat and returns to the opener (chapter start → map; result beat → result) |
| Edge cases | Tap during fade ignored until beat ready (120 ms); beat replay from archive returns to archive; long translated text wraps to 2 lines max per line pair with 150% text |
| Accessibility | Captions are the primary text (no audio needed); "Tap to continue" is also announced to screen readers; reduced motion shows static portrait, no vignette drift |
| Analytics | `ANL-029` `story_beat_shown`; `ANL-030` `story_beat_skipped` |

#### SCR-STORYREPLAY-01 — Story Replay archive

| Field | Content |
|---|---|
| Screen ID | `SCR-STORYREPLAY-01` |
| Purpose | Replay any story beat already seen |
| Requirement IDs | `REQ-015` |
| Preconditions | At least one beat seen |
| Layout | `AST-UI-023` modal sheet; left column chapter list (4 chapters + finale); right column list rows `AST-UI-016-*` of beats with speaker initials and beat location |
| Elements | `AST-UI-023`, `AST-UI-016-default`, `AST-UI-016-selected`, `AST-UI-016-locked`, `AST-UI-014` scroll |
| States | beat seen (row enabled); beat unseen (row hidden — the archive lists only seen beats) |
| Actions | Select row → `SCR-STORY-01` replay; back → return |
| Animations in/out | `ANM-UI-002`/`ANM-UI-003`; tab `ANM-UI-011` |
| Sounds | `SFX-UI-006`, `SFX-UI-002` |
| Back behaviour | Closes to previous screen |
| Edge cases | Empty state (first launch before any beat): only reachable after STB-001 so never empty; 57 rows scroll |
| Accessibility | Rows are focusable list items with role and speaker; keyboard PageUp/PageDown scroll |
| Analytics | `ANL-029` on replay |

#### SCR-MAP-01 — Studio Map

| Field | Content |
|---|---|
| Screen ID | `SCR-MAP-01` |
| Purpose | Choose the next commission, see district colour progress, open restorations, Free Weave after CMS-02-06 |
| Requirement IDs | `REQ-011`, `REQ-013`, `REQ-016`, `REQ-033` |
| Preconditions | At least the tutorial complete, or menu "Studio Map" |
| Layout | `AST-BG-021` sky strip + 4 district plates `AST-BG-017..020`; on each plate a row of 6 commission nodes `AST-UI-034-*` joined by stitched path segments `AST-UI-035-*`; district plate sign `AST-UI-036-*`; district progress ribbon `AST-UI-009-*` (`{done}/6`); restoration nodes `AST-UI-037-*` at district ends; top bar: title, Spark chip `AST-UI-011`, back icon; "Free Weave" banner button `AST-UI-057` after CMS-02-06 |
| Elements | `AST-BG-021`, `AST-BG-017..020`, `AST-UI-034-locked/available/completed/story`, `AST-UI-035-dormant/lit`, `AST-UI-036-*`, `AST-UI-009-*`, `AST-UI-037-*`, `AST-UI-011`, `AST-UI-019`, `AST-UI-003` icon buttons |
| States | node locked / available / completed / story; district dormant / restored; restoration locked / affordable / restored |
| Actions | Tap available node → `SCR-BRIEF-01`; completed node → `SCR-RESULT-01` replay (no reward); story node → `SCR-BRIEF-01` with story intro first; restoration node → `SCR-RESTORE-01`; Free Weave → `SCR-FREEWEAVE-01`; back → menu |
| Animations in/out | Node unlock `ANM-MAP-001`, idle bob `ANM-MAP-002`, path draw `ANM-MAP-003`, district colour wash `ANM-MAP-004`, focus ring `ANM-MAP-005`, plate slide `ANM-MAP-006`, focus pull `ANM-MAP-008`, banner `ANM-MAP-007` |
| Sounds | `MUS-005`; `SFX-UI-016` unlock; `SFX-GP-013` colour wash |
| Back behaviour | Returns to `SCR-MENU-01` |
| Edge cases | Locked node tapped → `ANM-UI-008` + `SFX-UI-010` + toast "Finish {previous title} first"; rapid taps debounced; long district names wrap |
| Accessibility | Node states differ by ribbon/emblem plus text in the screen reader label ("Commission 3, The Retired Pilot, available"); colour-blind tokens; focus order left-to-right per district, top-to-bottom across districts; horizontal scroll with PageUp/PageDown or swipe |
| Analytics | `ANL-010` fires on commission start from brief, not here; `ANL-027`/`ANL-028` on panels |

#### SCR-BRIEF-01 — Commission Brief

| Field | Content |
|---|---|
| Screen ID | `SCR-BRIEF-01` |
| Purpose | Present the customer's memory, the blueprint aura requirements and clues before weaving |
| Requirement IDs | `REQ-003`, `REQ-015`, `REQ-022` |
| Preconditions | Available node selected on the map |
| Layout | `AST-BG` chapter backdrop dimmed 30%; left: customer portrait `AST-CHAR-*` in `AST-UI-045-*` frame + Memory Brief card `AST-UI-024-*` with brief text and clue ribbons `AST-UI-025-*`; centre-right: blueprint board `AST-UI-027` with three sockets `AST-UI-026-garment/accessory/keepsake` showing aura chips `AST-UI-008-*` and the keepsake item icon `AST-ITEM-*`; bottom: primary button `AST-UI-001-default` "Start weaving" and secondary "Back" |
| Elements | `AST-UI-024`, `AST-UI-025`, `AST-UI-027`, `AST-UI-026-*`, `AST-UI-008-*`, `AST-UI-045`, `AST-CHAR-*`, `AST-ITEM-{keepsake}`, `AST-UI-049` (Weave Law card link), `AST-UI-001`, `AST-UI-002` |
| States | first view (story intro beat first if any); replay view (completed commission, no start) |
| Actions | Start weaving → `SCR-STUDIO-01` (fires `ANL-010`); Weave Law card → popup; back → `SCR-MAP-01`; tap a socket → tooltip explaining exact aura |
| Animations in/out | Portrait appear `ANM-CHAR-006`, clue ribbon highlight `AST-UI-025-highlight`, sign `ANM-UI-002`/`ANM-UI-003`; out `ANM-UI-001` |
| Sounds | `MUS-002`/`MUS-008`/`MUS-009` by chapter (fade 600 ms); `SFX-CHAR-029`, `SFX-UI-001` |
| Back behaviour | Returns to `SCR-MAP-01` |
| Edge cases | Text at 150% scrolls the brief card; very long customer names ellipsize in the frame but full name on the nameplate; double tap Start debounced |
| Accessibility | Aura chips carry icon + pattern + text name in the screen reader label ("Garment socket: Sky plus Ember"); focus order: brief → sockets → Weave Law → Start → Back; keyboard Enter starts |
| Analytics | `ANL-010` `commission_start` {commission_id, chapter, type, first_time} |

#### SCR-STUDIO-01 — Weave Studio (gameplay HUD)

| Field | Content |
|---|---|
| Screen ID | `SCR-STUDIO-01` |
| Purpose | The core creative loop: read the blueprint, weave pairs on the Loom Bench, dress the Mannequin, present |
| Requirement IDs | `REQ-001`..`REQ-010`, `REQ-022`, `REQ-032` |
| Preconditions | Brief Start or Continue |
| Layout | Top bar `AST-UI-047`: commission title, Spark chip `AST-UI-011`, hint icon button `AST-UI-003` (Pattern Notes), Swatch Book icon button, pause icon button. Left column: Memory Brief card `AST-UI-024` (compact) + Blueprint board `AST-UI-027` with 3 sockets `AST-UI-026-*` + aura chips `AST-UI-008-*`. Centre: Mira sprite (`ANM-CHAR-001`) at the worktable; below her the Loom Bench: two pin pedestals `AST-UI-030-empty/hover/filled`, the result pedestal `AST-UI-031-empty/charging/revealed` between them, primary Weave button `AST-UI-001-*` below, secondary Clear Bench `AST-UI-002-*` and Weave Law card `AST-UI-049`. Right: Mannequin with garment/accessory/heart socket rings `AST-UI-032-empty/valid/invalid/filled` and hero Present button `AST-UI-033-*`. Bottom: tray shelf `AST-UI-048-*` holding item cards `AST-UI-028-*` (each: item icon `AST-ITEM-*`, aura ribbon `AST-UI-029-*`, name label) with tabs "Tray" and "Found {n}" |
| Elements | `AST-UI-047`, `AST-UI-011`, `AST-UI-003`, `AST-UI-004` glyphs, `AST-UI-024`, `AST-UI-025`, `AST-UI-027`, `AST-UI-026-*`, `AST-UI-008-*`, `AST-UI-030-*`, `AST-UI-031-*`, `AST-UI-001-*`, `AST-UI-002-*`, `AST-UI-049`, `AST-UI-032-*`, `AST-UI-033-*`, `AST-UI-048-*`, `AST-UI-028-*`, `AST-ITEM-*`, `AST-UI-029-*`, `AST-UI-045`, `AST-CHAR-*`, `AST-UI-056-*` discovery banner, `AST-UI-050` not here |
| States | idle; dragging; one pin filled; two pins filled (Weave enabled); weaving (charging); discovery; soft response (no-resonance / fray / knot / invalid shape); all sockets valid (Present ready glow) |
| Actions | Drag/tap-tap cards (`CTRL-01..05`) to pins or sockets; Weave (`CTRL-06`); Present (`CTRL-07`); Clear Bench (`CTRL-08`); hint (`CTRL-09`) → `SCR-HINT-01`; Swatch (`CTRL-10`) → `SCR-SWATCH-01`; pause (`CTRL-11`) → `SCR-PAUSE-01`; tray tabs switch between unlocked bases + keepsake and discovered items |
| Animations in/out | All `ANM-GP-001..022`, `ANM-CHAR-001..004`, `ANM-AMB-001..018`, `ANM-FX-*` as triggered; screen in/out `ANM-UI-001` |
| Sounds | `MUS-002`/`MUS-008`/`MUS-009` base + `MUS-003` flow layer + `MUS-004` bloom layer; `SFX-GP-*`; `SFX-UI-*`; ambience `SFX-AMB-001..005` |
| Back behaviour | Opens `SCR-PAUSE-01` (never leaves immediately) |
| Edge cases | Rapid taps debounced 300 ms; second tap during weave skips animation to committed result; backgrounding during weave shows committed result on return; drag cancelled by leaving screen; tray with 19 cards scrolls horizontally; 150% text shrinks the brief card to a collapsible label and keeps all buttons |
| Accessibility | All targets ≥ 48 dp (cards 256x320 → 1.15× hit area; pins 300 px; buttons 512x160 px); focus order: tray → pins → Weave → Clear → mannequin sockets → Present → hint → swatch → pause; keyboard-only play works with tap-tap (`CTRL-05`); aura chips name colours in screen reader; captions for every soft response and discovery ("New pattern: Blossom Apron"); reduced motion: no shake, no petal spiral, static rings; high contrast outlines; colour-blind palette variant (§5); text 150% |
| Analytics | `ANL-013` `weave_attempt`; `ANL-014` `weave_discovery`; `ANL-015` `weave_soft_response`; `ANL-016` `discovery_first`; `ANL-017`/`ANL-018` hints; `ANL-020` socket filled; `ANL-021` present; `ANL-012` leave |

#### SCR-FREEWEAVE-01 — Free Weave Studio

| Field | Content |
|---|---|
| Screen ID | `SCR-FREEWEAVE-01` |
| Purpose | Sandbox weaving after CMS-02-06: no blueprint, no rewards, every unlocked material and discovered item available |
| Requirement IDs | `REQ-016` |
| Preconditions | `free_weave_unlocked` true (CMS-02-06 completed) |
| Layout | Same as `SCR-STUDIO-01` but: blueprint board replaced by the Free Weave banner `AST-UI-057` and weaver's charm card (slot for garment/accessory/keepsake to try on, no win condition); Present button hidden; "Tray" shows all unlocked bases + the last keepsake selector; no Spark chip updates |
| Elements | `AST-UI-057`, `AST-UI-030-*`, `AST-UI-031-*`, `AST-UI-001-*`, `AST-UI-002-*`, `AST-UI-028-*`, `AST-UI-029-*`, `AST-ITEM-*`, `AST-UI-047` |
| States | idle; weaving; discovery (new recipe, no Sparks); try-on preview |
| Actions | Same weave controls; Clear Bench; Swatch; hint disabled (no goal); pause → back to map |
| Animations in/out | `ANM-END-006` free-weave discovery; other `ANM-GP-*` as in studio |
| Sounds | `MUS-016` post-game theme or current chapter studio base; `SFX-GP-*`; no fanfare, no `MUS-013` |
| Back behaviour | Opens `SCR-PAUSE-01` with "Leave sandbox" |
| Edge cases | Discovering a recipe in Free Weave before its commission marks it discovered (it is the same Swatch Book); no bonus Sparks for it (free mode) |
| Accessibility | Same as `SCR-STUDIO-01`; banner text states "Sandbox - no rewards" |
| Analytics | `ANL-026` `free_weave_started`; discoveries still `ANL-016` |

#### SCR-HINT-01 — Pattern Notes popup

| Field | Content |
|---|---|
| Screen ID | `SCR-HINT-01` |
| Purpose | Show the next free hint tier for the current commission |
| Requirement IDs | `REQ-007` |
| Preconditions | Pattern Notes pressed in `SCR-STUDIO-01` |
| Layout | `AST-UI-022` popup over dimmed studio; title "Pattern Notes"; a stack of note cards `AST-UI-042-aura` (tier 1), `AST-UI-042-nudge` (tier 2 lines), `AST-UI-042-answer` (tier 3 lines); the newest note at the top; bottom buttons: primary "Another note" `AST-UI-001-default`, secondary "Close" `AST-UI-002-default`; footnote "Notes are free and always here." |
| Elements | `AST-UI-022`, `AST-UI-042-aura`, `AST-UI-042-nudge`, `AST-UI-042-answer`, `AST-UI-004` glyph hint, `AST-UI-001`, `AST-UI-002` |
| States | first open (tier 1 shown only); tier 2 shown (next nudge line per tap); tier 3 shown (answer lines); all shown (no "Another note", button disabled with "That's every note") |
| Actions | "Another note" → next line (skips lines whose step is already done); Close → back to studio; opening clears the Unaided bonus flag |
| Animations in/out | `ANM-UI-002`/`ANM-UI-003`; note slide 160 ms |
| Sounds | `SFX-UI-007`, `SFX-UI-006` per note, `SFX-UI-008` |
| Back behaviour | Closes the popup and returns to `SCR-STUDIO-01` |
| Edge cases | Commission already complete-solvable (all discovered): shows the placement note; rapid "Another note" taps debounced; hint text may be two lines at 150% |
| Accessibility | Each note card announces its tier ("Aura reading", "Ingredient nudge", "Answer"); keyboard Enter advances; scrollable list at 150% text |
| Analytics | `ANL-017` `hint_opened` {commission_id, soft_responses, discovery_count}; `ANL-018` `hint_tier_shown` {tier, line_index} |

#### SCR-PRESENT-01 — Present Outfit (fashion show)

| Field | Content |
|---|---|
| Screen ID | `SCR-PRESENT-01` |
| Purpose | The payoff: the outfit appears on the dress form, the customer reacts, colour blooms, stamp |
| Requirement IDs | `REQ-004`, `REQ-011` |
| Preconditions | Present Outfit pressed with three valid sockets (rules already committed) |
| Layout | Full-screen overlay: chapter backdrop; centre `AST-UI-059-*` reveal frame with outfit art `AST-OUTFIT-*`; customer portrait `AST-CHAR-*` beside it (joy expression); aura ribbons `AST-UI-029-*` drifting; top ribbon `AST-UI-056-*` "Presenting {outfit}"; bottom-right Skip control `AST-UI-046`; after the reveal, the ribbon stamp `AST-UI-020-*` presses onto the frame |
| Elements | `AST-UI-059`, `AST-OUTFIT-*`, `AST-CHAR-*` (joy), `AST-UI-056`, `AST-UI-020`, `AST-UI-046`, `AST-VFX-007/008/009/012/018` |
| States | standard reveal (3.2 s); story finale reveal (4.5 s, `ANM-END-003`, with banner and colour flood); skipped |
| Actions | Tap/Space/Enter → skip to end (after 600 ms); end → `SCR-RESULT-01` |
| Animations in/out | `ANM-END-001` / `ANM-END-003`, `ANM-END-002` colour bloom, `ANM-CHAR-003`, `ANM-CHAR-007`, `ANM-FX-007/008/009` |
| Sounds | `SFX-GP-017`, 250 ms quiet dip, `SFX-GP-018` fanfare, `SFX-GP-019`; `MUS-011` (standard) / `MUS-012` (story) |
| Back behaviour | Equals Skip (never cancels the committed win) |
| Edge cases | Backgrounding during the sequence resumes at the end; no input lock beyond the sequence; reduced motion shows static art + caption |
| Accessibility | Full caption text of the reveal ("{outfit} revealed for {customer}"); skip control 48 dp; reduced motion: static outfit card, banner, stamp; no flashing |
| Analytics | `ANL-021` `present_outfit` {commission_id, outfit_item, seconds_in_commission, soft_responses, hints_used} |

#### SCR-RESULT-01 — Commission Complete

| Field | Content |
|---|---|
| Screen ID | `SCR-RESULT-01` |
| Purpose | Afterglow: outfit card, Sparks count-up, badges, discoveries, story outro, next step |
| Requirement IDs | `REQ-004`, `REQ-006`, `REQ-012`, `REQ-015` |
| Preconditions | Presentation end or skip |
| Layout | `AST-UI-043` page plate; left: outfit card `AST-UI-039-unlocked` with `AST-OUTFIT-*` art and ribbon stamp `AST-UI-020-*`; centre: Spark ledger plate `AST-UI-060` counting `+base`, discovery rows `+4 × n`, Clean Weave `+10`, Unaided `+10` with badges `AST-UI-010-*`; customer portrait with joy/touched expression and thank-you line; right: discoveries this commission (item cards `AST-UI-028-new`); bottom: primary "Continue to map" `AST-UI-001-default`, secondary "Restore a room" (if affordable, `AST-UI-002`), secondary "Replay story" |
| Elements | `AST-UI-043`, `AST-UI-039`, `AST-OUTFIT-*`, `AST-UI-020`, `AST-UI-060`, `AST-UI-010-*`, `AST-UI-028-new`, `AST-UI-011`, `AST-UI-001`, `AST-UI-002`, `AST-CHAR-*` |
| States | counting up; settled; restore CTA shown/hidden; replay (completed commission opened from the map shows the stored card with no counting) |
| Actions | Continue → `SCR-MAP-01` (fires `ANL-011` once at the first time the result settles); Restore → `SCR-RESTORE-01`; Replay story → `SCR-STORY-01` |
| Animations in/out | Stamp `ANM-UI-019`, count-up `ANM-UI-012`, badges `ANM-UI-017`, portrait `ANM-CHAR-007/008`; in `ANM-UI-001` |
| Sounds | `MUS-013` sting; `SFX-UI-013` ticks; `SFX-UI-015`; `SFX-UI-012` badges; character motif `SFX-CHAR-*` |
| Back behaviour | Same as Continue (to map) — never re-triggers rewards |
| Edge cases | Tap skips count-up to final numbers; re-opening a completed commission never pays again; app killed on this screen re-shows it from the saved pending-result state |
| Accessibility | Numbers also shown in text form; badges named ("Clean Weave badge"); focus starts on "Continue to map"; no flashing; reduced motion shows final numbers immediately |
| Analytics | `ANL-011` `commission_complete` {commission_id, sparks_base, sparks_discovery, sparks_clean, sparks_unaided, sparks_total, soft_responses, hints_used, duration_s}; `ANL-022` `sparks_earned` |

#### SCR-SWATCH-01 — Swatch Book

| Field | Content |
|---|---|
| Screen ID | `SCR-SWATCH-01` |
| Purpose | Collection of 143 items and 69 recipe cards; drag discovered items into the studio |
| Requirement IDs | `REQ-006`, `REQ-034` |
| Preconditions | Any time from studio (mid-commission allowed), map, menu or result |
| Layout | `AST-UI-040` open-book spread; left page: tab strip `AST-UI-007-*` (Cloths, Trims, Keepsakes, Garments, Accessories, Outfits, Recipes) + count `{found}/{total}` + grid of item cards `AST-UI-028-default/new/locked`; right page: detail panel of the selected item (large icon `AST-ITEM-*`, aura chips `AST-UI-008-*`, flavour line, "where it was first made" line) and recipe card `AST-UI-041-known/unknown` when applicable |
| Elements | `AST-UI-040`, `AST-UI-007-*`, `AST-UI-028-*`, `AST-ITEM-*`, `AST-UI-008-*`, `AST-UI-029-*`, `AST-UI-041-*`, `AST-UI-014`, `AST-UI-003` close |
| States | undiscovered (silhouette card locked); discovered (icon, name); new (star ribbon until viewed); selected; recipe known/unknown |
| Actions | Tab switch; select card → detail; drag a discovered card to the studio bench when opened mid-commission (returns to studio on drop); back/close → previous screen |
| Animations in/out | Page flip-in `ANM-GP-022`, tab underline `ANM-UI-011`, card lift `ANM-UI-015` |
| Sounds | `SFX-GP-022`, `SFX-UI-006`, `SFX-UI-002` |
| Back behaviour | Closes and returns to the previous screen with bench state intact |
| Edge cases | 143 entries across 7 tabs; grid scrolls; undiscovered entries show kind + "not yet found" but never the name (except the commission's current blueprint targets are not revealed either); rapid tab taps debounced |
| Accessibility | Tabs are proper tab roles; grid cards announce "Aviator Twill, cloth, Sky and Ember, discovered"; locked cards announce "Undiscovered cloth"; colour-blind patterns on aura ribbons; 150% text detail panel scrolls |
| Analytics | `ANL-027` `swatch_opened` {tab, discovered_total} |

#### SCR-GALLERY-01 — Outfit Gallery

| Field | Content |
|---|---|
| Screen ID | `SCR-GALLERY-01` |
| Purpose | 24 outfit cards by chapter; replay the presentation of any completed outfit |
| Requirement IDs | `REQ-034`, `REQ-015` |
| Preconditions | Menu, map or result |
| Layout | `AST-UI-040` book spread; left: 4 chapter sections with 6 cards each `AST-UI-039-locked/unlocked`; right: selected outfit detail (large `AST-OUTFIT-*`, garment/accessory/keepsake icons, customer name, flavour line, "Replay show" button, stamp `AST-UI-020-*`) |
| Elements | `AST-UI-040`, `AST-UI-039-*`, `AST-OUTFIT-*`, `AST-ITEM-*`, `AST-UI-020-*`, `AST-UI-001`, `AST-UI-009-*` |
| States | locked (silhouette with needle-and-spool mark), unlocked, selected |
| Actions | Select card; Replay show → `SCR-PRESENT-01` in replay mode (no rewards); back → previous |
| Animations in/out | Card lift `ANM-UI-015`; page open `ANM-UI-002` |
| Sounds | `SFX-GP-022`, `SFX-UI-001` |
| Back behaviour | Returns to previous screen |
| Edge cases | Locked card selected shows hint text "Complete {commission title} to add this outfit"; 24 cards fit in 4 rows with scroll at 150% |
| Accessibility | Cards announce chapter, outfit name, customer and state; keyboard grid navigation with arrows |
| Analytics | `ANL-028` `gallery_opened` {outfits_found} |

#### SCR-RESTORE-01 — Studio Restoration

| Field | Content |
|---|---|
| Screen ID | `SCR-RESTORE-01` |
| Purpose | Show the 7 rooms in order, their cost, unlock list and world change; spend Sparks to restore |
| Requirement IDs | `REQ-011`, `REQ-012`, `REQ-013` |
| Preconditions | Map restoration node or result CTA |
| Layout | `AST-UI-023` modal sheet; Spark chip `AST-UI-011` top-right; 7 room cards `AST-UI-037-locked/affordable/restored` in a fixed-order horizontal list; selected card shows the vignette `AST-BG-022..028`, the unlock list (item icons `AST-ITEM-*`) and the effect text; primary button "Restore - {cost} Sparks" `AST-UI-001-*` (enabled when affordable), secondary "Back" |
| Elements | `AST-UI-023`, `AST-UI-037-*`, `AST-BG-022..028`, `AST-ITEM-*`, `AST-UI-011`, `AST-UI-001-*`, `AST-UI-002-*`, `AST-UI-019` |
| States | locked ("finish {commission title} first"), affordable, restored; restoring (during reveal) |
| Actions | Select card; Restore → spend Sparks → `ANM-END-004` reveal → state restored → back to `SCR-MAP-01`; after RST-07 a "Décor" button opens `SCR-DECOR-01` |
| Animations in/out | `ANM-UI-002`, `ANM-END-004` reveal, `ANM-UI-019` lock open |
| Sounds | `SFX-UI-014` spend, `SFX-UI-015`, `SFX-UI-016`; `SFX-UI-011` if not affordable |
| Back behaviour | Returns to previous screen |
| Edge cases | Double tap Restore debounced 300 ms and idempotent; cannot restore without Sparks (button disabled + wiggle); order enforced by data |
| Accessibility | Each card states cost and unlock list in text; focus stays on the restored card; reduced motion skips the light sweep to a static restored vignette |
| Analytics | `ANL-023` `sparks_spent`; `ANL-024` `restoration_complete` {restoration_id, cost, balance_after} |

#### SCR-DECOR-01 — Studio Décor

| Field | Content |
|---|---|
| Screen ID | `SCR-DECOR-01` |
| Purpose | Post-game cosmetic sink: 12 studio décor pieces bought with surplus Sparks |
| Requirement IDs | `REQ-014` |
| Preconditions | RST-07 restored |
| Layout | `AST-UI-023` sheet; 12 décor tiles in a 4x3 grid with name and cost chip; selected tile previews placement in a studio vignette; primary "Place - {cost}" `AST-UI-001`, secondary "Back" |
| Elements | `AST-UI-023`, `AST-UI-028-default`, `AST-UI-011`, `AST-UI-001`, `AST-UI-002`, `AST-UI-009-*` |
| States | affordable; owned; selected |
| Actions | Buy → deduct Sparks, mark owned, place in studio backdrop; back → previous |
| Animations in/out | `ANM-UI-002`; placement fade 240 ms |
| Sounds | `SFX-UI-014`, `SFX-UI-015` |
| Back behaviour | Returns to `SCR-RESTORE-01` or map |
| Edge cases | Buying with exactly the cost leaves 0 Sparks (allowed); owned items cannot be bought twice; nothing in décor affects gameplay or unlocks |
| Accessibility | Tiles announce name, cost, owned state; focus grid navigation |
| Analytics | `ANL-025` `decor_purchased` {decor_id, cost, balance_after} |

#### SCR-PAUSE-01 — Pause

| Field | Content |
|---|---|
| Screen ID | `SCR-PAUSE-01` |
| Purpose | Pause safely in the studio; resume, settings, story replay, leave |
| Requirement IDs | `REQ-008`, `REQ-017` |
| Preconditions | Pause button or Android back in `SCR-STUDIO-01`/`SCR-FREEWEAVE-01` |
| Layout | `AST-UI-050` overlay plate at 30% dim; `AST-UI-022` card with title "Paused"; stacked buttons: primary "Resume" `AST-UI-001`, secondary "Settings", "Story Replay", "Leave to map" (`AST-UI-002`) |
| Elements | `AST-UI-050`, `AST-UI-022`, `AST-UI-001`, `AST-UI-002` |
| States | default; from Free Weave ("Leave sandbox") |
| Actions | Resume → back to studio; Settings → `SCR-SETTINGS-01`; Story Replay → `SCR-STORYREPLAY-01`; Leave → save and `SCR-MAP-01` |
| Animations in/out | `ANM-UI-002` open, `ANM-UI-003` close; ambient animations pause while open |
| Sounds | `SFX-UI-007`, `SFX-UI-008`; music ducks −12 dB |
| Back behaviour | Equals Resume |
| Edge cases | No confirmation needed to leave (nothing is lost); rapid taps debounced |
| Accessibility | Focus starts on Resume; keyboard Esc resumes |
| Analytics | `ANL-012` `commission_leave` if Leave is chosen |

#### SCR-SETTINGS-01 — Settings

| Field | Content |
|---|---|
| Screen ID | `SCR-SETTINGS-01` |
| Purpose | Audio, accessibility, consent, tutorial replay, reset progress, version |
| Requirement IDs | `REQ-020`, `REQ-022`, `REQ-023`, `REQ-026` |
| Preconditions | Menu or Pause |
| Layout | `AST-UI-023` sheet with grouped rows `AST-UI-051-default`: **Audio** — Music slider `AST-UI-006`, SFX slider, Haptics toggle `AST-UI-005`; **Accessibility** — Reduced motion toggle, High contrast toggle, Colour-blind palette toggle (adds patterns/letters), Text size toggle (100% / 150%), Captions toggle; **Privacy** — "Privacy choices" button → `SCR-CONSENT-01`; **Tutorial** — "Replay tutorial" button; **Data** — "Reset progress" (danger style, confirmation `AST-UI-015-warning`); version label |
| Elements | `AST-UI-023`, `AST-UI-051-*`, `AST-UI-005-off/on/focused`, `AST-UI-006-*`, `AST-UI-001`, `AST-UI-002`, `AST-UI-015-warning` |
| States | each toggle on/off/focused; sliders 0-100% |
| Actions | Any change applies immediately and saves; Privacy choices → `SCR-CONSENT-01`; Replay tutorial → sets a flag so CMS-01-01 replays its tutorial; Reset progress → confirmation → wipes save after second confirm; back → previous |
| Animations in/out | `ANM-UI-010` toggle, `ANM-UI-002`/`ANM-UI-003` |
| Sounds | `SFX-UI-004`/`SFX-UI-005`, `SFX-UI-018`, `SFX-UI-002` |
| Back behaviour | Returns to menu or pause |
| Edge cases | Changing text size reflows immediately without losing focus; reset progress requires two deliberate taps; settings saved even if a reset fails |
| Accessibility | Every row is a labelled control with role and state; focus order top-to-bottom; all options reachable by keyboard; haptics, reduced motion and sound toggles are independent |
| Analytics | `ANL-031` `setting_changed` {setting, value} |

#### SCR-CREDITS-01 — Credits

| Field | Content |
|---|---|
| Screen ID | `SCR-CREDITS-01` |
| Purpose | Credits, licences (fonts, tools), version |
| Requirement IDs | `REQ-030` |
| Preconditions | Menu |
| Layout | `AST-UI-023` sheet; scrolling text sections: studio credit, team, fonts (Fraunces, Atkinson Hyperlegible — SIL OFL 1.1), software licences, "made with care for everyone who ever kept a coat because of what it remembered" |
| Elements | `AST-UI-023`, `AST-UI-014` scroll, `AST-UI-002` back |
| States | default |
| Actions | Scroll; back → menu |
| Animations in/out | `ANM-UI-002`/`ANM-UI-003` |
| Sounds | `SFX-UI-002` |
| Back behaviour | Returns to menu |
| Edge cases | Long credits scroll with PageUp/PageDown |
| Accessibility | Text selectable by screen reader; scroll focusable |
| Analytics | None |

#### SCR-ERROR-01 — Error / storage popup

| Field | Content |
|---|---|
| Screen ID | `SCR-ERROR-01` |
| Purpose | Friendly, blaming-nobody error for save or content problems with Retry and Continue |
| Requirement IDs | `REQ-024`, `REQ-035` |
| Preconditions | Save write/read failure, content validation error, unexpected exception |
| Layout | `AST-UI-022` popup with `AST-UI-058` spool illustration; title "A thread slipped"; plain message by code (no raw error text); primary "Try again" `AST-UI-001`, secondary "Continue without saving" `AST-UI-002` (only for save write failures) |
| Elements | `AST-UI-022`, `AST-UI-058`, `AST-UI-001`, `AST-UI-002` |
| States | save-write error; save-read error (offers "Start fresh" after backup also failed); content error (only Try again / Close app hint) |
| Actions | Try again → retry the failed operation; Continue without saving → session continues in memory; both log `ANL-033` |
| Animations in/out | `ANM-UI-002`/`ANM-UI-003`; no shake, no alarm sound |
| Sounds | `SFX-UI-011` soft knock only |
| Back behaviour | Same as Try again (never discards data) |
| Edge cases | Repeated failure shows the same calm message after 2 attempts with the support hint; no user data in the message |
| Accessibility | Plain language, short sentences; focus on Try again; screen-reader announcement of the message |
| Analytics | `ANL-033` `error_logged` {area, code, recoverable} — sanitized, no PII |

### 3. System UI rules

- **Main menu:** at most 4 primary actions; Continue/Play is the largest button; a visible next-reward line and calm progress counts (Swatch, Gallery); Settings, sound and language are reachable in one place; primary actions sit in the lower-left for comfortable reach.
- **Back/navigation:** back closes the top popup first, then returns to the parent screen; in gameplay back opens Pause and never loses progress.
- **Rapid taps:** navigation, reward claims and purchases (restoration/décor) are debounced ≥300 ms after activation and idempotent.
- **Lifecycle:** pause safely on focus loss, calls and backgrounding; audio ducks/mutes (150 ms) and restores (300 ms); no timers exist, so nothing is lost while unfocused; save on every action and on pause/background.
- **Popup rules:** consent = equal-prominence cards, reject as easy as accept, re-open from Settings; no parent gate needed (no purchases, no external links, no data sharing beyond opt-in analytics); offline/error = friendly plain language, Retry and Continue offline where possible, never raw codes; toasts never block input and are announced to screen readers.

### 4. Visual identity and 2.5D look

- **Art style:** warm, tactile, storybook, handcrafted, luminous. Shape language: rounded cards, medallions, capsules, scallops. Lighting: fixed top-left 45° key light. Outline: 4 px #22303F rounded joins. Soft drop shadow 4 px right / 6 px down, blur 8 px, 35% #1F2430. Gradients: gentle 2-3 stop. Textures: paper grain, cloth weave, brass speculars, velvet nap.
- **Mandatory 2.5D look** (full specification in `art-assets.md` §2): every button, panel, card, popup and icon carries a bevel/extrusion (6-14 px at 1080p), 2-4 visual depth layers, a top-left highlight, a bottom-right shaded edge and a soft drop shadow. **No flat unshaded final rectangles.** UI elevation tokens: E0 world (no shadow), E1 cards/shelves (6 px bevel, 3/4/6 px shadow 30%), E2 panels/popups (10 px bevel, 6/8/12 px shadow 35%), E3 modals/toasts (14 px bevel, 10/14/20 px shadow 40%).
- **World visual progression:** each chapter swaps 4 parallax layers (`AST-BG-001..016`); restorations add room vignettes (`AST-BG-022..028`); map district plates move from muted to full colour (`ANM-MAP-004`).

### 5. Colour tokens

| Token | Hex | Use | Contrast (measured by `tools/check_contrast.py`) |
|---|---|---|---|
| `bg-deep` | #1B2436 | modal dim backdrop base | cream 11.10:1 on `bg-navy` |
| `bg-navy` | #26324A | header strip, dark panels, secondary button base | cream #F6EEDC 11.10:1; cream-soft #C3CDDF 8.01:1 |
| `surface-paper` | #F6EEDC | cards, notes, panels, page plates | ink #2A2418 13.33:1; ink-soft #5B5244 6.65:1 |
| `surface-paper-2` | #EADFC6 | alternate / locked card tone | ink #2A2418 > 12:1 |
| `surface-wood` | #8A5A36 | shelves, frames | cream 5.0:1 (large text only) |
| `surface-wood-dark` | #5E3B24 | shelf lip, dark wood, secondary text on wood | cream #F6EEDC 8.55:1 |
| `primary` / `primary-hi` / `primary-lo` | #C99A3B / #F0C96A / #8C6624 | primary buttons (brass), highlights, pressed lip | ink #2A2418 on #C99A3B 5.99:1; on #F0C96A 9.73:1 |
| `secondary` | #2F3E5C | secondary button base | cream 9.26:1 |
| `accent` | #C24A82 | ribbons, underlines, decorations (not text) | decorative only |
| `accent-deep` | #A63D72 | accent surfaces that carry text, accent text on paper | white 5.95:1; on paper 5.15:1 |
| `teal-deep` | #146C68 | info surfaces with text, teal text on paper | white 6.22:1; on paper 5.39:1 |
| `success-deep` | #237046 | success text/surfaces | white 6.04:1; on paper 5.23:1 |
| `warning` | #C98A1B | warning surfaces | ink #2A2418 5.23:1 |
| `error` | #B23A3A | error surfaces | white 5.90:1 |
| `disabled` | #9AA3B2 on navy, #6E7684 on paper | disabled text/icons | 5.04:1 / 3.96:1 (large/UI) |
| `focus-ring` | #FFE9A8 + 2 px #22303F contour | focus indicator | ring vs navy 10.67:1; contour vs paper 11.64:1 |
| `selected` | #FFE9A8 fill + rose underline | selected tab/card | shape + underline, not colour only |
| `pressed` | bevel travel + #8C6624 lip | pressed buttons | motion + shadow change |
| `spark` | #E8A81E | Spark coin, gain glow | icon + shape backup |

**Aura tokens (colour + icon + pattern + ink):** SKY #3D8FD1 (ink #1D1A06, 5.03:1) · EMBER #B5461A (white, 5.45:1) · BLOOM #C24A82 (white, 4.57:1) · TIDE #177D79 (white, 4.95:1) · MELODY #5E4DB8 (white, 6.50:1) · CROWN #96660F (white, 4.99:1) · SPARK #F2C230 (ink #2A2208, 9.42:1) · GREY #8A9099 (ink #1D1A06, 5.43:1). Each aura also carries its icon (cloud-wing, flame, blossom, wave, note, crown, gear-star, blank swatch) and its pattern (feather strokes, zigzag, polka petals, wave bands, stave lines, diamond lattice, gear dots, flat weave). Aura chips always sit on a cream card with the 4 px #22303F contour (11.64:1 on paper), so chip edges never depend on fill contrast; SPARK on paper (1.45:1 fill) is always bordered by that contour.

**Colour-blind-safe palette variant** (Settings toggle "Colour-blind patterns"): increases pattern contrast on aura ribbons, adds a letter glyph (S, E, B, T, M, C, K, G) inside every aura chip, switches validity feedback to stitched check / cross-stitch shapes, and swaps the red/green success-error hues for blue/orange pairs (#146C68 teal and #B5461A ember) already used for icons.

**Reward-hit colours** are owned by `reward-map.md` §1 and are used only on the pedestal, outfit and bloom wave, never as resting UI.

### 6. Typography

| Role | Family | Licence | Weights | Fallback | Sizes at 1080p (px) | Line height |
|---|---|---|---|---|---|---|
| Display (titles, chapter banners, logo wordmark) | Fraunces | SIL OFL 1.1 (Google Fonts, `AST-FONT-001`) | SemiBold, Bold | Georgia, "Times New Roman", serif | Title 64, Chapter 48, Heading 36 | 110% |
| Body (UI, dialogue, captions, buttons) | Atkinson Hyperlegible | SIL OFL 1.1 (Braille Institute via Google Fonts, `AST-FONT-002`) | Regular, Bold | Verdana, sans-serif | Body 28, Button 28, Caption 22, Label 24 | 135% |
| Numbers (Spark count-up, counters) | Atkinson Hyperlegible tabular figures | same | Bold | Verdana | Number 40, Counter 24 | 120% |

- Minimum body text 22 px at 1080p; **text size setting 100% / 150%** scales body and buttons to 33-42 px without clipping or losing actions (layout test matrix §7).
- Outlines/shadows: text on images carries a 2 px #1B2436 soft shadow; text on paper has no outline.
- Numbers: tabular figures; thousands separator by locale; no currency symbol on Sparks (it is an in-world token).
- Text expansion: body and button strings allow +40% (German-like test strings) without overflow (`strings` pseudo-localization test).
- All strings are localization keys (`strings/...`); **no text is baked into any image**; the logo wordmark is rendered by the display font over `AST-BRAND-001`.
- Glyph coverage: Latin-1 + Latin Extended-A for English launch; the font choices cover later Latin-script languages without a font change.

### 7. Layout and resolution

- **Reference:** 1920x1080 landscape; Canvas scaler "Scale With Screen Size", match 0.5, reference 1920x1080; safe-area root respects notches, rounded corners and system bars (insets up to 48 px left/right, 32 px top, 24 px bottom on phones).
- **Aspect range:** 16:9 to 21:9 (mobile landscape), 16:10 and 4:3 desktop windows; content anchors to the safe area; backgrounds extend with 10% overscan.
- **Spacing scale:** 8 px base; tokens 8, 16, 24, 32, 48, 64, 96; corner radius 24 px cards, 48 px capsules, 72 px panels.
- **Touch targets:** ≥ 48x48 dp (cards 1.15× hit box); ≥ 16 px between adjacent targets. Focus order defined per screen (§2).
- **Layout test matrix (5+):** 1920x1080 (16:9), 2400x1080 (20:9 phone landscape), 2532x1170 (19.5:9 notched phone), 2048x1536 (4:3 tablet), 1280x800 (16:10 desktop window), plus 1280x720 minimum and 2560x1080 (21:9) clamped extreme; tested at 100% and 150% text.

### 8. Components

| Component | Asset IDs | Size (px) | States | Depth / elevation | Animation IDs | Sound IDs |
|---|---|---|---|---|---|---|
| Primary button | `AST-UI-001-*` | 512x160 | default, pressed, focused, disabled, hover | E1, 10 px bevel | `ANM-UI-004`, `ANM-UI-005`, `ANM-UI-006`, `ANM-UI-007`, `ANM-UI-008` | `SFX-UI-001` |
| Secondary button | `AST-UI-002-*` | 512x144 | default, pressed, focused, disabled, hover | E1, 8 px bevel | same | `SFX-UI-002` |
| Icon button | `AST-UI-003-*` + `AST-UI-004` | 192x192 | default, pressed, focused | E1, 6 px bevel | same | `SFX-UI-003` |
| Hero Present button | `AST-UI-033-*` | 640x200 | default, pressed, focused, disabled, ready | E2, 12 px bevel | `ANM-UI-004`, `ANM-GP-017` | `SFX-GP-017` |
| Toggle | `AST-UI-005-*` | 256x128 | off, on, focused | E1 | `ANM-UI-010` | `SFX-UI-004`, `SFX-UI-005` |
| Slider | `AST-UI-006-*` | 512x96 | default, pressed, focused | E1 | `AST-UI-006-pressed` tween | `SFX-UI-018` |
| Tab | `AST-UI-007-*` | 384x120 | default, selected, pressed, focused | E1 | `ANM-UI-011` | `SFX-UI-006` |
| Aura chip / ribbon | `AST-UI-008-*`, `AST-UI-029-*` | 256x96 / 256x40 | 8 aura variants | E0 | `ANM-GP-019` | N/A |
| Progress bar | `AST-UI-009-*` | 512x64 | empty, partial, complete | E1 | `ANM-UI-013` | N/A |
| Badge | `AST-UI-010-*` | 192x192 | clean-weave, unaided, new-discovery | E1 | `ANM-UI-017` | `SFX-UI-012` |
| Spark chip | `AST-UI-011-*` | 320x96 | default, gain | E1 | `ANM-UI-020`, `ANM-UI-012` | `SFX-UI-013` |
| Toast / tooltip | `AST-UI-012-*`, `AST-UI-013-*` | 768x128 / 512x256 | default, success, info | E3 | `ANM-UI-014`, `ANM-UI-018` | `SFX-UI-020` |
| Scroll view | `AST-UI-014-*` | 256 px thumb | track, thumb | E1 | native | N/A |
| Dialog / panels | `AST-UI-015-*`, `AST-UI-021-*`, `AST-UI-022-*`, `AST-UI-023-*` | 900x600 / 1280x900 / 900x700 / 1600x1000 | default, warning; paper | E2-E3 | `ANM-UI-002`, `ANM-UI-003` | `SFX-UI-007`, `SFX-UI-008` |
| List row | `AST-UI-016-*` | 1024x112 | default, selected, locked | E1 | `ANM-UI-015` | `SFX-UI-002` |
| Focus ring | `AST-UI-018-default` | 256x256 | default | E3 | `ANM-UI-006` | N/A |
| Lock overlay | `AST-UI-019-*` | 256x256 | closed, open | E1 | `ANM-UI-016` | `SFX-UI-016` |
| Ribbon stamp | `AST-UI-020-*` | 384x384 | standard, finale | E1 | `ANM-UI-019` | `SFX-UI-015` |
| Memory Brief / clue ribbon | `AST-UI-024-*`, `AST-UI-025-*` | 640x860 / 640x96 | standard, story; default, highlight | E1 | `ANM-CHAR-006` | `SFX-CHAR-029` |
| Blueprint board and sockets | `AST-UI-027`, `AST-UI-026-*` | 720x420 / 280x280 | garment, accessory, keepsake, filled, invalid | E1 | `ANM-UI-015` | `SFX-GP-014`/`015` |
| Item card frame | `AST-UI-028-*` | 256x320 | default, selected, dragging, new, locked | E1 | `ANM-GP-001..004`, `ANM-UI-015` | `SFX-GP-001..003` |
| Loom pin / result pedestal | `AST-UI-030-*`, `AST-UI-031-*` | 300x300 / 420x420 | empty, hover, filled / empty, charging, revealed | E1 / E2 | `ANM-GP-005`, `ANM-GP-006`, `ANM-GP-007` | `SFX-GP-004`, `005`, `006`, `009` |
| Mannequin socket ring | `AST-UI-032-*` | 220x220 | empty, valid, invalid, filled | E1 | `ANM-GP-014`, `ANM-GP-015` | `SFX-GP-014`, `015` |
| Map node / path / plate | `AST-UI-034-*`, `AST-UI-035-*`, `AST-UI-036-*` | 224 / 256x96 / 520x140 | locked, available, completed, story / dormant, lit / 4 districts | E1 | `ANM-MAP-001..006` | `SFX-UI-016` |
| Restoration card / chapter banner | `AST-UI-037-*`, `AST-UI-038-*` | 560x420 / 1280x260 | locked, affordable, restored / 4 chapters | E1 | `ANM-END-004`, `ANM-MAP-007` | `SFX-UI-015` |
| Outfit card / Swatch page / recipe card | `AST-UI-039-*`, `AST-UI-040-*`, `AST-UI-041-*` | 480x640 / 1400x900 / 480x200 | locked, unlocked / spread / unknown, known | E1 | `ANM-UI-015`, `ANM-GP-022` | `SFX-GP-022` |
| Hint card / Memory Page / nameplate | `AST-UI-042-*`, `AST-UI-043`, `AST-UI-044-*` | 520x260 / 1600x900 / 420x84 | aura, nudge, answer / default / default, memory | E1 | `ANM-UI-002` | `SFX-UI-007` |
| Portrait frame / skip / tutorial pointer | `AST-UI-045-*`, `AST-UI-046-*`, `AST-UI-054-*`, `AST-UI-055-*` | 320 / 320x96 / 256 / 512 | default, speaking, happy / default, pressed / tap, drag / pulse, bounce | E1 | `ANM-CHAR-006..009`, `ANM-TUT-001..004` | `SFX-CHAR-029` |
| Studio header / tray / Weave Law / banners | `AST-UI-047`, `AST-UI-048-*`, `AST-UI-049`, `AST-UI-056-*`, `AST-UI-057-*` | 1920x132 / 1920x300 / 560x420 / 900x180 / 900x140 | default, rare / standard, finale / default | E1 | `ANM-GP-012`, `ANM-GP-020` | `SFX-GP-009`, `021` |
| Pause, settings rows, consent cards, error, count-up, reveal frame | `AST-UI-050`, `AST-UI-051-*`, `AST-UI-052-*`, `AST-UI-053`, `AST-UI-058`, `AST-UI-060`, `AST-UI-059-*` | as specified in `data/asset-register.csv` | as specified | E1-E3 | `ANM-UI-002`, `ANM-UI-012`, `ANM-END-001` | `SFX-UI-007`, `013` |

Every interactive component has the full state set (default, pressed, focused, disabled, hover where desktop); press feedback starts within 100 ms (`ANM-UI-004`, 70 ms travel).

### 9. Icon and asset inventory

- The complete inventory is `data/asset-register.csv` (281 base visual assets, each with contract fields) and `art-assets.md` §4; per-output prompts are in `asset-engine.md` (392 visual outputs, 7 animation sheets, 125 SFX variants, 19 music outputs). Categories: UI 60 base / 153 outputs, brand 4, backgrounds + map 32, characters 24 base / 38 outputs, VFX sheets 18, item icons 119 (`AST-ITEM-001..119` ↔ `ITM-001..119`), outfit presentation art 24 (`AST-OUTFIT-001..024` ↔ `CMS-01-01..CMS-04-06`), store art 4.
- **Naming:** `ui_`, `brand_`, `bg_`, `map_`, `char_`, `item_`, `outfit_`, `vfx_`, `store_` + asset ID slug + state suffix.
- **Atlas plan:** UI atlases by screen family (max 2048x2048, 4 px padding, no mipmaps); item icons in two 2048x2048 atlases (256 px cells); portraits in one 2048x2048 atlas; backgrounds, VFX sheets and outfit art individual sprites via Addressables per chapter.
- **Compression / resolution:** ASTC 6x6 (UI/items) and 8x8 (backgrounds) on mobile, BC7 on desktop; max texture 2048x2048; sRGB; no build size critical for desktop; mobile initial download target ≤ 350 MB (`ASM`, verify store limits via POL).
- **Placeholders:** prototype builds may use `TEMP-ASSET` cards; none remain in the final pack (asset-engine coverage PASS).

### 10. Unity scene and prefab plan

- **Scenes:** `Boot` (SCR-BOOT-01, SCR-CONSENT-01) → `MainMenu` (SCR-MENU-01, SCR-SETTINGS-01, SCR-CREDITS-01, SCR-STORYREPLAY-01, SCR-SWATCH-01, SCR-GALLERY-01, SCR-RESTORE-01, SCR-DECOR-01 overlays, SCR-ERROR-01) → `Map` (SCR-MAP-01, SCR-STORY-01, SCR-BRIEF-01 overlays) → `Studio` (SCR-STUDIO-01, SCR-FREEWEAVE-01, SCR-HINT-01, SCR-PAUSE-01, SCR-PRESENT-01, SCR-RESULT-01 overlays). Additive load of `Map`/`Studio` with a single `Persistent` scene (services, UI root, audio). Load thresholds: show spinner if a load exceeds 200 ms.
- **Prefab list (owner: Unity developer):** `P_Button_Primary`, `P_Button_Secondary`, `P_Button_Icon`, `P_Button_Hero`, `P_Toggle`, `P_Slider`, `P_Tab`, `P_AuraChip`, `P_ItemCard`, `P_PinPedestal`, `P_ResultPedestal`, `P_SocketRing`, `P_BlueprintBoard`, `P_Mannequin`, `P_MemoryBrief`, `P_MapNode`, `P_PathSegment`, `P_RestorationCard`, `P_OutfitCard`, `P_RecipeCard`, `P_HintCard`, `P_StoryBeat`, `P_PortraitFrame`, `P_Toast`, `P_Dialog`, `P_PopupLarge`, `P_PopupMedium`, `P_ModalSheet`, `P_ChapterBanner`, `P_DiscoveryBanner`, `P_RevealFrame`, `P_ErrorPopup`.
- **Canvas structure:** one Screen Space - Camera canvas per scene root (sort order 0 world UI, 10 screens); popup canvas child (order 20); overlay canvas for presentation/transition (order 30); toast canvas (order 40). A `SafeAreaRoot` applies device insets. World-space canvas is not used (pure 2D UI over layered sprites).
- **Layer/sorting hierarchy (studio):** background far (sorting layer BG_Far, parallax 0.15) → BG_Mid (0.40) → BG_Near (0.80) → studio gameplay layer (Gameplay) → FG (1.20) → VFX layer → UI canvas → popups → toasts.
- **Navigation stack:** `GAME-UI-10` keeps a stack of screen IDs; popups push/pop; back pops the top; modal popups block input to lower layers (input blocker raycast target on the dim plate).
- **Folders:** `Assets/Scripts/{Domain,Application,Infrastructure,Presentation,Content,Editor}`, `Assets/Art/{UI,Brand,BG,Map,Char,Item,Outfit,VFX,Store}`, `Assets/Audio/{SFX,Music,Ambience}`, `Assets/Data/{Catalog,Commissions}`, `Assets/Scenes`, `Assets/Prefabs`, `Assets/Resources` (only boot config), `Assets/Addressables/{Ch01..Ch04,SharedUI}`, `Assets/Tests/{EditMode,PlayMode}`, `Assets/ThirdParty` (fonts only). Addressable groups unload when leaving a chapter.

### 11. UI acceptance criteria

- [x] Every screen and popup has an ID, layout, elements, states and edge cases (§2, 20 screens).
- [x] Every interactive element has an asset ID or a defined typography token (§2, §6, §8).
- [x] Every component has every required state and a focus state (§8).
- [x] The 2.5D look is applied consistently with no flat unshaded final rectangles (§4; `art-assets.md` §2).
- [x] Every background/foreground/character/button state has real `ANM` IDs (`animation-audio.md`).
- [x] The reward colour ladder from `reward-map.md` is wired to the pedestal, outfit, bloom wave and result UI.
- [x] All layouts are specified against the resolution test matrix without overlap or clipping (§7 — build verification HOLD).
- [x] Text remains readable at 150% without losing actions (§6, §7).
- [x] No colour-only information and no unsafe flashing (§5, §4).
- [x] All sounds, animations and analytics events use real IDs.
- [x] First-launch overlays comply with `references/ethics.md` and `modules/monetization-and-live-ops.md` (only the consent screen; no ads or purchase prompts exist).
- [x] Back, debounce, focus loss and pause rules are specified and tested in `test-notes.md` (`TC-UI-*`, `TC-PLT-*`).

**Compliance note:** 20 screen specifications, 60 base UI assets expanded to 153 outputs, 6-step depth stack and measured contrast tokens; Unity layout verification remains `HOLD — verification pending` until a build is tested.

## 10. Art direction, 2.5D look and asset register

## Art Direction, 2.5D Look and Asset Register — Fashion Studio Merge: The Threads of Memory

Owner: art lead. Screen layout lives in `screens-and-ui.md`; animation and audio registers live in `animation-audio.md`; the per-asset generation prompts live in `asset-engine.md`; the full machine-readable contract is `data/asset-register.csv`. Generated 2026-12-30 from `tools/spec_assets.py`.

### 1. Art direction

- **Visual pillars:** (1) a stitched storybook diorama you can almost touch; (2) cloth, thread and brass as the hero materials; (3) colour as memory — grey is a blank canvas, never ugly or evil; (4) warm lamplight against cool windows; (5) every outfit reads as a person's story.
- **Five reference adjectives:** warm, tactile, storybook, handcrafted, luminous.
- **Six reference images in words (mood board):**
  1. An attic sewing room at rainy dawn: sloped skylight, dust motes in a brass lamp beam, thread spools in warm rows against a blue-grey window.
  2. A fabric-swatch card tray: rounded paper cards with stitched pockets and a coloured ribbon strip across each top edge.
  3. A brass-and-oak button cabinet: rows of glass jars catching top-left highlights, soft bottom-right shadows, tiny brass label holders.
  4. A dress form mid-turn under a warm spotlight with one garment lifting gently, confetti petals in aura colours in the air.
  5. A grey cobbled plaza with one lit bakery window and a single golden thread running through the grey like a spark of warmth.
  6. A moonlit attic wardrobe opening to reveal a row of softly glowing garments, fireflies drifting up through a round skylight.
- **Shape language:** soft rounded rectangles and capsules (cards, buttons, sockets), circular medallions (map nodes, badges, aura chips), gentle scallops (lace, ribbon ends), pointed threads (needles, feather tips). No sharp aggressive corners anywhere.
- **Material language:** cloth weave (linen, wool, velvet, satin, tulle), stitched thread seams, brass and copper metal, oak wood, cream paper, wax seals, glass buttons. Every material gets its own highlight shape: cloth gets a soft broad sheen, brass gets a crisp specular dot, velvet gets a deep nap gradient, paper gets a faint grain.
- **Lighting:** fixed top-left 45 degree key light; lamps #FFD98A, daylight #EAF4FF, shadow tint #1F2430. Every asset shares the same light direction; nothing is lit from the right or from below.
- **Scale and readability:** characters are stylised with slightly large heads (about 1:4.5 head-to-body in portraits), readable silhouettes, signature accessories (wing pin, goggles, violin case, crown of flowers). Item icons fill about 80% of a 256 px square and stay readable at 64 px. Map nodes are 224 px medallions.
- **Camera relationship:** fixed orthographic side view of the studio stage; the gameplay plane is the 2D studio UI layered over the 2.5D diorama; characters appear as 2.5D portraits and as sprite-animated Mira at the bench.
- **How each chapter looks new:** each chapter swaps the 4 parallax background layers (AST-BG-001..016) and the ambient loops, and each restored room (AST-BG-022..028) overlays the studio backdrop permanently. Districts on the map change from muted to full colour as their six commissions complete.
- **Content to avoid:** no scary, violent or gory imagery; no realistic human faces or photoreal texture; no gambling or slot-machine motifs; no brand logos; no text baked into art; no colour-only signals.
- **Dimension and representation:** 2.5D — 2D sprites and layered 2D backgrounds with a soft 3D look (no runtime 3D meshes). Asset dimension value in the register is `2.5D` with representation `sprite` / `ui` / `vfx`.

### 2. The mandatory 2.5D look system

| Rule | Specification |
|---|---|
| Faux lighting | fixed top-left 45 degree key light on every object: lit top-left highlight edge, shaded bottom-right edge. |
| Bevels and extrusion | Buttons 6-12 px bevel (primary 10 px, secondary 8 px, icon 6 px), cards 4 px, panels 10 px, modals 14 px at 1080p reference. Each has a top highlight colour, a side shadow colour and a bottom lip. |
| Layered depth | Sprites are built from 2-4 layers: back shadow, body, highlight/inner detail, optional rim light. UI cards: 3 layers. Characters: 4 layers. Background layers: per-layer atmospheric depth. |
| Soft drop shadows | soft drop shadow offset 4 px right / 6 px down, blur 8 px, 35% #1F2430; shadows follow the light direction (down-right). No flat harsh outline as the only depth cue. |
| Gradients and gloss | 2-3 stop gentle gradients on every surface; soft specular highlight top-left; inner glow on interactive elements. Flat fills allowed only on tiny icons and particles. |
| Ink and outline | 4 px #22303F rounded-join ink outline with a darker inner contour. |
| Perspective cues | Cards and popups carry a subtle 3/4 top-face tilt (top edge 8-12% taller); pressable elements tilt 3-6 degrees when dragged; map nodes use squash perspective. |
| Texture and material | Subtle paper grain on cards; weave texture on cloth; crisp specular dots on brass; deep nap gradients on velvet. |
| Parallax and atmosphere | Every chapter has far (0.15), mid (0.40), near (0.80) and foreground (1.20) layers — `AST-BG-001..016`. Each layer has an ambient loop `ANM-AMB-001..016`. |
| Pressed / raised feel | Buttons are raised by their bevel height, travel down by exactly that height when pressed, shrink their shadow by 40% and spring back with a 6% overshoot (`ANM-UI-004`, `ANM-UI-005`). |
| UI depth stack | Elevation 0 (world, no shadow) · Elevation 1 cards and shelves (6 px bevel, shadow 3/4/6 px 30%) · Elevation 2 panels and popups (10 px bevel, shadow 6/8/12 px 35%) · Elevation 3 modals and toasts (14 px bevel, shadow 10/14/20 px 40%). |
| Consistency guard | Every visual prompt in `asset-engine.md` repeats the 2.5D tokens (light direction, bevel, layers, gradient, shadow, 4 px #22303F outline, palette). |
| Accessibility guard | Depth effects respect contrast, non-colour-signal, reduced-motion and photosensitivity limits owned by `accessibility-localization.md`; reduced motion swaps motion for static rim/outline and text; no depth effect drops essential contrast below 4.5:1. |

### 3. Asset contract

Every production asset records: asset ID (`AST-<AREA>-<NNN>` plus state/variant suffix per output), name, purpose, dimension (`2.5D`), representation (`ui`, `sprite`, `vfx`, `other`), format, size, pivot, import settings, variants/states, licence, source, acceptance check and the standalone prompt. The machine-readable register is `data/asset-register.csv` with these columns:

`asset_id, name, category, purpose, dimension, representation, format, size, pivot, import_settings, variants, licence, source, generation_prompt, acceptance_check, mesh, rig, lod, collision, materials_or_textures, slicing_or_atlas, sorting_or_occlusion, status`

3D-only fields (`mesh`, `rig`, `lod`, `collision`) are `N/A — 2D asset` because the game is 2.5D (pre-rendered 2D art with soft 3D look). For 2D assets the register records pivot, slicing/atlas, sorting and import settings.

#### Inventory summary

| Category | Base assets | Generated outputs | Notes |
|---|---|---|---|
| UI kit | 60 | 153 | SCR-BOOT-01; SCR-BRIEF-01; SCR-CONSENT-01; SCR-ERROR-01; SCR-FREEWEAVE-01; SCR-GALLERY-01; SCR-HINT-01; SCR-MAP-01; SCR- |
| Brand art | 4 | 4 | ALL screens; SCR-BOOT-01; SCR-MENU-01; store listings |
| Background layers and restoration vignettes | 23 | 23 | SCR-RESTORE-01; SCR-STUDIO-01 |
| Studio map art | 5 | 9 | SCR-MAP-01 |
| Character memory portraits | 24 | 38 | SCR-BRIEF-01 |
| VFX sprite sheets | 18 | 18 | ANM-FX-001; ANM-FX-002; ANM-FX-003; ANM-FX-004; ANM-FX-005; ANM-FX-006; ANM-FX-007; ANM-FX-008; ANM-FX-009; ANM-FX-010;  |
| Item icons | 119 | 119 | SCR-STUDIO-01 |
| Outfit presentation art | 24 | 24 | SCR-PRESENT-01 |
| Store and launch art | 4 | 4 | store listings |
| **Total** | **281** | **392** | plus 7 animation sheets, 125 SFX variants, 19 music outputs |

### 4. Asset register (base assets)

Full contract fields per row are in `data/asset-register.csv`. Summary of the base asset list:

| Asset ID | Name | Category | Size | States / variants | Used in | Acceptance check |
|---|---|---|---|---|---|---|
| `AST-UI-001` | Primary button plate | ui | 512x160 px | default, pressed, focused, disabled, hover | SCR-MENU-01, SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-RESTORE-01, SCR-SETTINGS-01, SCR-PAUSE-01 | bevel reads at 100% zoom; pressed state travels exactly 10 px; focus ring visible on dark and paper backgrounds |
| `AST-UI-002` | Secondary button plate | ui | 512x144 px | default, pressed, focused, disabled, hover | SCR-STUDIO-01, SCR-SWATCH-01, SCR-PAUSE-01, SCR-SETTINGS-01, SCR-MAP-01 | reads clearly next to AST-UI-001; 8 px travel on press; no text baked |
| `AST-UI-003` | Icon button plate | ui | 192x192 px | default, pressed, focused | SCR-STUDIO-01, SCR-MAP-01, SCR-SWATCH-01, SCR-PAUSE-01, SCR-SETTINGS-01 | square 48 dp minimum at 1080p; glyph sits in a separate icon sheet |
| `AST-UI-004` | UI icon glyph sheet | ui | 1536x1024 px (24 cells 256x256) | sheet | all screens | each glyph legible at 48 px; no word-like lettering; consistent stroke weight |
| `AST-UI-005` | Toggle switch | ui | 256x128 px | off, on, focused | SCR-SETTINGS-01, SCR-CONSENT-01 | on/off differ by knob position AND icon, not colour only |
| `AST-UI-006` | Slider | ui | 512x96 px | default, pressed, focused | SCR-SETTINGS-01 | knob 64 px visual / 96 px hit area; track readable in high contrast |
| `AST-UI-007` | Tab button | ui | 384x120 px | default, selected, pressed, focused | SCR-SWATCH-01, SCR-GALLERY-01 | selected state shown by underline shape plus colour |
| `AST-UI-008` | Aura chip | ui | 256x96 px | SKY, EMBER, BLOOM, TIDE, MELODY, CROWN, SPARK, GREY | SCR-STUDIO-01, SCR-SWATCH-01, SCR-BRIEF-01, SCR-HINT-01 | each aura distinct by colour, icon and pattern; white or dark ink meets 4.5:1 |
| `AST-UI-009` | Progress bar | ui | 512x64 px | empty, partial, complete | SCR-MAP-01, SCR-SWATCH-01, SCR-GALLERY-01 | fill state shown by texture not colour only; no flashing |
| `AST-UI-010` | Pattern badge | ui | 192x192 px | clean-weave, unaided, new-discovery | SCR-RESULT-01, SCR-SWATCH-01 | each badge distinct in colour and emblem shape; never shown as a loss |
| `AST-UI-011` | Spark chip | ui | 320x96 px | default, gain | SCR-STUDIO-01, SCR-RESULT-01, SCR-RESTORE-01, SCR-DECOR-01, SCR-MAP-01 | coin emblem distinct from any real-world currency; number rendered by font |
| `AST-UI-012` | Toast plate | ui | 768x128 px | default, success, info | all screens | toast never blocks input; auto-dismiss respects reduced motion |
| `AST-UI-013` | Tooltip bubble | ui | 512x256 px | default | SCR-STUDIO-01, SCR-BRIEF-01, SCR-SWATCH-01 | readable at 150% text scale |
| `AST-UI-014` | Scroll frame and thumb | ui | 256x256 px thumb + 9-slice track | track, thumb | SCR-SWATCH-01, SCR-SETTINGS-01, SCR-GALLERY-01 | thumb is at least 48 dp; focusable |
| `AST-UI-015` | Dialog plate | ui | 900x600 px | default, warning | SCR-PAUSE-01, SCR-SETTINGS-01, SCR-CONSENT-01, SCR-ERROR-01 | title and buttons rendered by fonts; plate has clear 72 px 9-slice border |
| `AST-UI-016` | List row | ui | 1024x112 px | default, selected, locked | SCR-SETTINGS-01, SCR-SWATCH-01, SCR-STORYREPLAY-01 | row height 112 px at 1080p; selected state has a shape cue |
| `AST-UI-017` | Loading spinner | ui | 256x256 px | default | SCR-BOOT-01, SCR-RESTORE-01 | rotation pauses under reduced motion and shows a still spool with text |
| `AST-UI-018` | Focus ring | ui | 256x256 px | default | all screens | visible on paper, navy and aura-coloured backgrounds |
| `AST-UI-019` | Lock overlay | ui | 256x256 px | closed, open | SCR-MAP-01, SCR-SWATCH-01, SCR-GALLERY-01, SCR-RESTORE-01 | padlock reads at 64 px; never the only locked cue (text also present) |
| `AST-UI-020` | Ribbon stamp | ui | 384x384 px | standard, finale | SCR-RESULT-01, SCR-GALLERY-01, SCR-PRESENT-01 | stamp is a shape cue; no text baked |
| `AST-UI-021` | Popup panel (large) | ui | 1280x900 px | default | SCR-SETTINGS-01, SCR-CONSENT-01, SCR-RESTORE-01, SCR-DECOR-01, SCR-STORYREPLAY-01 | 9-slice corners hold at 1280x900 and at 150% text |
| `AST-UI-022` | Popup panel (medium) | ui | 900x700 px | default, paper | SCR-PAUSE-01, SCR-HINT-01, SCR-BRIEF-01, SCR-ERROR-01 | consistent 72 px border across sizes |
| `AST-UI-023` | Modal sheet | ui | 1600x1000 px | default | SCR-SETTINGS-01, SCR-CONSENT-01, SCR-CREDITS-01, SCR-SWATCH-01 | sheet edge never clips at 4:3 or 21:9 |
| `AST-UI-024` | Memory Brief card | ui | 640x860 px | standard, story | SCR-BRIEF-01, SCR-STUDIO-01 | text area leaves 48 px safe margin |
| `AST-UI-025` | Clue ribbon | ui | 640x96 px | default, highlight | SCR-BRIEF-01, SCR-STUDIO-01, SCR-HINT-01 | text expansion of 40% still fits two lines |
| `AST-UI-026` | Blueprint socket frame | ui | 280x280 px | garment, accessory, keepsake, filled, invalid | SCR-STUDIO-01, SCR-BRIEF-01 | filled and invalid states differ by seam shape and icon, not colour only |
| `AST-UI-027` | Blueprint board | ui | 720x420 px | default | SCR-BRIEF-01, SCR-STUDIO-01 | holds three AST-UI-026 sockets with 24 px gutters |
| `AST-UI-028` | Item card frame | ui | 256x320 px | default, selected, dragging, new, locked | SCR-STUDIO-01, SCR-SWATCH-01, SCR-HINT-01 | aura ribbon strip supports 0, 1 or 2 aura colours via compositing |
| `AST-UI-029` | Aura ribbon strip | ui | 256x40 px | SKY, EMBER, BLOOM, TIDE, MELODY, CROWN, SPARK, GREY | SCR-STUDIO-01, SCR-SWATCH-01, SCR-BRIEF-01 | tiles seamlessly at 256 px; pattern visible at 40 px height |
| `AST-UI-030` | Loom pin pedestal | ui | 300x300 px | empty, hover, filled | SCR-STUDIO-01 | hit area 300 px at 1080p; filled ring readable in all colourblind modes |
| `AST-UI-031` | Weave result pedestal | ui | 420x420 px | empty, charging, revealed | SCR-STUDIO-01 | revealed state is the brightest object in the studio HUD frame |
| `AST-UI-032` | Mannequin socket ring | ui | 220x220 px | empty, valid, invalid, filled | SCR-STUDIO-01 | valid and invalid never rely on red/green alone (seam + icon) |
| `AST-UI-033` | Present Outfit hero button | ui | 640x200 px | default, pressed, focused, disabled, ready | SCR-STUDIO-01 | the largest button on the studio screen; ready state readable without colour |
| `AST-UI-034` | Map commission node | ui | 224x224 px | locked, available, completed, story | SCR-MAP-01 | states differ by ribbon and emblem shape plus brightness |
| `AST-UI-035` | Map path segment | ui | 256x96 px | dormant, lit | SCR-MAP-01 | tiles horizontally; lit state animated procedurally |
| `AST-UI-036` | District plate | ui | 520x140 px | CH-01, CH-02, CH-03, CH-04 | SCR-MAP-01 | district name rendered by font, plate is text-free |
| `AST-UI-037` | Restoration room card | ui | 560x420 px | locked, affordable, restored | SCR-RESTORE-01, SCR-MAP-01 | affordable vs locked differs by pin brightness and emblem |
| `AST-UI-038` | Chapter banner | ui | 1280x260 px | CH-01, CH-02, CH-03, CH-04 | SCR-STORY-01, SCR-MAP-01 | chapter title rendered by font over the banner |
| `AST-UI-039` | Outfit card frame | ui | 480x640 px | locked, unlocked | SCR-GALLERY-01, SCR-RESULT-01 | card holds AST-OUTFIT art at 16:21 without cropping the garment |
| `AST-UI-040` | Swatch Book page | ui | 1400x900 px | left-right | SCR-SWATCH-01, SCR-GALLERY-01 | gutter shadow stays subtle so text contrast holds |
| `AST-UI-041` | Recipe card | ui | 480x200 px | unknown, known | SCR-SWATCH-01, SCR-HINT-01 | recipe text rendered by font; slip holds two item icons and an arrow |
| `AST-UI-042` | Pattern Notes card | ui | 520x260 px | aura, nudge, answer | SCR-HINT-01, SCR-STUDIO-01 | each tier differs by tab shape and icon |
| `AST-UI-043` | Memory Page plate | ui | 1600x900 px | default | SCR-STORY-01, SCR-STORYREPLAY-01 | text contrast stays above 4.5:1 across the page |
| `AST-UI-044` | Dialogue nameplate | ui | 420x84 px | default, memory | SCR-STORY-01, SCR-STORYREPLAY-01 | name rendered by font; readable on all Memory Page plates |
| `AST-UI-045` | Portrait frame | ui | 320x320 px | default, speaking, happy | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01 | portrait art is clipped to a 280 px circle-safe area |
| `AST-UI-046` | Skip control | ui | 320x96 px | default, pressed | SCR-STORY-01, SCR-PRESENT-01 | skip is always visible on story beats; 48 dp minimum |
| `AST-UI-047` | Gameplay header bar | ui | 1920x132 px | default | SCR-STUDIO-01, SCR-FREEWEAVE-01 | leaves a 360 px centre safe zone for the commission title |
| `AST-UI-048` | Tray shelf | ui | 1920x300 px | default | SCR-STUDIO-01, SCR-FREEWEAVE-01 | shelf top surface is calm so item cards read clearly |
| `AST-UI-049` | Weave Law card | ui | 560x420 px | default | SCR-STUDIO-01, SCR-BRIEF-01, SCR-HINT-01 | diagrams are pictograms of kinds only, no words |
| `AST-UI-050` | Pause overlay plate | ui | 1280x800 px | default | SCR-PAUSE-01 | dim level keeps backdrop legible at 30% |
| `AST-UI-051` | Settings row | ui | 1024x128 px | default, focused | SCR-SETTINGS-01 | row supports 150% text expansion |
| `AST-UI-052` | Consent choice card | ui | 720x260 px | share, decline, chosen | SCR-CONSENT-01 | share and decline cards are visually equal in size, colour weight and position |
| `AST-UI-053` | Consent illustration | ui | 900x520 px | default | SCR-CONSENT-01 | no scary imagery, no dark patterns, no urgency symbols |
| `AST-UI-054` | Tutorial hand | ui | 256x256 px | tap, drag | SCR-STUDIO-01, SCR-BRIEF-01, SCR-STORY-01 | semi-transparent 85%; never covers the target |
| `AST-UI-055` | Tutorial spotlight ring | ui | 512x512 px | pulse, bounce | SCR-STUDIO-01, SCR-BRIEF-01 | static under reduced motion |
| `AST-UI-056` | Discovery banner | ui | 900x180 px | standard, rare | SCR-STUDIO-01 | item name rendered by font; never covers the result icon |
| `AST-UI-057` | Free Weave banner | ui | 900x140 px | default | SCR-FREEWEAVE-01 | clearly distinct from commission ribbons |
| `AST-UI-058` | Error card icon | ui | 256x256 px | default | SCR-ERROR-01 | friendly, never scary or blaming |
| `AST-UI-059` | Outfit reveal frame | ui | 900x1200 px | default, finale | SCR-PRESENT-01 | frame does not cover the outfit silhouette |
| `AST-UI-060` | Spark count-up plate | ui | 480x180 px | default | SCR-RESULT-01 | digits rendered by font, count readable in <1.2 s |
| `AST-BRAND-001` | Logo emblem | brand | 1024x1024 px | default | ALL screens | reads at 64 px; no lettering baked |
| `AST-BRAND-002` | Splash plate | brand | 1920x1080 px | default | SCR-BOOT-01 | title and loading text rendered by font over the clean left third |
| `AST-BRAND-003` | App icon | brand | 1024x1024 px | default | store listings, home screen | legible at 48 px; no text |
| `AST-BRAND-004` | Main menu key art | brand | 1920x1080 px | default | SCR-MENU-01 | left 40% kept calm for the menu buttons |
| `AST-BG-001` | Grandma's Studio - far layer | world | 2048x1152 px (foreground 2048x1152 with alpha) | far | SCR-STUDIO-01, SCR-FREEWEAVE-01 (CH-01) | layer sits at its parallax factor; centre gameplay zone stays calm; far layer reads as depth |
| `AST-BG-002` | Grandma's Studio - mid layer | world | 2048x1152 px (foreground 2048x1152 with alpha) | mid | SCR-STUDIO-01, SCR-FREEWEAVE-01 (CH-01) | layer sits at its parallax factor; centre gameplay zone stays calm; mid layer reads as depth |
| `AST-BG-003` | Grandma's Studio - near layer | world | 2048x1152 px (foreground 2048x1152 with alpha) | near | SCR-STUDIO-01, SCR-FREEWEAVE-01 (CH-01) | layer sits at its parallax factor; centre gameplay zone stays calm; near layer reads as depth |
| `AST-BG-004` | Grandma's Studio - foreground layer | world | 2048x1152 px (foreground 2048x1152 with alpha) | foreground | SCR-STUDIO-01, SCR-FREEWEAVE-01 (CH-01) | layer sits at its parallax factor; centre gameplay zone stays calm; foreground layer reads as depth |
| `AST-BG-005` | A City of Styles - far layer | world | 2048x1152 px (foreground 2048x1152 with alpha) | far | SCR-STUDIO-01, SCR-FREEWEAVE-01 (CH-02) | layer sits at its parallax factor; centre gameplay zone stays calm; far layer reads as depth |
| `AST-BG-006` | A City of Styles - mid layer | world | 2048x1152 px (foreground 2048x1152 with alpha) | mid | SCR-STUDIO-01, SCR-FREEWEAVE-01 (CH-02) | layer sits at its parallax factor; centre gameplay zone stays calm; mid layer reads as depth |
| `AST-BG-007` | A City of Styles - near layer | world | 2048x1152 px (foreground 2048x1152 with alpha) | near | SCR-STUDIO-01, SCR-FREEWEAVE-01 (CH-02) | layer sits at its parallax factor; centre gameplay zone stays calm; near layer reads as depth |
| `AST-BG-008` | A City of Styles - foreground layer | world | 2048x1152 px (foreground 2048x1152 with alpha) | foreground | SCR-STUDIO-01, SCR-FREEWEAVE-01 (CH-02) | layer sits at its parallax factor; centre gameplay zone stays calm; foreground layer reads as depth |
| `AST-BG-009` | The Grey Season - far layer | world | 2048x1152 px (foreground 2048x1152 with alpha) | far | SCR-STUDIO-01, SCR-FREEWEAVE-01 (CH-03) | layer sits at its parallax factor; centre gameplay zone stays calm; far layer reads as depth |
| `AST-BG-010` | The Grey Season - mid layer | world | 2048x1152 px (foreground 2048x1152 with alpha) | mid | SCR-STUDIO-01, SCR-FREEWEAVE-01 (CH-03) | layer sits at its parallax factor; centre gameplay zone stays calm; mid layer reads as depth |
| `AST-BG-011` | The Grey Season - near layer | world | 2048x1152 px (foreground 2048x1152 with alpha) | near | SCR-STUDIO-01, SCR-FREEWEAVE-01 (CH-03) | layer sits at its parallax factor; centre gameplay zone stays calm; near layer reads as depth |
| `AST-BG-012` | The Grey Season - foreground layer | world | 2048x1152 px (foreground 2048x1152 with alpha) | foreground | SCR-STUDIO-01, SCR-FREEWEAVE-01 (CH-03) | layer sits at its parallax factor; centre gameplay zone stays calm; foreground layer reads as depth |
| `AST-BG-013` | The Last Collection - far layer | world | 2048x1152 px (foreground 2048x1152 with alpha) | far | SCR-STUDIO-01, SCR-FREEWEAVE-01 (CH-04) | layer sits at its parallax factor; centre gameplay zone stays calm; far layer reads as depth |
| `AST-BG-014` | The Last Collection - mid layer | world | 2048x1152 px (foreground 2048x1152 with alpha) | mid | SCR-STUDIO-01, SCR-FREEWEAVE-01 (CH-04) | layer sits at its parallax factor; centre gameplay zone stays calm; mid layer reads as depth |
| `AST-BG-015` | The Last Collection - near layer | world | 2048x1152 px (foreground 2048x1152 with alpha) | near | SCR-STUDIO-01, SCR-FREEWEAVE-01 (CH-04) | layer sits at its parallax factor; centre gameplay zone stays calm; near layer reads as depth |
| `AST-BG-016` | The Last Collection - foreground layer | world | 2048x1152 px (foreground 2048x1152 with alpha) | foreground | SCR-STUDIO-01, SCR-FREEWEAVE-01 (CH-04) | layer sits at its parallax factor; centre gameplay zone stays calm; foreground layer reads as depth |
| `AST-BG-017` | Studio Map - sky strip | map | 4096x768 px | sky | SCR-MAP-01 | tiles wide; four district zones distinguishable |
| `AST-BG-018` | Studio Map - Threadneedle Lane plate | map | 1024x640 px | dormant, restored | SCR-MAP-01 | coexists with AST-UI-034 nodes; colours shift from muted to full when the district is restored |
| `AST-BG-019` | Studio Map - Boutique Row plate | map | 1024x640 px | dormant, restored | SCR-MAP-01 | coexists with AST-UI-034 nodes; colours shift from muted to full when the district is restored |
| `AST-BG-020` | Studio Map - Evenhem Plaza plate | map | 1024x640 px | dormant, restored | SCR-MAP-01 | coexists with AST-UI-034 nodes; colours shift from muted to full when the district is restored |
| `AST-BG-021` | Studio Map - Palace Hill & the Attic plate | map | 1024x640 px | dormant, restored | SCR-MAP-01 | coexists with AST-UI-034 nodes; colours shift from muted to full when the district is restored |
| `AST-BG-022` | Restoration vignette - The Cutting Room | world | 1024x768 px | restored | SCR-RESTORE-01, SCR-STUDIO-01 | reads as part of the same studio; lamp light matches top-left key light |
| `AST-BG-023` | Restoration vignette - The Button Tin | world | 1024x768 px | restored | SCR-RESTORE-01, SCR-STUDIO-01 | reads as part of the same studio; lamp light matches top-left key light |
| `AST-BG-024` | Restoration vignette - The Music Room | world | 1024x768 px | restored | SCR-RESTORE-01, SCR-STUDIO-01 | reads as part of the same studio; lamp light matches top-left key light |
| `AST-BG-025` | Restoration vignette - The Velvet Salon | world | 1024x768 px | restored | SCR-RESTORE-01, SCR-STUDIO-01 | reads as part of the same studio; lamp light matches top-left key light |
| `AST-BG-026` | Restoration vignette - The Bell Loft | world | 1024x768 px | restored | SCR-RESTORE-01, SCR-STUDIO-01 | reads as part of the same studio; lamp light matches top-left key light |
| `AST-BG-027` | Restoration vignette - The Button Archive | world | 1024x768 px | restored | SCR-RESTORE-01, SCR-STUDIO-01 | reads as part of the same studio; lamp light matches top-left key light |
| `AST-BG-028` | Restoration vignette - Grandma's Attic | world | 1024x768 px | restored | SCR-RESTORE-01, SCR-STUDIO-01 | reads as part of the same studio; lamp light matches top-left key light |
| `AST-CHAR-001` | Mira portrait | char | 512x512 px | neutral, joy, touched | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-002` | Grandma Odette portrait | char | 512x512 px | neutral, joy, touched | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-003` | Captain Tavi portrait | char | 512x512 px | neutral, joy, touched | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-004` | Pip portrait | char | 512x512 px | neutral, joy, touched | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-005` | Maestro Elowen portrait | char | 512x512 px | neutral, joy, touched | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-006` | Queen Isolde portrait | char | 512x512 px | neutral, joy, touched | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-007` | Bennet Voss portrait | char | 512x512 px | neutral, joy, touched | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-008` | Mr. Pell portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-009` | Miss Marigold portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-010` | Captain Maren portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-011` | Master Odo portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-012` | Colette portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-013` | Signora Vespera portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-014` | Mayor Quill portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-015` | Archivist Lind portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-016` | Miss Alder portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-017` | Tomas portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-018` | Brin portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-019` | Miss Henley portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-020` | Nerissa portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-021` | Miss Petrarch portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-022` | Admiral Brine portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-023` | Keeper Juna portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-CHAR-024` | Tock portrait | char | 512x512 px | neutral | SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01 | silhouette and signature accessory read at 96 px; consistent with the cast description; no text |
| `AST-VFX-001` | Thread motes | vfx | 512x256 px (4x2 grid of 128x128 cells, 8 frames) | sheet | ANM-FX-001, DM-001, DM-002, DM-003 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-002` | Petal pop | vfx | 640x256 px (5x2 grid of 128x128 cells, 10 frames) | sheet | ANM-FX-002, DM-007 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-003` | Petal spiral | vfx | 768x576 px (4x3 grid of 192x192 cells, 12 frames) | sheet | ANM-FX-003, DM-008 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-004` | Rekindle wave | vfx | 1024x768 px (4x3 grid of 256x256 cells, 12 frames) | sheet | ANM-FX-004, DM-010 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-005` | Discovery ring burst | vfx | 960x384 px (5x2 grid of 192x192 cells, 10 frames) | sheet | ANM-FX-005, DM-007 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-006` | Stitch magic circle | vfx | 640x320 px (4x2 grid of 160x160 cells, 8 frames loop) | sheet | ANM-FX-006, DM-003 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-007` | Confetti spectrum | vfx | 1536x512 px (6x2 grid of 256x256 cells, 12 frames) | sheet | ANM-FX-007, DM-013, DM-014 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-008` | Colour bloom wave | vfx | 1792x512 px (7x2 grid of 256x256 cells, 14 frames) | sheet | ANM-FX-008, DM-014, DM-019 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-009` | Ribbon swirl | vfx | 800x320 px (5x2 grid of 160x160 cells, 10 frames) | sheet | ANM-FX-009, DM-013 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-010` | Grey drain tendrils | vfx | 768x384 px (4x2 grid of 192x192 cells, 8 frames loop) | sheet | ANM-FX-010 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-011` | Firefly dots | vfx | 512x256 px (4x2 grid of 128x128 cells, 8 frames loop) | sheet | ANM-FX-011, DM-026 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-012` | Heart pin glow | vfx | 512x256 px (4x2 grid of 128x128 cells, 8 frames) | sheet | ANM-FX-012, DM-012 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-013` | Sequin trail | vfx | 384x192 px (4x2 grid of 96x96 cells, 8 frames) | sheet | ANM-FX-013, DM-007 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-014` | Feather flutter | vfx | 512x256 px (4x2 grid of 128x128 cells, 8 frames) | sheet | ANM-FX-014, DM-007 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-015` | No-resonance puff | vfx | 384x256 px (3x2 grid of 128x128 cells, 6 frames) | sheet | ANM-FX-015, DM-004 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-016` | Fray spark | vfx | 384x256 px (3x2 grid of 128x128 cells, 6 frames) | sheet | ANM-FX-016, DM-005 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-017` | Knot loop | vfx | 288x192 px (3x2 grid of 96x96 cells, 6 frames) | sheet | ANM-FX-017, DM-006 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-VFX-018` | Gold star burst | vfx | 512x256 px (4x2 grid of 128x128 cells, 8 frames) | sheet | ANM-FX-018, DM-016, DM-017 | frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash |
| `AST-OUTFIT-001` | Apprentice's Apron presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-002` | Harbour Postman presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-003` | Skybound Aviator presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-004` | Marigold Market Dress presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-005` | Harbour Ferrywoman presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-006` | Colour-Lantern Cape presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-007` | Echoing Sonata presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-008` | Dancing Garden presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-009` | Gilded Aria presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-010` | Velvet Civic presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-011` | Keeper of Threads presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-012` | Parade of Song presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-013` | Little Inventor's Wings presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-014` | Workshop Rekindled presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-015` | Lamplighter's Glow presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-016` | Sunday-Out Coat presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-017` | Chorister's Tide-Song presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-018` | Gala Reformer presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-019` | First-Day Meadow presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-020` | Admiral of the Harbour presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-021` | Storm-Light Keeper presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-022` | Music-Box Waltz presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-023` | Firefly Garden presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-OUTFIT-024` | The Flower-Crown Dress presentation art | outfit | 1024x1280 px | presentation | SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01 | full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons |
| `AST-STORE-001` | Store icon 1024 | store | 1024x1024 px | default | store listings, SCR-MENU-01 | matches brand palette; legible as a thumbnail at 25% size; no text unless the platform requires it |
| `AST-STORE-002` | Steam header capsule | store | 920x430 px | default | store listings, SCR-MENU-01 | matches brand palette; legible as a thumbnail at 25% size; no text unless the platform requires it |
| `AST-STORE-003` | Library capsule | store | 600x900 px | default | store listings, SCR-MENU-01 | matches brand palette; legible as a thumbnail at 25% size; no text unless the platform requires it |
| `AST-STORE-004` | Feature graphic | store | 1024x500 px | default | store listings, SCR-MENU-01 | matches brand palette; legible as a thumbnail at 25% size; no text unless the platform requires it |

#### Item icons (`AST-ITEM-001`..`AST-ITEM-119`)

119 item icon assets map one-to-one to item IDs `ITM-001`..`ITM-119` (all non-outfit items in `data/catalog.json`): 26 base materials, 24 keepsakes, 21 blended cloths, 24 garments and 24 accessories. Each icon shows the item on a stitched swatch card with an aura rim band and pattern; grey items carry the plain grey blank band. The outfit items `ITM-120`..`ITM-143` are rendered as presentation art `AST-OUTFIT-001`..`AST-OUTFIT-024` (one per commission `CMS-01-01`..`CMS-04-06`).

### 5. Naming, atlas, compression and import standards

- **Naming:** `ui_`, `brand_`, `bg_`, `map_`, `char_`, `item_`, `outfit_`, `vfx_`, `store_` prefix plus the asset ID slug and state suffix, e.g. `ui_btn_primary_default`, `item_itm_054_aviator_twill`, `char_ch03_tavi_joy`, `bg_ch02_near`.
- **Atlases:** UI atlases grouped by screen family (studio, map, swatch, system), max 2048x2048, 4 px padding, no mipmaps for UI, trilinear + mipmaps for background layers. Item icons share two 2048x2048 atlases (256 px cells, 4 px padding). Character portraits share one 2048x2048 atlas. VFX sheets and outfit art are individual sprites (not atlased) loaded per chapter via Addressables.
- **Compression:** UI and item icons ASTC 6x6 (mobile) / BC7 (desktop); backgrounds ASTC 8x8 / BC7; VFX sheets ASTC 5x5 / BC7. Max single texture 2048x2048. Crunch only for store art. Colour profile sRGB.
- **Import standard:** PNG source, Sprite (2D and UI) mode, PPU 100 for UI at 1080p reference, 9-slice borders set from the asset contract, pivot as recorded in the register, filter bilinear, alpha is transparency, premultiplied alpha off.
- **Source files:** layered PSD/Krita source stored outside the build per asset family; vector source for the icon glyph sheet.
- **Audio:** 48 kHz masters, Ogg Vorbis quality 6 in build, mono SFX / stereo music, loop metadata embedded.

### 6. Placeholder policy

Prototype greybox builds may use `TEMP-ASSET` stand-ins (solid-colour cards with the item name, the label 'TEMP'). Every placeholder is recorded in `test-notes.md` and must be replaced before the vertical slice approval and before release: a `TEMP-ASSET` in a release build is a P1 defect. The final pack contains zero `TEMP-ASSET` items.

### 7. Production workflow and reviews

1. Search existing project and portfolio assets first (`reuse-register.csv` records the result: no reusable runtime art or audio exists in the organisation; only design process and CI tooling are reused).
2. Check licence and source; record in the licence register (`release-legal.md`).
3. Generate one coherent family from the shared style constraints in `asset-engine.md`.
4. Validate silhouette, scale, perspective, palette, lighting and naming.
5. Import and inspect in the real target camera/scene at 1080p and at 720p; never approve from the generator output alone.
6. Review against the row's acceptance check; log rejected work and the fix.
7. Replace all `TEMP-ASSET` placeholders before release.

### 8. Budgets (ASM, validate on device)

| Budget | Target | Notes |
|---|---|---|
| Texture memory in studio scene | ≤ 180 MB low-end mobile, ≤ 320 MB desktop | only current chapter layers + shared UI + item atlas loaded |
| UI atlas memory | ≤ 48 MB | shared UI atlas family |
| Item icon atlas memory | ≤ 32 MB | 2 atlases, only loaded when tray/swatch opens |
| Outfit art loaded | ≤ 2 at a time | loaded for presentation and gallery page |
| Background layers per chapter | 4 layers (far, mid, near, foreground) | one chapter set resident in studio |
| Audio memory | ≤ 60 MB | streamed music, pooled SFX |
| Initial download size | ≤ 350 MB mobile, ≤ 600 MB desktop (ASM) | verify store limits with POL entries |

### 9. Acceptance checklist

- [x] Art direction (pillars, references, shape/lighting rules) is defined.
- [x] Every asset has the full contract fields and an acceptance check (`data/asset-register.csv`, `asset-engine.md`).
- [x] 3D asset fields are `N/A — 2D asset` (2.5D project); 2D assets include pivots, slicing/atlas and import settings.
- [x] The 2.5D look system is specified with concrete values and applied to every visual asset; each chapter has 3 background layers + 1 foreground layer.
- [x] Naming, atlas, compression and import standards are specified.
- [x] Reuse was audited before new assets (`reuse-register.csv`).
- [x] Placeholder policy is defined and zero `TEMP-ASSET` items remain in the final pack.
- [x] Visual reward colours reference `reward-map.md` and `references/game-feel-and-reward.md`.

**Compliance note:** every visual prompt in `asset-engine.md` contains the 2.5D look tokens and exact palette; 281 base visual assets expand to 392 generated visual outputs; 7 animation sheets, 125 SFX variants and 19 music outputs are specified; coverage audit is PASS with zero missing prompts.

## 11. Animation and audio

## Animation and Audio — Fashion Studio Merge: The Threads of Memory

Owners: animation/art lead and audio lead. Feedback timings, the intensity ladder, the pentatonic pitch rule, colour combo and reward IDs are owned by `references/game-feel-and-reward.md` and the values in `reward-map.md`. Measurable accessibility and photosensitivity rules are owned by `accessibility-localization.md`. All prompt outputs are in `asset-engine.md`. Generated 2026-12-30 from `tools/spec_anim.py` and `tools/spec_audio.py`.

**Inventory:** 113 animation definitions (31 sprite-sheet driven, 82 procedural tweens) · 80 SFX bases / 125 variant outputs · 16 music cues / 19 stem outputs · 7 haptic patterns.

### 1. Animation principles and rules

- **Animate what communicates state, character, input or payoff.** No decorative loop runs over the bench centre; ambient motion stays low-opacity and pauses with Pause, modals or offscreen.
- **Latency:** visible/audible feedback begins within **100 ms** of input (`references/game-feel-and-reward.md`; `PARAM-009`); button press travel completes in ≤80 ms; every animation has a deterministic end state.
- **Interrupt and cancel:** every row states its interrupt behaviour. Presentation animations never change logical state: the rules layer commits first (the item is already discovered), then the animation plays; skipping or a second tap snaps to the committed state.
- **Timing and easing:** short actions ease out; releases use a small overshoot (≤6%); no animation locks input longer than its stated duration; at most one buffered action is accepted.
- **Reduced motion:** every row has a reduced-motion replacement (static outline, instant swap, or card plus text). The toggle is independent and persists.
- **Sound-off:** every critical cue has a visual, text or haptic substitute; no meaning is carried by sound alone.
- **Photosensitivity:** no animation exceeds 3 flashes per second; no full-screen white flash; the hottest reward step is a localised warm gold glow.
- **2.5D rules:** top-left 45 degree light never flips; buttons travel exactly their bevel height (primary 10 px, secondary 8 px, icon 6 px); parallax factors far 0.15 / mid 0.40 / near 0.80 / foreground 1.20; reduced motion sets parallax to 0 and stops ambient drift; squash and stretch stays ≤8% so silhouettes stay readable.
- **Performance:** sprite sheets are small (largest sheet 1792x512) and pooled; max 48 confetti pieces at Level 5 and 96 at Level 6 milestones only; max 40 active particles at once; offscreen ambient layers pause; no per-frame allocations in gameplay animation paths.

### 2. Animation register

Every `ANM` ID used in `screens-and-ui.md`, `mechanics.md`, `reward-map.md` or `asset-engine.md` is defined here. Durations are milliseconds; `loop` is `Yes` or `No`.

| Anim ID | Target | Trigger | Description | Duration (ms) | Easing | Loop? | Layers | Interrupt behaviour | Reduced-motion alternative | Sound ID | Haptic | Priority |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ANM-UI-001` | Screen transitions | Any screen change | Quick cross-fade with a soft paper wipe from the top-left | 220 | ease-out | No | UI overlay + vignette | Skips to destination on second input | Instant swap, no wipe | SFX-UI-009 | N/A | P1 |
| `ANM-UI-002` | Popup open | Popup shown | Plate rises 24 px with 4% overshoot and shadow grows | 180 | ease-out back | No | UI plate + shadow | Re-trigger snaps to open | Fade only, no travel | SFX-UI-007 | N/A | P1 |
| `ANM-UI-003` | Popup close | Popup dismissed | Plate sinks 16 px and fades | 140 | ease-in | No | UI plate + shadow | Re-open cancels close | Fade only | SFX-UI-008 | N/A | P2 |
| `ANM-UI-004` | Button press-down (primary, secondary, icon) | Pointer or key press on a button | Plate travels down exactly its bevel height (primary 10 px, secondary 8 px, icon 6 px), shadow shrinks 40%, highlight dims 25% | 70 | ease-out | No | UI sprite state + transform | Release cancels travel | Instant state sprite swap, no travel | SFX-UI-001;SFX-UI-002;SFX-UI-003 | HAP-001 | P0 |
| `ANM-UI-005` | Button release spring-back | Press released without activation | Plate returns up by its bevel height with a 6% overshoot and settles | 160 | ease-out back | No | UI transform + shadow | New press cancels | Instant state swap | N/A | N/A | P1 |
| `ANM-UI-006` | Focus ring pulse | Keyboard/controller focus on an element | Pale-gold #FFE9A8 focus ring fades in and breathes between 90% and 100% opacity | 1200 | sine | Yes | UI ring | Removed when focus moves | Static solid ring | N/A | N/A | P1 |
| `ANM-UI-007` | Button idle shimmer | Primary button at rest | A soft highlight sweeps the brass rim once every loop; breath scale 1.000 to 1.008 | 2400 | sine | Yes | UI highlight overlay | Paused when offscreen or modal | No shimmer, no scale | N/A | N/A | P3 |
| `ANM-UI-008` | Locked / disabled wiggle | Tap on a locked or disabled control | Small 3 px horizontal wiggle, 2 cycles | 240 | ease-in-out | No | UI transform | Ignored if already wiggling | Static dim + lock icon | SFX-UI-010 | N/A | P2 |
| `ANM-UI-009` | Soft-error shake | Invalid confirm or blocked action | Gentle 4 px horizontal shake, 1.5 cycles, never red-flashing | 200 | ease-in-out | No | UI transform | Restarts once | Static cross-stitch icon | SFX-UI-011 | N/A | P2 |
| `ANM-UI-010` | Toggle knob slide | Toggle flipped | Knob slides across the pill and the track tint eases | 140 | ease-out | No | UI sprite + transform | Reverses from current position | Instant state swap | SFX-UI-004;SFX-UI-005 | N/A | P1 |
| `ANM-UI-011` | Tab underline slide | Tab selected | Underline ribbon slides to the new tab and paper brightens | 160 | ease-out | No | UI overlay | Moves directly to latest tab | Instant swap | SFX-UI-006 | N/A | P2 |
| `ANM-UI-012` | Spark count-up | Rewards counted on the result screen | Digits roll up with a small coin hop per step, one tick per 40 ms | 600 | ease-out | No | UI text + chip | Skips to final number on tap | Final number shown at once | SFX-UI-013 | N/A | P2 |
| `ANM-UI-013` | Progress bar fill | Progress value changes | Ribbon fill eases to the new value with a stitched edge leading | 600 | ease-out | No | UI fill mask | Jumps to latest value | Instant fill | N/A | N/A | P2 |
| `ANM-UI-014` | Toast in and out | Toast shown | Ribbon slides in 16 px from the top and fades out after 2.4 s | 180 | ease-out | No | UI toast | New toast replaces old | Fade only, longer dwell | SFX-UI-020 | N/A | P2 |
| `ANM-UI-015` | Card select lift | Item card focused or selected | Card rises 4 px with a pale-gold rim and soft shadow growth | 120 | ease-out | No | UI card | New selection takes over | Rim only | N/A | N/A | P1 |
| `ANM-UI-016` | Lock shackle open | Node or room unlocked | Brass padlock shackle lifts and the lock fades with a tiny star | 320 | ease-out back | No | UI lock overlay + sparkle | Jump to unlocked | Lock disappears with star | SFX-UI-016 | N/A | P2 |
| `ANM-UI-017` | Badge stamp | Badge awarded on result | Felt badge presses down 4 px with a ring of thread and settles | 340 | ease-out back | No | UI badge + ring | Jump to settled | Badge appears static | SFX-UI-012 | HAP-005 | P2 |
| `ANM-UI-018` | Tooltip fade | Tooltip shown | Bubble fades in and lifts 6 px | 120 | ease-out | No | UI tooltip | Replaces immediately | Fade only | N/A | N/A | P3 |
| `ANM-UI-019` | Ribbon stamp press | Completion seal stamped | Wax seal drops 8 px and presses onto the card with a paper dimple | 420 | ease-in then out | No | UI seal + card shadow | No interrupt | Seal appears static | SFX-UI-015 | HAP-005 | P2 |
| `ANM-UI-020` | Spark chip gain pulse | Sparks awarded | Chip rim brightens and scales 1.00 to 1.06 and back | 360 | ease-out back | No | UI chip | Jumps to final | Rim brightens only | SFX-UI-013 | HAP-001 | P2 |
| `ANM-MAP-001` | Commission node unlock | Commission becomes available | Medallion drops 12 px on its hook, swings twice and lights | 520 | ease-out back | No | Node sprite + glow | Jump to lit | Lit state swap with star | SFX-UI-016 | HAP-002 | P2 |
| `ANM-MAP-002` | Node idle bob | Available or story node at rest | Medallion sways 2 degrees on its ribbon | 3200 | sine | Yes | Node transform | Pauses when map hidden | Static node | N/A | N/A | P3 |
| `ANM-MAP-003` | Path stitch draw | A commission completes and lights the next path segment | Stitch dashes draw along the path from the completed node to the next | 700 | ease-out | No | Path line mask | Jump to fully drawn | Line appears lit | SFX-UI-016 | N/A | P2 |
| `ANM-MAP-004` | District colour wash | A chapter's six commissions are complete | Colour washes across the district plate from the studio outward, grey drains away | 2400 | ease-in-out | No | Plate tint + wave overlay | Jump to full colour | Plate swaps to restored image | SFX-GP-013 | HAP-004 | P1 |
| `ANM-MAP-005` | Node focus ring | Node focused or hovered | Focus ring scales 0.96 to 1.04 and holds | 160 | ease-out | No | UI ring | Moves with focus | Static ring | SFX-UI-019 | N/A | P2 |
| `ANM-MAP-006` | District plate slide | Map scrolled to a district | Street sign slides in 24 px with the district scenery | 260 | ease-out | No | Plate + backdrop | New drag cancels | Instant scroll | N/A | N/A | P3 |
| `ANM-MAP-007` | Chapter banner unfurl | Chapter title shown | Cloth banner unfurls from the left rod with tassels swinging | 480 | ease-out | No | Banner sprite | Jump to unfurled | Banner static | SFX-UI-009 | N/A | P2 |
| `ANM-MAP-008` | Map focus pull | Entering the map from a commission | Camera eases from the commission district to the whole street | 360 | ease-in-out | No | Map camera | Snap to target | Instant snap | N/A | N/A | P3 |
| `ANM-GP-001` | Item pickup lift | Item card pressed and picked up | Card lifts 10 px, tilts 3 degrees and shadow grows; begins within 100 ms | 120 | ease-out | No | Card transform + shadow | Drop cancels | Card state swap, no lift | SFX-GP-001 | HAP-001 | P0 |
| `ANM-GP-002` | Item drag follow | Item dragged to a pin, socket or bench slot | Card follows the pointer with a soft 40 ms lag and a thread trail | loop | linear | Yes | Card transform + trail | Drop cancels trail | Card snaps to pointer, no trail | N/A | N/A | P0 |
| `ANM-GP-003` | Item drop on pin | Item released over a loom pin | Card settles into the pin with a squash 6% and the pin ring lights | 180 | ease-out back | No | Card + pin ring | Next pickup takes over | Ring lights instantly | SFX-GP-002 | HAP-001 | P0 |
| `ANM-GP-004` | Item snap back | Item released on an invalid spot | Card arcs back to its tray slot | 220 | ease-in-out | No | Card transform | Next pickup takes over | Card returns immediately | SFX-GP-003 | N/A | P1 |
| `ANM-GP-005` | Pin ring glow | Pin filled with an item | Stitched ring glows in the item's aura colour(s) with a 2 px lift | 240 | ease-out | No | Pin ring + glow | Second pin replaces glow | Static coloured ring | SFX-GP-004 | N/A | P1 |
| `ANM-GP-006` | Weave charging loop | Weave pressed with two valid pins | Two thread lines spin inward to the result pedestal over the stitched magic circle (AST-VFX-006) | 900 | ease-in | Yes | FX sheet + pedestal ring | Aborted if result is a soft response | Static pedestal ring with text 'Weaving...' | SFX-GP-005;SFX-GP-006 | N/A | P0 |
| `ANM-GP-007` | Discovery burst | A recipe resolves to a new item | Result pedestal reveals the item: ring burst (AST-VFX-005), petal pop (AST-VFX-002), aura-coloured glow, card flies to tray | 720 | ease-out back | No | FX sheets + item card + pedestal light | Tap skips to result in tray | Static reveal: item card, outline pulse, text 'New pattern' | SFX-GP-007;SFX-GP-008;SFX-GP-009 | HAP-003 | P0 |
| `ANM-GP-008` | No-resonance puff | Two valid-kind items with no recipe (union <= 2) | Items part gently with a pale thread puff (AST-VFX-015) and return to the tray; no penalty | 360 | ease-out | No | FX sheet + item cards | Next pickup takes over | Items return instantly, text 'No pattern yet' | SFX-GP-010 | N/A | P1 |
| `ANM-GP-009` | Fray response | Two items whose aura union has 3 colours | Three harmless coloured threads spring apart (AST-VFX-016); text explains 'too many voices - two colours at most' | 360 | ease-out | No | FX sheet + item cards | Next pickup takes over | Static fray icon + text | SFX-GP-011 | N/A | P1 |
| `ANM-GP-010` | Knot response | The same item placed on both pins | A small knot loop ties and unties (AST-VFX-017); text 'a thread paired with itself makes a knot' | 320 | ease-out | No | FX sheet + item cards | Next pickup takes over | Static knot icon + text | SFX-GP-012 | N/A | P1 |
| `ANM-GP-011` | Result floats to tray | Discovery card settles into the tray | Card arcs from the result pedestal into its tray slot with a 4% squash on landing | 420 | ease-in-out | No | Card transform | Jump to tray | Card appears in tray | SFX-GP-021 | N/A | P1 |
| `ANM-GP-012` | Discovery banner sweep | New pattern discovered | Ribbon banner (AST-UI-056) sweeps left to right above the pedestal, then folds away | 520 | ease-out | No | UI banner | Tap dismisses | Banner appears static | SFX-GP-009 | N/A | P1 |
| `ANM-GP-013` | Grey rekindle wave | A recipe involves a grey item plus an aura item | Warm colour wave (AST-VFX-004) washes from the coloured ingredient into the grey one; the result glows in the carried aura | 820 | ease-in-out | No | FX sheet + item glow | Tap skips to result | Result card appears with a gold rim, text 'Grey rekindled' | SFX-GP-013 | HAP-004 | P1 |
| `ANM-GP-014` | Mannequin socket fill | Item dropped on a matching mannequin socket | Socket ring closes with a mint stitched check seam and the item clips in | 300 | ease-out back | No | Socket ring + item | Next drop takes over | Ring closes instantly | SFX-GP-014 | HAP-002 | P0 |
| `ANM-GP-015` | Mannequin socket invalid wobble | Item dropped on a socket it does not match | Ring does a gentle cross-stitch wobble and the item returns; plain text says why | 240 | ease-in-out | No | Socket ring | Next drop takes over | Cross-stitch icon + text | SFX-GP-015 | N/A | P1 |
| `ANM-GP-016` | Heart pin glow | Keepsake placed in the heart socket | Soft golden heart glow (AST-VFX-012) blooms and then breathes at 85-100% opacity | 1800 | sine | Yes | FX sheet + socket glow | Stops when keepsake removed | Static gold heart outline | SFX-GP-016 | N/A | P2 |
| `ANM-GP-017` | Present button ready glow | All three mannequin sockets are valid | Hero button rim glows warm gold and a tiny sparkle orbits the buckle | 1400 | sine | Yes | Button glow + sparkle | Stops on press | Static bright rim | N/A | N/A | P1 |
| `ANM-GP-018` | Clear bench sweep | Clear Bench pressed | Cards slide back to the tray along thread lines | 260 | ease-in | No | Card transforms | New pickup cancels | Cards snap back | SFX-GP-020 | N/A | P2 |
| `ANM-GP-019` | Aura chip pop | Aura chip appears or is focused | Chip pops 1.00 to 1.08 and settles; pattern band sweeps once | 220 | ease-out back | No | UI chip | Settles immediately | Static chip | N/A | N/A | P3 |
| `ANM-GP-020` | Tray shuffle in | Commission starts and the tray fills | Tray cards fan in from the shelf left to right in 30 ms steps | 420 | ease-out | No | Card transforms | Cards appear at once | Cards appear | SFX-GP-021 | N/A | P2 |
| `ANM-GP-021` | New badge pulse | Card marked new in tray or Swatch Book | Small gold star ribbon pulses 1.00 to 1.12 and back | 1600 | sine | Yes | Badge overlay | Cleared when viewed | Static star badge | N/A | N/A | P3 |
| `ANM-GP-022` | Swatch entry flip-in | New item added to the Swatch Book | Page corner flips and the new entry slides into its grid cell | 360 | ease-out | No | Swatch page + card | Jump to placed | Entry appears | SFX-GP-022 | N/A | P2 |
| `ANM-CHAR-001` | Mira idle loop | Studio screen at rest | Mira sits at the worktable: gentle breathing, braid sway, pencil tap every second loop | 1200 | ease-in-out | Yes | Sprite sheet 4x2 of 512x512 cells, 8 frames (f01-f08), 150 ms per frame | Paused when modal or not on studio screen | Static frame f01 with no sway | SFX-CHAR-025 | N/A | P1 |
| `ANM-CHAR-002` | Mira weave gesture | Weave pressed with valid pins | Mira leans in and pulls both hands apart like drawing thread; ends back at idle f01 | 1000 | ease-out | No | Sprite sheet 6x2 of 512x512 cells, 12 frames (f01-f12), 83 ms per frame | Snaps to idle f01 on skip | Static pose f06 with text 'Weaving...' | SFX-CHAR-026 | N/A | P1 |
| `ANM-CHAR-003` | Mira present cheer | Present Outfit pressed | Mira rises and spreads her arms as the mannequin turns; a small delighted hop at the end | 900 | ease-out back | No | Sprite sheet 5x2 of 512x512 cells, 10 frames (f01-f10), 90 ms per frame | Jumps to final frame | Static pose f08 | SFX-CHAR-027 | N/A | P1 |
| `ANM-CHAR-004` | Mira thinking tap | Pattern Notes opened or pins empty for 12 s | Mira tilts her head and taps her pencil twice | 800 | ease-in-out | No | Sprite sheet 4x2 of 512x512 cells, 8 frames (f01-f08), 100 ms per frame | Cancels to idle | Static pose f05 | SFX-CHAR-028 | N/A | P2 |
| `ANM-CHAR-005` | Odette memory vignette | Memory Page story beat with Odette or a chapter open | Odette glows inside a soft golden thread-light vignette; thread loops drift slowly around her | 2400 | sine | Yes | Sprite sheet 4x2 of 512x512 cells, 8 frames (f01-f08), 300 ms per frame | Fades to static portrait on skip | Static Odette portrait with gold rim | SFX-CHAR-002 | N/A | P2 |
| `ANM-CHAR-006` | Portrait appear | A customer portrait enters the brief, result or presentation | Portrait slides in 20 px with a paper-tab flip and settles | 260 | ease-out back | No | Portrait frame + art | Replaces immediately | Fade in | SFX-CHAR-029 | N/A | P2 |
| `ANM-CHAR-007` | Portrait react-happy | Customer's memory returns on the result screen | Portrait swaps to joy expression with a 4% bounce and petal sparkles at the corner | 520 | ease-out back | No | Portrait art + sparkle | Holds joy expression | Joy portrait static | SFX-CHAR-030 | HAP-002 | P1 |
| `ANM-CHAR-008` | Portrait react-touched | Emotional story beat closes | Portrait swaps to touched expression with a soft warm glow and one sparkle | 900 | ease-in-out | No | Portrait art + glow | Holds touched expression | Touched portrait static | SFX-CHAR-031 | N/A | P2 |
| `ANM-CHAR-009` | Portrait exit | Leaving brief or result | Portrait slides out with a small tab fold | 200 | ease-in | No | Portrait frame + art | New portrait replaces | Fade out | N/A | N/A | P3 |
| `ANM-CHAR-010` | Customer presented reveal | Presentation: outfit reveal point | The outfit art turns on the dress form while the customer portrait appears beside it with a joy expression | 600 | ease-out back | No | Outfit art + portrait | Tap skips to final pose | Outfit and portrait shown static | SFX-GP-018 | HAP-006 | P0 |
| `ANM-CHAR-011` | Voss cuff-straighten tell | Voss portrait appears (CMS-03-06, CMS-04-05) | Voss's portrait nudges 2 px as he straightens a cuff (signature behaviour cue) | 700 | ease-in-out | No | Portrait art nudge | Ignores re-trigger | Static portrait | SFX-CHAR-007 | N/A | P3 |
| `ANM-CHAR-012` | Pip bounce tell | Pip portrait appears (CMS-03-01, finale) | Pip hops 4 px twice with a pencil wobble | 600 | ease-out back | No | Portrait art hop | Ignores re-trigger | Static portrait | SFX-CHAR-004 | N/A | P3 |
| `ANM-CHAR-013` | Tavi salute tell | Tavi portrait appears (CMS-01-03, finale) | Tavi salutes with two fingers (portrait overlay) | 600 | ease-out | No | Portrait art nudge | Ignores re-trigger | Static portrait | SFX-CHAR-003 | N/A | P3 |
| `ANM-CHAR-014` | Elowen hum tell | Elowen portrait appears (CMS-02-01, finale) | Elowen closes his eyes for one beat as if humming | 700 | ease-in-out | No | Portrait art nudge | Ignores re-trigger | Static portrait | SFX-CHAR-005 | N/A | P3 |
| `ANM-CHAR-015` | Isolde hands tell | Isolde portrait appears (CMS-04-06, finale) | Isolde folds her hands like holding a small bird | 700 | ease-in-out | No | Portrait art nudge | Ignores re-trigger | Static portrait | SFX-CHAR-006 | N/A | P3 |
| `ANM-CHAR-016` | Portrait idle breathing | Any portrait at rest on the studio screen | Portrait frame breathes 1.000 to 1.006 over 2 s | 2000 | sine | Yes | Portrait frame scale | Paused when modal | No breathing | N/A | N/A | P3 |
| `ANM-AMB-001` | Ambient — Grandma's Studio far layer (AST-BG-001) | Chapter 1 studio stage active | far skyline drift: clouds slide 6 px over the loop and distant windows twinkle softly; parallax factor 0.15, loop 16 s, centre 60% kept still | loop | sine | Yes | Background layer transform | Pauses on pause, modal, or offscreen | Layer is static; no drift and no particle motion | N/A | N/A | P3 |
| `ANM-AMB-002` | Ambient — Grandma's Studio mid layer (AST-BG-002) | Chapter 1 studio stage active | mid street life: bunting sways, a lamp flickers gently, a van or cart eases across once; parallax factor 0.40, loop 14 s, centre 60% kept still | loop | sine | Yes | Background layer transform | Pauses on pause, modal, or offscreen | Layer is static; no drift and no particle motion | N/A | N/A | P3 |
| `ANM-AMB-003` | Ambient — Grandma's Studio near layer (AST-BG-003) | Chapter 1 studio stage active | near interior calm: curtains breathe 4 px, lamp glow breathes 3%, pinned paper edges flutter; parallax factor 0.80, loop 10 s, centre 60% kept still | loop | sine | Yes | Background layer transform | Pauses on pause, modal, or offscreen | Layer is static; no drift and no particle motion | N/A | N/A | P3 |
| `ANM-AMB-004` | Ambient — Grandma's Studio foreground layer (AST-BG-004) | Chapter 1 studio stage active | foreground particles and props: slow drift and gentle sway at the frame edges only, 60% opacity; parallax factor 1.20, loop 12 s, centre 60% kept still | loop | sine | Yes | Background layer transform | Pauses on pause, modal, or offscreen | Layer is static; no drift and no particle motion | N/A | N/A | P3 |
| `ANM-AMB-005` | Ambient — A City of Styles far layer (AST-BG-005) | Chapter 2 studio stage active | far skyline drift: clouds slide 6 px over the loop and distant windows twinkle softly; parallax factor 0.15, loop 16 s, centre 60% kept still | loop | sine | Yes | Background layer transform | Pauses on pause, modal, or offscreen | Layer is static; no drift and no particle motion | N/A | N/A | P3 |
| `ANM-AMB-006` | Ambient — A City of Styles mid layer (AST-BG-006) | Chapter 2 studio stage active | mid street life: bunting sways, a lamp flickers gently, a van or cart eases across once; parallax factor 0.40, loop 14 s, centre 60% kept still | loop | sine | Yes | Background layer transform | Pauses on pause, modal, or offscreen | Layer is static; no drift and no particle motion | N/A | N/A | P3 |
| `ANM-AMB-007` | Ambient — A City of Styles near layer (AST-BG-007) | Chapter 2 studio stage active | near interior calm: curtains breathe 4 px, lamp glow breathes 3%, pinned paper edges flutter; parallax factor 0.80, loop 10 s, centre 60% kept still | loop | sine | Yes | Background layer transform | Pauses on pause, modal, or offscreen | Layer is static; no drift and no particle motion | N/A | N/A | P3 |
| `ANM-AMB-008` | Ambient — A City of Styles foreground layer (AST-BG-008) | Chapter 2 studio stage active | foreground particles and props: slow drift and gentle sway at the frame edges only, 60% opacity; parallax factor 1.20, loop 12 s, centre 60% kept still | loop | sine | Yes | Background layer transform | Pauses on pause, modal, or offscreen | Layer is static; no drift and no particle motion | N/A | N/A | P3 |
| `ANM-AMB-009` | Ambient — The Grey Season far layer (AST-BG-009) | Chapter 3 studio stage active | far skyline drift: clouds slide 6 px over the loop and distant windows twinkle softly; parallax factor 0.15, loop 16 s, centre 60% kept still | loop | sine | Yes | Background layer transform | Pauses on pause, modal, or offscreen | Layer is static; no drift and no particle motion | N/A | N/A | P3 |
| `ANM-AMB-010` | Ambient — The Grey Season mid layer (AST-BG-010) | Chapter 3 studio stage active | mid street life: bunting sways, a lamp flickers gently, a van or cart eases across once; parallax factor 0.40, loop 14 s, centre 60% kept still | loop | sine | Yes | Background layer transform | Pauses on pause, modal, or offscreen | Layer is static; no drift and no particle motion | N/A | N/A | P3 |
| `ANM-AMB-011` | Ambient — The Grey Season near layer (AST-BG-011) | Chapter 3 studio stage active | near interior calm: curtains breathe 4 px, lamp glow breathes 3%, pinned paper edges flutter; parallax factor 0.80, loop 10 s, centre 60% kept still | loop | sine | Yes | Background layer transform | Pauses on pause, modal, or offscreen | Layer is static; no drift and no particle motion | N/A | N/A | P3 |
| `ANM-AMB-012` | Ambient — The Grey Season foreground layer (AST-BG-012) | Chapter 3 studio stage active | foreground particles and props: slow drift and gentle sway at the frame edges only, 60% opacity; parallax factor 1.20, loop 12 s, centre 60% kept still | loop | sine | Yes | Background layer transform | Pauses on pause, modal, or offscreen | Layer is static; no drift and no particle motion | N/A | N/A | P3 |
| `ANM-AMB-013` | Ambient — The Last Collection far layer (AST-BG-013) | Chapter 4 studio stage active | far skyline drift: clouds slide 6 px over the loop and distant windows twinkle softly; parallax factor 0.15, loop 16 s, centre 60% kept still | loop | sine | Yes | Background layer transform | Pauses on pause, modal, or offscreen | Layer is static; no drift and no particle motion | N/A | N/A | P3 |
| `ANM-AMB-014` | Ambient — The Last Collection mid layer (AST-BG-014) | Chapter 4 studio stage active | mid street life: bunting sways, a lamp flickers gently, a van or cart eases across once; parallax factor 0.40, loop 14 s, centre 60% kept still | loop | sine | Yes | Background layer transform | Pauses on pause, modal, or offscreen | Layer is static; no drift and no particle motion | N/A | N/A | P3 |
| `ANM-AMB-015` | Ambient — The Last Collection near layer (AST-BG-015) | Chapter 4 studio stage active | near interior calm: curtains breathe 4 px, lamp glow breathes 3%, pinned paper edges flutter; parallax factor 0.80, loop 10 s, centre 60% kept still | loop | sine | Yes | Background layer transform | Pauses on pause, modal, or offscreen | Layer is static; no drift and no particle motion | N/A | N/A | P3 |
| `ANM-AMB-016` | Ambient — The Last Collection foreground layer (AST-BG-016) | Chapter 4 studio stage active | foreground particles and props: slow drift and gentle sway at the frame edges only, 60% opacity; parallax factor 1.20, loop 12 s, centre 60% kept still | loop | sine | Yes | Background layer transform | Pauses on pause, modal, or offscreen | Layer is static; no drift and no particle motion | N/A | N/A | P3 |
| `ANM-AMB-017` | Studio dust motes | Studio screen idle for more than 3 s | Eight soft dust motes drift slowly in the lamp beam above the bench, never over the pins | 18 s | sine | Yes | Particle layer (max 8) | Pauses during weaving | No motes | N/A | N/A | P3 |
| `ANM-AMB-018` | Hanging thread sway | Studio screen idle | Two hanging threads at the frame edges sway 3 degrees | 6 s | sine | Yes | Foreground transform | Pauses on modal | Static threads | N/A | N/A | P3 |
| `ANM-TUT-001` | Tutorial hand tap | Tutorial step asks for a tap | Gloved hand (AST-UI-054-tap) taps the target with a ring pulse; loops until done | 900 | ease-out | Yes | Sprite sheet 4x1 of 128x128 cells, 4 frames (f01-f04), 110 ms per frame | Ends when the step completes | Static hand beside the target | N/A | N/A | P2 |
| `ANM-TUT-002` | Tutorial hand drag | Tutorial step asks for a drag | Gloved hand (AST-UI-054-drag) drags along a dotted thread path from source to target | 1400 | ease-in-out | Yes | Sprite sheet 6x1 of 128x128 cells, 6 frames (f01-f06), 120 ms per frame plus path tween | Ends when the drag starts | Static hand at the target with a dotted arrow | N/A | N/A | P2 |
| `ANM-TUT-003` | Tutorial spotlight ring | Tutorial step highlights a control | Spotlight ring (AST-UI-055) pulses around the target | 1200 | sine | Yes | UI ring | Moves to next target | Static ring | N/A | N/A | P2 |
| `ANM-TUT-004` | Wrong-input nudge | Player taps a non-target control during a tutorial step | Ring gives a gentle 3 px wobble and the hint text stays; no penalty | 240 | ease-in-out | No | UI ring | Re-triggers once | No wobble | SFX-UI-010 | N/A | P3 |
| `ANM-TUT-005` | Skip / replay transition | Tutorial skipped or replayed from Settings | Quick paper fade in/out to the matching state | 200 | ease-out | No | UI overlay | Snap to destination | Instant swap | SFX-UI-009 | N/A | P3 |
| `ANM-FX-001` | Thread motes (AST-VFX-001) | Tick feedback on taps and pin placement | thread-like glowing motes drifting in a small cluster | 480 | ease-out | No | Sprite sheet 4x2 of 128x128 cells, 8 frames (f01-f08), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | N/A | N/A | P2 |
| `ANM-FX-002` | Petal pop (AST-VFX-002) | Discovery pop | a small burst of five-petal blossoms in aura colours | 600 | ease-out | No | Sprite sheet 5x2 of 128x128 cells, 10 frames (f01-f10), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | SFX-GP-009 | N/A | P2 |
| `ANM-FX-003` | Petal spiral (AST-VFX-003) | Chain discovery escalation | a spiral ribbon of petals and thread curls | 720 | ease-out | No | Sprite sheet 4x3 of 192x192 cells, 12 frames (f01-f12), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | N/A | N/A | P2 |
| `ANM-FX-004` | Rekindle wave (AST-VFX-004) | Grey rekindle moment | a warm colour wave washing across a grey swatch turning it tinted | 720 | ease-out | No | Sprite sheet 4x3 of 256x256 cells, 12 frames (f01-f12), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | N/A | N/A | P2 |
| `ANM-FX-005` | Discovery ring burst (AST-VFX-005) | Result pedestal reveal | an expanding stitched ring with tiny stars | 600 | ease-out | No | Sprite sheet 5x2 of 192x192 cells, 10 frames (f01-f10), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | SFX-GP-009 | N/A | P2 |
| `ANM-FX-006` | Stitch magic circle (AST-VFX-006) | Weave charging loop | a rotating stitched circle of needle-and-thread glyphs | 480 | ease-out | Yes | Sprite sheet 4x2 of 160x160 cells, 8 frames (f01-f08), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | N/A | N/A | P2 |
| `ANM-FX-007` | Confetti spectrum (AST-VFX-007) | Present Outfit payoff | warm gold and aura-coloured confetti petals with thread tails | 720 | ease-out | No | Sprite sheet 6x2 of 256x256 cells, 12 frames (f01-f12), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | N/A | N/A | P2 |
| `ANM-FX-008` | Colour bloom wave (AST-VFX-008) | Colour Bloom district return | a soft radial wave of colour washing outward from the mannequin over the district | 840 | ease-out | No | Sprite sheet 7x2 of 256x256 cells, 14 frames (f01-f14), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | N/A | N/A | P2 |
| `ANM-FX-009` | Ribbon swirl (AST-VFX-009) | Presentation swirl | a curling ribbon trail in the outfit's aura colours | 600 | ease-out | No | Sprite sheet 5x2 of 160x160 cells, 10 frames (f01-f10), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | N/A | N/A | P2 |
| `ANM-FX-010` | Grey drain tendrils (AST-VFX-010) | Grey Season backdrop beat (narrative only, never on player gear) | slow grey thread tendrils curling inward, soft and non-threatening | 480 | ease-out | Yes | Sprite sheet 4x2 of 192x192 cells, 8 frames (f01-f08), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | N/A | N/A | P2 |
| `ANM-FX-011` | Firefly dots (AST-VFX-011) | Firefly tulle and finale ambience | small soft glowing dots drifting upward | 480 | ease-out | Yes | Sprite sheet 4x2 of 128x128 cells, 8 frames (f01-f08), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | N/A | N/A | P2 |
| `ANM-FX-012` | Heart pin glow (AST-VFX-012) | Keepsake placed in the heart socket | a soft golden heart-shaped glow with a stitched outline | 480 | ease-out | No | Sprite sheet 4x2 of 128x128 cells, 8 frames (f01-f08), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | N/A | N/A | P2 |
| `ANM-FX-013` | Sequin trail (AST-VFX-013) | Spark aura discovery trail | a short trail of star-shaped sequin sparkles | 480 | ease-out | No | Sprite sheet 4x2 of 96x96 cells, 8 frames (f01-f08), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | N/A | N/A | P2 |
| `ANM-FX-014` | Feather flutter (AST-VFX-014) | Sky aura discovery trail | three soft feathers swirling upward | 480 | ease-out | No | Sprite sheet 4x2 of 128x128 cells, 8 frames (f01-f08), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | N/A | N/A | P2 |
| `ANM-FX-015` | No-resonance puff (AST-VFX-015) | No-resonance soft response | a tiny gentle puff of pale thread ends parting | 360 | ease-out | No | Sprite sheet 3x2 of 128x128 cells, 6 frames (f01-f06), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | N/A | N/A | P2 |
| `ANM-FX-016` | Fray spark (AST-VFX-016) | Fray (too many auras) soft response | a brief harmless tangle of three coloured threads springing apart | 360 | ease-out | No | Sprite sheet 3x2 of 128x128 cells, 6 frames (f01-f06), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | N/A | N/A | P2 |
| `ANM-FX-017` | Knot loop (AST-VFX-017) | Identical pair soft response | a small neat knot loop tying and untying | 360 | ease-out | No | Sprite sheet 3x2 of 96x96 cells, 6 frames (f01-f06), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | N/A | N/A | P2 |
| `ANM-FX-018` | Gold star burst (AST-VFX-018) | Badge award and milestone | a five-point gold star burst with short rays | 480 | ease-out | No | Sprite sheet 4x2 of 128x128 cells, 8 frames (f01-f08), 60 ms per frame | Skips to final frame on tap where attached to a card | Replaced by a static outline pulse and text where it carries meaning | N/A | N/A | P2 |
| `ANM-END-001` | Present Outfit sequence | Present Outfit pressed with three valid sockets | Timeline: 0-600 ms Mira cheer (ANM-CHAR-003) + mannequin turns; 600-1400 ms outfit art reveals on the dress form (ANM-CHAR-010) with ribbon swirl (ANM-FX-009); 900-1800 ms confetti (ANM-FX-007); 1800-2600 ms customer joy reaction; 2600-3200 ms stamp and card hold, Present Outfit returns to panel | 3200 | ease-in-out | No | UI overlay + outfit art + FX sheets + portrait | Tap/confirm advances to result after 600 ms | Static outfit art + text card + stamp; no confetti or camera push | SFX-GP-017;SFX-GP-018;SFX-GP-019 | HAP-006 | P0 |
| `ANM-END-002` | Colour Bloom sequence | Outfit presented for a commission on a still-grey district | Colour wave (ANM-FX-008) sweeps from the mannequin across the district backdrop; grey flannel ribbons fade; the district stays coloured on the map | 1600 | ease-out | No | Backdrop tint + FX sheet + map state | Tap skips to coloured state | Backdrop swaps to the coloured version with a banner | SFX-GP-013 | HAP-004 | P0 |
| `ANM-END-003` | Chapter finale fashion show | Story commission presented (CMS-01-06, CMS-02-06, CMS-03-06, CMS-04-06) | Extended presentation: slow orbit of the outfit on the dress form, confetti, district colour flood, chapter banner unfurl, customer and supporting portraits react, 3-6 s total, with a 250 ms quiet dip before the fanfare | 4500 | ease-in-out | No | Outfit art + FX sheets + banner + portraits | Tap skips to banner | Static outfit card, chapter banner, text caption, stamp | SFX-GP-018;SFX-GP-019;SFX-UI-009 | HAP-006;HAP-007 | P0 |
| `ANM-END-004` | Restoration reveal | Sparks spent on a restoration | Light sweeps across the restored room vignette (AST-BG-022..028), dust settles, the room lights up and the new materials slide onto the shelf | 2600 | ease-out | No | Room vignette + light sweep + shelf cards | Tap skips to restored | Vignette swaps to restored with a text card | SFX-UI-015;SFX-UI-016 | HAP-004 | P1 |
| `ANM-END-005` | Ending colour flood | Finale beat STB-056 after CMS-04-06 | The Last Collection wardrobe opens; all 24 outfits appear in a row on dress forms; a rainbow of aura threads floods the whole map view; fireflies rise (ANM-FX-011) | 6000 | ease-in-out | No | Full-screen illustrated sequence + FX sheets | Tap advances to the epilogue beat | Static illustrated tableau with text caption | MUS-015 | HAP-007 | P0 |
| `ANM-END-006` | Free Weave discovery | A new recipe is discovered in Free Weave | Same as discovery burst but with a small free-weave ribbon (AST-UI-057) and no Sparks | 720 | ease-out back | No | FX sheets + item card | Tap skips | Static reveal + text | SFX-GP-009 | HAP-003 | P2 |

#### 2.1 Button and control state coverage

Every interactive control uses the shared state set: idle shimmer (`ANM-UI-007`), hover lift (`AST-UI-001-hover` / `AST-UI-002-hover`), focus ring pulse (`ANM-UI-006`), press-down (`ANM-UI-004`, 70 ms, travel = bevel height), release spring-back (`ANM-UI-005`, 160 ms, 6% overshoot), disabled/locked wiggle (`ANM-UI-008`), soft error shake (`ANM-UI-009`), success flash (badge `ANM-UI-017` / stamp `ANM-UI-019`) and toggle/tab/slider states (`ANM-UI-010`, `ANM-UI-011`, `AST-UI-006-pressed`). A button with only a colour change fails delivery; press travel, shadow change and timings are specified in the rows above.

#### 2.2 Ambient layer coverage (2.5D worlds)

Each chapter has four parallax layers (`AST-BG-001..016`), each with its own looping ambient animation `ANM-AMB-001..016`: far (parallax 0.15, 16 s loop), mid (0.40, 14 s), near (0.80, 10 s), foreground (1.20, 12 s, 60% opacity, frame edges only). Studio dust motes (`ANM-AMB-017`) and hanging-thread sway (`ANM-AMB-018`) add quiet life and pause during weaving, modals and reduced motion. Speeds, loop lengths and pause rules are in the rows; ambient motion never crosses the bench centre above 12% opacity.

#### 2.3 Colour-combo animation pairing

The 6-step colour ladder in `reward-map.md` pairs each step with a discovery chime pitch and a VFX sheet: step 1 tick (`ANM-FX-001`, `SFX-GP-004` / `SFX-GP-007-v1`), step 2 discovery pop (`ANM-FX-002`, `SFX-GP-007`), step 3 chain (`ANM-FX-003`, `SFX-GP-008`), step 4 rekindle / socket complete (`ANM-FX-004`, `ANM-FX-012`, `SFX-GP-013`), step 5 present payoff (`ANM-END-001`, `ANM-FX-007`, `SFX-GP-018`), step 6 chapter/finale milestone (`ANM-END-002`, `ANM-END-003`, `ANM-END-005`, `MUS-012` / `MUS-015`).

### 3. Audio direction

- **Mood:** a warm storybook music box in a lamplit attic — felt piano, nylon guitar, celesta, music box, clarinet, violin, cello, small brass, brushed percussion. Chapter 3 thins to muted strings and a single warm line; Chapter 4 returns full and luminous.
- **Tempo range:** 66-118 BPM. Keys: D major as the home key of the theme, G major for the studio, C major for the map, A minor / D minor for the grey season, F major for the attic.
- **Character sound personality:** each character has a short signature motif on one instrument (see `SFX-CHAR-001..024`), no spoken words; the portrait animation and nameplate carry the same identity visually.
- **Intended feeling:** menu = welcome and wonder; studio = calm focus; discovery = bright delight; payoff = proud celebration; afterglow = warm closure; grey season = tender, not frightening.

### 4. SFX register

| Sound ID | Sound name | Target / character | Action or state | Description | Variants | Length (ms) | Pitch range | Priority | Mix group | Sound-off visual substitute |
|---|---|---|---|---|---|---|---|---|---|---|
| `SFX-UI-001` | Primary button tap | Primary buttons | Button activation | warm wooden-brass 'tok' with a tiny chime tail, happy and confident | 3 | 140 | +/-3% | P1 | UI | Pressed state sprite travels 10 px plus the action itself |
| `SFX-UI-002` | Secondary button tap | Secondary buttons / back | Secondary activation | soft felt tap with a small paper rustle, calm | 3 | 120 | +/-3% | P1 | UI | Pressed state sprite travels 8 px |
| `SFX-UI-003` | Icon button tap | Icon buttons | Icon activation | small brass click with a short felt stop, neat | 2 | 90 | +/-3% | P1 | UI | Pressed state sprite travels 6 px |
| `SFX-UI-004` | Toggle on | Toggle switches | Toggle switched on | soft latch click resolving up two notes (G5 to B5) on a muted celesta | 1 | 140 | fixed | P2 | UI | Knob moves right and a check icon appears |
| `SFX-UI-005` | Toggle off | Toggle switches | Toggle switched off | soft latch click resolving down two notes (B5 to G5) on a muted celesta | 1 | 130 | fixed | P2 | UI | Knob moves left and a dash icon appears |
| `SFX-UI-006` | Tab switch | Swatch Book / Gallery tabs | Tab selected | paper card flip with a light finger tap | 2 | 160 | +/-4% | P2 | UI | Underline ribbon slides to the tab and paper brightens |
| `SFX-UI-007` | Popup open | All popups | Popup shown | short paper slide with a soft rising chime (D5), welcoming | 1 | 220 | fixed | P2 | UI | Popup plate rises 24 px |
| `SFX-UI-008` | Popup close | All popups | Popup dismissed | short paper slide down with a soft low chime (A4) | 1 | 180 | fixed | P2 | UI | Popup plate sinks and fades |
| `SFX-UI-009` | Screen whoosh | Screen transitions | Screen change | soft cloth sweep with a breathy air tail, smooth | 1 | 300 | fixed | P2 | UI | Cross-fade with paper wipe |
| `SFX-UI-010` | Locked tap | Locked nodes and controls | Locked element tapped | muted wooden thud with a tiny latch rattle, gentle not scolding | 1 | 160 | fixed | P2 | UI | Lock icon wiggles 3 px and an explanatory text toast |
| `SFX-UI-011` | Soft error knock | Dialogs and blocked actions | Action cannot proceed | gentle wooden double knock (no buzzer, never harsh) | 1 | 220 | fixed | P2 | UI | Gentle 4 px shake plus a cross-stitch icon and text |
| `SFX-UI-012` | Badge earned | Result screen badges | Clean Weave / Unaided badge | felt stamp followed by a bright rising fourth on a music box | 1 | 420 | fixed | P2 | UI | Badge stamp animation and badge icon |
| `SFX-UI-013` | Spark gain | Spark chip and count-up | Sparks awarded (tick per step) | small bright brass tings on a pentatonic ladder (C6 D6 E6 G6 A6), coin-like but not gambling-like | 3 | 180 | +/-2% | P2 | UI | Spark chip pulses and digits count up |
| `SFX-UI-014` | Spark spend | Restoration and decor purchase | Sparks spent | warm brass coin dropped into a wooden tin with a felt settle | 1 | 220 | fixed | P2 | UI | Spark count decreases with a chip pulse |
| `SFX-UI-015` | Reward stamp | Result seal and restoration confirm | Seal stamped | soft wax-seal thump with a warm chime bloom (D5 + A5) | 1 | 380 | fixed | P2 | UI | Stamp press animation |
| `SFX-UI-016` | Commission unlock | Map nodes and rooms | New commission or room unlocked | short music-box arpeggio (D5 F#5 A5 D6) with a ribbon flutter | 1 | 600 | fixed | P2 | UI | Node drop-and-swing animation and lit state |
| `SFX-UI-017` | Consent confirm | Consent screen | Consent choice saved | soft single celesta chime (G5) with a paper tick | 1 | 300 | fixed | P2 | UI | Chosen card shows a stitched check ribbon |
| `SFX-UI-018` | Slider tick | Settings sliders | Slider moved one step | tiny clockwork tick on a felt block | 2 | 60 | +/-4% | P3 | UI | Knob position and value text update |
| `SFX-UI-019` | Hover tick | Desktop hover | Pointer hovers an interactive element | very soft high tick, barely there | 1 | 40 | fixed | P3 | UI | Hover highlight state |
| `SFX-UI-020` | Toast pop | Toast messages | Toast appears | soft paper pop with a tiny chime | 1 | 110 | fixed | P3 | UI | Toast slides in |
| `SFX-GP-001` | Item pickup | Item cards | Card picked up from tray, pin, socket or Swatch Book | fabric swish with a tiny brass lift, tactile and light | 3 | 120 | +/-4% | P1 | SFX | Card lifts 10 px and shows a pale-gold rim |
| `SFX-GP-002` | Item drop on pin | Loom pins and sockets | Card dropped on a valid pin | soft cloth pat with a felt thump and a small warm ping | 3 | 140 | +/-4% | P1 | SFX | Card settles with squash and the pin ring lights in the item aura |
| `SFX-GP-003` | Item snap back | Item cards | Card dropped on an invalid spot | soft cloth boing, playful and harmless | 2 | 180 | +/-4% | P2 | SFX | Card arcs back to its slot |
| `SFX-GP-004` | Pin ring glow | Loom pins | Both pins filled and ready | warm glass hum rising a whole tone (G4 to A4), inviting | 1 | 200 | fixed | P2 | SFX | Pin ring glows in the item aura colour |
| `SFX-GP-005` | Weave start | Loom Bench | Weave pressed with two valid pins | two thread strings plucked together (D4 + A4) with a quick tension rise | 1 | 240 | fixed | P1 | SFX | Threads spin inward and the magic circle appears |
| `SFX-GP-006` | Weave charging loop | Loom Bench | Weave in progress (900 ms) | soft spinning wheel hum with a rising shimmer, 900 ms loop that ends on the result | 1 | 900 | fixed | P1 | SFX | Magic circle and spinning threads loop on the pedestal |
| `SFX-GP-007` | Discovery chime | Result pedestal | A new item is discovered (pentatonic steps 1-5) | music-box note climbing a major pentatonic scale: v1 C5, v2 D5, v3 E5, v4 G5, v5 A5, each with a soft bloom | 5 | 300 | stepwise | P1 | SFX | Discovery burst and item card reveal |
| `SFX-GP-008` | Chain chime | Result pedestal | Consecutive discoveries in one commission (steps 6-8) | higher music-box notes continuing the pentatonic scale: v1 C6, v2 D6, v3 E6, with a brighter sparkle tail | 3 | 300 | stepwise | P1 | SFX | Petal spiral (AST-VFX-003) and bigger halo |
| `SFX-GP-009` | Discovery bloom | Result pedestal | Discovery card lands (payoff pop) | warm major chord bloom (C-E-G-B) with a sparkle shower, 280 ms quiet dip before it | 1 | 700 | fixed | P1 | SFX | Discovery banner sweep and glow |
| `SFX-GP-010` | No-resonance puff | Loom Bench | Valid-kind pair with no recipe | soft air puff with a muted descending thread pluck (E4 to D4), kind and never a buzzer | 3 | 260 | +/-4% | P2 | SFX | Thread puff (AST-VFX-015) and caption 'No pattern yet' |
| `SFX-GP-011` | Fray spring | Loom Bench | Pair with three auras (fray) | three quick tangled thread plucks springing apart (A4 D5 G5), playful | 2 | 240 | +/-3% | P2 | SFX | Fray spark (AST-VFX-016) and caption 'two colours at most' |
| `SFX-GP-012` | Knot loop | Loom Bench | Same item on both pins | soft knot cinch with a small two-note pluck (G4 B4) | 2 | 200 | +/-3% | P2 | SFX | Knot loop (AST-VFX-017) and caption |
| `SFX-GP-013` | Grey rekindle shimmer | Loom Bench and map district | Grey item rekindled by a colour, or a district colour returns | warm rising shimmer with glass harmonica and a soft choir-like pad swell (no words), hopeful | 2 | 900 | fixed | P1 | SFX | Rekindle wave (AST-VFX-004) or district colour wash |
| `SFX-GP-014` | Mannequin socket clip | Mannequin sockets | Item clipped into a valid socket | brass clip snap with a cloth settle and a short approving cello note (D3) | 3 | 140 | +/-3% | P1 | SFX | Socket ring closes with a mint stitched check seam |
| `SFX-GP-015` | Mannequin invalid wobble | Mannequin sockets | Item dropped on a non-matching socket | soft rubbery wobble, gentle, with a muted pluck | 1 | 200 | fixed | P2 | SFX | Socket ring wobbles and shows a cross-stitch; caption explains the aura mismatch |
| `SFX-GP-016` | Heart pin chime | Heart socket | Keepsake placed in the heart socket | small warm bell (A5) with a golden shimmer tail | 1 | 500 | fixed | P2 | SFX | Heart glow (AST-VFX-012) and breathing outline |
| `SFX-GP-017` | Present Outfit press | Hero button | Present Outfit pressed | big ribbon-button thump with a quick thread zip rising in pitch | 1 | 320 | fixed | P1 | SFX | Button press travel plus presentation sequence |
| `SFX-GP-018` | Fashion-show fanfare | Presentation | Outfit reveal (payoff) | warm brass-and-music-box fanfare in D major, four bars, rises to a full chord; 250 ms quiet dip before it | 1 | 3600 | fixed | P1 | SFX | Outfit reveal animation, confetti and colour bloom |
| `SFX-GP-019` | Applause shimmer | Presentation | Outfit reveal tail | soft cloth-and-bell shimmer like a gentle flutter of fans (no recorded crowd, no voices) | 1 | 2200 | fixed | P2 | SFX | Sparkle particles and banner |
| `SFX-GP-020` | Clear bench sweep | Clear Bench | Bench cleared | soft cloth sweep with two felt pats | 2 | 220 | +/-4% | P2 | SFX | Cards slide back to the tray |
| `SFX-GP-021` | Card shuffle | Tray | Tray cards fan in or a card lands in the tray | paper cards fanning with a soft tap | 2 | 200 | +/-4% | P2 | SFX | Card motion visible |
| `SFX-GP-022` | Swatch page flip | Swatch Book | Page flipped or new entry added | notebook page turn with a small ribbon flick | 2 | 240 | +/-4% | P2 | SFX | Page flip animation |
| `SFX-CHAR-001` | Mira motif | Mira (CH-01) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: soft wooden flute two-note hum (C5 to E5) with a breath tail | 2 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-002` | Odette memory motif | Grandma Odette (CH-02) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: music-box three notes (F5 A5 C6) over a glass shimmer, warm and distant | 2 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-003` | Tavi motif | Captain Tavi (CH-03) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: warm clarinet two notes (G4 to B4), a little proud | 2 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-004` | Pip motif | Pip (CH-04) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: toy whistle chirp up and down (D5 F#5 A5), bouncy | 2 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-005` | Elowen motif | Maestro Elowen (CH-05) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: violin warm double-stop (D4 + A4) with a slight vibrato | 2 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-006` | Isolde motif | Queen Isolde (CH-06) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: celesta falling three notes (E5 C5 A4), tender | 2 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-007` | Voss motif | Bennet Voss (CH-07) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: low cello two notes (C3 to G3) with a quiet brass tap, guarded | 2 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-008` | Pell motif | Mr. Pell (CH-08) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: muted posthorn two notes (F4 to A4), friendly | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-009` | Marigold motif | Miss Marigold (CH-09) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: piccolo bright trill (C6 to E6), cheerful | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-010` | Maren motif | Captain Maren (CH-10) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: ship-bell ding with a soft reed A4, breezy | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-011` | Odo motif | Master Odo (CH-11) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: hand-bell with a soft bassoon G4, theatrical | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-012` | Colette motif | Colette (CH-12) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: harp glissando upward (E5 G5 B5), light | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-013` | Vespera motif | Signora Vespera (CH-13) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: glass-voice hum (A4 to C5, no words) with a cloak swish | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-014` | Quill motif | Mayor Quill (CH-14) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: tuba oom-pah two notes (F3 to C4), pompous but jolly | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-015` | Lind motif | Archivist Lind (CH-15) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: quill scratch with a celesta tick (E5), careful | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-016` | Alder motif | Miss Alder (CH-16) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: recorder three notes (G5 B5 D6), encouraging | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-017` | Tomas motif | Tomas (CH-17) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: wooden marimba two notes (D4 to F4), steady | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-018` | Brin motif | Brin (CH-18) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: lantern-glass ting (B5) with a soft flame whoosh | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-019` | Henley motif | Miss Henley (CH-19) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: typewriter-ish tick with a celesta C6, shy | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-020` | Nerissa motif | Nerissa (CH-20) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: glass harmonica swell (E5), soft and round | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-021` | Petrarch motif | Miss Petrarch (CH-21) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: chalk tap with a music-box A5, bright | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-022` | Brine motif | Admiral Brine (CH-22) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: soft low reed (Bb3) with a tiny gullsong harmonic, proud | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-023` | Juna motif | Keeper Juna (CH-23) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: copper coil hum with a small soft spark (E4), brisk | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-024` | Tock motif | Tock (CH-24) | Portrait appears; thank-you on result (v2 for main cast) | signature motif: music-box wind-up with a plink (G5), tinkering | 1 | 700 | +/-1% (fixed pitch) | P2 | Characters | Portrait appear animation plus nameplate |
| `SFX-CHAR-025` | Mira idle hum | Mira (CH-01) | Studio idle | soft breathy flute hum two notes (E5 to G5), content | 2 | 900 | +/-2% | P3 | Characters | Mira idle sprite loop |
| `SFX-CHAR-026` | Mira weave effort | Mira (CH-01) | Weave gesture | breathy flute slide up (G5 to A5) with a thread zip | 2 | 600 | +/-2% | P2 | Characters | Mira weave gesture sheet |
| `SFX-CHAR-027` | Mira present cheer | Mira (CH-01) | Present Outfit | flute skip up (D5 F#5 A5 D6) with a tiny laugh-like flutter (no voice) | 2 | 700 | +/-2% | P2 | Characters | Mira present cheer sheet |
| `SFX-CHAR-028` | Mira thinking tap | Mira (CH-01) | Thinking / Pattern Notes | pencil tap tap with a soft low flute note (D5) | 2 | 500 | +/-2% | P3 | Characters | Mira thinking tap sheet |
| `SFX-CHAR-029` | Portrait appear | All portraits | Portrait slides in | paper tab flip with a soft chime (G5) | 2 | 220 | +/-3% | P2 | Characters | Portrait slide-in |
| `SFX-CHAR-030` | Portrait happy | All portraits | Customer joy reaction | bright chime with a sparkle sprinkle (A5 to D6) | 2 | 420 | +/-2% | P2 | Characters | Portrait joy expression and sparkles |
| `SFX-CHAR-031` | Portrait touched | All portraits | Emotional beat close | warm cello swell (F3 to A3) with a single bell note (C5) | 2 | 700 | +/-1% | P2 | Characters | Portrait touched expression and warm glow |
| `SFX-CHAR-032` | Greeting / goodbye | All portraits | Brief open or exit | two-note welcome on celesta (G5 to E5) with a paper rustle | 2 | 320 | +/-3% | P3 | Characters | Portrait appear or exit |
| `SFX-AMB-001` | Attic rain on skylight loop | Chapter 1 ambience | Studio scene Ch1 | gentle rain pattering on a glass skylight with occasional soft drips, cosy | 1 | 32000 | fixed | P3 | Ambience | Rain streaks on the skylight layer |
| `SFX-AMB-002` | Studio room tone loop | Studio ambience | Studio scene idle | warm quiet room tone with a clock tick and a faint thread spool creak | 1 | 24000 | fixed | P3 | Ambience | Dust motes and lamp glow |
| `SFX-AMB-003` | Boutique Row evening loop | Chapter 2 ambience | Studio scene Ch2 | distant evening street murmur (no voices, soft bells and a far music-box phrase), lively but calm | 1 | 28000 | fixed | P3 | Ambience | Lamp glow and bunting sway |
| `SFX-AMB-004` | Evenhem Plaza wind loop | Chapter 3 ambience | Studio scene Ch3 | low wind over grey stone with a distant steady loom hum, restrained and sad but not scary | 1 | 30000 | fixed | P3 | Ambience | Grey ribbon drift |
| `SFX-AMB-005` | Palace attic night loop | Chapter 4 ambience | Studio scene Ch4 | night breeze through a skylight with faint far chimes and firefly sparkles | 1 | 32000 | fixed | P3 | Ambience | Firefly glow and mobile sway |
| `SFX-AMB-006` | Sewing machine hum loop | Story vignettes | Memory Page with a sewing scene | old treadle sewing machine purr, warm and rhythmic | 1 | 8000 | fixed | P3 | Ambience | Thread-line animation in the vignette |

Pitch and variation rules follow `references/game-feel-and-reward.md`: discovery chimes climb the major pentatonic scale C5-D5-E5-G5-A5-C6-D6-E6 across a discovery chain (up to two octaves) and reset when the chain ends; repeated actions use 3-5 variants with 2-4% random pitch variation; a 150-300 ms quiet dip is inserted before each payoff (`SFX-GP-009` and `SFX-GP-018`).

### 5. Music system

| Music ID | Track / layer | When it plays | Mood | Tempo (BPM) | Key | Length (s) | Loop points | Fade in / out (ms) | Stems (outputs) |
|---|---|---|---|---|---|---|---|---|---|
| `MUS-001` | Threads of Memory (Main Theme) | Main menu | hopeful, nostalgic, gentle wonder | 92 | D major | 96 | 0:08-1:36 | 800 / 600 | full: full mix |
| `MUS-002` | Studio Morning - base | Studio gameplay base layer (Ch1, Ch2, Free Weave) | calm, focused, warm | 84 | G major | 64 | 0:00-1:04 | 700 / 500 | base: nylon guitar arpeggio, felt piano pad, soft brushed shaker |
| `MUS-003` | Studio Weave - flow layer | Studio gameplay: enters while weaving and during discovery chains, exits after 6 s of calm | curious, alert, flowing | 84 | G major | 32 | 0:00-0:32 | 400 / 500 | flow: pizzicato strings, soft hand-percussion, celesta answers |
| `MUS-004` | Studio Bloom - discovery layer | Studio gameplay: enters for 12 s after each discovery | delighted, bright | 84 | G major | 24 | 0:00-0:24 | 200 / 900 | bloom: music-box counter melody and warm string swell |
| `MUS-005` | Veloria Map | Studio Map | storybook journey, gentle momentum | 90 | C major | 72 | 0:00-1:12 | 700 / 500 | full: full mix |
| `MUS-006` | Chapter 1 - Grandma's Attic | Memory Page beats in Chapter 1 | tender memory, music-box intimacy | 76 | D major | 80 | 0:00-1:20 | 600 / 600 | base: felt piano and warm strings; musicbox: music-box melody layer |
| `MUS-007` | Chapter 2 - Boutique Row Waltz | Studio base layer and Memory Pages in Chapter 2 | lively, elegant, 3/4 lilt | 102 | A major | 72 | 0:00-1:12 | 600 / 500 | full: full mix |
| `MUS-008` | Chapter 3 - Evenhem Elegy | Studio base layer in Chapter 3 | grey, restrained, a spark of warmth underneath | 70 | D minor | 72 | 0:00-1:12 | 800 / 600 | full: full mix |
| `MUS-009` | Chapter 4 - The Last Collection | Studio base layer in Chapter 4 | luminous, hushed, full of memory | 82 | F major | 80 | 0:00-1:20 | 700 / 600 | full: full mix |
| `MUS-010` | Memory Page | Story beats on the Memory Page screen | intimate, timeless | 66 | G major | 60 | 0:00-1:00 | 500 / 500 | full: solo music box and soft pad |
| `MUS-011` | Runway | Standard presentation (outfit reveal) | bright, celebratory, striding | 110 | D major | 24 | 0:00-0:24 | 150 / 400 | full: full mix |
| `MUS-012` | Runway Finale | Story commission presentation | triumphant, heart-full | 118 | D major | 40 | one-shot 0:00-0:40 | 150 / 800 | base: orchestral bed with music box lead; fanfare: brass fanfare over the reveal |
| `MUS-013` | Discovery Sting | Commission complete title card and big discoveries | bright reward | free | D major | 4 | one-shot | 0 / 300 | full: music-box run with warm chord |
| `MUS-014` | Chapter Milestone Sting | Chapter complete banner | proud, warm, resolved | free | D major | 6 | one-shot | 0 / 500 | full: brass and music-box cadence |
| `MUS-015` | Every Thread a Story (Ending Theme) | Ending and epilogue | hopeful, full, a happy goodbye | 88 | D major | 110 | tail loops 0:36-1:50 | 800 / 1200 | base: full ensemble; threads: music-box and bell counter melody layer |
| `MUS-016` | Restored Studio (Post-game) | Post-game studio, Free Weave, map after the finale | contented, golden-hour calm | 88 | G major | 72 | 0:00-1:12 | 700 / 600 | full: full mix |

**Adaptive studio music:** `MUS-002` (base) always plays in the studio; `MUS-003` (flow layer) fades in 400 ms when weaving starts and during discovery chains, and fades out after 6 s without a weave; `MUS-004` (bloom layer) fades in 200 ms for 12 s after each discovery. Layers are beat-locked (84 BPM, G major, 32/24 s multiples of 8 bars) so they can enter and leave on bar boundaries. Chapter 3 uses `MUS-008`; Chapter 4 uses `MUS-009`; post-game uses `MUS-016`.
**Transitions:** menu to map 600 ms crossfade; map to brief 500 ms; brief to studio 400 ms; studio to presentation 150 ms cut into `MUS-011`/`MUS-012`; win stinger `MUS-013` over a −6 dB ducked music bus; chapter complete `MUS-014`; ending `MUS-015`.
**Silence rules:** 250 ms quiet dip before the presentation fanfare (`SFX-GP-018`) and before the discovery bloom (`SFX-GP-009`).
**Pause behaviour:** music ducks −12 dB in Pause and Settings; audio focus loss (call, app switch, tab blur) fades music to 0 over 150 ms and resumes over 300 ms.

### 6. Mixing, technical and sound-off

- **Mixer groups:** Master, Music, SFX, UI, Characters, Ambience. Default levels: Music −4 dB, SFX 0 dB, UI −3 dB, Characters −2 dB, Ambience −12 dB. Player sliders: Master, Music, SFX.
- **Loudness target:** −16 LUFS integrated, peaks below −1 dBTP (ASM; verify per platform). Music bus sits at −14 LUFS under SFX.
- **Ducking:** music dips −6 dB under presentation fanfares and chapter stings (attack 60 ms, release 400 ms).
- **Voice limit and priority:** max 12 simultaneous SFX; priority P0 > P1 > P2 > P3; steal lowest priority, then oldest; discovery chimes and fanfares never stolen.
- **Pitch variation and anti-repetition:** variants rotate without immediate repeat; pitch variation per the register.
- **Formats and import:** 48 kHz masters, mono SFX, stereo music; Ogg Vorbis quality 6 in builds; loops carry metadata; music streamed, SFX loaded in small banks per screen; SFX pool of 16 AudioSources.
- **Audio focus handling:** calls, notifications, app background and web tab switches duck or mute and restore safely; audio unlocks on the first tap.
- **Sound-off mode:** the whole game is completable with sound off. Every critical cue has a visual substitute listed in the SFX register: discovery = banner + card + glow; no-resonance/fray/knot = VFX plus caption text; chimes = badge/stamp + count-up; presentation = outfit art + confetti + banner; ambient layers are visual-only. Subtitles and captions are always available for story beats (`SCR-STORY-01`).

### 7. Haptics map

| Haptic ID | Event | Pattern | Strength | Platform support | Off switch |
|---|---|---|---|---|---|
| `HAP-001` | Button press, item pickup, spark gain | single light tap | Light | Mobile + gamepad rumble | Settings toggle 'Haptics' (default on) |
| `HAP-002` | Pin drop, mannequin clip, node unlock | two light taps 40 ms apart | Light | Mobile + gamepad rumble | Settings toggle 'Haptics' (default on) |
| `HAP-003` | Discovery burst | medium 20 ms pulse | Medium | Mobile + gamepad rumble | Settings toggle 'Haptics' (default on) |
| `HAP-004` | Grey rekindle, colour bloom, restoration reveal | medium 25 ms pulse that rises slightly | Medium | Mobile + gamepad rumble | Settings toggle 'Haptics' (default on) |
| `HAP-005` | Badge award, ribbon stamp | medium 20 ms pulse then a light tick | Medium | Mobile + gamepad rumble | Settings toggle 'Haptics' (default on) |
| `HAP-006` | Present Outfit success (light - medium - light, 40 ms) | light, medium, light pattern | Medium | Mobile + gamepad rumble | Settings toggle 'Haptics' (default on) |
| `HAP-007` | Chapter finale and ending milestone | double medium pulse 120 ms apart | Medium | Mobile + gamepad rumble | Settings toggle 'Haptics' (default on) |

Haptics are optional and never the only feedback; the Haptics toggle is independent in Settings.

### 8. Audio asset list and acceptance criteria

- Audio outputs: 80 SFX bases (125 variants) and 16 music cues (19 outputs). Every output has a prompt row in `asset-engine.md` (Batch 8 and Batch 9); fonts and procedural animations are source-only.
- Licences: all sound and music are original commissions or original generated work for WaterWheelSite; no third-party sample libraries without a licence record (`release-legal.md`).

**Acceptance checklist**

- [x] Every animation and sound ID has a trigger, duration/timing, priority and sound-off or reduced-motion substitute.
- [x] Every category that exists (screens, buttons, objects, characters, win/fail, tutorial, ambient layers) has real `ANM` IDs with the required columns.
- [x] Buttons have the full state animation set with exact ms timings and depth travel.
- [x] Every background and foreground layer has an ambient loop ID.
- [x] Every colour-combo step has its animation and pitch pairing.
- [x] Music layers, triggers, transitions, mixer groups, ducking, voice limit and mute are set.
- [x] Loudness target and per-platform verification are stated.
- [x] Reduced-motion alternatives, photosensitivity limits and the sound-off path are complete.
- [x] Haptics have a map, toggle and non-haptic fallback.
- [x] Licences are recorded for every sound, track and font (see `release-legal.md`).

**Compliance note:** all IDs are generated from the specs and cross-checked by `tools/validate_package.py`; 113 animations, 80 SFX bases, 16 music cues and 7 haptic patterns.

## 12. Technical plan (Unity)

## Technical Plan — Fashion Studio Merge: The Threads of Memory

Owner: Unity lead. General engineering principles live in `references/unity-production-standards.md`; dimension rules in `references/dimension-and-camera-guide.md`; test design in `test-notes.md`; measurable accessibility in `accessibility-localization.md`. Every number is an `ASM` starting value until profiled on target hardware. This is a design and implementation plan, **not** a claim that a Unity project or build exists.

### 1. Technical baseline

| Item | Decision | Exact version or rule | Reason | Owner |
|---|---|---|---|---|
| Unity version | Unity 6 LTS | 6000.0 LTS (record exact patch at project start; verify current LTS) | Stability, 2D tooling | Unity lead |
| Render pipeline | URP with 2D Renderer | URP 17.x bundled with Unity 6 LTS | 2D lights, sprites, performance | Unity lead |
| Scripting backend | IL2CPP | Android arm64 + armv7, iOS arm64, Windows x64, macOS universal | Performance, store requirements | Unity lead |
| Minimum OS | Android 8.0 (API 26); iOS 15; Windows 10 64-bit; macOS 11 | verify current store requirements (`POL-003`, `POL-005`, `POL-007`) | Market coverage | Producer |
| Input | Unity Input System | 1.8.x | Touch, mouse, keyboard, controller parity via input intents (`GAME-INPUT-09`) | Unity lead |
| UI text | TextMeshPro (UGUI) | bundled with Unity 6 | Crisp text, keyed strings, 150% scaling | UI developer |
| 2D tools | Sprite Renderer, 2D sorting layers, Canvas UI, Timeline-free custom tween driver | no Tilemap, no 2D physics | Pure UI/2D presentation; no physics | Unity lead |
| Data format | ScriptableObjects generated from JSON (`data/catalog.json`, `data/commissions.json`) | schema `fsm-catalog/1`, `fsm-commission/1` | Single validated source of truth (`GAME-CONTENT-21`) | Content developer |
| Save format | JSON (`save.json` + `save.bak`) | `fsm-save/1` with migration chain | Human-readable, atomic, testable | Unity lead |
| Testing | Unity Test Framework | EditMode + PlayMode; org smoke templates `ORG-03` adapted | Regression + data replay | QA |
| Localization | Keyed string table (`strings/*.json`) loaded by `GAME-LOCALE-17`; Unity Localization optional adapter | English launch | No baked text; expansion tested | UI developer |
| Audio | Unity AudioSource + mixer groups; 16-source SFX pool; streamed music | Ogg Vorbis | Simple, offline-safe | Audio developer |
| Assets | Addressables (local groups per chapter + shared UI) | 1.21.x bundled | Memory control on mobile | Unity lead |
| Version control | Git + Git LFS for art/audio masters; repo `WaterWheelSite/fashion-studio-merge` | docs + tools in git; Unity project at `unity/` at M1 | Team workflow | Producer |

**Vendor naming:** no ad SDK, network or mediation vendor is named because none is used. Analytics, consent, crash reporting and platform services sit behind abstract interfaces (`GAME-ANALYTICS-18`, `GAME-CONSENT-19`, error handler) and are no-ops when unavailable; the game runs fully offline.

### 2. Architecture, scenes and assemblies

- **Assemblies:** `FSM.Domain` (aura sets, Weave Law, socket matching, economy ledger — no UnityEngine references except plain types), `FSM.Application` (commission flow, hint engine, discovery ledger, tutorial, presentation controller), `FSM.Infrastructure` (save, content loader, analytics/consent adapters, localization, settings), `FSM.Presentation` (MonoBehaviours, UI, animation/VFX driver, camera, audio), `FSM.Content` (ScriptableObjects + JSON importers/validators), `FSM.Tests.EditMode`, `FSM.Tests.PlayMode`, `FSM.Editor` (content importer, build checks).
- **Dependency direction:** Presentation → Application → Domain; Infrastructure implements interfaces defined in Domain/Application; Domain never references Presentation, UI, sprites or platform APIs (`references/unity-production-standards.md`).
- **Scenes:** `Persistent` (services, UI root, audio, save) + additive `Boot`, `MainMenu`, `Map`, `Studio`. Loading thresholds: show spinner if a load exceeds 200 ms; unload previous additive scene after 2 frames.
- **Content pipeline:** `tools/build_data.py` exports JSON from `tools/fsm_data.py`; a Unity editor importer converts JSON to ScriptableObjects and runs the same checks as `tools/verify_game_data.py`; a failed import fails the build (CI).
- **No per-frame allocations in hot paths:** card drag uses pooled UI objects and cached transforms; string formatting only on value change; particle systems pooled per VFX sheet.

### 3. Key systems

| System | Responsibilities | Interface / events | Failure and offline behaviour | Test hooks |
|---|---|---|---|---|
| Input (`GAME-INPUT-09`) | Touch/mouse/keyboard/controller → intents (pick up, drag, drop, activate, back, focus) | `IInputIntents` events `OnPickUp`, `OnDrag`, `OnDrop(target)`, `OnTap`, `OnFocusMove`, `OnBack` | Works offline; ignores extra pointers; cancels drag on focus loss | `TC-GP-012`, `TC-GP-016`, `TC-PLT-*`; PlayMode input simulation |
| Content loader (`GAME-CONTENT-21`) | Load `catalog.json` + `commissions.json`, validate IDs/invariants at import and boot | `LoadAll()`, `Validate() -> errors` | Validation failure → `SCR-ERROR-01` with plain message; no partial load | `TC-DAT-001..005`; EditMode replay of 69 recipes + 24 commissions |
| Weave rules (`GAME-WEAVE-01`, `GAME-RECIPE-02`) | Aura set union, shape table, recipe lookup, knot/fray/no-resonance classification | `TryWeave(itemA, itemB) -> WeaveResult` | Pure functions, cannot fail offline | EditMode unit tests mirroring `tools/verify_game_data.py` (2,305 checks) |
| Commission flow (`GAME-COMMISSION-03`, `GAME-SOCKET-04`) | Brief → weave → mannequin → present → result; socket matching; commission state | `StartCommission`, `OnDiscovery`, `Match(socket,item)`, `CanPresent`, `Present` | State saved after every action; resumes after kill | `TC-GP-001..011`, `TC-GP-017`; PlayMode flow tests |
| Discovery ledger (`GAME-DISCOVERY-06`) | 143-item discovery flags, first-time detection, recipe cards | `Discover(itemId) -> bool`, `IsDiscovered`, `RecipesKnown` | Persisted in save; rebuildable from recipe results | `TC-ECN-003`, `TC-SAV-*` |
| Economy (`GAME-ECONOMY-07`, `GAME-RESTORE-08`) | Spark balance, awards, spends, caps, idempotent first-clear claims; restorations in fixed order; décor after RST-07 | `AwardCommission(cmsId) -> Breakdown`, `Spend(cost) -> bool`, `Restore(rstId)`, `BuyDecor(decId)` | Balance clamped `[0, 9999]`; no network | `TC-ECN-001..008`; EditMode ledger tests match `tools/simulate_economy.py` |
| Save (`GAME-SAVE-14`) | Versioned JSON save, atomic write, backup, migration, recovery | `Load()`, `Save()`, `Migrate(fromVersion)`, `RecoverFromBackup()` | Corrupt main file → load backup; both corrupt → fresh save with notice | `TC-SAV-001..006`; adapted `ORG-03` `SaveRoundTripTests.cs` |
| Audio manager (`GAME-AUDIO-13`) | Mixer groups, music layers on bar boundaries, ducking, focus handling, haptics | `PlaySfx(id)`, `SetLayer(musicId,on)`, `Duck(ms)`, `SetHaptics(bool)` | Missing clip → silent with log; never blocks gameplay | `TC-AUD-001..006` |
| Analytics wrapper (`GAME-ANALYTICS-18`) | 34-event schema, consent gating, capped offline queue (200), dedupe | `Track(eventId, params)`, `SetConsent(bool)`, `Flush()` | No-op until consent; queue drops oldest at cap; never blocks | `TC-ANL-001..006`; recorder adapter double |
| Consent (`GAME-CONSENT-19`) | First-launch equal-prominence choice, withdrawal, persistence | `GetStatus()`, `SetChoice(bool)`, `Withdraw()` | Default off; rejecting keeps everything playable | `TC-ANL-002`, `TC-ANL-003` |
| Localization (`GAME-LOCALE-17`) | Keyed string lookup, font fallback, 150% text | `Get(key,args)`, `SetLanguage(code)` | Missing key → visible `[key]` in dev, English fallback in release + log | `TC-A11Y-007`, `TC-A11Y-008` |
| UI manager (`GAME-UI-10`, `GAME-UI-11`) | Screen stack, popup stack, back handling, 300 ms debounce, focus | `Push(screen)`, `Pop()`, `ShowPopup(id)`, `OnBack()` | Popups never block recovery; back always resolvable | `TC-UI-001..010` |
| Animation/VFX driver (`GAME-ANIM-12`) | 113 ANM definitions: sheet player + tweens; reduced-motion switches | `Play(animId)`, `Skip(animId)`, `SetReducedMotion(bool)` | Missing sheet → instant final state; animation never gates rules | `TC-ANI-001..006` |
| Presentation (`GAME-PRESENT-23`) | Outfit reveal, colour bloom, finale show timelines with skip | `PlayPresentation(cmsId)`, `Skip()` | Skip jumps to committed end state | `TC-GP-013`, `TC-ANI-004` |
| Map (`GAME-MAP-24`) | Node states, district colour, restoration nodes, Free Weave entry | `Refresh()`, `FocusNode(id)`, `OnNodeSelected(id)` | Derived from save; rebuilds on load | `TC-UI-003`, `TC-ECN-006` |
| Tutorial (`GAME-TUTORIAL-15`) | 14 steps for CMS-01-01, skip/replay, persistence | `StartTutorial()`, `OnStepComplete()`, `Skip()`, `Replay()` | Resumes at saved step; skipped flag persists | `TC-TUT-001..006` |
| Story player (`GAME-STORY-16`) | 57 skippable beats, Memory Page overlay, replay archive | `PlayBeat(stbId)`, `Skip()`, `ReplayBeat(stbId)` | Missing key → English fallback; no beat blocks progress | `TC-DAT-003`, `TC-UI-002` |
| Accessibility settings (`GAME-ACCESS-25`) | Reduced motion, high contrast, colour-blind palette, text 150%, captions, haptics | `Get/Set`, `Apply()` | Applied at boot from save; defaults safe | `TC-A11Y-001..010` |
| Error handler | Sanitized logs, friendly `SCR-ERROR-01`, retry | `Report(area, code, recoverable)` | Never exposes raw errors or PII; logs stay local | `TC-UI-010`, `TC-REL-*` |
| Config / flags (`GAME-DIAG-26` dev only) | Local feature flags for QA builds (skip tutorial, jump to commission) | Dev-only `QA_DEBUG` symbol | Compiled out of release builds | `TC-REL-001` (strip proof) |
| Ad system | `N/A — no ads (premium)` | — | — | — |
| IAP system | `N/A — no purchases (premium)` | — | — | — |
| Notification system | `N/A — no notifications (premium)` | — | — | — |
| Crash reporting | Optional, consent-gated, sanitized local file only | `ReportCrash(sanitized)` | Local only; exported only if analytics consent is on | `TC-ANL-004` |

### 4. Save system

- **Saved data:** `schemaVersion`, `chaptersUnlocked`, `commissionsCompleted` (with per-commission record: `completedOnce`, `softResponses`, `hintsUsed`, `cleanWeave`, `unaided`, `firstClearPaid`), `discoveredItems` (set), `discoveredRecipes` (derived), `outfitsFound` (set), `sparks` (balance), `restorations` (ordered set), `decorOwned` (set), `beatsSeen`, `beatsSkipped`, `tutorialComplete`, `tutorialSkipped`, `tutorialStep`, `freeWeaveUnlocked`, `endingSeen`, `settings` (music, sfx, haptics, reducedMotion, highContrast, colourBlindPatterns, textScale, captions), `consent` (`analyticsChoice`, `consentVersion`, `decidedAt`), `analyticsQueue` (capped 200), `pendingResult` (for kill during result), `lastScreen`, `playTimeSeconds`.
- **When saved:** after every discovery, socket placement, present, result settle, restoration, décor purchase, setting change, story beat seen, consent change, pause, and on application pause/background. Writes are debounced to at most one per 250 ms; the backgrounding flush is immediate.
- **Atomic write:** serialize to `save.json.tmp` → flush → replace `save.json` → copy previous good `save.json` to `save.bak`. Max size 256 KB (`ASM`). On load: try `save.json`; on parse/validate failure try `save.bak`; if both fail, start fresh and show a calm toast ("Your studio was restored to a fresh start - nothing to worry about").
- **Validation on load:** clamp `sparks` to `[0, 9999]`, filter sets to known IDs, enforce restoration prefix order, drop unknown fields; a repaired save is rewritten.
- **Version and migration chain:** `schemaVersion` integer, currently `1`. Migration example for a future `2` that splits `cleanWeave` into a record: `Migrate1to2(json)` maps old boolean fields into the per-commission record and sets `schemaVersion = 2`; every migration is a pure function covered by a fixture (`TC-SAV-005`). Migration runs in order `1→2→3…` and the pre-migration file is kept as `save.bak`.
- **Clock manipulation:** no timers, streaks, daily rewards or offline earnings exist; `decidedAt`/timestamps are informational only and never gate a rule. Moving the device clock changes nothing in the economy or unlocks.
- **Offline / reinstall:** all progress is local. Reinstall starts fresh unless the platform's automatic app-data backup restores the file (Android auto-backup / iOS device backup); there is no cloud save and no account. Settings → Reset progress lets the player start over deliberately.
- **Save tests (`TC-SAV-001..006`):** kill mid-write (tmp left behind → old save intact), storage full (write fails → error popup, backup untouched), corrupted main file (backup loads), rapid saves (debounce), migration fixtures, reinstall.

### 5. Determinism and repeatability

- **Physics:** `N/A — deterministic rules only.` There is no physics engine use; all outcomes (Weave Law, sockets, economy) are pure deterministic functions of data and state.
- **Replay-safe:** the rules layer consumes only item IDs and commission IDs. `tools/verify_game_data.py` is an independent Python reference implementation of the same rules; the EditMode test `TC-GP-024` replays all 24 canonical paths through the Unity domain and must produce the same results (100 repeated runs on the dev machine and one device class, `ASM-022`).
- **Randomness:** none in gameplay. SFX pitch variation uses a local audio-only RNG seeded per session; it never touches rules or saves.
- **Stuck/edge detection:** none needed; any state is recoverable with Clear Bench and free hints.

### 6. Performance budgets

| Metric | Low-end Android (ASM) | Mid Android | High Android | Desktop (Windows/macOS) | Notes |
|---|---|---|---|---|---|
| Target FPS | 60 target, never below 30 | 60 | 60 | 60 | Validate on real devices |
| Draw calls (studio screen) | ≤ 120 | ≤ 120 | ≤ 120 | ≤ 120 | UI batching + sprite atlases |
| Working memory | ≤ 700 MB | ≤ 900 MB | ≤ 1.0 GB | ≤ 1.2 GB | Addressables chapter groups |
| Initial download / build size | ≤ 350 MB | ≤ 350 MB | ≤ 350 MB | ≤ 600 MB | Verify store limits with POL rows |
| Cold start to menu | ≤ 4 s | ≤ 3 s | ≤ 2.5 s | ≤ 2 s | From splash to interactive menu |
| Screen change (studio ↔ map) | ≤ 1.0 s | ≤ 0.8 s | ≤ 0.6 s | ≤ 0.5 s | Local additive loads |
| Commission resume (Continue) | ≤ 1.0 s | ≤ 0.8 s | ≤ 0.6 s | ≤ 0.5 s | Restart target from `mechanics.md` §3.7 |
| GC allocation per frame in gameplay | ≤ 0.5 KB | ≤ 0.5 KB | ≤ 0.5 KB | ≤ 0.5 KB | No per-frame allocations in drag/weave paths |
| Texture memory in studio | ≤ 180 MB | ≤ 260 MB | ≤ 320 MB | ≤ 420 MB | Current chapter layers + shared UI + item atlas |
| Audio memory | ≤ 60 MB | ≤ 60 MB | ≤ 60 MB | ≤ 80 MB | Streamed music, pooled SFX |
| 30-minute soak | no leaks, stable FPS ±10%, memory stable | same | same | same | Required before release |

Battery/heat check: 30-minute session on low-end Android with battery temperature rise ≤ 8 °C and no thermal throttle below 30 FPS (`ASM`). Memory-warning handling: unload inactive chapter groups on `OnLowMemory`, release item atlas when the Swatch Book closes. Desktop context: window resize handled by Canvas scaler; no WebGL target.

### 7. Platform adaptation

| Platform | Build format and size rule | Session expectation | Features trimmed | Input | Ad flow differences | Save / lifecycle notes |
|---|---|---|---|---|---|---|
| Android (landscape) | AAB via Play, arm64 + armv7, ≤ 350 MB base (ASM), App Bundle; verify Play limits (`POL-004`) | 15-45 min | none | touch | no ads | Back opens Pause; low-memory kill → resume from save; auto-backup allowed; Android 8.0+ |
| iOS (landscape) | IPA via App Store, arm64, ≤ 350 MB (ASM); verify App Store rules (`POL-001`, `POL-002`) | 15-45 min | none | touch | no ads | swipe/home background saves; safe-area/notch insets; iOS 15+ |
| Windows (Steam) | x64 IL2CPP build via Steam; verify Steam review and content survey (`POL-008`, `POL-009`) | 30-60 min | none | mouse + keyboard | no ads | Alt+F4 loses nothing (save per action); windowed/fullscreen toggle |
| macOS | universal (Intel + Apple silicon) build, notarized; verify Gatekeeper rules (`POL-010`) | 30-60 min | none | mouse + keyboard | no ads | Cmd+Q saves on application quit |

Lifecycle notes for all platforms: audio focus loss fades music in 150 ms and restores in 300 ms; there are no timers, so backgrounding never punishes the player; rotation is locked to landscape on phones.

### 8. Build, CI, release and rollback

- **Versioning:** semantic `MAJOR.MINOR.PATCH` + build number (`1.0.0+NNN`); build profiles `Dev`, `QA`, `Store`.
- **Reproducible build steps:** (1) checkout with LFS; (2) `python tools/verify_game_data.py` and `python tools/validate_package.py`; (3) Unity batchmode import + ScriptableObject conversion + content validation; (4) EditMode tests; (5) PlayMode smoke (boot, tutorial step 1-3, weave discovery, present, save round-trip, restore from backup); (6) build per platform; (7) size check vs budgets; (8) upload artifact to the internal release store.
- **Artifact naming:** `FSM_<version>_<platform>_<build>.{aab,ipa,exe,zip}`; artefacts kept per build number.
- **CI pipeline:** runs on every push and nightly; gates on data verifier, package validator, EditMode tests, PlayMode smoke, build size check.
- **Rollback:** store releases are kept one version back; a bad content change is reverted in git and the previous build resubmitted (no remote content delivery exists). Hotfix policy: crash or save-corruption P0 → same-week patch.
- **QA-only debug/cheat menu (`GAME-DIAG-26`, `QA_DEBUG` symbol):** unlock all commissions, set chapter, grant 500 Sparks, jump to commissioning, toggle reduced motion, show FPS/memory overlay, fill Swatch Book, skip presentation, simulate save corruption. Access gate: `Debug.isDebugBuild && QA_DEBUG` only; CI strips the symbol from `Store` builds and `TC-REL-001` checks that no cheat symbol is present in the release binary (IL2CPP symbol scan + a manual menu tap sequence that does nothing in release).

### 9. Coding standards and hygiene

- C# 9, nullable reference types on, one public class per file, `FSM.*` namespaces; no `static` mutable state outside the service root; `ScriptableObject`s only under `Assets/Data`.
- No magic numbers: tuning values live in `FSM.Content` data or a single `Constants` class where the package specifies them.
- Logging: `Log.Info` dev only; `Log.Warn`/`Log.Error` sanitized; never log personal data, file paths or tokens.
- Git: short-lived feature branches, conventional commits, PR review by one other developer; architecture decisions recorded in `registers/decision-log.md`; large binaries in LFS.
- Third-party packages: Unity Input System, URP, TextMeshPro, Addressables, Test Framework (all Unity licences), plus two OFL fonts; recorded in the licence register (`release-legal.md`). No ads, analytics or purchase SDK.

### 10. Technical acceptance checklist

- [x] Unity version, render pipeline, packages and reproducible build steps are recorded (§1, §8).
- [x] Every system has responsibility, interface, failure/offline behaviour and test hook (§3).
- [x] Ads, purchases, analytics, consent and notifications are behind interfaces that work offline; core gameplay never depends on them (§3; ads/IAP/notifications N/A by design).
- [x] Save is atomic with backup, version number and migration; clock manipulation handled (§4).
- [x] Determinism approach is honest and testable (`N/A — deterministic rules only`, mirrored by the Python reference and a 100-repeat replay test; §5).
- [x] Performance budgets include 60 FPS target / 30 FPS floor, memory, load time, build size and a 30-minute soak test (§6).
- [x] Platform adaptation table covers every target platform; policy entries exist (`POL-001..POL-014`).
- [x] Debug/cheat menu is listed and proved stripped from release (`TC-REL-001`; build plan §8).
- [x] Multiplayer is not requested and not designed (no network code).

**Compliance note:** technical verification is `HOLD — verification pending` until a Unity project exists, CI runs and device profiling is done (`OQ-010`, `OQ-015`); nothing in this plan claims a build result.

## 13. Accessibility and localization

## Accessibility and Localization — Fashion Studio Merge: The Threads of Memory

Owner: UI/accessibility lead. This file owns the measurable accessibility and localization rules; UI layout references it (`screens-and-ui.md`), animation/audio follow its motion, flash, sound-off and haptic rules (`animation-audio.md`), and the ethics audit checks it (`EQ-19`). Target: **WCAG 2.2 AA** for UI plus platform accessibility guidance. Contrast ratios below are measured by `tools/check_contrast.py` against the tokens in `screens-and-ui.md` §5.

### 1. Accessibility requirements

| Area | Requirement | Measurement / acceptance |
|---|---|---|
| Colour and contrast | Normal text ≥ **4.5:1**; large text and essential UI ≥ **3:1**; colour is never the only signal | Measured pairs (PASS): ink #2A2418 on paper #F6EEDC **13.33:1**; ink-soft #5B5244 on paper **6.65:1**; cream #F6EEDC on navy #26324A **11.10:1**; cream-soft #C3CDDF on navy **8.01:1**; cream on dark wood #5E3B24 **8.55:1**; ink on brass primary #C99A3B **5.99:1** (highlight #F0C96A **9.73:1**); cream on secondary slate #2F3E5C **9.26:1**; white on accent-deep #A63D72 **5.95:1**; white on teal-deep #146C68 **6.22:1**; white on success-deep #237046 **6.04:1**; ink on warning #C98A1B **5.23:1**; white on error #B23A3A **5.90:1**; focus ring #FFE9A8 vs navy **10.67:1** with dark contour #22303F vs paper **11.64:1**; disabled #9AA3B2 on navy **5.04:1**. Aura chip labels: SKY 5.03:1 (ink #1D1A06), EMBER 5.45:1, BLOOM 4.57:1, TIDE 4.95:1, MELODY 6.50:1, CROWN 4.99:1, SPARK 9.42:1 (ink #2A2208), GREY 5.43:1 (ink #1D1A06). Aura chips always sit on a cream card with the 4 px contour, so chip boundaries never rely on fill contrast alone. |
| Colourblind modes | Settings toggle "Colour-blind patterns" adds a letter glyph (S, E, B, T, M, C, K, G) to every aura chip, raises pattern contrast on aura ribbons, and uses stitched check / cross-stitch shapes for valid/invalid | Test every gameplay colour in protanopia, deuteranopia and tritanopia simulation; aura identification must remain 100% by icon + pattern + letter without colour |
| Sound-off play | Whole game completable with sound off; every critical cue has a visual, text or haptic substitute | Full playthrough of CMS-01-01..01-06 with audio muted; discovery = banner + card + text; soft responses = VFX + plain caption; presentation = outfit art + stamp + caption; chimes = badge/count-up text |
| Reduced motion | Settings toggle removes screen shake, zoom, flash, rapid motion and parallax; replaces with colour, outline or sound | Compare all 113 `ANM` rows with the mode on: `ANM-AMB-001..018` parallax/drift → static; `ANM-END-001/003/005` confetti/wave → static card + banner + caption; `ANM-GP-007/013` bursts → static reveal + outline pulse + text; `ANM-UI-017/019` stamp → static badge/seal |
| Text size | Settings toggle 100% / **150%** of body size without clipping or losing actions | Layout test at 100% and 150% on the 7-resolution matrix; body 28 px → 42 px, caption 22 → 33 px, buttons 28 → 42 px; brief card becomes scrollable/collapsible at 150% |
| Screen reader and semantics | Every interactive element has a label and role; state changes are announced | Screen-reader pass on menu, studio, settings, consent: buttons announce label + state; aura chips announce "Sky plus Ember"; discoveries announce "New pattern: {name}"; soft responses announce their caption; locked nodes announce the prerequisite |
| Keyboard and desktop navigation | Complete play and navigation with keyboard, visible focus, logical tab order, no focus trap | Full menu → consent → tutorial → CMS-01-01 → map → settings by keyboard only: Tab/arrows move focus, Enter/Space activate, H opens Pattern Notes, C clears the bench, Esc pauses; drag replaced by tap-tap (`CTRL-05`) |
| Touch targets and one-hand play | Minimum **48x48 dp** targets; primary actions reachable one-handed on phones | Every interactive bound measured ≥ 48 dp with ≥ 16 px spacing; Weave / Present / hint / clear sit in the lower half; drag travel ≤ 500 px from tray to pins on a 6-inch landscape phone |
| Haptics toggle | Independent on/off; haptics never the only feedback | Toggle test: `HAP-001..007` silent when off; every haptic has a visual/audio equivalent (`reward-map.md`) |
| High contrast | Settings toggle "High contrast" adds 4 px dark outlines (#1B2436) around cards/sockets and raises pattern contrast | Visual check on low-end LCD in bright light and in dark mode-like low light; every gameplay object keeps a ≥ 3:1 outline against its neighbours |
| Photosensitivity | **No more than 3 flashes per second**; no full-screen white flash; respect platform/WCAG guidance | Frame-by-frame review of `ANM-END-001..006`, `ANM-FX-001..018`, `ANM-GP-007/013`: all glows are localised, ≤ 2 luminance peaks per second; step 6 uses warm gold #FFF0A8 core with no white fill; confetti opacity ≤ 85% |
| Captions and text alternatives | Captions for story and meaningful audio cues; no meaning carried only by sound | Story beats are on-screen text (Memory Page); SFX register lists a sound-off visual substitute for every base; character motifs accompany visible portrait reactions |
| Accessible tutorial | Tutorial follows `mechanics.md` §6 with standard, sound-off and reduced-motion variants | Play tutorial in each of the three modes; every step's prompt is text + visual pointer + optional caption; keyboard path shown on desktop |
| Pause and exit | Pause or leave safely without losing major progress | Every screen reachable back to the map/menu; Pause → Leave saves; no timers exist |
| Focus loss and lifecycle | Audio ducks on focus loss; gameplay pauses; state restored on return | `TC-PLT-*`: backgrounding during weave shows committed result; audio restores within 300 ms |

Accessibility is part of the Ethics Audit (`references/ethics.md`, `EQ-19`).

### 2. Localization

- **Launch languages:** **English (en)** only (single language at launch, `ASM-012`, `OQ-006`). Rationale: small-team premium launch; the string-key pipeline is ready for later languages without code changes.
- **String keys:** every visible string uses a unique key (`strings/ui.*`, `strings/cms.*`, `strings/item.*`, `strings/stb.*`, `strings/char.*`, `strings/aura.*`, `strings/rst.*`, `strings/settings.*`, `strings/consent.*`). **No text is baked into any image**; the logo wordmark is rendered by the display font over `AST-BRAND-001`.
- **Fonts:** Fraunces (`AST-FONT-001`, SIL OFL 1.1) for display; Atkinson Hyperlegible (`AST-FONT-002`, SIL OFL 1.1) for body — an accessibility-designed face with distinct letterforms — fallback Verdana/sans-serif; both cover Latin-1 and Latin Extended-A. Licences recorded in `release-legal.md` (`LIC-001`, `LIC-002`).
- **Text expansion:** body and button strings allow **+40%** expansion; a pseudo-localization pass (accented characters + 40% padding) is run on every screen at 100% and 150% text (`TC-A11Y-008`).
- **Right-to-left:** `N/A — no RTL language in the launch set`; layouts use anchored containers so mirroring can be added later without redesign.
- **Formatting:** plural rules via the string table (`{count} item/items` variants), tabular numbers for counts, locale-aware thousands separators; no currency symbols on Sparks; dates only in the save metadata (not shown to the player).
- **Workflow:** key extraction from strings JSON → pseudo-localization test → (future) translation → in-context QA → store metadata localization. Story text is generated from `tools/fsm_story.py` with keys `strings/stb.<STB-id>.l1/.l2`.
- **Content check:** family-appropriate language (8+); no idioms that would not translate; short sentences (≤ 80 characters per story line); no baked cultural references; the Grey Season is never described with violence.
- **Store listings:** English metadata and screenshots at standard launch; localized listing assets follow `release-legal.md` if more languages are added.

### 3. Acceptance checklist

- [x] Every accessibility item has a measurable acceptance criterion and a test case (`TC-A11Y-001..010`).
- [x] A sound-off playthrough and a reduced-motion playthrough are in the test plan (`TC-A11Y-004`, `TC-A11Y-005`).
- [x] Colourblind variants, high-contrast option and photosensitivity review are specified (§1).
- [x] Keyboard-only flow and screen-reader labels are specified (§1).
- [x] Launch languages (English), fonts, RTL plan (`N/A — reason`), expansion rule (+40%) and string-key workflow are specified (§2).
- [x] No text is baked into images (§2).
- [x] Settings contain independent sound, music, haptics and reduced-motion toggles (`SCR-SETTINGS-01`).
- [x] Touch targets and focus order are measured; one-hand play is validated in the layout test matrix (`screens-and-ui.md` §7).

**Compliance note:** contrast numbers are measured by `tools/check_contrast.py` (all listed pairs PASS). Build-level verification (screen reader, device layout, colour-blind simulation on device) is `HOLD — verification pending` until a Unity build exists.

## 14. Analytics and privacy

## Analytics and Privacy — Fashion Studio Merge: The Threads of Memory

Owner: product owner + privacy reviewer. Analytics are **active, minimal and opt-in**. Legal disclosure and the data inventory live in `release-legal.md`; the analytics/consent services sit behind interfaces (`GAME-ANALYTICS-18`, `GAME-CONSENT-19`) per `technical-plan.md` §3. No vendor or SDK is named; the abstract wrapper ships with a local recorder and an optional upload adapter that is inert until the player consents.

### 1. Principles and privacy

- Collect only what answers a stated question in §3. No name, email, account, contacts, location, microphone, camera, photos, free text or advertising identifier is collected. A random per-install identifier (`install_id`, regenerated on reinstall) keys cohorts; it is not linked to a person or to any other app.
- **No analytics event is transmitted before consent.** The consent screen (`SCR-CONSENT-01`) offers two equal cards: "Share anonymous play data" and "No thanks". Rejecting keeps every feature playable; the default before a choice is **off**. Consent can be changed any time in Settings → Privacy choices; withdrawal stops transmission immediately and clears the queue.
- Offline queue: capped at **200 events**; each event carries `event_id`, `name`, `version`, `seq`, `ts` (monotonic session time plus UTC), `params`; the oldest events are dropped at the cap; de-duplication key per row below.
- Event names are `snake_case`, versioned `1`, stable and documented in §2. No PII in logs; error codes are sanitized enumerations (no stack traces, no file paths).
- **If warning signs appear, fix the design. Do not add pressure, ads or grind.**

### 2. Event schema (34 events, version 1)

Consent categories: `Analytics` (product improvement), `Consent` (records the consent decision locally; transmitted only if the choice is share), `Technical` (stability). All events are allowed offline (queued).

| Event ID | Event name | Version | When fired | Parameters (name: type, required/optional) | Consent category | Offline allowed? | Dedupe key | Purpose / decision |
|---|---|---|---|---|---|---|---|---|
| `ANL-001` | `app_open` | 1 | App brought to foreground | `source`: string (cold/warm) optional | Analytics | Yes | `session_id+seq` | Session counting |
| `ANL-002` | `first_open` | 1 | Very first launch after install | `locale`: string; `platform`: string | Analytics | Yes | `install_id` | Onboarding cohort |
| `ANL-003` | `session_start` | 1 | Session begins | `session_id`: string; `days_since_first`: int | Analytics | Yes | `session_id` | Session length baseline |
| `ANL-004` | `session_end` | 1 | Session ends | `reason`: enum(level_complete, session_goal, user_quit, app_backgrounded, error); `duration_s`: int | Analytics | Yes | `session_id+end` | Engagement; stop-point behaviour |
| `ANL-005` | `consent_shown` | 1 | Consent screen displayed | `source`: enum(first_launch, settings) | Consent | Yes | `session_id+source` | Consent funnel |
| `ANL-006` | `consent_changed` | 1 | Consent choice saved | `choice`: enum(share, decline); `source`: enum(first_launch, settings) | Consent | Yes | `decision_seq` | Consent acceptance (must not correlate with retention harm) |
| `ANL-007` | `tutorial_step` | 1 | A tutorial step completes | `step_id`: string (TUT-001..014); `step_index`: int; `duration_s`: int | Analytics | Yes | `session_id+step_id` | Tutorial drop-off |
| `ANL-008` | `tutorial_complete` | 1 | TUT-014 finished | `duration_s`: int; `soft_responses`: int | Analytics | Yes | `install_id` | Tutorial completion |
| `ANL-009` | `tutorial_skipped` | 1 | Skip tutorial pressed | `at_step`: string | Analytics | Yes | `install_id` | Skip rate |
| `ANL-010` | `commission_start` | 1 | Start weaving pressed | `commission_id`: string; `chapter`: string; `type`: string; `first_time`: bool | Analytics | Yes | `session_id+commission_id+attempt` | Commission funnel |
| `ANL-011` | `commission_complete` | 1 | Result screen settles (first show) | `commission_id`: string; `sparks_base`, `sparks_discovery`, `sparks_clean`, `sparks_unaided`, `sparks_total`: int; `soft_responses`: int; `hints_used`: int; `duration_s`: int | Analytics | Yes | `commission_id+first_clear` | Completion, fairness, pacing |
| `ANL-012` | `commission_leave` | 1 | Leave to map chosen in Pause | `commission_id`: string; `elapsed_s`: int; `discoveries`: int | Analytics | Yes | `session_id+commission_id+leave_seq` | Quit points |
| `ANL-013` | `weave_attempt` | 1 | Weave pressed with two valid pins | `commission_id`: string; `item_a`: string; `item_b`: string; `shape`: string | Analytics | Yes | `session_id+attempt_seq` | Experiment volume |
| `ANL-014` | `weave_discovery` | 1 | Recipe resolved (new or known) | `commission_id`: string; `result_item`: string; `first_time`: bool; `chain_step`: int | Analytics | Yes | `result_item+first_time` | Discovery pacing |
| `ANL-015` | `weave_soft_response` | 1 | NoResonance, Fray, Knot or InvalidShape | `commission_id`: string; `kind`: enum(no_resonance, fray, knot, invalid_shape); `item_a`: string; `item_b`: string | Analytics | Yes | `session_id+attempt_seq` | Frustration signal |
| `ANL-016` | `discovery_first` | 1 | Any first-time discovery | `item_id`: string; `tier`: string; `source`: enum(commission, free_weave) | Analytics | Yes | `item_id` | Collection rate |
| `ANL-017` | `hint_opened` | 1 | Pattern Notes opened | `commission_id`: string; `soft_responses`: int; `discoveries`: int | Analytics | Yes | `session_id+commission_id+hint_seq` | Hint reliance |
| `ANL-018` | `hint_tier_shown` | 1 | Hint line displayed | `tier`: enum(aura, nudge, answer); `line_index`: int | Analytics | Yes | `session_id+hint_seq+line_index` | Hint depth |
| `ANL-019` | `assist_offered` | 1 | Auto-assist offer shown | `commission_id`: string; `soft_responses`: int; `accepted`: bool | Analytics | Yes | `commission_id+offer_index` | Assist usefulness |
| `ANL-020` | `mannequin_socket_filled` | 1 | Valid socket drop | `commission_id`: string; `socket`: enum(garment, accessory, keepsake); `item_id`: string | Analytics | Yes | `session_id+commission_id+socket` | Assembly progress |
| `ANL-021` | `present_outfit` | 1 | Present Outfit pressed (the win) | `commission_id`: string; `outfit_item`: string; `seconds_in_commission`: int; `soft_responses`: int; `hints_used`: int | Analytics | Yes | `commission_id+first_clear` | Payoff funnel |
| `ANL-022` | `sparks_earned` | 1 | Spark award granted | `amount`: int; `source`: enum(base, discovery, clean, unaided); `balance_after`: int | Analytics | Yes | `commission_id+source` | Economy health |
| `ANL-023` | `sparks_spent` | 1 | Restore or décor purchase | `amount`: int; `target`: enum(restoration, decor); `target_id`: string; `balance_after`: int | Analytics | Yes | `target_id` | Sink pacing |
| `ANL-024` | `restoration_complete` | 1 | Restoration reveal finished | `restoration_id`: string; `cost`: int; `balance_after`: int; `commissions_done`: int | Analytics | Yes | `restoration_id` | Progression pace |
| `ANL-025` | `decor_purchased` | 1 | Décor bought | `decor_id`: string; `cost`: int; `balance_after`: int | Analytics | Yes | `decor_id` | Post-game engagement |
| `ANL-026` | `free_weave_started` | 1 | Free Weave entered | `items_discovered`: int | Analytics | Yes | `session_id+free_seq` | Sandbox use |
| `ANL-027` | `swatch_opened` | 1 | Swatch Book opened | `tab`: string; `discovered_total`: int | Analytics | Yes | `session_id+open_seq` | Collection interest |
| `ANL-028` | `gallery_opened` | 1 | Gallery opened | `outfits_found`: int | Analytics | Yes | `session_id+open_seq` | Collection interest |
| `ANL-029` | `story_beat_shown` | 1 | Memory Page beat displayed | `stb_id`: string | Analytics | Yes | `session_id+stb_id` | Story engagement |
| `ANL-030` | `story_beat_skipped` | 1 | Beat skipped | `stb_id`: string; `at_ms`: int | Analytics | Yes | `session_id+stb_id` | Pacing |
| `ANL-031` | `setting_changed` | 1 | Any setting changed | `setting`: string; `value`: string | Analytics | Yes | `session_id+setting+seq` | Accessibility adoption |
| `ANL-032` | `save_migration` | 1 | Save migration ran | `from_version`: int; `to_version`: int; `repaired`: bool | Technical | Yes | `from_version+to_version` | Save quality |
| `ANL-033` | `error_logged` | 1 | Caught error | `area`: string; `code`: string; `recoverable`: bool | Technical | Yes | `session_id+code+seq` | Quality |
| `ANL-034` | `chapter_complete` | 1 | Story finale result settled | `chapter`: string; `commissions_done`: int; `duration_s`: int | Analytics | Yes | `chapter` | Chapter funnel |

### 3. Funnels and healthy-engagement KPIs

All targets are `ASM` starting values to calibrate in the soft launch/playtests; none is a promise or a guarantee.

| KPI | Formula | Segment / window | Target range (`ASM`) | Decision rule (`ASM`) |
|---|---|---|---|---|
| Tutorial completion | `tutorial_complete + tutorial_skipped` ÷ `first_open` | new players, first session | ≥ 90% start; ≥ 70% complete without skip | Drop-off at one step > 15% → rewrite that prompt and VFX and retest |
| Onboarding funnel | `first_open → tutorial_complete → first commission_complete → second commission_start` | new players, day 1 | ≥ 70% reach first commission complete; ≥ 80% of those start a second | A gap > 20% at any step → fix that screen (never add pressure) |
| Commission funnel | `commission_start → present_outfit → commission_complete` | per commission | completion ≥ 92%; leave ≤ 5% | Leave > 8% or soft responses median > 4 → review the commission's clues and hint tier 1 |
| Soft-response rate | `weave_soft_response` ÷ `weave_attempt` | per commission | median ≤ 35%; no commission > 55% | Above 55% → improve clue wording or add a Weave Law popup nudge |
| Hint usage | commissions with `hint_opened` ÷ `commission_complete` | per chapter | 15-45% | > 60% → clues too opaque; < 10% → clues may be too literal (check enjoyment) |
| Discovery collection | `discovery_first` unique items ÷ 143 | by day 7 / ending | ≥ 60% by ending | < 45% → bonus discovery discoverability issue |
| Session length | `session_end.duration_s` distribution | all sessions | median 20-45 min; p90 ≤ 75 min | p90 > 90 min with falling enjoyment → check for compulsion signals; fix pacing |
| Commissions per session | `commission_complete` ÷ `session_start` | all sessions | median 3-6 | < 2 → check session start friction; > 9 → consider a stopping cue on the result screen |
| Story engagement | beats shown vs skipped | all players | skipped ≤ 35% | > 50% skipped → shorten/reposition beats |
| Accessibility adoption | `setting_changed` for reduced motion / text / contrast / haptics | all players | informational | Any bug report tied to these settings is P1 |
| Error rate | `error_logged` recoverable=false per 100 sessions | all sessions | ≤ 1 | Above → hotfix; save errors P0 |
| Crash-free sessions | sessions without crash ÷ sessions | all sessions | ≥ 99.5% | Below → hotfix before any content work |
| Day 1 / Day 7 / Day 30 return | sessions on day N ÷ installs of day 0 | install cohort | informational only (premium, no pressure) | Falling return is NOT fixed with notifications or pressure; look for frustration signals first |
| Thank You Test | optional one-question prompt at the ending ("Glad you played? yes/no") | ending reached | ≥ 85% yes | Below → review the reward map and story closure |
| Store rating and review sentiment | store average; share of reviews mentioning unfair/greedy/bugs | ongoing | ≥ 4.3; negative share ≤ 10% | Review themes → design fix log |

Ad health KPIs: `N/A — no ads exist`. Purchase funnel: `N/A — no purchases exist`.

### 4. Technical health

Track crash-free sessions, startup time, screen-change time, frame-rate buckets, memory warnings, save failures, `save_migration` repairs, content validation failures, analytics queue drops. Logs are sanitized: no personal data, no tokens, no file paths; error events carry only codes.

### 5. Experimentation and safeguards

- Local feature flags exist only in QA builds (`QA_DEBUG`), stripped from release (`TC-REL-001`). No remote flags, no live A/B tests at launch (premium offline title).
- Any future experiment would be limited to presentation, tutorial ordering, offer copy (none exist) and reward pacing within ethical guards; never manipulative pressure, pay-to-win or hidden costs; sample size, primary metric, guardrail metrics and rollback rule stated before the test; every result goes to the Decision Log.

### 6. Acceptance checklist

- [x] Event schema covers required tracking (sessions, tutorial, level start/win/leave, hints, discoveries, soft responses, economy, settings, consent, errors) with version, parameters, consent category, offline rule, dedupe key and purpose (§2).
- [x] No event is transmitted before required consent; reject equals accept; withdrawal works (§1).
- [x] Events are `snake_case`, versioned and routed through an abstract wrapper (§1, §2).
- [x] Funnels and KPIs have formulas, targets marked `ASM` and decision rules (§3).
- [x] Technical health events and log sanitization are specified (§4).
- [x] Experiments have guardrails and rollback; no manipulative tests (§5).
- [x] Warning-sign rule is explicit: fix the design, not pressure/ads (§1, §3).

**Compliance note:** 34 events, all consent-gated; the game is fully playable with analytics declined; no personal data is collected or logged.

## 15. Test notes and playtest plan

## Test Notes and Playtest Plan — Fashion Studio Merge: The Threads of Memory

Owner: QA lead. Gate definitions, prototype pass thresholds, P0-P1 priorities and the release gate are owned by `references/quality-gates-and-validation.md`; test-case design and coverage by `modules/qa-and-playtesting.md`. **No test below has been executed on a Unity build — there is no build yet.** What *has* been executed is recorded in §7 (Python data verifier, economy simulator, contrast checker, package validator).

### 1. Test cases (112)

Priority: **P0** crash/data loss/blocker/privacy; **P1** core play, progression, save, accessibility; **P2** secondary; **P3** polish. Platforms: ALL = Android, iOS, Windows, macOS.

#### 1.1 Menu, navigation and UI (TC-UI-010)

| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |
|---|---|---|---|---|---|---|---|---|---|
| `TC-UI-001` | `REQ-017` | `SCR-BOOT-01`, `SCR-MENU-01`, `SCR-CONSENT-01` | UI | Fresh install | Launch app; observe boot; reach consent; choose either card; observe menu | Boot shows splash/spinner ≤ 4 s (budget); consent shown once; either choice lands on menu with identical result | manual | P0 | ALL |
| `TC-UI-002` | `REQ-017`, `REQ-034` | all `SCR-*` | UI | Save with progress | From menu visit Map, Brief, Studio, Swatch, Gallery, Restore, Settings, Credits, Story Replay; press back on each | Every screen opens; back returns to the parent; Android back in studio opens Pause, never quits | manual | P0 | ALL |
| `TC-UI-003` | `REQ-033` | `SCR-MAP-01`, `AST-UI-034-*` | UI | Ch1 partially done | Tap locked, available, completed, story nodes | Locked wiggles + toast with prerequisite; available opens Brief; completed opens result replay without rewards; story plays intro beat | manual | P1 | ALL |
| `TC-UI-004` | `REQ-003` | `SCR-BRIEF-01` | UI | CMS-01-03 available | Open brief; inspect chips and clues; tap each socket | Sockets show exact aura chips (Sky + Ember; Sky; keepsake), clues and tooltip; Start begins the commission | manual | P1 | ALL |
| `TC-UI-005` | `REQ-022`, `REQ-023` | `SCR-SETTINGS-01` | UI | Any save | Toggle every setting; restart app | Each toggle applies immediately, persists across restart; text scale 150% reflows without losing controls | manual | P1 | ALL |
| `TC-UI-006` | `REQ-026` | `SCR-CONSENT-01`, `SCR-SETTINGS-01` | UI | Consent already chosen | Re-open from Settings; change choice; restart | Current choice shown; change saves; withdrawing clears analytics queue | manual | P0 | ALL |
| `TC-UI-007` | `REQ-010` | `SCR-STUDIO-01`, `SCR-RESULT-01` | UI | In studio | Rapidly double-tap Weave, Present, Restore, Clear, navigation buttons | 300 ms debounce: one action per press; no double rewards or double purchases | manual | P0 | ALL |
| `TC-UI-008` | `REQ-022` | `SCR-MENU-01`, `SCR-STUDIO-01`, `SCR-SETTINGS-01`, `SCR-CONSENT-01` | UI | Desktop/keyboard | Tab/arrow through every screen; activate; check focus ring | Visible focus ring (pale gold + dark contour); logical order per screen; no focus trap; all actions reachable | manual | P1 | Windows, macOS |
| `TC-UI-009` | `REQ-022` | all screens | UI | Device/window matrix | Run the 7-resolution matrix at 100% and 150% text | No overlap or clipping; actions remain visible; safe areas respected on notched devices | manual | P1 | ALL |
| `TC-UI-010` | `REQ-035` | `SCR-ERROR-01` | UI | Simulated save failure | Trigger a failed save write; tap Try again; then Continue without saving | Friendly message, no raw codes, Retry primary; session continues without data loss of in-memory state | manual | P1 | ALL |

#### 1.2 Gameplay, rules, levels and tutorial (TC-GP-001..028, TC-TUT-001..006)

| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |
|---|---|---|---|---|---|---|---|---|---|
| `TC-GP-001` | `REQ-001`, `REQ-006` | `CMS-01-01`, `ITM-003`, `ITM-012`, `ITM-072` | GP | Studio CMS-01-01 | Drag Mulberry Silk + Lace Trim to pins; press Weave | Discovery: Blossom Apron {BLOOM} revealed, banner shown, chime `SFX-GP-007-v1`, card added to tray and Swatch Book | both | P0 | ALL |
| `TC-GP-002` | `REQ-002` | `ITM-003` | GP | Studio | Put Mulberry Silk on both pins; press Weave | Knot response (`ANM-GP-010`, `SFX-GP-012`, caption), both cards return, no state change | both | P1 | ALL |
| `TC-GP-003` | `REQ-002` | `ITM-052`, `ITM-004` | GP | Aviator Twill discovered | Put Aviator Twill {SKY,EMBER} + Sailcloth {TIDE} on pins; Weave | Fray response (union has 3), caption "two colours at most", cards return, no discovery | both | P1 | ALL |
| `TC-GP-004` | `REQ-002` | `ITM-010`, `ITM-011` | GP | Studio | Ribbon {SKY} + Brass Button {EMBER}; Weave | NoResonance (union ≤ 2 but no recipe), puff VFX + caption, cards return | both | P1 | ALL |
| `TC-GP-005` | `REQ-002` | `ITM-003`, `ITM-072` | GP | Blossom Apron discovered | Garment + cloth on pins; Weave | InvalidShape (GARMENT cannot be woven), caption explains bench seats, cards return | both | P2 | ALL |
| `TC-GP-006` | `REQ-001` | `ITM-008`, `ITM-011`, `ITM-085` | GP | CMS-03-02 reached | Standard-Issue Flannel {} + Brass Button {EMBER}; Weave | Rekindled Work Apron {EMBER} discovered with rekindle wave `ANM-GP-013`; result aura is exactly EMBER | both | P1 | ALL |
| `TC-GP-007` | `REQ-003` | `CMS-01-03`, `ITM-057`, `ITM-058` | GP | CMS-01-03 | Drop Flight Jacket {SKY,EMBER} on garment socket; Windblown Scarf {SKY} on accessory socket | Both sockets become valid (mint check seam); sound `SFX-GP-014` | both | P0 | ALL |
| `TC-GP-008` | `REQ-003` | `CMS-01-01`, `ITM-072` | GP | Studio CMS-01-01 | Drop Blossom Apron {BLOOM} on the accessory socket | WrongKind: socket wobbles, caption names the garment socket, item returns | both | P1 | ALL |
| `TC-GP-009` | `REQ-003` | `CMS-01-03`, `ITM-072` | GP | CMS-01-03 | Drop Blossom Apron {BLOOM} on garment socket {SKY,EMBER} | WrongAura: caption shows actual vs required aura, item returns | both | P1 | ALL |
| `TC-GP-010` | `REQ-003` | `CMS-01-03`, `ITM-098` | GP | CMS-01-03 | Drop Windblown Scarf {SKY} (subset) on garment socket {SKY,EMBER} | Rejected: exact-set equality required (subset is not enough) | both | P1 | ALL |
| `TC-GP-011` | `REQ-004` | `CMS-01-01` | GP | All three sockets valid | Press Present Outfit | Presentation `ANM-END-001` plays; commission committed; result shown; outfit `ITM-120` in gallery | both | P0 | ALL |
| `TC-GP-012` | `REQ-004` | `CMS-01-01` | GP | Sockets incomplete | Press Present Outfit | Button disabled/wiggles; toast names the first unmet socket; no presentation | both | P1 | ALL |
| `TC-GP-013` | `REQ-004`, `REQ-011` | `CMS-01-06` | GP | Story commission valid | Press Present Outfit; then repeat and skip at 600 ms | Standard vs story sequence (4.5 s); skip jumps to committed end state; result identical | both | P1 | ALL |
| `TC-GP-014` | `REQ-010` | `SCR-STUDIO-01` | GP | Studio | Drag a card to a pin with mouse/touch; drop within/outside 120 px | Drop accepted inside radius; outside returns card (`ANM-GP-004`); pickup responds ≤ 100 ms | manual | P1 | ALL |
| `TC-GP-015` | `REQ-010` | `SCR-STUDIO-01` | GP | Keyboard/switch only | Tap card, move focus to pin, confirm; repeat for sockets | Tap-tap (`CTRL-05`) completes a whole commission without dragging | manual | P1 | Windows, macOS |
| `TC-GP-016` | `REQ-010` | `SCR-STUDIO-01` | GP | Dragging a card | Background the app mid-drag / leave screen; return | Drag cancelled, card back in its slot, no stuck state | manual | P2 | ALL |
| `TC-GP-017` | `REQ-010` | `SCR-STUDIO-01` | GP | One pin filled | Drop a second card on the filled pin | Old card returns to its slot; new card sits on the pin | both | P2 | ALL |
| `TC-GP-018` | `REQ-008`, `REQ-010` | `SCR-STUDIO-01` | GP | Cards on pins/sockets | Press Clear Bench | All cards return to tray, bench empty, no cost, no Sparks change | both | P1 | ALL |
| `TC-GP-019` | `REQ-032` | `CMS-01-03` | GP | Studio | Discover 3 items consecutively; then cause a soft response; then discover again | Chimes climb C5, D5, E5… (variants of `SFX-GP-007/008`); after soft response chain resets to step 1; no Spark change from chain | manual | P2 | ALL |
| `TC-GP-020` | `REQ-006` | `CMS-01-01` | GP | Discover Blossom Apron | Re-open commission; weave the same pair again | Known result shown with "already in your book" tag; no second discovery bonus | both | P1 | ALL |
| `TC-GP-021` | `REQ-012` | `SCR-MAP-01` | GP | CMS-01-01 completed | Open completed node from map; finish presentation again | Result replays; Sparks unchanged (first_clear_only); no `ANL-022` award | both | P1 | ALL |
| `TC-GP-022` | `REQ-007` | `SCR-HINT-01`, `CMS-01-03` | GP | Fresh CMS-01-03 | Open Pattern Notes; press Another note repeatedly | Tier 1 names exact auras; next presses give nudge lines then answer lines from `commissions.json`; final press disables button; Unaided flag cleared | both | P1 | ALL |
| `TC-GP-023` | `REQ-007` | `SCR-STUDIO-01` | GP | Fresh CMS-01-03 | Cause 3 soft responses; observe assist offer; decline; cause 3 more | Offer appears once after 3, once more after 6; declining remembered; never a purchase prompt | manual | P2 | ALL |
| `TC-GP-024` | `REQ-005`, `REQ-031` | all 24 `CMS-*` | GP | Content imported | EditMode/PlayMode replay of 24 canonical paths through `GAME-WEAVE-01`/`GAME-COMMISSION-03`; repeat 100× | Same results as `data/commissions.json` on every run; parity with `tools/verify_game_data.py` | automated | P0 | Windows, iOS/Android device |
| `TC-GP-025` | `REQ-012` | `CMS-01-01` | GP | Fresh commission | Complete with 0 soft responses and 0 hints; repeat with 1 soft response; repeat with 1 hint | Award = base + 4×discoveries + 10 clean + 10 unaided; then clean lost; then unaided lost; base always paid | automated | P1 | ALL |
| `TC-GP-026` | `REQ-003` | `CMS-01-03` | GP | Aviator Twill {SKY,EMBER} and an {SKY} accessory | Drop {SKY,EMBER} accessory on socket {SKY} | Rejected (exact equality) with WrongAura caption | both | P1 | ALL |
| `TC-GP-027` | `REQ-006` | `CMS-01-03`, `CMS-02-01` | GP | Aviator Twill discovered in CMS-01-03 | Check bonus award when a discovery first happens in a later commission | Discovery bonus counted once ever per item; no double bonus across commissions | automated | P2 | ALL |
| `TC-GP-028` | `REQ-010` | `SCR-STUDIO-01` | GP | Two valid pins | Double-tap Weave within 100 ms | One weave attempt processed; second ignored by debounce | both | P1 | ALL |
| `TC-TUT-001` | `REQ-009` | `TUT-001..014` | TUT | Fresh save | Play the tutorial from start to finish | All 14 steps run in order; tutorial flag saved; result and map follow | manual | P1 | ALL |
| `TC-TUT-002` | `REQ-009` | `TUT-001` | TUT | Fresh save | Press Skip tutorial at step 1 | Tutorial ends; commission continues in normal mode; `tutorial_skipped` saved; no re-ask | manual | P1 | ALL |
| `TC-TUT-003` | `REQ-009` | `SCR-SETTINGS-01` | TUT | tutorial_complete | Press Replay tutorial in Settings; restart app | Tutorial runs in CMS-01-01 again; flag state remains complete for other commissions | manual | P2 | ALL |
| `TC-TUT-004` | `REQ-009` | `ANM-TUT-004` | TUT | Tutorial step active | Tap a non-target control | Gentle ring wobble, prompt stays, no penalty, no sound shaming | manual | P2 | ALL |
| `TC-TUT-005` | `REQ-009`, `REQ-022` | tutorial | TUT | Sound off | Complete the tutorial with audio muted | All prompts understandable by text and visuals; captions present | manual | P1 | ALL |
| `TC-TUT-006` | `REQ-009`, `REQ-022` | tutorial | TUT | Reduced motion + keyboard | Complete the tutorial with reduced motion on and keyboard only | Static pointers and captions; keyboard path works | manual | P1 | Windows, macOS |

#### 1.3 Data, content validation (TC-DAT-001..005)

| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |
|---|---|---|---|---|---|---|---|---|---|
| `TC-DAT-001` | `REQ-031` | `data/catalog.json` | DAT | Repo checkout | Run `python tools/verify_game_data.py` | PASS, 2,305 checks; 143 items, 69 recipes, 24 commissions, 143/143 discoverable | automated | P0 | Windows/macOS dev host |
| `TC-DAT-002` | `REQ-005` | `data/commissions.json` | DAT | Repo checkout | Run `python tools/build_data.py` then `python tools/verify_game_data.py` | Rebuild is deterministic; 24 commissions; 69 canonical weaves; 8 full samples | automated | P0 | dev host |
| `TC-DAT-003` | `REQ-015` | `tools/fsm_story.py`, `narrative.md` | DAT | Repo checkout | Run `python tools/validate_package.py` | 57 beats identical in data and narrative.md; every commission maps to 2 beats; mystery boxes resolve | automated | P1 | dev host |
| `TC-DAT-004` | `REQ-019`, `REQ-020`, `REQ-021` | `asset-engine.md` | DAT | Repo checkout | Run `python tools/build_assets.py`, `build_animation_audio.py`, `validate_package.py` | 543 generated prompts + 91 source-only; zero missing; zero prompt-check failures; 113 ANM, 80 SFX bases, 16 MUS, 7 HAP | automated | P1 | dev host |
| `TC-DAT-005` | `REQ-031` | `GAME-CONTENT-21` | DAT | Unity project (M1) | Import a deliberately broken commission (duplicate aura target) | Importer rejects the file with a clear error; build fails; no partial content loads | automated | P1 | dev host |

#### 1.4 Economy, save and progress (TC-ECN-001..008, TC-SAV-001..006)

| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |
|---|---|---|---|---|---|---|---|---|---|
| `TC-ECN-001` | `REQ-012` | `CUR-01` | ECN | Fresh save | Complete first commission in each chapter | Base awards 30 / 40 / 50 / 60 Sparks by chapter | automated | P1 | ALL |
| `TC-ECN-002` | `REQ-006`, `REQ-012` | `CUR-01` | ECN | Fresh save | Discover items; re-discover the same items | +4 per first-time item only; 93 possible; no repeat pay | automated | P1 | ALL |
| `TC-ECN-003` | `REQ-012` | `CUR-01` | ECN | Fresh commission | Complete clean+unaided; repeat with soft response; repeat with hint | +10 clean and +10 unaided only when earned; base always paid | automated | P1 | ALL |
| `TC-ECN-004` | `REQ-013` | `RST-01..07` | ECN | Enough Sparks | Restore each room at its gate | Cost 30/40/60/80/80/120/200 deducted once; unlock list matches `data/catalog.json`; restore order enforced | automated | P1 | ALL |
| `TC-ECN-005` | `REQ-014`, `REQ-016` | `DCR-01..12` | ECN | RST-07 not restored | Try to open/buy décor; then restore RST-07 and buy | Décor unavailable before RST-07; afterwards purchasable once each, cosmetic only | automated | P2 | ALL |
| `TC-ECN-006` | `REQ-012` | `CUR-01` | ECN | Save with balance 0 | Attempt restore; load a tampered save | Spend refused with soft feedback; load clamps balance to [0, 9999] and repairs impossible states | automated | P1 | ALL |
| `TC-ECN-007` | `REQ-012` | `CUR-01` | ECN | Commission completed | Kill app during result, relaunch, replay result | First-clear award granted exactly once (idempotent claim by commission_id) | manual | P0 | ALL |
| `TC-ECN-008` | `REQ-012` | `tools/simulate_economy.py` | ECN | Repo checkout | Run `python tools/simulate_economy.py` | 10,000 runs: 0 softlocks, 0 negative balances, 10,000 restore all rooms; min path ends 470 Sparks | automated | P1 | dev host |
| `TC-SAV-001` | `REQ-024` | `GAME-SAVE-14` | SAV | Any progress | Save, kill app, relaunch | All state restored exactly (commissions, discoveries, Sparks, settings, consent, beats) | both | P0 | ALL |
| `TC-SAV-002` | `REQ-024` | `GAME-SAVE-14` | SAV | Save in progress | Kill the process during a write (simulated) | `save.json` intact from previous save; temp file ignored; no corruption | both | P0 | ALL |
| `TC-SAV-003` | `REQ-024` | `GAME-SAVE-14` | SAV | Valid backup | Corrupt `save.json`; launch | Backup loads; toast shown; save re-written | both | P0 | ALL |
| `TC-SAV-004` | `REQ-024`, `REQ-035` | `SCR-ERROR-01` | SAV | Storage full (simulated) | Save attempt fails twice | Error popup with Retry; Continue without saving; no crash; backup untouched | manual | P1 | ALL |
| `TC-SAV-005` | `REQ-024` | `GAME-SAVE-14` | SAV | v1 fixture | Run migration fixtures; load a v1 save | Migration chain runs in order; pre-migration copy kept as backup; reward flags preserved | automated | P1 | dev host |
| `TC-SAV-006` | `REQ-024` | `GAME-SAVE-14` | SAV | Save with progress | Change device clock ±30 days; reinstall | No timer/economy changes from clock; reinstall starts fresh unless platform auto-backup restores the file | manual | P1 | ALL |

#### 1.5 Animation, audio and haptics (TC-ANI-001..006, TC-AUD-001..006)

| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |
|---|---|---|---|---|---|---|---|---|---|
| `TC-ANI-001` | `REQ-020` | `ANM-UI-004/005/006/007/008` | ANI | Any button | Press, release, focus, hover, disable | Travel = bevel height (10/8/6 px) ≤ 80 ms; release overshoot ≤ 6%; focus ring visible; disabled wiggle | manual | P1 | ALL |
| `TC-ANI-002` | `REQ-020` | `ANM-END-001/003`, `ANM-GP-007` | ANI | Valid outfit | Present; skip; re-present | Sequences play in stated ms; skip lands on committed end state; no half state | both | P1 | ALL |
| `TC-ANI-003` | `REQ-020` | `ANM-AMB-001..018` | ANI | Studio idle | Open modal/pause; background app | Ambient layers pause; resume on close; never cover the bench centre above 12% opacity | manual | P2 | ALL |
| `TC-ANI-004` | `REQ-022` | all `ANM-*` | ANI | Reduced motion ON | Play tutorial + CMS-01-01 + CMS-01-06 presentation | Every animation uses its reduced-motion alternative: no shake, no confetti, no wave, no parallax, static stamps | manual | P1 | ALL |
| `TC-ANI-005` | `REQ-020` | `ANM-GP-006/007`, `ANM-END-*` | ANI | In any animation | Interrupt with tap, pause, background, rapid input | No stuck animation; state resolves to committed value | manual | P1 | ALL |
| `TC-ANI-006` | `REQ-020`, `REQ-027` | particle pools | ANI | Presentation | Count active particles and logs during 10 presentations | ≤ 40 active particles (≤ 96 milestone confetti), pooled, no per-frame GC spike | manual | P2 | ALL |
| `TC-AUD-001` | `REQ-021` | `SFX-UI-*`, mixer | AUD | Any screen | Tap buttons; adjust sliders | Mixer groups respond (Music −4, SFX 0, UI −3, Characters −2, Ambience −12 dB defaults); no clipping | manual | P1 | ALL |
| `TC-AUD-002` | `REQ-021`, `REQ-032` | `SFX-GP-007/008` | AUD | Studio | Discover 8 items in a row; repeat | Chimes climb C5→E6 (steps 1-8), reset after a soft response; 3-5 variants with 2-4% pitch variation rotate | manual | P2 | ALL |
| `TC-AUD-003` | `REQ-021` | `SFX-GP-009/018` | AUD | Presentation / discovery | Listen for quiet dip | 250 ms quiet dip before bloom/fanfare; no clipping | manual | P2 | ALL |
| `TC-AUD-004` | `REQ-021` | `MUS-002/003/004/011/012` | AUD | Studio | Weave, discover, idle 6 s, present | Flow layer enters/exits on bar boundaries; bloom layer 12 s; presentation crossfades; pause ducks −12 dB | manual | P2 | ALL |
| `TC-AUD-005` | `REQ-022` | all audio | AUD | Sound off | Complete Chapter 1 with muted audio | Fully completable; every discovery/soft response/presentation has a visual/text substitute | manual | P1 | ALL |
| `TC-AUD-006` | `REQ-021`, `REQ-022` | `HAP-001..007` | AUD | Haptics on/off | Trigger events with haptics on; toggle off; repeat | Haptics fire only when on; never the sole feedback; loudness −16 LUFS ±1, peaks < −1 dBTP measured | manual | P2 | Android, iOS |

#### 1.6 Accessibility and localization (TC-A11Y-001..010)

| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |
|---|---|---|---|---|---|---|---|---|---|
| `TC-A11Y-001` | `REQ-022` | tokens | A11Y | Repo checkout | Run `python tools/check_contrast.py` | All text pairs ≥ 4.5:1, UI ≥ 3:1, aura chip ink ≥ 4.5:1; RESULT PASS | automated | P1 | dev host |
| `TC-A11Y-002` | `REQ-022` | `AST-UI-008-*`, `AST-UI-029-*` | A11Y | Colour-blind mode on | Identify all 8 aura chips under protanopia, deuteranopia, tritanopia | 100% identified by icon + pattern + letter glyph without colour | manual | P1 | ALL |
| `TC-A11Y-003` | `REQ-022` | `SCR-STUDIO-01`, `SCR-BRIEF-01`, `SCR-SWATCH-01`, `SCR-SETTINGS-01` | A11Y | Text 150% | Open each key screen at 150% on the smallest/largest resolutions | No clipping; all actions reachable; scroll where needed | manual | P1 | ALL |
| `TC-A11Y-004` | `REQ-022` | `SCR-STUDIO-01` | A11Y | Sound off | Complete CMS-01-01..01-06 with no audio | No information lost; captions/substitutes present for every critical cue | manual | P1 | ALL |
| `TC-A11Y-005` | `REQ-022` | `SCR-STUDIO-01`, `SCR-PRESENT-01` | A11Y | Reduced motion on | Complete CMS-01-03 and CMS-01-06 | No shake/flash/zoom/parallax; static reveals with text | manual | P1 | ALL |
| `TC-A11Y-006` | `REQ-022` | all screens | A11Y | Keyboard only | Menu → consent → tutorial → commission → settings → back, no mouse | All reachable; focus visible; no trap | manual | P1 | Windows, macOS |
| `TC-A11Y-007` | `REQ-022` | `SCR-MENU-01`, `SCR-STUDIO-01`, `SCR-SETTINGS-01`, `SCR-CONSENT-01` | A11Y | Screen reader on | Navigate and read every control | Labels + roles announced; aura chips name colours; discoveries and soft responses announced | manual | P1 | Android, iOS, Windows |
| `TC-A11Y-008` | `REQ-023` | `strings/*` | A11Y | Pseudo-localized build (+40%) | Walk every screen at 100% and 150% | No truncation that hides meaning or actions; buttons wrap | manual | P2 | ALL |
| `TC-A11Y-009` | `REQ-022` | touch targets | A11Y | Device | Measure every interactive bound; one-hand reach test on a 6-inch phone | ≥ 48 dp targets with ≥ 16 px gaps; Weave/Present/hint/clear reachable one-handed | manual | P1 | Android, iOS |
| `TC-A11Y-010` | `REQ-022` | `ANM-END-*`, `ANM-FX-*`, high contrast | A11Y | High contrast on | Frame-by-frame review of reward animations; low/bright light check | ≤ 3 flashes/s, no full-screen white flash; outlines ≥ 3:1 in both light conditions | manual | P1 | ALL |

#### 1.7 Analytics, privacy and ethics (TC-ANL-001..006, TC-ETH-001..005)

| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |
|---|---|---|---|---|---|---|---|---|---|
| `TC-ANL-001` | `REQ-025` | `ANL-001..034` | ANL | Consent = share | Play a commission; inspect recorder | Each event fires once with documented snake_case name, version 1 and required params; no duplicates | automated | P1 | ALL |
| `TC-ANL-002` | `REQ-025`, `REQ-026` | `ANL-*` | ANL | Fresh install, no choice yet | Play the tutorial before answering consent; inspect upload queue | Zero events transmitted before a choice (default off) | automated | P0 | ALL |
| `TC-ANL-003` | `REQ-026` | `ANL-*` | ANL | Consent = decline | Play a full chapter; inspect queue/network | Nothing transmitted; all features work identically | automated | P0 | ALL |
| `TC-ANL-004` | `REQ-025`, `REQ-026` | `GAME-ANALYTICS-18` | ANL | Consent = share, queue has events | Withdraw in Settings | Transmission stops; queue cleared; confirmation shown | automated | P0 | ALL |
| `TC-ANL-005` | `REQ-025` | `GAME-ANALYTICS-18` | ANL | Offline, consent share | Generate 250 events offline; reconnect | Queue capped at 200, oldest dropped, dedupe keys unique, order preserved on flush | automated | P2 | ALL |
| `TC-ANL-006` | `REQ-025` | `ANL-004` | ANL | Any session | End sessions in each way (level_complete, session_goal, user_quit, app_backgrounded, error) | session_end fires once with correct reason and duration | automated | P2 | ALL |
| `TC-ETH-001` | `REQ-029` | all screens | ETH | Full build | Search UI, copy and config for any purchase, store, ad or offer UI | None exists; no ad/IAP code paths in the release build | manual | P0 | ALL |
| `TC-ETH-002` | `REQ-029` | copy strings | ETH | Full build | Review all player-facing strings | No guilt, shame, scolding, panic or over-promising; error copy blameless | manual | P1 | ALL |
| `TC-ETH-003` | `REQ-015`, `REQ-029` | `STB-001..057` | ETH | Any story beat | Attempt to skip every beat; count lines | Every beat skippable; max two short lines; replay available | manual | P1 | ALL |
| `TC-ETH-004` | `REQ-026`, `REQ-029` | `SCR-CONSENT-01` | ETH | Fresh install | Compare the two consent cards and outcomes | Identical size/weight/position; both lead to the same playable state; default off | manual | P0 | ALL |
| `TC-ETH-005` | `REQ-029` | `SCR-SETTINGS-01` | ETH | Existing save | Inspect reset-progress and all settings | Reset requires a deliberate confirmation; no pre-ticked options; no dark patterns; any setting reversible | manual | P1 | ALL |

#### 1.8 Performance, platform and release (TC-PRF-001..005, TC-PLT-001..005, TC-ART-001..003, TC-REL-001..003)

| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |
|---|---|---|---|---|---|---|---|---|---|
| `TC-PRF-001` | `REQ-027` | studio scene | PRF | Low-end Android device | Play 3 commissions with FPS overlay | 60 target, never below 30 FPS; frame times stable during discovery bursts | manual | P1 | Android low-end |
| `TC-PRF-002` | `REQ-027` | studio/map scenes | PRF | Devices | Measure memory, draw calls, screen-change and resume times | Within budgets (`technical-plan.md` §6): memory ≤ 700 MB low-end, draw calls ≤ 120, resume ≤ 1 s | manual | P1 | ALL |
| `TC-PRF-003` | `REQ-027` | boot | PRF | Cold launch | Measure cold start to menu across devices | ≤ 4 s low-end, ≤ 2 s desktop (ASM) | manual | P2 | ALL |
| `TC-PRF-004` | `REQ-027` | all | PRF | Any device | 30-minute soak on the studio and map | No leaks, memory stable, FPS stable ±10%, battery/heat within budget | manual | P1 | Android low-end, Windows |
| `TC-PRF-005` | `REQ-027` | drag/weave paths | PRF | Profiler | Profile a full commission | GC allocation ≤ 0.5 KB per frame in gameplay; no per-frame string allocs | manual | P2 | ALL |
| `TC-PLT-001` | `REQ-028` | Android lifecycle | PLT | Android device | Home, back, recents, rotation, notification shade | Back opens Pause in studio; state saved; landscape locked; resume clean | manual | P1 | Android |
| `TC-PLT-002` | `REQ-028` | iOS lifecycle | PLT | iOS device | Swipe home, lock, call-style interruption, notch devices | Safe areas respected; audio restored; no state loss | manual | P1 | iOS |
| `TC-PLT-003` | `REQ-028` | Windows | PLT | Windows PC | Resize, fullscreen toggle, Alt+F4, focus loss | Layout adapts; audio ducks; quit saves | manual | P1 | Windows |
| `TC-PLT-004` | `REQ-028` | macOS | PLT | macOS | Cmd+Q, full-screen, resize | Saves on quit; layout adapts; no binary issues (notarized build) | manual | P2 | macOS |
| `TC-PLT-005` | `REQ-028`, `REQ-024` | mobile | PLT | Low-memory simulation | Send app to background; trigger low-memory kill; reopen | Resumes from last save; chapter groups unloaded on low memory | manual | P1 | Android, iOS |
| `TC-ART-001` | `REQ-019`, `REQ-020`, `REQ-021` | `asset-engine.md`, `data/asset-register.csv` | ART | Repo checkout | Run builders and validator | 543 generated prompts + 91 source-only; 0 missing; register 281 rows with all contract fields + 2.5D tokens | automated | P1 | dev host |
| `TC-ART-002` | `REQ-018` | visual assets | ART | Build | Art review in-game against `art-assets.md` §2 | Consistent top-left light, bevels, shadows, palettes; no flat unshaded final rectangles | manual | P2 | ALL |
| `TC-ART-003` | `REQ-019` | all builds | ART | Release candidate | Search build for `TEMP-ASSET` / placeholder art | Zero placeholders shipped | manual | P1 | ALL |
| `TC-REL-001` | `REQ-036` | `GAME-DIAG-26` | REL | Store build | Scan IL2CPP output / try debug gesture | No debug/cheat symbols or overlay present in release | automated + manual | P1 | ALL |
| `TC-REL-002` | `REQ-030` | store assets | REL | Release candidate | Verify icon, capsules, feature graphic, 6 screenshots, trailer, descriptions, ratings | All present in required sizes; copy compliant; no misleading content | manual | P2 | ALL |
| `TC-REL-003` | `REQ-030` | `release-legal.md` | REL | Release candidate | Verify licence register, privacy policy URL, data safety answers, age rating | All complete and consistent with `analytics-privacy.md` and `ethics-audit.md` | manual | P2 | ALL |

**Coverage summary:** 112 test cases — UI 10 · GP/TUT 34 · DAT 5 · ECN/SAV 14 · ANI/AUD 12 · A11Y 10 · ANL/ETH 11 · PRF 5 · PLT 5 · ART 3 · REL 3. Every P0 requirement has at least one P0/P1 test; every `REQ-001..036` is referenced by at least one test or by the validator (`registers/traceability.csv`).

### 2. Test techniques and automation

- **Requirement-based and boundary-value tests** for the Weave Law (aura subsets vs exact equality, union size 2 vs 3, grey ∅ + colour), Spark awards (threshold/one below/one above for discoveries, clean, unaided) and restorations (exact balance, one below).
- **State-transition tests** over the commission state machine (`mechanics.md` §3.5); **decision tables** for socket matching (kind × aura × keepsake) and economy awards; **negative tests** for invalid shapes, tampered saves, storage failures.
- **Automated:** EditMode for `FSM.Domain` (Weave Law, sockets, ledger, save migration), PlayMode for flows (tutorial, commission, present, skip, pause/resume), content replay (`TC-GP-024`, 100 repeats), analytics recorder adapter, Python data/simulator/contrast/package validators in CI.
- **Manual:** feel, audio balance, animation polish, tutorial clarity, visual accessibility, device matrix, store assets, playtests.
- **Device matrix (ASM):** low-end Android (e.g. 4 GB RAM, 60 Hz), mid Android, notched high Android, iPhone with notch, Windows laptop, macOS laptop; minimum supported OS versions.
- **Evidence storage:** `test-runs/` outside the design package (build number, device, OS, date, result, screenshots); simulator logs saved per run; playtest notes contain no personal data.

### 3. Playtest protocol

| Element | Specification |
|---|---|
| Rounds | 2 before launch: **Round 1 prototype** (greybox, 3 commissions) and **Round 2 content** (vertical slice + Chapter 1-2 build) |
| Participants | 5-8 per target segment per round matching the Player Needs Profile (cozy-puzzle players 16+); include at least 2 low-experience or accessibility testers; guardian consent and age-appropriate assent for any minor |
| Consent | Written consent; no recording of minors without guardian consent; notes stored without personal data |
| Tasks | First 30 seconds (boot → menu → consent), tutorial, CMS-01-03 (new shapes), one soft response and recovery, CMS-01-06 story finale, a stopping point (result screen), Settings and sound-off/reduced-motion check |
| Observe | Task success, time to first meaningful action, hints used, soft responses before first discovery, confusion points, whether they can explain why a pair will work, stopping behaviour |
| Measure | First-try discovery success, per-commission time vs expected ±25%, enjoyment 1-5, want-to-play-again yes/no, Thank You Test yes/no, perceived fairness 1-5, usability score |
| Iteration rule | Any failed threshold gets a design fix and a re-test with at least 3 new or returning testers before launch |

### 4. Gate 4 prototype scope and protocol (cheapest useful prototype)

- **Build:** Unity greybox (2 days, `ASM-021`): `SCR-STUDIO-01` + `SCR-BRIEF-01` + `SCR-RESULT-01` minimal; 3 commissions — **CMS-01-01** (tutorial), **CMS-01-03** (Retired Pilot), **CMS-02-01** (Lonely Musician, opened directly for the test); 14 base materials (`Homespun Linen`, `Lambswool`, `Mulberry Silk`, `Sailcloth`, `Ribbon`, `Brass Button`, `Lace Trim`, `Sail Thread`, `Feather Trim`, `Leather Cord`, `Opera Satin`, `Bow Tie` + 2 spare), 3 keepsakes, 9 recipes, 3 outfits; grey cards with item names + aura chips (TEMP-ASSET allowed in-engine); 1 background layer; generated beeps for chimes.
- **Test method:** moderated 15-minute sessions, 5 target players matching the Player Needs Profile, on one mid-range Android phone (landscape) and one Windows laptop; tasks from §3; observation sheet stored without personal data. Success = Gate 4 pass test in `references/quality-gates-and-validation.md` (≥ 4/5 understand the goal unaided, ≥ 4/5 want to play more, median enjoyment ≥ 4, median fairness ≥ 4, no crashes/P0) plus the Experience Hypothesis checks (≥ 4/5 explain when a pair will carry the socket's colours; ≤ 2 failed attempts per commission median).

#### Gate 4 result

**`HOLD — awaiting prototype test results`** (`OQ-010`). No prototype build or playtest has been run; nothing in this document claims a PASS.

### 5. Regression smoke list (run on every build)

1. `TC-UI-001` boot → consent/menu.
2. `TC-SAV-001` save → kill → relaunch restores state.
3. `TC-TUT-001` tutorial completes.
4. `TC-GP-001` discovery on CMS-01-01.
5. `TC-GP-002`/`003`/`004` soft responses return items.
6. `TC-GP-007`/`011` sockets + Present Outfit → reveal → result.
7. `TC-GP-012` Present disabled when incomplete.
8. `TC-GP-018` Clear Bench.
9. `TC-GP-022` hints show tiers.
10. `TC-ECN-001`/`003` Sparks award values.
11. `TC-ECN-004` restoration purchase.
12. `TC-UI-006` consent re-open/withdraw.
13. `TC-ANI-004` reduced motion pass on the sample commission.
14. `TC-AUD-005` sound-off sample commission.
15. `TC-REL-001` debug menu absent in release build.

### 6. Release-readiness verification (Gate 6)

**`HOLD — verification pending`** (`OQ-010`, `OQ-015`). Required before release: a Unity project and build exist; all 112 test cases executed with evidence; prototype and content-round playtests pass; device profiling meets the budgets; legal/trademark/age-rating/licence sign-off; ethics re-audit on the real build; store assets and metadata complete.

### 7. Evidence log (executed on 2026-12-30)

| Check | Command | Result |
|---|---|---|
| Catalog, Weave Law, reachability, economy minimum | `python tools/verify_game_data.py` | **PASS — 2,305 checks**; 143 items; 69 recipes; 24 commissions; 143/143 discoverable; rooms funded at every gate |
| Economy simulator | `python tools/simulate_economy.py` | **PASS** — 10,000 runs, 0 softlocks, 0 negative balances, 10,000/10,000 restorations, min path ends at 470 Sparks |
| Contrast | `python tools/check_contrast.py` | **PASS** — 20 text/UI pairs + 8 aura chip ink pairs ≥ 4.5:1; focus ring 10.67:1 |
| Data export | `python tools/build_data.py` | `data/catalog.json` (143 items, 69 recipes), `data/commissions.json` (24 commissions, 69 canonical weaves, 8 full samples) |
| Asset pack | `python tools/build_assets.py` | 543 generated outputs (392 visual, 7 sheets, 125 SFX variants, 19 music) + 91 source-only; register 281 rows |
| Animation/audio | `python tools/build_animation_audio.py` | 113 ANM (31 sheet-driven, 82 procedural), 80 SFX bases / 125 variants, 16 MUS / 19 outputs, 7 HAP |
| Levels / narrative | `python tools/build_levels_doc.py`, `python tools/build_narrative.py` | 24 commissions, 8 full samples; 24 characters, 57 beats, 4 mystery boxes |
| Package validation | `python tools/validate_package.py` | **PASS** (see final handoff) |

No Unity test case among `TC-*` has been executed yet — the evidence log above covers Python data checks only.

### 8. Acceptance checklist

- [x] Every requirement has priority, acceptance criterion and verification method (`registers/requirements.md`).
- [x] Coverage meets the Standard traceability level (core requirements + entity families; `registers/traceability.csv`).
- [x] Every test area that applies has actual test cases, not just headings (§1).
- [x] Simulators have explicit pass criteria and run counts per preset (economy simulator 10,000 runs PASS; ad simulator N/A — no ads).
- [x] Playtest rounds, participants, tasks, measures, privacy and iteration rules are set (§3-4).
- [x] Device matrix and evidence storage are defined (§2).
- [x] Regression smoke list exists and release gate criteria are tracked (§5-6, `HOLD` until verified).

**Compliance note:** all 112 test cases are specified but **0 Unity test cases are executed**; the Python evidence in §7 is real and reproducible. Gate 4 and Gate 6 remain `HOLD` until a build is tested.

## 16. Release, legal and production

## Release, Legal and Production Plan — Fashion Studio Merge: The Threads of Memory

Owner: producer / business owner (legal sign-off recorded in §9). Platform rules change; every platform-specific rule is recorded as a `POL` row in `registers/policy-register.md` with source, date checked, owner and next review, and the phrase "verify current platform policy" wherever a value is unverified. **Standard preset: checklist-level outputs.** This is a design package, not legal advice, and not a claim of store approval, rating or playtest results.

### 1. Production plan and scope

#### 1.1 MVP scope (what ships at 1.0)

- **Content:** 4 chapters x 6 commissions = 24 commissions (`CMS-01-01..CMS-04-06`), 143 items, 69 recipes, 24 outfits, 7 restorations, 12 décor items, 57 story beats, 20 screens, Free Weave sandbox, Swatch Book, Gallery, Story Replay.
- **Systems:** Weave Law engine, blueprint sockets, mannequin assembly + presentation, discovery ledger, Sparks economy, hints (3 tiers) + auto-assist, tutorial (14 steps), exploration-chain feedback, save system with backup/migration, opt-in consent + analytics, accessibility settings (reduced motion, high contrast, colour-blind patterns, text 150%, captions, haptics, audio sliders), keyed localization (English), error handling.
- **Platforms (ASM-002):** Android 8+ (landscape), iOS 15+, Windows 10+ (Steam), macOS 11+.
- **Assets:** 281 base visual assets → 392 generated outcomes; 7 animation sheets + 82 procedural animations; 80 SFX bases → 125 variants; 16 music cues → 19 outputs; 7 haptics; 4 store art pieces; 6 captured screenshots; 1 trailer storyboard (`asset-engine.md`).

#### 1.2 Cut list (out of 1.0, with reasons)

| Item | Decision | Reason |
|---|---|---|
| Online accounts, cloud save, leaderboards, social sharing | OUT | Premium offline title; no network code (no multiplayer module exists) |
| Ads, IAP, subscriptions, battle pass, energy | OUT | Premium one-time purchase; ethics and business model exclude them |
| Daily puzzle, streaks, notifications, live events, seasons | OUT | Retention module NOT APPLICABLE: no return pressure |
| Voice-over | OUT | Text-first story; character motifs only; cost and localization simplicity |
| Additional languages | OUT for launch (`ASM-012`) | English launch; keyed pipeline ready for later languages |
| WebGL build | OUT | Not a target platform for 1.0; no web store policy work |
| Character sprite animation for every customer | OUT | Portraits + Mira sprite only; presentation uses dress-form outfit art (scope control) |
| 3D meshes, cloth simulation physics | OUT | 2.5D pre-rendered sprites with soft 3D look; fabric "sway" is a procedural tween |
| Free Weave sharing/export of outfits as images | OUT | No social or file-export features |
| Extra chapter / expansion | OUT | Not planned (`levels.md` §6); possible future paid expansion only if commissioned |

#### 1.3 Post-launch backlog (updates 1-3, planning only — no live-ops service)

| Update | Window (`ASM`) | Contents | Go/no-go rule |
|---|---|---|---|
| 1.0.x patches | weeks 1-4 | Crash/save fixes, balance and copy tweaks from playtest/telemetry | Confirmed P0/P1 defect or > 5% negative review theme |
| 1.1 "Studio Guests" | ~month 3 | 6 bonus commissions for existing customers using existing auras/materials + 2 décor items (paid or free DLC decision at that time) | Only if launch stability and evaluation are positive; content authored with the same validator pipeline |
| 1.2 "Threads of the Palace" | ~month 5 | Optional new chapter (6 commissions, 1 new aura, 1 restoration) as a paid expansion | Only if 1.1 conversion and sentiment justify; all ethics rules re-audited |

No live-ops, remote config or events; updates are ordinary store builds.

#### 1.4 Definition of done

- **Feature:** code + EditMode/PlayMode tests pass + traceability row updated + accessibility and localization keys present + no P0/P1 in review.
- **Commission:** passes `tools/verify_game_data.py`, human-played on phone and desktop, hints match, time within ±25%, story beats in place.
- **Screen:** matches its `screens-and-ui.md` §2 table, 100% and 150% text layout on the 7-resolution matrix, focus order, animations/audio IDs real.
- **Asset:** registered in `data/asset-register.csv`, prompt/AST/sheet in `asset-engine.md`, acceptance check passed in the real camera, licence logged.
- **Build:** CI green (data verifier, package validator, EditMode tests, PlayMode smoke, size check), smoke list (`test-notes.md` §5) passed, release build strips `QA_DEBUG`.

#### 1.5 Roles and responsibilities (RACI, small team, `ASM-030`)

| Role | Count | Deliverables | Approval authority |
|---|---|---|---|
| Producer / product owner | 1 | Scope, schedule, store, legal sign-off, ethics sign-off | Final scope, release go/no-go |
| Game designer (content) | 1 | `fsm_data.py` content, levels, narrative, economy, playtest scripts | Commission and balance changes |
| Unity developer (lead) | 1 | Architecture, rules, save, UI framework, builds, CI | Technical decisions |
| Unity developer | 1 | UI screens, animation/audio integration, accessibility settings | — |
| Artist / UI designer | 1 | 2.5D art direction, UI kit, asset production and review | Art acceptance |
| Audio designer (0.5) | 0.5 | SFX, music, mixing, haptics | Audio acceptance |
| QA / playtest coordinator (0.5) | 0.5 | Test execution, device matrix, playtest rounds | Test sign-off |
| Legal / privacy reviewer (external, part-time) | as needed | Privacy policy, age rating, trademark check | Legal sign-off |

#### 1.6 Milestones (durations `ASM`; start date to be set at approval)

| Milestone | Duration | Deliverable | Exit criteria | Dependencies |
|---|---|---|---|---|
| M0 Design baseline sign-off | 1 week | This package approved | P0/P1 design gaps closed; assumptions confirmed or accepted | Stakeholder review |
| M1 Prototype (Gate 4) | 2 days build + 1 week test | Greybox 3-commission build + 5-player playtest | Gate 4 pass test met (or REVISE with fix) | Unity project bootstrapped |
| M2 Vertical slice | 4 weeks | Chapter 1 complete (6 commissions) with final art/audio for 2 commissions, save, settings, tutorial | Chapter 1 playable start to finish on phone and PC; smoke list passes | M1, asset batches 1-7 for Ch1 |
| M3 Content production | 14 weeks | Chapters 2-4, all 143 items, 24 outfits, 7 rooms, story, audio, all assets | All 24 commissions pass data validation + human play; asset pack coverage PASS | M2 |
| M4 Beta / content playtest | 3 weeks | Feature-complete build; Round 2 playtest (8 players); accessibility audit; profiling | Playtest thresholds met; budgets met; zero P0/P1 open | M3 |
| M5 Soft launch (mobile) | 2-4 weeks | Store build in 1-2 English markets | Soft-launch gates met (§4) | M4 |
| M6 Launch | 1 week | 1.0 on Play, App Store, Steam; Mac build | Launch checklist complete; store approvals | M5 (can overlap desktop launch) |
| M7 Post-launch 90 days | 12 weeks | Patches + optional DLC plan | §7 plan | M6 |

#### 1.7 Budget assumptions (`ASM`, verify with vendors)

| Item | Assumption | Note |
|---|---|---|
| People time | 5.5 FTE x ~46 weeks ≈ 253 person-weeks | Design 1, Unity 2, Art/UI 1, Audio 0.5, QA 0.5, Producer 1 (shared) |
| Art production | 281 base assets incl. 143 item icons + 38 portraits + 24 outfit illustrations; AI-assisted generation + human clean-up | Largest cost line; batch review |
| Audio | 80 SFX bases, 16 music cues, 7 haptics; original composition + sound design | No sample-library fees assumed; verify |
| Fonts / packages | Fraunces, Atkinson Hyperlegible (OFL, free); Unity licences (existing seats) | $0 licence cost |
| Tools / infrastructure | Git LFS, CI runner, Python (free) | ~$50/month |
| QA devices | 2 Android (low/mid), 1 notched Android, 1 iPhone, 1 Windows laptop, 1 Mac | ~$3,000 once |
| Store fees | Google Play $25 once; Apple Developer $99/year; Steam $100 per app | Verify current fees |
| Legal / privacy | Privacy policy, IP/trademark search, age-rating questionnaires | ~$1,500-3,000 |
| Contingency | 15% | — |

#### 1.8 Build-start gate

Design baseline signed off (M0); P0/P1 design gaps closed; prototype pass criteria agreed (`OQ-010`). Any scope change after sign-off goes to `registers/decision-log.md` and re-runs the affected requirements/tests review.

### 2. Policy register summary

`registers/policy-register.md` holds 14 `POL` rows (`POL-001..POL-014`): App Store Review Guidelines and privacy labels (`POL-001`, `POL-002`), Google Play Data Safety and Families (`POL-003`, `POL-004`), Google Play target API level (`POL-005`), iOS minimum SDK (`POL-006`), Steamworks review and content survey (`POL-007`, `POL-008`), macOS notarization (`POL-009`), PEGI/ESRB/IARC age ratings (`POL-010`, `POL-011`), GDPR/COPPA/CCPA privacy rules (`POL-012`, `POL-013`), Unity licence and asset disclosure (`POL-014`). Each row carries source URL, date checked (2026-12-30), the conservative value used, owner and next review date. Where a limit is time-sensitive the consuming section says **verify current platform policy**.

### 3. Store and launch assets

#### 3.1 Store checklist per platform (verify current requirements for every cell)

| Platform | App icon | Feature/cover image | Screenshots | Video | Short/long description | Keywords/category | Age rating | Submission notes |
|---|---|---|---|---|---|---|---|---|
| Google Play (Android) | `AST-STORE-001` 512x512 (verify current size) | `AST-STORE-004` 1024x500 feature graphic | 6 captured screenshots (`AST-SHOT-001..006`) phone landscape 16:9/20:9 — verify current count/size | Optional preview video from real footage (storyboard `AST-VIDEO-001`) — verify current rules | Short ≤ 80 chars, full ≤ 4000 chars — verify current limits | Puzzle, Casual, Story; keywords in metadata | IARC questionnaire (PEGI 3 / ESRB E expected) | AAB, Data Safety form, privacy policy URL, target API level (`POL-005`), families policy check |
| App Store (iOS) | `AST-STORE-001` 1024x1024 | — (use icon + screenshots) | 6 screenshots, landscape, 6.7"/6.5"/5.5" and iPad if tablet-supported — verify current sizes | Optional preview from real footage | Subtitle ≤ 30, promotional text ≤ 170, description ≤ 4000 — verify current limits | Games / Puzzle / Adventure | Age rating questionnaire (4+ expected) | IPA, App Privacy labels (`POL-002`), privacy policy URL, encryption compliance, minimum iOS (`POL-006`) |
| Steam (Windows) | `AST-STORE-001` | `AST-STORE-002` header capsule 920x430, `AST-STORE-003` library capsule 600x900 — verify current sizes | 6 screenshots at 1920x1080 | Optional trailer from real footage | Short/long description, feature bullets — verify limits | Puzzle, Casual, Story-Rich | Steam content survey (`POL-008`) | Build depots, Steamworks review (`POL-007`), achievements not used |
| macOS | `AST-STORE-001` | `AST-STORE-002` | 6 screenshots at 1920x1080 | Optional | Same description as desktop | Same as Steam | Same rating band | Notarized universal build (`POL-009`), Steam macOS depot or direct |

#### 3.2 Asset list (generated, all in `asset-engine.md` Batch 1)

| File name | Source asset | Dimensions | Format | Size limit | Locale variants | Owner |
|---|---|---|---|---|---|---|
| `store_icon_1024.png` | `AST-STORE-001` | 1024x1024 | PNG opaque | ≤ 1 MB | none | Artist |
| `store_header_920x430.png` | `AST-STORE-002` | 920x430 | PNG opaque | ≤ 2 MB | none | Artist |
| `store_library_600x900.png` | `AST-STORE-003` | 600x900 | PNG opaque | ≤ 2 MB | none | Artist |
| `store_feature_1024x500.png` | `AST-STORE-004` | 1024x500 | PNG opaque | ≤ 1 MB | none | Artist |
| `screenshot_01..06.png` | `AST-SHOT-001..006` (captured from build) | device native | PNG | verify store limits | none (English) | QA + Artist |

#### 3.3 Copy and metadata

- **Short description (≤ 80 chars):** "Weave fashion memories and bring colour back to a grey city."
- **Long description (draft):** "Fashion Studio Merge — The Threads of Memory is a cozy story-driven puzzle adventure about clothes, colours and the memories they carry. As Mira, an apprentice designer in the city of Veloria, you inherit your grandmother's attic studio and discover the Weave Law: combine two fashion items and the new piece carries the aura colours of both. Read each customer's memory brief, deduce the colours their garment and accessory must carry, experiment with cloths, trims and keepsakes, and watch new patterns bloom onto your bench. Dress the mannequin, present the outfit, and bring a district's colour back. — 24 handcrafted commissions across 4 chapters, 143 discoverable items, 69 recipes, 24 collectible outfits, 7 restorable studio rooms. — No timers, no lives, no ads, no in-app purchases. One warm, complete story."
- **Feature bullets:** "Deduce, experiment and discover — a real puzzle, no timers"; "Every outfit tells someone's story — 24 clients and their memories"; "Restore Grandma's studio and the colours of four districts"; "143 patterns and pieces to collect"; "Calm by design: skippable story, free hints, no ads, no purchases".
- **What's New template:** "Small fixes and improvements to the studio. Thank you for playing!"
- **Keywords / category:** Puzzle, Casual, Story-rich, Cozy, Fashion; category Games > Puzzle.
- **Competitor differentiation:** unlike merge-2 item shops, the puzzle is deduction over a colour law and the reward is a character's restored memory; no ads, no energy, no FOMO.
- **Localized metadata:** English for launch; the same English strings are used on every platform until more languages ship.
- **Trademark / similarity summary:** name "Fashion Studio Merge — The Threads of Memory", studio "WaterWheelSite", Veloria, Mira, Odette; trademark search to be completed at M0 (`OQ-013`); no known identical game found in background research (verify at M0).
- **Store copy rule:** never claim retention, revenue, addiction or "best game"; no rankings, no fake scarcity (`references/ethics.md` rule 15).

#### 3.4 Preview video storyboard (18 s, from real footage only)

| Time | Visual | On-screen text | Audio / music | Purpose |
|---|---|---|---|---|
| 0-3 s | Grey street, one lit studio window; thumb drags two cloth cards to pins and presses Weave | "Weave a memory back into colour" | `MUS-002` + `SFX-GP-005` | Hook in the first 3 seconds |
| 3-7 s | Discovery chain: petal bursts, chime pitch climb, item cards fly to the tray | "Read the colours. Find the pattern." | `SFX-GP-007` climbing steps | Show the core discovery loop |
| 7-11 s | Retired Pilot brief → Aviator Twill → Flight Jacket → Windblown Scarf → Present Outfit → reveal + colour bloom | "Every outfit tells a story" | `SFX-GP-018` fanfare | Show the payoff |
| 11-15 s | Quick cuts: Swatch Book filling, Cutting Room restored, Studio Map districts colouring in | "143 patterns. 24 outfits. One studio." | `MUS-013` | Show breadth and progress |
| 15-18 s | Title card over the emblem `AST-BRAND-001` | "Fashion Studio Merge — The Threads of Memory" | music resolves | Name, no pressure copy |

#### 3.5 Screenshot plan (6, real gameplay only)

| # | Source | Caption | Feature proved |
|---|---|---|---|
| 1 | `AST-SHOT-001` studio mid-discovery | "Weave unexpected combinations" | Loom Bench, discovery burst, aura chips |
| 2 | `AST-SHOT-002` brief and blueprint | "Read a memory, weave it back" | Memory Brief, blueprint sockets, aura requirements |
| 3 | `AST-SHOT-003` presentation reveal | "Every outfit tells a story" | Outfit reveal and colour bloom |
| 4 | `AST-SHOT-004` Swatch Book | "Discover 143 patterns and pieces" | Collection |
| 5 | `AST-SHOT-005` restored Cutting Room | "Rebuild Grandma's studio" | Restorations |
| 6 | `AST-SHOT-006` Studio Map restored districts | "Bring Veloria's colours home" | World progression |

Screenshots are captured from release-candidate builds only; no composited UI; captions added in the store listing tool, not baked as misleading content.

### 4. Soft launch and launch/update checklist

- **Soft launch (mobile, 2-4 weeks `ASM`, 1-2 English markets, `ASM-023`):** sample ≥ 500 installs or 2 weeks; metrics: tutorial completion, commission completion by chapter, hint usage, soft-response rate, session length, crash-free sessions, store rating, reviews mentioning unanswered questions; gates: **Proceed** if crash-free ≥ 99.5%, tutorial completion ≥ 70%, D1 return ≥ 25% (informational), rating ≥ 4.2; **Tune** if any funnel step drops > 15% (fix copy/hints, never add pressure); **Fix** if crash or save defect (P0/P1 hotfix before continuing); **Stop** if the core enjoyment median < 3.5 in the content playtest (return to design). Exit criteria recorded in the Decision Log.
- **Launch/update checklist:** all store assets in required formats; privacy policy URL live; consent flow tested; data safety answers match `analytics-privacy.md`; age-rating questionnaire submitted; store copy reviewed against `references/ethics.md`; soft-launch gates met; update process and review response defined; rollback build kept one version back.
- **90-day post-launch plan with rollback:** weeks 1-2 monitor crashes and save reports, hotfix P0/P1; weeks 3-4 tune hints/clues from play data (never difficulty spikes or pressure); weeks 5-8 optional Update 1.1 content (only by the go/no-go rule in §1.3); weeks 9-12 Update 1.2 planning, satisfaction review (Thank You Test trend, reviews), accessibility follow-ups. Every change has a tested build and rollback to the previous version; review responses within 3 business days (`ASM`).

### 5. Legal, privacy and compliance

#### 5.1 Ethics and policy summary

Ethics audit (`ethics-audit.md`): 46 rows, all PASS, 0 open FIX at design level; compliance sign-off owner: producer; build re-audit required before release (`HOLD — verification pending`). No mechanic launches with an open FIX.

#### 5.2 Age rating and content descriptors

- **Target audience band:** 8+ family / casual (`ASM-004`); PEGI 3 and ESRB E expected.
- **Content descriptors:** none expected (no violence, no scary content, no language, no gambling, no purchases, no ads, no UGC, no social features, no data sharing beyond opt-in analytics). IARC/ESRB questionnaires must be completed honestly at submission (`POL-010`, `POL-011`).
- **Child-directed considerations:** no purchases, no external links, no chat, no notification requests, no behavioural advertising; analytics is opt-in with an equal "No thanks" card; the consent text is simple enough to read with a parent. Not enrolled in kids-only store programs; store rating must reflect the questionnaire.

#### 5.3 Privacy policy and data inventory

| Data item | Purpose | Required? | Legal basis | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| `install_id` (random) | Key one install's events | Optional (only if share) | Consent | App-generated | Analytics endpoint (abstract upload adapter) | Until consent withdrawn | Withdraw in Settings clears id + queue | Analytics | Same; no ad id |
| `consent choice` (`share`/`decline`, version, time) | Remember the player's choice | Local only | Legitimate interest (functional) | Consent screen | Not shared | Local until reinstall | Reinstall / reset | Consent | Same |
| Analytics events (`ANL-001..034` params) | Improve onboarding, difficulty, quality | Optional (only if share) | Consent | In-game actions (no PII) | Analytics endpoint | 14 months (`ASM`) | Withdraw in Settings; endpoint deletion on request | Analytics | No behavioural ads; minimal fields |
| Crash/error codes (sanitized) | Stability | Optional (local file only; uploaded only if share) | Consent | App errors | Analytics endpoint if share | Local file replaced on each run | Reinstall | Technical | Same |
| Save file (`save.json`, `save.bak`) | Game progress | Yes (functional) | Contract / legitimate interest | Local gameplay | Never shared | Until reset/reinstall | Settings → Reset progress; uninstall | None (local only) | Same |

- **Privacy policy outline:** what is collected (above), why, how long, how to withdraw/delete, contact email, children's section, changes policy, third-party processors (analytics endpoint only), data location; no sale of data.
- **Consent flow summary:** `SCR-CONSENT-01` equal cards, default off, change in Settings (`analytics-privacy.md` §1).
- **Regional requirements to verify with legal review:** GDPR (EU/UK), CCPA/CPRA (California), COPPA (US under-13), platform data safety labels (`POL-012`, `POL-013`) — legal review at M0 (`OQ-013`).
- **Data minimisation:** no location, contacts, microphone, camera, photos, or account; no advertising identifier.

#### 5.4 Ad and IAP disclosures

**No ads. No in-app purchases. No subscriptions.** Store listings state "No ads, no in-app purchases" truthfully. There are no prices in-game; the one-time store price is shown by the store. Refunds/support follow the platform's standard store process (support contact in the store listing).

#### 5.5 Licence register

| Asset / Package ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `LIC-001` | Fraunces (display font) | Undercase Type via Google Fonts | Font | SIL Open Font License 1.1 | Yes | No (OFL: not required for embedding; notice kept) | Yes | fonts.google.com/specimen/Fraunces | 2026-12-30 |
| `LIC-002` | Atkinson Hyperlegible (body font) | Braille Institute via Google Fonts | Font | SIL Open Font License 1.1 | Yes | No | Yes | fonts.google.com/specimen/Atkinson+Hyperlegible | 2026-12-30 |
| `LIC-003` | Unity 6 LTS, URP, Input System, TextMeshPro, Addressables, Test Framework | Unity Technologies | Code / engine | Unity licence terms (per seat) | Yes | No | No | unity.com/legal | 2026-12-30 |
| `LIC-004` | Python 3 standard library (tools/) | Python Software Foundation | Tool | PSF License 2.0 | Yes | No | Yes | python.org/psf/license | 2026-12-30 |
| `LIC-005` | Generated art and audio outputs (`asset-engine.md`) | Original work for WaterWheelSite (AI-assisted generation, human-reviewed) | Art / audio | Assignments held by WaterWheelSite | Yes | No | Yes | Disclosure per store policy (`POL-014`) | 2026-12-30 |
| `LIC-006` | Gameplay design skill (`gameplay-skill/`) | WaterWheelSite `game-dev-unity-skills` | Process | Org-internal | N/A (not shipped) | No | Yes | org repo | 2026-12-30 |
| `LIC-007` | Platform research handbook | WaterWheelSite `game-dev-unity-skills` | Reference | Org-internal | N/A (not shipped) | No | Yes | org repo | 2026-12-30 |
| `LIC-008` | Git LFS | GitHub / contributors | Tool | MIT | Yes | No | N/A | git-lfs.com | 2026-12-30 |
| `LIC-009` | Commissioned music/SFX contracts (when produced) | Freelance audio (vendor chosen at M2, `OQ-008`) | Audio | Work-for-hire assignment | Yes | No | Yes | contract on file | at M2 (`OQ-013`) |
| `LIC-010` | NUnit (via Unity Test Framework) | NUnit Project | Test library | MIT | Yes | No | No | nunit.org | 2026-12-30 |

#### 5.6 IP clearance

- **Trademark / name search** for "Fashion Studio Merge — The Threads of Memory" and "Veloria" (game context): scheduled at M0 (`OQ-013`); no known conflict in background research; record findings in the Decision Log.
- **Similarity review:** mechanics (aura-union combine + blueprint deduction) are original to this design; no existing game assets, art, characters, names, UI or audio copied; all characters, names, story beats and item names are original to this package.
- **AI disclosure:** generated art/audio is disclosed in store submissions where the platform requires it (`POL-014`); human review and acceptance checks apply to every generated asset.
- **Ownership:** commissioned audio/music assigned to WaterWheelSite by contract.

#### 5.7 Terms, support and incident handling

- **Terms/EULA:** short plain-language terms (licence to play, no warranty, privacy link) — Steam/mobile store EULA acceptable if legal review agrees; no user accounts.
- **Support:** support email and FAQ in the store listing; review responses within 3 business days (`ASM`).
- **Security:** no secrets in client, no PII in logs, no unnecessary permissions (Android: no permissions beyond network if analytics is on; iOS: none beyond local storage).
- **Incident process:** detect → disable via build rollback or consent kill (no remote kill switch exists; store update within 72 h) → notify owner → fix → document in the Decision Log. Privacy/purchase/ad-policy incidents are P0.

### 6. Risk register summary

`registers/risk-register.md` holds 16 active risks (`RSK-001..016`) covering: core loop not fun (guesswork/too easy), clues too opaque, content-scale inconsistency, low-end performance, save corruption/data loss, accessibility defects, localization expansion, scope/budget overrun, asset generation quality/consistency, policy change/rejection, age-rating misclassification, AI-disclosure requirements, playtest recruitment, team capacity, story pacing/boredom, trademark conflict.

### 7. Documentation handoff and sign-off

| Role | Name | Decision | Date | Exceptions with owner |
|---|---|---|---|---|
| Producer / product owner | (to sign) | Design baseline approved (pending M0) | — | — |
| Game designer | (to sign) | Content and economy baseline approved | — | — |
| Unity lead | (to sign) | Technical plan feasible | — | — |
| Art lead | (to sign) | Art direction and asset plan approved | — | — |
| QA lead | (to sign) | Test plan and playtest protocol approved | — | — |
| Legal / privacy reviewer | (to sign) | Privacy policy, rating, licences reviewed | — | — |

### 8. Acceptance checklist

- [x] Every platform policy item has a `POL` entry with source, date, owner and next review (`registers/policy-register.md`, 14 rows).
- [x] Store assets, copy, preview video and screenshot plan are specified per platform (§3).
- [x] Soft launch plan has a 2-4 week window, metrics and go/no-go decision gates (§4).
- [x] MVP scope, cut list, roles, milestones, budget assumptions and a ≥ 10-row risk register exist (§1, `registers/risk-register.md` 16 rows).
- [x] Age rating, privacy policy, data inventory, consent, children's rules and disclosures specified (§5).
- [x] Every third-party asset/package is in the licence register (§5.5, 10 rows).
- [x] Trademark and similarity check is scheduled and logged (`OQ-013`); similarity review recorded (§5.6).
- [x] 90-day post-launch plan has rollback and a review cadence (§4).
- [x] Legal/privacy sign-off owner and date are recorded as sign-off lines pending (no false claim of sign-off).
- [x] No store copy violates `references/ethics.md` rule 15 (no guaranteed retention, revenue or addiction).

**Compliance note:** this is a checklist-level Standard output; legal review, trademark search, rating questionnaire and sign-off are pending (`OQ-013`) and recorded honestly.

## 17. Ethics audit

## Ethics Audit — Fashion Studio Merge: The Threads of Memory

Owner: product owner (compliance sign-off). Rules and questions are owned by `references/ethics.md` (hard rules 1-15, Thank You Test, `EQ-01`..`EQ-21`). This is the **Standard preset: full audit** across every active mechanic, screen, offer, notification and retention feature. Preset audit rule: no open FIX at release.

**Feature inventory audited:** all 14 mechanics (`MECH-001..014`), all 20 screens (`SCR-*`), the Weave Law and soft responses, discovery/chain, blueprint sockets, mannequin/present, hints and auto-assist, tutorial, economy (Sparks, badges, restorations, décor), collections, Free Weave, story beats, consent and analytics, settings/accessibility, error handling and store copy. Features that do not exist are recorded explicitly: no ads, no IAP, no purchases, no paid randomness, no notifications, no streaks/daily rewards/live events, no social features, no external links, no UGC.

| Audit ID | Feature (ID) | Question ID | Result (PASS / FIX) | Evidence | Fix owner and date | Re-audit result |
|---|---|---|---|---|---|---|
| `ETH-001` | Weave Law discovery (`MECH-001`, `MECH-002`) | `EQ-01` | PASS | Rewards come only from skill/play: `mechanics.md` §3.2-3.4; recipe results are deterministic (`data/catalog.json`, 69 recipes verified by `tools/verify_game_data.py`); no payment or randomness path exists | — | — |
| `ETH-002` | Weave Law discovery (`MECH-001`) | `EQ-16` | PASS | Serves competence and curiosity: aura chips + `AST-UI-049` Weave Law card make predictions learnable; `reward-map.md` `DM-007`/`DM-008` | — | — |
| `ETH-003` | Soft responses (`MECH-007`) | `EQ-04` | PASS | No fail state, no punishment: `mechanics.md` §3.2, §8; wrong pairs cost nothing, captions teach the rule; `DM-004..006` | — | — |
| `ETH-004` | Blueprint sockets (`MECH-003`) | `EQ-04` | PASS | Exact-kind/exact-aura matching with unique catalog solutions (verified for all 24 commissions); no difficulty spike built to sell help (no help is sold); Tier-1 hints name the exact auras | — | — |
| `ETH-005` | Discovery chain (`MECH-009`) | `EQ-01` | PASS | Chain escalates chime pitch only (C5..E6, cap 8, `SFX-GP-007/008`); it never changes Spark awards (`mechanics.md` §3.4) and is never tied to payment or chance | — | — |
| `ETH-006` | Discovery chain feedback | `EQ-09` | PASS | No near-miss or "almost" prompts are used; chain feedback is truthful (the chain step equals the number of consecutive discoveries) | — | — |
| `ETH-007` | Keepsake memory weaving (`MECH-004`) | `EQ-16` | PASS | Serves relatedness: the customer's keepsake is woven and pinned; no manipulative character pressure — customers never beg or guilt (`narrative.md` §4 texts) | — | — |
| `ETH-008` | Present Outfit (`MECH-005`, `SCR-PRESENT-01`) | `EQ-08` | PASS | Clear stopping point after every commission: the payoff ends in the result screen (`SCR-RESULT-01`) with a calm next-step preview; no timer or trap (`screens-and-ui.md` `SCR-RESULT-01`) | — | — |
| `ETH-009` | Present Outfit payoff (`DM-013`) | `EQ-21` | PASS | Thank You Test: the payoff celebrates the player's finished outfit and a customer's returned memory; nothing is asked of the player afterwards | — | — |
| `ETH-010` | Sparks economy (`MECH-010`, `economy.md`) | `EQ-01` | PASS | Sparks are earned only by first completion (+ discovery/Clean Weave/Unaided bonuses) — skill and play only; replays pay 0; no purchase exists (`economy.md` §2-3) | — | — |
| `ETH-011` | Sparks economy fairness | `EQ-04` | PASS | Base rewards alone fund every restoration before it is needed (`tools/simulate_economy.py`: 10,000 runs, 0 soft locks); bonus caps do not create difficulty spikes | — | — |
| `ETH-012` | Sparks economy and help | `EQ-15` | PASS | No paid hints or boosters exist; hints are free and unlimited (`MECH-008`); nothing is sold | — | — |
| `ETH-013` | Restorations (`MECH-011`, `RST-01..07`) | `EQ-05` | PASS | Free player completes everything: total minimum-path balance ends at 470 Sparks after all 7 rooms (610 total cost) on base rewards alone; `economy.md` §3 | — | — |
| `ETH-014` | Décor shelf (`DCR-01..12`) | `EQ-05` | PASS | Cosmetic only; unlocked after all rooms; never required for completion; cannot dead-end (purchases optional) | — | — |
| `ETH-015` | Free Weave sandbox (`MECH-013`, `SCR-FREEWEAVE-01`) | `EQ-16` | PASS | Serves autonomy: free experimentation with every unlocked material, no rewards, banner states "Sandbox - no rewards" (`AST-UI-057`) | — | — |
| `ETH-016` | Pattern Notes hints (`MECH-008`, `SCR-HINT-01`) | `EQ-15` | PASS | Free, unlimited, no purchase prompt, never required; three tiers generated from the validated solution (`data/commissions.json` `hints`); opening only removes the optional Unaided bonus | — | — |
| `ETH-017` | Auto-assist nudge (`mechanics.md` §7) | `EQ-15` | PASS | Offered once after 3 soft responses, once more after 6; never nagging, never a purchase prompt; declining is remembered (`mechanics.md` §7) | — | — |
| `ETH-018` | Tutorial (`SCR-STUDIO-01` tutorial, `TUT-001..014`) | `EQ-12` | PASS | No ads of any kind exist; no purchase prompts; tutorial skippable and replayable (`mechanics.md` §6) | — | — |
| `ETH-019` | Tutorial and onboarding | `EQ-10` | PASS | No purchase prompts during tutorial or gameplay (no purchases exist); `SCR-STUDIO-01`, `SCR-BRIEF-01` contain no store links | — | — |
| `ETH-020` | Tutorial and onboarding | `EQ-16` | PASS | Teaches one idea at a time with safe practice (`TUT-001..014`); wrong input receives a gentle wobble, no punishment | — | — |
| `ETH-021` | Commission result afterglow (`SCR-RESULT-01`) | `EQ-08` | PASS | Ends with closure, saved state, tidy summary and a gentle next-step preview; no pressure timer, no guilt (`screens-and-ui.md` `SCR-RESULT-01`) | — | — |
| `ETH-022` | Studio Map (`SCR-MAP-01`, `MECH-011`) | `EQ-16` | PASS | Shows the next reward/progress element (next node, next room) without urgency; locked nodes explain the prerequisite (`ANM-UI-008` + toast) | — | — |
| `ETH-023` | Swatch Book and Gallery (`MECH-012`, `SCR-SWATCH-01`, `SCR-GALLERY-01`) | `EQ-16` | PASS | Collections show partial progress from the start (`{found}/143`, `{done}/24`) and never nag; completion is optional | — | — |
| `ETH-024` | Memory Pages story (`MECH-014`, `SCR-STORY-01`) | `EQ-06` | PASS | All 57 beats reviewed (`narrative.md` §4): no guilt, shame, scolding or over-promising; every beat skippable; the antagonist is treated with empathy (`STB-052`, `STB-053`) | — | — |
| `ETH-025` | Memory Pages story pacing | `EQ-08` | PASS | Beats appear at chapter/commission boundaries only; max two short lines; skippable; never mid-weave (`narrative.md` §1) | — | — |
| `ETH-026` | Consent screen (`SCR-CONSENT-01`) | `EQ-20` | PASS | Equal-prominence cards `AST-UI-052-share` / `AST-UI-052-decline`; default off; closing without choosing leaves analytics off; withdraw in Settings; rejecting does not block play (`analytics-privacy.md` §1) | — | — |
| `ETH-027` | Analytics events (`ANL-001..034`) | `EQ-20` | PASS | No event transmitted before consent; capped offline queue; sanitized; no PII; consent withdrawal clears the queue (`analytics-privacy.md` §1-2) | — | — |
| `ETH-028` | Settings and accessibility (`SCR-SETTINGS-01`, `accessibility-localization.md`) | `EQ-19` | PASS | Independent toggles: sound, music, sfx, haptics, reduced motion, high contrast, colour-blind patterns, text 150%, captions; sound-off and reduced-motion full playthroughs in `test-notes.md` `TC-A11Y-004/005`; contrast measured by `tools/check_contrast.py` (all PASS) | — | — |
| `ETH-029` | Ads (none exist) | `EQ-11` | PASS | `N/A — no ads, no ad placements, no rewarded offers (premium one-time purchase)`; `monetization` module NOT APPLICABLE | — | — |
| `ETH-030` | Ads in tutorial (none exist) | `EQ-12` | PASS | No ads exist anywhere, including the tutorial | — | — |
| `ETH-031` | Fail screen (none exists) | `EQ-13` | PASS | No fail screen, no interstitials, no purchase prompts; soft responses return the items with a caption; there is nothing to retry | — | — |
| `ETH-032` | Rewarded continue-after-fail (does not exist) | `EQ-14` | PASS | `N/A — no ads, no continue-after-fail mechanic; the game has no fail state` | — | — |
| `ETH-033` | Paid hints / boosters (none exist) | `EQ-15` | PASS | No purchasable hints or boosters exist; all help is free and unlimited (`MECH-008`) | — | — |
| `ETH-034` | No paid randomness or gambling look-alikes | `EQ-01`, `EQ-02` | PASS | No loot boxes, gacha, spins, card packs or chance rewards; no slot/jackpot imagery; Spark count-up uses a brass coin and counting digits, not reels; sound brief avoids coin-jackpot sounds (`spec_audio.py` avoid lists) | — | — |
| `ETH-035` | No fake urgency or scarcity | `EQ-03` | PASS | No countdowns, timers, "last chance" or limited offers exist; the map and results show truthful next steps; previews match rewards (`reward-map.md` §2) | — | — |
| `ETH-036` | No pay-to-win | `EQ-04` | PASS | No purchases exist; difficulty is fixed and data-validated; no spike sells help | — | — |
| `ETH-037` | No paywalled completion | `EQ-05` | PASS | Every commission, room, collection entry, story beat, the ending and all décor are completable for free (the only payment is the one-time game price); `economy.md` §3 proves the minimum path funds all rooms | — | — |
| `ETH-038` | All copy (UI, story, store) | `EQ-06` | PASS | Copy review: no guilt, shame, scolding, panic or over-promising; error copy is blameless (`SCR-ERROR-01` "A thread slipped"); store copy forbids retention/revenue/addiction claims (`release-legal.md` §3) | — | — |
| `ETH-039` | Streaks, daily rewards, events (none exist) | `EQ-07` | PASS | `N/A — no streaks, daily rewards, events or offline earnings exist; missing a day costs nothing` (`retention` module NOT APPLICABLE) | — | — |
| `ETH-040` | Near-miss feedback (not used) | `EQ-09` | PASS | No near-miss prompts exist; soft responses state the rule, not "so close!" and are never tied to chance or payment (`mechanics.md` §8) | — | — |
| `ETH-041` | Purchase prompts in gameplay/failure (none exist) | `EQ-10` | PASS | No purchase prompts anywhere; there are no purchases and no shop; the only first-launch overlay is the consent screen | — | — |
| `ETH-042` | Notifications (none exist) | `EQ-17` | PASS | `N/A — no notifications are sent; no permission is requested` | — | — |
| `ETH-043` | Children protection (`narrative.md`, `SCR-CONSENT-01`) | `EQ-18` | PASS | Family-friendly 8+ content; no social pressure, no chat, no external links, no purchases, no manipulative characters; the only data is opt-in anonymous analytics; consent copy is written in plain language a child can read with a parent; no behavioural advertising | — | — |
| `ETH-044` | Error handling and recovery (`SCR-ERROR-01`) | `EQ-06` | PASS | Friendly plain language, never blames the player, never shows raw codes; Retry is the primary action; backup recovery is silent and calm | — | — |
| `ETH-045` | Store copy and marketing claims (`release-legal.md` §3) | `EQ-03`, `EQ-06` | PASS | No guaranteed retention, revenue, addiction or "last chance" claims; screenshots use real gameplay only (`AST-SHOT-001..006` are captured from builds); trailer uses real footage | — | — |
| `ETH-046` | Whole game experience (Thank You Test) | `EQ-21` | PASS | Would the player be glad tomorrow that they played and spent what they spent? Expected **yes**: a calm, self-paced discovery puzzle, warm stories with no guilt, a fair one-time price, and ~3 hours of authored content plus a 143-item collection; the Thank You question is also asked in-game at the ending (`analytics-privacy.md` §3) | — | — |

### Summary

| Metric | Value |
|---|---|
| Audit rows | 46 (`ETH-001..ETH-046`) |
| Questions covered | `EQ-01`..`EQ-21` (all 21 covered, several by multiple rows) |
| PASS | 46 |
| FIX | 0 (0 open FIX) |
| N/A-with-reason features | ads, IAP, purchases, paid randomness, notifications, streaks/daily rewards/events, fail screen, rewarded continue, in-game rate prompt |

**Thank You Test (narrative form):** *Would the player be glad tomorrow that they played and that they spent what they spent?* — Yes: the game gives a quiet, skilful creative puzzle; it never pressures, shames, times or monetises the player beyond the single purchase; it ends with a warm, complete story; and its rewards (discoveries, outfits, restored studio) are earned by the player's own thinking.

### Re-audit triggers

Re-run this audit whenever a feature, screen, copy string, price, economy value, analytics event or accessibility setting changes. Any `FIX` row must name the change, owner, date and re-audit result — **no mechanic, screen or copy may launch with an open FIX**.

**Compliance note:** all 46 rows are PASS at design level (2026-12-30); build-level re-audit (real copy in build, real consent flow, real settings) is `HOLD — verification pending` until a Unity build exists (`test-notes.md` §6).

## 18. Asset prompt pack (summary)

The full prompt pack is `asset-engine.md` (543 generated outputs and 91 source-only rows). Its header and coverage audit:

# Asset Generation Prompts — Fashion Studio Merge: The Threads of Memory

Generated 2026-12-30 from `tools/spec_assets.py`, `tools/spec_anim.py`, `tools/spec_audio.py` and `tools/fsm_data.py`. Owners: art lead (visuals), audio lead (sound and music). Look rules and the asset contract live in `art-assets.md`; animation and audio registers live in `animation-audio.md`. Every prompt below is standalone and repeats the 2.5D look tokens.

## 1. Summary and coverage audit

| Metric | Count |
|---|---|
| Total generated outputs | 543 |
| Visual assets (UI, brand, backgrounds, map, characters, VFX sheets, item icons, outfit art, store) | 392 |
| Animation sprite sheets (Mira and tutorial hand) | 7 |
| Audio SFX variant outputs | 125 |
| Music outputs (tracks and stems) | 19 |
| Store and launch generated assets (in visual count) | 4 |
| Source-only assets (fonts, procedural ANM rows, captured screenshots, video storyboard) | 91 |
| Missing assets (must be 0) | 0 |
| Prompt check failures (must be 0) | 0 |

### Coverage table

| Source | Required asset IDs | Prompts written | Missing | Notes |
|---|---|---|---|---|
| Asset inventory (`AST-*` outputs) | 392 | 392 | 0 | UI 153, brand 4, backgrounds and map 32, characters 38, VFX sheets 18, item icons 119, outfit art 24, store 4 |
| Animation spec sheets (`ANM-*-sheet`) | 7 | 7 | 0 | `ANM-CHAR-001-sheet`..`ANM-CHAR-005-sheet`, `ANM-TUT-001-sheet`, `ANM-TUT-002-sheet` |
| Audio spec SFX (`SFX-*` variants) | 125 | 125 | 0 | 80 bases, 125 variant outputs |
| Audio spec music (`MUS-*` stems) | 19 | 19 | 0 | 16 cues, 19 outputs |
| Store and launch generated assets | 4 | 4 | 0 | listed in Batch 1; screenshots and video are source-only |
| **Total** | **543** | **543** | **0** | |

**Coverage result: PASS — zero missing prompts.** 543 generated outputs + 91 source-only items. No `TEMP-ASSET` placeholder remains in this pack.

Batch index:

| Batch | Contents | Rows |
|---|---|---|
| 1 | Brand emblem, splash, app icon, menu key art, store art | 8 |
| 2 | Parallax backgrounds (4 chapters x 4 layers), map plates, restoration vignettes | 32 |
| 3 | Character memory portraits | 38 |
| 4 | Item icons (`AST-ITEM-001`..`AST-ITEM-119`) | 119 |
| 5 | Outfit presentation art (`AST-OUTFIT-001`..`AST-OUTFIT-024`) | 24 |
| 6 | UI kit outputs (buttons, cards, panels, map nodes, icons) | 153 |
| 7 | VFX sprite sheets and animation sheets | 25 |
| 8 | SFX variants | 125 |
| 9 | Music tracks and stems | 19 |
| 10 | Source-only and non-generated assets | 91 |

## 19. Register snapshots

### 19.1 Requirements (`registers/requirements.md`)

### Requirements Register

Owned by the producer/designer. Requirement IDs are identical in every file. Status: `Specified` (design complete; build verification `HOLD`). Priority per `references/quality-gates-and-validation.md` (P0 crash/data loss/blocker; P1 core play/progression/save/accessibility; P2 secondary; P3 polish).

| REQ ID | Statement | Area | Priority | Source | Acceptance criterion | Verification method | Test IDs | Status |
|---|---|---|---|---|---|---|---|---|
| `REQ-001` | Two different items of matching Weave shape combine, when a recipe exists, into a new item whose aura set is the sorted union of the ingredients' auras (size ≤ 2); grey items carry the empty aura set | Mechanics | P0 | `mechanics.md` §3.2; `MECH-001` | 69 recipes satisfy the Weave Law invariant; all four shapes match kinds | Automated (EditMode + Python verifier) | `TC-GP-001`, `TC-GP-006`, `TC-GP-024` | Specified |
| `REQ-002` | Same-item pairs (Knot), aura unions of 3+ (Fray), valid-shape pairs without a recipe (NoResonance) and invalid shapes return items with a plain-language caption and no cost | Mechanics | P0 | `mechanics.md` §3.2, §8; `MECH-007` | All four soft responses implemented; zero state loss; captions match the rules | Both | `TC-GP-002`, `TC-GP-003`, `TC-GP-004`, `TC-GP-005` | Specified |
| `REQ-003` | Blueprint sockets accept only the exact kind and the exact aura set; each commission's garment and accessory requirement is unique in the catalog | Mechanics/Content | P0 | `mechanics.md` §3.3; `data/commissions.json` | 24/24 requirements unique; subset and wrong-kind rejected | Automated | `TC-GP-007`, `TC-GP-008`, `TC-GP-009`, `TC-GP-010`, `TC-GP-026` | Specified |
| `REQ-004` | Present Outfit is enabled only when the three mannequin sockets are valid and commits the win, records the outfit and starts the presentation | Mechanics | P0 | `mechanics.md` §3.3; `MECH-005` | Win condition exact; skip lands on committed end state | Both | `TC-GP-011`, `TC-GP-012`, `TC-GP-013` | Specified |
| `REQ-005` | All 24 commissions are data-driven, solvable, reachable in order, with unique targets and replayable canonical paths | Content | P0 | `levels.md` §3; `data/commissions.json` | `tools/verify_game_data.py` PASS (2,305 checks) and Unity replay parity | Automated | `TC-DAT-002`, `TC-GP-024` | Specified |
| `REQ-006` | First-time discoveries are permanent in the Swatch Book (143 items, 69 recipes) and pay the +4 discovery bonus exactly once per item | Mechanics/Economy | P0 | `mechanics.md` §3.4; `MECH-002` | 143 items discoverable; bonus counted once ever | Automated | `TC-GP-020`, `TC-GP-027`, `TC-ECN-002` | Specified |
| `REQ-007` | Pattern Notes are free, unlimited 3-tier hints generated from the canonical solution; auto-assist offers once after 3 and once after 6 soft responses | Support | P1 | `mechanics.md` §7; `MECH-008` | Hints never wrong; offers at most twice; no purchase prompt | Both | `TC-GP-022`, `TC-GP-023` | Specified |
| `REQ-008` | No-fail design: no timer, lives, move cap, score or currency cost for weaving; Clear Bench is free | Mechanics | P0 | `mechanics.md` §3.3; `profile.md` | No such limit exists in data or UI; Clear Bench costs 0 | Manual + code review | `TC-GP-018` | Specified |
| `REQ-009` | Tutorial: 14 steps in CMS-01-01, skippable at step 1, replayable from Settings, no ads/purchases, accessibility variants | Onboarding | P1 | `mechanics.md` §6; `TUT-001..014` | 14 steps in order; skip and replay persist; sound-off/reduced-motion/keyboard paths | Manual | `TC-TUT-001`, `TC-TUT-002`, `TC-TUT-003`, `TC-TUT-004`, `TC-TUT-005`, `TC-TUT-006` | Specified |
| `REQ-010` | Controls: touch, mouse, keyboard and controller-ready intents with drag and tap-tap parity; 48 dp targets; 300 ms debounce; drag rules | Interaction | P1 | `mechanics.md` §2 | All control mappings implemented; debounce and drop radii match | Both | `TC-UI-007`, `TC-GP-014`, `TC-GP-015`, `TC-GP-016`, `TC-GP-017`, `TC-GP-028` | Specified |
| `REQ-011` | Progression: 4 chapters x 6 commissions in order; chapter finales use the extended presentation; restorations appear at gates | Progression | P1 | `levels.md` §1; `economy.md` §4 | Nodes open in order; 5 story commissions; gates match data | Automated + manual | `TC-GP-013`, `TC-ECN-004` | Specified |
| `REQ-012` | Sparks economy: base 30/40/50/60 by chapter, +4 discovery, +10 Clean Weave, +10 Unaided; cap 9,999; replay pays 0; free player completes everything | Economy | P1 | `economy.md` §2-3 | Award formula exact; minimum path funds all rooms; simulator 10,000 runs PASS | Automated | `TC-GP-021`, `TC-GP-025`, `TC-ECN-001`, `TC-ECN-002`, `TC-ECN-003`, `TC-ECN-006`, `TC-ECN-007`, `TC-ECN-008` | Specified |
| `REQ-013` | Seven studio restorations in fixed order cost 30/40/60/80/80/120/200 Sparks (610 total) and unlock the listed base materials with a visible room change | Progression | P1 | `economy.md` §5; `RST-01..07` | Costs, order, unlocks and effects match `data/catalog.json` | Automated + manual | `TC-ECN-004` | Specified |
| `REQ-014` | Décor: 12 cosmetic items, 40-120 Sparks each, available only after RST-07; no gameplay effect | Progression | P3 | `economy.md` §5; `DEC-01..12` | Unavailable before RST-07; each bought once; gameplay unchanged | Automated | `TC-ECN-005` | Specified |
| `REQ-015` | Story: 57 skippable beats of at most two short lines on Memory Pages; replay archive; no guilt or shame copy | Narrative | P2 | `narrative.md` §4; `STB-001..057` | All 57 beats skippable; text matches `tools/fsm_story.py`; archive replays | Automated + manual | `TC-DAT-003`, `TC-ETH-003` | Specified |
| `REQ-016` | Free Weave sandbox unlocks after CMS-02-06: no blueprint, no rewards, all unlocked materials and discoveries | Mechanics | P2 | `mechanics.md` §9; `SCR-FREEWEAVE-01` | Unlock condition exact; no Sparks awarded | Both | `TC-ECN-005` | Specified |
| `REQ-017` | 20 screens and popups with defined navigation, back rules, popup stack, focus order and rapid-tap rules | UI | P1 | `screens-and-ui.md` §1-2 | All 20 screens exist with spec fields; back/stack rules match | Manual | `TC-UI-001`, `TC-UI-002` | Specified |
| `REQ-018` | Visual 2.5D look is applied consistently with the elevation tokens; no flat unshaded final rectangles | Art | P2 | `art-assets.md` §2 | Art review against the 2.5D look system | Manual | `TC-ART-002` | Specified |
| `REQ-019` | Every asset has a contract row, a real prompt or source-only entry; 543 generated prompts + 91 source-only; zero TEMP-ASSET at release | Art | P2 | `art-assets.md`, `asset-engine.md` | Coverage audit PASS; zero placeholders in release | Automated + manual | `TC-DAT-004`, `TC-ART-001`, `TC-ART-003` | Specified |
| `REQ-020` | 113 animation definitions incl. button states, ambient loops, discovery/present sequences and reduced-motion alternatives | Animation | P2 | `animation-audio.md` §2 | All ANM IDs resolve; button travel equals bevel height; reduced-motion variants exist | Manual + automated IDs | `TC-ANI-001`, `TC-ANI-002`, `TC-ANI-003`, `TC-ANI-005`, `TC-ANI-006` | Specified |
| `REQ-021` | Audio: 80 SFX bases / 125 variants, 16 music cues / 19 outputs, adaptive studio layers, mixer, −16 LUFS target, 7 haptics | Audio | P2 | `animation-audio.md` §4-7 | Pitch ladder, quiet dip, layers, ducking and haptics behave as specified | Manual | `TC-AUD-001`, `TC-AUD-002`, `TC-AUD-003`, `TC-AUD-004`, `TC-AUD-006` | Specified |
| `REQ-022` | Accessibility: contrast ≥ 4.5:1 text / 3:1 UI, colour-blind patterns + letters, sound-off and reduced-motion playthroughs, text 150%, keyboard, screen reader labels, high contrast, haptics toggle | Accessibility | P1 | `accessibility-localization.md` §1 | All checks pass on a build; contrast measured PASS at design level | Automated + manual | `TC-A11Y-001`, `TC-A11Y-002`, `TC-A11Y-003`, `TC-A11Y-004`, `TC-A11Y-005`, `TC-A11Y-006`, `TC-A11Y-007`, `TC-A11Y-009`, `TC-A11Y-010`, `TC-UI-005`, `TC-UI-008`, `TC-UI-009` | Specified |
| `REQ-023` | Localization: keyed strings only, English launch, fonts OFL, +40% expansion tolerance, no text baked into images | Localization | P2 | `accessibility-localization.md` §2 | No baked text; pseudo-loc pass | Manual + automated IDs | `TC-A11Y-008`, `TC-UI-005` | Specified |
| `REQ-024` | Save: atomic versioned save + backup, migration chain, corruption recovery, clock-safe (no timers), crash recovery | Save | P0 | `technical-plan.md` §4 | All six save tests pass | Automated + manual | `TC-SAV-001`, `TC-SAV-002`, `TC-SAV-003`, `TC-SAV-004`, `TC-SAV-005`, `TC-SAV-006` | Specified |
| `REQ-025` | Analytics: 34 consent-gated events, no transmission before consent, capped offline queue (200), dedupe, sanitized | Analytics | P2 | `analytics-privacy.md` §1-2 | Event schema implemented; gate and cap verified | Automated | `TC-ANL-001`, `TC-ANL-005`, `TC-ANL-006` | Specified |
| `REQ-026` | Consent: first-launch equal-prominence choice, default off, reject as easy as accept, withdraw in Settings, rejecting keeps play | Privacy | P0 | `analytics-privacy.md` §1; `SCR-CONSENT-01` | Cards equal; decline blocks all transmission; withdrawal clears queue | Automated + manual | `TC-UI-006`, `TC-ANL-002`, `TC-ANL-003`, `TC-ANL-004`, `TC-ETH-004` | Specified |
| `REQ-027` | Performance: 60 FPS target, 30 FPS floor on low-end, budgets for memory/draw calls/load/build size, 30-minute soak | Performance | P1 | `technical-plan.md` §6 | Measured within budget on target devices | Manual profiling | `TC-PRF-001`, `TC-PRF-002`, `TC-PRF-003`, `TC-PRF-004`, `TC-PRF-005` | Specified |
| `REQ-028` | Platforms: Android 8+, iOS 15+, Windows 10+, macOS 11+; lifecycle, back, focus loss, safe areas, resize | Platform | P1 | `technical-plan.md` §7 | All lifecycle cases pass on each platform | Manual | `TC-PLT-001`, `TC-PLT-002`, `TC-PLT-003`, `TC-PLT-004`, `TC-PLT-005` | Specified |
| `REQ-029` | Ethics: every hard rule of `references/ethics.md` honoured; full audit all PASS; no ads, purchases, urgency, guilt or dark patterns | Ethics | P0 | `ethics-audit.md` | 46/46 ETH rows PASS; copy review clean | Manual + automated | `TC-ETH-001`, `TC-ETH-002`, `TC-ETH-003`, `TC-ETH-004`, `TC-ETH-005` | Specified |
| `REQ-030` | Release & legal: store assets, copy, age rating, privacy policy, data inventory, licence register (10 items), production plan, 16 risks | Release | P2 | `release-legal.md` | Checklist complete; sign-off lines recorded | Manual | `TC-REL-002`, `TC-REL-003` | Specified |
| `REQ-031` | Content validation runs at build/import: the JSON catalog and commissions pass the same checks as the Python verifier; invalid data fails the build | Content pipeline | P1 | `technical-plan.md` §2; `GAME-CONTENT-21` | Importer rejects invalid data; build fails | Automated | `TC-DAT-001`, `TC-DAT-005` | Specified |
| `REQ-032` | Discovery chain: chimes climb the pentatonic ladder (steps 1-8, C5..E6), reset on soft response or present, never change Spark awards | Feedback | P3 | `mechanics.md` §3.4; `MECH-009` | Pitch steps verified; rewards unchanged | Both | `TC-GP-019`, `TC-AUD-002` | Specified |
| `REQ-033` | Studio Map: 24 commission nodes in 4 districts with locked/available/completed/story states, district colour progress and 7 restoration nodes | UI/Progression | P2 | `screens-and-ui.md` `SCR-MAP-01` | States and counts match the save | Both | `TC-UI-003` | Specified |
| `REQ-034` | Collections: Swatch Book (143 items, 7 tabs, recipe cards) and Outfit Gallery (24 cards, presentation replay) | UI/Progression | P2 | `screens-and-ui.md` `SCR-SWATCH-01`, `SCR-GALLERY-01`; `MECH-012` | Counts, filters and replay behaviour match | Both | `TC-UI-002`, `TC-GP-020` | Specified |
| `REQ-035` | Error handling: friendly plain-language `SCR-ERROR-01` with Retry (primary) and Continue offline where possible; never raw codes or blame | Reliability | P1 | `screens-and-ui.md` `SCR-ERROR-01`; `ETH-044` | Error popup behaviour matches spec | Manual | `TC-UI-010`, `TC-SAV-004` | Specified |
| `REQ-036` | QA debug menu (`QA_DEBUG`) is stripped from store builds | Build | P1 | `technical-plan.md` §8 | No debug symbols or overlay in release binary | Automated + manual | `TC-REL-001` | Specified |

**Totals:** 36 requirements — P0: 13 (`REQ-001`..`005`, `008`, `024`, `026`, `029` + 003/004/006 counted) → exact counts: P0 = `REQ-001`, `002`, `003`, `004`, `005`, `006`, `008`, `024`, `026`, `029` (10); P1 = `REQ-007`, `009`, `010`, `011`, `012`, `013`, `017`, `022`, `027`, `028`, `031`, `035`, `036` (13); P2 = `REQ-015`, `016`, `018`, `019`, `020`, `021`, `023`, `025`, `030`, `033`, `034` (11); P3 = `REQ-014`, `032` (2).

### 19.2 Assumptions (`registers/assumptions.md`)

### Assumptions Register

All assumptions are `ASM` starting values pending owner confirmation or measured evidence. None is presented as fact. Status: `Active — unconfirmed` unless noted.

| ASM ID | Assumption / value | Why assumed | Impact if wrong | Validation plan | Status |
|---|---|---|---|---|---|
| `ASM-001` | Preset **Standard** (default selection rule; user asked for the complete design and implementation plan in one go) | No preset named by the user | Smaller/larger package depth | Confirm with owner (`OQ-002`) | Active — unconfirmed |
| `ASM-002` | Platforms: mobile landscape first (Android 8.0+, iOS 15+) + desktop (Windows 10+, macOS 11+) | Cozy casual genre fits mobile; desktop for Steam audience | Platform scope and policy rows change | Confirm (`OQ-003`); verify store requirements (`POL-001..009`) | Active — unconfirmed |
| `ASM-003` | Business model: premium one-time purchase (USD 9.99 mobile / USD 14.99 desktop planning tiers); no ads, IAP, subscriptions, live ops, notifications | Fits the calm, ethics-first design and the organisation's premium titles | Would add monetization/retention modules and a compliance pass | Confirm (`OQ-001`) | Active — unconfirmed |
| `ASM-004` | Audience 8+ family/casual; PEGI 3 / ESRB E expected | Storybook tone, no scary content, simple text | Rating/audience copy changes | Rating questionnaires (`OQ-004`, `OQ-013`) | Active — unconfirmed |
| `ASM-005` | Launch content: 4 chapters x 6 = 24 commissions; 143 items (26 base, 24 keepsakes, 21 blends, 24 garments, 24 accessories, 24 outfits); 69 recipes; 7 restorations; 12 décor items; 57 story beats | Scale matches comparable Standard packages and the idea's 4-chapter structure | Production time and asset count scale linearly | Confirm (`OQ-005`); `tools/verify_game_data.py` | Active — unconfirmed |
| `ASM-006` | Economy values: base Sparks 30/40/50/60 by chapter; discovery bonus +4 (93 items = 372 max); Clean Weave +10; Unaided +10; cap 9,999; restoration costs 30/40/60/80/80/120/200 (610); décor 40-120 (900) | Tuned so base rewards alone fund every room at its gate | Rebalancing needed | Simulator 10,000 runs PASS; playtest pacing | Active — unconfirmed |
| `ASM-007` | Aura system: 7 auras (Sky, Ember, Bloom, Tide, Melody, Crown, Spark) + grey (empty set); max 2 auras per item; 4 shapes (Blend, Tailor, Adorn, Scarf) | Makes union reasoning learnable and enables the grey-rekindle theme | Redesign of the core rule | Prototype playtest (`OQ-010`) | Active — unconfirmed |
| `ASM-008` | Expected commission times: 3 / 4 / 5.5 / 7 / 8.5 min by tier (+60 s story); session 20-45 min; full playthrough ~2.5-3 h | Genre heuristics | Pacing and session-length targets shift | Round 1/2 playtests (±25% tolerance) | Active — unconfirmed |
| `ASM-009` | Target first-try success: ~90% in the first 10 commissions, 50-78% later; ≤ 2 soft responses before first discovery per commission in the prototype | `references/level-content-design.md` starting values | Difficulty tuning needed | Prototype + content-round playtests | Active — unconfirmed |
| `ASM-010` | Hints: 3 free unlimited tiers generated from the canonical path; auto-assist offer after 3 soft responses and again after 6 | Supportive, non-punitive help policy | Too easy / too hard balance | Playtest hint usage 15-45% target | Active — unconfirmed |
| `ASM-011` | Reward timings, colour ladder hex values and intensities (e.g. discovery 720 ms, present 3.2 s / 4.5 s, quiet dip 250 ms) | From `references/game-feel-and-reward.md` starting values | Feel tuning | Playtest comfort on repeated chains | Active — unconfirmed |
| `ASM-012` | Launch language: English only; keyed strings ready for later languages | Small-team premium launch | Extra localization cost if more languages required | Confirm (`OQ-006`) | Active — unconfirmed |
| `ASM-013` | Fonts: Fraunces (display) and Atkinson Hyperlegible (body), both SIL OFL 1.1 | Open licences, accessibility-friendly body face | Font licence or style change | Verify OFL record; confirm in legal review | Active — unconfirmed |
| `ASM-014` | Performance budgets: 60 FPS target / 30 FPS floor; memory ≤ 700 MB low-end; draw calls ≤ 120; build ≤ 350 MB mobile; 30-minute soak | Conservative mobile + desktop starting values | Optimisation rework | Device profiling at M2/M4 (`OQ-015`) | Active — unconfirmed |
| `ASM-015` | Save format `fsm-save/1` JSON + `save.bak`; max 256 KB; debounce 250 ms; analytics queue cap 200 | Simple, testable, offline | Save size/migration changes | Save tests `TC-SAV-*` | Active — unconfirmed |
| `ASM-016` | Team 5.5-6 FTE for ~46 weeks; budget envelope per §1.7 of `release-legal.md` | Typical small-team Standard scope | Timeline and budget | Confirm (`OQ-011`) | Active — unconfirmed |
| `ASM-017` | Art pipeline: AI-assisted generation of the 543 prompt outputs + human review and clean-up; 2.5D look tokens fixed | Enables the large asset count within budget | Style consistency or disclosure problems | Art review batches; confirm (`OQ-007`); platform disclosure (`POL-014`) | Active — unconfirmed |
| `ASM-018` | Audio is original and commissioned/generated for WaterWheelSite; no sample-library fees | Keeps licence register simple | Cost and licence rows change | Confirm (`OQ-008`) | Active — unconfirmed |
| `ASM-019` | Stores: Google Play + App Store + Steam (Windows) + macOS build; soft launch in 1-2 English markets for 2-4 weeks or 500 installs | Standard mobile premium launch | Store assets and policies change | Confirm (`OQ-012`); verify current policies (`POL-*`) | Active — unconfirmed |
| `ASM-020` | Analytics opt-in only, 34 events, 14-month retention, no PII | Consent-first, minimal | Less data for tuning | Confirm (`OQ-001`); privacy review | Active — unconfirmed |
| `ASM-021` | Prototype: 3 commissions greybox, 2 days build, 5 target players, 15-minute moderated sessions | `references/quality-gates-and-validation.md` Gate 4 | Retest needed | Schedule with owner (`OQ-010`) | Active — unconfirmed |
| `ASM-022` | Rules parity test: 24 canonical paths replayed 100 times on the dev machine + one device class | Determinism without physics | Rework if mismatch | `TC-GP-024` at M1 | Active — unconfirmed |
| `ASM-023` | Soft-launch gates: crash-free ≥ 99.5%, tutorial completion ≥ 70%, store rating ≥ 4.2, D1 ≥ 25% informational | Conservative starting thresholds | Gate calibration | Soft-launch data review | Active — unconfirmed |
| `ASM-024` | Layout: 1920x1080 reference; 7-resolution matrix; 150% text; drag travel ≤ 500 px one-handed | Mobile landscape comfort | Layout rework | Device layout tests `TC-UI-009`, `TC-A11Y-009` | Active — unconfirmed |

### 19.3 Decision log (`registers/decision-log.md`)

### Decision Log

| DEC ID | Date | Decision | Alternatives considered | Evidence | Conflict resolved | Affected IDs | Owner |
|---|---|---|---|---|---|---|---|
| `DEC-001` | 2026-12-30 | Use **Standard** preset and complete Checkpoints 1-3 in one-go mode | Prototype only; Full production | User asked for the complete design and implementation plan in one go; default selection rule in `references/classification-and-module-routing.md` | Standard depth chosen as the default; recorded `ASM-001` | Whole package; `OQ-002` | Producer |
| `DEC-002` | 2026-12-30 | Core rule is the **Weave Law**: two different items of matching shape combine, result aura = sorted union of ingredient auras (≤ 2), recipe lookup decides existence | (a) classic merge-2 identical items; (b) free-form recipe lookup with no algebra | User brief: "Instead of simply merging identical items… physical combinations produce unexpected designs"; algebra makes deduction learnable and testable | Brief vs classic merge genre; resolved by explicit non-identical algebra | `MECH-001`, `REQ-001`, `RCP-001..069` | Designer |
| `DEC-003` | 2026-12-30 | Seven auras + **grey = empty set**; max two auras per item; grey rekindle emerges from the union rule (grey + colour = colour) | Grey as an eighth hostile aura; grey items banned | Theme "The Grey Season" and the message "grey is a canvas, not an enemy"; algebra stays simple | Ethics/theme vs mechanics; resolved by empty-set grey | `MECH-006`, `OBJ-018`, `ITM-008`, `ITM-024` | Designer |
| `DEC-004` | 2026-12-30 | Socket matching uses **exact kind + exact aura set** (not subset) | Subset matching ("contains the required auras") | Subset matching allows many shortcuts and weakens deduction; exact matching makes each commission's target unique in the catalog | Clarity vs flexibility; exact match chosen and verified by the solver | `REQ-003`, `GAME-SOCKET-04`, all `CMS-*` | Designer |
| `DEC-005` | 2026-12-30 | Identical pair = **Knot** (no self-combine) | Allow same-item merging for single-aura results | User brief explicitly rejects identical merge; knot feedback teaches the rule | Brief compliance — no conflict | `REQ-002`, `ANM-GP-010`, `SFX-GP-012` | Designer |
| `DEC-006` | 2026-12-30 | **No fail state**: soft responses only; no timer, lives, move cap or score; unlimited free hints | Timed challenge; limited moves; star ratings | `references/ethics.md` rules 4-5, 8-9; calm audience; skill-puzzle promise | Genre norm (move limits) vs calm design; calm design chosen | `REQ-008`, `MECH-007`, `MECH-008` | Designer |
| `DEC-007` | 2026-12-30 | Every commission's garment and accessory aura requirement is **unique** among catalog items of that kind; canonical path of 2-3 weaves | Allow multiple matching items | Makes hints unambiguous and collection cards crisp; validated by `tools/verify_game_data.py` | Uniqueness vs sandbox freedom; uniqueness kept for targets | `REQ-003`, `REQ-005` | Designer |
| `DEC-008` | 2026-12-30 | Launch content: **24 commissions** (4 chapters x 6), 21 blends, 24 garments, 24 accessories, 24 keepsakes, 24 outfits; 5 story commissions incl. `CMS-04-05` (Voss's firefly memory) | 20 commissions (4x5); 30 commissions | Story arc needs the Voss turn before the Queen finale; 4x6 matches portfolio peers | Scope vs story; 24 chosen | `ASM-005`, `levels.md`, `fsm_data.py` | Producer |
| `DEC-009` | 2026-12-30 | Restorations in **fixed order** (RST-01..07) with costs 30/40/60/80/80/120/200; décor only after RST-07 | Free-order restoration tree; no currency | Fixed order prevents soft locks; décor as a post-game sink; simulator proves base rewards fund every room | Autonomy vs safety; a safe fixed order with a cosmetic choice sink | `REQ-012`..`014`, `economy.md` | Designer |
| `DEC-010` | 2026-12-30 | Run the economy simulator at **10,000 runs** (Standard preset: economy exists) | No simulator; 1,000 runs | `references/classification-and-module-routing.md` Standard simulator rule; Full preset runs 10,000 | Minimum run count chosen | `TC-ECN-008`, `simulate_economy.py` | QA |
| `DEC-011` | 2026-12-30 | **Premium one-time purchase**; monetization (ads/IAP/live ops) and retention modules NOT APPLICABLE | Free-to-play with rewarded ads; IAP hint packs | Calm, ethics-first design; portfolio peer titles are premium; no monetization requested | Genre norm (F2P merge) vs ethical/calm positioning; premium chosen and recorded `ASM-003` | Whole package; `module-activation.md` | Producer |
| `DEC-012` | 2026-12-30 | Simulation and AI/procedural modules **NOT APPLICABLE** | Model the weave system as a simulation; procedural bonus recipes | Rules are deterministic lookups; content is handcrafted and solver-validated | None | `module-activation.md` | Designer |
| `DEC-013` | 2026-12-30 | **2.5D look**: 2D sprites and layered 2D backgrounds with soft 3D depth; fixed top-left 45° light; 4 px #22303F outline; no runtime 3D meshes | Real 3D meshes; flat 2D illustration | User asked for "2.5D side-scrolling world, 3D-looking expressive characters, detailed clothing"; pre-rendered 2.5D look keeps scope feasible | Visual ambition vs feasibility; 2.5D look chosen | `REQ-018`, `art-assets.md` §2, every prompt | Art lead |
| `DEC-014` | 2026-12-30 | Stage is a **fixed side-view diorama** with 4 parallax layers per chapter; presentations use **dress-form outfit art** + customer portrait (no per-customer full-body sprites) | 2D side-scrolling movement of Mira through the city; per-customer body sprites with cloth physics | Keeps the gameplay plane readable on mobile; cloth "physics" is a gentle procedural sway on outfit art; 24 outfit illustrations instead of 24 rigged characters | "Side-scrolling world" wording vs gameplay clarity; diorama + parallax chosen, recorded | `DEC-016`, `art-assets.md`, `animation-audio.md` | Art lead |
| `DEC-015` | 2026-12-30 | Hints: **3 tiers generated from the canonical solution** (aura, nudge, answer), free and unlimited; auto-assist offered after 3 and 6 soft responses | Hand-written hint text; paid hints; single-tier hint | Hints can never be wrong if generated from validated data (`modules/mechanics-and-interaction.md` §7) | Consistency vs flavour; generated text plus authored margin notes | `REQ-007`, `GAME-HINT-05`, `data/commissions.json#hints` | Designer |
| `DEC-016` | 2026-12-30 | Character art scope: 24 memory portraits (17 supporting x 1 neutral + 7 main x neutral/joy/touched = 38 outputs) + 5 Mira sprite-sheet animations + 2 tutorial hand sheets | Full expression sets for all 24 characters; full-body sprites for all | Cost control; main cast carries the emotional beats; supporting characters use single portraits with shared reaction sounds | Scope vs expressiveness; tiered portrait scope chosen | `AST-CHAR-001..024`, `ANM-CHAR-001..005`, `SFX-CHAR-001..032` | Art lead |
| `DEC-017` | 2026-12-30 | Aura colour tokens adjusted for measured WCAG AA: SKY ink dark #1D1A06 (5.03:1), EMBER #B5461A with white (5.45:1), GREY ink #1D1A06 (5.43:1); deep accents `accent-deep #A63D72`, `teal-deep #146C68`, `success-deep #237046` for text surfaces | Keep brighter original aura hexes and accept < 4.5:1 | `tools/check_contrast.py` measurements; `references/ethics.md` rule 13 | Aesthetic saturation vs accessibility; adjusted colours chosen | `AST-UI-008-*`, `AST-UI-029-*`, `screens-and-ui.md` §5 | UI designer |
| `DEC-018` | 2026-12-30 | Fonts: **Fraunces** (display) + **Atkinson Hyperlegible** (body), both SIL OFL 1.1 | Playfair Display + Nunito; proprietary fonts | Open licences; accessibility-designed body face | Style vs licence/accessibility; OFL pair chosen | `AST-FONT-001`, `AST-FONT-002`, `LIC-001`, `LIC-002` | UI designer |
| `DEC-019` | 2026-12-30 | Analytics are **opt-in** with an equal-prominence first-launch choice, default off, 34 events, queue cap 200, no PII; consent events never transmitted when declined | Analytics on by default with opt-out; no analytics | `references/ethics.md` rule 14; GDPR/COPPA conservative reading (`POL-012`, `POL-013`) | Data value vs consent-first; opt-in chosen | `REQ-025`, `REQ-026`, `ANL-001..034`, `SCR-CONSENT-01` | Producer |
| `DEC-020` | 2026-12-30 | Save: local JSON `fsm-save/1` + `save.bak`, atomic write, migration chain, no cloud; clock-safe because no timers exist | Cloud save; binary save; SQLite | Simplicity, offline, testability; no accounts | Feature norm (cloud) vs privacy/offline promise; local chosen | `REQ-024`, `GAME-SAVE-14` | Unity lead |
| `DEC-021` | 2026-12-30 | Accessibility baseline: colour-blind palette **patterns + letter glyphs** (toggle), text 100%/150%, reduced-motion alternative for every `ANM`, high contrast toggle, captions for every critical cue, haptics toggle | Colour-only aura chips; motion-free static game | `references/ethics.md` rule 13; WCAG 2.2 AA target; contrast measured | Art ambition vs accessibility; accessible defaults chosen | `REQ-022`, `accessibility-localization.md` | UI/accessibility lead |
| `DEC-022` | 2026-12-30 | Asset pack generated deterministically from `tools/spec_assets.py`, `spec_anim.py`, `spec_audio.py`: 281 base visual assets → 392 visual outputs; 7 animation sheets; 125 SFX variants; 19 music outputs; 543 generated prompts + 91 source-only | Hand-written asset tables; fewer assets | Every output gets one standalone prompt; coverage is machine-checked | Completeness vs file size; generated | `REQ-019`..`021`, `asset-engine.md` | Art/audio lead |
| `DEC-023` | 2026-12-30 | Grey rekindle is taught in Chapter 3 with **2-weave relief commissions** `CMS-03-02` and `CMS-03-04` (grey cloth + coloured trim), after the Spark introduction | Teach grey in the tutorial; teach grey only in Chapter 4 | Gives a calm teaching beat in the hardest chapter (sawtooth curve) | Difficulty vs new-rule load; relief placement chosen | `CMS-03-02`, `CMS-03-04`, `levels.md` §2 | Designer |
| `DEC-024` | 2026-12-30 | Story: 57 beats (4 chapter openers, 48 commission intro/outro pairs, 3 chapter closers, finale, epilogue), Voss as Odette's former apprentice, Queen's childhood flower-crown dress as the Last Collection's missing piece | Shorter 33-beat set; branching choices | Warm, complete, skippable; mystery boxes resolve in `STB-043`, `STB-052`, `STB-056`, `STB-057` | Story depth vs interruption; short skippable beats | `REQ-015`, `STB-001..057` | Narrative designer |
| `DEC-025` | 2026-12-30 | Repo layout follows the organisation convention: new repo `WaterWheelSite/fashion-studio-merge` containing `.docs/gameplan/`, `tools/` (data, builders, validators, simulator), `README.md`, `.gitignore` | Put the package inside the existing laser-escape workspace | Org portfolio pattern (sibling repos `perfect-block-fit`, `traffic-escape-last-road-home`); user asked to create a repo under the WaterWheel organisation | Workspace already holds another game's package — new repo avoids overwriting (`SKILL.md` package-safety rule) | Repo layout, `PROGRESS.md`, `README.md` | Producer |
| `DEC-026` | 2026-12-30 | Engine: Unity 6 LTS + URP 2D renderer; content imported from JSON to ScriptableObjects with build-time validation; no physics engine use | Unity 2022 LTS; Godot | Unity 6 LTS is the organisation standard; deterministic rules | Engine familiarity vs newer features; LTS chosen | `technical-plan.md` §1-2 | Unity lead |

### 19.4 Open questions (`registers/open-questions.md`)

### Open Questions Register

| OQ ID | Question | Why it blocks | Options | Owner | Needed by | Status |
|---|---|---|---|---|---|---|
| `OQ-001` | Confirm the business model (premium one-time at USD 9.99 mobile / USD 14.99 desktop) and that ads, IAP, subscriptions, live ops and notifications stay out | Changes module activation (monetization, retention) and policy/ethics rows if wrong | (a) premium one-time (assumed); (b) free with optional rewarded ads; (c) premium + paid expansion later | Producer | M0 design baseline | Open |
| `OQ-002` | Confirm the **Standard** preset depth (the package was produced at Standard because no preset was named) | Scope of deliverables already built at Standard; a Full request adds sign-off depth | (a) Standard (assumed); (b) Full production; (c) Prototype trim | Producer | M0 | Open |
| `OQ-003` | Confirm target platforms: Android + iOS (landscape) and Windows (Steam) + macOS | Policy rows, performance budgets, store assets | (a) mobile + desktop (assumed); (b) mobile only; (c) desktop only | Producer | M0 | Open |
| `OQ-004` | Confirm audience band 8+ and expected PEGI 3 / ESRB E rating | Copy tone, children's rules, store questionnaire | (a) 8+ family (assumed); (b) broader all-ages; (c) teen skew | Producer + legal | M0 | Open |
| `OQ-005` | Confirm launch content scope: 24 commissions, 143 items, 69 recipes, 24 outfits, 7 restorations, 12 décor, 57 beats | Schedule, budget, asset count | (a) as designed (assumed); (b) 20 commissions (4x5); (c) 30 commissions | Producer | M0 | Open |
| `OQ-006` | Confirm English-only launch and the list of future languages | Localization workflow and font coverage | (a) English only (assumed); (b) English + 3 (French, German, Spanish); (c) English + 6-10 | Producer | M0 | Open |
| `OQ-007` | Approve the AI-assisted art/audio generation pipeline (543 prompt outputs, human review) and the disclosure wording per store | Legal/policy disclosure (`POL-014`), art budget | (a) AI-assisted + human clean-up (assumed); (b) fully commissioned art; (c) hybrid by asset family | Producer + art lead | M0 | Open |
| `OQ-008` | Choose the audio production route (freelance composers/sound designers vs generated) and confirm no sample-library fees | Cost, licence register, schedule | (a) commissioned original (assumed); (b) licensed library + original music; (c) generated | Audio designer | M2 | Open |
| `OQ-009` | Final title and trademark clearance for "Fashion Studio Merge — The Threads of Memory" and "Veloria" | Store listing, logo, legal | (a) keep title; (b) rename main title; (c) subtitle change | Producer + legal | M0 | Open |
| `OQ-010` | Who builds the 3-commission greybox prototype and when can the 5-player Gate 4 playtest run? | **Blocks Gate 4** (prototype result is HOLD) | (a) in-house dev 2 days + QA week; (b) contractor; (c) paper prototype first | Producer | Before content production (M1) | Open |
| `OQ-011` | Confirm team size (5.5-6 FTE) and the budget envelope in `release-legal.md` §1.7 | Production schedule and hiring | (a) as assumed; (b) lean 4 FTE / longer; (c) larger team | Producer | M0 | Open |
| `OQ-012` | Confirm pricing tiers, soft-launch markets (1-2 English markets) and the soft-launch thresholds (`ASM-019`, `ASM-023`) | Store metadata and launch plan | (a) as assumed; (b) worldwide launch without soft launch; (c) 3-market soft launch | Producer | M4 | Open |
| `OQ-013` | Schedule legal/privacy review, trademark search, age-rating questionnaires and commissioned-audio contracts | Legal sign-off; `LIC-009`, `POL-010`, `POL-011`, `POL-012` | (a) external counsel at M0/M4; (b) in-house checklists only | Producer | M0 / M4 | Open |
| `OQ-014` | Lock the exact Unity 6 LTS patch and package versions at project start | Reproducible builds and store requirements | (a) latest 6000.0 LTS patch; (b) 6000.1+ if LTS | Unity lead | M1 | Open |
| `OQ-015` | Device profiling and the 30-minute soak test on real hardware | **Blocks Gate 6** (release readiness is HOLD) | (a) borrow/rent 5 devices at M4; (b) buy device set earlier | QA lead | M4 | Open |
| `OQ-016` | Confirm no in-game rating prompt (players rate through the store) is acceptable | Store rating flow | (a) none in-game (assumed); (b) gentle prompt after the Chapter 1 finale | Producer | M0 | Open |
| `OQ-017` | Confirm the screen-reader support level on mobile (Android TalkBack / iOS VoiceOver through Unity accessibility APIs) | Accessibility scope and effort | (a) labels + roles via platform APIs (assumed); (b) full custom screen-reader layer | UI/accessibility lead | M4 | Open |
| `OQ-018` | Confirm post-launch update plan (1.1 bonus commissions, 1.2 paid chapter) or cancel expansions | Backlog and budget | (a) plan only, decide after launch; (b) commit 1.1 now; (c) no expansions | Producer | M6 | Open |

### 19.5 Risk register (`registers/risk-register.md`)

### Risk Register

Owner: producer. At least 10 active risks for Standard; 16 tracked. Likelihood / Impact: High / Medium / Low. Status: `Open` with mitigation active.

| RSK ID | Risk | Category | Likelihood | Impact | Early warning | Mitigation / response | Owner | Status |
|---|---|---|---|---|---|---|---|---|
| `RSK-001` | Core loop is not fun: the aura deduction reads as guesswork (brute force all pairs) or as trivially obvious | Design | Medium | High | Prototype players try random pairs without naming auras; or complete without thinking | Aura chips on every card, Weave Law card, Tier-1 hint names auras, unique targets; Gate 4 tests "explain why a pair will work"; if REVISE: tighten clues or add a recipe-card preview | Designer | Open |
| `RSK-002` | Memory Brief clues are too riddle-like for the cozy audience, causing confusion | Design/Narrative | Medium | High | Prototype players read the clue aloud and shrug; hint use > 60% | Clue lines are literal mood descriptions with the aura named in Tier 1; rewrite any clue with > 15% drop-off in playtest | Narrative designer | Open |
| `RSK-003` | Content scale (143 items, 69 recipes, 24 commissions, 143 asset icons) causes inconsistency or schedule slip | Production | Medium | High | Verifier failures during authoring; asset coverage misses | Single source of truth (`fsm_data.py`) + validator; deterministic asset spec builders; batches reviewed; production rate tracked weekly | Producer | Open |
| `RSK-004` | Low-end Android performance: layered backgrounds + many cards + large atlases drop below 30 FPS | Technical | Medium | High | Profiling at M2 shows frame drops in studio screen | Addressables chapter groups, atlas budgets, particle caps, pooled cards; reduce particles/parallax on low tier (`TC-PRF-001`) | Unity lead | Open |
| `RSK-005` | Save corruption or data loss (kill mid-write, storage full) loses a player's studio | Technical | Low | High | Save tests fail; crash reports mention lost progress | Atomic write + backup + validation/clamping; `TC-SAV-001..006`; error popup with retry/continue | Unity lead | Open |
| `RSK-006` | Accessibility defects (colour-only cues, contrast, motion discomfort, 150% text clipping) ship | Accessibility | Medium | Medium | A11Y test failures; complaints in reviews | Colour-blind patterns + letters, measured contrast, reduced-motion alternative for every animation, layout matrix at 150% | UI/accessibility lead | Open |
| `RSK-007` | Text expansion / pseudo-localization overflow breaks layouts | Localization | Low | Medium | Pseudo-loc test shows clipped buttons | +40% expansion rules, wrapping, scroll columns; 150% text test | UI designer | Open |
| `RSK-008` | Scope or budget overrun (content, art count, platform count) | Production | Medium | Medium | Milestone slippage > 1 week; asset rework > 10% | MVP scope + cut list; fixed 4x6 content; AI-assisted asset pipeline; contingency 15% | Producer | Open |
| `RSK-009` | Generated art/audio quality or style drift makes assets inconsistent | Art | Medium | Medium | Review batches reject > 15% of assets | Every prompt repeats 2.5D tokens and palette; shared character/UI consistency tokens; human clean-up pass | Art lead | Open |
| `RSK-010` | Store policy change or rejection (age rating, data safety, AI disclosure) blocks or delays launch | Policy | Low | High | Submission feedback; policy updates | Conservative POL values, opt-in analytics, no ads/IAP, honest questionnaires; verify current policy before submission | Producer | Open |
| `RSK-011` | Age-rating misclassification (children's content rules) | Legal | Low | Medium | Questionnaire review flags audience | Conservative family-friendly content, no purchases/ads/social, plain-language consent | Legal reviewer | Open |
| `RSK-012` | Title or trademark conflict for "Fashion Studio Merge — The Threads of Memory" / "Veloria" | Legal | Low | Medium | Trademark search hit | Search at M0 (`OQ-009`); rename main title or subtitle if needed (logo uses emblem + font wordmark, easy to change) | Producer | Open |
| `RSK-013` | Playtest recruitment (5+5 target players incl. accessibility testers) slips | QA | Medium | Medium | No-shows in Round 1 | Recruit 8 per round; remote moderated sessions allowed; guardian consent for minors | QA lead | Open |
| `RSK-014` | Team capacity (5.5 FTE) insufficient across art, code and QA | Production | Medium | Medium | Backlog burn-down behind plan | Cut list ready; prioritise P0/P1; contract art clean-up if needed | Producer | Open |
| `RSK-015` | Story pacing: 57 beats feel intrusive or skimmed | Narrative | Low | Medium | Story skips > 50% | Beats at boundaries only, max two short lines, skippable, replay archive; measure skips | Narrative designer | Open |
| `RSK-016` | Currency or unlock soft lock (a player cannot afford a room or loses progress) | Economy | Low | High | Simulator or playtest shows negative balance; bug reports | Fixed-order restorations, base rewards fund every room, ledger clamping, simulator 10,000 runs, `TC-ECN-004/006/007` | Designer | Open |

**Notes:** risks are reviewed at every milestone (M0-M7); any risk that materialises becomes an incident with an owner and a fix logged in `registers/decision-log.md`.

### 19.6 Policy register (`registers/policy-register.md`)

### Policy Register

Owned by `modules/release-and-legal.md`; every platform-specific rule in the package points here. Sources were checked on **2026-12-30** with an automated HTTP request (HTTP 200) except where noted; policy text changes over time — **verify current platform policy** before every submission. Conservative value = the stricter reading used in this package.

| POL ID | Platform | Rule | Source URL | Date checked | Conservative value used | Owner | Next review date |
|---|---|---|---|---|---|---|---|
| `POL-001` | Apple App Store (iOS) | App Review Guidelines: content, privacy, payments, kids, design | https://developer.apple.com/app-store/review/guidelines/ | 2026-12-30 (HTTP 200) | No ads/IAP; single premium purchase through the store; family-friendly 4+ content expected; privacy policy URL required; no external purchase links | Producer | 2027-03-30 |
| `POL-002` | Apple App Store (iOS) | App Privacy details (nutrition label) and data-use rules | https://developer.apple.com/app-store/app-privacy-details/ | 2026-12-30 (HTTP 200) | Analytics collected only with opt-in consent; declare "Usage Data / Diagnostics — Analytics, not linked to user" when share; "Data Not Collected" when decline; no tracking across apps | Producer | 2027-03-30 |
| `POL-003` | Google Play (Android) | Data safety form and user-data policies | https://support.google.com/googleplay/android-developer/answer/10787469 | 2026-12-30 (HTTP 200) | Declare optional app-interaction + diagnostics data, encrypted in transit, deletable by withdrawal/reinstall; no data sold; no ads ID | Producer | 2027-03-30 |
| `POL-004` | Google Play (Android) | Families policy (children and families) | https://support.google.com/googleplay/android-developer/answer/9893335 | 2026-12-30 (HTTP 200) | Meet Families requirements for content and data even though not enrolled: no ads, no IAP, no social, opt-in analytics only, family-friendly copy and art | Producer | 2027-03-30 |
| `POL-005` | Google Play (Android) | Target API level requirement for new apps and updates | https://support.google.com/googleplay/android-developer/answer/11926878 | 2026-12-30 (HTTP 200) | Target the latest API level required at submission time (verify current level); minimum Android 8.0 (API 26) as `minSdk` | Unity lead | 2027-03-30 |
| `POL-006` | Apple App Store (iOS) | Submission requirements: build with current Xcode/SDK, minimum iOS version | https://developer.apple.com/app-store/submitting/ | 2026-12-30 (HTTP 200) | Build with the current required Xcode/SDK at submission (verify current requirement); minimum iOS 15 | Unity lead | 2027-03-30 |
| `POL-007` | Steam (Windows) | Steamworks review process and store-page readiness | https://partner.steamgames.com/doc/store/review_process | 2026-12-30 (HTTP 200) | Store page complete and build playable before review; allow the current review window (verify current timing) | Producer | 2027-03-30 |
| `POL-008` | Steam (Windows) | Age ratings and content survey | https://partner.steamgames.com/doc/store/age_ratings | 2026-12-30 (HTTP 200) | Complete the content survey truthfully; declare no mature content, no purchases inside the game; PEGI 3 / ESRB E expected | Producer | 2027-03-30 |
| `POL-009` | macOS | Notarizing macOS software before distribution | https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution | 2026-12-30 (HTTP 200) | Universal (Intel + Apple silicon) build, signed with Developer ID and notarized + stapled before distribution | Unity lead | 2027-03-30 |
| `POL-010` | PEGI (EU/UK ratings) | Age rating labels and criteria | https://pegi.info/what-do-the-labels-mean | 2026-12-30 (HTTP 200) | PEGI 3 expected (no violence, fear, bad language, gambling, drugs, discrimination, purchases); verify current criteria | Producer | 2027-03-30 |
| `POL-011` | ESRB / IARC (US and international) | Rating guide and IARC questionnaire | https://www.esrb.org/ratings-guide/ and https://www.globalratings.com/ | 2026-12-30 (both HTTP 200) | ESRB E expected; submit the honest IARC questionnaire; no descriptors expected | Producer | 2027-03-30 |
| `POL-012` | EU/UK (GDPR) | Lawful basis, consent, data minimisation, withdrawal, retention | https://commission.europa.eu/law/law-topic/data-protection_en | 2026-12-30 (HTTP 200) | Analytics only with explicit opt-in consent; no PII; 14-month retention (`ASM-020`); withdrawal clears the queue; privacy policy URL in store listings | Legal reviewer | 2027-03-30 |
| `POL-013` | US (CCPA/CPRA, COPPA) | California privacy rights; children's online privacy | https://cppa.ca.gov/ and https://www.ftc.gov/ (the FTC site blocks automated checks — verify current COPPA page manually) | 2026-12-30 (CPPA HTTP 200; FTC not machine-checkable) | No sale or sharing of personal information; no personal information knowingly collected from children; opt-in analytics only with a plain-language notice; verify current COPPA guidance with legal review | Legal reviewer | 2027-03-30 |
| `POL-014` | Unity licence and store AI-content disclosure | Engine licence terms; AI-generated content disclosure requirements | https://unity.com/legal | 2026-12-30 (HTTP 200) | Valid Unity seats required; AI-assisted generated art/audio disclosed in store submissions where the platform requires it; human review recorded for every generated asset | Producer | 2027-03-30 |

**Rules:** one row per platform rule, limit, age rating, privacy rule, store asset requirement or portal constraint; source URL is the policy page checked; owner and next review date are required; expired rows are re-checked before release. If a policy changes before build, update the row, the affected requirement/test and add a `DEC` entry.

### 19.7 ID registry (`registers/id-registry.md`)

### ID Registry

Every entity ID family in the package, its owning file and its status. ID formats are owned by the module that defines the entity (see the owning file). No placeholder IDs exist. Status values: `Specified` / `Tested (data)` / `Blocked`.

| ID family | Pattern | Owner (source of truth) | Count | Status | Notes |
|---|---|---|---|---|---|
| Requirements | `REQ-001`..`REQ-036` | `registers/requirements.md` | 36 | Specified | P0 10 · P1 13 · P2 11 · P3 2 |
| Assumptions | `ASM-001`..`ASM-024` | `registers/assumptions.md` | 24 | Active — unconfirmed | All are starting values |
| Decisions | `DEC-001`..`DEC-026` | `registers/decision-log.md` | 26 | Recorded | |
| Open questions | `OQ-001`..`OQ-018` | `registers/open-questions.md` | 18 | Open | `OQ-010` blocks Gate 4; `OQ-015` blocks Gate 6 |
| Risks | `RSK-001`..`RSK-016` | `registers/risk-register.md` | 16 | Open | Mitigations active |
| Policy | `POL-001`..`POL-014` | `registers/policy-register.md` | 14 | Checked 2026-12-30 | Verified live except FTC site (noted) |
| Ethics audit | `ETH-001`..`ETH-046` | `ethics-audit.md` | 46 | PASS | 0 open FIX |
| Reward map | `DM-001`..`DM-027` | `reward-map.md` | 27 | Specified | Colour-step column per row |
| Analytics events | `ANL-001`..`ANL-034` | `analytics-privacy.md` | 34 | Specified | Consent-gated |
| Test cases | `TC-UI-001..010`, `TC-GP-001..028`, `TC-TUT-001..006`, `TC-DAT-001..005`, `TC-ECN-001..008`, `TC-SAV-001..006`, `TC-ANI-001..006`, `TC-AUD-001..006`, `TC-A11Y-001..010`, `TC-ANL-001..006`, `TC-ETH-001..005`, `TC-PRF-001..005`, `TC-PLT-001..005`, `TC-ART-001..003`, `TC-REL-001..003` | `test-notes.md` | 112 | Specified (0 executed on a build) | Evidence log covers Python checks only |
| Screens | `SCR-BOOT-01`, `SCR-CONSENT-01`, `SCR-MENU-01`, `SCR-STORY-01`, `SCR-STORYREPLAY-01`, `SCR-MAP-01`, `SCR-BRIEF-01`, `SCR-STUDIO-01`, `SCR-FREEWEAVE-01`, `SCR-HINT-01`, `SCR-PRESENT-01`, `SCR-RESULT-01`, `SCR-SWATCH-01`, `SCR-GALLERY-01`, `SCR-RESTORE-01`, `SCR-DECOR-01`, `SCR-PAUSE-01`, `SCR-SETTINGS-01`, `SCR-CREDITS-01`, `SCR-ERROR-01` | `screens-and-ui.md` | 20 | Specified | |
| Commissions | `CMS-01-01`..`CMS-04-06` | `data/commissions.json` (from `tools/fsm_data.py`) | 24 | Tested (data) | 8 full samples |
| Chapters | `CH-01`..`CH-04` | `data/catalog.json#chapters` | 4 | Tested (data) | CH-01 Grandma's Studio · CH-02 A City of Styles · CH-03 The Grey Season · CH-04 The Last Collection |
| Items | `ITM-001`..`ITM-143` | `data/catalog.json#items` | 143 | Tested (data) | 26 base, 24 keepsakes, 21 blends, 24 garments, 24 accessories, 24 outfits |
| Recipes | `RCP-001`..`RCP-069` | `data/catalog.json#recipes` | 69 | Tested (data) | 21 BLEND, 24 TAILOR, 21 ADORN, 3 SCARF |
| Restorations | `RST-01`..`RST-07` | `data/catalog.json#restorations` | 7 | Tested (data) | Fixed order |
| Décor | `DCR-01`..`DCR-12` | `data/catalog.json#decor` | 12 | Tested (data) | Cosmetic, after RST-07 |
| Currency | `CUR-01` (Sparks) | `data/catalog.json#economy` | 1 | Tested (data) | Cap 9,999 |
| Characters | `CAST-01`..`CAST-24` | `tools/fsm_story.py` | 24 | Specified | CAST-01..07 main cast |
| Story beats | `STB-001`..`STB-057` | `tools/fsm_story.py` → `narrative.md` §4 | 57 | Specified | Skippable, max 2 lines |
| Story arcs | `ARC-01`..`ARC-05` | `narrative.md` §3 | 5 | Specified | |
| Controls | `CTRL-01`..`CTRL-16` | `mechanics.md` §2 | 16 | Specified | |
| Mechanics | `MECH-001`..`MECH-014` | `mechanics.md` §9 | 14 | Specified | |
| Objects | `OBJ-001`..`OBJ-022` | `mechanics.md` §4 | 22 | Specified | |
| Tutorial steps | `TUT-001`..`TUT-014` | `mechanics.md` §6 | 14 | Specified | |
| Unlocks | `UNL-01`..`UNL-12` | `economy.md` §4 | 12 | Specified | |
| Base visual assets | `AST-UI-001..060`, `AST-BRAND-001..004`, `AST-BG-001..028`, `AST-CHAR-001..024`, `AST-ITEM-001..119`, `AST-OUTFIT-001..024`, `AST-VFX-001..018`, `AST-STORE-001..004` | `data/asset-register.csv` (from `tools/spec_assets.py`) | 281 base → 392 visual outputs | Specified | Every output has a prompt in `asset-engine.md` |
| Fonts (source-only) | `AST-FONT-001`, `AST-FONT-002` | `asset-engine.md` §12 | 2 | Source only | Fraunces, Atkinson Hyperlegible (OFL) |
| Screenshots (source-only) | `AST-SHOT-001`..`AST-SHOT-006` | `asset-engine.md` §12 | 6 | Source only | Captured from builds |
| Video storyboard (source-only) | `AST-VIDEO-001` | `asset-engine.md` §12 | 1 | Source only | Edited from captured footage |
| Animations | `ANM-UI-001..020`, `ANM-MAP-001..008`, `ANM-GP-001..022`, `ANM-CHAR-001..016`, `ANM-AMB-001..018`, `ANM-TUT-001..005`, `ANM-FX-001..018`, `ANM-END-001..006` | `animation-audio.md` §2 | 113 | Specified | 31 sheet-driven, 82 procedural |
| SFX | `SFX-UI-001..020`, `SFX-GP-001..022`, `SFX-CHAR-001..032`, `SFX-AMB-001..006` | `animation-audio.md` §4 | 80 bases → 125 variants | Specified | |
| Music | `MUS-001`..`MUS-016` | `animation-audio.md` §5 | 16 cues → 19 outputs | Specified | |
| Haptics | `HAP-001`..`HAP-007` | `animation-audio.md` §7 | 7 | Specified | |
| Licences | `LIC-001`..`LIC-010` | `release-legal.md` §5.5 | 10 | Recorded | |
| Reuse components | `ORG-01..ORG-04`, `GAME-WEAVE-01`, `GAME-RECIPE-02`, `GAME-COMMISSION-03`, `GAME-SOCKET-04`, `GAME-HINT-05`, `GAME-DISCOVERY-06`, `GAME-ECONOMY-07`, `GAME-RESTORE-08`, `GAME-INPUT-09`, `GAME-UI-10`, `GAME-UI-11`, `GAME-ANIM-12`, `GAME-AUDIO-13`, `GAME-SAVE-14`, `GAME-TUTORIAL-15`, `GAME-STORY-16`, `GAME-LOCALE-17`, `GAME-ANALYTICS-18`, `GAME-CONSENT-19`, `GAME-CAMERA-20`, `GAME-CONTENT-21`, `GAME-ASSETS-22`, `GAME-PRESENT-23`, `GAME-MAP-24`, `GAME-ACCESS-25`, `GAME-DIAG-26` | `reuse-register.csv` | 30 | Recorded | 3 REUSE, 2 CONFIGURE, 25 NEW |
| Deliverables | `DEL-001`..`DEL-030` | `deliverable-manifest.md` | 30 | Written / N/A | |

**Naming rules:** `CH-xx` is reserved for chapters; characters use `CAST-xx`; décor uses `DCR-xx` so it never collides with decision `DEC-xxx`. Suffixes like `-sheet`, `-v1`, `-default`, `-SKY` mark distinct generated outputs of one base asset.

## 20. Traceability summary

`registers/traceability.csv` holds **142 rows**: accessibility_family 3 · analytics_family 1 · animation_family 8 · asset_family 10 · audio_family 6 · chapter 4 · character 24 · economy_family 1 · level 24 · requirement 36 · reward_family 1 · screen 20 · story_family 4.

- Requirement rows cover all 36 requirements (`REQ-001..REQ-036`); entity families cover the 24 commissions, 20 screens, 4 chapters, 24 characters, 4 story families, 27 reward rows, 34 analytics events, economy, 8 animation families, 6 audio families, 10 asset families and 3 accessibility families.
- Required fields non-empty on every row: **PASS**.
- Distinct test IDs referenced: 110 of 112 (the remainder are boundary/support tests).
- The traceability depth meets the Standard preset rule (`references/classification-and-module-routing.md`): core requirements plus entity families; every referenced ID resolves (checked by `tools/validate_package.py`).

| Entity type | Rows |
|---|---|
| accessibility_family | 3 |
| analytics_family | 1 |
| animation_family | 8 |
| asset_family | 10 |
| audio_family | 6 |
| chapter | 4 |
| character | 24 |
| economy_family | 1 |
| level | 24 |
| requirement | 36 |
| reward_family | 1 |
| screen | 20 |
| story_family | 4 |

## 21. Deliverable manifest

## Deliverable Manifest

Preset: **Standard** (`ASM-001`). For each artifact: ID, file, purpose, module, status (`Written` / `N/A — reason` / `Blocked`), preset required?, owner, dependencies, acceptance criteria.

| ID | File | Purpose | Module | Status | Preset required | Owner | Dependencies | Acceptance criteria |
|---|---|---|---|---|---|---|---|---|
| `DEL-001` | `GAME-DESIGN.md` | Complete master document rebuilt after the last batch | SKILL | Written | All | Producer | All files | Embedded sections, register snapshots, traceability summary, self-check |
| `DEL-002` | `PROGRESS.md` | Gate/batch checklist, next action, open counts | SKILL | Written | All | Producer | All files | Current; gates and counts accurate |
| `DEL-003` | `profile.md` | Game Profile, classification, needs, hypothesis, risks, smallest prototype | SKILL | Written | All | Designer | User idea | Gate 1 passes; schema fields present |
| `DEL-004` | `module-activation.md` | Module Activation Report | SKILL | Written | All | Designer | Profile | 19 ACTIVE / 4 N/A / 0 BLOCKED with reasons for every catalog module |
| `DEL-005` | `reuse-register.csv` | Reuse audit (30 components) | Reuse reference | Written | All | Unity lead | Org repo inspection | Gate 2 passes; no invented components |
| `DEL-006` | `mechanics.md` | Core loop, controls, rules, state model, objects, tutorial, hints, failure/recovery, mechanics | Mechanics | Written | All | Designer | Data | Mechanics acceptance criteria met |
| `DEL-007` | `reward-map.md` | Colour ladder (6 steps) + 27 reward rows | Game feel | Written | All | Designer | Game-feel reference | Every row complete, reduced-motion version, colour step |
| `DEL-008` | `ethics-audit.md` | Full ethics audit (`ETH-001..046`, `EQ-01..EQ-21`) | Ethics | Written | Standard/Full: full audit | Producer | All sections | All PASS, 0 open FIX, Thank You Test recorded |
| `DEL-009` | `test-notes.md` | 112 test cases, simulators, device matrix, playtest protocol, Gate 4 scope, evidence log | QA | Written | All | QA lead | Requirements, all sections | Coverage meets Standard; HOLD stated honestly |
| `DEL-010` | `screens-and-ui.md` | 20 screen specifications, tokens, typography, layout, components, prefab plan | UI and screens | Written | Standard/Full | UI designer | Mechanics, art | UI acceptance criteria met |
| `DEL-011` | `levels.md` | Structure, difficulty curve, data format, 8 full samples, pipeline | Level/content | Written | If level content active | Content designer | `data/commissions.json` | Sample count 8 (Standard range 5-10); 24 commissions |
| `DEL-012` | `narrative.md` | Premise, 24-character cast, 57 beats, mystery boxes, world changes | Narrative | Written | If narrative active | Narrative designer | `tools/fsm_story.py` | Narrative criteria met; text matches data |
| `DEL-013` | `economy.md` | Currency, whole-game balance, unlocks, restoration tree, anti-exploit, simulator | Progression/economy | Written | If economy active | Designer | `tools/simulate_economy.py` | Economy criteria met; free-player completion proved |
| `DEL-014` | `simulation.md` | System model | Simulation | N/A — module NOT APPLICABLE: Weave Law and socket matching are deterministic rule lookups; no time-stepped agents, schedules or resource flows exist (economy covered in `economy.md`) | Standard if active | — | — | — |
| `DEL-015` | `ai-procedural.md` | AI/generation spec | AI/procedural | N/A — module NOT APPLICABLE: all 24 commissions, 69 recipes, 143 items and story are handcrafted and solver-validated; no procedural generation, adaptive difficulty or opponent AI | Standard if active | — | — | — |
| `DEL-016` | `art-assets.md` | Art direction, 2.5D look system, inventory, budgets, workflow | Art | Written | Standard/Full | Art lead | `tools/build_assets.py` | Art acceptance criteria met |
| `DEL-017` | `animation-audio.md` | 113 ANM, 80 SFX bases / 125 variants, 16 music cues / 19 outputs, 7 haptics, mixing, sound-off | Animation/audio | Written | If active | Audio lead | `tools/spec_anim.py`, `tools/spec_audio.py` | Animation/audio checklist met |
| `DEL-018` | `monetization.md` | Ad placements, IAP, live ops | Monetization | N/A — module NOT APPLICABLE: premium one-time purchase (`ASM-003`); no ads, IAP, subscriptions or live ops exist | Standard if active | — | — | — |
| `DEL-019` | `retention.md` | Retention layers and guardrails | Retention | N/A — module NOT APPLICABLE: single-player premium story with a definite ending and no daily return loop requested; no streaks, daily puzzles, events or notifications | Standard if active | — | — | — |
| `DEL-020` | `technical-plan.md` | Unity 6 LTS baseline, systems, save, determinism, budgets, platforms, CI, debug strip | Unity engineering | Written | Standard/Full | Unity lead | All system sections | Technical acceptance criteria met |
| `DEL-021` | `accessibility-localization.md` | Measurable accessibility rules, measured contrast, localization (English) | Accessibility | Written | Standard/Full | UI/accessibility lead | `tools/check_contrast.py` | A11y criteria met; contrast measured PASS |
| `DEL-022` | `analytics-privacy.md` | 34-event schema, consent gating, funnels/KPIs, decision rules | Analytics/privacy | Written | Standard/Full if telemetry | Producer | Consent design | Analytics criteria met |
| `DEL-023` | `release-legal.md` | Policy summary, production plan, store assets, legal/privacy, licences, 90-day plan | Release/legal | Written | Standard: checklist | Producer | Policy register | Release criteria met at checklist level |
| `DEL-024` | `asset-engine.md` | 543 generated prompts + 91 source-only items, coverage audit | Asset prompts | Written | All (mandatory) | Art/audio lead | All specs | Coverage PASS — zero missing prompts |
| `DEL-025` | `registers/requirements.md`, `registers/id-registry.md`, `registers/assumptions.md`, `registers/decision-log.md`, `registers/open-questions.md`, `registers/risk-register.md`, `registers/policy-register.md` | Registers | SKILL | Written | Standard/Full | Producer | All sections | 36 REQ · 24 ASM · 26 DEC · 18 OQ · 16 RSK · 14 POL · registry complete |
| `DEL-026` | `registers/traceability.csv` | Requirement → design → system → component → asset/data → test (142 rows) | SKILL | Written | Standard | QA lead | Data + registers | Standard depth: 36 requirement rows + entity families; all refs resolve |
| `DEL-027` | `data/catalog.json` | Items (143), recipes (69), chapters, restorations, décor, economy, aura tokens | Content | Written | Additional (referenced by modules) | Content designer | `tools/build_data.py` | Schema `fsm-catalog/1`; validator PASS |
| `DEL-028` | `data/commissions.json` | 24 commissions with blueprint, crate, canonical weaves, hints, story refs | Content | Written | Additional | Content designer | `tools/build_data.py` | Schema `fsm-commission/1`; validator PASS |
| `DEL-029` | `data/asset-register.csv` | 281 base visual assets with full contract fields | Art/UI | Written | Additional | Art lead | `tools/build_assets.py` | Every field populated; 2.5D tokens in prompts |
| `DEL-030` | `deliverable-manifest.md` | This manifest | SKILL | Written | All | Producer | All files | Every item Written or N/A — reason |

**Additional files referenced by active modules and present in the repository:** `reuse-register.csv` (`DEL-005`), `tools/fsm_data.py`, `tools/fsm_story.py`, `tools/verify_game_data.py`, `tools/simulate_economy.py`, `tools/check_contrast.py`, `tools/build_data.py`, `tools/build_assets.py`, `tools/build_animation_audio.py`, `tools/build_levels_doc.py`, `tools/build_narrative.py`, `tools/build_traceability.py`, `tools/build_master.py`, `tools/validate_package.py`, `tools/spec_assets.py`, `tools/spec_anim.py`, `tools/spec_audio.py`, plus `README.md` and `.gitignore` at the repository root.

**Summary:** 26 deliverables Written (including the 3 data files and the manifest) · 4 N/A — reason (`simulation.md`, `ai-procedural.md`, `monetization.md`, `retention.md`) · 0 Blocked.

## 22. Final self-check

| Check | Result | Evidence |
|---|---|---|
| Output root `.docs/gameplan/` used; no other game's package overwritten (new repository created) | PASS | `PROGRESS.md`, `DEC-025` |
| Gates completed in at most three checkpoints (one-go mode, no `"continue"` waits) | PASS | `PROGRESS.md` gate checklist |
| Prototype testing recorded honestly without blocking the plan | PASS — `HOLD — awaiting prototype test results` (`OQ-010`) | `test-notes.md` §4 |
| Every Deliverable Manifest item is `Written` or `N/A — reason` | PASS (26 Written, 4 N/A) | `deliverable-manifest.md` |
| Every active module has its file; N/A modules are not empty placeholders | PASS (19 ACTIVE, 4 N/A, 0 BLOCKED) | `module-activation.md`, validator |
| All registers current; traceability meets Standard depth | PASS (142 rows, all refs resolve) | `registers/*`, validator |
| Ethics audit complete per preset (full), no open FIX | PASS (46 rows all PASS, 0 open FIX; build re-audit HOLD) | `ethics-audit.md` |
| `asset-engine.md` exists with zero missing prompts | PASS (543 generated + 91 source-only, 0 missing) | `asset-engine.md` §1 |
| Data invariants (Weave Law, reachability, economy) | PASS — `tools/verify_game_data.py` 2,305 checks; `tools/simulate_economy.py` 10,000 runs PASS | §15 evidence log |
| Contrast measurements | PASS — `tools/check_contrast.py` | `accessibility-localization.md` §1 |
| Unity build, tests, profiling, playtests, legal/trademark/rating sign-off | `HOLD — verification pending` | `test-notes.md` §6, `OQ-010`, `OQ-013`, `OQ-015` |
| No fabricated results | PASS — nothing claims a build, playtest or sign-off | this document, `PROGRESS.md` |

**Status statement:** design package complete at Standard depth; prototype result `HOLD — awaiting prototype test results`; release readiness `HOLD — verification pending`.

