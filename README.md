# Fashion Studio Merge — The Threads of Memory

A **2.5D story-driven creative merge-puzzle adventure** set in **Veloria**, where clothes carry memories. As **Mira**, an apprentice designer who inherits her grandmother's attic studio, you combine fashion items on a Loom Bench — two items of matching weave shape produce a new cloth, accessory or garment whose **aura colours** are the union of both — deduce the colours each customer's memory blueprint asks for, dress the mannequin, and bring a city drained by the **Grey Season** back to colour across **24 handcrafted commissions in 4 chapters**.

> *Every thread has a story. Every outfit has a personality. And sometimes, changing the world begins with changing what someone wears.*

This repository holds the complete **Standard-preset game design and Unity implementation plan** under [`.docs/gameplan/`](.docs/gameplan/). It is a **design package, not a Unity project or playable build**.

- **Start here:** [`.docs/gameplan/GAME-DESIGN.md`](.docs/gameplan/GAME-DESIGN.md) — complete master document with embedded sections, register snapshots, traceability summary and final self-check.
- **Progress, gates & next actions:** [`.docs/gameplan/PROGRESS.md`](.docs/gameplan/PROGRESS.md)
- **Deliverable manifest:** [`.docs/gameplan/deliverable-manifest.md`](.docs/gameplan/deliverable-manifest.md)
- **Asset prompt pack:** [`.docs/gameplan/asset-engine.md`](.docs/gameplan/asset-engine.md) — **543 generated prompts** (392 visual outputs incl. 119 item icons and 24 outfit illustrations, 7 animation sheets, 125 SFX variants, 19 music outputs) plus 91 source-only items; coverage PASS, zero missing prompts.

## Design package map

| Area | File |
|---|---|
| Game profile, classification, needs, Experience Hypothesis, risks | [`profile.md`](.docs/gameplan/profile.md) |
| Module activation (19 active, 4 N/A, 0 blocked) | [`module-activation.md`](.docs/gameplan/module-activation.md) |
| Reuse audit (30 candidates: 3 REUSE, 2 CONFIGURE, 25 NEW) | [`reuse-register.csv`](.docs/gameplan/reuse-register.csv) |
| Core loop, the Weave Law (7 auras, 4 shapes, grey rekindle), controls, sockets, hints, tutorial, no-fail design | [`mechanics.md`](.docs/gameplan/mechanics.md) |
| 6-step colour/pitch ladder and 27 reward rows | [`reward-map.md`](.docs/gameplan/reward-map.md) |
| 24 commissions (4 chapters x 6), difficulty curve, data format, 8 full samples | [`levels.md`](.docs/gameplan/levels.md), [`data/commissions.json`](.docs/gameplan/data/commissions.json) |
| 143-item catalog, 69 recipes, restorations, economy data | [`data/catalog.json`](.docs/gameplan/data/catalog.json) |
| Premise, 24-character cast, 57 skippable beats, 4 mystery boxes | [`narrative.md`](.docs/gameplan/narrative.md) |
| Sparks economy, whole-game balance, 7 restorations, 12 décor items, 10,000-run simulator | [`economy.md`](.docs/gameplan/economy.md) |
| 20 screens, 2.5D UI tokens (measured contrast), typography, components, prefab plan | [`screens-and-ui.md`](.docs/gameplan/screens-and-ui.md) |
| Art direction, mandatory 2.5D look, 281 base visual assets / 392 outputs, budgets | [`art-assets.md`](.docs/gameplan/art-assets.md), [`data/asset-register.csv`](.docs/gameplan/data/asset-register.csv) |
| 113 animations, 80 SFX bases / 125 variants, 16 music cues / 19 outputs, 7 haptics | [`animation-audio.md`](.docs/gameplan/animation-audio.md) |
| Unity 6 LTS / URP 2D baseline, systems, atomic save, performance budgets, CI, strip plan | [`technical-plan.md`](.docs/gameplan/technical-plan.md) |
| Measurable accessibility (WCAG AA contrast, colour-blind patterns, reduced motion, 150% text) and English localization | [`accessibility-localization.md`](.docs/gameplan/accessibility-localization.md) |
| 34 consent-gated analytics events, funnels and KPI decision rules | [`analytics-privacy.md`](.docs/gameplan/analytics-privacy.md) |
| 112 test cases, Gate 4 prototype protocol, smoke list, evidence log | [`test-notes.md`](.docs/gameplan/test-notes.md) |
| Store assets, copy, privacy, licences, production plan, 90-day plan | [`release-legal.md`](.docs/gameplan/release-legal.md) |
| Full ethics audit (`ETH-001..046`, `EQ-01..EQ-21`, Thank You Test) | [`ethics-audit.md`](.docs/gameplan/ethics-audit.md) |
| Registers: requirements (36), assumptions (24), decisions (26), open questions (18), risks (16), policy (14), ID registry, traceability (142 rows) | [`registers/`](.docs/gameplan/registers/) |

## At a glance

- **Genre / view:** 2.5D story-driven creative merge-puzzle adventure; fixed side-view diorama with 4 parallax layers (far 0.15, mid 0.40, near 0.80, foreground 1.20); 2D pre-rendered sprites with a soft 3D look; 1920x1080 landscape reference.
- **Core verbs:** read a memory brief → deduce the aura colours a garment and accessory must carry → drag two items onto the Loom pins → **Weave** → discover (or a gentle soft response with no loss) → dress the Mannequin (garment + accessory + keepsake) → **Present Outfit** → colour returns to the district.
- **Core rule (the Weave Law):** every item carries 0, 1 or 2 auras from seven (Sky, Ember, Bloom, Tide, Melody, Crown, Spark); two different items of matching shape (Blend cloth+cloth, Tailor cloth+trim, Adorn trim+trim, Scarf cloth+keepsake) weave when a recipe exists, and the result carries the sorted union of both auras, never more than two. Grey items carry no aura — pairing grey with a colour rekindles it. Identical pairs make a knot. Sockets accept only the exact kind and exact aura set.
- **No-fail calm design:** no timer, lives, move cap, score or currency cost for weaving; wrong pairs return with a plain-language caption; free unlimited 3-tier hints generated from the validated solution; one extra "Unaided" badge only if you never open them.
- **Scope:** 4 chapters x 6 = 24 commissions (1 tutorial, 18 standard, 5 story); 143 items (26 base, 24 keepsakes, 21 blends, 24 garments, 24 accessories, 24 outfits); 69 recipes; 7 restorations (30/40/60/80/80/120/200 Sparks, 610 total); 12 décor items; 57 story beats; 20 screens; 112 test cases.
- **Platform / model (assumption, pending confirmation):** mobile landscape first (Android 8+, iOS 15+) plus desktop (Windows 10+, macOS 11+); touch + mouse/keyboard; English at launch; premium one-time purchase (USD 9.99 mobile / USD 14.99 desktop planning tiers); no ads, IAP, subscriptions, live ops or notifications.
- **Assets:** 281 base visual assets → 392 outputs; 113 animations (31 sheet-driven, 82 procedural); 80 SFX bases → 125 variants; 16 music cues → 19 outputs; 7 haptics; **543 generated prompts + 91 source-only, missing 0**.

## Status

- **Design package:** complete at Standard design depth (Gates 1, 2, 3 and 5 pass at design level; `tools/validate_package.py` passes).
- **Data validation (run 2026-12-30):** `tools/verify_game_data.py` **PASS — 2,305 checks** (Weave Law for 69 recipes, 24 commissions reachable in order with unique targets, 143/143 items discoverable, every restoration funded at its gate); `tools/simulate_economy.py` **PASS — 10,000 runs, 0 soft locks, 0 negative balances**; `tools/check_contrast.py` **PASS** (WCAG AA text pairs); `tools/validate_package.py` **PASS — 11,431 checks across 32 package files**.
- **Prototype result (Gate 4):** `HOLD — awaiting prototype test results` (no greybox build or 5-player playtest has been run; `OQ-010`).
- **Release readiness (Gate 6):** `HOLD — verification pending` (no Unity project, build, automated test execution, device profiling, accessibility audit, playtest, or legal/trademark/rating/licence sign-off yet; `OQ-010`, `OQ-013`, `OQ-015`).
- **Next step:** confirm `ASM-001..024` and the open questions, build the 3-commission greybox prototype (`CMS-01-01`, `CMS-01-03`, `CMS-02-01`) and run the Gate 4 playtest before content-scale production.

## Validate the package

Requires Python 3.10+ (standard library only). Run from the repository root:

```powershell
python tools/verify_game_data.py
```

```powershell
python tools/simulate_economy.py
```

```powershell
python tools/check_contrast.py
```

```powershell
python tools/validate_package.py
```

`verify_game_data.py` proves the catalog, the Weave Law, commission reachability and the minimum economy. `simulate_economy.py` runs 10,000 full playthroughs. `check_contrast.py` measures the palette. `validate_package.py` checks required files, register counts, ID resolution, narrative text, screen specs, animation/audio registers, asset-prompt coverage (543 generated + 91 source-only, 0 missing), traceability and the no-placeholder rules. All exit 0 on success.

Regenerators (deterministic):

```powershell
python tools/build_data.py
python tools/build_assets.py
python tools/build_animation_audio.py
python tools/build_levels_doc.py
python tools/build_narrative.py
python tools/build_traceability.py
python tools/build_master.py
```

## Working assumptions

All values marked `ASM` in [`.docs/gameplan/registers/assumptions.md`](.docs/gameplan/registers/assumptions.md) are starting assumptions pending owner confirmation or measured evidence — notably the Standard preset, mobile landscape + desktop platforms, premium one-time purchase, 8+ family audience, 24-commission scope, English-only launch, AI-assisted art/audio pipeline, 5.5-6 FTE budget envelope and performance budgets. Decisions are in [`registers/decision-log.md`](.docs/gameplan/registers/decision-log.md); open questions in [`registers/open-questions.md`](.docs/gameplan/registers/open-questions.md); policy sources in [`registers/policy-register.md`](.docs/gameplan/registers/policy-register.md). This is a design package, not legal advice, and not a claim of runtime, performance, accessibility, playtest or legal results.
