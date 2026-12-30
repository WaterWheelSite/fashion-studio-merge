# Module Activation Report — Fashion Studio Merge: The Threads of Memory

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

## Routing notes

- **Preset drivers:** the game has a currency and an unlock economy, so the economy simulator is required at Standard depth (run at 10,000 sessions, `tools/simulate_economy.py`). No ads exist, so no ad-rule simulator is required.
- **Story/creative routing:** a story-driven creative puzzle activates narrative and level/content design together with mechanics; the narrative module's "merge + orders" blueprint (recurring clients with mini-arcs, studio restoration) is used directly.
- **Blocked items:** none. Multiplayer/network was not requested and is not designed.
- **Conditional modules evaluated and not needed:** simulation, AI/procedural, monetization, retention — reasons above, copied into `deliverable-manifest.md` and `GAME-DESIGN.md`.
