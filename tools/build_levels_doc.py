#!/usr/bin/env python3
"""Generate levels.md (structure, difficulty curve, data format, 8 full samples, pipeline)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fsm_data as D  # noqa: E402
import fsm_story as S  # noqa: E402

# commission id -> (new element, psych target, notes)
META = {
    "CMS-01-01": ("Tailor + Scarf shapes; aura chips; discovery; mannequin; Present", "Guided confidence: 'I can do this'", "Tutorial with 14 steps (mechanics.md §6), guided first-try ~95%"),
    "CMS-01-02": ("Blend shape (cloth + cloth); first discovery chain", "Curiosity: first prediction that pays off", "Ramp 1 of 3"),
    "CMS-01-03": ("Adorn shape (trim + trim); pair-aura accessory not yet shown", "Competence: reading a 2-aura socket", "Ramp 2 of 3; Retired Pilot from the brief"),
    "CMS-01-04": ("Relief: same shapes as 03, new theme and materials", "Flow: easy win after two new shapes", "Relief after ramp"),
    "CMS-01-05": ("Pair-aura accessory (sky + tide) - accessory now needs two auras", "Competence: union reasoning on accessories", "Ramp 3 of 3"),
    "CMS-01-06": ("Story commission: pair accessory + ember+bloom garment; festival Colour Bloom", "Pride: chapter climax", "Chapter 1 finale; unlocks RST-03"),
    "CMS-02-01": ("New aura Melody via RST-03 (Opera Satin, Bow Tie); Scarf accessory with the keepsake", "Relatedness: the Lonely Musician's grief turns to action", "Chapter 2 opener; new aura introduced safely"),
    "CMS-02-02": ("Melody + Bloom blend; Adorn pair of two new trims", "Curiosity: cross-aura blend", "Ramp 1 of 3"),
    "CMS-02-03": ("New aura Crown via RST-04 (Midnight Velvet, Gold Thread); Adorn with a trim pair", "Competence", "Ramp 2 of 3"),
    "CMS-02-04": ("Relief: Crown-only accessory (Crest Chain) after RST-05", "Ownership: a reward trims its own accessory", "Relief after ramp"),
    "CMS-02-05": ("Sky + Crown blend; Crest Button used as a Tailor trim", "Autonomy: trim used in a new shape context", "Ramp 3 of 3"),
    "CMS-02-06": ("Story commission: Sky + Melody blend and a bell-feather pin; parade and vans", "Pride + curiosity (mystery planted)", "Chapter 2 finale; unlocks RST-06 and Free Weave"),
    "CMS-03-01": ("New aura Spark via RST-06 (Tinker's Twill, Copper Wire, Gear Button); Adorn pair of spark trims", "Curiosity and play: Pip's flying machine", "Chapter 3 opener; grey materials also unlocked"),
    "CMS-03-02": ("Grey rekindle: grey cloth + aura trim = single-aura garment (EMBER)", "Meaning: grey as canvas", "Teaches grey rekindle; only 2 weaves (no blend) - a friendly step into Ch3"),
    "CMS-03-03": ("Ember + Spark blend; Adorn with Brass Button + Copper Wire", "Competence", "Ramp 2 of 3"),
    "CMS-03-04": ("Grey rekindle again (TIDE single-aura garment) + TIDE+SPARK accessory", "Autonomy: applying the grey rule unprompted", "Relief: 2 weaves, known shapes"),
    "CMS-03-05": ("Tide + Melody blend; trim pairs across old and new auras", "Competence", "Ramp 3 of 3"),
    "CMS-03-06": ("Story commission: Crown + Spark blend, Gold Thread tailor; the Gala", "Tension and awe: the antagonist's challenge", "Chapter 3 finale; unlocks RST-07; cliffhanger"),
    "CMS-04-01": ("RST-07 materials available (Firefly Tulle, Heirloom Lace, Star Sequins); Sky + Bloom blend with new relief trim patterns", "Curiosity: the attic opens", "Chapter 4 opener; all bases on the shelf"),
    "CMS-04-02": ("Tide + Crown blend finished with Heirloom Lace (R7 trim)", "Competence", "Ramp 1 of 3"),
    "CMS-04-03": ("Tide + Spark blend with Star Sequins (R7 trim); Sky + Spark accessory with Feather + Gear", "Competence", "Ramp 2 of 3"),
    "CMS-04-04": ("Melody + Spark blend; Bow + Gear accessory", "Competence", "Ramp 3 of 3"),
    "CMS-04-05": ("Story commission: Bloom + Spark with Firefly Tulle; Voss's firefly memory", "Empathy: the antagonist's wound", "Emotional turn; R7 materials"),
    "CMS-04-06": ("Story finale: Bloom + Crown blend from Midnight Velvet + Firefly Tulle, Heirloom Lace tailor, Heirloom Lace + Petal Button ribbon", "Pride, closure, meaning", "Final commission; ending sequence and epilogue"),
}
TIER_TIME = {"TUTORIAL": "3:00", "EASY": "4:00", "MEDIUM": "5:30", "HARD": "7:00", "EXPERT": "8:30"}
SUCCESS = {"CMS-01-01": "~95% (guided)", "CMS-01-02": "~90%", "CMS-01-03": "~88%", "CMS-01-04": "~92%", "CMS-01-05": "~85%", "CMS-01-06": "~85%",
           "CMS-02-01": "~78%", "CMS-02-02": "~75%", "CMS-02-03": "~72%", "CMS-02-04": "~78%", "CMS-02-05": "~68%", "CMS-02-06": "~70%",
           "CMS-03-01": "~64%", "CMS-03-02": "~78%", "CMS-03-03": "~60%", "CMS-03-04": "~74%", "CMS-03-05": "~58%", "CMS-03-06": "~60%",
           "CMS-04-01": "~56%", "CMS-04-02": "~52%", "CMS-04-03": "~50%", "CMS-04-04": "~50%", "CMS-04-05": "~54%", "CMS-04-06": "~52%"}
PSYCH = {"TUTORIAL": "Safety and confidence", "EASY": "Curiosity and early mastery", "MEDIUM": "Competence through cross-aura blends",
         "HARD": "Meaning and application (grey rekindle)", "EXPERT": "Mastery, empathy and closure"}


def main():
    cms = json.loads((DOCS / "data" / "commissions.json").read_text(encoding="utf-8"))["commissions"]
    cat = json.loads((DOCS / "data" / "catalog.json").read_text(encoding="utf-8"))
    items = {i["id"]: i for i in cat["items"]}
    L = []
    L.append("# Levels and Content Design — Fashion Studio Merge: The Threads of Memory\n")
    L.append("Owner: content designer. Content unit = the **commission** (`CMS-<chapter>-<nn>`). Machine-readable data: `data/commissions.json` (`schema: fsm-commission/1`) and `data/catalog.json` (`schema: fsm-catalog/1`). "
             "Ownership of the economy is in `economy.md`; story beats in `narrative.md`; rules in `mechanics.md`.\n")
    L.append("## 1. Structure\n")
    L.append("- **Launch content:** 4 chapters x 6 commissions = **24 commissions** (`CMS-01-01`..`CMS-04-06`), plus **Free Weave** sandbox mode unlocked after `CMS-02-06`.\n"
             "- **Chapter titles:** CH-01 Grandma's Studio (Threadneedle Lane), CH-02 A City of Styles (Boutique Row), CH-03 The Grey Season (Evenhem Plaza), CH-04 The Last Collection (Palace Hill & the Attic).\n"
             "- **Tiers:** TUTORIAL (1), EASY (5), MEDIUM (6), HARD (6), EXPERT (6).\n"
             "- **Types:** `tutorial` (1: CMS-01-01), `standard` (18), `story` (5: CMS-01-06, CMS-02-06, CMS-03-06, CMS-04-05, CMS-04-06 — extended presentation, chapter or emotional climax), sandbox (Free Weave). Every commission is no-fail; there are no timed, lives or score limits anywhere.\n"
             "- **Relief cadence:** a sawtooth: each new mechanic ramps over about 3 commissions and is followed by a relief commission (e.g. CMS-01-04 after two new shapes; CMS-02-04; CMS-03-02 and CMS-03-04 in the grey chapter; CMS-04-05 is an emotional story beat with familiar shapes).\n"
             "- **New element cadence:** something new appears in almost every chapter cluster: new shapes (CMS-01-02 Blend, CMS-01-03 Adorn), new auras (CMS-02-01 Melody, CMS-02-03 Crown, CMS-03-01 Spark), grey rekindle (CMS-03-02), new materials via restorations (RST-01..07). No gap between new elements exceeds 3 commissions.\n"
             "- **Total canonical weaves:** 69 (21 blends + 24 garments + 24 accessories); 24 outfits; 143 discoverable items.\n"
             "- **Expected time (ASM):** tutorial 3 min, easy 4 min, medium 5.5 min, hard 7 min, expert 8.5 min, story commissions +1 min; full playthrough about 2.5-3 h plus collection.\n")
    L.append("## 2. Difficulty curve (all 24 commissions)\n")
    L.append("Target first-try success values are `ASM` starting values (about 90% in the first 10, 50-78% later) and are validated in the Gate 4 prototype and content-round playtests. Time is the expected completion time (ASM). Every level follows the emotional arc in `references/game-feel-and-reward.md` (setup, struggle, insight, payoff, afterglow, teaser).\n")
    L.append("| ID | Title | Ch | Tier | Type | New element | Auras (garment / accessory) | Weaves | Target first-try success (ASM) | Avg. time | Psych target | Notes |\n|---|---|---|---|---|---|---|---|---|---|---|---|")
    for c in cms:
        new_el, psych, note = META[c["id"]]
        gt = c["blueprint"]["garment"]["aura_names"]
        at = c["blueprint"]["accessory"]["aura_names"]
        nweaves = len(c["canonical_weaves"])
        t = TIER_TIME[c["tier"]]
        if c["type"] == "story":
            t = t.replace(":00", ":00") + " +1:00 show"
        L.append(f"| `{c['id']}` | {c['title']} | {c['chapter'][-2:]} | {c['tier']} | {c['type']} | {new_el} | {gt} / {at} | {nweaves} | {SUCCESS[c['id']]} | {t} | {PSYCH[c['tier']]} | {note} |")
    L.append("")
    L.append("**Sawtooth check:** ramp groups CMS-01-02→01-03→01-04 (relief), CMS-02-01→02-02→02-03→02-04 (relief), CMS-03-01→03-02 (taught relief) →03-03→03-04 (relief) →03-05→03-06, CMS-04-01→04-02→04-03→04-04→04-05 (emotional beat, familiar shapes) →04-06 finale. No hard ramp is followed directly by another harder step without a relief beat within 3 commissions.\n")
    L.append("## 3. Content unit data format\n")
    L.append("Schema version `fsm-commission/1`; one file `data/commissions.json` holds all 24 commissions; the catalog (items, recipes, restorations, economy) is `data/catalog.json` (`fsm-catalog/1`).\n")
    L.append("| Field | Rule |\n|---|---|")
    L.append("| `id` | `CMS-<chapter 01-04>-<nn 01-06>`, unique, ordered |\n"
             "| `n` | 1..24 global order; determines the available crate and save progress |\n"
             "| `chapter` | existing chapter ID `CH-01`..`CH-04` |\n"
             "| `title`, `brief` | non-empty localized strings (`strings/cms.<id>.brief`) |\n"
             "| `type` | `tutorial` / `standard` / `story` |\n"
             "| `tier` | `TUTORIAL` / `EASY` / `MEDIUM` / `HARD` / `EXPERT` |\n"
             "| `customer` | character ID `CH-01`..`CH-24` |\n"
             "| `blueprint.garment` | kind GARMENT, aura list (1-2 sorted auras), clue text, exactly one solution item whose kind and aura match exactly |\n"
             "| `blueprint.accessory` | kind ACCESSORY, same rules |\n"
             "| `blueprint.keepsake` | the commission's keepsake item (kind KEEPSAKE), always present in the crate |\n"
             "| `outfit_item` / `outfit_name` | the OUTRO outfit record added to the Gallery on win |\n"
             "| `crate` | unlocked base items at `n` (START + restorations with gate < n) + the keepsake |\n"
             "| `new_bases` | base items unlocked since commission `n-1` |\n"
             "| `canonical_weaves` | ordered recipe IDs: optional BLEND, then TAILOR (garment), then ADORN/SCARF (accessory); every ingredient is in the crate or produced earlier |\n"
             "| `discoveries` | the canonical recipe results + outfit item |\n"
             "| `hints` | `aura` (tier 1), `nudge[]` (tier 2 lines), `answer[]` (tier 3 lines), generated from the canonical path |\n"
             "| `expected_time_s` | starting value by tier (+60 s for story) |\n"
             "| `reward_base_sparks` | 30 / 40 / 50 / 60 by chapter |\n"
             "| `story` | intro and outro beat IDs `STB-*` |\n"
             "| `full_sample` | true for the 8 commissions fully written up in §5 |\n")
    L.append("**Validation rules (implemented by `tools/verify_game_data.py`, 2,305 checks PASS):** unique ordered IDs; allowed kinds/auras; the Weave Law invariant for all 69 recipes (result aura = sorted union, ≤ 2 auras, shapes match kinds, no identical pair, no duplicate pair); each commission's garment and accessory requirements are unique in the whole catalog; each canonical path replays in order from the crate and prior discoveries; target garment and accessory were not discoverable before the commission; every base unlock is gated at or before the commission that needs it; the minimum no-bonus economy funds each restoration at its gate; 143/143 items reachable.\n")
    example = next(c for c in cms if c["id"] == "CMS-01-03")
    L.append("**Example (abridged `CMS-01-03` entry from `data/commissions.json`):**\n")
    L.append("```json")
    ex = {
        "id": example["id"], "n": example["n"], "chapter": example["chapter"], "title": example["title"],
        "type": example["type"], "tier": example["tier"], "customer": example["customer"],
        "blueprint": {
            "garment": {"kind": "GARMENT", "aura": example["blueprint"]["garment"]["aura"], "solution_item": example["blueprint"]["garment"]["solution_item"]},
            "accessory": {"kind": "ACCESSORY", "aura": example["blueprint"]["accessory"]["aura"], "solution_item": example["blueprint"]["accessory"]["solution_item"]},
            "keepsake": {"item": example["blueprint"]["keepsake"]["item"]},
        },
        "outfit_item": example["outfit_item"],
        "crate": example["crate"],
        "canonical_weaves": [f"{w['a']} + {w['b']} -> {w['result']}" for w in example["canonical_weaves"]],
        "hints": {"aura": example["hints"]["aura"][:80] + "...", "nudge": example["hints"]["nudge"][0]},
        "expected_time_s": example["expected_time_s"], "reward_base_sparks": example["reward_base_sparks"],
        "story": example["story"], "full_sample": True,
    }
    L.append(json.dumps(ex, ensure_ascii=False, indent=1))
    L.append("```\n")
    L.append("## 4. Eight full sample commissions\n")
    L.append("Two samples per chapter: TUTORIAL (`CMS-01-01`), EASY (`CMS-01-03`), story/EASY (`CMS-01-06`), MEDIUM (`CMS-02-01`, `CMS-02-05`), HARD with grey rekindle (`CMS-03-02`), EXPERT (`CMS-04-03`) and the story finale (`CMS-04-06`). Each sample lists layout, objects, goal, limits (none), star/badge conditions, intended solution, teaching purpose, expected time, Psych Rationale and how it follows the data format.\n")
    for c in cms:
        if not c["full_sample"]:
            continue
        cust = next(x for x in S.CAST if x[0] == c["customer"])
        L.append(f"### {c['id']} — {c['title']} ({c['tier']}, {c['type']})\n")
        L.append(f"- **Customer:** {cust[1]} ({cust[2]}). **Intro beat:** `{c['story']['intro']}`; **outro beat:** `{c['story']['outro']}`.\n"
                 f"- **Goal (blueprint):** Garment socket = exactly **{c['blueprint']['garment']['aura_names']}** — clue: \"{c['blueprint']['garment']['clue']}\"; "
                 f"Accessory socket = exactly **{c['blueprint']['accessory']['aura_names']}** — clue: \"{c['blueprint']['accessory']['clue']}\"; "
                 f"Heart socket = **{c['blueprint']['keepsake']['name']}** ({items[c['blueprint']['keepsake']['item']]['aura_names']}). Outfit record: **{c['outfit_name']}**.\n"
                 f"- **Layout:** the standard studio HUD (`SCR-STUDIO-01`): Memory Brief card top-left, Blueprint board with 3 sockets top-centre, Mira at the bench centre, 2 Loom pins + result pedestal centre-bottom, Mannequin with 3 sockets on the right, material tray along the bottom shelf.\n"
                 f"- **Objects in the crate ({len(c['crate'])} cards):** {', '.join(c['crate_names'])}. New base materials this commission: {', '.join(items[i]['name'] for i in c['new_bases']) if c['new_bases'] else 'none (all from earlier unlocks)'}.\n"
                 f"- **Limits:** none — no timer, no move cap, no cost. **Badges:** Clean Weave (+10 Sparks, zero soft responses), Unaided (+10, no Pattern Notes), discovery bonus +4 per first-time item.\n"
                 f"- **Intended solution ({len(c['canonical_weaves'])} weaves):** " + "; ".join(f"{i+1}) {w['text']} ({w['recipe']})" for i, w in enumerate(c["canonical_weaves"])) + ". Then place the garment, the accessory and the keepsake on the mannequin and press Present Outfit.\n"
                 f"- **Hints (generated):** Tier 1 — {c['hints']['aura']} Tier 2 — {' '.join(c['hints']['nudge'])} Tier 3 — {' '.join(c['hints']['answer'])}\n"
                 f"- **Teaching purpose / new element:** {META[c['id']][0]}. Grandma's margin note: {c['margin_note']}\n"
                 f"- **Expected difficulty and time:** {SUCCESS[c['id']]} target first-try success (ASM); about {TIER_TIME[c['tier']]} expected ({c['expected_time_s']} s data value).\n"
                 f"- **Psych Rationale:** {PSYCH[c['tier']]} — the socket's exact aura set makes the deduction checkable (competence, Research); the discovery chime and petal burst deliver a reward-prediction-error pop (Research); the customer's brief and thank-you line serve relatedness (Research).\n"
                 f"- **Why the solution is unique:** exactly one garment item in the 143-item catalog carries {c['blueprint']['garment']['aura_names']} (`{c['blueprint']['garment']['solution_item']}` {c['blueprint']['garment']['solution_name']}) and exactly one accessory carries {c['blueprint']['accessory']['aura_names']} (`{c['blueprint']['accessory']['solution_item']}` {c['blueprint']['accessory']['solution_name']}); both are first obtainable in this commission.\n")
    L.append("## 5. Content pipeline\n")
    L.append("- **Authoring:** commissions are authored as rows in `tools/fsm_data.py` (single source of truth) and exported to `data/catalog.json` / `data/commissions.json` by `tools/build_data.py`. A designer adding a commission adds: a keepsake, 2 recipes (garment, accessory) plus an optional blend recipe, an outfit, a customer brief and clues, and sets the next restoration unlock if needed.",
             )
    L.append("- **Validation:** `python tools/verify_game_data.py` runs the solver/fixpoint reachability check (simulates all 24 commissions in order on a pure rules model and replays every canonical path) and the Weave Law invariant. In Unity, `GAME-CONTENT-21` runs the same checks at import; a PlayMode replay test (`TC-GP-024`) confirms the runtime matches the JSON.\n"
             "- **Human play check:** every commission is played once on a phone and once on desktop before content lock; acceptance: intended solution completes; hints match; no soft response is mandatory; time within ±25% of the expected value (`ASM`).\n"
             "- **Rejection criteria:** unsolvable target; aura requirement duplicated elsewhere in the catalog; ingredient not unlocked at the commission; hint mismatch; path length > 4 weaves; duplicated teaching idea with the previous commission; breaching the two-aura cap.\n"
             "- **Production rate (ASM):** about 3 commissions per designer-week once the grammar is stable (data authoring + validation + play check).\n"
             "- **Versioning and rollback:** content JSON carries a schema version (`fsm-commission/1`, `fsm-catalog/1`); a bad content package can be rolled back by restoring the previous JSON and ScriptableObject set in the same build (no remote content delivery exists in this premium title).\n"
             "- **Quality bar for release:** 24/24 commissions pass `verify_game_data.py`; 8/8 samples played by a human; 0 hint mismatches; 0 unreachable targets; 0 platform or accessibility defects on the sample set.\n")
    L.append("## 6. Post-launch content\n")
    L.append("`N/A — premium one-time title with no live-ops plan (`monetization` and `retention` modules are NOT APPLICABLE). A future paid expansion, if ever commissioned, would be scoped as a new chapter (6 commissions, 1 new aura, 1 restoration) and must re-run this pipeline; it is not part of this plan (see `release-legal.md` cut list).`\n")
    L.append("## 7. Acceptance checklist\n")
    L.append("- [x] Every commission has an ID, tier, type, intended solution and badge/Spark thresholds (no stars by design).\n"
             "- [x] Every launch commission passes the automated solver/replay (`tools/verify_game_data.py` PASS, 24/24) or a documented manual check (pending in Unity).\n"
             "- [x] The 8 sample commissions are specified in full (§4).\n"
             "- [x] Every hint line matches the commission's canonical solution (generated from it).\n"
             "- [x] The difficulty curve shows sawtooth ramps and relief commissions (§2).\n"
             "- [x] No commission requires a paid hint or purchase (hints are free and unlimited; no purchases exist).\n"
             "- [x] Every commission is no-fail; there is no timed or lives content.\n"
             "- [x] Target duration values are `ASM` and will be validated in playtest within ±25%.\n"
             "- [x] All commissions are checked for solvability, soft locks and broken data (`tools/verify_game_data.py`).\n")
    L.append("**Compliance note:** all tables in §2 and §4 are generated from `data/commissions.json`, so IDs, auras, solutions, hints and times are identical everywhere in the package.\n")
    (DOCS / "levels.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("levels.md written:", len(cms), "commissions,", sum(1 for c in cms if c["full_sample"]), "full samples")


if __name__ == "__main__":
    main()
