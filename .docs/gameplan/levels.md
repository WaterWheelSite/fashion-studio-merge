# Levels and Content Design — Fashion Studio Merge: The Threads of Memory

Owner: content designer. Content unit = the **commission** (`CMS-<chapter>-<nn>`). Machine-readable data: `data/commissions.json` (`schema: fsm-commission/1`) and `data/catalog.json` (`schema: fsm-catalog/1`). Ownership of the economy is in `economy.md`; story beats in `narrative.md`; rules in `mechanics.md`.

## 1. Structure

- **Launch content:** 4 chapters x 6 commissions = **24 commissions** (`CMS-01-01`..`CMS-04-06`), plus **Free Weave** sandbox mode unlocked after `CMS-02-06`.
- **Chapter titles:** CH-01 Grandma's Studio (Threadneedle Lane), CH-02 A City of Styles (Boutique Row), CH-03 The Grey Season (Evenhem Plaza), CH-04 The Last Collection (Palace Hill & the Attic).
- **Tiers:** TUTORIAL (1), EASY (5), MEDIUM (6), HARD (6), EXPERT (6).
- **Types:** `tutorial` (1: CMS-01-01), `standard` (18), `story` (5: CMS-01-06, CMS-02-06, CMS-03-06, CMS-04-05, CMS-04-06 — extended presentation, chapter or emotional climax), sandbox (Free Weave). Every commission is no-fail; there are no timed, lives or score limits anywhere.
- **Relief cadence:** a sawtooth: each new mechanic ramps over about 3 commissions and is followed by a relief commission (e.g. CMS-01-04 after two new shapes; CMS-02-04; CMS-03-02 and CMS-03-04 in the grey chapter; CMS-04-05 is an emotional story beat with familiar shapes).
- **New element cadence:** something new appears in almost every chapter cluster: new shapes (CMS-01-02 Blend, CMS-01-03 Adorn), new auras (CMS-02-01 Melody, CMS-02-03 Crown, CMS-03-01 Spark), grey rekindle (CMS-03-02), new materials via restorations (RST-01..07). No gap between new elements exceeds 3 commissions.
- **Total canonical weaves:** 69 (21 blends + 24 garments + 24 accessories); 24 outfits; 143 discoverable items.
- **Expected time (ASM):** tutorial 3 min, easy 4 min, medium 5.5 min, hard 7 min, expert 8.5 min, story commissions +1 min; full playthrough about 2.5-3 h plus collection.

## 2. Difficulty curve (all 24 commissions)

Target first-try success values are `ASM` starting values (about 90% in the first 10, 50-78% later) and are validated in the Gate 4 prototype and content-round playtests. Time is the expected completion time (ASM). Every level follows the emotional arc in `references/game-feel-and-reward.md` (setup, struggle, insight, payoff, afterglow, teaser).

| ID | Title | Ch | Tier | Type | New element | Auras (garment / accessory) | Weaves | Target first-try success (ASM) | Avg. time | Psych target | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `CMS-01-01` | The Apprentice's Apron | 01 | TUTORIAL | tutorial | Tailor + Scarf shapes; aura chips; discovery; mannequin; Present | Bloom / Ember | 2 | ~95% (guided) | 3:00 | Safety and confidence | Tutorial with 14 steps (mechanics.md §6), guided first-try ~95% |
| `CMS-01-02` | The Postman's Raincloak | 01 | EASY | standard | Blend shape (cloth + cloth); first discovery chain | Ember + Tide / Tide | 3 | ~90% | 4:00 | Curiosity and early mastery | Ramp 1 of 3 |
| `CMS-01-03` | The Retired Pilot | 01 | EASY | standard | Adorn shape (trim + trim); pair-aura accessory not yet shown | Sky + Ember / Sky | 3 | ~88% | 4:00 | Curiosity and early mastery | Ramp 2 of 3; Retired Pilot from the brief |
| `CMS-01-04` | The Flower-Seller's Festival Dress | 01 | EASY | standard | Relief: same shapes as 03, new theme and materials | Bloom + Tide / Bloom | 3 | ~92% | 4:00 | Curiosity and early mastery | Relief after ramp |
| `CMS-01-05` | The Ferrywoman's Greatcoat | 01 | EASY | standard | Pair-aura accessory (sky + tide) - accessory now needs two auras | Sky + Tide / Sky + Tide | 3 | ~85% | 4:00 | Curiosity and early mastery | Ramp 3 of 3 |
| `CMS-01-06` | The Lantern-Maker's Festival Cape | 01 | EASY | story | Story commission: pair accessory + ember+bloom garment; festival Colour Bloom | Ember + Bloom / Sky + Ember | 3 | ~85% | 4:00 +1:00 show | Curiosity and early mastery | Chapter 1 finale; unlocks RST-03 |
| `CMS-02-01` | The Lonely Musician | 02 | MEDIUM | standard | New aura Melody via RST-03 (Opera Satin, Bow Tie); Scarf accessory with the keepsake | Ember + Melody / Melody | 3 | ~78% | 5:30 | Competence through cross-aura blends | Chapter 2 opener; new aura introduced safely |
| `CMS-02-02` | The Ballet Dancer's Tutu | 02 | MEDIUM | standard | Melody + Bloom blend; Adorn pair of two new trims | Bloom + Melody / Bloom + Melody | 3 | ~75% | 5:30 | Competence through cross-aura blends | Ramp 1 of 3 |
| `CMS-02-03` | The Opera Singer's Stage Gown | 02 | MEDIUM | standard | New aura Crown via RST-04 (Midnight Velvet, Gold Thread); Adorn with a trim pair | Melody + Crown / Melody + Crown | 3 | ~72% | 5:30 | Competence through cross-aura blends | Ramp 2 of 3 |
| `CMS-02-04` | The Mayor's Ceremonial Coat | 02 | MEDIUM | standard | Relief: Crown-only accessory (Crest Chain) after RST-05 | Ember + Crown / Crown | 3 | ~78% | 5:30 | Competence through cross-aura blends | Relief after ramp |
| `CMS-02-05` | The Palace Archivist's Heritage Coat | 02 | MEDIUM | standard | Sky + Crown blend; Crest Button used as a Tailor trim | Sky + Crown / Sky + Crown | 3 | ~68% | 5:30 | Competence through cross-aura blends | Ramp 3 of 3 |
| `CMS-02-06` | The Children's Choir Parade Cape | 02 | MEDIUM | story | Story commission: Sky + Melody blend and a bell-feather pin; parade and vans | Sky + Melody / Sky + Melody | 3 | ~70% | 5:30 +1:00 show | Competence through cross-aura blends | Chapter 2 finale; unlocks RST-06 and Free Weave |
| `CMS-03-01` | The Little Inventor's Flight Suit | 03 | HARD | standard | New aura Spark via RST-06 (Tinker's Twill, Copper Wire, Gear Button); Adorn pair of spark trims | Sky + Spark / Spark | 3 | ~64% | 7:00 | Meaning and application (grey rekindle) | Chapter 3 opener; grey materials also unlocked |
| `CMS-03-02` | The Loom Operator's Rekindled Apron | 03 | HARD | standard | Grey rekindle: grey cloth + aura trim = single-aura garment (EMBER) | Ember / Ember + Bloom | 2 | ~78% | 7:00 | Meaning and application (grey rekindle) | Teaches grey rekindle; only 2 weaves (no blend) - a friendly step into Ch3 |
| `CMS-03-03` | The Lamplighter's Glow Coat | 03 | HARD | standard | Ember + Spark blend; Adorn with Brass Button + Copper Wire | Ember + Spark / Ember + Spark | 3 | ~60% | 7:00 | Meaning and application (grey rekindle) | Ramp 2 of 3 |
| `CMS-03-04` | The Evenhem Clerk's Sunday Coat | 03 | HARD | standard | Grey rekindle again (TIDE single-aura garment) + TIDE+SPARK accessory | Tide / Tide + Spark | 2 | ~74% | 7:00 | Meaning and application (grey rekindle) | Relief: 2 weaves, known shapes |
| `CMS-03-05` | The Harbour Chorister's Song Dress | 03 | HARD | standard | Tide + Melody blend; trim pairs across old and new auras | Tide + Melody / Tide + Melody | 3 | ~58% | 7:00 | Meaning and application (grey rekindle) | Ramp 3 of 3 |
| `CMS-03-06` | The Master Tailor's Reformer's Coat | 03 | HARD | story | Story commission: Crown + Spark blend, Gold Thread tailor; the Gala | Crown + Spark / Crown + Spark | 3 | ~60% | 7:00 +1:00 show | Meaning and application (grey rekindle) | Chapter 3 finale; unlocks RST-07; cliffhanger |
| `CMS-04-01` | The Schoolteacher's First-Day Dress | 04 | EXPERT | standard | RST-07 materials available (Firefly Tulle, Heirloom Lace, Star Sequins); Sky + Bloom blend with new relief trim patterns | Sky + Bloom / Bloom + Tide | 3 | ~56% | 8:30 | Mastery, empathy and closure | Chapter 4 opener; all bases on the shelf |
| `CMS-04-02` | The Admiral's Greatcoat | 04 | EXPERT | standard | Tide + Crown blend finished with Heirloom Lace (R7 trim) | Tide + Crown / Tide + Crown | 3 | ~52% | 8:30 | Mastery, empathy and closure | Ramp 1 of 3 |
| `CMS-04-03` | The Lightkeeper's Storm Coat | 04 | EXPERT | standard | Tide + Spark blend with Star Sequins (R7 trim); Sky + Spark accessory with Feather + Gear | Tide + Spark / Sky + Spark | 3 | ~50% | 8:30 | Mastery, empathy and closure | Ramp 2 of 3 |
| `CMS-04-04` | The Music-Box Maker's Waltz Coat | 04 | EXPERT | standard | Melody + Spark blend; Bow + Gear accessory | Melody + Spark / Melody + Spark | 3 | ~50% | 8:30 | Mastery, empathy and closure | Ramp 3 of 3 |
| `CMS-04-05` | Voss's Firefly Coat | 04 | EXPERT | story | Story commission: Bloom + Spark with Firefly Tulle; Voss's firefly memory | Bloom + Spark / Bloom + Spark | 3 | ~54% | 8:30 +1:00 show | Mastery, empathy and closure | Emotional turn; R7 materials |
| `CMS-04-06` | The Forgotten Queen's Childhood Dress | 04 | EXPERT | story | Story finale: Bloom + Crown blend from Midnight Velvet + Firefly Tulle, Heirloom Lace tailor, Heirloom Lace + Petal Button ribbon | Bloom + Crown / Bloom + Crown | 3 | ~52% | 8:30 +1:00 show | Mastery, empathy and closure | Final commission; ending sequence and epilogue |

**Sawtooth check:** ramp groups CMS-01-02→01-03→01-04 (relief), CMS-02-01→02-02→02-03→02-04 (relief), CMS-03-01→03-02 (taught relief) →03-03→03-04 (relief) →03-05→03-06, CMS-04-01→04-02→04-03→04-04→04-05 (emotional beat, familiar shapes) →04-06 finale. No hard ramp is followed directly by another harder step without a relief beat within 3 commissions.

## 3. Content unit data format

Schema version `fsm-commission/1`; one file `data/commissions.json` holds all 24 commissions; the catalog (items, recipes, restorations, economy) is `data/catalog.json` (`fsm-catalog/1`).

| Field | Rule |
|---|---|
| `id` | `CMS-<chapter 01-04>-<nn 01-06>`, unique, ordered |
| `n` | 1..24 global order; determines the available crate and save progress |
| `chapter` | existing chapter ID `CH-01`..`CH-04` |
| `title`, `brief` | non-empty localized strings (`strings/cms.<id>.brief`) |
| `type` | `tutorial` / `standard` / `story` |
| `tier` | `TUTORIAL` / `EASY` / `MEDIUM` / `HARD` / `EXPERT` |
| `customer` | character ID `CH-01`..`CH-24` |
| `blueprint.garment` | kind GARMENT, aura list (1-2 sorted auras), clue text, exactly one solution item whose kind and aura match exactly |
| `blueprint.accessory` | kind ACCESSORY, same rules |
| `blueprint.keepsake` | the commission's keepsake item (kind KEEPSAKE), always present in the crate |
| `outfit_item` / `outfit_name` | the OUTRO outfit record added to the Gallery on win |
| `crate` | unlocked base items at `n` (START + restorations with gate < n) + the keepsake |
| `new_bases` | base items unlocked since commission `n-1` |
| `canonical_weaves` | ordered recipe IDs: optional BLEND, then TAILOR (garment), then ADORN/SCARF (accessory); every ingredient is in the crate or produced earlier |
| `discoveries` | the canonical recipe results + outfit item |
| `hints` | `aura` (tier 1), `nudge[]` (tier 2 lines), `answer[]` (tier 3 lines), generated from the canonical path |
| `expected_time_s` | starting value by tier (+60 s for story) |
| `reward_base_sparks` | 30 / 40 / 50 / 60 by chapter |
| `story` | intro and outro beat IDs `STB-*` |
| `full_sample` | true for the 8 commissions fully written up in §5 |

**Validation rules (implemented by `tools/verify_game_data.py`, 2,305 checks PASS):** unique ordered IDs; allowed kinds/auras; the Weave Law invariant for all 69 recipes (result aura = sorted union, ≤ 2 auras, shapes match kinds, no identical pair, no duplicate pair); each commission's garment and accessory requirements are unique in the whole catalog; each canonical path replays in order from the crate and prior discoveries; target garment and accessory were not discoverable before the commission; every base unlock is gated at or before the commission that needs it; the minimum no-bonus economy funds each restoration at its gate; 143/143 items reachable.

**Example (abridged `CMS-01-03` entry from `data/commissions.json`):**

```json
{
 "id": "CMS-01-03",
 "n": 3,
 "chapter": "CH-01",
 "title": "The Retired Pilot",
 "type": "standard",
 "tier": "EASY",
 "customer": "CAST-03",
 "blueprint": {
  "garment": {
   "kind": "GARMENT",
   "aura": [
    "SKY",
    "EMBER"
   ],
   "solution_item": "ITM-057"
  },
  "accessory": {
   "kind": "ACCESSORY",
   "aura": [
    "SKY"
   ],
   "solution_item": "ITM-058"
  },
  "keepsake": {
   "item": "ITM-029"
  }
 },
 "outfit_item": "ITM-122",
 "crate": [
  "ITM-001",
  "ITM-002",
  "ITM-003",
  "ITM-004",
  "ITM-010",
  "ITM-011",
  "ITM-012",
  "ITM-013",
  "ITM-014",
  "ITM-015",
  "ITM-029"
 ],
 "canonical_weaves": [
  "ITM-001 + ITM-002 -> ITM-056",
  "ITM-056 + ITM-015 -> ITM-057",
  "ITM-014 + ITM-010 -> ITM-058"
 ],
 "hints": {
  "aura": "Garment socket wants exactly Sky + Ember. Accessory socket wants exactly Sky. On...",
  "nudge": "Step 1: blend Homespun Linen with a cloth that carries Ember."
 },
 "expected_time_s": 240,
 "reward_base_sparks": 30,
 "story": {
  "intro": "STB-006",
  "outro": "STB-007"
 },
 "full_sample": true
}
```

## 4. Eight full sample commissions

Two samples per chapter: TUTORIAL (`CMS-01-01`), EASY (`CMS-01-03`), story/EASY (`CMS-01-06`), MEDIUM (`CMS-02-01`, `CMS-02-05`), HARD with grey rekindle (`CMS-03-02`), EXPERT (`CMS-04-03`) and the story finale (`CMS-04-06`). Each sample lists layout, objects, goal, limits (none), star/badge conditions, intended solution, teaching purpose, expected time, Psych Rationale and how it follows the data format.

### CMS-01-01 — The Apprentice's Apron (TUTORIAL, tutorial)

- **Customer:** Mira (Protagonist — apprentice designer). **Intro beat:** `STB-002`; **outro beat:** `STB-003`.
- **Goal (blueprint):** Garment socket = exactly **Bloom** — clue: "“Make it bloom when I open the studio door.”"; Accessory socket = exactly **Ember** — clue: "“And keep my thimble close, warm as her hand.”"; Heart socket = **Grandma's Sewing Thimble** (Ember). Outfit record: **Apprentice's Apron**.
- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.
- **Objects in the crate (9 cards):** Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Ribbon, Brass Button, Lace Trim, Sail Thread, Grandma's Sewing Thimble. New base materials this commission: Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Ribbon, Brass Button, Lace Trim, Sail Thread.
- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.
- **Intended solution (2 weaves):** 1) Mulberry Silk + Lace Trim = Blossom Apron (RCP-001); 2) Lambswool + Grandma's Sewing Thimble = Thimble-Warm Scarf (RCP-002). Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.
- **Hints (generated):** Tier 1 — Garment socket wants exactly Bloom. Accessory socket wants exactly Ember. Only one garment and one accessory in Veloria carry exactly those colours. Tier 2 — Step 1: tailor Mulberry Silk with a trim that carries Bloom. Step 2: fold Lambswool with the keepsake (Ember). Dress the mannequin: Blossom Apron in the garment socket, Thimble-Warm Scarf in the accessory socket, Grandma's Sewing Thimble in the heart socket, then press Present Outfit. Tier 3 — Weave Mulberry Silk + Lace Trim = Blossom Apron. Weave Lambswool + Grandma's Sewing Thimble = Thimble-Warm Scarf. Place Blossom Apron + Thimble-Warm Scarf + Grandma's Sewing Thimble on the mannequin and press Present Outfit.
- **Teaching purpose / new element:** Tailor + Scarf shapes; aura chips; discovery; mannequin; Present. Grandma's margin note: Tailor a garment from one cloth and one trim. Fold a cloth with a keepsake to make an accessory.
- **Expected difficulty and time:** ~95% (guided) target first-try success (ASM); about 3:00 expected (180 s data value).
- **Psych Rationale:** Safety and confidence — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).
- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries Bloom (`ITM-051` Blossom Apron) and exactly one accessory carries Ember (`ITM-052` Thimble-Warm Scarf); both are first obtainable in this commission.

### CMS-01-03 — The Retired Pilot (EASY, standard)

- **Customer:** Captain Tavi (Recurring client — the Retired Pilot). **Intro beat:** `STB-006`; **outro beat:** `STB-007`.
- **Goal (blueprint):** Garment socket = exactly **Sky + Ember** — clue: "“Sky and ember - the cold blue above and the warm engine behind me.”"; Accessory socket = exactly **Sky** — clue: "“And something that flutters like my scarf in the wind - sky alone.”"; Heart socket = **First-Solo Wing Pin** (Sky). Outfit record: **Skybound Aviator**.
- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.
- **Objects in the crate (11 cards):** Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Ribbon, Brass Button, Lace Trim, Sail Thread, Feather Trim, Leather Cord, First-Solo Wing Pin. New base materials this commission: Feather Trim, Leather Cord.
- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.
- **Intended solution (3 weaves):** 1) Homespun Linen + Lambswool = Aviator Twill (RCP-006); 2) Aviator Twill + Leather Cord = Flight Jacket (RCP-007); 3) Feather Trim + Ribbon = Windblown Scarf (RCP-008). Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.
- **Hints (generated):** Tier 1 — Garment socket wants exactly Sky + Ember. Accessory socket wants exactly Sky. Only one garment and one accessory in Veloria carry exactly those colours. Tier 2 — Step 1: blend Homespun Linen with a cloth that carries Ember. Step 2: tailor Aviator Twill with a trim that carries Ember. Step 3: adorn Feather Trim with a trim that carries Sky. Dress the mannequin: Flight Jacket in the garment socket, Windblown Scarf in the accessory socket, First-Solo Wing Pin in the heart socket, then press Present Outfit. Tier 3 — Weave Homespun Linen + Lambswool = Aviator Twill. Weave Aviator Twill + Leather Cord = Flight Jacket. Weave Feather Trim + Ribbon = Windblown Scarf. Place Flight Jacket + Windblown Scarf + First-Solo Wing Pin on the mannequin and press Present Outfit.
- **Teaching purpose / new element:** Adorn shape (trim + trim); pair-aura accessory not yet shown. Grandma's margin note: Grandma's note: 'The linen that hung on the rooftop line and the wool warm as a stove make a cloth that remembers both.'
- **Expected difficulty and time:** ~88% target first-try success (ASM); about 4:00 expected (240 s data value).
- **Psych Rationale:** Curiosity and early mastery — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).
- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries Sky + Ember (`ITM-057` Flight Jacket) and exactly one accessory carries Sky (`ITM-058` Windblown Scarf); both are first obtainable in this commission.

### CMS-01-06 — The Lantern-Maker's Festival Cape (EASY, story)

- **Customer:** Master Odo (Client — the lantern-maker). **Intro beat:** `STB-012`; **outro beat:** `STB-013`.
- **Goal (blueprint):** Garment socket = exactly **Ember + Bloom** — clue: "“A warm hearth with a garden beside it - ember and bloom.”"; Accessory socket = exactly **Sky + Ember** — clue: "“And a spark that wants to rise into the night - ember and sky.”"; Heart socket = **First Lantern Wick** (Ember). Outfit record: **Colour-Lantern Cape**.
- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.
- **Objects in the crate (13 cards):** Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Ribbon, Brass Button, Lace Trim, Sail Thread, Feather Trim, Leather Cord, Petal Button, Pearl Button, First Lantern Wick. New base materials this commission: none (all from earlier unlocks).
- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.
- **Intended solution (3 weaves):** 1) Lambswool + Mulberry Silk = Hearth-Garden Wool (RCP-015); 2) Hearth-Garden Wool + Lace Trim = Lantern-Festival Cape (RCP-016); 3) Leather Cord + Feather Trim = Flame-Feather Charm (RCP-017). Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.
- **Hints (generated):** Tier 1 — Garment socket wants exactly Ember + Bloom. Accessory socket wants exactly Sky + Ember. Only one garment and one accessory in Veloria carry exactly those colours. Tier 2 — Step 1: blend Lambswool with a cloth that carries Bloom. Step 2: tailor Hearth-Garden Wool with a trim that carries Bloom. Step 3: adorn Leather Cord with a trim that carries Sky. Dress the mannequin: Lantern-Festival Cape in the garment socket, Flame-Feather Charm in the accessory socket, First Lantern Wick in the heart socket, then press Present Outfit. Tier 3 — Weave Lambswool + Mulberry Silk = Hearth-Garden Wool. Weave Hearth-Garden Wool + Lace Trim = Lantern-Festival Cape. Weave Leather Cord + Feather Trim = Flame-Feather Charm. Place Lantern-Festival Cape + Flame-Feather Charm + First Lantern Wick on the mannequin and press Present Outfit.
- **Teaching purpose / new element:** Story commission: pair accessory + ember+bloom garment; festival Colour Bloom. Grandma's margin note: The first festival of the season. Tonight Threadneedle Lane gets its colours back.
- **Expected difficulty and time:** ~85% target first-try success (ASM); about 4:00 expected (300 s data value).
- **Psych Rationale:** Curiosity and early mastery — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).
- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries Ember + Bloom (`ITM-066` Lantern-Festival Cape) and exactly one accessory carries Sky + Ember (`ITM-067` Flame-Feather Charm); both are first obtainable in this commission.

### CMS-02-01 — The Lonely Musician (MEDIUM, standard)

- **Customer:** Maestro Elowen (Recurring client — the Lonely Musician). **Intro beat:** `STB-016`; **outro beat:** `STB-017`.
- **Goal (blueprint):** Garment socket = exactly **Ember + Melody** — clue: "“Warm wood and singing strings - ember and melody.”"; Accessory socket = exactly **Melody** — clue: "“A sash that hums with her old tune - melody alone.”"; Heart socket = **Teacher's Violin String** (Melody). Outfit record: **Echoing Sonata**.
- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.
- **Objects in the crate (15 cards):** Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Opera Satin, Ribbon, Brass Button, Lace Trim, Sail Thread, Feather Trim, Leather Cord, Petal Button, Pearl Button, Bow Tie, Teacher's Violin String. New base materials this commission: Opera Satin, Bow Tie.
- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.
- **Intended solution (3 weaves):** 1) Opera Satin + Lambswool = Resonance Satin (RCP-018); 2) Resonance Satin + Leather Cord = Sonata Vest (RCP-019); 3) Opera Satin + Teacher's Violin String = Violin-String Sash (RCP-020). Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.
- **Hints (generated):** Tier 1 — Garment socket wants exactly Ember + Melody. Accessory socket wants exactly Melody. Only one garment and one accessory in Veloria carry exactly those colours. Tier 2 — Step 1: blend Opera Satin with a cloth that carries Ember. Step 2: tailor Resonance Satin with a trim that carries Ember. Step 3: fold Opera Satin with the keepsake (Melody). Dress the mannequin: Sonata Vest in the garment socket, Violin-String Sash in the accessory socket, Teacher's Violin String in the heart socket, then press Present Outfit. Tier 3 — Weave Opera Satin + Lambswool = Resonance Satin. Weave Resonance Satin + Leather Cord = Sonata Vest. Weave Opera Satin + Teacher's Violin String = Violin-String Sash. Place Sonata Vest + Violin-String Sash + Teacher's Violin String on the mannequin and press Present Outfit.
- **Teaching purpose / new element:** New aura Melody via RST-03 (Opera Satin, Bow Tie); Scarf accessory with the keepsake. Grandma's margin note: Melody answers to satin and to bows. The Music Room is open.
- **Expected difficulty and time:** ~78% target first-try success (ASM); about 5:30 expected (330 s data value).
- **Psych Rationale:** Competence through cross-aura blends — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).
- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries Ember + Melody (`ITM-069` Sonata Vest) and exactly one accessory carries Melody (`ITM-070` Violin-String Sash); both are first obtainable in this commission.

### CMS-02-05 — The Palace Archivist's Heritage Coat (MEDIUM, standard)

- **Customer:** Archivist Lind (Client — the palace archivist). **Intro beat:** `STB-024`; **outro beat:** `STB-025`.
- **Goal (blueprint):** Garment socket = exactly **Sky + Crown** — clue: "“Open sky over the palace - sky and crown.”"; Accessory socket = exactly **Sky + Crown** — clue: "“A royal feather pin - sky and crown.”"; Heart socket = **Palace Archive Key** (Crown). Outfit record: **Keeper of Threads**.
- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.
- **Objects in the crate (19 cards):** Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Opera Satin, Midnight Velvet, Ribbon, Brass Button, Lace Trim, Sail Thread, Feather Trim, Leather Cord, Petal Button, Pearl Button, Bow Tie, Gold Thread, Bell Button, Crest Button, Palace Archive Key. New base materials this commission: none (all from earlier unlocks).
- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.
- **Intended solution (3 weaves):** 1) Midnight Velvet + Homespun Linen = Palace-Sky Velvet (RCP-030); 2) Palace-Sky Velvet + Crest Button = Archivist's Heritage Coat (RCP-031); 3) Crest Button + Feather Trim = Palace-Feather Pin (RCP-032). Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.
- **Hints (generated):** Tier 1 — Garment socket wants exactly Sky + Crown. Accessory socket wants exactly Sky + Crown. Only one garment and one accessory in Veloria carry exactly those colours. Tier 2 — Step 1: blend Midnight Velvet with a cloth that carries Sky. Step 2: tailor Palace-Sky Velvet with a trim that carries Crown. Step 3: adorn Crest Button with a trim that carries Sky. Dress the mannequin: Archivist's Heritage Coat in the garment socket, Palace-Feather Pin in the accessory socket, Palace Archive Key in the heart socket, then press Present Outfit. Tier 3 — Weave Midnight Velvet + Homespun Linen = Palace-Sky Velvet. Weave Palace-Sky Velvet + Crest Button = Archivist's Heritage Coat. Weave Crest Button + Feather Trim = Palace-Feather Pin. Place Archivist's Heritage Coat + Palace-Feather Pin + Palace Archive Key on the mannequin and press Present Outfit.
- **Teaching purpose / new element:** Sky + Crown blend; Crest Button used as a Tailor trim. Grandma's margin note: Feather trims carry the sky; crest buttons carry the crown.
- **Expected difficulty and time:** ~68% target first-try success (ASM); about 5:30 expected (330 s data value).
- **Psych Rationale:** Competence through cross-aura blends — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).
- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries Sky + Crown (`ITM-081` Archivist's Heritage Coat) and exactly one accessory carries Sky + Crown (`ITM-082` Palace-Feather Pin); both are first obtainable in this commission.

### CMS-03-02 — The Loom Operator's Rekindled Apron (HARD, standard)

- **Customer:** Tomas (Client — Evenhem loom operator). **Intro beat:** `STB-032`; **outro beat:** `STB-033`.
- **Goal (blueprint):** Garment socket = exactly **Ember** — clue: "“Warm as my father's workshop - ember alone. Grey cloth can be rekindled by a colour.”"; Accessory socket = exactly **Ember + Bloom** — clue: "“And a bit of my mum's window-box - ember and bloom.”"; Heart socket = **Father's Workshop Brass Tag** (Ember). Outfit record: **Workshop Rekindled**.
- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.
- **Objects in the crate (24 cards):** Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Opera Satin, Midnight Velvet, Tinker's Twill, Standard-Issue Flannel, Ribbon, Brass Button, Lace Trim, Sail Thread, Feather Trim, Leather Cord, Petal Button, Pearl Button, Bow Tie, Gold Thread, Bell Button, Crest Button, Copper Wire, Gear Button, Standard-Issue Grey Thread, Father's Workshop Brass Tag. New base materials this commission: none (all from earlier unlocks).
- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.
- **Intended solution (2 weaves):** 1) Standard-Issue Flannel + Brass Button = Rekindled Work Apron (RCP-039); 2) Leather Cord + Petal Button = Window-Box Charm (RCP-040). Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.
- **Hints (generated):** Tier 1 — Garment socket wants exactly Ember. Accessory socket wants exactly Ember + Bloom. Only one garment and one accessory in Veloria carry exactly those colours. Tier 2 — Step 1: tailor Standard-Issue Flannel with a trim that carries Ember. Step 2: adorn Leather Cord with a trim that carries Bloom. Dress the mannequin: Rekindled Work Apron in the garment socket, Window-Box Charm in the accessory socket, Father's Workshop Brass Tag in the heart socket, then press Present Outfit. Tier 3 — Weave Standard-Issue Flannel + Brass Button = Rekindled Work Apron. Weave Leather Cord + Petal Button = Window-Box Charm. Place Rekindled Work Apron + Window-Box Charm + Father's Workshop Brass Tag on the mannequin and press Present Outfit.
- **Teaching purpose / new element:** Grey rekindle: grey cloth + aura trim = single-aura garment (EMBER). Grandma's margin note: Grey cloth has no aura. Pair it with ONE aura and the result takes that aura - grey becomes a canvas.
- **Expected difficulty and time:** ~78% target first-try success (ASM); about 7:00 expected (420 s data value).
- **Psych Rationale:** Meaning and application (grey rekindle) — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).
- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries Ember (`ITM-089` Rekindled Work Apron) and exactly one accessory carries Ember + Bloom (`ITM-090` Window-Box Charm); both are first obtainable in this commission.

### CMS-04-03 — The Lightkeeper's Storm Coat (EXPERT, standard)

- **Customer:** Keeper Juna (Client — the North Light lightkeeper). **Intro beat:** `STB-048`; **outro beat:** `STB-049`.
- **Goal (blueprint):** Garment socket = exactly **Tide + Spark** — clue: "“Storm waves lit by lightning - tide and spark.”"; Accessory socket = exactly **Sky + Spark** — clue: "“A weather-vane pin of feather and gear - sky and spark.”"; Heart socket = **Lightning Rod Tip** (Spark). Outfit record: **Storm-Light Keeper**.
- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.
- **Objects in the crate (27 cards):** Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Opera Satin, Midnight Velvet, Tinker's Twill, Standard-Issue Flannel, Firefly Tulle, Ribbon, Brass Button, Lace Trim, Sail Thread, Feather Trim, Leather Cord, Petal Button, Pearl Button, Bow Tie, Gold Thread, Bell Button, Crest Button, Copper Wire, Gear Button, Standard-Issue Grey Thread, Heirloom Lace, Star Sequins, Lightning Rod Tip. New base materials this commission: none (all from earlier unlocks).
- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.
- **Intended solution (3 weaves):** 1) Tinker's Twill + Sailcloth = Storm-Spark Twill (RCP-058); 2) Storm-Spark Twill + Star Sequins = Lightkeeper's Storm Coat (RCP-059); 3) Feather Trim + Gear Button = Storm-Vane Pin (RCP-060). Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.
- **Hints (generated):** Tier 1 — Garment socket wants exactly Tide + Spark. Accessory socket wants exactly Sky + Spark. Only one garment and one accessory in Veloria carry exactly those colours. Tier 2 — Step 1: blend Tinker's Twill with a cloth that carries Tide. Step 2: tailor Storm-Spark Twill with a trim that carries Spark. Step 3: adorn Feather Trim with a trim that carries Spark. Dress the mannequin: Lightkeeper's Storm Coat in the garment socket, Storm-Vane Pin in the accessory socket, Lightning Rod Tip in the heart socket, then press Present Outfit. Tier 3 — Weave Tinker's Twill + Sailcloth = Storm-Spark Twill. Weave Storm-Spark Twill + Star Sequins = Lightkeeper's Storm Coat. Weave Feather Trim + Gear Button = Storm-Vane Pin. Place Lightkeeper's Storm Coat + Storm-Vane Pin + Lightning Rod Tip on the mannequin and press Present Outfit.
- **Teaching purpose / new element:** Tide + Spark blend with Star Sequins (R7 trim); Sky + Spark accessory with Feather + Gear. Grandma's margin note: Star sequins are spark. Tailor them onto a tide-and-spark cloth.
- **Expected difficulty and time:** ~50% target first-try success (ASM); about 8:30 expected (510 s data value).
- **Psych Rationale:** Mastery, empathy and closure — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).
- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries Tide + Spark (`ITM-109` Lightkeeper's Storm Coat) and exactly one accessory carries Sky + Spark (`ITM-110` Storm-Vane Pin); both are first obtainable in this commission.

### CMS-04-06 — The Forgotten Queen's Childhood Dress (EXPERT, story)

- **Customer:** Queen Isolde (Recurring client — the Forgotten Queen). **Intro beat:** `STB-054`; **outro beat:** `STB-055`.
- **Goal (blueprint):** Garment socket = exactly **Bloom + Crown** — clue: "“A crown of flowers - bloom and crown.”"; Accessory socket = exactly **Bloom + Crown** — clue: "“The ribbon that held my flower crown - bloom and crown.”"; Heart socket = **Childhood Flower Crown** (Bloom). Outfit record: **The Flower-Crown Dress**.
- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.
- **Objects in the crate (27 cards):** Homespun Linen, Lambswool, Mulberry Silk, Sailcloth, Opera Satin, Midnight Velvet, Tinker's Twill, Standard-Issue Flannel, Firefly Tulle, Ribbon, Brass Button, Lace Trim, Sail Thread, Feather Trim, Leather Cord, Petal Button, Pearl Button, Bow Tie, Gold Thread, Bell Button, Crest Button, Copper Wire, Gear Button, Standard-Issue Grey Thread, Heirloom Lace, Star Sequins, Childhood Flower Crown. New base materials this commission: none (all from earlier unlocks).
- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.
- **Intended solution (3 weaves):** 1) Midnight Velvet + Firefly Tulle = Coronation Garden Velvet (RCP-067); 2) Coronation Garden Velvet + Heirloom Lace = Little Isolde's Flower-Crown Dress (RCP-068); 3) Heirloom Lace + Petal Button = Heirloom-Petal Ribbon (RCP-069). Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.
- **Hints (generated):** Tier 1 — Garment socket wants exactly Bloom + Crown. Accessory socket wants exactly Bloom + Crown. Only one garment and one accessory in Veloria carry exactly those colours. Tier 2 — Step 1: blend Midnight Velvet with a cloth that carries Bloom. Step 2: tailor Coronation Garden Velvet with a trim that carries Crown. Step 3: adorn Heirloom Lace with a trim that carries Bloom. Dress the mannequin: Little Isolde's Flower-Crown Dress in the garment socket, Heirloom-Petal Ribbon in the accessory socket, Childhood Flower Crown in the heart socket, then press Present Outfit. Tier 3 — Weave Midnight Velvet + Firefly Tulle = Coronation Garden Velvet. Weave Coronation Garden Velvet + Heirloom Lace = Little Isolde's Flower-Crown Dress. Weave Heirloom Lace + Petal Button = Heirloom-Petal Ribbon. Place Little Isolde's Flower-Crown Dress + Heirloom-Petal Ribbon + Childhood Flower Crown on the mannequin and press Present Outfit.
- **Teaching purpose / new element:** Story finale: Bloom + Crown blend from Midnight Velvet + Firefly Tulle, Heirloom Lace tailor, Heirloom Lace + Petal Button ribbon. Grandma's margin note: This is the dress Odette made first. The whole Last Collection is waiting for it.
- **Expected difficulty and time:** ~52% target first-try success (ASM); about 8:30 expected (570 s data value).
- **Psych Rationale:** Mastery, empathy and closure — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).
- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries Bloom + Crown (`ITM-118` Little Isolde's Flower-Crown Dress) and exactly one accessory carries Bloom + Crown (`ITM-119` Heirloom-Petal Ribbon); both are first obtainable in this commission.

## 5. Content pipeline

- **Authoring:** commissions are authored as rows in `tools/fsm_data.py` (single source of truth) and exported to `data/catalog.json` / `data/commissions.json` by `tools/build_data.py`. A designer adding a commission adds: a keepsake, 2 recipes (garment, accessory) plus an optional blend recipe, an outfit, a customer brief and clues, and sets the next restoration unlock if needed.
- **Validation:** `python tools/verify_game_data.py` runs the solver/fixpoint reachability check (simulates all 24 commissions in order on a pure rules model and replays every canonical path) and the Weave Law invariant. In Unity, `GAME-CONTENT-21` runs the same checks at import; a PlayMode replay test (`TC-GP-024`) confirms the runtime matches the JSON.
- **Human play check:** every commission is played once on a phone and once on desktop before content lock; acceptance: intended solution completes; hints match; no soft response is mandatory; time within ±25% of the expected value (`ASM`).
- **Rejection criteria:** unsolvable target; aura requirement duplicated elsewhere in the catalog; ingredient not unlocked at the commission; hint mismatch; path length > 4 weaves; duplicated teaching idea with the previous commission; breaching the two-aura cap.
- **Production rate (ASM):** about 3 commissions per designer-week once the grammar is stable (data authoring + validation + play check).
- **Versioning and rollback:** content JSON carries a schema version (`fsm-commission/1`, `fsm-catalog/1`); a bad content package can be rolled back by restoring the previous JSON and ScriptableObject set in the same build (no remote content delivery exists in this premium title).
- **Quality bar for release:** 24/24 commissions pass `verify_game_data.py`; 8/8 samples played by a human; 0 hint mismatches; 0 unreachable targets; 0 platform or accessibility defects on the sample set.

## 6. Post-launch content

`N/A — premium one-time title with no live-ops plan (`monetization` and `retention` modules are NOT APPLICABLE). A future paid expansion, if ever commissioned, would be scoped as a new chapter (6 commissions, 1 new aura, 1 restoration) and must re-run this pipeline; it is not part of this plan (see `release-legal.md` cut list).`

## 7. Acceptance checklist

- [x] Every commission has an ID, tier, type, intended solution and badge/Spark thresholds (no stars by design).
- [x] Every launch commission passes the automated solver/replay (`tools/verify_game_data.py` PASS, 24/24) or a documented manual check (pending in Unity).
- [x] The 8 sample commissions are specified in full (§4).
- [x] Every hint line matches the commission's canonical solution (generated from it).
- [x] The difficulty curve shows sawtooth ramps and relief commissions (§2).
- [x] No commission requires a paid hint or purchase (hints are free and unlimited; no purchases exist).
- [x] Every commission is no-fail; there is no timed or lives content.
- [x] Target duration values are `ASM` and will be validated in playtest within ±25%.
- [x] All commissions are checked for solvability, soft locks and broken data (`tools/verify_game_data.py`).

**Compliance note:** all tables in §2 and §4 are generated from `data/commissions.json`, so IDs, auras, solutions, hints and times are identical everywhere in the package.

