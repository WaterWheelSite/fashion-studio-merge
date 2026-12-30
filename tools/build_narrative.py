#!/usr/bin/env python3
"""Generate narrative.md from fsm_story.py and fsm_data.py."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fsm_data as D  # noqa: E402
import fsm_story as S  # noqa: E402

DATE = D.DATE


def esc(x):
    return str(x).replace("|", "/").replace("\n", " ").strip()


def screen_of(kind):
    return {"chapter_open": "SCR-STORY-01 (chapter opener)", "cms_open": "SCR-BRIEF-01 (commission brief)",
            "cms_close": "SCR-RESULT-01 (result afterglow)", "chapter_close": "SCR-STORY-01 (chapter closer)",
            "finale": "SCR-PRESENT-01 / SCR-STORY-01 (finale)", "epilogue": "SCR-STORY-01 (epilogue)"}[kind]


def difficulty_of(stb):
    loc = stb[2]
    for c in D.COMMISSION_DATA:
        if loc.startswith(c["id"]):
            return f"{c['id']} {c['tier']}"
    if loc.startswith("CH-01"):
        return "CH-01 opener/closer"
    if loc.startswith("CH-02"):
        return "CH-02 opener/closer"
    if loc.startswith("CH-03"):
        return "CH-03 opener/closer"
    return "CH-04 finale"


def main():
    L = []
    L.append("# Narrative and World — Fashion Studio Merge: The Threads of Memory\n")
    L.append(f"Owner: narrative designer. Story data (cast, 57 beats, mystery boxes) lives in `tools/fsm_story.py`; this document is generated from it on {DATE} by `tools/build_narrative.py`, so every beat text matches the data exactly. Delivery anchors: commission briefs (`SCR-BRIEF-01`), results (`SCR-RESULT-01`), Memory Pages (`SCR-STORY-01`) and the presentation (`SCR-PRESENT-01`).\n")
    L.append("## 1. Premise, role, tone and world rules\n")
    L.append("- **Premise:** In the city of Veloria people once dressed their memories. Apprentice designer **Mira** inherits her grandmother Odette's abandoned attic studio on Threadneedle Lane and discovers that she can **weave**: two ordinary fashion items combine into an unexpected new cloth, accessory or garment, and the piece carries the **aura colours** of both ingredients. Odette was the last **Memory Weaver**. Ten years ago the **Grey Season** began draining colour and individuality from the city, and the **Evenhem Company** replaced unique wardrobes with identical grey \"Standard Issue\" coats. Mira rebuilds the studio, fulfils commissions that return people's memories, uncovers who is behind the Grey Season, and finally wakes Odette's **Last Collection** — a wardrobe holding a generation's memories — with the one missing dress: a forgotten queen's childhood flower-crown dress.\n"
             "- **Player role:** Mira, 19, apprentice designer; the player is the weaver, not a fighter. Every conflict is solved by understanding someone's memory and making something for them.\n"
             "- **Tone:** warm, gentle, a little funny, hopeful; never scary, never grim, never shaming. Villains are people who mistook sameness for kindness.\n"
             "- **World rules:** (1) Every garment woven with a memory can carry an **aura** — Sky (flight, freedom), Ember (warmth, home), Bloom (youth, garden, play), Tide (journey, sea), Melody (music, sound-memory), Crown (heritage, ceremony), Spark (invention, curiosity). (2) The **Weave Law**: two different items of matching shape combine, and the result carries the union of their auras, never more than two. (3) **Grey** cloth and thread carry no aura: they are blank, not evil, and one coloured thread **rekindles** them. (4) **Keepsakes** are memory impressions that can be woven or pinned into the heart of an outfit. (5) **The Grey Loom** in the Evenhem tower is an old Memory Loom turned backwards to un-weave colour; it cannot be destroyed, only remembered and re-aimed toward choice.\n"
             "- **Narrative delivery:** brief two-line Memory Page beats at chapter boundaries (`STB` chapter opens/closes and finale), a one-beat brief intro and thank-you outro per commission, and the presentation reveal. **Every beat can be skipped** and replayed from Story Replay (`SCR-STORYREPLAY-01`); no beat exceeds two short lines.\n"
             "- **Gameplay carries the story:** each completed commission restores colour to a district; each restored room (RST-01..07) appears in the studio backdrop; the map district plates turn from muted to full colour as their six commissions complete; the ending sequence shows all 24 outfits on dress forms.\n")
    L.append("## 2. Cast\n")
    L.append("### 2.1 Main cast (7 recurring characters)\n")
    L.append("| Character ID | Name | Role / function | Want / flaw / change | Personality | Visual description | Signature behaviour | Signature sound |\n|---|---|---|---|---|---|---|---|")
    for c in S.CAST:
        if c[0] not in S.MAIN_CAST:
            continue
        L.append(f"| `{c[0]}` | {esc(c[1])} | {esc(c[2])} | **Wants:** {esc(c[3])} **Flaw:** {esc(c[4])} **Change:** {esc(c[5])} | {esc(c[6])} | {esc(c[7])} | {esc(c[8])} | `{c[9]}` |")
    L.append("")
    L.append("### 2.2 Supporting customers (17 clients, one commission each)\n")
    L.append("| Character ID | Name | Role / function | Want / flaw / change | Personality | Visual description | Signature behaviour | Signature sound |\n|---|---|---|---|---|---|---|---|")
    for c in S.CAST:
        if c[0] in S.MAIN_CAST:
            continue
        L.append(f"| `{c[0]}` | {esc(c[1])} | {esc(c[2])} | **Wants:** {esc(c[3])} **Flaw:** {esc(c[4])} **Change:** {esc(c[5])} | {esc(c[6])} | {esc(c[7])} | {esc(c[8])} | `{c[9]}` |")
    L.append("")
    L.append("Commission-to-customer mapping: CMS-01-01 Mira (CAST-01), 01-02 Pell (CAST-08), 01-03 Tavi (CAST-03), 01-04 Marigold (CAST-09), 01-05 Maren (CAST-10), 01-06 Odo (CAST-11), 02-01 Elowen (CAST-05), 02-02 Colette (CAST-12), 02-03 Vespera (CAST-13), 02-04 Quill (CAST-14), 02-05 Lind (CAST-15), 02-06 Alder (CAST-16), 03-01 Pip (CAST-04), 03-02 Tomas (CAST-17), 03-03 Brin (CAST-18), 03-04 Henley (CAST-19), 03-05 Nerissa (CAST-20), 03-06 Voss (CAST-07), 04-01 Petrarch (CAST-21), 04-02 Brine (CAST-22), 04-03 Juna (CAST-23), 04-04 Tock (CAST-24), 04-05 Voss again (CAST-07), 04-06 Isolde (CAST-06).\n")
    L.append("## 3. Story arc\n")
    L.append("| Story ID | Beat | Level range / chapter | What changes in the game world | Emotional purpose |\n|---|---|---|---|---|")
    L.append("| `ARC-01` | Hook | CH-01 (STB-001..STB-014) | The attic studio goes from dusty and grey to lit; Threadneedle Lane's colours return at the Colour Lantern festival (`CMS-01-06`) | Wonder, safety, first mastery |")
    L.append("| `ARC-02` | Rising action | CH-02 (STB-015..STB-028) | Boutique Row reopens; three boutiques restored; the parade passes; grey Evenhem vans appear at the street's edge | Joy, community, first unease |")
    L.append("| `ARC-03` | Midpoint turn | CH-03 (STB-029..STB-042) | Evenhem Plaza goes grey; the Grey Loom wakes; Voss is met as a person, not a monster; the city's colour is drained and the attic is revealed | Tension, empathy, a cliffhanger |")
    L.append("| `ARC-04` | Climax | CH-04 (STB-043..STB-056) | The Last Collection wakes; Voss remembers his mother's firefly garden; Queen Isolde wears her childhood dress; colour floods Veloria | Empathy, pride, meaning |")
    L.append("| `ARC-05` | Epilogue and closure | CH-04 epilogue (STB-057) | Veloria wears what it chooses, including grey; the studio stays open for Free Weave and the Gallery | Warm closure, ownership |")
    L.append("")
    L.append("**Midpoint twist:** the antagonist Bennet Voss was Odette's apprentice and friend (revealed gradually from `STB-034`, confirmed by his Gala line `STB-040`/`STB-042` and his memory `STB-052`): he built Evenhem because he was laughed at for his mother's handmade coat and believed sameness would stop cruelty. The twist reframes the grey uniforms as a wound, not a crime. **Climax uses every mechanic:** the final commission combines Firefly Tulle (Bloom), Midnight Velvet (Crown), Tinker's Twill (Spark) in earlier commissions and Heirloom Lace (Crown) in the finale; the grey-rekindle idea returns in Voss's turn.\n")
    L.append("## 4. Story delivery table (57 beats)\n")
    L.append("Every beat is at most two short lines, skippable (`Yes`), stored in localization keys `strings/stb.<STB-id>.l1` and `.l2`, and anchored to a screen. `\"\"` in line 2 means a one-line beat.\n")
    L.append("| Story beat ID | Level or screen | Character / line | Exact text (max 2 short lines) | Skippable? | Emotional purpose | Difficulty pairing |\n|---|---|---|---|---|---|---|")
    for s in S.STORY:
        sid, kind, loc, speaker, l1, l2, purpose = s
        text = f"*{esc(speaker)}:* \"{esc(l1)}\"" + (f" / \"{esc(l2)}\"" if l2 else "")
        L.append(f"| `{sid}` | {esc(screen_of(kind))} — {esc(loc)} | {esc(speaker)} | {text} | Yes | {esc(purpose)} | {esc(difficulty_of(s))} |")
    L.append("")
    L.append("## 5. Mystery boxes per chapter\n")
    L.append("| World | Mystery question | Planted at | Recalled at | Answered at |\n|---|---|---|---|---|")
    for m in S.MYSTERY:
        L.append(f"| {m[0]} | {esc(m[1])} | `{m[2]}` | `{m[3]}` | `{m[4]}` |")
    L.append("")
    L.append("## 6. World state changes at milestones\n")
    L.append("- **Per commission completed:** the district progress ribbon fills (6 segments); the commission node turns completed; the outfit card joins the Gallery.\n"
             "- **After every 6th commission (story finale):** the district plate turns full colour (`ANM-MAP-004`), a chapter banner unfurls, the next chapter opens with its Memory Page beat.\n"
             "- **Restorations (RST-01..07):** the restored room vignette (`AST-BG-022..028`) is added to the studio backdrop permanently; new base materials appear on the tray shelf.\n"
             "- **After CMS-03-06 (Gala):** the Evenhem Plaza backdrop uses the grey Chapter 3 layers until the finale; after the ending the map uses the post-game restored palette (`MUS-016`).\n"
             "- **Ending (STB-056):** all 24 outfits on dress forms, fireflies, colour flood (`ANM-END-005`); the epilogue (`STB-057`) closes the story and unlocks the post-game studio (Free Weave, Décor, Gallery).\n")
    L.append("## 7. Dialogue, localization and narrative state\n")
    L.append("- **String keys:** `strings/stb.<STB-id>.l1` / `.l2` (story beats), `strings/cms.<CMS-id>.brief`, `strings/cms.<CMS-id>.clue.g`, `.clue.a`, `.clue.k`, `strings/cms.<CMS-id>.note` (margin note), `strings/char.<CH-id>.name`, `strings/char.<CH-id>.role`, `strings/item.<ITM-id>.name`, `strings/item.<ITM-id>.flavour`, `strings/aura.<CODE>.name`, `strings/aura.<CODE>.meaning`, `strings/rst.<RST-id>.name`, `strings/rst.<RST-id>.effect`, `strings/ui.*`. No text is baked into any image.\n"
             "- **Narrative state variables (saved):** `chapters_unlocked` (bitmask), `commissions_completed` (set of 24), `beats_seen` (set of STB IDs), `beats_skipped` (set), `tutorial_complete` (bool), `tutorial_skipped` (bool), `ending_seen` (bool), `free_weave_unlocked` (bool), `mystery_flags` (derived from beats seen). There are no branching choices and no consequence branches: the story is linear with skippable beats; the player's agency lives in the commissions.\n"
             "- **Continuity and validation:** `tools/validate_package.py` checks that all 57 STB rows exist in `narrative.md` with the same text as `tools/fsm_story.py`, that every commission references two existing beats, that every mystery `planted/recalled/answered` beat resolves to an existing STB, and that every character has a portrait asset and a signature sound.\n")
    L.append("## 8. Narrative acceptance checklist\n")
    L.append("- [x] Every character has a want, a flaw and a change (cast tables §2.1-2.2).\n"
             "- [x] Every beat maps to a screen or commission, is skippable and is at most two short lines (§4).\n"
             "- [x] Each chapter's mystery box is planted, recalled and answered (§5).\n"
             "- [x] Story text lives in localization keys, not baked into art (§7).\n"
             "- [x] Characters appear in animation and sound tables (portraits `AST-CHAR-001..024`; motif sounds `SFX-CHAR-001..024`; portrait reactions `ANM-CHAR-*`).\n"
             "- [x] No guilt, shame, panic or scary content beyond the intended family rating; Voss is treated with empathy and no character scolds the player.\n"
             "- [x] Emotional beats follow difficulty: warm/funny beats follow hard ramps (e.g. `STB-003` after the tutorial, `STB-037` after grey rekindle, `STB-053` after the emotional peak), triumphant beats after chapter finals (`STB-013`, `STB-027`, `STB-056`).\n")
    L.append("**Compliance note:** this file is generated; texts are identical to `tools/fsm_story.py`, and the validator enforces it.\n")
    (DOCS / "narrative.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"narrative.md written: {len(S.CAST)} characters, {len(S.STORY)} beats, {len(S.MYSTERY)} mystery boxes")


if __name__ == "__main__":
    main()
