"""Single source of truth for Fashion Studio Merge — The Threads of Memory.

Every design table used by the builders in tools/ lives here: auras, chapters,
the item catalog (143 items), the 69 weave recipes, the 24 commissions, the 7
studio restorations and the 12 décor items. tools/verify_game_data.py proves
the catalog and every commission against the Weave Law; tools/build_data.py
writes the machine-readable JSON under .docs/gameplan/data/.
"""
from __future__ import annotations

DATE = "2026-12-30"
TITLE = "Fashion Studio Merge — The Threads of Memory"
SLUG = "fashion-studio-merge"
ORG = "WaterWheelSite"
REPO_URL = "https://github.com/WaterWheelSite/fashion-studio-merge"

# ---------------------------------------------------------------- auras
# Seven auras. hex = base chip colour, glow = reward glow, ink = text on chip.
AURA_ORDER = ["SKY", "EMBER", "BLOOM", "TIDE", "MELODY", "CROWN", "SPARK"]
AURAS = {
    "SKY": {
        "name": "Sky", "hex": "#3D8FD1", "glow": "#8FCBF5", "ink": "#1D1A06",
        "icon": "a swallow-wing cloud", "pattern": "diagonal feather strokes",
        "meaning": "flight, openness and freedom",
        "adj": "sky-blue",
    },
    "EMBER": {
        "name": "Ember", "hex": "#B5461A", "glow": "#FFA970", "ink": "#FFFFFF",
        "icon": "a small hearth flame", "pattern": "zigzag embers",
        "meaning": "warmth, home and courage",
        "adj": "ember-orange",
    },
    "BLOOM": {
        "name": "Bloom", "hex": "#C24A82", "glow": "#F7A8CB", "ink": "#FFFFFF",
        "icon": "a five-petal blossom", "pattern": "polka petals",
        "meaning": "youth, garden and play",
        "adj": "blossom-pink",
    },
    "TIDE": {
        "name": "Tide", "hex": "#177D79", "glow": "#7FD8D2", "ink": "#FFFFFF",
        "icon": "a curling wave", "pattern": "horizontal wave bands",
        "meaning": "journey, sea and calm",
        "adj": "sea-teal",
    },
    "MELODY": {
        "name": "Melody", "hex": "#5E4DB8", "glow": "#B3A8F2", "ink": "#FFFFFF",
        "icon": "a beamed eighth note", "pattern": "curved stave lines",
        "meaning": "music, rhythm and the memory of sound",
        "adj": "indigo-violet",
    },
    "CROWN": {
        "name": "Crown", "hex": "#96660F", "glow": "#F0C96A", "ink": "#FFFFFF",
        "icon": "a three-point crown", "pattern": "diamond lattice",
        "meaning": "heritage, ceremony and promise",
        "adj": "antique-gold",
    },
    "SPARK": {
        "name": "Spark", "hex": "#F2C230", "glow": "#FFF0A8", "ink": "#2A2208",
        "icon": "a gear with a four-point star", "pattern": "small gear dots",
        "meaning": "invention, curiosity and energy",
        "adj": "sun-bright",
    },
}
GREY = {
    "hex": "#8A9099", "glow": "#D5D9DE", "ink": "#1D1A06",
    "icon": "a plain blank swatch", "pattern": "flat weave lines",
    "meaning": "no aura yet - a blank waiting for a memory",
}


def aura_names(codes):
    if not codes:
        return "Grey (no aura)"
    return " + ".join(AURAS[c]["name"] for c in codes)


# ---------------------------------------------------------------- chapters
CHAPTERS = [
    {"id": "CH-01", "n": 1, "title": "Grandma's Studio", "district": "Threadneedle Lane",
     "subtitle": "A dusty attic, a letter, and a thimble that still remembers.",
     "auras": ["SKY", "EMBER", "BLOOM", "TIDE"], "first": 1, "last": 6,
     "mood": "rain-washed morning attic; warm lamp against cool blue glass; dust motes and thread spools"},
    {"id": "CH-02", "n": 2, "title": "A City of Styles", "district": "Boutique Row",
     "subtitle": "Three old boutiques, six new voices, one parade.",
     "auras": ["MELODY", "CROWN"], "first": 7, "last": 12,
     "mood": "sunset shopping street with gas lamps, velvet awnings and music drifting from open doors"},
    {"id": "CH-03", "n": 3, "title": "The Grey Season", "district": "Evenhem Plaza",
     "subtitle": "The city is fading - and the Grey Loom is humming.",
     "auras": ["SPARK"], "first": 13, "last": 18,
     "mood": "wide grey-stone plaza, standard-issue crates, tall Evenhem tower, one warm lit window overhead"},
    {"id": "CH-04", "n": 4, "title": "The Last Collection", "district": "Palace Hill & the Attic",
     "subtitle": "Grandma's final wardrobe - and the dress that started everything.",
     "auras": ["SKY", "EMBER", "BLOOM", "TIDE", "MELODY", "CROWN", "SPARK"], "first": 19, "last": 24,
     "mood": "moonlit attic over palace gardens; a long rack of glowing memory garments; colour returning below"},
]

# ---------------------------------------------------------------- restorations
# gate = commission number after which the room opens (room becomes available).
RESTORATIONS = [
    {"id": "RST-01", "name": "The Cutting Room", "gate": 2, "cost": 30,
     "unlocks": ["Feather Trim", "Leather Cord"],
     "effect": "Clears the cutting table, hung patterns and shears; unlocks Feather Trim and Leather Cord.",
     "room": "cutting room", "detail": "a long oak cutting table with pinned paper patterns, brass shears and chalk"},
    {"id": "RST-02", "name": "The Button Tin", "gate": 3, "cost": 40,
     "unlocks": ["Petal Button", "Pearl Button"],
     "effect": "Sorts Grandma's button tins onto the wall shelf; unlocks Petal Button and Pearl Button.",
     "room": "button corner", "detail": "a wall of glass button jars sorted by colour, one tin of carved petal buttons"},
    {"id": "RST-03", "name": "The Music Room", "gate": 6, "cost": 60,
     "unlocks": ["Opera Satin", "Bow Tie"],
     "effect": "Opens the little conservatory door; unlocks Opera Satin and Bow Tie (Melody).",
     "room": "music room", "detail": "a small bay with a sewing machine cabinet, sheet-music stand and opera-playbill wall"},
    {"id": "RST-04", "name": "The Velvet Salon", "gate": 8, "cost": 80,
     "unlocks": ["Midnight Velvet", "Gold Thread"],
     "effect": "Unrolls the bolts of midnight velvet; unlocks Midnight Velvet and Gold Thread (Crown).",
     "room": "velvet salon", "detail": "a fitting room with a curved settee, tall mirror and deep violet velvet drapes"},
    {"id": "RST-05", "name": "The Bell Loft", "gate": 9, "cost": 80,
     "unlocks": ["Bell Button", "Crest Button"],
     "effect": "Hangs the old boutique signs and glass bells; unlocks Bell Button and Crest Button.",
     "room": "bell loft", "detail": "a rafter loft with hanging brass shop-bells, wooden signboards and a skylight"},
    {"id": "RST-06", "name": "The Button Archive", "gate": 12, "cost": 120,
     "unlocks": ["Tinker's Twill", "Copper Wire", "Gear Button", "Standard-Issue Flannel", "Standard-Issue Grey Thread"],
     "effect": "Opens the hardware drawers and the grey trunk left by Evenhem; unlocks Spark materials and the first grey cloth and thread.",
     "room": "button archive", "detail": "tall card-catalogue drawers of buttons and gears, a tin trunk stamped with the Evenhem mark"},
    {"id": "RST-07", "name": "Grandma's Attic", "gate": 18, "cost": 200,
     "unlocks": ["Firefly Tulle", "Heirloom Lace", "Star Sequins"],
     "effect": "Unlocks the attic door to the Last Collection; unlocks Firefly Tulle, Heirloom Lace and Star Sequins.",
     "room": "attic", "detail": "a moonlit attic with a cedar wardrobe of glowing garments, a skylight and hanging firefly lanterns"},
]

# ---------------------------------------------------------------- décor (post-restoration sink)
DECOR = [
    ("DCR-01", "Lace Window Curtains", 40), ("DCR-02", "Brass Reading Lamp", 40),
    ("DCR-03", "Potted Fern", 50), ("DCR-04", "Woven Pattern Rug", 60),
    ("DCR-05", "Cat Cushion", 60), ("DCR-06", "Button-Jar Shelf", 60),
    ("DCR-07", "Stained-Glass Window", 80), ("DCR-08", "Little Music Box", 80),
    ("DCR-09", "Patchwork Wall Quilt", 90), ("DCR-10", "Firefly Lanterns", 100),
    ("DCR-11", "Gilded Dress Form", 120), ("DCR-12", "Family Portrait Frame", 120),
]

# ---------------------------------------------------------------- economy parameters
ECONOMY = {
    "currency": ("CUR-01", "Sparks", "Inspiration Sparks"),
    "start_balance": 0,
    "cap": 9999,
    "commission_base": {1: 30, 2: 40, 3: 50, 4: 60},   # by chapter number
    "discovery_bonus": 4,      # per first-time discovery (blend / garment / accessory / outfit)
    "clean_weave_bonus": 10,   # zero no-resonance / fray / knot / invalid attempts in the commission
    "unaided_bonus": 10,       # no Pattern Notes used in the commission
    "first_clear_only": True,
}

# ---------------------------------------------------------------- base materials
# (name, kind, aura tuple, unlock)  unlock = "START" or "RST-0x"
BASE_MATERIALS = [
    ("Homespun Linen", "CLOTH", ("SKY",), "START"),
    ("Lambswool", "CLOTH", ("EMBER",), "START"),
    ("Mulberry Silk", "CLOTH", ("BLOOM",), "START"),
    ("Sailcloth", "CLOTH", ("TIDE",), "START"),
    ("Opera Satin", "CLOTH", ("MELODY",), "RST-03"),
    ("Midnight Velvet", "CLOTH", ("CROWN",), "RST-04"),
    ("Tinker's Twill", "CLOTH", ("SPARK",), "RST-06"),
    ("Standard-Issue Flannel", "CLOTH", (), "RST-06"),
    ("Firefly Tulle", "CLOTH", ("BLOOM",), "RST-07"),
    ("Ribbon", "TRIM", ("SKY",), "START"),
    ("Brass Button", "TRIM", ("EMBER",), "START"),
    ("Lace Trim", "TRIM", ("BLOOM",), "START"),
    ("Sail Thread", "TRIM", ("TIDE",), "START"),
    ("Feather Trim", "TRIM", ("SKY",), "RST-01"),
    ("Leather Cord", "TRIM", ("EMBER",), "RST-01"),
    ("Petal Button", "TRIM", ("BLOOM",), "RST-02"),
    ("Pearl Button", "TRIM", ("TIDE",), "RST-02"),
    ("Bow Tie", "TRIM", ("MELODY",), "RST-03"),
    ("Gold Thread", "TRIM", ("CROWN",), "RST-04"),
    ("Bell Button", "TRIM", ("MELODY",), "RST-05"),
    ("Crest Button", "TRIM", ("CROWN",), "RST-05"),
    ("Copper Wire", "TRIM", ("SPARK",), "RST-06"),
    ("Gear Button", "TRIM", ("SPARK",), "RST-06"),
    ("Standard-Issue Grey Thread", "TRIM", (), "RST-06"),
    ("Heirloom Lace", "TRIM", ("CROWN",), "RST-07"),
    ("Star Sequins", "TRIM", ("SPARK",), "RST-07"),
]

BASE_DETAIL = {
    "Homespun Linen": "a folded bolt of pale sky-blue linen, airy weave, soft creases",
    "Lambswool": "a rolled bolt of warm ember-orange lambswool with a fuzzy curl at the edge",
    "Mulberry Silk": "a draped square of blossom-pink mulberry silk with a glossy sheen",
    "Sailcloth": "a folded rectangle of teal sailcloth with visible canvas weave and a stitched hem",
    "Opera Satin": "a folded bolt of indigo-violet satin with a liquid shine and a curled corner",
    "Midnight Velvet": "a rolled bolt of deep antique-gold-trimmed midnight velvet with a soft nap",
    "Tinker's Twill": "a folded bolt of golden twill stamped with tiny gear dots and neat stitches",
    "Standard-Issue Flannel": "a folded square of plain grey flannel with a blank paper tag, no ornament",
    "Firefly Tulle": "a puff of blossom-pink tulle speckled with tiny glowing dots like fireflies",
    "Ribbon": "a loose sky-blue satin ribbon tied in a gentle curl",
    "Brass Button": "a round ember-orange brass button with a warm rim and four thread holes",
    "Lace Trim": "a short scalloped strip of blossom-pink lace with a tiny flower motif in each scallop",
    "Sail Thread": "a spool of teal sail thread with a loose end curling out",
    "Feather Trim": "a short sky-blue feather trim with three soft overlapping feathers",
    "Leather Cord": "a coiled ember-orange leather cord with a brass tip",
    "Petal Button": "a blossom-pink button carved like a five-petal flower",
    "Pearl Button": "a teal-tinted pearl button with a soft rainbow sheen",
    "Bow Tie": "an indigo-violet opera bow tie, neatly folded with a centre knot",
    "Gold Thread": "a spool of antique-gold thread with a glinting loose end",
    "Bell Button": "a small indigo-violet button shaped like a tiny bell with a clapper",
    "Crest Button": "an antique-gold button embossed with a three-point crest",
    "Copper Wire": "a neat coil of bright golden copper wire with a striped spark pattern",
    "Gear Button": "a sun-yellow button shaped like a small cog with a star centre",
    "Standard-Issue Grey Thread": "a spool of plain grey thread with a blank paper label, no sheen",
    "Heirloom Lace": "a strip of antique-gold heirloom lace with diamond lattice and a scalloped edge",
    "Star Sequins": "a small tin of sun-yellow star-shaped sequins spilling a few sparkles",
}

# ---------------------------------------------------------------- commissions
# Each commission: id, title, customer, type, tier, brief, socket clues,
# memorised margin note. Recipes are defined in RECIPES below.
COMMISSIONS = [
    dict(id="CMS-01-01", n=1, chapter="CH-01", title="The Apprentice's Apron", customer="CAST-01",
         ctype="tutorial", tier="TUTORIAL",
         brief="Grandma's letter: \u201cWear something of your own at the studio door. Something that blooms, and something warm.\u201d",
         clue_garment="\u201cMake it bloom when I open the studio door.\u201d", clue_accessory="\u201cAnd keep my thimble close, warm as her hand.\u201d",
         clue_keepsake="Pin Grandma's sewing thimble in the heart socket.",
         note="Tailor a garment from one cloth and one trim. Fold a cloth with a keepsake to make an accessory."),
    dict(id="CMS-01-02", n=2, chapter="CH-01", title="The Postman's Raincloak", customer="CAST-08",
         ctype="standard", tier="EASY",
         brief="Mr. Pell walked the harbour mail route for forty years. He wants a coat that keeps the sea-storm out and the letters warm.",
         clue_garment="\u201cSalt outside, warm letters inside - storm and ember together.\u201d", clue_accessory="\u201cSomething to carry the last post - a pouch of the tide.\u201d",
         clue_keepsake="Pin his first-day harbour stamp in the heart socket.",
         note="Blend two cloths to make a new cloth that remembers both."),
    dict(id="CMS-01-03", n=3, chapter="CH-01", title="The Retired Pilot", customer="CAST-03",
         ctype="standard", tier="EASY",
         brief="Captain Tavi misses the sky. He wants an outfit that remembers open air and the warm hum of an engine.",
         clue_garment="\u201cSky and ember - the cold blue above and the warm engine behind me.\u201d", clue_accessory="\u201cAnd something that flutters like my scarf in the wind - sky alone.\u201d",
         clue_keepsake="Pin his first-solo wing pin in the heart socket.",
         note="Grandma's note: 'The linen that hung on the rooftop line and the wool warm as a stove make a cloth that remembers both.'"),
    dict(id="CMS-01-04", n=4, chapter="CH-01", title="The Flower-Seller's Festival Dress", customer="CAST-09",
         ctype="standard", tier="EASY",
         brief="Miss Marigold wants a dress for the first market day since the grey rain: 'like the first garden after winter'.",
         clue_garment="\u201cMorning dew on a garden - bloom and tide together.\u201d", clue_accessory="\u201cAnd a little flower for my lapel - bloom alone.\u201d",
         clue_keepsake="Pin her pressed marigold in the heart socket.",
         note="Two trims that share a colour make an accessory."),
    dict(id="CMS-01-05", n=5, chapter="CH-01", title="The Ferrywoman's Greatcoat", customer="CAST-10",
         ctype="standard", tier="EASY",
         brief="Captain Maren runs the Veloria ferry. She wants a coat for the first colour cruise: 'sky on open water'.",
         clue_garment="\u201cSky on open water - sky and tide together.\u201d", clue_accessory="\u201cA knot of harbour pearls and a gull's feather - sky and tide.\u201d",
         clue_keepsake="Pin her ferry-bell token in the heart socket.",
         note="A trim only has to fit inside the colour pair - one of its colours can repeat."),
    dict(id="CMS-01-06", n=6, chapter="CH-01", title="The Lantern-Maker's Festival Cape", customer="CAST-11",
         ctype="story", tier="EASY",
         brief="Master Odo is lighting the Colour Lanterns for the first time in years. He wants a cape of 'a warm hearth with a garden beside it'.",
         clue_garment="\u201cA warm hearth with a garden beside it - ember and bloom.\u201d", clue_accessory="\u201cAnd a spark that wants to rise into the night - ember and sky.\u201d",
         clue_keepsake="Pin his first lantern wick in the heart socket.",
         note="The first festival of the season. Tonight Threadneedle Lane gets its colours back."),
    dict(id="CMS-02-01", n=7, chapter="CH-02", title="The Lonely Musician", customer="CAST-05",
         ctype="standard", tier="MEDIUM",
         brief="Maestro Elowen hasn't played since his teacher passed. He wants to remember her: 'warm wood and singing strings'.",
         clue_garment="\u201cWarm wood and singing strings - ember and melody.\u201d", clue_accessory="\u201cA sash that hums with her old tune - melody alone.\u201d",
         clue_keepsake="Pin her violin string in the heart socket.",
         note="Melody answers to satin and to bows. The Music Room is open."),
    dict(id="CMS-02-02", n=8, chapter="CH-02", title="The Ballet Dancer's Tutu", customer="CAST-12",
         ctype="standard", tier="MEDIUM",
         brief="Colette forgot how to dance when her costume was swapped for a grey smock. She wants 'a garden that dances'.",
         clue_garment="\u201cA garden that dances - melody and bloom.\u201d", clue_accessory="\u201cA bow of petals for the sash - melody and bloom.\u201d",
         clue_keepsake="Pin her first-recital ribbon in the heart socket.",
         note="Satin carries melody; silk carries bloom; blend them for a cloth that does both."),
    dict(id="CMS-02-03", n=9, chapter="CH-02", title="The Opera Singer's Stage Gown", customer="CAST-13",
         ctype="standard", tier="MEDIUM",
         brief="Signora Vespera will reopen the Velvet Opera. She wants a gown for 'a voice that fills a gilded hall'.",
         clue_garment="\u201cA voice in a gilded hall - melody and crown.\u201d", clue_accessory="\u201cA gilded bow at the neckline - melody and crown.\u201d",
         clue_keepsake="Pin her opening-night playbill in the heart socket.",
         note="Crown answers to midnight velvet and gold thread. The Velvet Salon is open."),
    dict(id="CMS-02-04", n=10, chapter="CH-02", title="The Mayor's Ceremonial Coat", customer="CAST-14",
         ctype="standard", tier="MEDIUM",
         brief="Mayor Quill will reopen the boutiques. He wants a coat of 'warmth for every citizen, dignity for the office'.",
         clue_garment="\u201cWarmth and dignity - ember and crown.\u201d", clue_accessory="\u201cA chain of office - crown alone.\u201d",
         clue_keepsake="Pin the civic seal of Veloria in the heart socket.",
         note="A chain of office is just two crown trims joined on the bench."),
    dict(id="CMS-02-05", n=11, chapter="CH-02", title="The Palace Archivist's Heritage Coat", customer="CAST-15",
         ctype="standard", tier="MEDIUM",
         brief="Archivist Lind keeps Veloria's wardrobe records. She wants a coat of 'the open sky over the palace, and its long memory'.",
         clue_garment="\u201cOpen sky over the palace - sky and crown.\u201d", clue_accessory="\u201cA royal feather pin - sky and crown.\u201d",
         clue_keepsake="Pin the palace archive key in the heart socket.",
         note="Feather trims carry the sky; crest buttons carry the crown."),
    dict(id="CMS-02-06", n=12, chapter="CH-02", title="The Children's Choir Parade Cape", customer="CAST-16",
         ctype="story", tier="MEDIUM",
         brief="Miss Alder's Lantern School Choir leads the Boutique Row parade. They need a cape that 'flies like a kite and sings like a bell'.",
         clue_garment="\u201cA kite that sings over the parade - sky and melody.\u201d", clue_accessory="\u201cA little bell on a swallow's feather - sky and melody.\u201d",
         clue_keepsake="Pin the choir's first bell in the heart socket.",
         note="The parade passes Boutique Row tonight. Watch the grey vans at the end of the street."),
    dict(id="CMS-03-01", n=13, chapter="CH-03", title="The Little Inventor's Flight Suit", customer="CAST-04",
         ctype="standard", tier="HARD",
         brief="Pip has drawn a flying machine on the back of a paper bag. He needs a suit that can 'really, truly fly - sky and gears!'",
         clue_garment="\u201cA flying machine that really flies - sky and spark.\u201d", clue_accessory="\u201cGoggles that show how things work - spark alone.\u201d",
         clue_keepsake="Pin his toy wind-up propeller in the heart socket.",
         note="Spark answers to tinker's twill, copper wire and gear buttons. The Button Archive is open."),
    dict(id="CMS-03-02", n=14, chapter="CH-03", title="The Loom Operator's Rekindled Apron", customer="CAST-17",
         ctype="standard", tier="HARD",
         brief="Tomas runs an Evenhem loom and wears grey every day. He wants 'my father's workshop in autumn - warm, even when the mill is grey'.",
         clue_garment="\u201cWarm as my father's workshop - ember alone. Grey cloth can be rekindled by a colour.\u201d", clue_accessory="\u201cAnd a bit of my mum's window-box - ember and bloom.\u201d",
         clue_keepsake="Pin his father's workshop brass tag in the heart socket.",
         note="Grey cloth has no aura. Pair it with ONE aura and the result takes that aura - grey becomes a canvas."),
    dict(id="CMS-03-03", n=15, chapter="CH-03", title="The Lamplighter's Glow Coat", customer="CAST-18",
         ctype="standard", tier="HARD",
         brief="Brin lights the plaza lamps at dusk. He wants a coat that glows without fire: 'a warm glow that never burns out'.",
         clue_garment="\u201cA warm glow that never burns out - ember and spark.\u201d", clue_accessory="\u201cA little ember at the collar - ember and spark.\u201d",
         clue_keepsake="Pin the glass lamp chimney in the heart socket.",
         note="Only a grey pair stays silent. One colour plus grey becomes that colour."),
    dict(id="CMS-03-04", n=16, chapter="CH-03", title="The Evenhem Clerk's Sunday Coat", customer="CAST-19",
         ctype="standard", tier="HARD",
         brief="Miss Henley files grey invoices all week. On Sundays she rides the ferry. She wants a coat to remember who she is under the uniform.",
         clue_garment="\u201cThe harbour on my Sundays - tide alone. Let grey be my canvas.\u201d", clue_accessory="\u201cThe Sunday ferry's brass timetable charm - tide and spark.\u201d",
         clue_keepsake="Pin her Sunday ferry ticket in the heart socket.",
         note="A grey cloth plus a tide trim makes a tide garment. Grey adds nothing; the colour leads."),
    dict(id="CMS-03-05", n=17, chapter="CH-03", title="The Harbour Chorister's Song Dress", customer="CAST-20",
         ctype="standard", tier="HARD",
         brief="Nerissa sings with the harbour choir. She wants a dress of 'waves that hum a lullaby' for the evening service.",
         clue_garment="\u201cWaves that hum a lullaby - tide and melody.\u201d", clue_accessory="\u201cA bow of sea-pearls that rings - tide and melody.\u201d",
         clue_keepsake="Pin the choir's tuning bell in the heart socket.",
         note="Blend satin (melody) with sailcloth (tide), then finish it with a melody trim."),
    dict(id="CMS-03-06", n=18, chapter="CH-03", title="The Master Tailor's Reformer's Coat", customer="CAST-07",
         ctype="story", tier="HARD",
         brief="Bennet Voss, Master Tailor of Evenhem, sends a challenge: make him a coat for the Gala that proves 'the past and the future can be sewn together'.",
         clue_garment="\u201cHeritage and invention - crown and spark.\u201d", clue_accessory="\u201cA clasp that snaps and sparks - crown and spark.\u201d",
         clue_keepsake="Pin the founder's crown button in the heart socket.",
         note="Tonight is the Evenhem Gala. Bring every stitch you know."),
    dict(id="CMS-04-01", n=19, chapter="CH-04", title="The Schoolteacher's First-Day Dress", customer="CAST-21",
         ctype="standard", tier="EXPERT",
         brief="Miss Petrarch remembers the first day of school: kites over the flower beds. She wants to carry it into her new classroom.",
         clue_garment="\u201cKites over the flower beds - sky and bloom.\u201d", clue_accessory="\u201cA petal pin with a drop of dew - bloom and tide.\u201d",
         clue_keepsake="Pin her pressed playground daisy in the heart socket.",
         note="The attic is open. Every material you know is on the shelves."),
    dict(id="CMS-04-02", n=20, chapter="CH-04", title="The Admiral's Greatcoat", customer="CAST-22",
         ctype="standard", tier="EXPERT",
         brief="Admiral Brine served Veloria's harbour fleet. He wants a coat of 'the fleet and the crown - our seafaring heritage'.",
         clue_garment="\u201cThe fleet and the crown - tide and crown.\u201d", clue_accessory="\u201cA sea-worn clasp of gold and pearl - tide and crown.\u201d",
         clue_keepsake="Pin the harbour charter seal in the heart socket.",
         note="Heirloom lace is crown you can tailor - and crown you can pair with pearls."),
    dict(id="CMS-04-03", n=21, chapter="CH-04", title="The Lightkeeper's Storm Coat", customer="CAST-23",
         ctype="standard", tier="EXPERT",
         brief="Keeper Juna wants to light the North Light with lightning instead of oil. She needs a coat for 'storm waves lit by lightning'.",
         clue_garment="\u201cStorm waves lit by lightning - tide and spark.\u201d", clue_accessory="\u201cA weather-vane pin of feather and gear - sky and spark.\u201d",
         clue_keepsake="Pin the lightning rod tip in the heart socket.",
         note="Star sequins are spark. Tailor them onto a tide-and-spark cloth."),
    dict(id="CMS-04-04", n=22, chapter="CH-04", title="The Music-Box Maker's Waltz Coat", customer="CAST-24",
         ctype="standard", tier="EXPERT",
         brief="Tock winds the city's music boxes by hand. He wants a coat for 'a song that winds itself and never stops'.",
         clue_garment="\u201cA song that winds itself - melody and spark.\u201d", clue_accessory="\u201cA bow with a ticking gear - melody and spark.\u201d",
         clue_keepsake="Pin the hand-crank tune pin in the heart socket.",
         note="Satin sings; twill thinks; copper wire finishes."),
    dict(id="CMS-04-05", n=23, chapter="CH-04", title="Voss's Firefly Coat", customer="CAST-07",
         ctype="story", tier="EXPERT",
         brief="Bennet Voss brings a button his mother sewed onto his first coat. He asks for 'the coat she would have made - fireflies over her garden'.",
         clue_garment="\u201cFireflies over my mother's garden - bloom and spark.\u201d", clue_accessory="\u201cPetals with a little firelight - bloom and spark.\u201d",
         clue_keepsake="Pin his mother's firefly button in the heart socket.",
         note="Firefly tulle carries bloom; star sequins carry spark."),
    dict(id="CMS-04-06", n=24, chapter="CH-04", title="The Forgotten Queen's Childhood Dress", customer="CAST-06",
         ctype="story", tier="EXPERT",
         brief="Queen Isolde has worn grey for ten years. \u201cI want the dress I wore when I was seven, in the palace garden. Nobody remembers what it looked like.\u201d",
         clue_garment="\u201cA crown of flowers - bloom and crown.\u201d", clue_accessory="\u201cThe ribbon that held my flower crown - bloom and crown.\u201d",
         clue_keepsake="Pin her childhood flower crown in the heart socket.",
         note="This is the dress Odette made first. The whole Last Collection is waiting for it."),
]

# ---------------------------------------------------------------- keepsakes (one per commission)
# commission -> (name, aura, detail, flavour)
KEEPSAKES = {
    "CMS-01-01": ("Grandma's Sewing Thimble", ("EMBER",), "a small brass thimble with a ring of flower dents, glowing faintly ember-orange", "Still warm from her hand."),
    "CMS-01-02": ("First-Day Harbour Stamp", ("TIDE",), "a teal ink postmark stamp with a tiny wave and a date bar", "The first letter he ever stamped."),
    "CMS-01-03": ("First-Solo Wing Pin", ("SKY",), "a pair of sky-blue enamel pilot wings on a small silver pin", "From the morning the sky first belonged to him."),
    "CMS-01-04": ("Pressed Marigold", ("BLOOM",), "a pressed pink marigold flower sealed in a small glass slide", "From her mother's stall."),
    "CMS-01-05": ("Ferry-Bell Token", ("TIDE",), "a round teal ferry token with a raised bell and wave", "Good for one crossing, kept for a lifetime."),
    "CMS-01-06": ("First Lantern Wick", ("EMBER",), "a curled ember-orange wick in a tiny brass holder, tipped with a soft glow", "From the first lantern he ever lit."),
    "CMS-02-01": ("Teacher's Violin String", ("MELODY",), "a coiled indigo-violet violin string with a tiny tied knot", "The string she tied a bow with on his first lesson."),
    "CMS-02-02": ("First-Recital Ribbon", ("BLOOM",), "a blossom-pink ribbon rosette, slightly worn at the knot", "From the first time she danced in front of anyone."),
    "CMS-02-03": ("Opening-Night Playbill", ("MELODY",), "a folded indigo-violet playbill with a small gold star and no text", "From the night the curtain first rose for her."),
    "CMS-02-04": ("Civic Seal of Veloria", ("CROWN",), "a round antique-gold seal with a raised castle-and-needle crest", "The city's promise, pressed in wax."),
    "CMS-02-05": ("Palace Archive Key", ("CROWN",), "an antique-gold key with a heart-shaped bow and a tiny book charm", "It opens the drawer where the old patterns sleep."),
    "CMS-02-06": ("First Choir Bell", ("MELODY",), "a small indigo-violet hand bell with a star cut into its rim", "The note the choir learned first."),
    "CMS-03-01": ("Toy Wind-Up Propeller", ("SPARK",), "a sun-yellow toy propeller on a brass wind-up key", "It never flew, but it always tried."),
    "CMS-03-02": ("Father's Workshop Brass Tag", ("EMBER",), "a small ember-orange brass name tag, rounded at the corners", "The tag his father wore at the bench."),
    "CMS-03-03": ("Glass Lamp Chimney", ("SPARK",), "a clear glass lamp chimney with a golden edge that catches the light", "The glass that held the lamp's spark."),
    "CMS-03-04": ("Sunday Ferry Ticket", ("TIDE",), "a teal paper ferry ticket with a punched hole and a small wave print", "One Sunday crossing, kept every week."),
    "CMS-03-05": ("Tuning Bell from the Harbour Choir", ("MELODY",), "a small indigo-violet tuning bell on a ribbon loop", "It rings the note that starts the service."),
    "CMS-03-06": ("Founder's Crown Button", ("CROWN",), "an antique-gold button with a tiny crown and the Evenhem loom mark", "From Evenhem's very first Standard Issue coat."),
    "CMS-04-01": ("Pressed Playground Daisy", ("BLOOM",), "a pressed blossom-pink daisy between two small glass squares", "Picked on the first day of school."),
    "CMS-04-02": ("Harbour Charter Seal", ("CROWN",), "an antique-gold seal stamped with a ship's wheel and a crown", "The fleet's oldest promise."),
    "CMS-04-03": ("Lightning Rod Tip", ("SPARK",), "a small sun-yellow copper rod tip with a forked point and a faint hum", "The tip that caught the first storm."),
    "CMS-04-04": ("Hand-Crank Tune Pin", ("MELODY",), "an indigo-violet music-box pin with a tiny brass handle", "The pin that plays 'Veloria's Waltz'."),
    "CMS-04-05": ("Mother's Firefly Button", ("BLOOM",), "a blossom-pink button with a tiny golden firefly painted on it", "She sewed it onto his first coat."),
    "CMS-04-06": ("Childhood Flower Crown", ("BLOOM",), "a small ring of pressed blossom-pink flowers tied with ribbon", "The crown she wore in the palace garden at seven."),
}

# ---------------------------------------------------------------- recipes
# Weave shapes: BLEND = CLOTH+CLOTH->CLOTH, TAILOR = CLOTH+TRIM->GARMENT,
# ADORN = TRIM+TRIM->ACCESSORY, SCARF = CLOTH+KEEPSAKE->ACCESSORY.
# commission, result name, ingredient a, ingredient b, shape, detail phrase, flavour
RECIPES = [
    # ---- Chapter 1
    ("CMS-01-01", "Blossom Apron", "Mulberry Silk", "Lace Trim", "TAILOR",
     "a blossom-pink silk apron with a scalloped lace hem and a daisy pocket", "Spring arrives at the studio door."),
    ("CMS-01-01", "Thimble-Warm Scarf", "Lambswool", "Grandma's Sewing Thimble", "SCARF",
     "an ember-orange wool scarf pinned with a small brass thimble brooch", "Warm as a hand on your shoulder."),
    ("CMS-01-02", "Storm-Sail Cloth", "Sailcloth", "Lambswool", "BLEND",
     "a folded bolt of ember-and-teal cloth, canvas weave with a soft wool edge", "Salt outside, warmth inside."),
    ("CMS-01-02", "Harbour Postman's Coat", "Storm-Sail Cloth", "Sail Thread", "TAILOR",
     "an ember-and-teal hooded postman's coat with stitched sail-thread seams and a bright brass buckle", "Every letter arrives warm."),
    ("CMS-01-02", "Postmark Pouch", "Sailcloth", "First-Day Harbour Stamp", "SCARF",
     "a small teal sailcloth mail pouch with a wave postmark stamp on the flap", "For the last delivery, and the first."),
    ("CMS-01-03", "Aviator Twill", "Homespun Linen", "Lambswool", "BLEND",
     "a folded bolt of sky-blue and ember-orange twill with a diagonal weave", "The cloth remembers the rooftop line and the stove."),
    ("CMS-01-03", "Flight Jacket", "Aviator Twill", "Leather Cord", "TAILOR",
     "a sky-blue and ember-orange flight jacket with a soft shearling collar and leather cord ties", "The cockpit is warm; the sky is wide."),
    ("CMS-01-03", "Windblown Scarf", "Feather Trim", "Ribbon", "ADORN",
     "a sky-blue ribbon scarf trimmed with three soft feathers and a small knot ring", "It flutters even indoors."),
    ("CMS-01-04", "Garden-Dew Silk", "Mulberry Silk", "Sailcloth", "BLEND",
     "a folded bolt of blossom-pink and teal cloth, glossy silk woven over canvas", "Morning dew on a garden after winter."),
    ("CMS-01-04", "Market-Day Dress", "Garden-Dew Silk", "Lace Trim", "TAILOR",
     "a blossom-pink and teal market dress with a lace-trimmed skirt and a ribbon sash", "The stall opens; the street smiles."),
    ("CMS-01-04", "Petal Brooch", "Petal Button", "Lace Trim", "ADORN",
     "a blossom-pink brooch: a carved petal button set on a scalloped lace rosette", "A little flower for the lapel."),
    ("CMS-01-05", "Sea-Breeze Cloth", "Sailcloth", "Homespun Linen", "BLEND",
     "a folded bolt of sky-blue and teal cloth, airy linen over stiff canvas", "Sky on open water."),
    ("CMS-01-05", "Ferrywoman's Greatcoat", "Sea-Breeze Cloth", "Sail Thread", "TAILOR",
     "a sky-blue and teal greatcoat with wide lapels, sail-thread buttons and a storm collar", "Built for the crossing, made for the view."),
    ("CMS-01-05", "Gull-Feather Pin", "Pearl Button", "Feather Trim", "ADORN",
     "a sky-blue and teal pin: a pearl button holding a gull's feather in place", "A knot of harbour pearls and a gull's feather."),
    ("CMS-01-06", "Hearth-Garden Wool", "Lambswool", "Mulberry Silk", "BLEND",
     "a folded bolt of ember-orange and blossom-pink cloth, fuzzy wool with a silk sheen", "A hearth with a garden beside it."),
    ("CMS-01-06", "Lantern-Festival Cape", "Hearth-Garden Wool", "Lace Trim", "TAILOR",
     "an ember-orange and blossom-pink festival cape with a lace collar and warm golden clasp", "Light for the first festival in years."),
    ("CMS-01-06", "Flame-Feather Charm", "Leather Cord", "Feather Trim", "ADORN",
     "an ember-orange and sky-blue charm: a small flame-shaped bead on a leather cord with a feather", "A spark that wants to rise."),
    # ---- Chapter 2
    ("CMS-02-01", "Resonance Satin", "Opera Satin", "Lambswool", "BLEND",
     "a folded bolt of ember-orange and indigo-violet cloth, satin over warm wool", "Warm wood and singing strings."),
    ("CMS-02-01", "Sonata Vest", "Resonance Satin", "Leather Cord", "TAILOR",
     "an ember-orange and indigo-violet waistcoat with a sweetheart neckline and leather cord buttons", "Every stitch hums her old tune."),
    ("CMS-02-01", "Violin-String Sash", "Opera Satin", "Teacher's Violin String", "SCARF",
     "an indigo-violet opera sash with a coiled string brooch at the hip", "It hums when he walks."),
    ("CMS-02-02", "Waltz Satin", "Opera Satin", "Mulberry Silk", "BLEND",
     "a folded bolt of indigo-violet and blossom-pink satin with a rippling sheen", "A garden that dances."),
    ("CMS-02-02", "Dancing-Garden Tutu", "Waltz Satin", "Lace Trim", "TAILOR",
     "an indigo-violet and blossom-pink tutu with layered lace petals and a satin waist", "Every step makes the flowers turn."),
    ("CMS-02-02", "Petal-Bow Brooch", "Bow Tie", "Petal Button", "ADORN",
     "a blossom-pink and indigo-violet brooch: an opera bow tied around a petal button", "A bow of petals for the sash."),
    ("CMS-02-03", "Court Opera Velvet", "Midnight Velvet", "Opera Satin", "BLEND",
     "a folded bolt of indigo-violet and antique-gold cloth, deep velvet with a satin edge", "A voice that fills a gilded hall."),
    ("CMS-02-03", "Gilded Stage Gown", "Court Opera Velvet", "Gold Thread", "TAILOR",
     "an indigo-violet and antique-gold stage gown with a sweeping train and gold-thread embroidery", "Curtain up."),
    ("CMS-02-03", "Gilded Bow Brooch", "Bow Tie", "Gold Thread", "ADORN",
     "an indigo-violet and antique-gold brooch: an opera bow wrapped in a gold-thread band", "A gilded bow at the neckline."),
    ("CMS-02-04", "Velvet Hearth", "Midnight Velvet", "Lambswool", "BLEND",
     "a folded bolt of ember-orange and antique-gold cloth, velvet backed with warm wool", "Warmth and dignity together."),
    ("CMS-02-04", "Mayor's Ceremonial Coat", "Velvet Hearth", "Gold Thread", "TAILOR",
     "an ember-orange and antique-gold ceremonial coat with gold-thread frogs and a velvet collar", "For every citizen, and for the office."),
    ("CMS-02-04", "Crest Chain", "Gold Thread", "Crest Button", "ADORN",
     "an antique-gold chain of office made of gold thread and a crest button medallion", "A chain of office, woven not forged."),
    ("CMS-02-05", "Palace-Sky Velvet", "Midnight Velvet", "Homespun Linen", "BLEND",
     "a folded bolt of sky-blue and antique-gold cloth, velvet with a linen lining", "Open sky over a long memory."),
    ("CMS-02-05", "Archivist's Heritage Coat", "Palace-Sky Velvet", "Crest Button", "TAILOR",
     "a sky-blue and antique-gold long coat with a crest-button placket and a high velvet collar", "The palace remembers."),
    ("CMS-02-05", "Palace-Feather Pin", "Crest Button", "Feather Trim", "ADORN",
     "a sky-blue and antique-gold pin: a crest button holding a pale feather", "A royal feather, light as paper."),
    ("CMS-02-06", "Kite-Song Satin", "Opera Satin", "Homespun Linen", "BLEND",
     "a folded bolt of sky-blue and indigo-violet cloth, satin over airy linen", "A kite that sings."),
    ("CMS-02-06", "Choir-Banner Cape", "Kite-Song Satin", "Bow Tie", "TAILOR",
     "a sky-blue and indigo-violet parade cape with a wide bow-tie collar and ribbon tails", "The parade turns the corner."),
    ("CMS-02-06", "Swallow-Bell Pin", "Bell Button", "Feather Trim", "ADORN",
     "a sky-blue and indigo-violet pin: a bell button and a swallow's feather on a ribbon loop", "Small bells on a swallow's wing."),
    # ---- Chapter 3
    ("CMS-03-01", "Aero Twill", "Tinker's Twill", "Homespun Linen", "BLEND",
     "a folded bolt of sky-blue and sun-yellow twill with neat stitched gear-dot seams", "A flying machine that really flies."),
    ("CMS-03-01", "Little Inventor's Flight Suit", "Aero Twill", "Copper Wire", "TAILOR",
     "a sky-blue and sun-yellow flight suit with copper-wire piping and a wind-up key pocket", "For the first flight of the Kite-Balloon."),
    ("CMS-03-01", "Propeller Brooch", "Gear Button", "Copper Wire", "ADORN",
     "a sun-yellow brooch: a gear button with three copper-wire propeller blades", "It turns when you run."),
    ("CMS-03-02", "Rekindled Work Apron", "Standard-Issue Flannel", "Brass Button", "TAILOR",
     "a warm ember-orange work apron with a grey flannel back and brass buttons, colour leading from the front", "Grey cloth, warm heart."),
    ("CMS-03-02", "Window-Box Charm", "Leather Cord", "Petal Button", "ADORN",
     "an ember-orange and blossom-pink charm: a petal button hanging from a leather cord", "A bit of Mum's window-box."),
    ("CMS-03-03", "Copper-Hearth Twill", "Tinker's Twill", "Lambswool", "BLEND",
     "a folded bolt of ember-orange and sun-yellow cloth, twill backed with warm wool", "A warm glow that never burns out."),
    ("CMS-03-03", "Lamplighter's Glow Coat", "Copper-Hearth Twill", "Copper Wire", "TAILOR",
     "an ember-orange and sun-yellow lamplighter's coat with copper-wire edging that glows softly", "It lights the way without a flame."),
    ("CMS-03-03", "Ember-Spark Clasp", "Brass Button", "Copper Wire", "ADORN",
     "an ember-orange and sun-yellow clasp: a brass button bound with coiled copper wire", "A little ember at the collar."),
    ("CMS-03-04", "Sunday Harbour Coat", "Standard-Issue Flannel", "Sail Thread", "TAILOR",
     "a teal-trimmed Sunday coat with a plain grey flannel back and stitched sail-thread edges", "Under the uniform, the harbour."),
    ("CMS-03-04", "Sunday Ferry Charm", "Pearl Button", "Gear Button", "ADORN",
     "a teal and sun-yellow charm: a pearl button beside a tiny gear like a ferry timetable", "Every Sunday at nine."),
    ("CMS-03-05", "Sea-Song Satin", "Opera Satin", "Sailcloth", "BLEND",
     "a folded bolt of teal and indigo-violet cloth, satin with a canvas hem", "Waves that hum a lullaby."),
    ("CMS-03-05", "Harbour Chorister's Dress", "Sea-Song Satin", "Bow Tie", "TAILOR",
     "a teal and indigo-violet choir dress with a satin bow collar and wave-stitched hem", "The evening service begins."),
    ("CMS-03-05", "Wave-Bow Brooch", "Bow Tie", "Pearl Button", "ADORN",
     "a teal and indigo-violet brooch: a bow tied through a sea-pearl button", "It rings when the choir breathes."),
    ("CMS-03-06", "Court-Tinker Velvet", "Midnight Velvet", "Tinker's Twill", "BLEND",
     "a folded bolt of antique-gold and sun-yellow cloth, deep velvet with a twill edge", "Heritage and invention."),
    ("CMS-03-06", "Reformer's Coat", "Court-Tinker Velvet", "Gold Thread", "TAILOR",
     "an antique-gold and sun-yellow long coat with gold-thread cuffs and a gear-shaped pocket watch", "The past and the future, sewn together."),
    ("CMS-03-06", "Crown-Spark Clasp", "Crest Button", "Copper Wire", "ADORN",
     "an antique-gold and sun-yellow clasp: a crest button wound with bright copper wire", "A clasp that snaps and sparks."),
    # ---- Chapter 4
    ("CMS-04-01", "Meadow-Sky Silk", "Homespun Linen", "Mulberry Silk", "BLEND",
     "a folded bolt of sky-blue and blossom-pink cloth, linen over luminous silk", "Kites over the flower beds."),
    ("CMS-04-01", "Schoolteacher's Meadow Coat", "Meadow-Sky Silk", "Lace Trim", "TAILOR",
     "a sky-blue and blossom-pink schoolteacher's coat with a lace-trimmed collar and kite-tail ribbons", "For the first day of school, again."),
    ("CMS-04-01", "Dew-Petal Pin", "Petal Button", "Sail Thread", "ADORN",
     "a blossom-pink and teal pin: a petal button with a teal thread drop of dew", "A petal with a drop of morning."),
    ("CMS-04-02", "Fleet Velvet", "Midnight Velvet", "Sailcloth", "BLEND",
     "a folded bolt of teal and antique-gold cloth, velvet over canvas", "The fleet and the crown."),
    ("CMS-04-02", "Admiral's Greatcoat", "Fleet Velvet", "Heirloom Lace", "TAILOR",
     "a teal and antique-gold admiral's greatcoat with heirloom-lace epaulettes and anchor buttons", "For the harbour's oldest promise."),
    ("CMS-04-02", "Admiral's Clasp", "Gold Thread", "Pearl Button", "ADORN",
     "a teal and antique-gold clasp: gold thread wrapped around a pearl button", "Sea-worn gold and pearl."),
    ("CMS-04-03", "Storm-Spark Twill", "Tinker's Twill", "Sailcloth", "BLEND",
     "a folded bolt of teal and sun-yellow cloth, twill over storm canvas", "Storm waves lit by lightning."),
    ("CMS-04-03", "Lightkeeper's Storm Coat", "Storm-Spark Twill", "Star Sequins", "TAILOR",
     "a teal and sun-yellow storm coat with star-sequin flashes on the shoulders and a deep hood", "For a lighthouse that runs on lightning."),
    ("CMS-04-03", "Storm-Vane Pin", "Feather Trim", "Gear Button", "ADORN",
     "a sky-blue and sun-yellow pin: a feather weather-vane on a small gear base", "It points to the storm."),
    ("CMS-04-04", "Clockwork Satin", "Opera Satin", "Tinker's Twill", "BLEND",
     "a folded bolt of indigo-violet and sun-yellow cloth, satin with a clockwork twill edge", "A song that winds itself."),
    ("CMS-04-04", "Music-Box Maker's Coat", "Clockwork Satin", "Copper Wire", "TAILOR",
     "an indigo-violet and sun-yellow coat with copper-wire scrollwork and a tiny keyhole lapel", "Every pocket keeps time."),
    ("CMS-04-04", "Music-Box Bow Pin", "Bow Tie", "Gear Button", "ADORN",
     "an indigo-violet and sun-yellow pin: an opera bow with a small gear as its knot", "A bow that ticks in tune."),
    ("CMS-04-05", "Firefly Silk", "Firefly Tulle", "Tinker's Twill", "BLEND",
     "a folded bolt of blossom-pink and sun-yellow cloth, glowing tulle over soft twill", "Fireflies over a summer garden."),
    ("CMS-04-05", "Firefly Garden Coat", "Firefly Silk", "Star Sequins", "TAILOR",
     "a blossom-pink and sun-yellow evening coat with glowing sequins scattered like fireflies", "The coat his mother would have made."),
    ("CMS-04-05", "Firefly Petal Pin", "Petal Button", "Star Sequins", "ADORN",
     "a blossom-pink and sun-yellow pin: a petal button ringed with tiny star sequins", "Petals with a little firelight."),
    ("CMS-04-06", "Coronation Garden Velvet", "Midnight Velvet", "Firefly Tulle", "BLEND",
     "a folded bolt of blossom-pink and antique-gold cloth, velvet under glowing tulle", "A crown of flowers."),
    ("CMS-04-06", "Little Isolde's Flower-Crown Dress", "Coronation Garden Velvet", "Heirloom Lace", "TAILOR",
     "a blossom-pink and antique-gold childhood dress with a heirloom-lace collar and a skirt that opens like petals", "The dress Odette made first."),
    ("CMS-04-06", "Heirloom-Petal Ribbon", "Heirloom Lace", "Petal Button", "ADORN",
     "a blossom-pink and antique-gold ribbon: heirloom lace tied through a petal button", "The ribbon that held her flower crown."),
]

# ---------------------------------------------------------------- outfits (assembled on the mannequin)
OUTFITS = {
    "CMS-01-01": ("Apprentice's Apron", "a blossom-pink silk apron over an ember-orange wool scarf, pinned with a brass thimble, worn by a smiling young apprentice", "Mira's first piece: blooming at the door, warm at the heart."),
    "CMS-01-02": ("Harbour Postman", "an ember-and-teal hooded postman's coat with a teal mail-pouch satchel and a wave postmark pin", "Forty years of letters, delivered warm."),
    "CMS-01-03": ("Skybound Aviator", "a sky-and-ember flight jacket with a windblown feathered scarf and a wing pin at the collar", "The sky remembers him."),
    "CMS-01-04": ("Marigold Market Dress", "a blossom-and-teal market dress with a petal brooch and a pressed marigold pinned at the heart", "The first garden after winter."),
    "CMS-01-05": ("Harbour Ferrywoman", "a sky-and-teal greatcoat with a gull-feather pin and a ferry-bell token at the lapel", "Sky on open water."),
    "CMS-01-06": ("Colour-Lantern Cape", "an ember-and-bloom festival cape with a flame-feather charm and a glowing lantern wick pin", "The Colour Lanterns burn again."),
    "CMS-02-01": ("Echoing Sonata", "an ember-and-violet waistcoat with a violin-string sash and a coiled string brooch", "Her tune, played again."),
    "CMS-02-02": ("Dancing Garden", "a violet-and-blossom tutu with a petal-bow brooch and a recital ribbon at the waist", "She dances again."),
    "CMS-02-03": ("Gilded Aria", "a violet-and-gold stage gown with a gilded bow brooch and a playbill pinned at the heart", "The curtain rises."),
    "CMS-02-04": ("Velvet Civic", "an ember-and-gold ceremonial coat with a crest chain and the civic seal at the heart", "Warmth and dignity for every citizen."),
    "CMS-02-05": ("Keeper of Threads", "a sky-and-gold heritage coat with a palace-feather pin and an archive key at the heart", "The palace remembers."),
    "CMS-02-06": ("Parade of Song", "a sky-and-violet banner cape with a swallow-bell pin and the choir's first bell at the collar", "The parade turns the corner singing."),
    "CMS-03-01": ("Little Inventor's Wings", "a sky-and-yellow flight suit with a propeller brooch and a wind-up propeller pinned at the chest", "It really, truly flies."),
    "CMS-03-02": ("Workshop Rekindled", "an ember work apron with a window-box charm and a brass workshop tag at the heart", "Grey cloth, warm heart."),
    "CMS-03-03": ("Lamplighter's Glow", "an ember-and-yellow glow coat with an ember-spark clasp and a glass lamp chimney at the collar", "A glow that never burns out."),
    "CMS-03-04": ("Sunday-Out Coat", "a teal Sunday coat with a ferry charm and a punched ferry ticket at the heart", "Under the uniform, the harbour."),
    "CMS-03-05": ("Chorister's Tide-Song", "a teal-and-violet choir dress with a wave-bow brooch and a tuning bell at the collar", "Waves that hum a lullaby."),
    "CMS-03-06": ("Gala Reformer", "a gold-and-yellow long coat with a crown-spark clasp and a founder's crown button at the heart", "The past and the future, sewn together."),
    "CMS-04-01": ("First-Day Meadow", "a sky-and-blossom schoolteacher's coat with a dew-petal pin and a pressed daisy at the heart", "Kites over the flower beds."),
    "CMS-04-02": ("Admiral of the Harbour", "a teal-and-gold greatcoat with an admiral's clasp and a harbour charter seal at the lapel", "The fleet and the crown."),
    "CMS-04-03": ("Storm-Light Keeper", "a teal-and-yellow storm coat with a storm-vane pin and a lightning rod tip at the collar", "Storm waves lit by lightning."),
    "CMS-04-04": ("Music-Box Waltz", "a violet-and-yellow coat with a music-box bow pin and a hand-crank tune pin at the heart", "A song that winds itself."),
    "CMS-04-05": ("Firefly Garden", "a blossom-and-yellow evening coat with a firefly petal pin and a firefly button at the heart", "Fireflies over his mother's garden."),
    "CMS-04-06": ("The Flower-Crown Dress", "a blossom-and-gold childhood dress with a heirloom-petal ribbon and a flower crown in the hair", "The dress that started everything."),
}


# ================================================================ building the id tables
def build_catalog():
    items = []

    def add(name, kind, tier, aura, detail, flavour, source, chapter):
        items.append({
            "id": f"ITM-{len(items) + 1:03d}", "name": name, "kind": kind, "tier": tier,
            "aura": list(aura), "detail": detail, "flavour": flavour,
            "source": source, "chapter": chapter,
        })

    def chapter_of_commission(cms):
        return int(cms.split("-")[1])

    for name, kind, aura, unlock in BASE_MATERIALS:
        ch = 1
        if unlock.startswith("RST-"):
            gate = next(r["gate"] for r in RESTORATIONS if r["id"] == unlock)
            ch = next(c["n"] for c in COMMISSIONS if c["n"] == gate) // 6 + 1
            ch = min(ch, 4)
        add(name, kind, "BASE", aura, BASE_DETAIL[name],
            f"A base {kind.lower()} on the studio shelf.", unlock, ch)

    for cms in COMMISSIONS:
        name, aura, detail, flavour = KEEPSAKES[cms["id"]]
        add(name, "KEEPSAKE", "KEEPSAKE", aura, detail, flavour,
            "KEEPSAKE:" + cms["id"], cms["n"] and chapter_of_commission(cms["id"]))

    for cms, name, a, b, shape, detail, flavour in RECIPES:
        if shape == "BLEND":
            add(name, "CLOTH", "REFINED", (), detail, flavour, "RCP", chapter_of_commission(cms))
        elif shape == "TAILOR":
            add(name, "GARMENT", "GARMENT", (), detail, flavour, "RCP", chapter_of_commission(cms))
        elif shape in ("ADORN", "SCARF"):
            add(name, "ACCESSORY", "ACCESSORY", (), detail, flavour, "RCP", chapter_of_commission(cms))
        # auras filled in below from the Weave Law

    for cms in COMMISSIONS:
        name, detail, flavour = OUTFITS[cms["id"]]
        add(name, "OUTFIT", "OUTFIT", (), detail, flavour, "OUTFIT:" + cms["id"],
            chapter_of_commission(cms["id"]))

    by_name = {it["name"]: it for it in items}
    assert len(by_name) == len(items), "duplicate item name"

    # Weave Law: result aura = union of ingredient auras (<= 2)
    recipes = []
    for i, (cms, name, a, b, shape, detail, flavour) in enumerate(RECIPES, start=1):
        ia, ib = by_name[a], by_name[b]
        union = sorted(set(ia["aura"]) | set(ib["aura"]), key=AURA_ORDER.index)
        res = by_name[name]
        res["aura"] = union
        recipes.append({
            "id": f"RCP-{i:03d}", "commission": cms, "shape": shape,
            "a": ia["id"], "b": ib["id"], "a_name": a, "b_name": b,
            "result": res["id"], "result_name": name,
            "result_aura": union,
        })

    # commission table
    commissions = []
    for c in COMMISSIONS:
        cid = c["id"]
        kname = KEEPSAKES[cid][0]
        recs = [r for r in recipes if r["commission"] == cid]
        blend = next((r for r in recs if r["shape"] == "BLEND"), None)
        garment = next(r for r in recs if r["shape"] == "TAILOR")
        acc = next(r for r in recs if r["shape"] in ("ADORN", "SCARF"))
        outfit = next(it for it in items if it["source"] == "OUTFIT:" + cid)
        commissions.append({
            **c,
            "keepsake": by_name[kname]["id"], "keepsake_name": kname,
            "blend_id": blend["result"] if blend else None,
            "garment_id": garment["result"], "garment_name": garment["result_name"],
            "garment_aura": garment["result_aura"],
            "accessory_id": acc["result"], "accessory_name": acc["result_name"],
            "accessory_aura": acc["result_aura"],
            "outfit_id": outfit["id"], "outfit_name": outfit["name"],
            "recipe_ids": [r["id"] for r in ([blend] if blend else []) + [garment, acc]],
            "path_len": len([blend] if blend else []) + 2,
        })
    return items, recipes, commissions


ITEMS, RECIPES, COMMISSION_DATA = build_catalog()
ITEM_BY_ID = {it["id"]: it for it in ITEMS}
ITEM_BY_NAME = {it["name"]: it for it in ITEMS}
RECIPE_BY_ID = {r["id"]: r for r in RECIPES}
COMMISSION_BY_ID = {c["id"]: c for c in COMMISSION_DATA}


def unlocked_bases_at(n):
    """Base item ids available at commission number n (1-based)."""
    out = []
    for it in ITEMS:
        if it["tier"] != "BASE":
            continue
        src = it["source"]
        if src == "START":
            out.append(it["id"])
        elif src.startswith("RST-"):
            gate = next(r["gate"] for r in RESTORATIONS if r["id"] == src)
            if n > gate:
                out.append(it["id"])
    return out


def crate_at(n):
    """Tray contents at commission number n: unlocked bases + that commission's keepsake."""
    cms = next(c for c in COMMISSION_DATA if c["n"] == n)
    return unlocked_bases_at(n) + [cms["keepsake"]]
