"""Audio specification for Fashion Studio Merge (animation-audio.md + asset-engine.md audio rows)."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fsm_story as S  # noqa: E402

# (id, name, target, moment, desc, variants, length_ms, pitch_range, priority, group, sound_off, loop)
SFX: list[tuple] = []


def sfx(*row):
    SFX.append(row)


# ------------------------------------------------------------------ SFX-UI (20 bases, 28 outputs)
sfx("SFX-UI-001", "Primary button tap", "Primary buttons", "Button activation",
    "warm wooden-brass 'tok' with a tiny chime tail, happy and confident", 3, 140, "+/-3%", "P1", "UI", "Pressed state sprite travels 10 px plus the action itself", False)
sfx("SFX-UI-002", "Secondary button tap", "Secondary buttons / back", "Secondary activation",
    "soft felt tap with a small paper rustle, calm", 3, 120, "+/-3%", "P1", "UI", "Pressed state sprite travels 8 px", False)
sfx("SFX-UI-003", "Icon button tap", "Icon buttons", "Icon activation",
    "small brass click with a short felt stop, neat", 2, 90, "+/-3%", "P1", "UI", "Pressed state sprite travels 6 px", False)
sfx("SFX-UI-004", "Toggle on", "Toggle switches", "Toggle switched on",
    "soft latch click resolving up two notes (G5 to B5) on a muted celesta", 1, 140, "fixed", "P2", "UI", "Knob moves right and a check icon appears", False)
sfx("SFX-UI-005", "Toggle off", "Toggle switches", "Toggle switched off",
    "soft latch click resolving down two notes (B5 to G5) on a muted celesta", 1, 130, "fixed", "P2", "UI", "Knob moves left and a dash icon appears", False)
sfx("SFX-UI-006", "Tab switch", "Swatch Book / Gallery tabs", "Tab selected",
    "paper card flip with a light finger tap", 2, 160, "+/-4%", "P2", "UI", "Underline ribbon slides to the tab and paper brightens", False)
sfx("SFX-UI-007", "Popup open", "All popups", "Popup shown",
    "short paper slide with a soft rising chime (D5), welcoming", 1, 220, "fixed", "P2", "UI", "Popup plate rises 24 px", False)
sfx("SFX-UI-008", "Popup close", "All popups", "Popup dismissed",
    "short paper slide down with a soft low chime (A4)", 1, 180, "fixed", "P2", "UI", "Popup plate sinks and fades", False)
sfx("SFX-UI-009", "Screen whoosh", "Screen transitions", "Screen change",
    "soft cloth sweep with a breathy air tail, smooth", 1, 300, "fixed", "P2", "UI", "Cross-fade with paper wipe", False)
sfx("SFX-UI-010", "Locked tap", "Locked nodes and controls", "Locked element tapped",
    "muted wooden thud with a tiny latch rattle, gentle not scolding", 1, 160, "fixed", "P2", "UI", "Lock icon wiggles 3 px and an explanatory text toast", False)
sfx("SFX-UI-011", "Soft error knock", "Dialogs and blocked actions", "Action cannot proceed",
    "gentle wooden double knock (no buzzer, never harsh)", 1, 220, "fixed", "P2", "UI", "Gentle 4 px shake plus a cross-stitch icon and text", False)
sfx("SFX-UI-012", "Badge earned", "Result screen badges", "Clean Weave / Unaided badge",
    "felt stamp followed by a bright rising fourth on a music box", 1, 420, "fixed", "P2", "UI", "Badge stamp animation and badge icon", False)
sfx("SFX-UI-013", "Spark gain", "Spark chip and count-up", "Sparks awarded (tick per step)",
    "small bright brass tings on a pentatonic ladder (C6 D6 E6 G6 A6), coin-like but not gambling-like", 3, 180, "+/-2%", "P2", "UI", "Spark chip pulses and digits count up", False)
sfx("SFX-UI-014", "Spark spend", "Restoration and decor purchase", "Sparks spent",
    "warm brass coin dropped into a wooden tin with a felt settle", 1, 220, "fixed", "P2", "UI", "Spark count decreases with a chip pulse", False)
sfx("SFX-UI-015", "Reward stamp", "Result seal and restoration confirm", "Seal stamped",
    "soft wax-seal thump with a warm chime bloom (D5 + A5)", 1, 380, "fixed", "P2", "UI", "Stamp press animation", False)
sfx("SFX-UI-016", "Commission unlock", "Map nodes and rooms", "New commission or room unlocked",
    "short music-box arpeggio (D5 F#5 A5 D6) with a ribbon flutter", 1, 600, "fixed", "P2", "UI", "Node drop-and-swing animation and lit state", False)
sfx("SFX-UI-017", "Consent confirm", "Consent screen", "Consent choice saved",
    "soft single celesta chime (G5) with a paper tick", 1, 300, "fixed", "P2", "UI", "Chosen card shows a stitched check ribbon", False)
sfx("SFX-UI-018", "Slider tick", "Settings sliders", "Slider moved one step",
    "tiny clockwork tick on a felt block", 2, 60, "+/-4%", "P3", "UI", "Knob position and value text update", False)
sfx("SFX-UI-019", "Hover tick", "Desktop hover", "Pointer hovers an interactive element",
    "very soft high tick, barely there", 1, 40, "fixed", "P3", "UI", "Hover highlight state", False)
sfx("SFX-UI-020", "Toast pop", "Toast messages", "Toast appears",
    "soft paper pop with a tiny chime", 1, 110, "fixed", "P3", "UI", "Toast slides in", False)

# ------------------------------------------------------------------ SFX-GP (22 bases, 43 outputs)
sfx("SFX-GP-001", "Item pickup", "Item cards", "Card picked up from tray, pin, socket or Swatch Book",
    "fabric swish with a tiny brass lift, tactile and light", 3, 120, "+/-4%", "P1", "SFX", "Card lifts 10 px and shows a pale-gold rim", False)
sfx("SFX-GP-002", "Item drop on pin", "Loom pins and sockets", "Card dropped on a valid pin",
    "soft cloth pat with a felt thump and a small warm ping", 3, 140, "+/-4%", "P1", "SFX", "Card settles with squash and the pin ring lights in the item aura", False)
sfx("SFX-GP-003", "Item snap back", "Item cards", "Card dropped on an invalid spot",
    "soft cloth boing, playful and harmless", 2, 180, "+/-4%", "P2", "SFX", "Card arcs back to its slot", False)
sfx("SFX-GP-004", "Pin ring glow", "Loom pins", "Both pins filled and ready",
    "warm glass hum rising a whole tone (G4 to A4), inviting", 1, 200, "fixed", "P2", "SFX", "Pin ring glows in the item aura colour", False)
sfx("SFX-GP-005", "Weave start", "Loom Bench", "Weave pressed with two valid pins",
    "two thread strings plucked together (D4 + A4) with a quick tension rise", 1, 240, "fixed", "P1", "SFX", "Threads spin inward and the magic circle appears", False)
sfx("SFX-GP-006", "Weave charging loop", "Loom Bench", "Weave in progress (900 ms)",
    "soft spinning wheel hum with a rising shimmer, 900 ms loop that ends on the result", 1, 900, "fixed", "P1", "SFX", "Magic circle and spinning threads loop on the pedestal", True)
sfx("SFX-GP-007", "Discovery chime", "Result pedestal", "A new item is discovered (pentatonic steps 1-5)",
    "music-box note climbing a major pentatonic scale: v1 C5, v2 D5, v3 E5, v4 G5, v5 A5, each with a soft bloom", 5, 300, "stepwise", "P1", "SFX", "Discovery burst and item card reveal", False)
sfx("SFX-GP-008", "Chain chime", "Result pedestal", "Consecutive discoveries in one commission (steps 6-8)",
    "higher music-box notes continuing the pentatonic scale: v1 C6, v2 D6, v3 E6, with a brighter sparkle tail", 3, 300, "stepwise", "P1", "SFX", "Petal spiral (AST-VFX-003) and bigger halo", False)
sfx("SFX-GP-009", "Discovery bloom", "Result pedestal", "Discovery card lands (payoff pop)",
    "warm major chord bloom (C-E-G-B) with a sparkle shower, 280 ms quiet dip before it", 1, 700, "fixed", "P1", "SFX", "Discovery banner sweep and glow", False)
sfx("SFX-GP-010", "No-resonance puff", "Loom Bench", "Valid-kind pair with no recipe",
    "soft air puff with a muted descending thread pluck (E4 to D4), kind and never a buzzer", 3, 260, "+/-4%", "P2", "SFX", "Thread puff (AST-VFX-015) and caption 'No pattern yet'", False)
sfx("SFX-GP-011", "Fray spring", "Loom Bench", "Pair with three auras (fray)",
    "three quick tangled thread plucks springing apart (A4 D5 G5), playful", 2, 240, "+/-3%", "P2", "SFX", "Fray spark (AST-VFX-016) and caption 'two colours at most'", False)
sfx("SFX-GP-012", "Knot loop", "Loom Bench", "Same item on both pins",
    "soft knot cinch with a small two-note pluck (G4 B4)", 2, 200, "+/-3%", "P2", "SFX", "Knot loop (AST-VFX-017) and caption", False)
sfx("SFX-GP-013", "Grey rekindle shimmer", "Loom Bench and map district",
    "Grey item rekindled by a colour, or a district colour returns",
    "warm rising shimmer with glass harmonica and a soft choir-like pad swell (no words), hopeful", 2, 900, "fixed", "P1", "SFX", "Rekindle wave (AST-VFX-004) or district colour wash", False)
sfx("SFX-GP-014", "Mannequin socket clip", "Mannequin sockets", "Item clipped into a valid socket",
    "brass clip snap with a cloth settle and a short approving cello note (D3)", 3, 140, "+/-3%", "P1", "SFX", "Socket ring closes with a mint stitched check seam", False)
sfx("SFX-GP-015", "Mannequin invalid wobble", "Mannequin sockets", "Item dropped on a non-matching socket",
    "soft rubbery wobble, gentle, with a muted pluck", 1, 200, "fixed", "P2", "SFX", "Socket ring wobbles and shows a cross-stitch; caption explains the aura mismatch", False)
sfx("SFX-GP-016", "Heart pin chime", "Heart socket", "Keepsake placed in the heart socket",
    "small warm bell (A5) with a golden shimmer tail", 1, 500, "fixed", "P2", "SFX", "Heart glow (AST-VFX-012) and breathing outline", False)
sfx("SFX-GP-017", "Present Outfit press", "Hero button", "Present Outfit pressed",
    "big ribbon-button thump with a quick thread zip rising in pitch", 1, 320, "fixed", "P1", "SFX", "Button press travel plus presentation sequence", False)
sfx("SFX-GP-018", "Fashion-show fanfare", "Presentation", "Outfit reveal (payoff)",
    "warm brass-and-music-box fanfare in D major, four bars, rises to a full chord; 250 ms quiet dip before it", 1, 3600, "fixed", "P1", "SFX", "Outfit reveal animation, confetti and colour bloom", False)
sfx("SFX-GP-019", "Applause shimmer", "Presentation", "Outfit reveal tail",
    "soft cloth-and-bell shimmer like a gentle flutter of fans (no recorded crowd, no voices)", 1, 2200, "fixed", "P2", "SFX", "Sparkle particles and banner", False)
sfx("SFX-GP-020", "Clear bench sweep", "Clear Bench", "Bench cleared",
    "soft cloth sweep with two felt pats", 2, 220, "+/-4%", "P2", "SFX", "Cards slide back to the tray", False)
sfx("SFX-GP-021", "Card shuffle", "Tray", "Tray cards fan in or a card lands in the tray",
    "paper cards fanning with a soft tap", 2, 200, "+/-4%", "P2", "SFX", "Card motion visible", False)
sfx("SFX-GP-022", "Swatch page flip", "Swatch Book", "Page flipped or new entry added",
    "notebook page turn with a small ribbon flick", 2, 240, "+/-4%", "P2", "SFX", "Page flip animation", False)

# ------------------------------------------------------------------ SFX-CHAR (32 bases, 47 outputs)
CHAR_MOTIFS = [
    ("CH-01", "Mira motif", "soft wooden flute two-note hum (C5 to E5) with a breath tail", 2),
    ("CH-02", "Odette memory motif", "music-box three notes (F5 A5 C6) over a glass shimmer, warm and distant", 2),
    ("CH-03", "Tavi motif", "warm clarinet two notes (G4 to B4), a little proud", 2),
    ("CH-04", "Pip motif", "toy whistle chirp up and down (D5 F#5 A5), bouncy", 2),
    ("CH-05", "Elowen motif", "violin warm double-stop (D4 + A4) with a slight vibrato", 2),
    ("CH-06", "Isolde motif", "celesta falling three notes (E5 C5 A4), tender", 2),
    ("CH-07", "Voss motif", "low cello two notes (C3 to G3) with a quiet brass tap, guarded", 2),
    ("CH-08", "Pell motif", "muted posthorn two notes (F4 to A4), friendly", 1),
    ("CH-09", "Marigold motif", "piccolo bright trill (C6 to E6), cheerful", 1),
    ("CH-10", "Maren motif", "ship-bell ding with a soft reed A4, breezy", 1),
    ("CH-11", "Odo motif", "hand-bell with a soft bassoon G4, theatrical", 1),
    ("CH-12", "Colette motif", "harp glissando upward (E5 G5 B5), light", 1),
    ("CH-13", "Vespera motif", "glass-voice hum (A4 to C5, no words) with a cloak swish", 1),
    ("CH-14", "Quill motif", "tuba oom-pah two notes (F3 to C4), pompous but jolly", 1),
    ("CH-15", "Lind motif", "quill scratch with a celesta tick (E5), careful", 1),
    ("CH-16", "Alder motif", "recorder three notes (G5 B5 D6), encouraging", 1),
    ("CH-17", "Tomas motif", "wooden marimba two notes (D4 to F4), steady", 1),
    ("CH-18", "Brin motif", "lantern-glass ting (B5) with a soft flame whoosh", 1),
    ("CH-19", "Henley motif", "typewriter-ish tick with a celesta C6, shy", 1),
    ("CH-20", "Nerissa motif", "glass harmonica swell (E5), soft and round", 1),
    ("CH-21", "Petrarch motif", "chalk tap with a music-box A5, bright", 1),
    ("CH-22", "Brine motif", "soft low reed (Bb3) with a tiny gullsong harmonic, proud", 1),
    ("CH-23", "Juna motif", "copper coil hum with a small soft spark (E4), brisk", 1),
    ("CH-24", "Tock motif", "music-box wind-up with a plink (G5), tinkering", 1),
]
CAST_IDS = [c[0] for c in S.CAST]
for i, (cid, name, desc, variants) in enumerate(CHAR_MOTIFS, start=1):
    sfx(f"SFX-CHAR-{i:03d}", name, f"{S.CAST[i - 1][1]} ({cid})", "Portrait appears; thank-you on result (v2 for main cast)",
        f"signature motif: {desc}", variants, 700, "+/-1% (fixed pitch)", "P2", "Characters", "Portrait appear animation plus nameplate", False)
sfx("SFX-CHAR-025", "Mira idle hum", "Mira (CH-01)", "Studio idle",
    "soft breathy flute hum two notes (E5 to G5), content", 2, 900, "+/-2%", "P3", "Characters", "Mira idle sprite loop", False)
sfx("SFX-CHAR-026", "Mira weave effort", "Mira (CH-01)", "Weave gesture",
    "breathy flute slide up (G5 to A5) with a thread zip", 2, 600, "+/-2%", "P2", "Characters", "Mira weave gesture sheet", False)
sfx("SFX-CHAR-027", "Mira present cheer", "Mira (CH-01)", "Present Outfit",
    "flute skip up (D5 F#5 A5 D6) with a tiny laugh-like flutter (no voice)", 2, 700, "+/-2%", "P2", "Characters", "Mira present cheer sheet", False)
sfx("SFX-CHAR-028", "Mira thinking tap", "Mira (CH-01)", "Thinking / Pattern Notes",
    "pencil tap tap with a soft low flute note (D5)", 2, 500, "+/-2%", "P3", "Characters", "Mira thinking tap sheet", False)
sfx("SFX-CHAR-029", "Portrait appear", "All portraits", "Portrait slides in",
    "paper tab flip with a soft chime (G5)", 2, 220, "+/-3%", "P2", "Characters", "Portrait slide-in", False)
sfx("SFX-CHAR-030", "Portrait happy", "All portraits", "Customer joy reaction",
    "bright chime with a sparkle sprinkle (A5 to D6)", 2, 420, "+/-2%", "P2", "Characters", "Portrait joy expression and sparkles", False)
sfx("SFX-CHAR-031", "Portrait touched", "All portraits", "Emotional beat close",
    "warm cello swell (F3 to A3) with a single bell note (C5)", 2, 700, "+/-1%", "P2", "Characters", "Portrait touched expression and warm glow", False)
sfx("SFX-CHAR-032", "Greeting / goodbye", "All portraits", "Brief open or exit",
    "two-note welcome on celesta (G5 to E5) with a paper rustle", 2, 320, "+/-3%", "P3", "Characters", "Portrait appear or exit", False)

# ------------------------------------------------------------------ SFX-AMB (6 bases, 6 loops)
sfx("SFX-AMB-001", "Attic rain on skylight loop", "Chapter 1 ambience", "Studio scene Ch1",
    "gentle rain pattering on a glass skylight with occasional soft drips, cosy", 1, 32000, "fixed", "P3", "Ambience", "Rain streaks on the skylight layer", True)
sfx("SFX-AMB-002", "Studio room tone loop", "Studio ambience", "Studio scene idle",
    "warm quiet room tone with a clock tick and a faint thread spool creak", 1, 24000, "fixed", "P3", "Ambience", "Dust motes and lamp glow", True)
sfx("SFX-AMB-003", "Boutique Row evening loop", "Chapter 2 ambience", "Studio scene Ch2",
    "distant evening street murmur (no voices, soft bells and a far music-box phrase), lively but calm", 1, 28000, "fixed", "P3", "Ambience", "Lamp glow and bunting sway", True)
sfx("SFX-AMB-004", "Evenhem Plaza wind loop", "Chapter 3 ambience", "Studio scene Ch3",
    "low wind over grey stone with a distant steady loom hum, restrained and sad but not scary", 1, 30000, "fixed", "P3", "Ambience", "Grey ribbon drift", True)
sfx("SFX-AMB-005", "Palace attic night loop", "Chapter 4 ambience", "Studio scene Ch4",
    "night breeze through a skylight with faint far chimes and firefly sparkles", 1, 32000, "fixed", "P3", "Ambience", "Firefly glow and mobile sway", True)
sfx("SFX-AMB-006", "Sewing machine hum loop", "Story vignettes", "Memory Page with a sewing scene",
    "old treadle sewing machine purr, warm and rhythmic", 1, 8000, "fixed", "P3", "Ambience", "Thread-line animation in the vignette", True)


# ------------------------------------------------------------------ MUS (16 cues, 20 outputs)
# (id, name, when, mood, bpm, key, length_s, loop, fade_in_ms, fade_out_ms, stems[list of (suffix, label)])
MUS = [
    ("MUS-001", "Threads of Memory (Main Theme)", "Main menu", "hopeful, nostalgic, gentle wonder", 92, "D major", 96, "0:08-1:36", 800, 600,
     [("full", "full mix")]),
    ("MUS-002", "Studio Morning - base", "Studio gameplay base layer (Ch1, Ch2, Free Weave)", "calm, focused, warm", 84, "G major", 64, "0:00-1:04", 700, 500,
     [("base", "nylon guitar arpeggio, felt piano pad, soft brushed shaker")]),
    ("MUS-003", "Studio Weave - flow layer", "Studio gameplay: enters while weaving and during discovery chains, exits after 6 s of calm", "curious, alert, flowing", 84, "G major", 32, "0:00-0:32", 400, 500,
     [("flow", "pizzicato strings, soft hand-percussion, celesta answers")]),
    ("MUS-004", "Studio Bloom - discovery layer", "Studio gameplay: enters for 12 s after each discovery", "delighted, bright", 84, "G major", 24, "0:00-0:24", 200, 900,
     [("bloom", "music-box counter melody and warm string swell")]),
    ("MUS-005", "Veloria Map", "Studio Map", "storybook journey, gentle momentum", 90, "C major", 72, "0:00-1:12", 700, 500,
     [("full", "full mix")]),
    ("MUS-006", "Chapter 1 - Grandma's Attic", "Memory Page beats in Chapter 1", "tender memory, music-box intimacy", 76, "D major", 80, "0:00-1:20", 600, 600,
     [("base", "felt piano and warm strings"), ("musicbox", "music-box melody layer")]),
    ("MUS-007", "Chapter 2 - Boutique Row Waltz", "Studio base layer and Memory Pages in Chapter 2", "lively, elegant, 3/4 lilt", 102, "A major", 72, "0:00-1:12", 600, 500,
     [("full", "full mix")]),
    ("MUS-008", "Chapter 3 - Evenhem Elegy", "Studio base layer in Chapter 3", "grey, restrained, a spark of warmth underneath", 70, "D minor", 72, "0:00-1:12", 800, 600,
     [("full", "full mix")]),
    ("MUS-009", "Chapter 4 - The Last Collection", "Studio base layer in Chapter 4", "luminous, hushed, full of memory", 82, "F major", 80, "0:00-1:20", 700, 600,
     [("full", "full mix")]),
    ("MUS-010", "Memory Page", "Story beats on the Memory Page screen", "intimate, timeless", 66, "G major", 60, "0:00-1:00", 500, 500,
     [("full", "solo music box and soft pad")]),
    ("MUS-011", "Runway", "Standard presentation (outfit reveal)", "bright, celebratory, striding", 110, "D major", 24, "0:00-0:24", 150, 400,
     [("full", "full mix")]),
    ("MUS-012", "Runway Finale", "Story commission presentation", "triumphant, heart-full", 118, "D major", 40, "one-shot 0:00-0:40", 150, 800,
     [("base", "orchestral bed with music box lead"), ("fanfare", "brass fanfare over the reveal")]),
    ("MUS-013", "Discovery Sting", "Commission complete title card and big discoveries", "bright reward", 0, "D major", 4, "one-shot", 0, 300,
     [("full", "music-box run with warm chord")]),
    ("MUS-014", "Chapter Milestone Sting", "Chapter complete banner", "proud, warm, resolved", 0, "D major", 6, "one-shot", 0, 500,
     [("full", "brass and music-box cadence")]),
    ("MUS-015", "Every Thread a Story (Ending Theme)", "Ending and epilogue", "hopeful, full, a happy goodbye", 88, "D major", 110, "tail loops 0:36-1:50", 800, 1200,
     [("base", "full ensemble"), ("threads", "music-box and bell counter melody layer")]),
    ("MUS-016", "Restored Studio (Post-game)", "Post-game studio, Free Weave, map after the finale", "contented, golden-hour calm", 88, "G major", 72, "0:00-1:12", 700, 600,
     [("full", "full mix")]),
]

# ------------------------------------------------------------------ HAP (7 patterns)
HAP = [
    ("HAP-001", "Tap tick", "Button press, item pickup, spark gain", "single light tap", "Light", "Mobile + gamepad rumble", "Settings toggle 'Haptics' (default on)"),
    ("HAP-002", "Place / clip", "Pin drop, mannequin clip, node unlock", "two light taps 40 ms apart", "Light", "Mobile + gamepad rumble", "Settings toggle 'Haptics' (default on)"),
    ("HAP-003", "Discovery pop", "Discovery burst", "medium 20 ms pulse", "Medium", "Mobile + gamepad rumble", "Settings toggle 'Haptics' (default on)"),
    ("HAP-004", "Colour wave", "Grey rekindle, colour bloom, restoration reveal", "medium 25 ms pulse that rises slightly", "Medium", "Mobile + gamepad rumble", "Settings toggle 'Haptics' (default on)"),
    ("HAP-005", "Badge / stamp", "Badge award, ribbon stamp", "medium 20 ms pulse then a light tick", "Medium", "Mobile + gamepad rumble", "Settings toggle 'Haptics' (default on)"),
    ("HAP-006", "Present payoff", "Present Outfit success (light - medium - light, 40 ms)", "light, medium, light pattern", "Medium", "Mobile + gamepad rumble", "Settings toggle 'Haptics' (default on)"),
    ("HAP-007", "Chapter milestone", "Chapter finale and ending milestone", "double medium pulse 120 ms apart", "Medium", "Mobile + gamepad rumble", "Settings toggle 'Haptics' (default on)"),
]


def get_sfx():
    out = []
    for (sid, name, target, moment, desc, variants, length, pitch, priority, group, sound_off, loop) in SFX:
        out.append({"id": sid, "name": name, "target": target, "moment": moment, "desc": desc, "variants": variants,
                    "length_ms": length, "pitch": pitch, "priority": priority, "group": group,
                    "sound_off": sound_off, "loop": loop})
    return out


def get_music():
    out = []
    for (mid, name, when, mood, bpm, key, length, loop, fin, fout, stems) in MUS:
        out.append({"id": mid, "name": name, "when": when, "mood": mood, "bpm": bpm, "key": key, "length_s": length,
                    "loop": loop, "fade_in": fin, "fade_out": fout, "stems": stems})
    return out


def get_haptics():
    return [{"id": h[0], "name": h[1], "event": h[2], "pattern": h[3], "strength": h[4], "support": h[5], "off": h[6]} for h in HAP]


if __name__ == "__main__":
    sfx_list = get_sfx()
    mus = get_music()
    hap = get_haptics()
    print(f"SFX bases {len(sfx_list)} variants {sum(s['variants'] for s in sfx_list)}; MUS {len(mus)} stems {sum(len(m['stems']) for m in mus)}; HAP {len(hap)}")
    ids = [s["id"] for s in sfx_list]
    assert len(ids) == len(set(ids))
