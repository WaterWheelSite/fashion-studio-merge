# Art Direction, 2.5D Look and Asset Register — Fashion Studio Merge: The Threads of Memory

Owner: art lead. Screen layout lives in `screens-and-ui.md`; animation and audio registers live in `animation-audio.md`; the per-asset generation prompts live in `asset-engine.md`; the full machine-readable contract is `data/asset-register.csv`. Generated 2026-12-30 from `tools/spec_assets.py`.

## 1. Art direction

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

## 2. The mandatory 2.5D look system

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

## 3. Asset contract

Every production asset records: asset ID (`AST-<AREA>-<NNN>` plus state/variant suffix per output), name, purpose, dimension (`2.5D`), representation (`ui`, `sprite`, `vfx`, `other`), format, size, pivot, import settings, variants/states, licence, source, acceptance check and the standalone prompt. The machine-readable register is `data/asset-register.csv` with these columns:

`asset_id, name, category, purpose, dimension, representation, format, size, pivot, import_settings, variants, licence, source, generation_prompt, acceptance_check, mesh, rig, lod, collision, materials_or_textures, slicing_or_atlas, sorting_or_occlusion, status`

3D-only fields (`mesh`, `rig`, `lod`, `collision`) are `N/A — 2D asset` because the game is 2.5D (pre-rendered 2D art with soft 3D look). For 2D assets the register records pivot, slicing/atlas, sorting and import settings.

### Inventory summary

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

## 4. Asset register (base assets)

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

### Item icons (`AST-ITEM-001`..`AST-ITEM-119`)

119 item icon assets map one-to-one to item IDs `ITM-001`..`ITM-119` (all non-outfit items in `data/catalog.json`): 26 base materials, 24 keepsakes, 21 blended cloths, 24 garments and 24 accessories. Each icon shows the item on a stitched swatch card with an aura rim band and pattern; grey items carry the plain grey blank band. The outfit items `ITM-120`..`ITM-143` are rendered as presentation art `AST-OUTFIT-001`..`AST-OUTFIT-024` (one per commission `CMS-01-01`..`CMS-04-06`).

## 5. Naming, atlas, compression and import standards

- **Naming:** `ui_`, `brand_`, `bg_`, `map_`, `char_`, `item_`, `outfit_`, `vfx_`, `store_` prefix plus the asset ID slug and state suffix, e.g. `ui_btn_primary_default`, `item_itm_054_aviator_twill`, `char_ch03_tavi_joy`, `bg_ch02_near`.
- **Atlases:** UI atlases grouped by screen family (studio, map, swatch, system), max 2048x2048, 4 px padding, no mipmaps for UI, trilinear + mipmaps for background layers. Item icons share two 2048x2048 atlases (256 px cells, 4 px padding). Character portraits share one 2048x2048 atlas. VFX sheets and outfit art are individual sprites (not atlased) loaded per chapter via Addressables.
- **Compression:** UI and item icons ASTC 6x6 (mobile) / BC7 (desktop); backgrounds ASTC 8x8 / BC7; VFX sheets ASTC 5x5 / BC7. Max single texture 2048x2048. Crunch only for store art. Colour profile sRGB.
- **Import standard:** PNG source, Sprite (2D and UI) mode, PPU 100 for UI at 1080p reference, 9-slice borders set from the asset contract, pivot as recorded in the register, filter bilinear, alpha is transparency, premultiplied alpha off.
- **Source files:** layered PSD/Krita source stored outside the build per asset family; vector source for the icon glyph sheet.
- **Audio:** 48 kHz masters, Ogg Vorbis quality 6 in build, mono SFX / stereo music, loop metadata embedded.

## 6. Placeholder policy

Prototype greybox builds may use `TEMP-ASSET` stand-ins (solid-colour cards with the item name, the label 'TEMP'). Every placeholder is recorded in `test-notes.md` and must be replaced before the vertical slice approval and before release: a `TEMP-ASSET` in a release build is a P1 defect. The final pack contains zero `TEMP-ASSET` items.

## 7. Production workflow and reviews

1. Search existing project and portfolio assets first (`reuse-register.csv` records the result: no reusable runtime art or audio exists in the organisation; only design process and CI tooling are reused).
2. Check licence and source; record in the licence register (`release-legal.md`).
3. Generate one coherent family from the shared style constraints in `asset-engine.md`.
4. Validate silhouette, scale, perspective, palette, lighting and naming.
5. Import and inspect in the real target camera/scene at 1080p and at 720p; never approve from the generator output alone.
6. Review against the row's acceptance check; log rejected work and the fix.
7. Replace all `TEMP-ASSET` placeholders before release.

## 8. Budgets (ASM, validate on device)

| Budget | Target | Notes |
|---|---|---|
| Texture memory in studio scene | ≤ 180 MB low-end mobile, ≤ 320 MB desktop | only current chapter layers + shared UI + item atlas loaded |
| UI atlas memory | ≤ 48 MB | shared UI atlas family |
| Item icon atlas memory | ≤ 32 MB | 2 atlases, only loaded when tray/swatch opens |
| Outfit art loaded | ≤ 2 at a time | loaded for presentation and gallery page |
| Background layers per chapter | 4 layers (far, mid, near, foreground) | one chapter set resident in studio |
| Audio memory | ≤ 60 MB | streamed music, pooled SFX |
| Initial download size | ≤ 350 MB mobile, ≤ 600 MB desktop (ASM) | verify store limits with POL entries |

## 9. Acceptance checklist

- [x] Art direction (pillars, references, shape/lighting rules) is defined.
- [x] Every asset has the full contract fields and an acceptance check (`data/asset-register.csv`, `asset-engine.md`).
- [x] 3D asset fields are `N/A — 2D asset` (2.5D project); 2D assets include pivots, slicing/atlas and import settings.
- [x] The 2.5D look system is specified with concrete values and applied to every visual asset; each chapter has 3 background layers + 1 foreground layer.
- [x] Naming, atlas, compression and import standards are specified.
- [x] Reuse was audited before new assets (`reuse-register.csv`).
- [x] Placeholder policy is defined and zero `TEMP-ASSET` items remain in the final pack.
- [x] Visual reward colours reference `reward-map.md` and `references/game-feel-and-reward.md`.

**Compliance note:** every visual prompt in `asset-engine.md` contains the 2.5D look tokens and exact palette; 281 base visual assets expand to 392 generated visual outputs; 7 animation sheets, 125 SFX variants and 19 music outputs are specified; coverage audit is PASS with zero missing prompts.

