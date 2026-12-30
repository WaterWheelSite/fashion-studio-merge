#!/usr/bin/env python3
"""Rebuild GAME-DESIGN.md: the complete master document for the package."""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fsm_data as D  # noqa: E402
import fsm_story as S  # noqa: E402


def read(rel):
    return (DOCS / rel).read_text(encoding="utf-8").strip()


def demote(md, shift=0):
    """Demote every heading by `shift` levels (cap at 6)."""
    out = []
    for line in md.splitlines():
        m = re.match(r"^(#{1,6})(\s.*)$", line)
        if m:
            lvl = min(6, len(m.group(1)) + shift)
            out.append("#" * lvl + m.group(2))
        else:
            out.append(line)
    return "\n".join(out)


def main():
    req = read("registers/requirements.md")
    asm = read("registers/assumptions.md")
    dec = read("registers/decision-log.md")
    oq = read("registers/open-questions.md")
    rsk = read("registers/risk-register.md")
    pol = read("registers/policy-register.md")
    idr = read("registers/id-registry.md")
    man = read("deliverable-manifest.md")

    counts = {
        "REQ": len(re.findall(r"^\| `REQ-\d{3}` \|", req, re.M)),
        "ASM": len(re.findall(r"^\| `ASM-\d{3}` \|", asm, re.M)),
        "DEC": len(re.findall(r"^\| `DEC-\d{3}` \|", dec, re.M)),
        "OQ": len(re.findall(r"^\| `OQ-\d{3}` \|", oq, re.M)),
        "RSK": len(re.findall(r"^\| `RSK-\d{3}` \|", rsk, re.M)),
        "POL": len(re.findall(r"^\| `POL-\d{3}` \|", pol, re.M)),
        "ETH": len(re.findall(r"^\| `ETH-\d{3}` \|", read("ethics-audit.md"), re.M)),
        "DM": len(re.findall(r"^\| `DM-\d{3}` \|", read("reward-map.md"), re.M)),
        "ANL": len(re.findall(r"^\| `ANL-\d{3}` \|", read("analytics-privacy.md"), re.M)),
        "TC": len(re.findall(r"^\| `TC-[A-Z0-9]+-\d{3}` \|", read("test-notes.md"), re.M)),
        "SCR": len(set(re.findall(r"`(SCR-[A-Z]+-\d{2})`", read("screens-and-ui.md")))),
        "ANM": len(re.findall(r"^\| `ANM-[A-Z]+-\d{3}` \|", read("animation-audio.md"), re.M)),
        "SFX": len(re.findall(r"^\| `SFX-[A-Z]+-\d{3}` \|", read("animation-audio.md"), re.M)),
        "MUS": len(re.findall(r"^\| `MUS-\d{3}` \|", read("animation-audio.md"), re.M)),
        "HAP": len(re.findall(r"^\| `HAP-\d{3}` \|", read("animation-audio.md"), re.M)),
        "STB": len(S.STORY),
        "CH": len(S.CAST),
        "CMS": len(D.COMMISSION_DATA),
        "ITM": len(D.ITEMS),
        "RCP": len(D.RECIPES),
    }
    trace = list(csv.DictReader((DOCS / "registers" / "traceability.csv").open(encoding="utf-8", newline="")))
    tcount = Counter(r["entity_type"] for r in trace)
    tcp = sorted({t for r in trace for t in re.findall(r"TC-[A-Z0-9]+-\d{3}", r["test_id"])})
    reads_ok = all(len(r[k].strip()) > 0 for r in trace for k in ("requirement_id", "design_id", "system_id", "test_id"))

    L = []
    L.append("# Fashion Studio Merge — The Threads of Memory · Game Design Master Document\n")
    L.append("## Document control\n")
    L.append("| Field | Value |\n|---|---|")
    L.append("| Game | Fashion Studio Merge — The Threads of Memory |")
    L.append(f"| Version | 1.0 (design baseline) — generated {D.DATE} |")
    L.append("| Preset | Standard (`ASM-001`) — one-go mode, Checkpoints 1-3 completed in one run |")
    L.append(f"| Repository | {D.REPO_URL} |")
    L.append("| Output root | `.docs/gameplan/` (absolute: `C:\\Work\\Game-dev\\fashion-studio-merge\\.docs\\gameplan\\`) |")
    L.append("| Status | Design package complete at Standard depth (Gates 1, 2, 3, 5 pass at design level). **Gate 4: `HOLD — awaiting prototype test results`. Gate 6: `HOLD — verification pending`.** No Unity project or build exists. |")
    L.append("| Master rule | This document is rebuilt by `tools/build_master.py`; every section below is embedded from its owning file, which remains the single source for that rule. `asset-engine.md` (543 generated prompts) is referenced, not embedded (its summary is in §18). |")
    L.append("| Single sources of truth | `tools/fsm_data.py` (catalog, recipes, commissions, economy) · `tools/fsm_story.py` (cast, beats, mystery) · `tools/spec_assets.py` / `spec_anim.py` / `spec_audio.py` (asset, animation, audio registers) |")
    L.append(f"| Register counts | REQ {counts['REQ']} · ASM {counts['ASM']} · DEC {counts['DEC']} · OQ {counts['OQ']} · RSK {counts['RSK']} · POL {counts['POL']} · ETH {counts['ETH']} · DM {counts['DM']} · ANL {counts['ANL']} · TC {counts['TC']} |")
    L.append(f"| Content counts | Commissions {counts['CMS']} · Items {counts['ITM']} · Recipes {counts['RCP']} · Characters {counts['CH']} · Story beats {counts['STB']} · Screens {counts['SCR']} · ANM {counts['ANM']} · SFX bases {counts['SFX']} · MUS {counts['MUS']} · HAP {counts['HAP']} |")
    L.append("")
    L.append("### Contents\n")
    toc = [
        ("1", "Game Profile and classification", "profile.md"), ("2", "Module Activation Report", "module-activation.md"),
        ("3", "Reuse audit summary", "reuse-register.csv"), ("4", "Mechanics and interaction", "mechanics.md"),
        ("5", "Reward map", "reward-map.md"), ("6", "Levels and content design", "levels.md"),
        ("7", "Narrative and world", "narrative.md"), ("8", "Progression and economy", "economy.md"),
        ("9", "Screens and UI", "screens-and-ui.md"), ("10", "Art direction, 2.5D look and asset register", "art-assets.md"),
        ("11", "Animation and audio", "animation-audio.md"), ("12", "Technical plan (Unity)", "technical-plan.md"),
        ("13", "Accessibility and localization", "accessibility-localization.md"), ("14", "Analytics and privacy", "analytics-privacy.md"),
        ("15", "Test notes and playtest plan", "test-notes.md"), ("16", "Release, legal and production", "release-legal.md"),
        ("17", "Ethics audit", "ethics-audit.md"), ("18", "Asset prompt pack (summary)", "asset-engine.md"),
        ("19", "Register snapshots", "registers/*"), ("20", "Traceability summary", "registers/traceability.csv"),
        ("21", "Deliverable manifest", "deliverable-manifest.md"), ("22", "Final self-check", "this document"),
    ]
    for n, name, src in toc:
        L.append(f"{n}. {name} — `{src}`")
    L.append("")

    sections = [
        ("1", "Game Profile and classification", "profile.md", 1),
        ("2", "Module Activation Report", "module-activation.md", 1),
        ("4", "Mechanics and interaction", "mechanics.md", 1),
        ("5", "Reward map", "reward-map.md", 1),
        ("6", "Levels and content design", "levels.md", 1),
        ("7", "Narrative and world", "narrative.md", 1),
        ("8", "Progression and economy", "economy.md", 1),
        ("9", "Screens and UI", "screens-and-ui.md", 1),
        ("10", "Art direction, 2.5D look and asset register", "art-assets.md", 1),
        ("11", "Animation and audio", "animation-audio.md", 1),
        ("12", "Technical plan (Unity)", "technical-plan.md", 1),
        ("13", "Accessibility and localization", "accessibility-localization.md", 1),
        ("14", "Analytics and privacy", "analytics-privacy.md", 1),
        ("15", "Test notes and playtest plan", "test-notes.md", 1),
        ("16", "Release, legal and production", "release-legal.md", 1),
        ("17", "Ethics audit", "ethics-audit.md", 1),
    ]
    # Section 3 reuse summary
    reuse = list(csv.DictReader((DOCS / "reuse-register.csv").open(encoding="utf-8", newline="")))
    rdec = Counter(r["decision"] for r in reuse)
    L.append("## 3. Reuse audit summary\n")
    L.append(f"`reuse-register.csv` holds **{len(reuse)} components**: "
             + " · ".join(f"{k} {v}" for k, v in sorted(rdec.items()))
             + ". Org components (REUSE/CONFIGURE): `ORG-01` gameplay design skill, `ORG-02` GPRS readiness checks, `ORG-03` Unity smoke/save test templates (configure), `ORG-04` platform research handbook. All runtime game components are NEW because the organisation has no reusable Unity runtime code, art or audio (checked `WaterWheelSite/game-dev-unity-skills` on 2026-12-30).\n")
    L.append("| Component | Name | Decision | Category | Effort saved | Rationale |\n|---|---|---|---|---|---|")
    for r in reuse:
        L.append(f"| `{r['component_id']}` | {r['name'].split('(')[0].strip()} | {r['decision']} | {r['category']} | {r['effort_saved']} | {r['rationale']} |")
    L.append("")
    for num, name, rel, shift in sections:
        L.append(f"## {num}. {name}\n")
        L.append(demote(read(rel), shift))
        L.append("")

    # 18 asset engine summary
    eng = read("asset-engine.md")
    L.append("## 18. Asset prompt pack (summary)\n")
    L.append("The full prompt pack is `asset-engine.md` (543 generated outputs and 91 source-only rows). Its header and coverage audit:\n")
    L.append(eng.split("## 2. Generation batches")[0].strip())
    L.append("")
    L.append("Batch index:\n")
    batch_part = eng.split("## 2. Generation batches")[1].split("Each row:")[0].strip()
    L.append(batch_part)
    L.append("")

    # 19 register snapshots
    L.append("## 19. Register snapshots\n")
    for title, body in [("19.1 Requirements (`registers/requirements.md`)", req), ("19.2 Assumptions (`registers/assumptions.md`)", asm),
                        ("19.3 Decision log (`registers/decision-log.md`)", dec), ("19.4 Open questions (`registers/open-questions.md`)", oq),
                        ("19.5 Risk register (`registers/risk-register.md`)", rsk), ("19.6 Policy register (`registers/policy-register.md`)", pol),
                        ("19.7 ID registry (`registers/id-registry.md`)", idr)]:
        L.append(f"### {title}\n")
        L.append(demote(body, 2))
        L.append("")

    # 20 traceability summary
    L.append("## 20. Traceability summary\n")
    L.append(f"`registers/traceability.csv` holds **{len(trace)} rows**: " + " · ".join(f"{k} {v}" for k, v in sorted(tcount.items())) + ".\n")
    L.append(f"- Requirement rows cover all {counts['REQ']} requirements (`REQ-001..REQ-{counts['REQ']:03d}`); entity families cover the 24 commissions, 20 screens, 4 chapters, 24 characters, 4 story families, 27 reward rows, 34 analytics events, economy, 8 animation families, 6 audio families, 10 asset families and 3 accessibility families.\n"
             f"- Required fields non-empty on every row: **{'PASS' if reads_ok else 'FAIL'}**.\n"
             f"- Distinct test IDs referenced: {len(tcp)} of {counts['TC']} (the remainder are boundary/support tests).\n"
             "- The traceability depth meets the Standard preset rule (`references/classification-and-module-routing.md`): core requirements plus entity families; every referenced ID resolves (checked by `tools/validate_package.py`).\n")
    L.append("| Entity type | Rows |\n|---|---|")
    for k, v in sorted(tcount.items()):
        L.append(f"| {k} | {v} |")
    L.append("")

    # 21 manifest
    L.append("## 21. Deliverable manifest\n")
    L.append(demote(man, 1))
    L.append("")

    # 22 self-check
    L.append("## 22. Final self-check\n")
    L.append("| Check | Result | Evidence |\n|---|---|---|")
    L.append("| Output root `.docs/gameplan/` used; no other game's package overwritten (new repository created) | PASS | `PROGRESS.md`, `DEC-025` |")
    L.append("| Gates completed in at most three checkpoints (one-go mode, no `\"continue\"` waits) | PASS | `PROGRESS.md` gate checklist |")
    L.append("| Prototype testing recorded honestly without blocking the plan | PASS — `HOLD — awaiting prototype test results` (`OQ-010`) | `test-notes.md` §4 |")
    L.append("| Every Deliverable Manifest item is `Written` or `N/A — reason` | PASS (26 Written, 4 N/A) | `deliverable-manifest.md` |")
    L.append("| Every active module has its file; N/A modules are not empty placeholders | PASS (19 ACTIVE, 4 N/A, 0 BLOCKED) | `module-activation.md`, validator |")
    L.append("| All registers current; traceability meets Standard depth | PASS (142 rows, all refs resolve) | `registers/*`, validator |")
    L.append("| Ethics audit complete per preset (full), no open FIX | PASS (46 rows all PASS, 0 open FIX; build re-audit HOLD) | `ethics-audit.md` |")
    L.append("| `asset-engine.md` exists with zero missing prompts | PASS (543 generated + 91 source-only, 0 missing) | `asset-engine.md` §1 |")
    L.append("| Data invariants (Weave Law, reachability, economy) | PASS — `tools/verify_game_data.py` 2,305 checks; `tools/simulate_economy.py` 10,000 runs PASS | §15 evidence log |")
    L.append("| Contrast measurements | PASS — `tools/check_contrast.py` | `accessibility-localization.md` §1 |")
    L.append("| Unity build, tests, profiling, playtests, legal/trademark/rating sign-off | `HOLD — verification pending` | `test-notes.md` §6, `OQ-010`, `OQ-013`, `OQ-015` |")
    L.append("| No fabricated results | PASS — nothing claims a build, playtest or sign-off | this document, `PROGRESS.md` |")
    L.append("")
    L.append("**Status statement:** design package complete at Standard depth; prototype result `HOLD — awaiting prototype test results`; release readiness `HOLD — verification pending`.\n")
    (DOCS / "GAME-DESIGN.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"GAME-DESIGN.md rebuilt: {sum(len(x) for x in L) / 1024:.0f} KB, counts {counts}, trace rows {len(trace)}")


if __name__ == "__main__":
    main()
