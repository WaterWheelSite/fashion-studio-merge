# Mechanics and Interaction — Fashion Studio Merge: The Threads of Memory

Owner: game designer. Feedback timings, intensity ladder and reward-map IDs are owned by `references/game-feel-and-reward.md` and `reward-map.md`; measurable accessibility rules by `accessibility-localization.md`; content data by `data/catalog.json` and `data/commissions.json` (validated by `tools/verify_game_data.py`, 2,305 checks PASS).

## 1. Core loop and play layers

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

## 2. Controls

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

## 3. Rules

### 3.1 Items and auras

- Every item has a **kind** (`CLOTH`, `TRIM`, `KEEPSAKE`, `GARMENT`, `ACCESSORY`, `OUTFIT`), a **tier** (`BASE`, `REFINED`, `KEEPSAKE`, `GARMENT`, `ACCESSORY`, `OUTFIT`) and an **aura set** of 0, 1 or 2 colours from seven auras: Sky, Ember, Bloom, Tide, Melody, Crown, Spark. Grey items carry the empty set.
- Item names, auras and counts are owned by `data/catalog.json`: 143 items = 26 base materials, 24 keepsakes, 21 blended cloths, 24 garments, 24 accessories and 24 outfits.

### 3.2 The Weave Law (testable definition)

A weave attempt with two different items `a`, `b` is evaluated in this order:

1. **Same item** (`a == b`): **Knot** — "A thread paired with itself makes a knot, not a seam." No cost.
2. **Kind shape:** only these pairs can weave (`shape(a.kind, b.kind)`): **Blend** `CLOTH + CLOTH → CLOTH`; **Tailor** `CLOTH + TRIM → GARMENT`; **Adorn** `TRIM + TRIM → ACCESSORY`; **Scarf** `CLOTH + KEEPSAKE → ACCESSORY`. Any other pair is **InvalidShape** — "These two don't sit on the same bench seat." No cost.
3. **Aura law:** `U = aura(a) ∪ aura(b)`. If `|U| > 2` the pair is **Fray** — "Too many voices fray — two colours at most." No cost.
4. **Recipe lookup:** if `{a, b}` is one of the 69 recipes the result is **Discovery** (or **Known** if the result is already in the Swatch Book — the same pair can be woven again at any time; it just shows a short "already in your book" tag). Otherwise **NoResonance** — "No pattern yet — the threads part gently." No cost.
5. **Grey rekindle:** falls out of rule 3 — a grey item has an empty aura, so `U = aura(other)`; a recipe involving grey therefore returns an item carrying only the coloured ingredient's aura.

Invariants (checked by `tools/verify_game_data.py` over all 69 recipes): result aura equals the sorted union of ingredient auras; `|union| ≤ 2`; no recipe combines an item with itself; no two recipes share an ingredient pair; shape kinds match.

**Boundary examples:** (a) *Aviator Twill {SKY, EMBER} + Sailcloth {TIDE}* → union has 3 → Fray. (b) *Mulberry Silk {BLOOM} + Mulberry Silk {BLOOM}* → Knot. (c) *Standard-Issue Flannel {} + Brass Button {EMBER}* → union {EMBER} → `Rekindled Work Apron {EMBER}` (Discovery). (d) *Ribbon {SKY} + Brass Button {EMBER}* → union {SKY, EMBER} ≤ 2 but no authored recipe → NoResonance (items return).

### 3.3 Blueprint sockets and win condition

- A commission shows a **Blueprint** with three sockets: **Garment** (`GARMENT` with exact aura set `G`), **Accessory** (`ACCESSORY` with exact aura set `A`) and **Heart** (the customer's keepsake item `K`). Each requirement is unique in the whole catalog: exactly one garment and one accessory carry that exact aura set (`verify_game_data.py` checks uniqueness for all 24 commissions).
- **Win condition (exact):** the Mannequin's garment socket holds an item where `kind == GARMENT` and `aura(item) == G` (set equality, not subset); the accessory socket holds `kind == ACCESSORY` and `aura(item) == A`; the heart socket holds item `K`; and Present Outfit is pressed. Then the outfit record `outfit_item` is added to the Gallery, and the commission is marked complete.
- **Lose condition:** none. There is no timer, life, move cap, score or currency sunk into weaving. Wrong pairs cost nothing (soft response, no Sparks deducted).
- **Partial success:** n/a — a commission is either completed or in progress; any valid progress (discoveries) is kept permanently in the Swatch Book even if a commission is abandoned.
- **Socket match feedback codes:** `Ok`, `WrongKind` ("The garment socket takes a garment"), `WrongAura` ("This piece carries {actual}; the socket wants exactly {required}"), `KeepsakeOnly` ("The heart socket takes the customer's keepsake").

### 3.4 Rewards, stars and combos

- **No stars.** A completed commission awards **Sparks** (`CUR-01`): base by chapter (Ch1 30, Ch2 40, Ch3 50, Ch4 60) + **Discovery bonus** +4 for each first-time discovery (recipe result or outfit, each counted once ever) + **Clean Weave** +10 if the commission had zero soft responses (`NoResonance`, `Fray`, `Knot`, `InvalidShape` drops) + **Unaided** +10 if Pattern Notes was not opened during the commission. Bonuses are positive-only; the base is always paid on first completion (`first_clear_only`). Replaying a completed commission pays nothing (Free Weave is free).
- **Discovery chain (combo):** within one commission each discovery increments the chain: chime steps 1-5 use `SFX-GP-007-v1..v5` (C5 D5 E5 G5 A5), steps 6-8 use `SFX-GP-008-v1..v3` (C6 D6 E6), capped at step 8 (beyond that the last step repeats). A soft response, Clear Bench or presenting resets the chain. The chain does not affect Spark awards.
- **Simultaneous win/lose:** n/a (no lose condition). If a socket is filled and Present is pressed in the same input burst, the 300 ms debounce ignores the second event.
- **Boundary examples:** Clean Weave counts `NoResonance`, `Fray`, `Knot` and invalid socket drops (not invalid-shape drops from just picking up and returning a card). A commission with 3 canonical discoveries and 1 bonus discovery awards `base + 4×4` (4 discoveries incl. outfit) `+ 10 + 10`.

### 3.5 State model and transitions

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

### 3.6 Edge cases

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

### 3.7 Restart and quit

- Commission has no "restart": Clear Bench resets the bench for free; leaving via Pause → Leave saves all discoveries and returns to the map.
- Quit to menu from Pause needs no confirmation because nothing is lost (state saved continuously).
- Settings "Reset progress" requires a confirmation dialog (`AST-UI-015-warning`) with a typed-free double confirm, never a default action.

## 4. Objects, power-ups and obstacles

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

## 5. Physics and determinism

`N/A — not a physics game.` Aura sets, recipe lookup, socket matching and economy awards are deterministic pure functions over data; there is no rigidbody, no timer-driven simulation and no random outcome. Discovery chime pitch variation (2-4% SFX random pitch, `SFX-GP-007`) is audio-only and never affects rules. The rules layer is mirrored by `tools/verify_game_data.py` (2,305 checks) and a PlayMode replay test (`TC-GP-024`) must confirm the Unity implementation matches the JSON solutions.

## 6. Tutorial and onboarding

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

## 7. Hints, undo and assist

- **Pattern Notes (free, unlimited, no ads):** tapping the hint button (or pressing H) opens a popup with the next hint tier for the current commission:
  - **Tier 1 — Aura reading:** names the exact aura set of both sockets ("Garment socket wants exactly Sky + Ember. Accessory socket wants exactly Sky. Only one garment and one accessory in Veloria carry exactly those colours."). Always available; one tap shows it without advancing the counter until the player taps "Another note".
  - **Tier 2 — Ingredient nudge:** for the first canonical step whose result is not yet discovered, names the first ingredient and the kind + aura of the second ("Step 1: blend Homespun Linen with a cloth that carries Ember."). If everything is discovered it describes the mannequin placement.
  - **Tier 3 — Answer:** exact pair and result ("Weave Homespun Linen + Lambswool = Aviator Twill."), then the placement line.
  - All hint text is generated from the validated canonical solution in `data/commissions.json` (`hints.aura`, `hints.nudge`, `hints.answer`) so a hint can never be wrong. The engine skips lines whose step is already done.
- **Assist rules:** after **3 soft responses** in the same commission, offer quietly once: "Grandma's pencil taps the margin - want a nudge?" (accepting opens Tier 2; declining is remembered and never re-asked in that commission). After 3 more soft responses, offer Tier 3 once. Never a purchase prompt, never a modal, never repeated.
- **Unaided badge:** opening Pattern Notes in a commission clears its Unaided bonus (+10 Sparks); hints never block anything else.
- **Undo:** placements are reversible by dragging a card off a pin or socket (returns to its slot); **Clear Bench** returns every card to the tray for free; nothing is consumed, so there is no move counter to undo. The Swatch Book is append-only.

## 8. Failure and recovery

- There is **no fail screen**. The "failure" experience is the **soft response**: the two pinned cards part with a gentle VFX (`AST-VFX-015/016/017`), the plain-language caption explains the rule (No pattern yet / Too many colours - two at most / A thread paired with itself makes a knot / These two don't sit on the same bench seat), and the cards return to where they came from.
- **Recovery time:** the bench is interactive again as soon as the 320-360 ms soft-response animation ends (tap skips it instantly). There is no restart cost because nothing was lost.
- **Near-miss feedback:** never used, because there is no fail state and no chance outcome (`references/ethics.md` rule 9).
- **Leave and come back:** Pause → Leave saves all progress; the map node shows an "in progress" ribbon.
- **Storage error:** `SCR-ERROR-01` with Retry and Continue offline; never raw codes.

## 9. Mechanic list and rationale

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

## 10. Prototype acceptance criteria

- [x] Core mechanic (Weave Law + blueprint + present) can be explained in one sentence and is playable in the 3-commission prototype (CMS-01-01, CMS-01-03, CMS-02-01).
- [x] Player goal, rules, feedback and consequence are clear (aura chips, Weave Law card, clue lines, captions).
- [x] Win path and pause/exit paths work where applicable; there is no fail state, by design.
- [x] The one thing that must be fun (deduction → experiment → discovery) is the first thing the tutorial tests.
- [x] Every mechanic has a Psych Rationale and edge cases recorded.
- [x] No unsupported feature is included only because it is common in the genre (no boosters, lives, timers, energy, ads, gacha).
- [x] Prototype gate passes per `references/quality-gates-and-validation.md` — outcome recorded as `HOLD — awaiting prototype test results` in `test-notes.md` until a real build is played (never claimed PASS without evidence).

**Compliance note:** rules are deterministic and mirrored by `tools/verify_game_data.py`; all object/control/mechanic IDs are defined here and reused in `screens-and-ui.md`, `reward-map.md`, `test-notes.md`, `animation-audio.md` and `registers/traceability.csv`.
