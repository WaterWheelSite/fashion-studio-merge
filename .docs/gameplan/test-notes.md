# Test Notes and Playtest Plan — Fashion Studio Merge: The Threads of Memory

Owner: QA lead. Gate definitions, prototype pass thresholds, P0-P1 priorities and the release gate are owned by `references/quality-gates-and-validation.md`; test-case design and coverage by `modules/qa-and-playtesting.md`. **No test below has been executed on a Unity build — there is no build yet.** What *has* been executed is recorded in §7 (Python data verifier, economy simulator, contrast checker, package validator).

## 1. Test cases (112)

Priority: **P0** crash/data loss/blocker/privacy; **P1** core play, progression, save, accessibility; **P2** secondary; **P3** polish. Platforms: ALL = Android, iOS, Windows, macOS.

### 1.1 Menu, navigation and UI (TC-UI-010)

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

### 1.2 Gameplay, rules, levels and tutorial (TC-GP-001..028, TC-TUT-001..006)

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

### 1.3 Data, content validation (TC-DAT-001..005)

| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |
|---|---|---|---|---|---|---|---|---|---|
| `TC-DAT-001` | `REQ-031` | `data/catalog.json` | DAT | Repo checkout | Run `python tools/verify_game_data.py` | PASS, 2,305 checks; 143 items, 69 recipes, 24 commissions, 143/143 discoverable | automated | P0 | Windows/macOS dev host |
| `TC-DAT-002` | `REQ-005` | `data/commissions.json` | DAT | Repo checkout | Run `python tools/build_data.py` then `python tools/verify_game_data.py` | Rebuild is deterministic; 24 commissions; 69 canonical weaves; 8 full samples | automated | P0 | dev host |
| `TC-DAT-003` | `REQ-015` | `tools/fsm_story.py`, `narrative.md` | DAT | Repo checkout | Run `python tools/validate_package.py` | 57 beats identical in data and narrative.md; every commission maps to 2 beats; mystery boxes resolve | automated | P1 | dev host |
| `TC-DAT-004` | `REQ-019`, `REQ-020`, `REQ-021` | `asset-engine.md` | DAT | Repo checkout | Run `python tools/build_assets.py`, `build_animation_audio.py`, `validate_package.py` | 543 generated prompts + 91 source-only; zero missing; zero prompt-check failures; 113 ANM, 80 SFX bases, 16 MUS, 7 HAP | automated | P1 | dev host |
| `TC-DAT-005` | `REQ-031` | `GAME-CONTENT-21` | DAT | Unity project (M1) | Import a deliberately broken commission (duplicate aura target) | Importer rejects the file with a clear error; build fails; no partial content loads | automated | P1 | dev host |

### 1.4 Economy, save and progress (TC-ECN-001..008, TC-SAV-001..006)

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

### 1.5 Animation, audio and haptics (TC-ANI-001..006, TC-AUD-001..006)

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

### 1.6 Accessibility and localization (TC-A11Y-001..010)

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

### 1.7 Analytics, privacy and ethics (TC-ANL-001..006, TC-ETH-001..005)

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

### 1.8 Performance, platform and release (TC-PRF-001..005, TC-PLT-001..005, TC-ART-001..003, TC-REL-001..003)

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

## 2. Test techniques and automation

- **Requirement-based and boundary-value tests** for the Weave Law (aura subsets vs exact equality, union size 2 vs 3, grey ∅ + colour), Spark awards (threshold/one below/one above for discoveries, clean, unaided) and restorations (exact balance, one below).
- **State-transition tests** over the commission state machine (`mechanics.md` §3.5); **decision tables** for socket matching (kind × aura × keepsake) and economy awards; **negative tests** for invalid shapes, tampered saves, storage failures.
- **Automated:** EditMode for `FSM.Domain` (Weave Law, sockets, ledger, save migration), PlayMode for flows (tutorial, commission, present, skip, pause/resume), content replay (`TC-GP-024`, 100 repeats), analytics recorder adapter, Python data/simulator/contrast/package validators in CI.
- **Manual:** feel, audio balance, animation polish, tutorial clarity, visual accessibility, device matrix, store assets, playtests.
- **Device matrix (ASM):** low-end Android (e.g. 4 GB RAM, 60 Hz), mid Android, notched high Android, iPhone with notch, Windows laptop, macOS laptop; minimum supported OS versions.
- **Evidence storage:** `test-runs/` outside the design package (build number, device, OS, date, result, screenshots); simulator logs saved per run; playtest notes contain no personal data.

## 3. Playtest protocol

| Element | Specification |
|---|---|
| Rounds | 2 before launch: **Round 1 prototype** (greybox, 3 commissions) and **Round 2 content** (vertical slice + Chapter 1-2 build) |
| Participants | 5-8 per target segment per round matching the Player Needs Profile (cozy-puzzle players 16+); include at least 2 low-experience or accessibility testers; guardian consent and age-appropriate assent for any minor |
| Consent | Written consent; no recording of minors without guardian consent; notes stored without personal data |
| Tasks | First 30 seconds (boot → menu → consent), tutorial, CMS-01-03 (new shapes), one soft response and recovery, CMS-01-06 story finale, a stopping point (result screen), Settings and sound-off/reduced-motion check |
| Observe | Task success, time to first meaningful action, hints used, soft responses before first discovery, confusion points, whether they can explain why a pair will work, stopping behaviour |
| Measure | First-try discovery success, per-commission time vs expected ±25%, enjoyment 1-5, want-to-play-again yes/no, Thank You Test yes/no, perceived fairness 1-5, usability score |
| Iteration rule | Any failed threshold gets a design fix and a re-test with at least 3 new or returning testers before launch |

## 4. Gate 4 prototype scope and protocol (cheapest useful prototype)

- **Build:** Unity greybox (2 days, `ASM-021`): `SCR-STUDIO-01` + `SCR-BRIEF-01` + `SCR-RESULT-01` minimal; 3 commissions — **CMS-01-01** (tutorial), **CMS-01-03** (Retired Pilot), **CMS-02-01** (Lonely Musician, opened directly for the test); 14 base materials (`Homespun Linen`, `Lambswool`, `Mulberry Silk`, `Sailcloth`, `Ribbon`, `Brass Button`, `Lace Trim`, `Sail Thread`, `Feather Trim`, `Leather Cord`, `Opera Satin`, `Bow Tie` + 2 spare), 3 keepsakes, 9 recipes, 3 outfits; grey cards with item names + aura chips (TEMP-ASSET allowed in-engine); 1 background layer; generated beeps for chimes.
- **Test method:** moderated 15-minute sessions, 5 target players matching the Player Needs Profile, on one mid-range Android phone (landscape) and one Windows laptop; tasks from §3; observation sheet stored without personal data. Success = Gate 4 pass test in `references/quality-gates-and-validation.md` (≥ 4/5 understand the goal unaided, ≥ 4/5 want to play more, median enjoyment ≥ 4, median fairness ≥ 4, no crashes/P0) plus the Experience Hypothesis checks (≥ 4/5 explain when a pair will carry the socket's colours; ≤ 2 failed attempts per commission median).

### Gate 4 result

**`HOLD — awaiting prototype test results`** (`OQ-010`). No prototype build or playtest has been run; nothing in this document claims a PASS.

## 5. Regression smoke list (run on every build)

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

## 6. Release-readiness verification (Gate 6)

**`HOLD — verification pending`** (`OQ-010`, `OQ-015`). Required before release: a Unity project and build exist; all 112 test cases executed with evidence; prototype and content-round playtests pass; device profiling meets the budgets; legal/trademark/age-rating/licence sign-off; ethics re-audit on the real build; store assets and metadata complete.

## 7. Evidence log (executed on 2026-12-30)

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

## 8. Acceptance checklist

- [x] Every requirement has priority, acceptance criterion and verification method (`registers/requirements.md`).
- [x] Coverage meets the Standard traceability level (core requirements + entity families; `registers/traceability.csv`).
- [x] Every test area that applies has actual test cases, not just headings (§1).
- [x] Simulators have explicit pass criteria and run counts per preset (economy simulator 10,000 runs PASS; ad simulator N/A — no ads).
- [x] Playtest rounds, participants, tasks, measures, privacy and iteration rules are set (§3-4).
- [x] Device matrix and evidence storage are defined (§2).
- [x] Regression smoke list exists and release gate criteria are tracked (§5-6, `HOLD` until verified).

**Compliance note:** all 112 test cases are specified but **0 Unity test cases are executed**; the Python evidence in §7 is real and reproducible. Gate 4 and Gate 6 remain `HOLD` until a build is tested.
