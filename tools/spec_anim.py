"""Animation specification for Fashion Studio Merge (animation-audio.md + asset-engine.md sheets)."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fsm_data as D  # noqa: E402

ANIMS: list[dict] = []


def anm(aid, target, trigger, desc, dur, easing, loop, layers, interrupt, reduced, sound, haptic, priority,
        kind="procedural", sheet=None):
    ANIMS.append({
        "id": aid, "target": target, "trigger": trigger, "desc": desc, "dur": dur, "easing": easing,
        "loop": loop, "layers": layers, "interrupt": interrupt, "reduced": reduced, "sound": sound,
        "haptic": haptic, "priority": priority, "kind": kind, "sheet": sheet,
    })


# ------------------------------------------------------------------ ANM-UI
anm("ANM-UI-001", "Screen transitions", "Any screen change", "Quick cross-fade with a soft paper wipe from the top-left", "220", "ease-out", "No",
    "UI overlay + vignette", "Skips to destination on second input", "Instant swap, no wipe", "SFX-UI-009", "N/A", "P1")
anm("ANM-UI-002", "Popup open", "Popup shown", "Plate rises 24 px with 4% overshoot and shadow grows", "180", "ease-out back", "No",
    "UI plate + shadow", "Re-trigger snaps to open", "Fade only, no travel", "SFX-UI-007", "N/A", "P1")
anm("ANM-UI-003", "Popup close", "Popup dismissed", "Plate sinks 16 px and fades", "140", "ease-in", "No",
    "UI plate + shadow", "Re-open cancels close", "Fade only", "SFX-UI-008", "N/A", "P2")
anm("ANM-UI-004", "Button press-down (primary, secondary, icon)", "Pointer or key press on a button",
    "Plate travels down exactly its bevel height (primary 10 px, secondary 8 px, icon 6 px), shadow shrinks 40%, highlight dims 25%", "70", "ease-out", "No",
    "UI sprite state + transform", "Release cancels travel", "Instant state sprite swap, no travel", "SFX-UI-001;SFX-UI-002;SFX-UI-003", "HAP-001", "P0")
anm("ANM-UI-005", "Button release spring-back", "Press released without activation",
    "Plate returns up by its bevel height with a 6% overshoot and settles", "160", "ease-out back", "No",
    "UI transform + shadow", "New press cancels", "Instant state swap", "N/A", "N/A", "P1")
anm("ANM-UI-006", "Focus ring pulse", "Keyboard/controller focus on an element",
    "Pale-gold #FFE9A8 focus ring fades in and breathes between 90% and 100% opacity", "1200", "sine", "Yes",
    "UI ring", "Removed when focus moves", "Static solid ring", "N/A", "N/A", "P1")
anm("ANM-UI-007", "Button idle shimmer", "Primary button at rest", "A soft highlight sweeps the brass rim once every loop; breath scale 1.000 to 1.008", "2400", "sine", "Yes",
    "UI highlight overlay", "Paused when offscreen or modal", "No shimmer, no scale", "N/A", "N/A", "P3")
anm("ANM-UI-008", "Locked / disabled wiggle", "Tap on a locked or disabled control", "Small 3 px horizontal wiggle, 2 cycles", "240", "ease-in-out", "No",
    "UI transform", "Ignored if already wiggling", "Static dim + lock icon", "SFX-UI-010", "N/A", "P2")
anm("ANM-UI-009", "Soft-error shake", "Invalid confirm or blocked action", "Gentle 4 px horizontal shake, 1.5 cycles, never red-flashing", "200", "ease-in-out", "No",
    "UI transform", "Restarts once", "Static cross-stitch icon", "SFX-UI-011", "N/A", "P2")
anm("ANM-UI-010", "Toggle knob slide", "Toggle flipped", "Knob slides across the pill and the track tint eases", "140", "ease-out", "No",
    "UI sprite + transform", "Reverses from current position", "Instant state swap", "SFX-UI-004;SFX-UI-005", "N/A", "P1")
anm("ANM-UI-011", "Tab underline slide", "Tab selected", "Underline ribbon slides to the new tab and paper brightens", "160", "ease-out", "No",
    "UI overlay", "Moves directly to latest tab", "Instant swap", "SFX-UI-006", "N/A", "P2")
anm("ANM-UI-012", "Spark count-up", "Rewards counted on the result screen", "Digits roll up with a small coin hop per step, one tick per 40 ms", "600", "ease-out", "No",
    "UI text + chip", "Skips to final number on tap", "Final number shown at once", "SFX-UI-013", "N/A", "P2")
anm("ANM-UI-013", "Progress bar fill", "Progress value changes", "Ribbon fill eases to the new value with a stitched edge leading", "600", "ease-out", "No",
    "UI fill mask", "Jumps to latest value", "Instant fill", "N/A", "N/A", "P2")
anm("ANM-UI-014", "Toast in and out", "Toast shown", "Ribbon slides in 16 px from the top and fades out after 2.4 s", "180", "ease-out", "No",
    "UI toast", "New toast replaces old", "Fade only, longer dwell", "SFX-UI-020", "N/A", "P2")
anm("ANM-UI-015", "Card select lift", "Item card focused or selected", "Card rises 4 px with a pale-gold rim and soft shadow growth", "120", "ease-out", "No",
    "UI card", "New selection takes over", "Rim only", "N/A", "N/A", "P1")
anm("ANM-UI-016", "Lock shackle open", "Node or room unlocked", "Brass padlock shackle lifts and the lock fades with a tiny star", "320", "ease-out back", "No",
    "UI lock overlay + sparkle", "Jump to unlocked", "Lock disappears with star", "SFX-UI-016", "N/A", "P2")
anm("ANM-UI-017", "Badge stamp", "Badge awarded on result", "Felt badge presses down 4 px with a ring of thread and settles", "340", "ease-out back", "No",
    "UI badge + ring", "Jump to settled", "Badge appears static", "SFX-UI-012", "HAP-005", "P2")
anm("ANM-UI-018", "Tooltip fade", "Tooltip shown", "Bubble fades in and lifts 6 px", "120", "ease-out", "No",
    "UI tooltip", "Replaces immediately", "Fade only", "N/A", "N/A", "P3")
anm("ANM-UI-019", "Ribbon stamp press", "Completion seal stamped", "Wax seal drops 8 px and presses onto the card with a paper dimple", "420", "ease-in then out", "No",
    "UI seal + card shadow", "No interrupt", "Seal appears static", "SFX-UI-015", "HAP-005", "P2")
anm("ANM-UI-020", "Spark chip gain pulse", "Sparks awarded", "Chip rim brightens and scales 1.00 to 1.06 and back", "360", "ease-out back", "No",
    "UI chip", "Jumps to final", "Rim brightens only", "SFX-UI-013", "HAP-001", "P2")

# ------------------------------------------------------------------ ANM-MAP
anm("ANM-MAP-001", "Commission node unlock", "Commission becomes available", "Medallion drops 12 px on its hook, swings twice and lights", "520", "ease-out back", "No",
    "Node sprite + glow", "Jump to lit", "Lit state swap with star", "SFX-UI-016", "HAP-002", "P2")
anm("ANM-MAP-002", "Node idle bob", "Available or story node at rest", "Medallion sways 2 degrees on its ribbon", "3200", "sine", "Yes",
    "Node transform", "Pauses when map hidden", "Static node", "N/A", "N/A", "P3")
anm("ANM-MAP-003", "Path stitch draw", "A commission completes and lights the next path segment", "Stitch dashes draw along the path from the completed node to the next", "700", "ease-out", "No",
    "Path line mask", "Jump to fully drawn", "Line appears lit", "SFX-UI-016", "N/A", "P2")
anm("ANM-MAP-004", "District colour wash", "A chapter's six commissions are complete", "Colour washes across the district plate from the studio outward, grey drains away", "2400", "ease-in-out", "No",
    "Plate tint + wave overlay", "Jump to full colour", "Plate swaps to restored image", "SFX-GP-013", "HAP-004", "P1")
anm("ANM-MAP-005", "Node focus ring", "Node focused or hovered", "Focus ring scales 0.96 to 1.04 and holds", "160", "ease-out", "No",
    "UI ring", "Moves with focus", "Static ring", "SFX-UI-019", "N/A", "P2")
anm("ANM-MAP-006", "District plate slide", "Map scrolled to a district", "Street sign slides in 24 px with the district scenery", "260", "ease-out", "No",
    "Plate + backdrop", "New drag cancels", "Instant scroll", "N/A", "N/A", "P3")
anm("ANM-MAP-007", "Chapter banner unfurl", "Chapter title shown", "Cloth banner unfurls from the left rod with tassels swinging", "480", "ease-out", "No",
    "Banner sprite", "Jump to unfurled", "Banner static", "SFX-UI-009", "N/A", "P2")
anm("ANM-MAP-008", "Map focus pull", "Entering the map from a commission", "Camera eases from the commission district to the whole street", "360", "ease-in-out", "No",
    "Map camera", "Snap to target", "Instant snap", "N/A", "N/A", "P3")

# ------------------------------------------------------------------ ANM-GP (studio bench, mannequin, tray)
anm("ANM-GP-001", "Item pickup lift", "Item card pressed and picked up", "Card lifts 10 px, tilts 3 degrees and shadow grows; begins within 100 ms", "120", "ease-out", "No",
    "Card transform + shadow", "Drop cancels", "Card state swap, no lift", "SFX-GP-001", "HAP-001", "P0")
anm("ANM-GP-002", "Item drag follow", "Item dragged to a pin, socket or bench slot", "Card follows the pointer with a soft 40 ms lag and a thread trail", "loop", "linear", "Yes",
    "Card transform + trail", "Drop cancels trail", "Card snaps to pointer, no trail", "N/A", "N/A", "P0")
anm("ANM-GP-003", "Item drop on pin", "Item released over a loom pin", "Card settles into the pin with a squash 6% and the pin ring lights", "180", "ease-out back", "No",
    "Card + pin ring", "Next pickup takes over", "Ring lights instantly", "SFX-GP-002", "HAP-001", "P0")
anm("ANM-GP-004", "Item snap back", "Item released on an invalid spot", "Card arcs back to its tray slot", "220", "ease-in-out", "No",
    "Card transform", "Next pickup takes over", "Card returns immediately", "SFX-GP-003", "N/A", "P1")
anm("ANM-GP-005", "Pin ring glow", "Pin filled with an item", "Stitched ring glows in the item's aura colour(s) with a 2 px lift", "240", "ease-out", "No",
    "Pin ring + glow", "Second pin replaces glow", "Static coloured ring", "SFX-GP-004", "N/A", "P1")
anm("ANM-GP-006", "Weave charging loop", "Weave pressed with two valid pins", "Two thread lines spin inward to the result pedestal over the stitched magic circle (AST-VFX-006)", "900", "ease-in", "Yes",
    "FX sheet + pedestal ring", "Aborted if result is a soft response", "Static pedestal ring with text 'Weaving...'", "SFX-GP-005;SFX-GP-006", "N/A", "P0")
anm("ANM-GP-007", "Discovery burst", "A recipe resolves to a new item", "Result pedestal reveals the item: ring burst (AST-VFX-005), petal pop (AST-VFX-002), aura-coloured glow, card flies to tray", "720", "ease-out back", "No",
    "FX sheets + item card + pedestal light", "Tap skips to result in tray", "Static reveal: item card, outline pulse, text 'New pattern'", "SFX-GP-007;SFX-GP-008;SFX-GP-009", "HAP-003", "P0", "sheet",
    {"asset": "AST-VFX-002", "frames": 10, "cols": 5, "rows": 2, "fw": 128, "fh": 128})
anm("ANM-GP-008", "No-resonance puff", "Two valid-kind items with no recipe (union <= 2)", "Items part gently with a pale thread puff (AST-VFX-015) and return to the tray; no penalty", "360", "ease-out", "No",
    "FX sheet + item cards", "Next pickup takes over", "Items return instantly, text 'No pattern yet'", "SFX-GP-010", "N/A", "P1", "sheet",
    {"asset": "AST-VFX-015", "frames": 6, "cols": 3, "rows": 2, "fw": 128, "fh": 128})
anm("ANM-GP-009", "Fray response", "Two items whose aura union has 3 colours", "Three harmless coloured threads spring apart (AST-VFX-016); text explains 'too many voices - two colours at most'", "360", "ease-out", "No",
    "FX sheet + item cards", "Next pickup takes over", "Static fray icon + text", "SFX-GP-011", "N/A", "P1", "sheet",
    {"asset": "AST-VFX-016", "frames": 6, "cols": 3, "rows": 2, "fw": 128, "fh": 128})
anm("ANM-GP-010", "Knot response", "The same item placed on both pins", "A small knot loop ties and unties (AST-VFX-017); text 'a thread paired with itself makes a knot'", "320", "ease-out", "No",
    "FX sheet + item cards", "Next pickup takes over", "Static knot icon + text", "SFX-GP-012", "N/A", "P1", "sheet",
    {"asset": "AST-VFX-017", "frames": 6, "cols": 3, "rows": 2, "fw": 96, "fh": 96})
anm("ANM-GP-011", "Result floats to tray", "Discovery card settles into the tray", "Card arcs from the result pedestal into its tray slot with a 4% squash on landing", "420", "ease-in-out", "No",
    "Card transform", "Jump to tray", "Card appears in tray", "SFX-GP-021", "N/A", "P1")
anm("ANM-GP-012", "Discovery banner sweep", "New pattern discovered", "Ribbon banner (AST-UI-056) sweeps left to right above the pedestal, then folds away", "520", "ease-out", "No",
    "UI banner", "Tap dismisses", "Banner appears static", "SFX-GP-009", "N/A", "P1")
anm("ANM-GP-013", "Grey rekindle wave", "A recipe involves a grey item plus an aura item", "Warm colour wave (AST-VFX-004) washes from the coloured ingredient into the grey one; the result glows in the carried aura", "820", "ease-in-out", "No",
    "FX sheet + item glow", "Tap skips to result", "Result card appears with a gold rim, text 'Grey rekindled'", "SFX-GP-013", "HAP-004", "P1", "sheet",
    {"asset": "AST-VFX-004", "frames": 12, "cols": 4, "rows": 3, "fw": 256, "fh": 256})
anm("ANM-GP-014", "Mannequin socket fill", "Item dropped on a matching mannequin socket", "Socket ring closes with a mint stitched check seam and the item clips in", "300", "ease-out back", "No",
    "Socket ring + item", "Next drop takes over", "Ring closes instantly", "SFX-GP-014", "HAP-002", "P0")
anm("ANM-GP-015", "Mannequin socket invalid wobble", "Item dropped on a socket it does not match", "Ring does a gentle cross-stitch wobble and the item returns; plain text says why", "240", "ease-in-out", "No",
    "Socket ring", "Next drop takes over", "Cross-stitch icon + text", "SFX-GP-015", "N/A", "P1")
anm("ANM-GP-016", "Heart pin glow", "Keepsake placed in the heart socket", "Soft golden heart glow (AST-VFX-012) blooms and then breathes at 85-100% opacity", "1800", "sine", "Yes",
    "FX sheet + socket glow", "Stops when keepsake removed", "Static gold heart outline", "SFX-GP-016", "N/A", "P2", "sheet",
    {"asset": "AST-VFX-012", "frames": 8, "cols": 4, "rows": 2, "fw": 128, "fh": 128})
anm("ANM-GP-017", "Present button ready glow", "All three mannequin sockets are valid", "Hero button rim glows warm gold and a tiny sparkle orbits the buckle", "1400", "sine", "Yes",
    "Button glow + sparkle", "Stops on press", "Static bright rim", "N/A", "N/A", "P1")
anm("ANM-GP-018", "Clear bench sweep", "Clear Bench pressed", "Cards slide back to the tray along thread lines", "260", "ease-in", "No",
    "Card transforms", "New pickup cancels", "Cards snap back", "SFX-GP-020", "N/A", "P2")
anm("ANM-GP-019", "Aura chip pop", "Aura chip appears or is focused", "Chip pops 1.00 to 1.08 and settles; pattern band sweeps once", "220", "ease-out back", "No",
    "UI chip", "Settles immediately", "Static chip", "N/A", "N/A", "P3")
anm("ANM-GP-020", "Tray shuffle in", "Commission starts and the tray fills", "Tray cards fan in from the shelf left to right in 30 ms steps", "420", "ease-out", "No",
    "Card transforms", "Cards appear at once", "Cards appear", "SFX-GP-021", "N/A", "P2")
anm("ANM-GP-021", "New badge pulse", "Card marked new in tray or Swatch Book", "Small gold star ribbon pulses 1.00 to 1.12 and back", "1600", "sine", "Yes",
    "Badge overlay", "Cleared when viewed", "Static star badge", "N/A", "N/A", "P3")
anm("ANM-GP-022", "Swatch entry flip-in", "New item added to the Swatch Book", "Page corner flips and the new entry slides into its grid cell", "360", "ease-out", "No",
    "Swatch page + card", "Jump to placed", "Entry appears", "SFX-GP-022", "N/A", "P2")

# ------------------------------------------------------------------ ANM-CHAR (sheet + procedural)
anm("ANM-CHAR-001", "Mira idle loop", "Studio screen at rest", "Mira sits at the worktable: gentle breathing, braid sway, pencil tap every second loop", "1200", "ease-in-out", "Yes",
    "Sprite sheet 4x2 of 512x512 cells, 8 frames (f01-f08), 150 ms per frame", "Paused when modal or not on studio screen", "Static frame f01 with no sway",
    "SFX-CHAR-025", "N/A", "P1", "sheet", {"asset": "AST-CHAR-001", "frames": 8, "cols": 4, "rows": 2, "fw": 512, "fh": 512})
anm("ANM-CHAR-002", "Mira weave gesture", "Weave pressed with valid pins", "Mira leans in and pulls both hands apart like drawing thread; ends back at idle f01", "1000", "ease-out", "No",
    "Sprite sheet 6x2 of 512x512 cells, 12 frames (f01-f12), 83 ms per frame", "Snaps to idle f01 on skip", "Static pose f06 with text 'Weaving...'",
    "SFX-CHAR-026", "N/A", "P1", "sheet", {"asset": "AST-CHAR-001", "frames": 12, "cols": 6, "rows": 2, "fw": 512, "fh": 512})
anm("ANM-CHAR-003", "Mira present cheer", "Present Outfit pressed", "Mira rises and spreads her arms as the mannequin turns; a small delighted hop at the end", "900", "ease-out back", "No",
    "Sprite sheet 5x2 of 512x512 cells, 10 frames (f01-f10), 90 ms per frame", "Jumps to final frame", "Static pose f08",
    "SFX-CHAR-027", "N/A", "P1", "sheet", {"asset": "AST-CHAR-001", "frames": 10, "cols": 5, "rows": 2, "fw": 512, "fh": 512})
anm("ANM-CHAR-004", "Mira thinking tap", "Pattern Notes opened or pins empty for 12 s", "Mira tilts her head and taps her pencil twice", "800", "ease-in-out", "No",
    "Sprite sheet 4x2 of 512x512 cells, 8 frames (f01-f08), 100 ms per frame", "Cancels to idle", "Static pose f05", "SFX-CHAR-028", "N/A", "P2", "sheet",
    {"asset": "AST-CHAR-001", "frames": 8, "cols": 4, "rows": 2, "fw": 512, "fh": 512})
anm("ANM-CHAR-005", "Odette memory vignette", "Memory Page story beat with Odette or a chapter open", "Odette glows inside a soft golden thread-light vignette; thread loops drift slowly around her", "2400", "sine", "Yes",
    "Sprite sheet 4x2 of 512x512 cells, 8 frames (f01-f08), 300 ms per frame", "Fades to static portrait on skip", "Static Odette portrait with gold rim",
    "SFX-CHAR-002", "N/A", "P2", "sheet", {"asset": "AST-CHAR-002", "frames": 8, "cols": 4, "rows": 2, "fw": 512, "fh": 512})
anm("ANM-CHAR-006", "Portrait appear", "A customer portrait enters the brief, result or presentation", "Portrait slides in 20 px with a paper-tab flip and settles", "260", "ease-out back", "No",
    "Portrait frame + art", "Replaces immediately", "Fade in", "SFX-CHAR-029", "N/A", "P2")
anm("ANM-CHAR-007", "Portrait react-happy", "Customer's memory returns on the result screen", "Portrait swaps to joy expression with a 4% bounce and petal sparkles at the corner", "520", "ease-out back", "No",
    "Portrait art + sparkle", "Holds joy expression", "Joy portrait static", "SFX-CHAR-030", "HAP-002", "P1")
anm("ANM-CHAR-008", "Portrait react-touched", "Emotional story beat closes", "Portrait swaps to touched expression with a soft warm glow and one sparkle", "900", "ease-in-out", "No",
    "Portrait art + glow", "Holds touched expression", "Touched portrait static", "SFX-CHAR-031", "N/A", "P2")
anm("ANM-CHAR-009", "Portrait exit", "Leaving brief or result", "Portrait slides out with a small tab fold", "200", "ease-in", "No",
    "Portrait frame + art", "New portrait replaces", "Fade out", "N/A", "N/A", "P3")
anm("ANM-CHAR-010", "Customer presented reveal", "Presentation: outfit reveal point", "The outfit art turns on the dress form while the customer portrait appears beside it with a joy expression", "600", "ease-out back", "No",
    "Outfit art + portrait", "Tap skips to final pose", "Outfit and portrait shown static", "SFX-GP-018", "HAP-006", "P0")
anm("ANM-CHAR-011", "Voss cuff-straighten tell", "Voss portrait appears (CMS-03-06, CMS-04-05)", "Voss's portrait nudges 2 px as he straightens a cuff (signature behaviour cue)", "700", "ease-in-out", "No",
    "Portrait art nudge", "Ignores re-trigger", "Static portrait", "SFX-CHAR-007", "N/A", "P3")
anm("ANM-CHAR-012", "Pip bounce tell", "Pip portrait appears (CMS-03-01, finale)", "Pip hops 4 px twice with a pencil wobble", "600", "ease-out back", "No",
    "Portrait art hop", "Ignores re-trigger", "Static portrait", "SFX-CHAR-004", "N/A", "P3")
anm("ANM-CHAR-013", "Tavi salute tell", "Tavi portrait appears (CMS-01-03, finale)", "Tavi salutes with two fingers (portrait overlay)", "600", "ease-out", "No",
    "Portrait art nudge", "Ignores re-trigger", "Static portrait", "SFX-CHAR-003", "N/A", "P3")
anm("ANM-CHAR-014", "Elowen hum tell", "Elowen portrait appears (CMS-02-01, finale)", "Elowen closes his eyes for one beat as if humming", "700", "ease-in-out", "No",
    "Portrait art nudge", "Ignores re-trigger", "Static portrait", "SFX-CHAR-005", "N/A", "P3")
anm("ANM-CHAR-015", "Isolde hands tell", "Isolde portrait appears (CMS-04-06, finale)", "Isolde folds her hands like holding a small bird", "700", "ease-in-out", "No",
    "Portrait art nudge", "Ignores re-trigger", "Static portrait", "SFX-CHAR-006", "N/A", "P3")
anm("ANM-CHAR-016", "Portrait idle breathing", "Any portrait at rest on the studio screen", "Portrait frame breathes 1.000 to 1.006 over 2 s", "2000", "sine", "Yes",
    "Portrait frame scale", "Paused when modal", "No breathing", "N/A", "N/A", "P3")

# ------------------------------------------------------------------ ANM-AMB (16 layers + 2 studio ambience)
AMB_LAYER_META = {
    "far": ("far skyline drift: clouds slide 6 px over the loop and distant windows twinkle softly", "16 s", "0.15"),
    "mid": ("mid street life: bunting sways, a lamp flickers gently, a van or cart eases across once", "14 s", "0.40"),
    "near": ("near interior calm: curtains breathe 4 px, lamp glow breathes 3%, pinned paper edges flutter", "10 s", "0.80"),
    "foreground": ("foreground particles and props: slow drift and gentle sway at the frame edges only, 60% opacity", "12 s", "1.20"),
}
n = 0
for ch in D.CHAPTERS:
    for layer in ("far", "mid", "near", "foreground"):
        n += 1
        desc, loop_len, factor = AMB_LAYER_META[layer]
        anm(f"ANM-AMB-{n:03d}", f"Ambient — {ch['title']} {layer} layer (AST-BG-{n:03d})", f"Chapter {ch['n']} studio stage active",
            f"{desc}; parallax factor {factor}, loop {loop_len}, centre 60% kept still", "loop", "sine", "Yes",
            "Background layer transform", "Pauses on pause, modal, or offscreen", "Layer is static; no drift and no particle motion", "N/A", "N/A", "P3")
anm("ANM-AMB-017", "Studio dust motes", "Studio screen idle for more than 3 s", "Eight soft dust motes drift slowly in the lamp beam above the bench, never over the pins", "18 s", "sine", "Yes",
    "Particle layer (max 8)", "Pauses during weaving", "No motes", "N/A", "N/A", "P3")
anm("ANM-AMB-018", "Hanging thread sway", "Studio screen idle", "Two hanging threads at the frame edges sway 3 degrees", "6 s", "sine", "Yes",
    "Foreground transform", "Pauses on modal", "Static threads", "N/A", "N/A", "P3")

# ------------------------------------------------------------------ ANM-TUT
anm("ANM-TUT-001", "Tutorial hand tap", "Tutorial step asks for a tap", "Gloved hand (AST-UI-054-tap) taps the target with a ring pulse; loops until done", "900", "ease-out", "Yes",
    "Sprite sheet 4x1 of 128x128 cells, 4 frames (f01-f04), 110 ms per frame", "Ends when the step completes", "Static hand beside the target", "N/A", "N/A", "P2", "sheet",
    {"asset": "AST-UI-054", "frames": 4, "cols": 4, "rows": 1, "fw": 128, "fh": 128})
anm("ANM-TUT-002", "Tutorial hand drag", "Tutorial step asks for a drag", "Gloved hand (AST-UI-054-drag) drags along a dotted thread path from source to target", "1400", "ease-in-out", "Yes",
    "Sprite sheet 6x1 of 128x128 cells, 6 frames (f01-f06), 120 ms per frame plus path tween", "Ends when the drag starts", "Static hand at the target with a dotted arrow", "N/A", "N/A", "P2", "sheet",
    {"asset": "AST-UI-054", "frames": 6, "cols": 6, "rows": 1, "fw": 128, "fh": 128})
anm("ANM-TUT-003", "Tutorial spotlight ring", "Tutorial step highlights a control", "Spotlight ring (AST-UI-055) pulses around the target", "1200", "sine", "Yes",
    "UI ring", "Moves to next target", "Static ring", "N/A", "N/A", "P2")
anm("ANM-TUT-004", "Wrong-input nudge", "Player taps a non-target control during a tutorial step", "Ring gives a gentle 3 px wobble and the hint text stays; no penalty", "240", "ease-in-out", "No",
    "UI ring", "Re-triggers once", "No wobble", "SFX-UI-010", "N/A", "P3")
anm("ANM-TUT-005", "Skip / replay transition", "Tutorial skipped or replayed from Settings", "Quick paper fade in/out to the matching state", "200", "ease-out", "No",
    "UI overlay", "Snap to destination", "Instant swap", "SFX-UI-009", "N/A", "P3")

# ------------------------------------------------------------------ ANM-FX (VFX sheets, 1:1 with AST-VFX)
import spec_assets as SA  # noqa: E402
for i, v in enumerate(SA.VFX_ASSETS, start=1):
    aid, name, detail, purpose, fw, fh, cols, rows, frames, loop, used = v
    anm(f"ANM-FX-{i:03d}", f"{name} (AST-VFX-{i:03d})", purpose, detail,
        str(frames * 60), "ease-out", "Yes" if loop else "No",
        f"Sprite sheet {cols}x{rows} of {fw}x{fh} cells, {frames} frames (f01-f{frames:02d}), 60 ms per frame",
        "Skips to final frame on tap where attached to a card", "Replaced by a static outline pulse and text where it carries meaning",
        "N/A" if i not in (2, 5) else "SFX-GP-009", "N/A", "P2", "sheet",
        {"asset": f"AST-VFX-{i:03d}", "frames": frames, "cols": cols, "rows": rows, "fw": fw, "fh": fh})

# ------------------------------------------------------------------ ANM-END (sequences)
anm("ANM-END-001", "Present Outfit sequence", "Present Outfit pressed with three valid sockets", "Timeline: 0-600 ms Mira cheer (ANM-CHAR-003) + mannequin turns; 600-1400 ms outfit art reveals on the dress form (ANM-CHAR-010) with ribbon swirl (ANM-FX-009); 900-1800 ms confetti (ANM-FX-007); 1800-2600 ms customer joy reaction; 2600-3200 ms stamp and card hold, Present Outfit returns to panel",
    "3200", "ease-in-out", "No", "UI overlay + outfit art + FX sheets + portrait", "Tap/confirm advances to result after 600 ms", "Static outfit art + text card + stamp; no confetti or camera push", "SFX-GP-017;SFX-GP-018;SFX-GP-019", "HAP-006", "P0")
anm("ANM-END-002", "Colour Bloom sequence", "Outfit presented for a commission on a still-grey district", "Colour wave (ANM-FX-008) sweeps from the mannequin across the district backdrop; grey flannel ribbons fade; the district stays coloured on the map", "1600", "ease-out", "No",
    "Backdrop tint + FX sheet + map state", "Tap skips to coloured state", "Backdrop swaps to the coloured version with a banner", "SFX-GP-013", "HAP-004", "P0")
anm("ANM-END-003", "Chapter finale fashion show", "Story commission presented (CMS-01-06, CMS-02-06, CMS-03-06, CMS-04-06)", "Extended presentation: slow orbit of the outfit on the dress form, confetti, district colour flood, chapter banner unfurl, customer and supporting portraits react, 3-6 s total, with a 250 ms quiet dip before the fanfare",
    "4500", "ease-in-out", "No", "Outfit art + FX sheets + banner + portraits", "Tap skips to banner", "Static outfit card, chapter banner, text caption, stamp", "SFX-GP-018;SFX-GP-019;SFX-UI-009", "HAP-006;HAP-007", "P0")
anm("ANM-END-004", "Restoration reveal", "Sparks spent on a restoration", "Light sweeps across the restored room vignette (AST-BG-022..028), dust settles, the room lights up and the new materials slide onto the shelf", "2600", "ease-out", "No",
    "Room vignette + light sweep + shelf cards", "Tap skips to restored", "Vignette swaps to restored with a text card", "SFX-UI-015;SFX-UI-016", "HAP-004", "P1")
anm("ANM-END-005", "Ending colour flood", "Finale beat STB-056 after CMS-04-06", "The Last Collection wardrobe opens; all 24 outfits appear in a row on dress forms; a rainbow of aura threads floods the whole map view; fireflies rise (ANM-FX-011)",
    "6000", "ease-in-out", "No", "Full-screen illustrated sequence + FX sheets", "Tap advances to the epilogue beat", "Static illustrated tableau with text caption", "MUS-015", "HAP-007", "P0")
anm("ANM-END-006", "Free Weave discovery", "A new recipe is discovered in Free Weave", "Same as discovery burst but with a small free-weave ribbon (AST-UI-057) and no Sparks", "720", "ease-out back", "No",
    "FX sheets + item card", "Tap skips", "Static reveal + text", "SFX-GP-009", "HAP-003", "P2")


def get_anims():
    return ANIMS


def check_unique():
    ids = [a["id"] for a in ANIMS]
    assert len(ids) == len(set(ids)), "duplicate ANM ids"
    return len(ids)


if __name__ == "__main__":
    n = check_unique()
    sheets = [a for a in ANIMS if a["kind"] == "sheet"]
    print(f"ANM total {n}; sheets {len(sheets)}; procedural {n - len(sheets)}")
    from collections import Counter
    print(Counter(a["id"].split("-")[1] for a in ANIMS))
