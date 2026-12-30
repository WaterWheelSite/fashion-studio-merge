#!/usr/bin/env python3
"""Verify the Fashion Studio Merge catalog, Weave Law, commissions and economy math."""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fsm_data as D  # noqa: E402

ERRORS: list[str] = []
CHECKS = 0


def ok(cond: bool, msg: str) -> None:
    global CHECKS
    CHECKS += 1
    if not cond:
        ERRORS.append(msg)


def aura_sorted(codes):
    return sorted(set(codes), key=D.AURA_ORDER.index)


def verify_catalog():
    items = D.ITEMS
    ok(len(items) == 143, f"expected 143 items, got {len(items)}")
    ok(len({i['id'] for i in items}) == len(items), "duplicate item ids")
    ok([i['id'] for i in items] == [f"ITM-{n:03d}" for n in range(1, len(items) + 1)], "item ids not sequential")
    ok(len({i['name'] for i in items}) == len(items), "duplicate item names")
    for it in items:
        ok(it['kind'] in {"CLOTH", "TRIM", "KEEPSAKE", "GARMENT", "ACCESSORY", "OUTFIT"}, f"{it['id']} bad kind")
        ok(it['tier'] in {"BASE", "REFINED", "KEEPSAKE", "GARMENT", "ACCESSORY", "OUTFIT"}, f"{it['id']} bad tier")
        ok(all(a in D.AURAS for a in it['aura']), f"{it['id']} bad aura {it['aura']}")
        ok(len(it['aura']) <= 2, f"{it['id']} more than 2 auras")
        ok(it['aura'] == aura_sorted(it['aura']), f"{it['id']} aura not sorted")
        ok(bool(it['detail'].strip()) and bool(it['flavour'].strip()), f"{it['id']} missing detail/flavour")
    # kind -> tier consistency
    for it in items:
        if it['tier'] == 'BASE':
            ok(it['kind'] in ('CLOTH', 'TRIM'), f"{it['id']} base item must be cloth or trim")
        if it['tier'] == 'REFINED':
            ok(it['kind'] == 'CLOTH', f"{it['id']} refined must be cloth")
        if it['kind'] == 'KEEPSAKE':
            ok(it['tier'] == 'KEEPSAKE', f"{it['id']} keepsake tier mismatch")
        if it['kind'] in ('GARMENT', 'ACCESSORY', 'OUTFIT'):
            ok(it['tier'] == it['kind'], f"{it['id']} tier/kind mismatch")
    counts = Counter(it['tier'] for it in items)
    ok(counts['BASE'] == 26, f"base items expected 26, got {counts['BASE']}")
    ok(counts['KEEPSAKE'] == 24, f"keepsakes expected 24, got {counts['KEEPSAKE']}")
    ok(counts['REFINED'] == 21, f"blends expected 21, got {counts['REFINED']}")
    ok(counts['GARMENT'] == 24, f"garments expected 24, got {counts['GARMENT']}")
    ok(counts['ACCESSORY'] == 24, f"accessories expected 24, got {counts['ACCESSORY']}")
    ok(counts['OUTFIT'] == 24, f"outfits expected 24, got {counts['OUTFIT']}")
    for a in D.AURA_ORDER:
        ok(any(a in it['aura'] for it in items), f"aura {a} unused")
    return counts


def verify_recipes():
    recipes = D.RECIPES
    ok(len(recipes) == 69, f"expected 69 recipes, got {len(recipes)}")
    ok(len({r['id'] for r in recipes}) == len(recipes), "duplicate recipe ids")
    pairs = {}
    shapes = Counter(r['shape'] for r in recipes)
    ok(shapes['BLEND'] == 21 and shapes['TAILOR'] == 24 and shapes['ADORN'] == 21 and shapes['SCARF'] == 3,
       f"shape counts unexpected: {dict(shapes)}")
    for r in recipes:
        ia, ib, ir = D.ITEM_BY_ID[r['a']], D.ITEM_BY_ID[r['b']], D.ITEM_BY_ID[r['result']]
        ok(ia['id'] != ib['id'], f"{r['id']} combines one item with itself")
        key = tuple(sorted((ia['id'], ib['id'])))
        ok(key not in pairs, f"{r['id']} duplicate ingredient pair of {pairs.get(key)}")
        pairs[key] = r['id']
        ka, kb = {ia['kind'], ib['kind']}, {ib['kind']}
        if r['shape'] == 'BLEND':
            ok(ia['kind'] == 'CLOTH' and ib['kind'] == 'CLOTH' and ir['kind'] == 'CLOTH', f"{r['id']} blend kinds")
        elif r['shape'] == 'TAILOR':
            ok(sorted([ia['kind'], ib['kind']]) == ['CLOTH', 'TRIM'] or {ia['kind'], ib['kind']} == {'CLOTH', 'TRIM'},
               f"{r['id']} tailor kinds")
            ok(ir['kind'] == 'GARMENT', f"{r['id']} tailor result kind")
        elif r['shape'] == 'ADORN':
            ok(ia['kind'] == 'TRIM' and ib['kind'] == 'TRIM' and ir['kind'] == 'ACCESSORY', f"{r['id']} adorn kinds")
        elif r['shape'] == 'SCARF':
            ok({ia['kind'], ib['kind']} == {'CLOTH', 'KEEPSAKE'} and ir['kind'] == 'ACCESSORY', f"{r['id']} scarf kinds")
        else:
            ok(False, f"{r['id']} unknown shape {r['shape']}")
        union = aura_sorted(ia['aura'] + ib['aura'])
        ok(len(union) <= 2, f"{r['id']} union has >2 auras: {union}")
        ok(ir['aura'] == union, f"{r['id']} Weave Law violated: result {ir['aura']} != union {union}")
        ok(ir['tier'] != 'BASE' and ir['tier'] != 'KEEPSAKE' and ir['tier'] != 'OUTFIT', f"{r['id']} bad result tier")
        ok(r['commission'] in D.COMMISSION_BY_ID, f"{r['id']} unknown commission")
    return pairs


def verify_commissions():
    cms = D.COMMISSION_DATA
    ok(len(cms) == 24, f"expected 24 commissions, got {len(cms)}")
    ok([c['id'] for c in cms] == [f"CMS-{1 + i // 6:02d}-{1 + i % 6:02d}" for i in range(24)], "commission ids not ordered")
    ok([c['n'] for c in cms] == list(range(1, 25)), "commission numbers not 1..24")
    for c in cms:
        ok(c['ctype'] in {'tutorial', 'standard', 'story'}, f"{c['id']} bad type")
        ok(c['tier'] in {'TUTORIAL', 'EASY', 'MEDIUM', 'HARD', 'EXPERT'}, f"{c['id']} bad tier")
        ok(len(c['garment_aura']) == len(set(c['garment_aura'])), f"{c['id']} garment aura repeat")
        ok(len(c['accessory_aura']) == len(set(c['accessory_aura'])), f"{c['id']} accessory aura repeat")
        ok(D.ITEM_BY_ID[c['garment_id']]['aura'] == aura_sorted(c['garment_aura']), f"{c['id']} garment aura mismatch")
        ok(D.ITEM_BY_ID[c['accessory_id']]['aura'] == aura_sorted(c['accessory_aura']), f"{c['id']} accessory aura mismatch")
        ok(D.ITEM_BY_ID[c['keepsake']]['kind'] == 'KEEPSAKE', f"{c['id']} keepsake kind")
        ok(D.ITEM_BY_ID[c['outfit_id']]['tier'] == 'OUTFIT', f"{c['id']} outfit kind")
        ok(c['path_len'] in (2, 3), f"{c['id']} path length unexpected")
        ok(bool(c['brief'].strip()) and bool(c['clue_garment'].strip()) and bool(c['clue_accessory'].strip())
           and bool(c['clue_keepsake'].strip()) and bool(c['note'].strip()), f"{c['id']} empty brief/clue/note")
    # garment requirements distinct; accessory requirements distinct
    g_reqs = [tuple(aura_sorted(c['garment_aura'])) for c in cms]
    a_reqs = [tuple(aura_sorted(c['accessory_aura'])) for c in cms]
    ok(len(set(g_reqs)) == 24, "garment aura requirements are not all distinct")
    ok(len(set(a_reqs)) == 24, "accessory aura requirements are not all distinct")
    # global uniqueness: exactly one item of the socket kind carries each required aura set
    for c in cms:
        g = [i for i in D.ITEMS if i['kind'] == 'GARMENT' and aura_sorted(i['aura']) == aura_sorted(c['garment_aura'])]
        a = [i for i in D.ITEMS if i['kind'] == 'ACCESSORY' and aura_sorted(i['aura']) == aura_sorted(c['accessory_aura'])]
        ok(len(g) == 1 and g[0]['id'] == c['garment_id'], f"{c['id']} garment socket not unique: {[x['name'] for x in g]}")
        ok(len(a) == 1 and a[0]['id'] == c['accessory_id'], f"{c['id']} accessory socket not unique: {[x['name'] for x in a]}")
    # type / tier distribution
    ok(sum(1 for c in cms if c['ctype'] == 'tutorial') == 1, "expected exactly one tutorial commission")
    ok(sum(1 for c in cms if c['ctype'] == 'story') == 5, "expected 5 story commissions")
    tiers = Counter(c['tier'] for c in cms)
    ok(tiers == Counter({'TUTORIAL': 1, 'EASY': 5, 'MEDIUM': 6, 'HARD': 6, 'EXPERT': 6}), f"tier distribution: {dict(tiers)}")
    for ch in D.CHAPTERS:
        cs = [c for c in cms if c['chapter'] == ch['id']]
        ok(len(cs) == 6, f"{ch['id']} expected 6 commissions")
        ok(cs[-1]['ctype'] == 'story', f"{ch['id']} last commission must be story type")


def verify_reachability():
    """Replay all 24 commissions in order on a pure rules model."""
    cms = D.COMMISSION_DATA
    discovered: set[str] = set()
    keep = 0
    for c in cms:
        n = c['n']
        discovered |= set(D.unlocked_bases_at(n))
        crate = set(D.crate_at(n))
        avail = crate | discovered
        # fixpoint of all recipes whose ingredients are available
        changed = True
        while changed:
            changed = False
            for r in D.RECIPES:
                if r['a'] in avail and r['b'] in avail and r['result'] not in avail:
                    avail.add(r['result'])
                    changed = True
        ok(c['garment_id'] in avail, f"{c['id']} garment {c['garment_name']} unreachable")
        ok(c['accessory_id'] in avail, f"{c['id']} accessory {c['accessory_name']} unreachable")
        ok(c['keepsake'] in crate, f"{c['id']} keepsake missing from crate")
        # canonical path replays in order from the crate + prior discoveries
        have = set(crate) | discovered
        for rid in c['recipe_ids']:
            r = D.RECIPE_BY_ID[rid]
            ok(r['a'] in have and r['b'] in have, f"{c['id']} canonical step {rid} ingredients missing")
            ok(r['result'] not in have, f"{c['id']} canonical step {rid} result {r['result_name']} already known")
            have.add(r['result'])
        for rid in c['recipe_ids']:
            r = D.RECIPE_BY_ID[rid]
            if rid == c['recipe_ids'][-1] or rid == c['recipe_ids'][-2]:
                pass
        # canonical recipe set == the NEW discoveries of the canonical path
        new_items = [D.RECIPE_BY_ID[rid]['result'] for rid in c['recipe_ids']] + [c['outfit_id']]
        ok(len(new_items) == c['path_len'] + 1, f"{c['id']} discovery count mismatch")
        ok(len(set(new_items)) == len(new_items), f"{c['id']} duplicate canonical discovery")
        # before this commission, its target garment/accessory must not have been discovered
        ok(c['garment_id'] not in discovered, f"{c['id']} garment was discoverable before the commission")
        ok(c['accessory_id'] not in discovered, f"{c['id']} accessory was discoverable before the commission")
        discovered |= set(new_items) | {c['keepsake']}
        # keep = base x crate (bases are auto-discovered when unlocked)
        keep += 1
    ok(len(discovered) == 143, f"total discoverable items after all 24 commissions: {len(discovered)}")
    ok(keep == 24, "commission count")
    # no recipe is left unused by its own commission's chain or bonus discovery
    used = set()
    for c in cms:
        used |= set(c['recipe_ids'])
    ok(used == {r['id'] for r in D.RECIPES}, "some recipe is not on any canonical commission path")
    return discovered


def verify_restorations_and_economy():
    E = D.ECONOMY
    ok([r['id'] for r in D.RESTORATIONS] == [f"RST-{i:02d}" for i in range(1, 8)], "restoration ids")
    ok([r['gate'] for r in D.RESTORATIONS] == sorted(r['gate'] for r in D.RESTORATIONS), "restoration gates not ordered")
    ok(all(r['cost'] > 0 for r in D.RESTORATIONS), "restoration cost must be positive")
    # every unlock item exists as a base item and is mapped to that restoration
    for r in D.RESTORATIONS:
        for name in r['unlocks']:
            ok(name in D.ITEM_BY_NAME, f"{r['id']} unlock unknown item {name}")
            if name in D.ITEM_BY_NAME:
                ok(D.ITEM_BY_NAME[name]['source'] == r['id'], f"{r['id']} unlock {name} has different source")
    # every base item is unlocked exactly once
    locked = [i['name'] for i in D.ITEMS if i['tier'] == 'BASE' and i['source'].startswith('RST-')]
    unlocked = [n for r in D.RESTORATIONS for n in r['unlocks']]
    ok(sorted(locked) == sorted(unlocked), "base unlock table mismatch")
    # an unlock needed by commission n must be gated at or before n-1
    for c in D.COMMISSION_DATA:
        crate_names = {D.ITEM_BY_ID[i]['name'] for i in D.crate_at(c['n'])}
        for rid in c['recipe_ids']:
            r = D.RECIPE_BY_ID[rid]
            for nm in (r['a_name'], r['b_name']):
                it = D.ITEM_BY_NAME[nm]
                if it['tier'] == 'BASE':
                    ok(nm in crate_names, f"{c['id']} canonical ingredient {nm} not yet unlocked")
    # minimum (no-bonus) economy: base rewards must fund every restoration at its gate
    bal = 0
    gate_bal = {}
    for c in D.COMMISSION_DATA:
        ch = int(c['chapter'].split('-')[1])
        bal += E['commission_base'][ch]
        for r in D.RESTORATIONS:
            if r['gate'] == c['n']:
                ok(bal >= r['cost'], f"{r['id']} costs {r['cost']} but min balance at gate is {bal}")
                bal -= r['cost']
                gate_bal[r['id']] = bal
    total_cost = sum(r['cost'] for r in D.RESTORATIONS)
    ok(total_cost == 610, f"total restoration cost expected 610, got {total_cost}")
    ok(bal >= 0, "negative minimum balance")
    # maximum realistic earnings vs decor
    decor_cost = sum(d[2] for d in D.DECOR)
    max_bonus = 24 * (E['clean_weave_bonus'] + E['unaided_bonus']) + 93 * E['discovery_bonus']
    max_total = sum(E['commission_base'][int(c['chapter'].split('-')[1])] for c in D.COMMISSION_DATA) + max_bonus
    ok(max_total - total_cost >= 0, "max earnings cannot pay restorations")
    return gate_bal, total_cost, max_total, decor_cost


def main():
    counts = verify_catalog()
    verify_recipes()
    verify_commissions()
    discovered = verify_reachability()
    gate_bal, total_cost, max_total, decor_cost = verify_restorations_and_economy()
    if ERRORS:
        print(f"FAIL — {len(ERRORS)} error(s) out of {CHECKS} checks")
        for e in ERRORS[:60]:
            print("  -", e)
        sys.exit(1)
    print(f"PASS — {CHECKS} checks")
    print(f"  Items {len(D.ITEMS)} (base {counts['BASE']}, keepsake {counts['KEEPSAKE']}, blend {counts['REFINED']}, "
          f"garment {counts['GARMENT']}, accessory {counts['ACCESSORY']}, outfit {counts['OUTFIT']})")
    print(f"  Recipes {len(D.RECIPES)} · Commissions {len(D.COMMISSION_DATA)} · Discoverable {len(discovered)}/143")
    print(f"  Restorations 7 (total {total_cost} Sparks) · Décor 12 (total {decor_cost}) · max earnings {max_total}")
    path_lens = Counter(c['path_len'] for c in D.COMMISSION_DATA)
    print(f"  Canonical weave steps per commission: {dict(path_lens)}")


if __name__ == "__main__":
    main()
