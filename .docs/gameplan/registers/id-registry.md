# ID Registry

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
