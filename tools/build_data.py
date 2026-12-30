#!/usr/bin/env python3
"""Write the machine-readable game data under .docs/gameplan/data/."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / ".docs" / "gameplan" / "data"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fsm_data as D  # noqa: E402
import fsm_story as S  # noqa: E402

EXPECTED_TIME = {"TUTORIAL": 180, "EASY": 240, "MEDIUM": 330, "HARD": 420, "EXPERT": 510}
STORY_BONUS_TIME = 60
FULL_SAMPLES = {"CMS-01-01", "CMS-01-03", "CMS-01-06", "CMS-02-01", "CMS-02-05", "CMS-03-02", "CMS-04-03", "CMS-04-06"}


def kind_word(kind):
    return {"CLOTH": "cloth", "TRIM": "trim", "KEEPSAKE": "keepsake", "GARMENT": "garment",
            "ACCESSORY": "accessory", "OUTFIT": "outfit"}[kind]


def build_hints(c):
    it = D.ITEM_BY_ID
    g = it[c["garment_id"]]
    a = it[c["accessory_id"]]
    k = it[c["keepsake"]]
    aura_hint = (f"Garment socket wants exactly {D.aura_names(c['garment_aura'])}. "
                 f"Accessory socket wants exactly {D.aura_names(c['accessory_aura'])}. "
                 f"Only one garment and one accessory in Veloria carry exactly those colours.")
    nudge, answer = [], []
    for i, rid in enumerate(c["recipe_ids"], start=1):
        r = D.RECIPE_BY_ID[rid]
        ia, ib = it[r["a"]], it[r["b"]]
        bw = kind_word(ib["kind"])
        b_aura = D.aura_names(ib["aura"]) if ib["aura"] else "grey (no aura)"
        if r["shape"] == "BLEND":
            nudge.append(f"Step {i}: blend {ia['name']} with a {bw} that carries {b_aura}.")
        elif r["shape"] == "TAILOR":
            nudge.append(f"Step {i}: tailor {ia['name']} with a {bw} that carries {b_aura}.")
        elif r["shape"] == "ADORN":
            nudge.append(f"Step {i}: adorn {ia['name']} with a {bw} that carries {b_aura}.")
        elif r["shape"] == "SCARF":
            nudge.append(f"Step {i}: fold {ia['name']} with the keepsake ({b_aura}).")
        answer.append(f"Weave {ia['name']} + {ib['name']} = {r['result_name']}.")
    nudge.append(f"Dress the mannequin: {g['name']} in the garment socket, {a['name']} in the accessory socket, "
                 f"{k['name']} in the heart socket, then press Present Outfit.")
    answer.append(f"Place {g['name']} + {a['name']} + {k['name']} on the mannequin and press Present Outfit.")
    return {"aura": aura_hint, "nudge": nudge, "answer": answer}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cat = {
        "schema": "fsm-catalog/1",
        "generated": D.DATE,
        "game": D.TITLE,
        "aura_order": D.AURA_ORDER,
        "auras": D.AURAS,
        "grey": D.GREY,
        "weave_law": {
            "shapes": {
                "BLEND": {"inputs": ["CLOTH", "CLOTH"], "output": "CLOTH"},
                "TAILOR": {"inputs": ["CLOTH", "TRIM"], "output": "GARMENT"},
                "ADORN": {"inputs": ["TRIM", "TRIM"], "output": "ACCESSORY"},
                "SCARF": {"inputs": ["CLOTH", "KEEPSAKE"], "output": "ACCESSORY"},
            },
            "aura_rule": "aura(result) = union(aura(a), aura(b)); |union| <= 2; grey items carry []",
            "identical_pair": "forbidden (a thread paired with itself makes a knot)",
        },
        "items": [{
            "id": i["id"], "name": i["name"], "kind": i["kind"], "tier": i["tier"],
            "aura": i["aura"], "aura_names": D.aura_names(i["aura"]), "grey": len(i["aura"]) == 0,
            "detail": i["detail"], "flavour": i["flavour"], "source": i["source"], "chapter": i["chapter"],
        } for i in D.ITEMS],
        "recipes": [{
            "id": r["id"], "shape": r["shape"], "commission": r["commission"],
            "ingredients": [r["a"], r["b"]], "ingredient_names": [r["a_name"], r["b_name"]],
            "result": r["result"], "result_name": r["result_name"], "result_aura": r["result_aura"],
        } for r in D.RECIPES],
        "chapters": D.CHAPTERS,
        "restorations": D.RESTORATIONS,
        "decor": [{"id": d[0], "name": d[1], "cost": d[2]} for d in D.DECOR],
        "economy": {
            "currency": {"id": "CUR-01", "name": "Sparks", "start": D.ECONOMY["start_balance"], "cap": D.ECONOMY["cap"]},
            "commission_base_by_chapter": {str(k): v for k, v in D.ECONOMY["commission_base"].items()},
            "discovery_bonus": D.ECONOMY["discovery_bonus"],
            "clean_weave_bonus": D.ECONOMY["clean_weave_bonus"],
            "unaided_bonus": D.ECONOMY["unaided_bonus"],
        },
    }
    (OUT / "catalog.json").write_text(json.dumps(cat, ensure_ascii=False, indent=1), encoding="utf-8")

    cms_out = []
    prev_bases = set()
    for c in D.COMMISSION_DATA:
        n = c["n"]
        crate = D.crate_at(n)
        base_now = set(D.unlocked_bases_at(n))
        new_bases = sorted(base_now - prev_bases)
        prev_bases = base_now
        refs = S.story_refs_for_commission(c["id"])
        assert len(refs) == 2, f"{c['id']} story refs {refs}"
        cms_out.append({
            "id": c["id"], "n": n, "chapter": c["chapter"], "title": c["title"],
            "type": c["ctype"], "tier": c["tier"], "customer": c["customer"],
            "brief": c["brief"],
            "blueprint": {
                "garment": {"kind": "GARMENT", "aura": c["garment_aura"], "aura_names": D.aura_names(c["garment_aura"]),
                            "clue": c["clue_garment"], "solution_item": c["garment_id"], "solution_name": c["garment_name"]},
                "accessory": {"kind": "ACCESSORY", "aura": c["accessory_aura"], "aura_names": D.aura_names(c["accessory_aura"]),
                              "clue": c["clue_accessory"], "solution_item": c["accessory_id"], "solution_name": c["accessory_name"]},
                "keepsake": {"item": c["keepsake"], "name": c["keepsake_name"], "clue": c["clue_keepsake"]},
            },
            "outfit_item": c["outfit_id"], "outfit_name": c["outfit_name"],
            "crate": crate, "crate_names": [D.ITEM_BY_ID[i]["name"] for i in crate], "new_bases": new_bases,
            "canonical_weaves": [{
                "recipe": rid, "shape": D.RECIPE_BY_ID[rid]["shape"],
                "a": D.RECIPE_BY_ID[rid]["a"], "b": D.RECIPE_BY_ID[rid]["b"],
                "result": D.RECIPE_BY_ID[rid]["result"],
                "text": f"{D.RECIPE_BY_ID[rid]['a_name']} + {D.RECIPE_BY_ID[rid]['b_name']} = {D.RECIPE_BY_ID[rid]['result_name']}",
            } for rid in c["recipe_ids"]],
            "discoveries": [D.RECIPE_BY_ID[rid]["result"] for rid in c["recipe_ids"]] + [c["outfit_id"]],
            "hints": build_hints(c),
            "margin_note": c["note"],
            "expected_time_s": EXPECTED_TIME[c["tier"]] + (STORY_BONUS_TIME if c["ctype"] == "story" else 0),
            "reward_base_sparks": D.ECONOMY["commission_base"][int(c["chapter"].split("-")[1])],
            "full_sample": c["id"] in FULL_SAMPLES,
            "story": {"intro": refs[0], "outro": refs[1]},
        })
    doc = {
        "schema": "fsm-commission/1",
        "generated": D.DATE,
        "rules": {
            "sockets": ["garment", "accessory", "keepsake"],
            "socket_match": "exact aura set equality and exact kind",
            "fail_condition": "none - wrong pairs return their items with no cost",
            "hints": "free, unlimited, three tiers generated from the canonical solution",
        },
        "commissions": cms_out,
    }
    (OUT / "commissions.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")

    n_weaves = sum(len(c["canonical_weaves"]) for c in cms_out)
    print(f"Wrote data/catalog.json ({len(cat['items'])} items, {len(cat['recipes'])} recipes)")
    print(f"Wrote data/commissions.json ({len(cms_out)} commissions, {n_weaves} canonical weaves, "
          f"{sum(1 for c in cms_out if c['full_sample'])} full samples)")


if __name__ == "__main__":
    main()
