# Technical Plan — Fashion Studio Merge: The Threads of Memory

Owner: Unity lead. General engineering principles live in `references/unity-production-standards.md`; dimension rules in `references/dimension-and-camera-guide.md`; test design in `test-notes.md`; measurable accessibility in `accessibility-localization.md`. Every number is an `ASM` starting value until profiled on target hardware. This is a design and implementation plan, **not** a claim that a Unity project or build exists.

## 1. Technical baseline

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

## 2. Architecture, scenes and assemblies

- **Assemblies:** `FSM.Domain` (aura sets, Weave Law, socket matching, economy ledger — no UnityEngine references except plain types), `FSM.Application` (commission flow, hint engine, discovery ledger, tutorial, presentation controller), `FSM.Infrastructure` (save, content loader, analytics/consent adapters, localization, settings), `FSM.Presentation` (MonoBehaviours, UI, animation/VFX driver, camera, audio), `FSM.Content` (ScriptableObjects + JSON importers/validators), `FSM.Tests.EditMode`, `FSM.Tests.PlayMode`, `FSM.Editor` (content importer, build checks).
- **Dependency direction:** Presentation → Application → Domain; Infrastructure implements interfaces defined in Domain/Application; Domain never references Presentation, UI, sprites or platform APIs (`references/unity-production-standards.md`).
- **Scenes:** `Persistent` (services, UI root, audio, save) + additive `Boot`, `MainMenu`, `Map`, `Studio`. Loading thresholds: show spinner if a load exceeds 200 ms; unload previous additive scene after 2 frames.
- **Content pipeline:** `tools/build_data.py` exports JSON from `tools/fsm_data.py`; a Unity editor importer converts JSON to ScriptableObjects and runs the same checks as `tools/verify_game_data.py`; a failed import fails the build (CI).
- **No per-frame allocations in hot paths:** card drag uses pooled UI objects and cached transforms; string formatting only on value change; particle systems pooled per VFX sheet.

## 3. Key systems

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

## 4. Save system

- **Saved data:** `schemaVersion`, `chaptersUnlocked`, `commissionsCompleted` (with per-commission record: `completedOnce`, `softResponses`, `hintsUsed`, `cleanWeave`, `unaided`, `firstClearPaid`), `discoveredItems` (set), `discoveredRecipes` (derived), `outfitsFound` (set), `sparks` (balance), `restorations` (ordered set), `decorOwned` (set), `beatsSeen`, `beatsSkipped`, `tutorialComplete`, `tutorialSkipped`, `tutorialStep`, `freeWeaveUnlocked`, `endingSeen`, `settings` (music, sfx, haptics, reducedMotion, highContrast, colourBlindPatterns, textScale, captions), `consent` (`analyticsChoice`, `consentVersion`, `decidedAt`), `analyticsQueue` (capped 200), `pendingResult` (for kill during result), `lastScreen`, `playTimeSeconds`.
- **When saved:** after every discovery, socket placement, present, result settle, restoration, décor purchase, setting change, story beat seen, consent change, pause, and on application pause/background. Writes are debounced to at most one per 250 ms; the backgrounding flush is immediate.
- **Atomic write:** serialize to `save.json.tmp` → flush → replace `save.json` → copy previous good `save.json` to `save.bak`. Max size 256 KB (`ASM`). On load: try `save.json`; on parse/validate failure try `save.bak`; if both fail, start fresh and show a calm toast ("Your studio was restored to a fresh start - nothing to worry about").
- **Validation on load:** clamp `sparks` to `[0, 9999]`, filter sets to known IDs, enforce restoration prefix order, drop unknown fields; a repaired save is rewritten.
- **Version and migration chain:** `schemaVersion` integer, currently `1`. Migration example for a future `2` that splits `cleanWeave` into a record: `Migrate1to2(json)` maps old boolean fields into the per-commission record and sets `schemaVersion = 2`; every migration is a pure function covered by a fixture (`TC-SAV-005`). Migration runs in order `1→2→3…` and the pre-migration file is kept as `save.bak`.
- **Clock manipulation:** no timers, streaks, daily rewards or offline earnings exist; `decidedAt`/timestamps are informational only and never gate a rule. Moving the device clock changes nothing in the economy or unlocks.
- **Offline / reinstall:** all progress is local. Reinstall starts fresh unless the platform's automatic app-data backup restores the file (Android auto-backup / iOS device backup); there is no cloud save and no account. Settings → Reset progress lets the player start over deliberately.
- **Save tests (`TC-SAV-001..006`):** kill mid-write (tmp left behind → old save intact), storage full (write fails → error popup, backup untouched), corrupted main file (backup loads), rapid saves (debounce), migration fixtures, reinstall.

## 5. Determinism and repeatability

- **Physics:** `N/A — deterministic rules only.` There is no physics engine use; all outcomes (Weave Law, sockets, economy) are pure deterministic functions of data and state.
- **Replay-safe:** the rules layer consumes only item IDs and commission IDs. `tools/verify_game_data.py` is an independent Python reference implementation of the same rules; the EditMode test `TC-GP-024` replays all 24 canonical paths through the Unity domain and must produce the same results (100 repeated runs on the dev machine and one device class, `ASM-022`).
- **Randomness:** none in gameplay. SFX pitch variation uses a local audio-only RNG seeded per session; it never touches rules or saves.
- **Stuck/edge detection:** none needed; any state is recoverable with Clear Bench and free hints.

## 6. Performance budgets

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

## 7. Platform adaptation

| Platform | Build format and size rule | Session expectation | Features trimmed | Input | Ad flow differences | Save / lifecycle notes |
|---|---|---|---|---|---|---|
| Android (landscape) | AAB via Play, arm64 + armv7, ≤ 350 MB base (ASM), App Bundle; verify Play limits (`POL-004`) | 15-45 min | none | touch | no ads | Back opens Pause; low-memory kill → resume from save; auto-backup allowed; Android 8.0+ |
| iOS (landscape) | IPA via App Store, arm64, ≤ 350 MB (ASM); verify App Store rules (`POL-001`, `POL-002`) | 15-45 min | none | touch | no ads | swipe/home background saves; safe-area/notch insets; iOS 15+ |
| Windows (Steam) | x64 IL2CPP build via Steam; verify Steam review and content survey (`POL-008`, `POL-009`) | 30-60 min | none | mouse + keyboard | no ads | Alt+F4 loses nothing (save per action); windowed/fullscreen toggle |
| macOS | universal (Intel + Apple silicon) build, notarized; verify Gatekeeper rules (`POL-010`) | 30-60 min | none | mouse + keyboard | no ads | Cmd+Q saves on application quit |

Lifecycle notes for all platforms: audio focus loss fades music in 150 ms and restores in 300 ms; there are no timers, so backgrounding never punishes the player; rotation is locked to landscape on phones.

## 8. Build, CI, release and rollback

- **Versioning:** semantic `MAJOR.MINOR.PATCH` + build number (`1.0.0+NNN`); build profiles `Dev`, `QA`, `Store`.
- **Reproducible build steps:** (1) checkout with LFS; (2) `python tools/verify_game_data.py` and `python tools/validate_package.py`; (3) Unity batchmode import + ScriptableObject conversion + content validation; (4) EditMode tests; (5) PlayMode smoke (boot, tutorial step 1-3, weave discovery, present, save round-trip, restore from backup); (6) build per platform; (7) size check vs budgets; (8) upload artifact to the internal release store.
- **Artifact naming:** `FSM_<version>_<platform>_<build>.{aab,ipa,exe,zip}`; artefacts kept per build number.
- **CI pipeline:** runs on every push and nightly; gates on data verifier, package validator, EditMode tests, PlayMode smoke, build size check.
- **Rollback:** store releases are kept one version back; a bad content change is reverted in git and the previous build resubmitted (no remote content delivery exists). Hotfix policy: crash or save-corruption P0 → same-week patch.
- **QA-only debug/cheat menu (`GAME-DIAG-26`, `QA_DEBUG` symbol):** unlock all commissions, set chapter, grant 500 Sparks, jump to commissioning, toggle reduced motion, show FPS/memory overlay, fill Swatch Book, skip presentation, simulate save corruption. Access gate: `Debug.isDebugBuild && QA_DEBUG` only; CI strips the symbol from `Store` builds and `TC-REL-001` checks that no cheat symbol is present in the release binary (IL2CPP symbol scan + a manual menu tap sequence that does nothing in release).

## 9. Coding standards and hygiene

- C# 9, nullable reference types on, one public class per file, `FSM.*` namespaces; no `static` mutable state outside the service root; `ScriptableObject`s only under `Assets/Data`.
- No magic numbers: tuning values live in `FSM.Content` data or a single `Constants` class where the package specifies them.
- Logging: `Log.Info` dev only; `Log.Warn`/`Log.Error` sanitized; never log personal data, file paths or tokens.
- Git: short-lived feature branches, conventional commits, PR review by one other developer; architecture decisions recorded in `registers/decision-log.md`; large binaries in LFS.
- Third-party packages: Unity Input System, URP, TextMeshPro, Addressables, Test Framework (all Unity licences), plus two OFL fonts; recorded in the licence register (`release-legal.md`). No ads, analytics or purchase SDK.

## 10. Technical acceptance checklist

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
