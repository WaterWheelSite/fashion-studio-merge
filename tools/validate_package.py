#!/usr/bin/env python3
"""Validate the complete Fashion Studio Merge design package (standard library only)."""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / ".docs" / "gameplan"
TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import fsm_data as D  # noqa: E402
import fsm_story as S  # noqa: E402
import spec_assets as SA  # noqa: E402
import spec_anim as SN  # noqa: E402
import spec_audio as AU  # noqa: E402
import verify_game_data as VG  # noqa: E402

ERRORS: list[str] = []
CHECKS = 0


def ok(cond: bool, msg: str) -> None:
    global CHECKS
    CHECKS += 1
    if not cond:
        ERRORS.append(msg)


def read(rel: str) -> str:
    return (BASE / rel).read_text(encoding="utf-8")


REQUIRED_FILES = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv",
    "mechanics.md", "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md", "levels.md",
    "narrative.md", "economy.md", "art-assets.md", "animation-audio.md", "technical-plan.md",
    "accessibility-localization.md", "analytics-privacy.md", "release-legal.md", "asset-engine.md",
    "deliverable-manifest.md", "data/catalog.json", "data/commissions.json", "data/asset-register.csv",
    "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md", "registers/decision-log.md",
    "registers/open-questions.md", "registers/risk-register.md", "registers/policy-register.md",
    "registers/traceability.csv",
]
for rel in REQUIRED_FILES:
    ok((BASE / rel).is_file() and (BASE / rel).stat().st_size > 0, f"missing or empty required file: {rel}")

for rel in ["simulation.md", "ai-procedural.md", "monetization.md", "retention.md"]:
    ok(not (BASE / rel).exists(), f"N/A deliverable should not exist: {rel}")

# ---- game data invariants (delegates to verify_game_data)
VG.ERRORS.clear()
VG.CHECKS = 0
VG.verify_catalog()
VG.verify_recipes()
VG.verify_commissions()
VG.verify_reachability()
VG.verify_restorations_and_economy()
ok(not VG.ERRORS, f"verify_game_data errors: {VG.ERRORS[:5]}")

# ---- registers
req_md = read("registers/requirements.md")
reqs = re.findall(r"^\| `(REQ-\d{3})` \|", req_md, re.M)
ok(len(reqs) == 36 and len(set(reqs)) == 36, f"REQ count expected 36, got {len(reqs)}")
ok(reqs == [f"REQ-{i:03d}" for i in range(1, 37)], "REQ ids not ordered REQ-001..REQ-036")
for i in range(1, 37):
    row = next((l for l in req_md.splitlines() if l.startswith(f"| `REQ-{i:03d}` |")), "")
    for col in ["P0", "P1", "P2", "P3"]:
        pass
    ok(bool(row) and ("| P0 |" in row or "| P1 |" in row or "| P2 |" in row or "| P3 |" in row), f"REQ-{i:03d} missing priority")
    ok(bool(row) and "Specified" in row, f"REQ-{i:03d} missing status")

asm = re.findall(r"^\| `(ASM-\d{3})` \|", read("registers/assumptions.md"), re.M)
ok(len(asm) == 24 and len(set(asm)) == 24, f"ASM count expected 24, got {len(asm)}")
dec = re.findall(r"^\| `(DEC-\d{3})` \|", read("registers/decision-log.md"), re.M)
ok(len(dec) == 26 and len(set(dec)) == 26, f"DEC count expected 26, got {len(dec)}")
oq = re.findall(r"^\| `(OQ-\d{3})` \|", read("registers/open-questions.md"), re.M)
ok(len(oq) == 18 and len(set(oq)) == 18, f"OQ count expected 18, got {len(oq)}")
rsk = re.findall(r"^\| `(RSK-\d{3})` \|", read("registers/risk-register.md"), re.M)
ok(len(rsk) == 16 and len(set(rsk)) == 16, f"RSK count expected 16, got {len(rsk)}")
pol_md = read("registers/policy-register.md")
pol = re.findall(r"^\| `(POL-\d{3})` \|", pol_md, re.M)
ok(len(pol) == 14 and len(set(pol)) == 14, f"POL count expected 14, got {len(pol)}")
for line in pol_md.splitlines():
    if re.match(r"^\| `POL-\d{3}` \|", line):
        ok("http" in line and "2026-12-30" in line and "2027-03-30" in line, f"POL row missing source/date/review: {line[:40]}")

# ---- ethics audit
eth_md = read("ethics-audit.md")
eth = re.findall(r"^\| `(ETH-\d{3})` \|", eth_md, re.M)
ok(len(eth) == 46 and len(set(eth)) == 46, f"ETH count expected 46, got {len(eth)}")
eth_rows = [l for l in eth_md.splitlines() if re.match(r"^\| `ETH-\d{3}` \|", l)]
ok(all("| PASS |" in l for l in eth_rows), "some ETH row is not PASS")
eqs = set(re.findall(r"EQ-(\d{2})", "\n".join(eth_rows)))
ok(eqs == {f"{i:02d}" for i in range(1, 22)}, f"ethics does not cover EQ-01..EQ-21: missing {sorted(set(f'{i:02d}' for i in range(1, 22)) - eqs)}")
ok("0 open FIX" in eth_md and "Thank You Test" in eth_md, "ethics audit missing summary phrases")

# ---- reward map
dm = re.findall(r"^\| `(DM-\d{3})` \|", read("reward-map.md"), re.M)
ok(len(dm) == 27 and len(set(dm)) == 27, f"DM count expected 27, got {len(dm)}")
dm_rows = [l for l in read("reward-map.md").splitlines() if re.match(r"^\| `DM-\d{3}` \|", l)]
for l in dm_rows:
    cells = [c.strip() for c in l.strip("|").split("|")]
    ok(len(cells) == 14, f"DM row wrong column count: {cells[0]}")
    ok("N/A" in cells[13] or cells[13].strip() in {"1", "2", "3", "4", "5", "6"}, f"DM {cells[0]} bad colour step {cells[13]}")
    ok("Research" in cells[11] or "Limited" in cells[11] or "Heuristic" in cells[11], f"DM {cells[0]} missing evidence strength")

# ---- analytics
anl_md = read("analytics-privacy.md")
anl = re.findall(r"^\| `(ANL-\d{3})` \|", anl_md, re.M)
ok(len(anl) == 34 and len(set(anl)) == 34, f"ANL count expected 34, got {len(anl)}")
ok(len(re.findall(r"^\| `ANL-\d{3}` \| `[a-z0-9_]+` \| 1 \|", anl_md, re.M)) == 34, "ANL rows missing snake_case/version fields")

# ---- test cases
test_md = read("test-notes.md")
tc_rows = re.findall(r"^\| `(TC-[A-Z0-9]+-\d{3})` \|", test_md, re.M)
ok(len(tc_rows) == 112, f"TC count expected 112, got {len(tc_rows)}")
ok(len(set(tc_rows)) == 112, "duplicate TC ids")
tc_set = set(tc_rows)
area_counts = Counter(t.split("-")[1] for t in tc_rows)
expected_areas = {"UI": 10, "GP": 28, "TUT": 6, "DAT": 5, "ECN": 8, "SAV": 6, "ANI": 6, "AUD": 6, "A11Y": 10, "ANL": 6, "ETH": 5, "PRF": 5, "PLT": 5, "ART": 3, "REL": 3}
ok(dict(area_counts) == expected_areas, f"TC area counts mismatch: {dict(area_counts)}")
tc_refs_req = set(re.findall(r"TC-[A-Z0-9]+-\d{3}", req_md))
ok(not (tc_refs_req - tc_set), f"requirements.md references unknown tests: {sorted(tc_refs_req - tc_set)}")
req_refs_test = set(re.findall(r"REQ-\d{3}", test_md))
ok(req_refs_test <= set(reqs), f"test-notes references unknown REQ: {sorted(req_refs_test - set(reqs))}")
ok(len(req_refs_test) == 36, f"test-notes should reference all 36 REQs, got {len(req_refs_test)}")
ok("HOLD — awaiting prototype test results" in test_md and "HOLD — verification pending" in test_md, "test-notes missing HOLD statements")
ok("No test below has been executed on a Unity build" in test_md, "test-notes missing honest build-test statement")

# ---- screens
scr_md = read("screens-and-ui.md")
scr_ids = set(re.findall(r"### (SCR-[A-Z]+-\d{2}) —", scr_md))
required_screens = {"SCR-BOOT-01", "SCR-CONSENT-01", "SCR-MENU-01", "SCR-STORY-01", "SCR-STORYREPLAY-01", "SCR-MAP-01",
                    "SCR-BRIEF-01", "SCR-STUDIO-01", "SCR-FREEWEAVE-01", "SCR-HINT-01", "SCR-PRESENT-01", "SCR-RESULT-01",
                    "SCR-SWATCH-01", "SCR-GALLERY-01", "SCR-RESTORE-01", "SCR-DECOR-01", "SCR-PAUSE-01", "SCR-SETTINGS-01",
                    "SCR-CREDITS-01", "SCR-ERROR-01"}
ok(scr_ids == required_screens, f"screen spec headings mismatch: missing {sorted(required_screens - scr_ids)}, extra {sorted(scr_ids - required_screens)}")
block_sets = re.split(r"\n### SCR-", scr_md)[1:]
fields_needed = ["Screen ID", "Purpose", "Requirement IDs", "Preconditions", "Layout", "Elements", "States", "Actions",
                 "Animations in/out", "Sounds", "Back behaviour", "Edge cases", "Accessibility", "Analytics"]
for b in block_sets:
    sid = b.split(" ")[0]
    for f in fields_needed:
        ok(f"| {f} |" in b, f"{sid} spec missing field {f}")

# ---- narrative
narr_md = read("narrative.md")
story_rows = [l for l in narr_md.splitlines() if re.match(r"^\| `STB-\d{3}` \|", l)]
ok(len(story_rows) == 57, f"narrative story rows expected 57, got {len(story_rows)}")
for s in S.STORY:
    sid, kind, loc, speaker, l1, l2, purpose = s
    row = next((l for l in story_rows if l.startswith(f"| `{sid}` |")), "")
    ok(l1 in row, f"{sid} line 1 not found in narrative.md")
    if l2:
        ok(l2 in row, f"{sid} line 2 not found in narrative.md")
    ok(len(l1) <= 88, f"{sid} line1 too long ({len(l1)})")
    ok(len(l2) <= 88, f"{sid} line2 too long ({len(l2)})")
cast_rows = [l for l in narr_md.splitlines() if re.match(r"^\| `CAST-\d{2}` \|", l)]
ok(len(cast_rows) == 24, f"narrative cast rows expected 24, got {len(cast_rows)}")
ok(len(re.findall(r"^\| CH-0\d \| ", narr_md, re.M)) == 4, "narrative mystery table rows expected 4")

# ---- levels
lvl_md = read("levels.md")
ok(len(re.findall(r"^\| `CMS-\d{2}-\d{2}` \|", lvl_md, re.M)) == 24, "levels difficulty table rows expected 24")
ok(len(re.findall(r"^### CMS-\d{2}-\d{2} —", lvl_md, re.M)) == 8, "levels full samples expected 8")

# ---- economy
eco_md = read("economy.md")
ok("10,000" in eco_md and "0 soft locks" in eco_md.replace("Soft locks", "soft locks"), "economy.md missing simulator results")
ok("470" in eco_md and "610" in eco_md, "economy.md missing balance totals")

# ---- asset register
asset_rows = list(csv.DictReader((BASE / "data" / "asset-register.csv").open(encoding="utf-8", newline="")))
ok(len(asset_rows) == 281, f"asset-register.csv rows expected 281, got {len(asset_rows)}")
asset_cols = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot",
              "import_settings", "variants", "licence", "source", "generation_prompt", "acceptance_check", "mesh", "rig",
              "lod", "collision", "materials_or_textures", "slicing_or_atlas", "sorting_or_occlusion", "status"]
for row in asset_rows:
    for col in asset_cols:
        ok(bool(row.get(col, "").strip()), f"{row.get('asset_id')}: empty asset register field {col}")
    ok("2.5D" in row["generation_prompt"] and "top-left" in row["generation_prompt"] and "bevel" in row["generation_prompt"] and "4 px #22303F" in row["generation_prompt"],
       f"{row['asset_id']}: prompt missing 2.5D look tokens")
    ok(row["dimension"] == "2.5D", f"{row['asset_id']}: dimension should be 2.5D")
asset_ids = {r["asset_id"] for r in asset_rows}
ok(len(asset_ids) == 281, "duplicate asset ids in register")

# ---- asset engine coverage
vis_outs = SA.get_generated_outputs()
sfx_list = AU.get_sfx()
mus = AU.get_music()
anims = SN.get_anims()
expected_vis = {o["asset_id"] for o in vis_outs}
expected_sheets = {f"{a['id']}-sheet" for a in anims if a["kind"] == "sheet" and not a["sheet"]["asset"].startswith("AST-VFX")}
expected_sfx = {f"{s['id']}-v{v}" for s in sfx_list for v in range(1, s["variants"] + 1)}
expected_mus = {f"{m['id']}-{suf}" for m in mus for (suf, _) in m["stems"]}
engine = read("asset-engine.md")
sec12 = engine.index("## 12. Source-only and non-generated assets")
gen_part, src_part = engine[:sec12], engine[sec12:]
gen_ids = re.findall(r"^\| `([^`]+)` \|", gen_part, re.M)
src_ids = re.findall(r"^\| `([^`]+)` \|", src_part, re.M)
ok(len(gen_ids) == len(set(gen_ids)), "duplicate generated prompt IDs in asset-engine.md")
ok(len(src_ids) == len(set(src_ids)), "duplicate source-only IDs in asset-engine.md")
expected_all = expected_vis | expected_sheets | expected_sfx | expected_mus
ok(set(gen_ids) == expected_all, f"asset-engine generated rows mismatch: missing {len(expected_all - set(gen_ids))}, extra {len(set(gen_ids) - expected_all)}")
ok(len(expected_all) == 543, f"expected 543 generated outputs, got {len(expected_all)}")
ok(len(expected_sheets) == 7 and len(expected_sfx) == 125 and len(expected_mus) == 19 and len(expected_vis) == 392,
   f"output counts mismatch: vis {len(expected_vis)} sheets {len(expected_sheets)} sfx {len(expected_sfx)} mus {len(expected_mus)}")
ok(len(src_ids) == 91, f"source-only rows expected 91, got {len(src_ids)}")
proc_anm = [a for a in anims if a["kind"] == "procedural"]
for a in proc_anm:
    ok(a["id"] in src_ids, f"procedural ANM {a['id']} missing from source-only table")
for fid in ["AST-FONT-001", "AST-FONT-002", "AST-SHOT-001", "AST-SHOT-006", "AST-VIDEO-001"]:
    ok(fid in src_ids, f"source-only item missing: {fid}")
ok("Coverage result: PASS — zero missing prompts" in engine, "asset-engine missing coverage PASS phrase")
ok("543 generated outputs" in engine and "91 source-only" in engine, "asset-engine summary counts missing")
ok(not any(l.startswith("| `") and "TEMP-ASSET" in l for l in (gen_part + src_part).splitlines()), "TEMP-ASSET row in asset engine")
# prompt tokens
for line in engine.splitlines():
    if line.startswith("| `") and (" / PNG" in line or " / ui" in line or " / item" in line or " / outfit" in line or " / char" in line or " / vfx" in line or " / world" in line or " / map" in line or " / brand" in line or " / store" in line or " / animation sheet" in line):
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) >= 9 and cells[0].startswith("| `") is False:
            pass
check_fail = 0
for line in gen_part.splitlines():
    if not line.startswith("| `"):
        continue
    cells = [c.strip() for c in line.strip("|").split("|")]
    aid = cells[0].strip("`")
    if aid.startswith("SFX-"):
        ok("loudness" in cells[6] and "Avoid:" in cells[6] and "ms" in cells[3], f"SFX prompt incomplete: {aid}")
        ok("speech" in cells[7] or "voice" in cells[7] or "voiced" in cells[7] or "vocals" in cells[7] or "Voiced" in cells[7] or "harsh alarm" in cells[7] or "copyrighted" in cells[7], f"SFX negative prompt thin: {aid}")
    elif aid.startswith("MUS-"):
        ok(("BPM" in cells[6] or "free tempo" in cells[6]) and "key" in cells[6] and "loop" in cells[6] and "Avoid:" in cells[6], f"MUS prompt incomplete: {aid}")
    else:
        p = cells[6]
        ok("2.5D" in p and "top-left" in p and "bevel" in p and "4 px #22303F" in p and "#" in p, f"visual prompt missing 2.5D tokens: {aid}")
        ok("Output:" in p, f"visual prompt missing output spec: {aid}")
        ok("text" in cells[7].lower(), f"visual negative prompt missing text exclusion: {aid}")

# ---- animation-audio IDs
anim_md = read("animation-audio.md")
anm_rows = re.findall(r"^\| `(ANM-[A-Z]+-\d{3})` \|", anim_md, re.M)
ok(len(anm_rows) == 113 and len(set(anm_rows)) == 113, f"ANM rows expected 113, got {len(anm_rows)}")
ok(set(anm_rows) == {a["id"] for a in anims}, "ANM ids in animation-audio.md differ from spec_anim")
sfx_rows = re.findall(r"^\| `(SFX-[A-Z]+-\d{3})` \|", anim_md, re.M)
ok(len(sfx_rows) == 80 and set(sfx_rows) == {s["id"] for s in sfx_list}, "SFX base rows mismatch")
mus_rows = re.findall(r"^\| `(MUS-\d{3})` \|", anim_md, re.M)
ok(len(mus_rows) == 16 and set(mus_rows) == {m["id"] for m in mus}, "MUS rows mismatch")
hap_rows = re.findall(r"^\| `(HAP-\d{3})` \|", anim_md, re.M)
ok(len(hap_rows) == 7, f"HAP rows expected 7, got {len(hap_rows)}")
# sound / animation IDs referenced in reward map exist
reward_md = read("reward-map.md")
for sid in set(re.findall(r"SFX-[A-Z]+-\d{3}", reward_md)):
    ok(sid in {s["id"] for s in sfx_list}, f"reward-map references unknown SFX {sid}")
for aid in set(re.findall(r"ANM-[A-Z]+-\d{3}", reward_md)):
    ok(aid in set(anm_rows), f"reward-map references unknown ANM {aid}")
for did in set(re.findall(r"`(DM-\d{3})`", reward_md)):
    ok(did in set(dm), f"reward-map unknown DM {did}")

# ---- traceability
trace = list(csv.DictReader((BASE / "registers" / "traceability.csv").open(encoding="utf-8", newline="")))
ok(len(trace) == 142, f"traceability rows expected 142, got {len(trace)}")
t_req = [r for r in trace if r["entity_type"] == "requirement"]
ok(len(t_req) == 36 and {r["entity_id"] for r in t_req} == set(reqs), "traceability requirement rows incomplete")
ok(len({r["entity_id"] for r in trace if r["entity_type"] == "level"}) == 24, "traceability level rows expected 24")
ok(len({r["entity_id"] for r in trace if r["entity_type"] == "screen"}) == 20, "traceability screen rows expected 20")
ok(len({r["entity_id"] for r in trace if r["entity_type"] == "character"}) == 24, "traceability character rows expected 24")
reuse = list(csv.DictReader((BASE / "reuse-register.csv").open(encoding="utf-8", newline="")))
comp_ids = {r["component_id"] for r in reuse}
ok(len(reuse) == 30, f"reuse rows expected 30, got {len(reuse)}")
for r in trace:
    for k in ("requirement_id", "design_id", "system_id", "component_id", "asset_or_data_id", "test_id"):
        ok(bool(r[k].strip()), f"traceability {r['entity_type']}/{r['entity_id']} empty {k}")
    for tok in re.findall(r"TC-[A-Z0-9]+-\d{3}", r["test_id"]):
        ok(tok in tc_set, f"traceability unknown test {tok} in {r['entity_id']}")
    for tok in re.findall(r"REQ-\d{3}", r["requirement_id"]):
        ok(tok in set(reqs), f"traceability unknown REQ {tok} in {r['entity_id']}")
    for tok in re.findall(r"(?:GAME|ORG)-[A-Z]+-?\d+", r["component_id"] + ";" + r["system_id"]):
        ok(tok in comp_ids, f"traceability unknown component {tok} in {r['entity_id']}")

# ---- required phrases and honest status
for rel, phrases in {
    "PROGRESS.md": ["one-go", "PASS — zero missing prompts", "HOLD — awaiting prototype test results", "HOLD — verification pending", "543"],
    "GAME-DESIGN.md": ["HOLD — awaiting prototype test results", "HOLD — verification pending", "543 generated outputs", "143", "112"],
    "deliverable-manifest.md": ["543", "143", "112", "N/A — module NOT APPLICABLE", "26 deliverables Written"],
    "profile.md": ["Experience Hypothesis", "Preset", "Standard", "OQ-010"],
    "module-activation.md": ["19 ACTIVE / 4 NOT APPLICABLE / 0 BLOCKED"],
}.items():
    text = read(rel)
    for ph in phrases:
        ok(ph in text, f"{rel}: expected phrase missing: {ph}")

# ---- forbidden placeholders
for rel in REQUIRED_FILES:
    if rel.endswith(".md") or rel.endswith(".csv"):
        text = read(rel)
        for bad in ["TBD", "TODO", "FIXME", "Lorem ipsum"]:
            ok(bad not in text, f"{rel}: forbidden placeholder token '{bad}'")
        ok("? no" not in text, f"{rel}: editing artifact")

if ERRORS:
    print(f"FAIL — {len(ERRORS)} error(s) out of {CHECKS} checks")
    for e in ERRORS[:80]:
        print("  -", e)
    sys.exit(1)
print(f"PASS — {CHECKS} checks across {len(REQUIRED_FILES)} package files")
print(f"  REQ 36 · ASM 24 · DEC 26 · OQ 18 · RSK 16 · POL 14 · ETH 46 · TC 112 · DM 27 · ANL 34")
print(f"  Commissions 24 · Items 143 · Recipes 69 · Cast 24 · Beats 57 · Screens 20 · ANM 113 · SFX 80 base/125 outputs · MUS 16/19 · HAP 7")
print(f"  Asset engine: 543 generated prompts + 91 source-only; register 281 rows; traceability {len(trace)} rows")
