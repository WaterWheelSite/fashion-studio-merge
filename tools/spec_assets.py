"""Asset specification for Fashion Studio Merge (art-assets.md, asset-register.csv, asset-engine.md)."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fsm_data as D  # noqa: E402
import fsm_story as S  # noqa: E402

# ------------------------------------------------------------------ look system
LOOK = {
    "adjectives": "warm, tactile, storybook, handcrafted, luminous",
    "light": "fixed top-left 45 degree key light",
    "outline": "4 px #22303F rounded-join ink outline with a darker inner contour",
    "shadow": "soft drop shadow offset 4 px right / 6 px down, blur 8 px, 35% #1F2430",
    "gradient": "gentle 2-3 stop gradient on every surface",
    "lamps": "lamplight #FFD98A, daylight #EAF4FF, shadow tint #1F2430",
    "ui_base": "#26324A", "ui_base_dark": "#1B2436", "ui_paper": "#F6EEDC", "ui_paper_dark": "#E7D8B8",
    "wood": "#8A5A36", "wood_dark": "#5E3B24", "brass": "#C99A3B", "brass_hi": "#F0C96A", "brass_lo": "#8C6624",
    "rose": "#C24A82", "teal": "#177D79", "ink": "#2A2418", "ink_soft": "#5B5244",
    "cream_text": "#F6EEDC", "cream_soft": "#C3CDDF", "error": "#B23A3A", "success": "#2E8B57", "warning": "#C98A1B",
    "disabled": "#9AA3B2", "focus": "#FFE9A8",
}

STYLE_25D = ("2.5D look (2D game art with soft 3D depth, NOT a 3D render): " + LOOK["light"] + ", lit top-left highlight edge, "
             "shaded bottom-right edge, every surface carries a bevel/extrusion, 2-4 depth layers (back shadow, body, highlight, optional rim light), "
             + LOOK["gradient"] + ", " + LOOK["shadow"] + ", " + LOOK["outline"] + ", toy-like storybook craft with stitched fabric, "
             "brass buttons and thread details; style adjectives: " + LOOK["adjectives"] + ".")

NEGATIVE = ("text, letters, numbers, watermark, signature, logo, existing IP or brand characters, photorealism, 3D mesh render look, "
            "flat unshaded rectangle, harsh neon glow, pure white flash, clashing shadows, blur, jpeg artifacts, cropped subject, "
            "duplicate objects, extra limbs, gambling or casino imagery, slot-machine imagery")

NEG_UI = NEGATIVE + ", unreadable low contrast, busy background behind the element, baked-in words"

# ------------------------------------------------------------------ UI kit
# (id, name, size, format, purpose, detail, states[(suffix, desc)], used_in, acceptance)
UI_ASSETS = [
    ("AST-UI-001", "Primary button plate", "512x160 px", "PNG alpha, 9-slice border 48 px",
     "Main call-to-action button (Weave, Present Outfit, Continue, Restore)",
     "a chunky brass-gold capsule button plate with a stitched cream rim and a 10 px lower lip",
     [("default", "raised by the 10 px bevel, full top-left highlight, soft shadow below"),
      ("pressed", "plate travelled down exactly 10 px, lower lip compressed, shadow reduced, highlight dimmed 25%"),
      ("focused", "default face plus a 6 px pale-gold #FFE9A8 focus ring with a 2 px #22303F outer contour"),
      ("disabled", "desaturated 50% grey-brass face, flat highlight, no glow, clearly inactive"),
      ("hover", "lifted 2 px, highlight +12%, soft warm glow, same palette")],
     "SCR-MENU-01, SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-RESTORE-01, SCR-SETTINGS-01, SCR-PAUSE-01",
     "bevel reads at 100% zoom; pressed state travels exactly 10 px; focus ring visible on dark and paper backgrounds"),
    ("AST-UI-002", "Secondary button plate", "512x144 px", "PNG alpha, 9-slice border 44 px",
     "Secondary actions (Pattern Notes, Clear Bench, Back, Swatch Book)",
     "a deep navy-slate #26324A capsule button plate with a cream stitched outline, brass rivets and an 8 px lower lip",
     [("default", "raised by the 8 px bevel, soft outer shadow"),
      ("pressed", "plate travelled down exactly 8 px, lip compressed, highlight dimmed"),
      ("focused", "6 px #FFE9A8 focus ring with dark outer contour"),
      ("disabled", "desaturated slate face with 45% contrast reduction and a small lock notch"),
      ("hover", "lifted 2 px with a +12% rim highlight")],
     "SCR-STUDIO-01, SCR-SWATCH-01, SCR-PAUSE-01, SCR-SETTINGS-01, SCR-MAP-01",
     "reads clearly next to AST-UI-001; 8 px travel on press; no text baked"),
    ("AST-UI-003", "Icon button plate", "192x192 px", "PNG alpha, 9-slice border 40 px",
     "Square icon buttons (pause, back, close, settings, hint, book, gallery)",
     "a rounded wooden-tag square button with a brass rim and a 6 px lower lip",
     [("default", "raised 6 px with full highlight"), ("pressed", "travelled down 6 px, shadow reduced"),
      ("focused", "6 px #FFE9A8 focus ring with dark contour")],
     "SCR-STUDIO-01, SCR-MAP-01, SCR-SWATCH-01, SCR-PAUSE-01, SCR-SETTINGS-01",
     "square 48 dp minimum at 1080p; glyph sits in a separate icon sheet"),
    ("AST-UI-004", "UI icon glyph sheet", "1536x1024 px (24 cells 256x256)", "PNG alpha sheet, 6 columns x 4 rows",
     "All system icons (pause, play, back, close, gear, hint, book, gallery, map, restore, decor, free-weave, home, sound, music, haptics, motion, text, contrast, palette, spark, check, lock, info)",
     "24 navy-ink glyphs drawn on transparent cells, each with a 4 px #22303F outline and a small brass accent dot",
     [("sheet", "6 x 4 grid of 256x256 cells, row-major order: pause, play, back, close, gear, hint, book, gallery, map, restore, decor, free-weave, home, sound, music, haptics, motion, text, contrast, palette, spark, check, lock, info")],
     "all screens",
     "each glyph legible at 48 px; no word-like lettering; consistent stroke weight"),
    ("AST-UI-005", "Toggle switch", "256x128 px", "PNG alpha, 9-slice border 40 px",
     "Settings toggles (sound, music, haptics, reduced motion, high contrast, consent choices)",
     "a pill-shaped switch with a cream track and a brass knob",
     [("off", "knob on the left, cool slate track, small dash icon"), ("on", "knob on the right, teal-lit track, small check icon"),
      ("focused", "6 px #FFE9A8 ring around the whole pill")],
     "SCR-SETTINGS-01, SCR-CONSENT-01",
     "on/off differ by knob position AND icon, not colour only"),
    ("AST-UI-006", "Slider", "512x96 px", "PNG alpha, 9-slice track 24 px",
     "Volume sliders (master, music, sfx)",
     "a stitched cream track with a round brass knob and tick notches",
     [("default", "knob centred, highlight full"), ("pressed", "knob flattened 8% and shadow shrinks"),
      ("focused", "6 px pale-gold ring around the knob")],
     "SCR-SETTINGS-01", "knob 64 px visual / 96 px hit area; track readable in high contrast"),
    ("AST-UI-007", "Tab button", "384x120 px", "PNG alpha, 9-slice border 36 px",
     "Swatch Book tabs (Cloths, Trims, Keepsakes, Garments, Accessories, Outfits, Recipes)",
     "a paper tab with a folded corner and a stitched underline",
     [("default", "cream paper tab at rest"), ("selected", "raised tab with rose underline ribbon and brighter paper"),
      ("pressed", "tab travelled down 4 px"), ("focused", "pale-gold focus ring")],
     "SCR-SWATCH-01, SCR-GALLERY-01",
     "selected state shown by underline shape plus colour"),
    ("AST-UI-008", "Aura chip", "256x96 px", "PNG alpha, 9-slice border 32 px",
     "Aura requirement pips on blueprint sockets and item cards (one per aura plus grey)",
     "a small stitched chip in the aura's colour with the aura icon and a repeating pattern band",
     [("SKY", "sky-blue #3D8FD1 chip, swallow-wing cloud icon, diagonal feather-stroke pattern"),
      ("EMBER", "ember-orange #C8551F chip, hearth flame icon, zigzag ember pattern"),
      ("BLOOM", "blossom-pink #C24A82 chip, five-petal blossom icon, polka-petal pattern"),
      ("TIDE", "sea-teal #177D79 chip, curling wave icon, horizontal wave-band pattern"),
      ("MELODY", "indigo-violet #5E4DB8 chip, beamed eighth-note icon, curved stave-line pattern"),
      ("CROWN", "antique-gold #96660F chip, three-point crown icon, diamond-lattice pattern"),
      ("SPARK", "sun-yellow #F2C230 chip with dark #2A2208 ink, gear-and-star icon, gear-dot pattern"),
      ("GREY", "plain grey #8A9099 chip, blank swatch icon, flat weave lines, no pattern colour")],
     "SCR-STUDIO-01, SCR-SWATCH-01, SCR-BRIEF-01, SCR-HINT-01",
     "each aura distinct by colour, icon and pattern; white or dark ink meets 4.5:1"),
    ("AST-UI-009", "Progress bar", "512x64 px", "PNG alpha, 9-slice border 24 px",
     "District colour return, Swatch Book completion, restoration progress",
     "a stitched groove with a brass end cap and a ribbon fill",
     [("empty", "only the inset groove and stitched rim"), ("partial", "rose ribbon fill at 55% with a chevron weave"),
      ("complete", "full gold-to-rose ribbon with a small ribbon-knot end")],
     "SCR-MAP-01, SCR-SWATCH-01, SCR-GALLERY-01",
     "fill state shown by texture not colour only; no flashing"),
    ("AST-UI-010", "Pattern badge", "192x192 px", "PNG alpha",
     "Positive badges on the completion card (Clean Weave, Unaided, New Discovery)",
     "a round stitched felt badge with a raised brass emblem",
     [("clean-weave", "brass badge with a neat closed-thread emblem"), ("unaided", "rose badge with a single bright needle emblem"),
      ("new-discovery", "teal badge with a small star-and-swatch emblem")],
     "SCR-RESULT-01, SCR-SWATCH-01",
     "each badge distinct in colour and emblem shape; never shown as a loss"),
    ("AST-UI-011", "Spark chip", "320x96 px", "PNG alpha, 9-slice border 30 px",
     "Spark balance display and count-up (Sparks currency)",
     "a cream pill chip with a sun-yellow spark coin and a small plus-glow",
     [("default", "resting chip with full highlight"), ("gain", "brightened rim with a soft gold glow, no flash")],
     "SCR-STUDIO-01, SCR-RESULT-01, SCR-RESTORE-01, SCR-DECOR-01, SCR-MAP-01",
     "coin emblem distinct from any real-world currency; number rendered by font"),
    ("AST-UI-012", "Toast plate", "768x128 px", "PNG alpha, 9-slice border 40 px",
     "Non-blocking messages (saved, restored, discovery added)",
     "a small paper ribbon toast with a brass pin and a soft shadow",
     [("default", "cream ribbon toast"), ("success", "cream toast with a green stitched check pin"),
      ("info", "cream toast with a teal info pin")],
     "all screens",
     "toast never blocks input; auto-dismiss respects reduced motion"),
    ("AST-UI-013", "Tooltip bubble", "512x256 px", "PNG alpha, 9-slice border 36 px",
     "Context help for aura chips, sockets and the Weave Law card",
     "a paper speech bubble with a stitched edge and a small brass tack",
     [("default", "paper bubble with folded corner and shadow")],
     "SCR-STUDIO-01, SCR-BRIEF-01, SCR-SWATCH-01", "readable at 150% text scale"),
    ("AST-UI-014", "Scroll frame and thumb", "256x256 px thumb + 9-slice track", "PNG alpha, 9-slice border 24 px",
     "Swatch Book, recipe list and settings scrolling",
     "a stitched groove track and a brass-capped paper thumb",
     [("track", "recessed stitched track"), ("thumb", "raised paper thumb with a brass cap")],
     "SCR-SWATCH-01, SCR-SETTINGS-01, SCR-GALLERY-01", "thumb is at least 48 dp; focusable"),
    ("AST-UI-015", "Dialog plate", "900x600 px", "PNG alpha, 9-slice border 72 px",
     "Confirmation dialogs (leave with progress, reset tutorial, clear consent)",
     "a stitched paper dialog plate with a wooden rim and a brass corner clasp",
     [("default", "paper plate at elevation 2"), ("warning", "same plate with an amber stitched warning ribbon at the top edge")],
     "SCR-PAUSE-01, SCR-SETTINGS-01, SCR-CONSENT-01, SCR-ERROR-01",
     "title and buttons rendered by fonts; plate has clear 72 px 9-slice border"),
    ("AST-UI-016", "List row", "1024x112 px", "PNG alpha, 9-slice border 28 px",
     "Settings rows, recipe list rows, story replay rows",
     "a paper list row with a stitched seam and a hover lift",
     [("default", "resting paper row"), ("selected", "row with a rose bookmark ribbon on the left edge"),
      ("locked", "dimmed row with a small brass lock emblem")],
     "SCR-SETTINGS-01, SCR-SWATCH-01, SCR-STORYREPLAY-01",
     "row height 112 px at 1080p; selected state has a shape cue"),
    ("AST-UI-017", "Loading spinner", "256x256 px", "PNG alpha",
     "Short waits (boot, chapter load, restoration reveal)",
     "a brass thread spool with a winding thread that loops into a spiral",
     [("default", "spool with thread spiral, designed as a 12-frame rotation built procedurally")],
     "SCR-BOOT-01, SCR-RESTORE-01", "rotation pauses under reduced motion and shows a still spool with text"),
    ("AST-UI-018", "Focus ring", "256x256 px", "PNG alpha, 9-slice border 48 px",
     "Keyboard focus indicator on every interactive element",
     "a double ring: 6 px pale-gold #FFE9A8 inner ring and 2 px #22303F outer contour",
     [("default", "full ring at elevation 3")],
     "all screens", "visible on paper, navy and aura-coloured backgrounds"),
    ("AST-UI-019", "Lock overlay", "256x256 px", "PNG alpha",
     "Locked commission nodes, un-restored rooms and locked Swatch Book cards",
     "a small brass padlock with a stitched keyhole and a soft rim light",
     [("closed", "shackle closed, padlock body lit top-left"), ("open", "shackle lifted, small sparkle at the keyhole")],
     "SCR-MAP-01, SCR-SWATCH-01, SCR-GALLERY-01, SCR-RESTORE-01",
     "padlock reads at 64 px; never the only locked cue (text also present)"),
    ("AST-UI-020", "Ribbon stamp", "384x384 px", "PNG alpha",
     "Completion seal on the outfit card and the Last Collection",
     "a round wax-seal style ribbon stamp with a needle-and-thread emblem",
     [("standard", "rose wax stamp with a brass needle emblem"), ("finale", "gold wax stamp with a flower-crown emblem")],
     "SCR-RESULT-01, SCR-GALLERY-01, SCR-PRESENT-01",
     "stamp is a shape cue; no text baked"),
    # panels and cards
    ("AST-UI-021", "Popup panel (large)", "1280x900 px", "PNG alpha, 9-slice border 80 px",
     "Large popups (Settings, Consent, Restoration, Décor, Story Replay)",
     "a stitched cream paper panel on a wooden frame with brass corner plates and a drop shadow",
     [("default", "elevation 2 panel with full highlight")],
     "SCR-SETTINGS-01, SCR-CONSENT-01, SCR-RESTORE-01, SCR-DECOR-01, SCR-STORYREPLAY-01",
     "9-slice corners hold at 1280x900 and at 150% text"),
    ("AST-UI-022", "Popup panel (medium)", "900x700 px", "PNG alpha, 9-slice border 72 px",
     "Medium popups (Pause, Pattern Notes, Commission Brief, Error)",
     "a stitched cream paper panel with a sewn ribbon header band",
     [("default", "elevation 2 panel"), ("paper", "alternate warmer paper tone for Memory Pages")],
     "SCR-PAUSE-01, SCR-HINT-01, SCR-BRIEF-01, SCR-ERROR-01", "consistent 72 px border across sizes"),
    ("AST-UI-023", "Modal sheet", "1600x1000 px", "PNG alpha, 9-slice border 96 px",
     "Settings, Consent, Credits and Swatch Book pages",
     "a wide ivory paper sheet with a cloth-bound spine on the left and brass desk corners",
     [("default", "elevation 3 sheet with soft shadow")],
     "SCR-SETTINGS-01, SCR-CONSENT-01, SCR-CREDITS-01, SCR-SWATCH-01",
     "sheet edge never clips at 4:3 or 21:9"),
    ("AST-UI-024", "Memory Brief card", "640x860 px", "PNG alpha, 9-slice border 48 px",
     "The customer's request card on the brief screen and studio side panel",
     "a pin-up paper note with a torn top edge, a brass paperclip and a stitched border",
     [("standard", "warm cream note with a rose pin"), ("story", "same note with a gold ribbon pin")],
     "SCR-BRIEF-01, SCR-STUDIO-01", "text area leaves 48 px safe margin"),
    ("AST-UI-025", "Clue ribbon", "640x96 px", "PNG alpha, 9-slice border 30 px",
     "Single clue line strip under the Memory Brief",
     "a narrow cream ribbon strip with a stitched end and a tiny brass tack",
     [("default", "single clue row"), ("highlight", "row lit with a soft pale-gold glow when the linked socket is focused")],
     "SCR-BRIEF-01, SCR-STUDIO-01, SCR-HINT-01", "text expansion of 40% still fits two lines"),
    ("AST-UI-026", "Blueprint socket frame", "280x280 px", "PNG alpha, 9-slice border 40 px",
     "Garment, accessory and keepsake sockets on the blueprint and the mannequin",
     "a stitched square socket with a dashed drop-zone border and a small emblem in the corner",
     [("garment", "socket with a tiny coat-hanger emblem"), ("accessory", "socket with a tiny brooch emblem"),
      ("keepsake", "socket with a tiny heart emblem"), ("filled", "socket with a soft mint glow and a closed stitched check seam"),
      ("invalid", "socket with a soft rose wobble rim and a small cross-stitch, no red flash")],
     "SCR-STUDIO-01, SCR-BRIEF-01", "filled and invalid states differ by seam shape and icon, not colour only"),
    ("AST-UI-027", "Blueprint board", "720x420 px", "PNG alpha, 9-slice border 56 px",
     "The blueprint backing board holding the garment, accessory and keepsake sockets",
     "a cloth-bound pattern board in deep navy with pinned paper and a brass ruler edge",
     [("default", "elevation 1 board with stitched binding")],
     "SCR-BRIEF-01, SCR-STUDIO-01", "holds three AST-UI-026 sockets with 24 px gutters"),
    ("AST-UI-028", "Item card frame", "256x320 px", "PNG alpha, 9-slice border 28 px",
     "Item cards in the tray, Swatch Book and weaving pins",
     "a rounded paper swatch card with a stitched pocket and an aura ribbon strip across the top",
     [("default", "resting card with soft shadow"), ("selected", "card raised 4 px with a pale-gold rim and rose tab"),
      ("dragging", "card lifted 10 px with a larger soft shadow and slight 3 degree tilt"),
      ("new", "card with a small gold star ribbon in the corner"), ("locked", "dimmed silhouette card with a brass lock emblem")],
     "SCR-STUDIO-01, SCR-SWATCH-01, SCR-HINT-01", "aura ribbon strip supports 0, 1 or 2 aura colours via compositing"),
    ("AST-UI-029", "Aura ribbon strip", "256x40 px", "PNG alpha, tileable",
     "Colour-and-pattern strip applied to item cards and chips for each aura",
     "a tileable stitched ribbon band in the aura colour carrying the aura's pattern",
     [("SKY", "sky-blue band with diagonal feather strokes"), ("EMBER", "ember-orange band with zigzag embers"),
      ("BLOOM", "blossom-pink band with polka petals"), ("TIDE", "sea-teal band with wave bands"),
      ("MELODY", "indigo-violet band with stave lines"), ("CROWN", "antique-gold band with diamond lattice"),
      ("SPARK", "sun-yellow band with gear dots"), ("GREY", "plain grey band with flat weave lines")],
     "SCR-STUDIO-01, SCR-SWATCH-01, SCR-BRIEF-01", "tiles seamlessly at 256 px; pattern visible at 40 px height"),
    ("AST-UI-030", "Loom pin pedestal", "300x300 px", "PNG alpha",
     "The two weaving pins on the Loom Bench where ingredients are placed",
     "a round brass-topped wooden pedestal with a stitched felt pad and a small thread hook",
     [("empty", "bare felt pad with a dashed thread circle"), ("hover", "pad rim lit pale gold with a soft pulse ring"),
      ("filled", "pad holding a glowing stitched ring ready to weave")],
     "SCR-STUDIO-01", "hit area 300 px at 1080p; filled ring readable in all colourblind modes"),
    ("AST-UI-031", "Weave result pedestal", "420x420 px", "PNG alpha",
     "The centre result pedestal where a discovery appears",
     "an ornate round pedestal with a stitched velvet top, brass inlay ring and a small spotlight cone from above",
     [("empty", "dim velvet top with a quiet stitched question-mark stitch"),
      ("charging", "brass ring lit and thread motes spiralling inward"), ("revealed", "bright warm spotlight on the velvet top with a gold ring")],
     "SCR-STUDIO-01", "revealed state is the brightest object in the studio HUD frame"),
    ("AST-UI-032", "Mannequin socket ring", "220x220 px", "PNG alpha",
     "The three dress-form sockets on the mannequin (garment, accessory, heart)",
     "a stitched ring with a hanging brass clip and a dotted drop zone",
     [("empty", "open ring with dotted zone"), ("valid", "ring closed with a mint stitched check seam"),
      ("invalid", "ring with a gentle rose cross-stitch wobble"), ("filled", "ring holding a clipped item with a soft gold rim")],
     "SCR-STUDIO-01", "valid and invalid never rely on red/green alone (seam + icon)"),
    ("AST-UI-033", "Present Outfit hero button", "640x200 px", "PNG alpha, 9-slice border 56 px",
     "The hero button that starts the fashion-show presentation",
     "a wide velvet-rose ribbon button with a brass buckle, gold stitch trim and a 12 px lower lip",
     [("default", "raised 12 px with full highlight"), ("pressed", "travelled down 12 px, lip compressed"),
      ("focused", "6 px #FFE9A8 focus ring"), ("disabled", "greyed ribbon with a closed buckle"),
      ("ready", "same as default plus a gentle warm rim glow and a tiny sparkle at the buckle")],
     "SCR-STUDIO-01", "the largest button on the studio screen; ready state readable without colour"),
    ("AST-UI-034", "Map commission node", "224x224 px", "PNG alpha",
     "Commission markers on the Studio Map (24 nodes)",
     "a round shop-sign medallion hanging from a small brass hook with a stitched ribbon",
     [("locked", "dimmed medallion with a padlock and a closed ribbon"), ("available", "lit medallion with an open ribbon and a soft glow"),
      ("completed", "medallion with a full-colour aura ring and a stitched check"), ("story", "medallion topped with a small gold crown-ribbon")],
     "SCR-MAP-01", "states differ by ribbon and emblem shape plus brightness"),
    ("AST-UI-035", "Map path segment", "256x96 px", "PNG alpha, tileable",
     "The stitched street path connecting commission nodes",
     "a dashed stitched thread line along a brass-rimmed street tile",
     [("dormant", "grey dashed stitch line"), ("lit", "warm gold-and-rose stitched line with a small glow")],
     "SCR-MAP-01", "tiles horizontally; lit state animated procedurally"),
    ("AST-UI-036", "District plate", "520x140 px", "PNG alpha, 9-slice border 40 px",
     "District name plates on the Studio Map",
     "a wooden street-sign plate with a brass corner bracket and a painted stitched border",
     [("CH-01", "Threadneedle Lane plate, sky-blue ribbon accent"), ("CH-02", "Boutique Row plate, rose ribbon accent"),
      ("CH-03", "Evenhem Plaza plate, grey bronze accent"), ("CH-04", "Palace Hill & the Attic plate, gold ribbon accent")],
     "SCR-MAP-01", "district name rendered by font, plate is text-free"),
    ("AST-UI-037", "Restoration room card", "560x420 px", "PNG alpha, 9-slice border 48 px",
     "Room restoration cards on the Studio Restoration screen",
     "a pinned polaroid-style card showing the room niche with a brass corner pin",
     [("locked", "faded card with a lock emblem and a stitched 'not yet' ribbon"), ("affordable", "full-colour card with a bright brass pin and a soft glow"),
      ("restored", "full-colour card with a ribbon bow stamp and a warm rim")],
     "SCR-RESTORE-01, SCR-MAP-01", "affordable vs locked differs by pin brightness and emblem"),
    ("AST-UI-038", "Chapter banner", "1280x260 px", "PNG alpha, 9-slice border 72 px",
     "Chapter title banners on the Memory Page and map transition",
     "a wide stitched cloth banner with a brass rod, hanging tassels and a wax tack",
     [("CH-01", "rain-washed sky-blue cloth banner"), ("CH-02", "rose-and-gold cloth banner"),
      ("CH-03", "slate-grey banner with one warm gold stitch line"), ("CH-04", "deep gold-and-rose banner with flower embroidery")],
     "SCR-STORY-01, SCR-MAP-01", "chapter title rendered by font over the banner"),
    ("AST-UI-039", "Outfit card frame", "480x640 px", "PNG alpha, 9-slice border 40 px",
     "Outfit cards in the Gallery and on the completion result",
     "a portrait-format paper card with a stitched photo corners and a ribbon slot at the bottom",
     [("locked", "dimmed card with a needle-and-spool silhouette"), ("unlocked", "full-colour card with gold corner stitches and a ribbon slot")],
     "SCR-GALLERY-01, SCR-RESULT-01", "card holds AST-OUTFIT art at 16:21 without cropping the garment"),
    ("AST-UI-040", "Swatch Book page", "1400x900 px", "PNG alpha, 9-slice border 64 px",
     "The open-book backing for Swatch Book and Gallery pages",
     "an open stitched notebook with cloth-bound spine, ribbon bookmark and brass corner protectors",
     [("left-right", "two-page spread with a centre gutter shadow")],
     "SCR-SWATCH-01, SCR-GALLERY-01", "gutter shadow stays subtle so text contrast holds"),
    ("AST-UI-041", "Recipe card", "480x200 px", "PNG alpha, 9-slice border 32 px",
     "Recipe rows in the Swatch Book showing discovered patterns",
     "a small paper recipe slip with a stitched loop and a tiny ribbon bow",
     [("unknown", "paper slip with a stitched question-mark stitch and a closed bow"),
      ("known", "paper slip with the bow opened and a warm highlight")],
     "SCR-SWATCH-01, SCR-HINT-01", "recipe text rendered by font; slip holds two item icons and an arrow"),
    ("AST-UI-042", "Pattern Notes card", "520x260 px", "PNG alpha, 9-slice border 40 px",
     "Hint tiers shown in the Pattern Notes popup",
     "a folded note card with a pencil sketch dab and a stitched ribbon tab",
     [("aura", "note with a small aura-chip ribbon tab"), ("nudge", "note with a small pencil tab"),
      ("answer", "note with a small needle-and-thread tab")],
     "SCR-HINT-01, SCR-STUDIO-01", "each tier differs by tab shape and icon"),
    ("AST-UI-043", "Memory Page plate", "1600x900 px", "PNG alpha, 9-slice border 96 px",
     "Story vignette paper background on the Memory Page screen",
     "an aged cream storybook page with deckled edges, a stitched spine shadow and pressed flower marks in the corners",
     [("default", "warm cream page with soft vignette")],
     "SCR-STORY-01, SCR-STORYREPLAY-01", "text contrast stays above 4.5:1 across the page"),
    ("AST-UI-044", "Dialogue nameplate", "420x84 px", "PNG alpha, 9-slice border 28 px",
     "Speaker nameplate over story lines",
     "a small brass-rimmed ribbon nameplate with a stitched edge",
     [("default", "ribbon nameplate"), ("memory", "nameplate with a golden thread-light rim for Odette")],
     "SCR-STORY-01, SCR-STORYREPLAY-01", "name rendered by font; readable on all Memory Page plates"),
    ("AST-UI-045", "Portrait frame", "320x320 px", "PNG alpha, 9-slice border 44 px",
     "Frames around character portraits on the brief, studio and result screens",
     "a round-cornered brass frame with a stitched paper mat and a small ribbon tab",
     [("default", "resting frame"), ("speaking", "frame with a soft warm rim glow"), ("happy", "frame with tiny petal sparkles at the top corner")],
     "SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01",
     "portrait art is clipped to a 280 px circle-safe area"),
    ("AST-UI-046", "Skip control", "320x96 px", "PNG alpha, 9-slice border 30 px",
     "Skip story beat control on the Memory Page",
     "a small secondary pill with a double-chevron emblem",
     [("default", "resting pill with double-chevron icon"), ("pressed", "pressed pill")],
     "SCR-STORY-01, SCR-PRESENT-01", "skip is always visible on story beats; 48 dp minimum"),
    ("AST-UI-047", "Gameplay header bar", "1920x132 px", "PNG alpha, 9-slice border 48 px",
     "Top bar of the studio screen holding commission title, hint, pause and swatch buttons",
     "a stitched cloth header strip with a brass rod and hanging tab ends",
     [("default", "deep navy strip with stitched lower edge")],
     "SCR-STUDIO-01, SCR-FREEWEAVE-01", "leaves a 360 px centre safe zone for the commission title"),
    ("AST-UI-048", "Tray shelf", "1920x300 px", "PNG alpha, 9-slice border 56 px",
     "Bottom shelf holding the material tray and discovered items",
     "a wooden studio shelf with a stitched lip, brass label-holder brackets and soft under-shadow",
     [("default", "oak shelf with full top-left highlight")],
     "SCR-STUDIO-01, SCR-FREEWEAVE-01", "shelf top surface is calm so item cards read clearly"),
    ("AST-UI-049", "Weave Law card", "560x420 px", "PNG alpha, 9-slice border 48 px",
     "The Four Stitches reference card (Blend, Tailor, Adorn, Scarf)",
     "a pinned cloth chart stitched with four simple shape diagrams in thread",
     [("default", "cloth chart with four stitched diagrams and brass pins")],
     "SCR-STUDIO-01, SCR-BRIEF-01, SCR-HINT-01", "diagrams are pictograms of kinds only, no words"),
    ("AST-UI-050", "Pause overlay plate", "1280x800 px", "PNG alpha, 9-slice border 80 px",
     "Pause menu sheet",
     "a soft dim navy sheet with a stitched border and a paper menu card pinned in the centre",
     [("default", "dim overlay with centre card")],
     "SCR-PAUSE-01", "dim level keeps backdrop legible at 30%"),
    ("AST-UI-051", "Settings row", "1024x128 px", "PNG alpha, 9-slice border 28 px",
     "A settings row background for toggles and sliders",
     "a paper row with a stitched divider and a small ribbon icon slot on the left",
     [("default", "paper row"), ("focused", "row with pale-gold focus underline")],
     "SCR-SETTINGS-01", "row supports 150% text expansion"),
    ("AST-UI-052", "Consent choice card", "720x260 px", "PNG alpha, 9-slice border 40 px",
     "Equal-prominence consent choice cards (Share anonymous play data / No thanks)",
     "two matching cream choice cards with brass icon medallions (a quill for share, a closed curtain for no)",
     [("share", "card with a quill medallion"), ("decline", "card with a closed-curtain medallion"),
      ("chosen", "chosen card with a stitched check ribbon")],
     "SCR-CONSENT-01", "share and decline cards are visually equal in size, colour weight and position"),
    ("AST-UI-053", "Consent illustration", "900x520 px", "PNG alpha",
     "Calm illustration for the privacy and consent screen",
     "Mira's studio window with a stitched curtain half-drawn and a small brass lock on the window catch",
     [("default", "warm window illustration with a calm palette")],
     "SCR-CONSENT-01", "no scary imagery, no dark patterns, no urgency symbols"),
    ("AST-UI-054", "Tutorial hand", "256x256 px", "PNG alpha",
     "Onboarding pointer for tap and drag gestures",
     "a soft cream gloved hand cursor with a stitched cuff and a brass thimble tip",
     [("tap", "pointing hand with a small ring pulse at the fingertip"), ("drag", "hand with a dotted thread trail behind the fingertip")],
     "SCR-STUDIO-01, SCR-BRIEF-01, SCR-STORY-01", "semi-transparent 85%; never covers the target"),
    ("AST-UI-055", "Tutorial spotlight ring", "512x512 px", "PNG alpha, 9-slice border 96 px",
     "Highlight ring around the next tutorial target",
     "a soft pale-gold spotlight ring with a stitched outer edge and gentle corner ticks",
     [("pulse", "ring at base size"), ("bounce", "ring slightly larger with an arrow tick")],
     "SCR-STUDIO-01, SCR-BRIEF-01", "static under reduced motion"),
    ("AST-UI-056", "Discovery banner", "900x180 px", "PNG alpha, 9-slice border 60 px",
     "The 'New pattern discovered' ribbon over the result pedestal",
     "a sweeping stitched ribbon banner in rose and gold with a small star burst at each end",
     [("standard", "rose-gold ribbon"), ("rare", "gold ribbon with extra star bursts for keepsake and grey-rekindle discoveries")],
     "SCR-STUDIO-01", "item name rendered by font; never covers the result icon"),
    ("AST-UI-057", "Free Weave banner", "900x140 px", "PNG alpha, 9-slice border 48 px",
     "Header ribbon for Free Weave sandbox mode",
     "a relaxed teal cloth ribbon with a needle-and-thread emblem",
     [("default", "teal ribbon with emblem")],
     "SCR-FREEWEAVE-01", "clearly distinct from commission ribbons"),
    ("AST-UI-058", "Error card icon", "256x256 px", "PNG alpha",
     "Friendly illustration for storage and offline error popups",
     "a worried but friendly thread spool with a tangled thread and a small sticking plaster",
     [("default", "spool character with plaster")],
     "SCR-ERROR-01", "friendly, never scary or blaming"),
    ("AST-UI-059", "Outfit reveal frame", "900x1200 px", "PNG alpha, 9-slice border 96 px",
     "Ornate frame shown around the outfit during the fashion-show presentation",
     "a tall gilded dressing-mirror frame with stitched velvet drapes and small footlights",
     [("default", "gold frame with drapes"), ("finale", "gold frame with flower garland and extra footlights")],
     "SCR-PRESENT-01", "frame does not cover the outfit silhouette"),
    ("AST-UI-060", "Spark count-up plate", "480x180 px", "PNG alpha, 9-slice border 44 px",
     "Numeric count-up plate on the result screen",
     "a cream plate with a brass ledger edge and a small ribbon corner",
     [("default", "ledger plate")],
     "SCR-RESULT-01", "digits rendered by font, count readable in <1.2 s"),
]

# ------------------------------------------------------------------ brand assets
BRAND_ASSETS = [
    ("AST-BRAND-001", "Logo emblem", "1024x1024 px", "PNG alpha",
     "Studio emblem used on the menu, splash and app icon",
     "a round brass needle-and-thread emblem: a golden needle piercing a blossom-pink spool, with one rainbow thread looping into a heart-memory knot",
     "ALL screens", "reads at 64 px; no lettering baked"),
    ("AST-BRAND-002", "Splash plate", "1920x1080 px", "PNG",
     "Splash and loading background",
     "a dawn view of an attic studio window over the rooftops of Veloria, warm lamp on a sewing table, fabric bolts and threads, half-drawn curtains",
     "SCR-BOOT-01", "title and loading text rendered by font over the clean left third"),
    ("AST-BRAND-003", "App icon", "1024x1024 px", "PNG (no alpha for store)",
     "App icon for mobile and desktop stores",
     "a rounded-square icon: the brass needle-and-thread emblem over a stitched blush-cream background with a small sky-blue thread corner",
     "store listings, home screen", "legible at 48 px; no text"),
    ("AST-BRAND-004", "Main menu key art", "1920x1080 px", "PNG",
     "Main menu backdrop",
     "the studio interior at golden hour: Mira seen from behind at the sewing table, colour ribbons drifting out of the open window over a greying city that is regaining colour street by street",
     "SCR-MENU-01", "left 40% kept calm for the menu buttons"),
]

# ------------------------------------------------------------------ backgrounds (parallax layers)
BG_LAYER_DETAIL = {
    "CH-01": {
        "far": ("the far skyline of Veloria at rainy dawn, pastel-roofed houses fading into soft grey mist, a few distant windows still glowing, "
                "sky in pale slate blue with a thin warm horizon", "#8FA6C4, #C9D6E6, #FFD98A"),
        "mid": ("Threadneedle Lane's opposite rooftops and chimneys across the street, a string of bunting between lampposts, "
                "one grey delivery van parked far below", "#6F86A6, #E7B98A, #C24A82"),
        "near": ("the attic studio interior wall framing the gameplay stage: sloped ceiling with skylight, pinned paper patterns, thread spools, "
                 "a window sill with a potted plant and a brass lamp, calm warm plaster", "#F1E4C8, #8A5A36, #C99A3B"),
        "foreground": ("soft hanging threads, a dangling measuring tape and drifting dust motes at the frame edges, low opacity, never over the centre", "#E7C98A, #B98A5A"),
    },
    "CH-02": {
        "far": ("Boutique Row's sunset skyline: tiled rooftops, a distant Ferris-like music hall arch, peach-and-lilac sky with lamplight beginning", "#F0B48A, #C98AB8, #6C5BC4"),
        "mid": ("the street of three boutiques (a music shop, a velvet salon, a bell loft) with gas lamps and flower carts", "#D98A5A, #96660F, #C24A82"),
        "near": ("the studio bay window dressed for evening: velvet curtain ties, a music stand, a bowl of ribbon rosettes", "#8A4A6A, #E7C98A, #26324A"),
        "foreground": ("drifting petals and sheet-music notes, a gently swinging shop-bell at the top edge", "#F7A8CB, #F0C96A"),
    },
    "CH-03": {
        "far": ("the Evenhem Plaza skyline: a tall grey Art-Deco loom-tower, rows of identical chimneys, a pale drained sky with a single warm stripe", "#7C8798, #A9B3C2, #E0A81E"),
        "mid": ("the wide grey-stone plaza with standard-issue crates, vans and closed shutters, one small bakery window still warmly lit", "#5C6675, #8A9099, #FFB45A"),
        "near": ("the studio interior gone quiet: drapes half grey, a single work lamp and a stack of coloured thread bobbins kept in a drawer", "#4A5568, #C99A3B, #26324A"),
        "foreground": ("slow grey flannel ribbons drifting at the frame edges with one glowing gold thread among them", "#8A9099, #E0A81E"),
    },
    "CH-04": {
        "far": ("Palace Hill under a huge moon: the palace towers, garden terraces and a sky full of stars, colour returning street by street", "#2B3A6A, #6C5BC4, #FFE9A8"),
        "mid": ("the palace gardens with lanterns being lit and the city rooftops far below beginning to glow in every aura colour", "#3F568A, #F0C96A, #C24A82"),
        "near": ("Grandma's attic: cedar wardrobe with glowing garments, round skylight, hanging firefly lanterns, a mannequin and the open Last Collection chest", "#5A4632, #E7C98A, #C99A3B"),
        "foreground": ("drifting firefly lights and a gently turning paper mobile of hung garments", "#FFE08A, #F7A8CB"),
    },
}


def build_bg_assets():
    out = []
    n = 0
    for ch in D.CHAPTERS:
        for layer in ("far", "mid", "near", "foreground"):
            n += 1
            desc, pal = BG_LAYER_DETAIL[ch["id"]][layer]
            out.append({
                "asset_id": f"AST-BG-{n:03d}", "name": f"{ch['title']} - {layer} layer", "category": "world",
                "purpose": f"Paragraph layer {layer} for chapter {ch['id']} studio stage (parallax factor "
                           + {"far": "0.15", "mid": "0.40", "near": "0.80", "foreground": "1.20"}[layer] + ")",
                "detail": desc, "palette": pal, "size": "2048x1152 px (foreground 2048x1152 with alpha)",
                "format": "PNG, far/mid/near opaque, foreground alpha", "states": [layer], "used_in": f"SCR-STUDIO-01, SCR-FREEWEAVE-01 ({ch['id']})",
                "acceptance": f"layer sits at its parallax factor; centre gameplay zone stays calm; {layer} layer reads as depth",
                "kind": "bg", "chapter": ch["id"], "layer": layer,
            })
    # map sky + 4 district plates
    out.append({"asset_id": f"AST-BG-{n + 1:03d}", "name": "Studio Map - sky strip", "category": "map",
                "purpose": "Backdrop sky for the Studio Map behind the four districts", "detail":
                "a long storybook sky strip shifting from rainy dawn on the left to starry night on the right, with faint clouds",
                "palette": "#8FA6C4, #F0B48A, #7C8798, #2B3A6A", "size": "4096x768 px", "format": "PNG", "states": ["sky"],
                "used_in": "SCR-MAP-01", "acceptance": "tiles wide; four district zones distinguishable", "kind": "map", "chapter": "", "layer": "sky"})
    n += 1
    for ch in D.CHAPTERS:
        n += 1
        out.append({"asset_id": f"AST-BG-{n:03d}", "name": f"Studio Map - {ch['district']} plate", "category": "map",
                    "purpose": f"District scenery plate for {ch['district']} on the Studio Map",
                    "detail": {"CH-01": "a cobbled lane of attic studios and a lit sewing-room window, a parked bicycle and thread bunting",
                               "CH-02": "a parade street of three boutiques with awnings, lamps and balloons",
                               "CH-03": "Evenhem Plaza with the loom-tower, crates and one warm bakery window",
                               "CH-04": "Palace Hill with garden gates, the palace and the attic skylight glowing above"}[ch["id"]],
                    "palette": BG_LAYER_DETAIL[ch["id"]]["mid"][1], "size": "1024x640 px", "format": "PNG",
                    "states": ["dormant", "restored"], "used_in": "SCR-MAP-01",
                    "acceptance": "coexists with AST-UI-034 nodes; colours shift from muted to full when the district is restored",
                    "kind": "map", "chapter": ch["id"], "layer": "district"})
    # restoration room vignettes (7)
    for r in D.RESTORATIONS:
        n += 1
        out.append({"asset_id": f"AST-BG-{n:03d}", "name": f"Restoration vignette - {r['name']}", "category": "world",
                    "purpose": f"Restored room overlay shown on the Studio Restoration screen and revealed in the studio backdrop",
                    "detail": f"a warm storybook vignette of {r['detail']}, fully restored and lit by lamplight",
                    "palette": "#F1E4C8, #8A5A36, #C99A3B", "size": "1024x768 px", "format": "PNG alpha", "states": ["restored"],
                    "used_in": "SCR-RESTORE-01, SCR-STUDIO-01", "acceptance": "reads as part of the same studio; lamp light matches top-left key light",
                    "kind": "world", "chapter": "", "layer": "room"})
    return out


# ------------------------------------------------------------------ characters
def build_char_assets():
    out = []
    for i, (cid, name, role, want, flaw, change, personality, visual, behaviour, sound) in enumerate(S.CAST, start=1):
        states = ["neutral", "joy", "touched"] if cid in S.MAIN_CAST else ["neutral"]
        out.append({
            "base_id": f"AST-CHAR-{i:03d}", "asset_id": f"AST-CHAR-{i:03d}",
            "name": name, "category": "char",
            "purpose": f"Memory portrait for {name} ({role}) shown on brief, studio, result and presentation screens",
            "detail": f"bust portrait of {name}: {visual}; plain stitched cream paper background inside a soft vignette",
            "palette": "#F6EEDC, #2A2418, aura accents", "size": "512x512 px", "format": "PNG alpha", "states": states,
            "used_in": "SCR-BRIEF-01, SCR-STUDIO-01, SCR-RESULT-01, SCR-PRESENT-01, SCR-STORY-01",
            "acceptance": "silhouette and signature accessory read at 96 px; consistent with the cast description; no text",
            "kind": "char", "character": cid,
        })
    return out


CHAR_EXPR = {
    "neutral": "calm, friendly, looking slightly toward the viewer",
    "joy": "eyes bright, a delighted open smile, cheeks lifted",
    "touched": "soft eyes, a small warm smile, one hand near the heart",
}


# ------------------------------------------------------------------ VFX
# (id, name, detail, purpose, frame_w, frame_h, cols, rows, frames, loop, used_in)
VFX_ASSETS = [
    ("AST-VFX-001", "Thread motes", "thread-like glowing motes drifting in a small cluster", "Tick feedback on taps and pin placement", 128, 128, 4, 2, 8, False, "ANM-FX-001, DM-001, DM-002, DM-003"),
    ("AST-VFX-002", "Petal pop", "a small burst of five-petal blossoms in aura colours", "Discovery pop", 128, 128, 5, 2, 10, False, "ANM-FX-002, DM-007"),
    ("AST-VFX-003", "Petal spiral", "a spiral ribbon of petals and thread curls", "Chain discovery escalation", 192, 192, 4, 3, 12, False, "ANM-FX-003, DM-008"),
    ("AST-VFX-004", "Rekindle wave", "a warm colour wave washing across a grey swatch turning it tinted", "Grey rekindle moment", 256, 256, 4, 3, 12, False, "ANM-FX-004, DM-010"),
    ("AST-VFX-005", "Discovery ring burst", "an expanding stitched ring with tiny stars", "Result pedestal reveal", 192, 192, 5, 2, 10, False, "ANM-FX-005, DM-007"),
    ("AST-VFX-006", "Stitch magic circle", "a rotating stitched circle of needle-and-thread glyphs", "Weave charging loop", 160, 160, 4, 2, 8, True, "ANM-FX-006, DM-003"),
    ("AST-VFX-007", "Confetti spectrum", "warm gold and aura-coloured confetti petals with thread tails", "Present Outfit payoff", 256, 256, 6, 2, 12, False, "ANM-FX-007, DM-013, DM-014"),
    ("AST-VFX-008", "Colour bloom wave", "a soft radial wave of colour washing outward from the mannequin over the district", "Colour Bloom district return", 256, 256, 7, 2, 14, False, "ANM-FX-008, DM-014, DM-019"),
    ("AST-VFX-009", "Ribbon swirl", "a curling ribbon trail in the outfit's aura colours", "Presentation swirl", 160, 160, 5, 2, 10, False, "ANM-FX-009, DM-013"),
    ("AST-VFX-010", "Grey drain tendrils", "slow grey thread tendrils curling inward, soft and non-threatening", "Grey Season backdrop beat (narrative only, never on player gear)", 192, 192, 4, 2, 8, True, "ANM-FX-010"),
    ("AST-VFX-011", "Firefly dots", "small soft glowing dots drifting upward", "Firefly tulle and finale ambience", 128, 128, 4, 2, 8, True, "ANM-FX-011, DM-026"),
    ("AST-VFX-012", "Heart pin glow", "a soft golden heart-shaped glow with a stitched outline", "Keepsake placed in the heart socket", 128, 128, 4, 2, 8, False, "ANM-FX-012, DM-012"),
    ("AST-VFX-013", "Sequin trail", "a short trail of star-shaped sequin sparkles", "Spark aura discovery trail", 96, 96, 4, 2, 8, False, "ANM-FX-013, DM-007"),
    ("AST-VFX-014", "Feather flutter", "three soft feathers swirling upward", "Sky aura discovery trail", 128, 128, 4, 2, 8, False, "ANM-FX-014, DM-007"),
    ("AST-VFX-015", "No-resonance puff", "a tiny gentle puff of pale thread ends parting", "No-resonance soft response", 128, 128, 3, 2, 6, False, "ANM-FX-015, DM-004"),
    ("AST-VFX-016", "Fray spark", "a brief harmless tangle of three coloured threads springing apart", "Fray (too many auras) soft response", 128, 128, 3, 2, 6, False, "ANM-FX-016, DM-005"),
    ("AST-VFX-017", "Knot loop", "a small neat knot loop tying and untying", "Identical pair soft response", 96, 96, 3, 2, 6, False, "ANM-FX-017, DM-006"),
    ("AST-VFX-018", "Gold star burst", "a five-point gold star burst with short rays", "Badge award and milestone", 128, 128, 4, 2, 8, False, "ANM-FX-018, DM-016, DM-017"),
]


def vfx_size(v):
    _, _, _, _, fw, fh, cols, rows, frames, loop, _ = v
    return f"{fw * cols}x{fh * rows} px ({cols}x{rows} grid of {fw}x{fh} cells, {frames} frames{' loop' if loop else ''})"


def get_visual_assets():
    """Return list of base visual asset dicts (register rows) and outputs (engine rows)."""
    base = []

    def add(base_id, name, category, purpose, size, fmt, detail, states, used_in, acceptance, **kw):
        base.append({"asset_id": base_id, "name": name, "category": category, "purpose": purpose, "size": size,
                     "format": fmt, "detail": detail, "states": states, "used_in": used_in,
                     "acceptance": acceptance, **kw})

    for (aid, name, size, fmt, purpose, detail, states, used, acc) in UI_ASSETS:
        add(aid, name, "ui", purpose, size, fmt, detail, states, used, acc)
    for (aid, name, size, fmt, purpose, detail, used, acc) in BRAND_ASSETS:
        add(aid, name, "brand", purpose, size, fmt, detail, ["default"], used, acc)
    for b in build_bg_assets():
        add(b["asset_id"], b["name"], b["category"], b["purpose"], b["size"], b["format"], b["detail"], b["states"],
            b["used_in"], b["acceptance"], kind=b["kind"], chapter=b["chapter"], layer=b["layer"], palette=b["palette"])
    for c in build_char_assets():
        add(c["asset_id"], c["name"] + " portrait", "char", c["purpose"], c["size"], c["format"], c["detail"], c["states"],
            c["used_in"], c["acceptance"], kind="char", character=c["character"])
    for v in VFX_ASSETS:
        aid, name, detail, purpose = v[0], v[1], v[2], v[3]
        add(aid, name, "vfx", purpose, vfx_size(v), "PNG alpha sprite sheet", detail, ["sheet"], v[10],
            "frames play in order and loop where stated; colours match the reward colour steps; no full-screen flash")
    # items
    for it in D.ITEMS:
        if it["tier"] == "OUTFIT":
            continue
        add(f"AST-ITEM-{it['id'][-3:]}", f"{it['name']} icon", "item",
            f"Inventory icon for {it['id']} ({it['kind'].lower()}, {D.aura_names(it['aura'])}) shown on cards, pins, blueprint and Swatch Book",
            "256x256 px", "PNG alpha", it["detail"], ["icon"],
            "SCR-STUDIO-01, SCR-SWATCH-01, SCR-BRIEF-01, SCR-HINT-01",
            "object centred with 16 px margin; aura ribbon and rim match the item's aura; silhouette readable at 64 px",
            kind="item", item_id=it["id"])
    # outfits (presentation illustrations)
    for i, c in enumerate(D.COMMISSION_DATA, start=1):
        det = D.OUTFITS[c["id"]][1]
        add(f"AST-OUTFIT-{i:03d}", f"{c['outfit_name']} presentation art", "outfit",
            f"Fashion-show illustration of the completed outfit for {c['id']} ({c['title']})",
            "1024x1280 px", "PNG alpha", det, ["presentation"], "SCR-PRESENT-01, SCR-GALLERY-01, SCR-RESULT-01",
            "full outfit on a 2.5D dress form / silhouette figure, all three parts visible, fabric swells gently; matches AST-ITEM icons",
            kind="outfit", commission=c["id"])
    # store
    store = [
        ("AST-STORE-001", "Store icon 1024", "1024x1024 px", "PNG opaque", "Store app icon (mobile and desktop listings)",
         "the brass needle-and-thread emblem from AST-BRAND-001 on a stitched blush-cream background with a sky-blue thread corner and a small gold spark"),
        ("AST-STORE-002", "Steam header capsule", "920x430 px", "PNG opaque", "Desktop store header capsule",
         "Mira at the studio window waving coloured threads over a greying street, logo emblem on the right, calm cream-and-navy framing"),
        ("AST-STORE-003", "Library capsule", "600x900 px", "PNG opaque", "Desktop store vertical capsule",
         "a vertical composition of three outfits on dress forms with a bright ribbon of thread linking them, studio window behind"),
        ("AST-STORE-004", "Feature graphic", "1024x500 px", "PNG opaque", "Mobile store feature graphic",
         "wide key art: Mira's hand releasing a ribbon of aura-coloured thread across a greying city turning colourful, logo emblem at left"),
    ]
    for (aid, name, size, fmt, purpose, detail) in store:
        add(aid, name, "store", purpose, size, fmt, detail, ["default"], "store listings, SCR-MENU-01",
            "matches brand palette; legible as a thumbnail at 25% size; no text unless the platform requires it")
    return base


def get_generated_outputs():
    """Expand base assets to one row per distinct generated output file."""
    outs = []
    for a in get_visual_assets():
        if a["category"] == "vfx":
            outs.append({"asset_id": f"{a['asset_id']}-sheet", "base_id": a["asset_id"], "name": a["name"] + " sheet",
                         "category": "vfx", "kind": "sheet", "state": "sheet", "state_detail": "", "detail": a["detail"], "purpose": a["purpose"],
                         "size": a["size"], "format": a["format"], "used_in": a["used_in"], "acceptance": a["acceptance"]})
            continue
        states = a["states"]
        if isinstance(states[0], tuple):
            for (suffix, desc) in states:
                outs.append({"asset_id": f"{a['asset_id']}-{suffix}", "base_id": a["asset_id"],
                             "name": f"{a['name']} - {suffix}", "category": a["category"], "kind": a.get("kind", "ui"),
                             "state": suffix, "state_detail": desc, "detail": a["detail"], "purpose": a["purpose"], "size": a["size"],
                             "format": a["format"], "used_in": a["used_in"], "acceptance": a["acceptance"],
                             "layer": a.get("layer", ""), "chapter": a.get("chapter", ""), "palette": a.get("palette", ""),
                             "character": a.get("character", ""), "item_id": a.get("item_id", ""),
                             "commission": a.get("commission", "")})
        else:
            for s in states:
                if a["category"] in ("item", "outfit"):
                    oid, oname, sdetail = a["asset_id"], a["name"], ""
                elif a["category"] == "char":
                    oid, oname, sdetail = f"{a['asset_id']}-{s}", f"{a['name']} - {s} portrait", CHAR_EXPR.get(s, s)
                else:
                    oid, oname, sdetail = f"{a['asset_id']}-{s}", f"{a['name']} - {s}", ""
                outs.append({"asset_id": oid,
                             "base_id": a["asset_id"], "name": oname,
                             "category": a["category"], "kind": a.get("kind", "ui"), "state": s, "state_detail": sdetail,
                             "detail": a["detail"], "purpose": a["purpose"], "size": a["size"], "format": a["format"], "used_in": a["used_in"],
                             "acceptance": a["acceptance"], "layer": a.get("layer", ""), "chapter": a.get("chapter", ""),
                             "palette": a.get("palette", ""), "character": a.get("character", ""),
                             "item_id": a.get("item_id", ""), "commission": a.get("commission", "")})
    return outs


if __name__ == "__main__":
    vis = get_visual_assets()
    outs = get_generated_outputs()
    from collections import Counter
    print("base visual assets:", len(vis), dict(Counter(a["category"] for a in vis)))
    print("generated visual outputs:", len(outs), dict(Counter(o["category"] for o in outs)))
