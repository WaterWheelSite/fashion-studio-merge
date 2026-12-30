# Screens and UI — Fashion Studio Merge: The Threads of Memory

Owner: UI designer + Unity UI developer. Visual depth rules (2.5D look) are owned by `art-assets.md`; motion states by `animation-audio.md`; measurable accessibility rules by `accessibility-localization.md`. Asset IDs (`AST-*`), animation IDs (`ANM-*`), sound IDs (`SFX-*`/`MUS-*`) and analytics IDs (`ANL-*`) are the real IDs from `data/asset-register.csv`, `animation-audio.md` and `analytics-privacy.md`. Reference resolution 1920x1080 landscape.

## 1. Screen map and flow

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

### Flow diagram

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

### Navigation rules

- **Android back:** closes the top popup first (`SCR-HINT-01`, `SCR-PAUSE-01`, `SCR-ERROR-01`), then returns to the parent screen; in `SCR-STUDIO-01`/`SCR-FREEWEAVE-01` back opens `SCR-PAUSE-01` and never quits; on `SCR-MAP-01` back returns to `SCR-MENU-01`; on `SCR-MENU-01` back asks "Leave the studio?" once (nothing is lost; progress is saved continuously).
- **Desktop / web focus loss:** gameplay is untimed and saves on every action, so focus loss simply pauses audio (150 ms fade), keeps state and restores on focus gain. No timers run, so nothing is "lost" while unfocused.
- **Home / quit confirmation:** closing the app loses nothing beyond the last action performed within the previous 0 ms-2 s (save is written after every action; a backgrounding event flushes immediately).
- **Purchase, consent and parent-gate paths:** no purchases exist, so no parent gate or store flow is present. Consent is reached from `SCR-CONSENT-01` (first launch) and `SCR-SETTINGS-01` (re-open); both choices have equal shape, size and position; rejecting keeps the game fully playable.
- **Deep links:** none (no notifications, no URLs). Tapping the app icon opens `SCR-BOOT-01` and resumes the last state.
- **Rate prompt:** none in game (`N/A — no in-game rating prompt; players rate through the store at will`, `references/ethics.md` rule 6).

## 2. Screen specifications

### SCR-BOOT-01 — Splash and loading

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

### SCR-CONSENT-01 — Privacy and consent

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

### SCR-MENU-01 — Main menu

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

### SCR-STORY-01 — Memory Page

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

### SCR-STORYREPLAY-01 — Story Replay archive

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

### SCR-MAP-01 — Studio Map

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

### SCR-BRIEF-01 — Commission Brief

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

### SCR-STUDIO-01 — Weave Studio (gameplay HUD)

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

### SCR-FREEWEAVE-01 — Free Weave Studio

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

### SCR-HINT-01 — Pattern Notes popup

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

### SCR-PRESENT-01 — Present Outfit (fashion show)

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

### SCR-RESULT-01 — Commission Complete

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

### SCR-SWATCH-01 — Swatch Book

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

### SCR-GALLERY-01 — Outfit Gallery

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

### SCR-RESTORE-01 — Studio Restoration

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

### SCR-DECOR-01 — Studio Décor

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

### SCR-PAUSE-01 — Pause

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

### SCR-SETTINGS-01 — Settings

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

### SCR-CREDITS-01 — Credits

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

### SCR-ERROR-01 — Error / storage popup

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

## 3. System UI rules

- **Main menu:** at most 4 primary actions; Continue/Play is the largest button; a visible next-reward line and calm progress counts (Swatch, Gallery); Settings, sound and language are reachable in one place; primary actions sit in the lower-left for comfortable reach.
- **Back/navigation:** back closes the top popup first, then returns to the parent screen; in gameplay back opens Pause and never loses progress.
- **Rapid taps:** navigation, reward claims and purchases (restoration/décor) are debounced ≥300 ms after activation and idempotent.
- **Lifecycle:** pause safely on focus loss, calls and backgrounding; audio ducks/mutes (150 ms) and restores (300 ms); no timers exist, so nothing is lost while unfocused; save on every action and on pause/background.
- **Popup rules:** consent = equal-prominence cards, reject as easy as accept, re-open from Settings; no parent gate needed (no purchases, no external links, no data sharing beyond opt-in analytics); offline/error = friendly plain language, Retry and Continue offline where possible, never raw codes; toasts never block input and are announced to screen readers.

## 4. Visual identity and 2.5D look

- **Art style:** warm, tactile, storybook, handcrafted, luminous. Shape language: rounded cards, medallions, capsules, scallops. Lighting: fixed top-left 45° key light. Outline: 4 px #22303F rounded joins. Soft drop shadow 4 px right / 6 px down, blur 8 px, 35% #1F2430. Gradients: gentle 2-3 stop. Textures: paper grain, cloth weave, brass speculars, velvet nap.
- **Mandatory 2.5D look** (full specification in `art-assets.md` §2): every button, panel, card, popup and icon carries a bevel/extrusion (6-14 px at 1080p), 2-4 visual depth layers, a top-left highlight, a bottom-right shaded edge and a soft drop shadow. **No flat unshaded final rectangles.** UI elevation tokens: E0 world (no shadow), E1 cards/shelves (6 px bevel, 3/4/6 px shadow 30%), E2 panels/popups (10 px bevel, 6/8/12 px shadow 35%), E3 modals/toasts (14 px bevel, 10/14/20 px shadow 40%).
- **World visual progression:** each chapter swaps 4 parallax layers (`AST-BG-001..016`); restorations add room vignettes (`AST-BG-022..028`); map district plates move from muted to full colour (`ANM-MAP-004`).

## 5. Colour tokens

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

## 6. Typography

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

## 7. Layout and resolution

- **Reference:** 1920x1080 landscape; Canvas scaler "Scale With Screen Size", match 0.5, reference 1920x1080; safe-area root respects notches, rounded corners and system bars (insets up to 48 px left/right, 32 px top, 24 px bottom on phones).
- **Aspect range:** 16:9 to 21:9 (mobile landscape), 16:10 and 4:3 desktop windows; content anchors to the safe area; backgrounds extend with 10% overscan.
- **Spacing scale:** 8 px base; tokens 8, 16, 24, 32, 48, 64, 96; corner radius 24 px cards, 48 px capsules, 72 px panels.
- **Touch targets:** ≥ 48x48 dp (cards 1.15× hit box); ≥ 16 px between adjacent targets. Focus order defined per screen (§2).
- **Layout test matrix (5+):** 1920x1080 (16:9), 2400x1080 (20:9 phone landscape), 2532x1170 (19.5:9 notched phone), 2048x1536 (4:3 tablet), 1280x800 (16:10 desktop window), plus 1280x720 minimum and 2560x1080 (21:9) clamped extreme; tested at 100% and 150% text.

## 8. Components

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

## 9. Icon and asset inventory

- The complete inventory is `data/asset-register.csv` (281 base visual assets, each with contract fields) and `art-assets.md` §4; per-output prompts are in `asset-engine.md` (392 visual outputs, 7 animation sheets, 125 SFX variants, 19 music outputs). Categories: UI 60 base / 153 outputs, brand 4, backgrounds + map 32, characters 24 base / 38 outputs, VFX sheets 18, item icons 119 (`AST-ITEM-001..119` ↔ `ITM-001..119`), outfit presentation art 24 (`AST-OUTFIT-001..024` ↔ `CMS-01-01..CMS-04-06`), store art 4.
- **Naming:** `ui_`, `brand_`, `bg_`, `map_`, `char_`, `item_`, `outfit_`, `vfx_`, `store_` + asset ID slug + state suffix.
- **Atlas plan:** UI atlases by screen family (max 2048x2048, 4 px padding, no mipmaps); item icons in two 2048x2048 atlases (256 px cells); portraits in one 2048x2048 atlas; backgrounds, VFX sheets and outfit art individual sprites via Addressables per chapter.
- **Compression / resolution:** ASTC 6x6 (UI/items) and 8x8 (backgrounds) on mobile, BC7 on desktop; max texture 2048x2048; sRGB; no build size critical for desktop; mobile initial download target ≤ 350 MB (`ASM`, verify store limits via POL).
- **Placeholders:** prototype builds may use `TEMP-ASSET` cards; none remain in the final pack (asset-engine coverage PASS).

## 10. Unity scene and prefab plan

- **Scenes:** `Boot` (SCR-BOOT-01, SCR-CONSENT-01) → `MainMenu` (SCR-MENU-01, SCR-SETTINGS-01, SCR-CREDITS-01, SCR-STORYREPLAY-01, SCR-SWATCH-01, SCR-GALLERY-01, SCR-RESTORE-01, SCR-DECOR-01 overlays, SCR-ERROR-01) → `Map` (SCR-MAP-01, SCR-STORY-01, SCR-BRIEF-01 overlays) → `Studio` (SCR-STUDIO-01, SCR-FREEWEAVE-01, SCR-HINT-01, SCR-PAUSE-01, SCR-PRESENT-01, SCR-RESULT-01 overlays). Additive load of `Map`/`Studio` with a single `Persistent` scene (services, UI root, audio). Load thresholds: show spinner if a load exceeds 200 ms.
- **Prefab list (owner: Unity developer):** `P_Button_Primary`, `P_Button_Secondary`, `P_Button_Icon`, `P_Button_Hero`, `P_Toggle`, `P_Slider`, `P_Tab`, `P_AuraChip`, `P_ItemCard`, `P_PinPedestal`, `P_ResultPedestal`, `P_SocketRing`, `P_BlueprintBoard`, `P_Mannequin`, `P_MemoryBrief`, `P_MapNode`, `P_PathSegment`, `P_RestorationCard`, `P_OutfitCard`, `P_RecipeCard`, `P_HintCard`, `P_StoryBeat`, `P_PortraitFrame`, `P_Toast`, `P_Dialog`, `P_PopupLarge`, `P_PopupMedium`, `P_ModalSheet`, `P_ChapterBanner`, `P_DiscoveryBanner`, `P_RevealFrame`, `P_ErrorPopup`.
- **Canvas structure:** one Screen Space - Camera canvas per scene root (sort order 0 world UI, 10 screens); popup canvas child (order 20); overlay canvas for presentation/transition (order 30); toast canvas (order 40). A `SafeAreaRoot` applies device insets. World-space canvas is not used (pure 2D UI over layered sprites).
- **Layer/sorting hierarchy (studio):** background far (sorting layer BG_Far, parallax 0.15) → BG_Mid (0.40) → BG_Near (0.80) → studio gameplay layer (Gameplay) → FG (1.20) → VFX layer → UI canvas → popups → toasts.
- **Navigation stack:** `GAME-UI-10` keeps a stack of screen IDs; popups push/pop; back pops the top; modal popups block input to lower layers (input blocker raycast target on the dim plate).
- **Folders:** `Assets/Scripts/{Domain,Application,Infrastructure,Presentation,Content,Editor}`, `Assets/Art/{UI,Brand,BG,Map,Char,Item,Outfit,VFX,Store}`, `Assets/Audio/{SFX,Music,Ambience}`, `Assets/Data/{Catalog,Commissions}`, `Assets/Scenes`, `Assets/Prefabs`, `Assets/Resources` (only boot config), `Assets/Addressables/{Ch01..Ch04,SharedUI}`, `Assets/Tests/{EditMode,PlayMode}`, `Assets/ThirdParty` (fonts only). Addressable groups unload when leaving a chapter.

## 11. UI acceptance criteria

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
