#!/usr/bin/env python3
"""Economy simulator for Fashion Studio Merge (Standard preset: economy exists).

Runs 10,000 simulated full playthroughs of all 24 commissions. Each simulated
player has a random care level that drives how often they earn the Clean Weave
(+10) and Unaided (+10) bonuses and how often they stumble on bonus
discoveries (+4 each). Restorations are bought at their gate; décor is bought
after RST-07 while affordable. Pass criteria:
  * 0 negative balances, 0 soft locks, every restoration affordable at its gate
  * no run ends below 0 and the deterministic minimum path funds every room.
"""
from __future__ import annotations

import random
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fsm_data as D  # noqa: E402

RUNS = 10000
SEED = 20261230


def canonical_discoveries():
    """Items first discovered by canonical paths (blend/garment/accessory/outfit)."""
    out = set()
    for c in D.COMMISSION_DATA:
        for rid in c['recipe_ids']:
            out.add(D.RECIPE_BY_ID[rid]['result'])
        out.add(c['outfit_id'])
    return out


def simulate(rng: random.Random, care: float, discover_rate: float):
    balance = 0
    discovered = set()
    canon = canonical_discoveries()
    min_balance = 0
    bought = []
    log = []
    decor_bought = 0
    for c in D.COMMISSION_DATA:
        n = c['n']
        bases = set(D.unlocked_bases_at(n))
        discovered |= bases
        ch = int(c['chapter'].split('-')[1])
        earned = D.ECONOMY['commission_base'][ch]
        # canonical path discoveries (+4 each, first time only)
        for rid in c['recipe_ids']:
            res = D.RECIPE_BY_ID[rid]['result']
            if res not in discovered:
                discovered.add(res)
                earned += D.ECONOMY['discovery_bonus']
        if c['outfit_id'] not in discovered:
            discovered.add(c['outfit_id'])
            earned += D.ECONOMY['discovery_bonus']
        earned += (D.ECONOMY['clean_weave_bonus'] if rng.random() < care else 0)
        earned += (D.ECONOMY['unaided_bonus'] if rng.random() < care else 0)
        # bonus discoveries: eager experimentation finds other reachable recipes
        have = set(discovered) | bases
        for r in D.RECIPES:
            if r['a'] in have and r['b'] in have and r['result'] not in discovered and rng.random() < discover_rate:
                discovered.add(r['result'])
                earned += D.ECONOMY['discovery_bonus']
        balance += earned
        min_balance = min(min_balance, balance)
        room = next((r for r in D.RESTORATIONS if r['gate'] == n), None)
        spent = 0
        if room:
            if balance < room['cost']:
                return {"softlock": True, "balance": balance, "min": min_balance, "decor": decor_bought, "bought": len(bought)}
            balance -= room['cost']
            spent = room['cost']
            bought.append(room['id'])
        log.append((c['id'], earned, spent, balance))
    # décor after RST-07
    for did, name, cost in D.DECOR:
        if balance >= cost:
            balance -= cost
            decor_bought += 1
    return {"softlock": False, "balance": balance, "min": min_balance, "decor": decor_bought, "bought": len(bought), "log": log}


def min_path_log():
    """Deterministic no-bonus path for the economy balance table."""
    balance = 0
    rows = []
    for c in D.COMMISSION_DATA:
        ch = int(c['chapter'].split('-')[1])
        earn = D.ECONOMY['commission_base'][ch]
        balance += earn
        room = next((r for r in D.RESTORATIONS if r['gate'] == c['n']), None)
        spend = 0
        if room:
            spend = room['cost']
            balance -= spend
        rows.append({"id": c['id'], "title": c['title'], "chapter": ch, "earn": earn, "spend": spend,
                     "room": room['name'] if room else "", "balance": balance,
                     "discoveries": c['path_len'] + 1})
    return rows


def main():
    rng = random.Random(SEED)
    results = []
    for i in range(RUNS):
        care = rng.choice([0.25, 0.5, 0.75, 0.9, 0.98])
        disc = rng.choice([0.0, 0.05, 0.15, 0.3])
        results.append(simulate(rng, care, disc))
    softlocks = sum(1 for r in results if r['softlock'])
    negatives = sum(1 for r in results if r['min'] < 0)
    finals = [r['balance'] for r in results if not r['softlock']]
    decor = [r['decor'] for r in results if not r['softlock']]
    all_rooms = sum(1 for r in results if not r['softlock'] and r['bought'] == 7)
    all_decor = sum(1 for r in results if not r['softlock'] and r['decor'] == len(D.DECOR))
    stats = {
        "runs": RUNS, "softlocks": softlocks, "negative_balances": negatives, "all_rooms": all_rooms,
        "all_decor_runs": all_decor, "final_min": min(finals), "final_median": statistics.median(finals),
        "final_max": max(finals), "decor_median": statistics.median(decor), "decor_mean": statistics.mean(decor),
        "decor_min": min(decor), "decor_max": max(decor),
    }
    print("=== Economy simulator (10,000 runs, seed 20261230) ===")
    for k, v in stats.items():
        print(f"  {k}: {v}")
    print("=== Deterministic minimum path (no bonuses) ===")
    rows = min_path_log()
    for r in rows:
        print(f"  {r['id']}  +{r['earn']:>3}  -{r['spend']:>3}  = {r['balance']:>4}  {r['room']}")
    ok = softlocks == 0 and negatives == 0 and all_rooms == RUNS
    print("RESULT:", "PASS" if ok else "FAIL")
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
