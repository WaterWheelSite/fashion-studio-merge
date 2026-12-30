# Progression and Economy — Fashion Studio Merge: The Threads of Memory

Owner: game designer. Currency, sources and sinks are defined in `tools/fsm_data.py` (`ECONOMY`, `RESTORATIONS`, `DECOR`) and mirrored in `data/catalog.json`. This is a **progression-only premium game**: there are no purchases, no ads, no energy, no timers and no random rewards. The economy exists to pace studio restoration and to reward discovery.

## 1. Progression goals and player choices

- **Goals:** complete 24 commissions (4 chapters), discover up to 143 items (Swatch Book), collect 24 outfits (Gallery), restore 7 studio rooms, and — after all rooms — decorate the studio with 12 optional décor items.
- **Choices:** the order of commissions inside an open chapter (the chapter's 6 nodes open progressively as the previous commission completes, so the order is guided); whether to hunt bonus discoveries (each is +4 Sparks); whether to aim for Clean Weave and Unaided (+10 each); when to spend Sparks on the next room (rooms are bought in fixed story order, so no purchase can dead-end); which décor items to buy after the 7th room (purely cosmetic, player expression).
- **No dominant strategy / no grind:** base rewards alone fund every room before it is needed (proved below); bonuses are optional positive extras, never requirements.

## 2. Currency table

| Currency ID | Name | Purpose | Sources | Sinks | Starting balance | Cap | Psych rationale |
|---|---|---|---|---|---|---|---|
| `CUR-01` | Sparks (Inspiration Sparks) | Pace studio restoration and décor; make discovery feel counted | First completion of each commission: base 30 (Ch1) / 40 (Ch2) / 50 (Ch3) / 60 (Ch4); +4 per first-time discovery (blend, garment, accessory or outfit; 93 possible = 372 max); +10 Clean Weave (zero soft responses in the commission; 240 max); +10 Unaided (no Pattern Notes in the commission; 240 max) | 7 studio restorations in fixed order (total 610); 12 décor items after the 7th room (total 900, optional) | 0 | 9,999 | Goal gradient and visible progress (`references/player-experience-principles.md`, Limited); ownership (endowment, Heuristic) |

Replaying a completed commission pays nothing (`first_clear_only = true`); Free Weave pays nothing. There is no other currency, no premium currency and no paid item.

## 3. Whole-game balance (deterministic minimum path, no bonuses)

Every commission completed once in order, no discovery/Clean Weave/Unaided bonuses, every room bought at its gate. "Discoveries" = canonical new items (blend if any + garment + accessory + outfit) that would earn +4 each in real play.

| Commission | Title | Base Sparks | Discoveries | Spent | Room restored (cost) | Balance after |
|---|---|---|---|---|---|---|
| CMS-01-01 | The Apprentice's Apron | 30 | 3 | - | - | 30 |
| CMS-01-02 | The Postman's Raincloak | 30 | 4 | 30 | The Cutting Room | 30 |
| CMS-01-03 | The Retired Pilot | 30 | 4 | 40 | The Button Tin | 20 |
| CMS-01-04 | The Flower-Seller's Festival Dress | 30 | 4 | - | - | 50 |
| CMS-01-05 | The Ferrywoman's Greatcoat | 30 | 4 | - | - | 80 |
| CMS-01-06 | The Lantern-Maker's Festival Cape | 30 | 4 | 60 | The Music Room | 50 |
| CMS-02-01 | The Lonely Musician | 40 | 4 | - | - | 90 |
| CMS-02-02 | The Ballet Dancer's Tutu | 40 | 4 | 80 | The Velvet Salon | 50 |
| CMS-02-03 | The Opera Singer's Stage Gown | 40 | 4 | 80 | The Bell Loft | 10 |
| CMS-02-04 | The Mayor's Ceremonial Coat | 40 | 4 | - | - | 50 |
| CMS-02-05 | The Palace Archivist's Heritage Coat | 40 | 4 | - | - | 90 |
| CMS-02-06 | The Children's Choir Parade Cape | 40 | 4 | 120 | The Button Archive | 10 |
| CMS-03-01 | The Little Inventor's Flight Suit | 50 | 4 | - | - | 60 |
| CMS-03-02 | The Loom Operator's Rekindled Apron | 50 | 3 | - | - | 110 |
| CMS-03-03 | The Lamplighter's Glow Coat | 50 | 4 | - | - | 160 |
| CMS-03-04 | The Evenhem Clerk's Sunday Coat | 50 | 3 | - | - | 210 |
| CMS-03-05 | The Harbour Chorister's Song Dress | 50 | 4 | - | - | 260 |
| CMS-03-06 | The Master Tailor's Reformer's Coat | 50 | 4 | 200 | Grandma's Attic | 110 |
| CMS-04-01 | The Schoolteacher's First-Day Dress | 60 | 4 | - | - | 170 |
| CMS-04-02 | The Admiral's Greatcoat | 60 | 4 | - | - | 230 |
| CMS-04-03 | The Lightkeeper's Storm Coat | 60 | 4 | - | - | 290 |
| CMS-04-04 | The Music-Box Maker's Waltz Coat | 60 | 4 | - | - | 350 |
| CMS-04-05 | Voss's Firefly Coat | 60 | 4 | - | - | 410 |
| CMS-04-06 | The Forgotten Queen's Childhood Dress | 60 | 4 | - | - | 470 |

- **Totals:** base rewards 1,080; restoration spend 610; minimum ending balance 470 ≥ 0. With all bonuses a player can earn up to 1,080 + 372 + 240 + 240 = **1,932** Sparks (ending 1,322 after rooms), enough to buy all 12 décor items (900) and still hold 422.
- **Pacing checks:** no negative balance at any step (lowest is 10 after CMS-02-03 and CMS-02-06); every room is affordable at its gate on base rewards alone (checked by `tools/verify_game_data.py` and the simulator); no soft lock (rooms are gated by story order and cost nothing else); no dead end (free weaveable pairs always exist; hints are free); no grind (no action is repeated for currency).
- **Free-player completion:** the entire game — 24 commissions, 7 restorations, 143/143 discoveries, the ending and all décor — is completable with no purchase because there is nothing to purchase.
- **Optional-spender path:** `N/A — no purchases exist`.
- **Endowed progress / visible progress:** from the first commission, 3 discoveries of 143 and 1 of 24 outfits are recorded; the map shows the next node and the next room's cost; the mid-game milestone (chapter 2 finale, CMS-02-06) unlocks Free Weave and the Button Archive and is rewarded with a story show — fighting the mid-game slump without pressure.

## 4. Unlock schedule

Commission nodes open in order (node n+1 opens when node n completes); chapters open with their story beat. Restorations open at their gate and cost Sparks. Free Weave opens after CMS-02-06. Décor opens after RST-07.

| Unlock ID | Feature / content | Unlock condition | Exact level or cost | What the player sees before unlock | Psych purpose |
|---|---|---|---|---|---|
| `UNL-01` | Commission CMS-01-01 (tutorial) | New game | Free | Tutorial node lit on the map | Safety |
| `UNL-02` | Restorations RST-01 The Cutting Room | After CMS-01-02 | 30 Sparks | Locked card with "not yet" ribbon and the two materials shown | Goal gradient |
| `UNL-03` | RST-02 The Button Tin | After CMS-01-03 | 40 Sparks | Locked card | Goal gradient |
| `UNL-04` | RST-03 The Music Room (Melody: Opera Satin, Bow Tie) | After CMS-01-06 | 60 Sparks | Locked card | Curiosity |
| `UNL-05` | RST-04 The Velvet Salon (Crown: Midnight Velvet, Gold Thread) | After CMS-02-02 | 80 Sparks | Locked card | Curiosity |
| `UNL-06` | RST-05 The Bell Loft (Bell Button, Crest Button) | After CMS-02-03 | 80 Sparks | Locked card | Goal gradient |
| `UNL-07` | RST-06 The Button Archive (Spark: Tinker's Twill, Copper Wire, Gear Button; grey cloth + grey thread) | After CMS-02-06 | 120 Sparks | Locked card with the Evenhem stamp | Anticipation |
| `UNL-08` | Free Weave sandbox | CMS-02-06 completed | Free | Free Weave banner on the map | Autonomy |
| `UNL-09` | RST-07 Grandma's Attic (Firefly Tulle, Heirloom Lace, Star Sequins; the Last Collection room) | After CMS-03-06 | 200 Sparks | Locked attic door on the studio wall | Mystery |
| `UNL-10` | Décor shelf (12 items) | RST-07 restored | 40-120 Sparks each (total 900) | Décor button with a "studio whole" hint | Self-expression |
| `UNL-11` | Story Replay archive | First beat seen | Free | Tab in the menu | Ownership |
| `UNL-12` | Outfit Gallery | First outfit completed | Free | Locked card silhouettes | Completion |

**Day 1 / Day 7 / Day 30 journey (premium, no daily systems):**

| Day | What the player likely does | What they feel | What they see | Need served | KPI to watch |
|---|---|---|---|---|---|
| Day 1 (first 45-60 min) | Tutorial, Chapter 1 (6 commissions), RST-01..03, first chapter finale show | Delight, competence, "one more commission" | Colour returning to Threadneedle Lane; 3 restored rooms | Curiosity, competence | Tutorial completion, commissions per session, session length distribution |
| Day 7 (returning by choice) | Chapter 2-3, first grey-rekindle commissions, Free Weave, Swatch Book filling | Mastery, empathy for Voss, ownership | Boutique Row parade, Evenhem Plaza, ~60-90 items discovered | Competence, relatedness | Chapter completion pace, hint rate, soft-response rate |
| Day 30 (or after ~3 h) | Chapter 4, the Last Collection, ending, 100% Swatch Book and Gallery, décor | Pride, closure, warmth | Colour flood, all 24 outfits on dress forms, restored studio | Completion, meaning | Ending completion %, 143/143 rate, Thank You Test answer, review sentiment |

## 5. Restoration and collection tree

| ID | Name | Gate (after) | Cost (Sparks) | Unlocks (base materials) | Effect and visible world change | Time to earn for a free player | Trade-off / choice |
|---|---|---|---|---|---|---|---|
| `RST-01` | The Cutting Room | CMS-01-02 | 30 | Feather Trim, Leather Cord | Cutting table, pinned patterns, shears; feather/leather trims join the tray | ~2 commissions (8 min) | Fixed order — no wrong choice possible |
| `RST-02` | The Button Tin | CMS-01-03 | 40 | Petal Button, Pearl Button | Button-jar wall shelf; two button trims | ~3 commissions | Fixed order |
| `RST-03` | The Music Room | CMS-01-06 | 60 | Opera Satin, Bow Tie | Music-room bay with playbill wall; first Melody materials | ~4 commissions | Fixed order |
| `RST-04` | The Velvet Salon | CMS-02-02 | 80 | Midnight Velvet, Gold Thread | Fitting room with mirror and drapes; first Crown materials | ~6 commissions | Fixed order |
| `RST-05` | The Bell Loft | CMS-02-03 | 80 | Bell Button, Crest Button | Rafter loft with shop-bells and signboards | ~7 commissions | Fixed order |
| `RST-06` | The Button Archive | CMS-02-06 | 120 | Tinker's Twill, Copper Wire, Gear Button, Standard-Issue Flannel, Standard-Issue Grey Thread | Card-catalogue drawers and the Evenhem grey trunk; first Spark and grey materials | ~10 commissions | Fixed order |
| `RST-07` | Grandma's Attic | CMS-03-06 | 200 | Firefly Tulle, Heirloom Lace, Star Sequins | The Last Collection room, moonlit attic and cedar wardrobe | ~17 commissions | Fixed order; unlocks Décor |
| `DCR-01`..`DCR-12` | Décor shelf (Lace Window Curtains 40, Brass Reading Lamp 40, Potted Fern 50, Woven Pattern Rug 60, Cat Cushion 60, Button-Jar Shelf 60, Stained-Glass Window 80, Little Music Box 80, Patchwork Wall Quilt 90, Firefly Lanterns 100, Gilded Dress Form 120, Family Portrait Frame 120) | RST-07 | 40-120 each (total 900) | none (cosmetic) | Visible décor pieces in the studio backdrop | post-game surplus | Real self-expression choice: pick what you like |

**Collection progress:** Swatch Book counts are visible from the first discovery (`{found}/143`, per-tab counts); Gallery shows 24 cards with locked silhouettes; the map's district ribbon shows `{done}/6` per district.

## 6. Anti-exploit and integrity

- **Device clock:** the economy has no timer, streak, daily reward or offline earning, so a clock change has no economic effect. Timestamps are only stored for save metadata and analytics; no rule depends on wall-clock time.
- **Double rewards:** `first_clear_only` — a commission's Sparks are granted exactly once, keyed by `commission_id` in the save (`commission_rewards_granted` set); claims are idempotent; the 300 ms button debounce blocks double taps; an interrupted claim at app kill resolves by granting only if the commission ID is not in the granted set.
- **Negative balance:** `Spend(cost)` returns false unless `balance ≥ cost`; balance is clamped to `[0, 9999]` on load and on every award; overflow above the cap is discarded with a toast (never a wrap-around).
- **Save tamper:** local single-player save; editing is possible but harmless (no purchases, no leaderboards, no online state). The loaded balance is clamped and impossible states are repaired (`balance ≥ 0`, counts `≤ 143`, `rooms ⊆ RST-01..07` in order).
- **Dominant strategies, inflation, grind:** no repeatable reward exists (replays pay 0); bonus caps are fixed (372 + 240 + 240); total earnable 1,932 vs total sinks 1,510 → a bounded, non-inflationary currency; there is nothing to grind.
- **Offline / interrupted claim:** all state is local; save after every award and purchase (atomic write, `GAME-SAVE-14`).

## 7. Economy simulator (Standard preset: economy exists)

`python tools/simulate_economy.py` — 10,000 simulated full playthroughs, seed 20261230. Each run samples a care level (clean/unaided bonus probability 0.25-0.98) and an exploration rate (bonus discovery probability 0.0-0.3 per eligible recipe); canonical discoveries always pay +4; restorations are bought at their gate; décor is bought after RST-07 while affordable.

| Metric | Result | Pass criterion | Status |
|---|---|---|---|
| Runs | 10,000 | 10,000 | PASS |
| Soft locks (a restoration unaffordable at its gate) | 0 | 0 | PASS |
| Negative balances | 0 | 0 | PASS |
| Runs restoring all 7 rooms | 10,000 / 10,000 | 10,000 | PASS |
| Final balance min / median / max | 2 / 302 / 422 (after décor purchases) | min ≥ 0 | PASS |
| Décor items bought (min / median / mean / max) | 11 / 12 / 11.998 / 12 | no run below 11 | PASS |
| Runs buying all 12 décor items | 9,981 / 10,000 | informational (optional sink) | PASS |
| Deterministic no-bonus minimum path | ends at 470 Sparks after all rooms | ≥ 0 | PASS |

Simulator result: **PASS — 0 soft locks, 0 negative balances, 10,000/10,000 runs restore every room.** The simulator covers free players only; there are no spender cohorts because no purchases exist.

## 8. Acceptance checklist

- [x] Every currency, source and sink has an ID (`CUR-01`; sources: commission base, discovery, clean weave, unaided; sinks: `RST-01..07`, `DCR-01..12`) and test cases (`TC-ECN-001..008`).
- [x] Whole-game balance table is complete through launch end (§3).
- [x] Free-player completion is verified per `references/ethics.md` rule 5 (no purchase exists; minimum path funds every room).
- [x] Negative balances, double claims, clock tampering and interrupted claims are handled (§6).
- [x] Unlock schedule shows Day 1, Day 7 and Day 30 (§4).
- [x] Simulator run count and pass criteria meet the Standard preset (economy exists → simulator required; 10,000 runs PASS).
- [x] Every progression mechanic has a Psych Rationale and evidence strength (§2, §4, §5).
- [x] No progression rule violates `references/ethics.md` hard rules 1-5 (no paid randomness, no gambling look-alikes, no fake urgency, no pay-to-win, no paywalled completion).

**Compliance note:** numbers in §3 and §7 come from `tools/simulate_economy.py` and `tools/verify_game_data.py`; the Unity ledger (`GAME-ECONOMY-07`) must reproduce them in EditMode tests (`TC-ECN-001..008`).
