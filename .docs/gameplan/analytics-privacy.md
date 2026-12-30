# Analytics and Privacy — Fashion Studio Merge: The Threads of Memory

Owner: product owner + privacy reviewer. Analytics are **active, minimal and opt-in**. Legal disclosure and the data inventory live in `release-legal.md`; the analytics/consent services sit behind interfaces (`GAME-ANALYTICS-18`, `GAME-CONSENT-19`) per `technical-plan.md` §3. No vendor or SDK is named; the abstract wrapper ships with a local recorder and an optional upload adapter that is inert until the player consents.

## 1. Principles and privacy

- Collect only what answers a stated question in §3. No name, email, account, contacts, location, microphone, camera, photos, free text or advertising identifier is collected. A random per-install identifier (`install_id`, regenerated on reinstall) keys cohorts; it is not linked to a person or to any other app.
- **No analytics event is transmitted before consent.** The consent screen (`SCR-CONSENT-01`) offers two equal cards: "Share anonymous play data" and "No thanks". Rejecting keeps every feature playable; the default before a choice is **off**. Consent can be changed any time in Settings → Privacy choices; withdrawal stops transmission immediately and clears the queue.
- Offline queue: capped at **200 events**; each event carries `event_id`, `name`, `version`, `seq`, `ts` (monotonic session time plus UTC), `params`; the oldest events are dropped at the cap; de-duplication key per row below.
- Event names are `snake_case`, versioned `1`, stable and documented in §2. No PII in logs; error codes are sanitized enumerations (no stack traces, no file paths).
- **If warning signs appear, fix the design. Do not add pressure, ads or grind.**

## 2. Event schema (34 events, version 1)

Consent categories: `Analytics` (product improvement), `Consent` (records the consent decision locally; transmitted only if the choice is share), `Technical` (stability). All events are allowed offline (queued).

| Event ID | Event name | Version | When fired | Parameters (name: type, required/optional) | Consent category | Offline allowed? | Dedupe key | Purpose / decision |
|---|---|---|---|---|---|---|---|---|
| `ANL-001` | `app_open` | 1 | App brought to foreground | `source`: string (cold/warm) optional | Analytics | Yes | `session_id+seq` | Session counting |
| `ANL-002` | `first_open` | 1 | Very first launch after install | `locale`: string; `platform`: string | Analytics | Yes | `install_id` | Onboarding cohort |
| `ANL-003` | `session_start` | 1 | Session begins | `session_id`: string; `days_since_first`: int | Analytics | Yes | `session_id` | Session length baseline |
| `ANL-004` | `session_end` | 1 | Session ends | `reason`: enum(level_complete, session_goal, user_quit, app_backgrounded, error); `duration_s`: int | Analytics | Yes | `session_id+end` | Engagement; stop-point behaviour |
| `ANL-005` | `consent_shown` | 1 | Consent screen displayed | `source`: enum(first_launch, settings) | Consent | Yes | `session_id+source` | Consent funnel |
| `ANL-006` | `consent_changed` | 1 | Consent choice saved | `choice`: enum(share, decline); `source`: enum(first_launch, settings) | Consent | Yes | `decision_seq` | Consent acceptance (must not correlate with retention harm) |
| `ANL-007` | `tutorial_step` | 1 | A tutorial step completes | `step_id`: string (TUT-001..014); `step_index`: int; `duration_s`: int | Analytics | Yes | `session_id+step_id` | Tutorial drop-off |
| `ANL-008` | `tutorial_complete` | 1 | TUT-014 finished | `duration_s`: int; `soft_responses`: int | Analytics | Yes | `install_id` | Tutorial completion |
| `ANL-009` | `tutorial_skipped` | 1 | Skip tutorial pressed | `at_step`: string | Analytics | Yes | `install_id` | Skip rate |
| `ANL-010` | `commission_start` | 1 | Start weaving pressed | `commission_id`: string; `chapter`: string; `type`: string; `first_time`: bool | Analytics | Yes | `session_id+commission_id+attempt` | Commission funnel |
| `ANL-011` | `commission_complete` | 1 | Result screen settles (first show) | `commission_id`: string; `sparks_base`, `sparks_discovery`, `sparks_clean`, `sparks_unaided`, `sparks_total`: int; `soft_responses`: int; `hints_used`: int; `duration_s`: int | Analytics | Yes | `commission_id+first_clear` | Completion, fairness, pacing |
| `ANL-012` | `commission_leave` | 1 | Leave to map chosen in Pause | `commission_id`: string; `elapsed_s`: int; `discoveries`: int | Analytics | Yes | `session_id+commission_id+leave_seq` | Quit points |
| `ANL-013` | `weave_attempt` | 1 | Weave pressed with two valid pins | `commission_id`: string; `item_a`: string; `item_b`: string; `shape`: string | Analytics | Yes | `session_id+attempt_seq` | Experiment volume |
| `ANL-014` | `weave_discovery` | 1 | Recipe resolved (new or known) | `commission_id`: string; `result_item`: string; `first_time`: bool; `chain_step`: int | Analytics | Yes | `result_item+first_time` | Discovery pacing |
| `ANL-015` | `weave_soft_response` | 1 | NoResonance, Fray, Knot or InvalidShape | `commission_id`: string; `kind`: enum(no_resonance, fray, knot, invalid_shape); `item_a`: string; `item_b`: string | Analytics | Yes | `session_id+attempt_seq` | Frustration signal |
| `ANL-016` | `discovery_first` | 1 | Any first-time discovery | `item_id`: string; `tier`: string; `source`: enum(commission, free_weave) | Analytics | Yes | `item_id` | Collection rate |
| `ANL-017` | `hint_opened` | 1 | Pattern Notes opened | `commission_id`: string; `soft_responses`: int; `discoveries`: int | Analytics | Yes | `session_id+commission_id+hint_seq` | Hint reliance |
| `ANL-018` | `hint_tier_shown` | 1 | Hint line displayed | `tier`: enum(aura, nudge, answer); `line_index`: int | Analytics | Yes | `session_id+hint_seq+line_index` | Hint depth |
| `ANL-019` | `assist_offered` | 1 | Auto-assist offer shown | `commission_id`: string; `soft_responses`: int; `accepted`: bool | Analytics | Yes | `commission_id+offer_index` | Assist usefulness |
| `ANL-020` | `mannequin_socket_filled` | 1 | Valid socket drop | `commission_id`: string; `socket`: enum(garment, accessory, keepsake); `item_id`: string | Analytics | Yes | `session_id+commission_id+socket` | Assembly progress |
| `ANL-021` | `present_outfit` | 1 | Present Outfit pressed (the win) | `commission_id`: string; `outfit_item`: string; `seconds_in_commission`: int; `soft_responses`: int; `hints_used`: int | Analytics | Yes | `commission_id+first_clear` | Payoff funnel |
| `ANL-022` | `sparks_earned` | 1 | Spark award granted | `amount`: int; `source`: enum(base, discovery, clean, unaided); `balance_after`: int | Analytics | Yes | `commission_id+source` | Economy health |
| `ANL-023` | `sparks_spent` | 1 | Restore or décor purchase | `amount`: int; `target`: enum(restoration, decor); `target_id`: string; `balance_after`: int | Analytics | Yes | `target_id` | Sink pacing |
| `ANL-024` | `restoration_complete` | 1 | Restoration reveal finished | `restoration_id`: string; `cost`: int; `balance_after`: int; `commissions_done`: int | Analytics | Yes | `restoration_id` | Progression pace |
| `ANL-025` | `decor_purchased` | 1 | Décor bought | `decor_id`: string; `cost`: int; `balance_after`: int | Analytics | Yes | `decor_id` | Post-game engagement |
| `ANL-026` | `free_weave_started` | 1 | Free Weave entered | `items_discovered`: int | Analytics | Yes | `session_id+free_seq` | Sandbox use |
| `ANL-027` | `swatch_opened` | 1 | Swatch Book opened | `tab`: string; `discovered_total`: int | Analytics | Yes | `session_id+open_seq` | Collection interest |
| `ANL-028` | `gallery_opened` | 1 | Gallery opened | `outfits_found`: int | Analytics | Yes | `session_id+open_seq` | Collection interest |
| `ANL-029` | `story_beat_shown` | 1 | Memory Page beat displayed | `stb_id`: string | Analytics | Yes | `session_id+stb_id` | Story engagement |
| `ANL-030` | `story_beat_skipped` | 1 | Beat skipped | `stb_id`: string; `at_ms`: int | Analytics | Yes | `session_id+stb_id` | Pacing |
| `ANL-031` | `setting_changed` | 1 | Any setting changed | `setting`: string; `value`: string | Analytics | Yes | `session_id+setting+seq` | Accessibility adoption |
| `ANL-032` | `save_migration` | 1 | Save migration ran | `from_version`: int; `to_version`: int; `repaired`: bool | Technical | Yes | `from_version+to_version` | Save quality |
| `ANL-033` | `error_logged` | 1 | Caught error | `area`: string; `code`: string; `recoverable`: bool | Technical | Yes | `session_id+code+seq` | Quality |
| `ANL-034` | `chapter_complete` | 1 | Story finale result settled | `chapter`: string; `commissions_done`: int; `duration_s`: int | Analytics | Yes | `chapter` | Chapter funnel |

## 3. Funnels and healthy-engagement KPIs

All targets are `ASM` starting values to calibrate in the soft launch/playtests; none is a promise or a guarantee.

| KPI | Formula | Segment / window | Target range (`ASM`) | Decision rule (`ASM`) |
|---|---|---|---|---|
| Tutorial completion | `tutorial_complete + tutorial_skipped` ÷ `first_open` | new players, first session | ≥ 90% start; ≥ 70% complete without skip | Drop-off at one step > 15% → rewrite that prompt and VFX and retest |
| Onboarding funnel | `first_open → tutorial_complete → first commission_complete → second commission_start` | new players, day 1 | ≥ 70% reach first commission complete; ≥ 80% of those start a second | A gap > 20% at any step → fix that screen (never add pressure) |
| Commission funnel | `commission_start → present_outfit → commission_complete` | per commission | completion ≥ 92%; leave ≤ 5% | Leave > 8% or soft responses median > 4 → review the commission's clues and hint tier 1 |
| Soft-response rate | `weave_soft_response` ÷ `weave_attempt` | per commission | median ≤ 35%; no commission > 55% | Above 55% → improve clue wording or add a Weave Law popup nudge |
| Hint usage | commissions with `hint_opened` ÷ `commission_complete` | per chapter | 15-45% | > 60% → clues too opaque; < 10% → clues may be too literal (check enjoyment) |
| Discovery collection | `discovery_first` unique items ÷ 143 | by day 7 / ending | ≥ 60% by ending | < 45% → bonus discovery discoverability issue |
| Session length | `session_end.duration_s` distribution | all sessions | median 20-45 min; p90 ≤ 75 min | p90 > 90 min with falling enjoyment → check for compulsion signals; fix pacing |
| Commissions per session | `commission_complete` ÷ `session_start` | all sessions | median 3-6 | < 2 → check session start friction; > 9 → consider a stopping cue on the result screen |
| Story engagement | beats shown vs skipped | all players | skipped ≤ 35% | > 50% skipped → shorten/reposition beats |
| Accessibility adoption | `setting_changed` for reduced motion / text / contrast / haptics | all players | informational | Any bug report tied to these settings is P1 |
| Error rate | `error_logged` recoverable=false per 100 sessions | all sessions | ≤ 1 | Above → hotfix; save errors P0 |
| Crash-free sessions | sessions without crash ÷ sessions | all sessions | ≥ 99.5% | Below → hotfix before any content work |
| Day 1 / Day 7 / Day 30 return | sessions on day N ÷ installs of day 0 | install cohort | informational only (premium, no pressure) | Falling return is NOT fixed with notifications or pressure; look for frustration signals first |
| Thank You Test | optional one-question prompt at the ending ("Glad you played? yes/no") | ending reached | ≥ 85% yes | Below → review the reward map and story closure |
| Store rating and review sentiment | store average; share of reviews mentioning unfair/greedy/bugs | ongoing | ≥ 4.3; negative share ≤ 10% | Review themes → design fix log |

Ad health KPIs: `N/A — no ads exist`. Purchase funnel: `N/A — no purchases exist`.

## 4. Technical health

Track crash-free sessions, startup time, screen-change time, frame-rate buckets, memory warnings, save failures, `save_migration` repairs, content validation failures, analytics queue drops. Logs are sanitized: no personal data, no tokens, no file paths; error events carry only codes.

## 5. Experimentation and safeguards

- Local feature flags exist only in QA builds (`QA_DEBUG`), stripped from release (`TC-REL-001`). No remote flags, no live A/B tests at launch (premium offline title).
- Any future experiment would be limited to presentation, tutorial ordering, offer copy (none exist) and reward pacing within ethical guards; never manipulative pressure, pay-to-win or hidden costs; sample size, primary metric, guardrail metrics and rollback rule stated before the test; every result goes to the Decision Log.

## 6. Acceptance checklist

- [x] Event schema covers required tracking (sessions, tutorial, level start/win/leave, hints, discoveries, soft responses, economy, settings, consent, errors) with version, parameters, consent category, offline rule, dedupe key and purpose (§2).
- [x] No event is transmitted before required consent; reject equals accept; withdrawal works (§1).
- [x] Events are `snake_case`, versioned and routed through an abstract wrapper (§1, §2).
- [x] Funnels and KPIs have formulas, targets marked `ASM` and decision rules (§3).
- [x] Technical health events and log sanitization are specified (§4).
- [x] Experiments have guardrails and rollback; no manipulative tests (§5).
- [x] Warning-sign rule is explicit: fix the design, not pressure/ads (§1, §3).

**Compliance note:** 34 events, all consent-gated; the game is fully playable with analytics declined; no personal data is collected or logged.
