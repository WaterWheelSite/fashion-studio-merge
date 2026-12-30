# Accessibility and Localization — Fashion Studio Merge: The Threads of Memory

Owner: UI/accessibility lead. This file owns the measurable accessibility and localization rules; UI layout references it (`screens-and-ui.md`), animation/audio follow its motion, flash, sound-off and haptic rules (`animation-audio.md`), and the ethics audit checks it (`EQ-19`). Target: **WCAG 2.2 AA** for UI plus platform accessibility guidance. Contrast ratios below are measured by `tools/check_contrast.py` against the tokens in `screens-and-ui.md` §5.

## 1. Accessibility requirements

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

## 2. Localization

- **Launch languages:** **English (en)** only (single language at launch, `ASM-012`, `OQ-006`). Rationale: small-team premium launch; the string-key pipeline is ready for later languages without code changes.
- **String keys:** every visible string uses a unique key (`strings/ui.*`, `strings/cms.*`, `strings/item.*`, `strings/stb.*`, `strings/char.*`, `strings/aura.*`, `strings/rst.*`, `strings/settings.*`, `strings/consent.*`). **No text is baked into any image**; the logo wordmark is rendered by the display font over `AST-BRAND-001`.
- **Fonts:** Fraunces (`AST-FONT-001`, SIL OFL 1.1) for display; Atkinson Hyperlegible (`AST-FONT-002`, SIL OFL 1.1) for body — an accessibility-designed face with distinct letterforms — fallback Verdana/sans-serif; both cover Latin-1 and Latin Extended-A. Licences recorded in `release-legal.md` (`LIC-001`, `LIC-002`).
- **Text expansion:** body and button strings allow **+40%** expansion; a pseudo-localization pass (accented characters + 40% padding) is run on every screen at 100% and 150% text (`TC-A11Y-008`).
- **Right-to-left:** `N/A — no RTL language in the launch set`; layouts use anchored containers so mirroring can be added later without redesign.
- **Formatting:** plural rules via the string table (`{count} item/items` variants), tabular numbers for counts, locale-aware thousands separators; no currency symbols on Sparks; dates only in the save metadata (not shown to the player).
- **Workflow:** key extraction from strings JSON → pseudo-localization test → (future) translation → in-context QA → store metadata localization. Story text is generated from `tools/fsm_story.py` with keys `strings/stb.<STB-id>.l1/.l2`.
- **Content check:** family-appropriate language (8+); no idioms that would not translate; short sentences (≤ 80 characters per story line); no baked cultural references; the Grey Season is never described with violence.
- **Store listings:** English metadata and screenshots at standard launch; localized listing assets follow `release-legal.md` if more languages are added.

## 3. Acceptance checklist

- [x] Every accessibility item has a measurable acceptance criterion and a test case (`TC-A11Y-001..010`).
- [x] A sound-off playthrough and a reduced-motion playthrough are in the test plan (`TC-A11Y-004`, `TC-A11Y-005`).
- [x] Colourblind variants, high-contrast option and photosensitivity review are specified (§1).
- [x] Keyboard-only flow and screen-reader labels are specified (§1).
- [x] Launch languages (English), fonts, RTL plan (`N/A — reason`), expansion rule (+40%) and string-key workflow are specified (§2).
- [x] No text is baked into images (§2).
- [x] Settings contain independent sound, music, haptics and reduced-motion toggles (`SCR-SETTINGS-01`).
- [x] Touch targets and focus order are measured; one-hand play is validated in the layout test matrix (`screens-and-ui.md` §7).

**Compliance note:** contrast numbers are measured by `tools/check_contrast.py` (all listed pairs PASS). Build-level verification (screen reader, device layout, colour-blind simulation on device) is `HOLD — verification pending` until a Unity build exists.
