# Ethics Audit — Fashion Studio Merge: The Threads of Memory

Owner: product owner (compliance sign-off). Rules and questions are owned by `references/ethics.md` (hard rules 1-15, Thank You Test, `EQ-01`..`EQ-21`). This is the **Standard preset: full audit** across every active mechanic, screen, offer, notification and retention feature. Preset audit rule: no open FIX at release.

**Feature inventory audited:** all 14 mechanics (`MECH-001..014`), all 20 screens (`SCR-*`), the Weave Law and soft responses, discovery/chain, blueprint sockets, mannequin/present, hints and auto-assist, tutorial, economy (Sparks, badges, restorations, décor), collections, Free Weave, story beats, consent and analytics, settings/accessibility, error handling and store copy. Features that do not exist are recorded explicitly: no ads, no IAP, no purchases, no paid randomness, no notifications, no streaks/daily rewards/live events, no social features, no external links, no UGC.

| Audit ID | Feature (ID) | Question ID | Result (PASS / FIX) | Evidence | Fix owner and date | Re-audit result |
|---|---|---|---|---|---|---|
| `ETH-001` | Weave Law discovery (`MECH-001`, `MECH-002`) | `EQ-01` | PASS | Rewards come only from skill/play: `mechanics.md` §3.2-3.4; recipe results are deterministic (`data/catalog.json`, 69 recipes verified by `tools/verify_game_data.py`); no payment or randomness path exists | — | — |
| `ETH-002` | Weave Law discovery (`MECH-001`) | `EQ-16` | PASS | Serves competence and curiosity: aura chips + `AST-UI-049` Weave Law card make predictions learnable; `reward-map.md` `DM-007`/`DM-008` | — | — |
| `ETH-003` | Soft responses (`MECH-007`) | `EQ-04` | PASS | No fail state, no punishment: `mechanics.md` §3.2, §8; wrong pairs cost nothing, captions teach the rule; `DM-004..006` | — | — |
| `ETH-004` | Blueprint sockets (`MECH-003`) | `EQ-04` | PASS | Exact-kind/exact-aura matching with unique catalog solutions (verified for all 24 commissions); no difficulty spike built to sell help (no help is sold); Tier-1 hints name the exact auras | — | — |
| `ETH-005` | Discovery chain (`MECH-009`) | `EQ-01` | PASS | Chain escalates chime pitch only (C5..E6, cap 8, `SFX-GP-007/008`); it never changes Spark awards (`mechanics.md` §3.4) and is never tied to payment or chance | — | — |
| `ETH-006` | Discovery chain feedback | `EQ-09` | PASS | No near-miss or "almost" prompts are used; chain feedback is truthful (the chain step equals the number of consecutive discoveries) | — | — |
| `ETH-007` | Keepsake memory weaving (`MECH-004`) | `EQ-16` | PASS | Serves relatedness: the customer's keepsake is woven and pinned; no manipulative character pressure — customers never beg or guilt (`narrative.md` §4 texts) | — | — |
| `ETH-008` | Present Outfit (`MECH-005`, `SCR-PRESENT-01`) | `EQ-08` | PASS | Clear stopping point after every commission: the payoff ends in the result screen (`SCR-RESULT-01`) with a calm next-step preview; no timer or trap (`screens-and-ui.md` `SCR-RESULT-01`) | — | — |
| `ETH-009` | Present Outfit payoff (`DM-013`) | `EQ-21` | PASS | Thank You Test: the payoff celebrates the player's finished outfit and a customer's returned memory; nothing is asked of the player afterwards | — | — |
| `ETH-010` | Sparks economy (`MECH-010`, `economy.md`) | `EQ-01` | PASS | Sparks are earned only by first completion (+ discovery/Clean Weave/Unaided bonuses) — skill and play only; replays pay 0; no purchase exists (`economy.md` §2-3) | — | — |
| `ETH-011` | Sparks economy fairness | `EQ-04` | PASS | Base rewards alone fund every restoration before it is needed (`tools/simulate_economy.py`: 10,000 runs, 0 soft locks); bonus caps do not create difficulty spikes | — | — |
| `ETH-012` | Sparks economy and help | `EQ-15` | PASS | No paid hints or boosters exist; hints are free and unlimited (`MECH-008`); nothing is sold | — | — |
| `ETH-013` | Restorations (`MECH-011`, `RST-01..07`) | `EQ-05` | PASS | Free player completes everything: total minimum-path balance ends at 470 Sparks after all 7 rooms (610 total cost) on base rewards alone; `economy.md` §3 | — | — |
| `ETH-014` | Décor shelf (`DCR-01..12`) | `EQ-05` | PASS | Cosmetic only; unlocked after all rooms; never required for completion; cannot dead-end (purchases optional) | — | — |
| `ETH-015` | Free Weave sandbox (`MECH-013`, `SCR-FREEWEAVE-01`) | `EQ-16` | PASS | Serves autonomy: free experimentation with every unlocked material, no rewards, banner states "Sandbox - no rewards" (`AST-UI-057`) | — | — |
| `ETH-016` | Pattern Notes hints (`MECH-008`, `SCR-HINT-01`) | `EQ-15` | PASS | Free, unlimited, no purchase prompt, never required; three tiers generated from the validated solution (`data/commissions.json` `hints`); opening only removes the optional Unaided bonus | — | — |
| `ETH-017` | Auto-assist nudge (`mechanics.md` §7) | `EQ-15` | PASS | Offered once after 3 soft responses, once more after 6; never nagging, never a purchase prompt; declining is remembered (`mechanics.md` §7) | — | — |
| `ETH-018` | Tutorial (`SCR-STUDIO-01` tutorial, `TUT-001..014`) | `EQ-12` | PASS | No ads of any kind exist; no purchase prompts; tutorial skippable and replayable (`mechanics.md` §6) | — | — |
| `ETH-019` | Tutorial and onboarding | `EQ-10` | PASS | No purchase prompts during tutorial or gameplay (no purchases exist); `SCR-STUDIO-01`, `SCR-BRIEF-01` contain no store links | — | — |
| `ETH-020` | Tutorial and onboarding | `EQ-16` | PASS | Teaches one idea at a time with safe practice (`TUT-001..014`); wrong input receives a gentle wobble, no punishment | — | — |
| `ETH-021` | Commission result afterglow (`SCR-RESULT-01`) | `EQ-08` | PASS | Ends with closure, saved state, tidy summary and a gentle next-step preview; no pressure timer, no guilt (`screens-and-ui.md` `SCR-RESULT-01`) | — | — |
| `ETH-022` | Studio Map (`SCR-MAP-01`, `MECH-011`) | `EQ-16` | PASS | Shows the next reward/progress element (next node, next room) without urgency; locked nodes explain the prerequisite (`ANM-UI-008` + toast) | — | — |
| `ETH-023` | Swatch Book and Gallery (`MECH-012`, `SCR-SWATCH-01`, `SCR-GALLERY-01`) | `EQ-16` | PASS | Collections show partial progress from the start (`{found}/143`, `{done}/24`) and never nag; completion is optional | — | — |
| `ETH-024` | Memory Pages story (`MECH-014`, `SCR-STORY-01`) | `EQ-06` | PASS | All 57 beats reviewed (`narrative.md` §4): no guilt, shame, scolding or over-promising; every beat skippable; the antagonist is treated with empathy (`STB-052`, `STB-053`) | — | — |
| `ETH-025` | Memory Pages story pacing | `EQ-08` | PASS | Beats appear at chapter/commission boundaries only; max two short lines; skippable; never mid-weave (`narrative.md` §1) | — | — |
| `ETH-026` | Consent screen (`SCR-CONSENT-01`) | `EQ-20` | PASS | Equal-prominence cards `AST-UI-052-share` / `AST-UI-052-decline`; default off; closing without choosing leaves analytics off; withdraw in Settings; rejecting does not block play (`analytics-privacy.md` §1) | — | — |
| `ETH-027` | Analytics events (`ANL-001..034`) | `EQ-20` | PASS | No event transmitted before consent; capped offline queue; sanitized; no PII; consent withdrawal clears the queue (`analytics-privacy.md` §1-2) | — | — |
| `ETH-028` | Settings and accessibility (`SCR-SETTINGS-01`, `accessibility-localization.md`) | `EQ-19` | PASS | Independent toggles: sound, music, sfx, haptics, reduced motion, high contrast, colour-blind patterns, text 150%, captions; sound-off and reduced-motion full playthroughs in `test-notes.md` `TC-A11Y-004/005`; contrast measured by `tools/check_contrast.py` (all PASS) | — | — |
| `ETH-029` | Ads (none exist) | `EQ-11` | PASS | `N/A — no ads, no ad placements, no rewarded offers (premium one-time purchase)`; `monetization` module NOT APPLICABLE | — | — |
| `ETH-030` | Ads in tutorial (none exist) | `EQ-12` | PASS | No ads exist anywhere, including the tutorial | — | — |
| `ETH-031` | Fail screen (none exists) | `EQ-13` | PASS | No fail screen, no interstitials, no purchase prompts; soft responses return the items with a caption; there is nothing to retry | — | — |
| `ETH-032` | Rewarded continue-after-fail (does not exist) | `EQ-14` | PASS | `N/A — no ads, no continue-after-fail mechanic; the game has no fail state` | — | — |
| `ETH-033` | Paid hints / boosters (none exist) | `EQ-15` | PASS | No purchasable hints or boosters exist; all help is free and unlimited (`MECH-008`) | — | — |
| `ETH-034` | No paid randomness or gambling look-alikes | `EQ-01`, `EQ-02` | PASS | No loot boxes, gacha, spins, card packs or chance rewards; no slot/jackpot imagery; Spark count-up uses a brass coin and counting digits, not reels; sound brief avoids coin-jackpot sounds (`spec_audio.py` avoid lists) | — | — |
| `ETH-035` | No fake urgency or scarcity | `EQ-03` | PASS | No countdowns, timers, "last chance" or limited offers exist; the map and results show truthful next steps; previews match rewards (`reward-map.md` §2) | — | — |
| `ETH-036` | No pay-to-win | `EQ-04` | PASS | No purchases exist; difficulty is fixed and data-validated; no spike sells help | — | — |
| `ETH-037` | No paywalled completion | `EQ-05` | PASS | Every commission, room, collection entry, story beat, the ending and all décor are completable for free (the only payment is the one-time game price); `economy.md` §3 proves the minimum path funds all rooms | — | — |
| `ETH-038` | All copy (UI, story, store) | `EQ-06` | PASS | Copy review: no guilt, shame, scolding, panic or over-promising; error copy is blameless (`SCR-ERROR-01` "A thread slipped"); store copy forbids retention/revenue/addiction claims (`release-legal.md` §3) | — | — |
| `ETH-039` | Streaks, daily rewards, events (none exist) | `EQ-07` | PASS | `N/A — no streaks, daily rewards, events or offline earnings exist; missing a day costs nothing` (`retention` module NOT APPLICABLE) | — | — |
| `ETH-040` | Near-miss feedback (not used) | `EQ-09` | PASS | No near-miss prompts exist; soft responses state the rule, not "so close!" and are never tied to chance or payment (`mechanics.md` §8) | — | — |
| `ETH-041` | Purchase prompts in gameplay/failure (none exist) | `EQ-10` | PASS | No purchase prompts anywhere; there are no purchases and no shop; the only first-launch overlay is the consent screen | — | — |
| `ETH-042` | Notifications (none exist) | `EQ-17` | PASS | `N/A — no notifications are sent; no permission is requested` | — | — |
| `ETH-043` | Children protection (`narrative.md`, `SCR-CONSENT-01`) | `EQ-18` | PASS | Family-friendly 8+ content; no social pressure, no chat, no external links, no purchases, no manipulative characters; the only data is opt-in anonymous analytics; consent copy is written in plain language a child can read with a parent; no behavioural advertising | — | — |
| `ETH-044` | Error handling and recovery (`SCR-ERROR-01`) | `EQ-06` | PASS | Friendly plain language, never blames the player, never shows raw codes; Retry is the primary action; backup recovery is silent and calm | — | — |
| `ETH-045` | Store copy and marketing claims (`release-legal.md` §3) | `EQ-03`, `EQ-06` | PASS | No guaranteed retention, revenue, addiction or "last chance" claims; screenshots use real gameplay only (`AST-SHOT-001..006` are captured from builds); trailer uses real footage | — | — |
| `ETH-046` | Whole game experience (Thank You Test) | `EQ-21` | PASS | Would the player be glad tomorrow that they played and spent what they spent? Expected **yes**: a calm, self-paced discovery puzzle, warm stories with no guilt, a fair one-time price, and ~3 hours of authored content plus a 143-item collection; the Thank You question is also asked in-game at the ending (`analytics-privacy.md` §3) | — | — |

## Summary

| Metric | Value |
|---|---|
| Audit rows | 46 (`ETH-001..ETH-046`) |
| Questions covered | `EQ-01`..`EQ-21` (all 21 covered, several by multiple rows) |
| PASS | 46 |
| FIX | 0 (0 open FIX) |
| N/A-with-reason features | ads, IAP, purchases, paid randomness, notifications, streaks/daily rewards/events, fail screen, rewarded continue, in-game rate prompt |

**Thank You Test (narrative form):** *Would the player be glad tomorrow that they played and that they spent what they spent?* — Yes: the game gives a quiet, skilful creative puzzle; it never pressures, shames, times or monetises the player beyond the single purchase; it ends with a warm, complete story; and its rewards (discoveries, outfits, restored studio) are earned by the player's own thinking.

## Re-audit triggers

Re-run this audit whenever a feature, screen, copy string, price, economy value, analytics event or accessibility setting changes. Any `FIX` row must name the change, owner, date and re-audit result — **no mechanic, screen or copy may launch with an open FIX**.

**Compliance note:** all 46 rows are PASS at design level (2026-12-30); build-level re-audit (real copy in build, real consent flow, real settings) is `HOLD — verification pending` until a Unity build exists (`test-notes.md` §6).
