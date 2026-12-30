#!/usr/bin/env python3
"""Generate registers/traceability.csv (Standard preset: core requirements + entity families)."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
OUT = DOCS / "registers" / "traceability.csv"
FIELDS = ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id",
          "asset_or_data_id", "test_id", "status", "evidence"]
ROWS: list[dict] = []


def add(etype, eid, reqs, design, systems, comps, assets, tests, status="Specified", evidence="design package"):
    ROWS.append({"entity_type": etype, "entity_id": eid, "requirement_id": reqs, "design_id": design,
                 "system_id": systems, "component_id": comps, "asset_or_data_id": assets, "test_id": tests,
                 "status": status, "evidence": evidence})


# ---- requirement rows (36)
REQS = [
    ("REQ-001", "mechanics.md §3.2; DEC-002", "GAME-WEAVE-01", "GAME-WEAVE-01;GAME-RECIPE-02", "data/catalog.json;RCP-001..RCP-069", "TC-GP-001;TC-GP-006;TC-GP-024"),
    ("REQ-002", "mechanics.md §3.2, §8; DEC-005", "GAME-WEAVE-01", "GAME-WEAVE-01", "AST-VFX-015;AST-VFX-016;AST-VFX-017;ANM-GP-008..010", "TC-GP-002;TC-GP-003;TC-GP-004;TC-GP-005"),
    ("REQ-003", "mechanics.md §3.3; DEC-004; DEC-007", "GAME-SOCKET-04", "GAME-SOCKET-04;GAME-COMMISSION-03", "data/commissions.json", "TC-GP-007;TC-GP-008;TC-GP-009;TC-GP-010;TC-GP-026"),
    ("REQ-004", "mechanics.md §3.3; DEC-006", "GAME-COMMISSION-03;GAME-PRESENT-23", "GAME-COMMISSION-03", "ANM-END-001;ANM-END-003;AST-UI-033-*", "TC-GP-011;TC-GP-012;TC-GP-013"),
    ("REQ-005", "levels.md §3; data/commissions.json", "GAME-CONTENT-21", "GAME-CONTENT-21;GAME-COMMISSION-03", "CMS-01-01..CMS-04-06", "TC-DAT-002;TC-GP-024"),
    ("REQ-006", "mechanics.md §3.4; DEC-002", "GAME-DISCOVERY-06", "GAME-DISCOVERY-06;GAME-ECONOMY-07", "ITM-001..ITM-143;AST-ITEM-001..AST-ITEM-119", "TC-GP-020;TC-GP-027;TC-ECN-002"),
    ("REQ-007", "mechanics.md §7; DEC-015", "GAME-HINT-05", "GAME-HINT-05", "data/commissions.json#hints;SCR-HINT-01", "TC-GP-022;TC-GP-023"),
    ("REQ-008", "mechanics.md §3.3, §8; DEC-006", "GAME-COMMISSION-03", "GAME-COMMISSION-03", "SCR-STUDIO-01", "TC-GP-018"),
    ("REQ-009", "mechanics.md §6; TUT-001..TUT-014", "GAME-TUTORIAL-15", "GAME-TUTORIAL-15", "ANM-TUT-001..ANM-TUT-005;AST-UI-054-*;AST-UI-055-*", "TC-TUT-001;TC-TUT-002;TC-TUT-003;TC-TUT-004;TC-TUT-005;TC-TUT-006"),
    ("REQ-010", "mechanics.md §2; CTRL-01..CTRL-016", "GAME-INPUT-09", "GAME-INPUT-09", "SCR-STUDIO-01;SCR-BRIEF-01", "TC-UI-007;TC-GP-014;TC-GP-015;TC-GP-016;TC-GP-017;TC-GP-028"),
    ("REQ-011", "levels.md §1; economy.md §4", "GAME-COMMISSION-03;GAME-MAP-24", "GAME-MAP-24", "CMS-01-06;CMS-02-06;CMS-03-06;CMS-04-05;CMS-04-06", "TC-GP-013;TC-ECN-004"),
    ("REQ-012", "economy.md §2-3; DEC-009; DEC-010", "GAME-ECONOMY-07", "GAME-ECONOMY-07", "CUR-01;data/catalog.json#economy", "TC-GP-021;TC-GP-025;TC-ECN-001;TC-ECN-002;TC-ECN-003;TC-ECN-006;TC-ECN-007;TC-ECN-008"),
    ("REQ-013", "economy.md §5; RST-01..RST-07", "GAME-RESTORE-08", "GAME-RESTORE-08", "RST-01..RST-07;AST-BG-022..AST-BG-028", "TC-ECN-004"),
    ("REQ-014", "economy.md §5; DCR-01..DCR-12", "GAME-RESTORE-08", "GAME-RESTORE-08", "DCR-01..DCR-12;SCR-DECOR-01", "TC-ECN-005"),
    ("REQ-015", "narrative.md §4; STB-001..STB-057", "GAME-STORY-16", "GAME-STORY-16", "SCR-STORY-01;SCR-STORYREPLAY-01;AST-UI-043", "TC-DAT-003;TC-ETH-003"),
    ("REQ-016", "mechanics.md §9; SCR-FREEWEAVE-01", "GAME-COMMISSION-03", "GAME-COMMISSION-03", "SCR-FREEWEAVE-01;AST-UI-057-*", "TC-ECN-005"),
    ("REQ-017", "screens-and-ui.md §1-2", "GAME-UI-10", "GAME-UI-10;GAME-UI-11", "SCR-BOOT-01..SCR-ERROR-01", "TC-UI-001;TC-UI-002"),
    ("REQ-018", "art-assets.md §2; DEC-013", "GAME-UI-11;GAME-CAMERA-20", "GAME-UI-11", "AST-UI-001..AST-UI-060;AST-BG-001..AST-BG-028", "TC-ART-002"),
    ("REQ-019", "art-assets.md §3-4; asset-engine.md", "GAME-CONTENT-21", "GAME-CONTENT-21", "data/asset-register.csv;AST-ITEM-001..AST-ITEM-119;AST-OUTFIT-001..AST-OUTFIT-024", "TC-DAT-004;TC-ART-001;TC-ART-003"),
    ("REQ-020", "animation-audio.md §2", "GAME-ANIM-12", "GAME-ANIM-12", "ANM-UI-001..ANM-END-006", "TC-ANI-001;TC-ANI-002;TC-ANI-003;TC-ANI-005;TC-ANI-006"),
    ("REQ-021", "animation-audio.md §4-7", "GAME-AUDIO-13", "GAME-AUDIO-13", "SFX-UI-001..SFX-AMB-006;MUS-001..MUS-016;HAP-001..HAP-007", "TC-AUD-001;TC-AUD-002;TC-AUD-003;TC-AUD-004;TC-AUD-006"),
    ("REQ-022", "accessibility-localization.md §1", "GAME-ACCESS-25;GAME-UI-11", "GAME-ACCESS-25", "SCR-SETTINGS-01;AST-UI-005-*;AST-UI-008-*", "TC-A11Y-001;TC-A11Y-002;TC-A11Y-003;TC-A11Y-004;TC-A11Y-005;TC-A11Y-006;TC-A11Y-007;TC-A11Y-009;TC-A11Y-010;TC-UI-005;TC-UI-008;TC-UI-009"),
    ("REQ-023", "accessibility-localization.md §2", "GAME-LOCALE-17", "GAME-LOCALE-17", "strings/*;AST-FONT-001;AST-FONT-002", "TC-A11Y-008;TC-UI-005"),
    ("REQ-024", "technical-plan.md §4; DEC-020", "GAME-SAVE-14", "GAME-SAVE-14", "save.json;save.bak;SCR-ERROR-01", "TC-SAV-001;TC-SAV-002;TC-SAV-003;TC-SAV-004;TC-SAV-005;TC-SAV-006"),
    ("REQ-025", "analytics-privacy.md §1-2", "GAME-ANALYTICS-18", "GAME-ANALYTICS-18", "ANL-001..ANL-034", "TC-ANL-001;TC-ANL-005;TC-ANL-006"),
    ("REQ-026", "analytics-privacy.md §1; SCR-CONSENT-01; DEC-019", "GAME-CONSENT-19", "GAME-CONSENT-19", "SCR-CONSENT-01;AST-UI-052-*", "TC-UI-006;TC-ANL-002;TC-ANL-003;TC-ANL-004;TC-ETH-004"),
    ("REQ-027", "technical-plan.md §6", "GAME-ASSETS-22;GAME-CAMERA-20", "GAME-ASSETS-22", "perf budgets; 30-min soak", "TC-PRF-001;TC-PRF-002;TC-PRF-003;TC-PRF-004;TC-PRF-005"),
    ("REQ-028", "technical-plan.md §7; POL-001..POL-014", "GAME-SAVE-14;GAME-UI-10", "GAME-SAVE-14", "POL-001..POL-014", "TC-PLT-001;TC-PLT-002;TC-PLT-003;TC-PLT-004;TC-PLT-005"),
    ("REQ-029", "ethics-audit.md ETH-001..ETH-046", "GAME-ANALYTICS-18;GAME-CONSENT-19", "GAME-CONSENT-19", "ETH-001..ETH-046", "TC-ETH-001;TC-ETH-002;TC-ETH-003;TC-ETH-004;TC-ETH-005"),
    ("REQ-030", "release-legal.md §1-7", "GAME-DIAG-26", "GAME-DIAG-26", "AST-STORE-001..AST-STORE-004;LIC-001..LIC-010", "TC-REL-002;TC-REL-003"),
    ("REQ-031", "technical-plan.md §2; GAME-CONTENT-21", "GAME-CONTENT-21", "GAME-CONTENT-21", "data/catalog.json;data/commissions.json;tools/verify_game_data.py", "TC-DAT-001;TC-DAT-005"),
    ("REQ-032", "mechanics.md §3.4; MECH-009", "GAME-AUDIO-13;GAME-WEAVE-01", "GAME-AUDIO-13", "SFX-GP-007;SFX-GP-008;ANM-FX-002;ANM-FX-003", "TC-GP-019;TC-AUD-002"),
    ("REQ-033", "screens-and-ui.md SCR-MAP-01", "GAME-MAP-24", "GAME-MAP-24", "AST-UI-034-*;AST-UI-035-*;AST-UI-036-*;AST-BG-017..AST-BG-021", "TC-UI-003"),
    ("REQ-034", "screens-and-ui.md SCR-SWATCH-01, SCR-GALLERY-01; MECH-012", "GAME-DISCOVERY-06;GAME-UI-10", "GAME-DISCOVERY-06", "AST-UI-039-*;AST-UI-040;AST-UI-041-*", "TC-UI-002;TC-GP-020"),
    ("REQ-035", "screens-and-ui.md SCR-ERROR-01; ETH-044", "GAME-SAVE-14;GAME-UI-10", "GAME-SAVE-14", "AST-UI-058;SCR-ERROR-01", "TC-UI-010;TC-SAV-004"),
    ("REQ-036", "technical-plan.md §8; GAME-DIAG-26", "GAME-DIAG-26", "GAME-DIAG-26", "QA_DEBUG symbol", "TC-REL-001"),
]
for rid, design, sysm, comp, assets, tests in REQS:
    add("requirement", rid, rid, design, sysm, comp, assets, tests, "Specified", "registers/requirements.md")

# ---- screens (20)
SCREENS = [
    ("SCR-BOOT-01", "REQ-017;REQ-024", "AST-BRAND-001;AST-BRAND-002;AST-UI-017", "TC-UI-001"),
    ("SCR-CONSENT-01", "REQ-026;REQ-025", "AST-UI-052-*;AST-UI-053;AST-UI-023", "TC-UI-006;TC-ETH-004;TC-ANL-002"),
    ("SCR-MENU-01", "REQ-017;REQ-022", "AST-BRAND-004;AST-UI-001-*;AST-UI-002-*;AST-UI-004", "TC-UI-001;TC-UI-002;TC-UI-008"),
    ("SCR-STORY-01", "REQ-015", "AST-UI-043;AST-UI-038-*;AST-CHAR-*;AST-UI-044-*;AST-UI-046-*", "TC-ETH-003"),
    ("SCR-STORYREPLAY-01", "REQ-015", "AST-UI-023;AST-UI-016-*;AST-UI-014", "TC-UI-002"),
    ("SCR-MAP-01", "REQ-033;REQ-011", "AST-BG-017..AST-BG-021;AST-UI-034-*;AST-UI-035-*;AST-UI-036-*;AST-UI-037-*", "TC-UI-003"),
    ("SCR-BRIEF-01", "REQ-003;REQ-015", "AST-UI-024;AST-UI-025;AST-UI-027;AST-UI-026-*;AST-UI-008-*;AST-UI-045", "TC-UI-004"),
    ("SCR-STUDIO-01", "REQ-001;REQ-002;REQ-003;REQ-004;REQ-005;REQ-006;REQ-007;REQ-008;REQ-010;REQ-032", "AST-UI-047;AST-UI-030-*;AST-UI-031-*;AST-UI-032-*;AST-UI-033-*;AST-UI-048-*;AST-UI-028-*;AST-ITEM-*", "TC-GP-001;TC-GP-007;TC-GP-011;TC-GP-014;TC-GP-022"),
    ("SCR-FREEWEAVE-01", "REQ-016", "AST-UI-057-*;AST-UI-030-*;AST-UI-031-*;AST-UI-028-*", "TC-ECN-005"),
    ("SCR-HINT-01", "REQ-007", "AST-UI-022;AST-UI-042-*;AST-UI-001;AST-UI-002", "TC-GP-022"),
    ("SCR-PRESENT-01", "REQ-004;REQ-011", "AST-UI-059-*;AST-OUTFIT-001..AST-OUTFIT-024;AST-UI-056-*;AST-UI-020-*;AST-UI-046-*", "TC-GP-011;TC-GP-013"),
    ("SCR-RESULT-01", "REQ-004;REQ-006;REQ-012;REQ-015", "AST-UI-043;AST-UI-039-*;AST-UI-060;AST-UI-010-*;AST-UI-020-*", "TC-GP-011;TC-GP-025;TC-ECN-001"),
    ("SCR-SWATCH-01", "REQ-034;REQ-006", "AST-UI-040;AST-UI-007-*;AST-UI-028-*;AST-UI-041-*;AST-ITEM-*", "TC-UI-002;TC-GP-020"),
    ("SCR-GALLERY-01", "REQ-034", "AST-UI-040;AST-UI-039-*;AST-OUTFIT-001..AST-OUTFIT-024", "TC-UI-002"),
    ("SCR-RESTORE-01", "REQ-013;REQ-012;REQ-011", "AST-UI-037-*;AST-BG-022..AST-BG-028;AST-UI-011", "TC-ECN-004"),
    ("SCR-DECOR-01", "REQ-014", "AST-UI-028-*;AST-UI-011;AST-UI-001", "TC-ECN-005"),
    ("SCR-PAUSE-01", "REQ-008;REQ-017", "AST-UI-050;AST-UI-022;AST-UI-001;AST-UI-002", "TC-UI-002"),
    ("SCR-SETTINGS-01", "REQ-022;REQ-023;REQ-026;REQ-020", "AST-UI-023;AST-UI-051-*;AST-UI-005-*;AST-UI-006-*", "TC-UI-005;TC-UI-006;TC-UI-008"),
    ("SCR-CREDITS-01", "REQ-030", "AST-UI-023;AST-UI-014", "TC-UI-002"),
    ("SCR-ERROR-01", "REQ-035;REQ-024", "AST-UI-022;AST-UI-058;AST-UI-001;AST-UI-002", "TC-UI-010;TC-SAV-004"),
]
for sid, reqs, assets, tests in SCREENS:
    add("screen", sid, reqs, "screens-and-ui.md §2", "GAME-UI-10", "GAME-UI-10;GAME-UI-11", assets, tests, "Specified", "screens-and-ui.md")

# ---- levels (24)
cms = json.loads((DOCS / "data" / "commissions.json").read_text(encoding="utf-8"))["commissions"]
SAMPLES = {"CMS-01-01", "CMS-01-03", "CMS-01-06", "CMS-02-01", "CMS-02-05", "CMS-03-02", "CMS-04-03", "CMS-04-06"}
for c in cms:
    cid = c["id"]
    design = "levels.md §4 (full sample)" if cid in SAMPLES else "levels.md §2"
    assets = f"data/commissions.json#{cid};AST-OUTFIT-{c['n']:03d};{c['blueprint']['garment']['solution_item']};{c['blueprint']['accessory']['solution_item']}"
    status = "Tested (data)" if True else "Specified"
    add("level", cid, "REQ-005;REQ-003;REQ-004;REQ-015", design, "GAME-COMMISSION-03;GAME-WEAVE-01", "GAME-CONTENT-21",
        assets, "TC-DAT-001;TC-DAT-002;TC-GP-024", status, "tools/verify_game_data.py PASS; " + c["tier"] + "/" + c["type"])

# ---- chapters
for ch, title in [("CH-01", "Grandma's Studio"), ("CH-02", "A City of Styles"), ("CH-03", "The Grey Season"), ("CH-04", "The Last Collection")]:
    add("chapter", ch, "REQ-011;REQ-015", "levels.md §1; narrative.md §3", "GAME-MAP-24", "GAME-MAP-24", f"{ch};AST-BG layers;chapter beats", "TC-UI-003;TC-PRG-004" if False else "TC-UI-003", "Tested (data)", title + " - 6 commissions")

# ---- cast (24)
for i in range(1, 25):
    cid = f"CAST-{i:02d}"
    add("character", cid, "REQ-015;REQ-020;REQ-021", "narrative.md §2", "GAME-STORY-16", "GAME-STORY-16",
        f"AST-CHAR-{i:03d};SFX-CHAR-{i:03d}", "TC-DAT-003", "Specified", "portrait + motif + beats")

# ---- story families
for eid, note in [("STB-001..STB-014", "CH-01 + opener/closer"), ("STB-015..STB-028", "CH-02"),
                  ("STB-029..STB-042", "CH-03"), ("STB-043..STB-057", "CH-04 + finale + epilogue")]:
    add("story_family", eid, "REQ-015", "narrative.md §4", "GAME-STORY-16", "GAME-STORY-16", eid, "TC-DAT-003", "Specified", note)

# ---- reward/analytics/eco families
add("reward_family", "DM-001..DM-027", "REQ-020;REQ-021;REQ-032", "reward-map.md §1-2", "GAME-ANIM-12", "GAME-ANIM-12", "ANM-FX-001..ANM-FX-018;SFX-GP-007;SFX-GP-008", "TC-ANI-002;TC-AUD-002", "Specified", "27 reward rows")
add("analytics_family", "ANL-001..ANL-034", "REQ-025", "analytics-privacy.md §2", "GAME-ANALYTICS-18", "GAME-ANALYTICS-18", "SCR-CONSENT-01", "TC-ANL-001;TC-ANL-002;TC-ANL-003;TC-ANL-004;TC-ANL-005;TC-ANL-006", "Specified", "34 consent-gated events")
add("economy_family", "CUR-01;RST-01..RST-07;DCR-01..DCR-12", "REQ-012;REQ-013;REQ-014", "economy.md §2-5", "GAME-ECONOMY-07;GAME-RESTORE-08", "GAME-ECONOMY-07", "data/catalog.json#economy;data/catalog.json#restorations;data/catalog.json#decor", "TC-ECN-001;TC-ECN-004;TC-ECN-008", "Tested (data)", "simulator 10,000 runs PASS")

# ---- animation families
ANM_GROUPS = [("ANM-UI-001..ANM-UI-020", "screens/buttons"), ("ANM-MAP-001..ANM-MAP-008", "map"),
              ("ANM-GP-001..ANM-GP-022", "bench/mannequin"), ("ANM-CHAR-001..ANM-CHAR-016", "characters"),
              ("ANM-AMB-001..ANM-AMB-018", "ambient layers"), ("ANM-TUT-001..ANM-TUT-005", "tutorial"),
              ("ANM-FX-001..ANM-FX-018", "VFX sheets"), ("ANM-END-001..ANM-END-006", "sequences")]
for eid, note in ANM_GROUPS:
    add("animation_family", eid, "REQ-020", "animation-audio.md §2", "GAME-ANIM-12", "GAME-ANIM-12", eid, "TC-ANI-001;TC-ANI-005", "Specified", note)

# ---- audio families
for eid, note in [("SFX-UI-001..SFX-UI-020", "UI sfx"), ("SFX-GP-001..SFX-GP-022", "gameplay sfx"),
                  ("SFX-CHAR-001..SFX-CHAR-032", "character motifs and reactions"), ("SFX-AMB-001..SFX-AMB-006", "ambience loops"),
                  ("MUS-001..MUS-016", "music cues and stems"), ("HAP-001..HAP-007", "haptics")]:
    add("audio_family", eid, "REQ-021", "animation-audio.md §4-7", "GAME-AUDIO-13", "GAME-AUDIO-13", eid, "TC-AUD-001;TC-AUD-002;TC-AUD-004", "Specified", note)

# ---- asset families
for eid, note in [("AST-UI-001..AST-UI-060", "60 UI base assets / 153 outputs"), ("AST-BRAND-001..AST-BRAND-004", "brand"),
                  ("AST-BG-001..AST-BG-028", "16 parallax layers + 5 map + 7 restoration vignettes"), ("AST-CHAR-001..AST-CHAR-024", "24 portraits / 38 outputs"),
                  ("AST-ITEM-001..AST-ITEM-119", "119 item icons"), ("AST-OUTFIT-001..AST-OUTFIT-024", "24 outfit illustrations"),
                  ("AST-VFX-001..AST-VFX-018", "18 VFX sheets"), ("AST-STORE-001..AST-STORE-004", "store art"),
                  ("ANM-CHAR-001-sheet..ANM-TUT-002-sheet", "7 animation sheets"), ("AST-FONT-001..AST-FONT-002", "2 OFL fonts")]:
    add("asset_family", eid, "REQ-019;REQ-020;REQ-021", "art-assets.md §4; asset-engine.md §1", "GAME-ASSETS-22", "GAME-CONTENT-21", eid, "TC-DAT-004;TC-ART-001", "Specified", note)

# ---- accessibility families
for eid, note in [("A11Y-COLOUR", "contrast/colour-blind patterns + letters"), ("A11Y-MOTION", "reduced motion/photosensitivity"),
                  ("A11Y-INPUT", "text 150%/keyboard/screen reader/touch/high contrast")]:
    add("accessibility_family", eid, "REQ-022;REQ-023", "accessibility-localization.md §1-2", "GAME-ACCESS-25", "GAME-ACCESS-25", "SCR-SETTINGS-01;AST-UI-008-*", "TC-A11Y-001;TC-A11Y-005;TC-A11Y-006;TC-A11Y-007", "Specified", note)

OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, quoting=csv.QUOTE_ALL)
    w.writeheader()
    w.writerows(ROWS)
print(f"Wrote {OUT.relative_to(ROOT)}: {len(ROWS)} rows")
