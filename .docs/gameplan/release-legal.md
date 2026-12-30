# Release, Legal and Production Plan — Fashion Studio Merge: The Threads of Memory

Owner: producer / business owner (legal sign-off recorded in §9). Platform rules change; every platform-specific rule is recorded as a `POL` row in `registers/policy-register.md` with source, date checked, owner and next review, and the phrase "verify current platform policy" wherever a value is unverified. **Standard preset: checklist-level outputs.** This is a design package, not legal advice, and not a claim of store approval, rating or playtest results.

## 1. Production plan and scope

### 1.1 MVP scope (what ships at 1.0)

- **Content:** 4 chapters x 6 commissions = 24 commissions (`CMS-01-01..CMS-04-06`), 143 items, 69 recipes, 24 outfits, 7 restorations, 12 décor items, 57 story beats, 20 screens, Free Weave sandbox, Swatch Book, Gallery, Story Replay.
- **Systems:** Weave Law engine, blueprint sockets, mannequin assembly + presentation, discovery ledger, Sparks economy, hints (3 tiers) + auto-assist, tutorial (14 steps), exploration-chain feedback, save system with backup/migration, opt-in consent + analytics, accessibility settings (reduced motion, high contrast, colour-blind patterns, text 150%, captions, haptics, audio sliders), keyed localization (English), error handling.
- **Platforms (ASM-002):** Android 8+ (landscape), iOS 15+, Windows 10+ (Steam), macOS 11+.
- **Assets:** 281 base visual assets → 392 generated outcomes; 7 animation sheets + 82 procedural animations; 80 SFX bases → 125 variants; 16 music cues → 19 outputs; 7 haptics; 4 store art pieces; 6 captured screenshots; 1 trailer storyboard (`asset-engine.md`).

### 1.2 Cut list (out of 1.0, with reasons)

| Item | Decision | Reason |
|---|---|---|
| Online accounts, cloud save, leaderboards, social sharing | OUT | Premium offline title; no network code (no multiplayer module exists) |
| Ads, IAP, subscriptions, battle pass, energy | OUT | Premium one-time purchase; ethics and business model exclude them |
| Daily puzzle, streaks, notifications, live events, seasons | OUT | Retention module NOT APPLICABLE: no return pressure |
| Voice-over | OUT | Text-first story; character motifs only; cost and localization simplicity |
| Additional languages | OUT for launch (`ASM-012`) | English launch; keyed pipeline ready for later languages |
| WebGL build | OUT | Not a target platform for 1.0; no web store policy work |
| Character sprite animation for every customer | OUT | Portraits + Mira sprite only; presentation uses dress-form outfit art (scope control) |
| 3D meshes, cloth simulation physics | OUT | 2.5D pre-rendered sprites with soft 3D look; fabric "sway" is a procedural tween |
| Free Weave sharing/export of outfits as images | OUT | No social or file-export features |
| Extra chapter / expansion | OUT | Not planned (`levels.md` §6); possible future paid expansion only if commissioned |

### 1.3 Post-launch backlog (updates 1-3, planning only — no live-ops service)

| Update | Window (`ASM`) | Contents | Go/no-go rule |
|---|---|---|---|
| 1.0.x patches | weeks 1-4 | Crash/save fixes, balance and copy tweaks from playtest/telemetry | Confirmed P0/P1 defect or > 5% negative review theme |
| 1.1 "Studio Guests" | ~month 3 | 6 bonus commissions for existing customers using existing auras/materials + 2 décor items (paid or free DLC decision at that time) | Only if launch stability and evaluation are positive; content authored with the same validator pipeline |
| 1.2 "Threads of the Palace" | ~month 5 | Optional new chapter (6 commissions, 1 new aura, 1 restoration) as a paid expansion | Only if 1.1 conversion and sentiment justify; all ethics rules re-audited |

No live-ops, remote config or events; updates are ordinary store builds.

### 1.4 Definition of done

- **Feature:** code + EditMode/PlayMode tests pass + traceability row updated + accessibility and localization keys present + no P0/P1 in review.
- **Commission:** passes `tools/verify_game_data.py`, human-played on phone and desktop, hints match, time within ±25%, story beats in place.
- **Screen:** matches its `screens-and-ui.md` §2 table, 100% and 150% text layout on the 7-resolution matrix, focus order, animations/audio IDs real.
- **Asset:** registered in `data/asset-register.csv`, prompt/AST/sheet in `asset-engine.md`, acceptance check passed in the real camera, licence logged.
- **Build:** CI green (data verifier, package validator, EditMode tests, PlayMode smoke, size check), smoke list (`test-notes.md` §5) passed, release build strips `QA_DEBUG`.

### 1.5 Roles and responsibilities (RACI, small team, `ASM-030`)

| Role | Count | Deliverables | Approval authority |
|---|---|---|---|
| Producer / product owner | 1 | Scope, schedule, store, legal sign-off, ethics sign-off | Final scope, release go/no-go |
| Game designer (content) | 1 | `fsm_data.py` content, levels, narrative, economy, playtest scripts | Commission and balance changes |
| Unity developer (lead) | 1 | Architecture, rules, save, UI framework, builds, CI | Technical decisions |
| Unity developer | 1 | UI screens, animation/audio integration, accessibility settings | — |
| Artist / UI designer | 1 | 2.5D art direction, UI kit, asset production and review | Art acceptance |
| Audio designer (0.5) | 0.5 | SFX, music, mixing, haptics | Audio acceptance |
| QA / playtest coordinator (0.5) | 0.5 | Test execution, device matrix, playtest rounds | Test sign-off |
| Legal / privacy reviewer (external, part-time) | as needed | Privacy policy, age rating, trademark check | Legal sign-off |

### 1.6 Milestones (durations `ASM`; start date to be set at approval)

| Milestone | Duration | Deliverable | Exit criteria | Dependencies |
|---|---|---|---|---|
| M0 Design baseline sign-off | 1 week | This package approved | P0/P1 design gaps closed; assumptions confirmed or accepted | Stakeholder review |
| M1 Prototype (Gate 4) | 2 days build + 1 week test | Greybox 3-commission build + 5-player playtest | Gate 4 pass test met (or REVISE with fix) | Unity project bootstrapped |
| M2 Vertical slice | 4 weeks | Chapter 1 complete (6 commissions) with final art/audio for 2 commissions, save, settings, tutorial | Chapter 1 playable start to finish on phone and PC; smoke list passes | M1, asset batches 1-7 for Ch1 |
| M3 Content production | 14 weeks | Chapters 2-4, all 143 items, 24 outfits, 7 rooms, story, audio, all assets | All 24 commissions pass data validation + human play; asset pack coverage PASS | M2 |
| M4 Beta / content playtest | 3 weeks | Feature-complete build; Round 2 playtest (8 players); accessibility audit; profiling | Playtest thresholds met; budgets met; zero P0/P1 open | M3 |
| M5 Soft launch (mobile) | 2-4 weeks | Store build in 1-2 English markets | Soft-launch gates met (§4) | M4 |
| M6 Launch | 1 week | 1.0 on Play, App Store, Steam; Mac build | Launch checklist complete; store approvals | M5 (can overlap desktop launch) |
| M7 Post-launch 90 days | 12 weeks | Patches + optional DLC plan | §7 plan | M6 |

### 1.7 Budget assumptions (`ASM`, verify with vendors)

| Item | Assumption | Note |
|---|---|---|
| People time | 5.5 FTE x ~46 weeks ≈ 253 person-weeks | Design 1, Unity 2, Art/UI 1, Audio 0.5, QA 0.5, Producer 1 (shared) |
| Art production | 281 base assets incl. 143 item icons + 38 portraits + 24 outfit illustrations; AI-assisted generation + human clean-up | Largest cost line; batch review |
| Audio | 80 SFX bases, 16 music cues, 7 haptics; original composition + sound design | No sample-library fees assumed; verify |
| Fonts / packages | Fraunces, Atkinson Hyperlegible (OFL, free); Unity licences (existing seats) | $0 licence cost |
| Tools / infrastructure | Git LFS, CI runner, Python (free) | ~$50/month |
| QA devices | 2 Android (low/mid), 1 notched Android, 1 iPhone, 1 Windows laptop, 1 Mac | ~$3,000 once |
| Store fees | Google Play $25 once; Apple Developer $99/year; Steam $100 per app | Verify current fees |
| Legal / privacy | Privacy policy, IP/trademark search, age-rating questionnaires | ~$1,500-3,000 |
| Contingency | 15% | — |

### 1.8 Build-start gate

Design baseline signed off (M0); P0/P1 design gaps closed; prototype pass criteria agreed (`OQ-010`). Any scope change after sign-off goes to `registers/decision-log.md` and re-runs the affected requirements/tests review.

## 2. Policy register summary

`registers/policy-register.md` holds 14 `POL` rows (`POL-001..POL-014`): App Store Review Guidelines and privacy labels (`POL-001`, `POL-002`), Google Play Data Safety and Families (`POL-003`, `POL-004`), Google Play target API level (`POL-005`), iOS minimum SDK (`POL-006`), Steamworks review and content survey (`POL-007`, `POL-008`), macOS notarization (`POL-009`), PEGI/ESRB/IARC age ratings (`POL-010`, `POL-011`), GDPR/COPPA/CCPA privacy rules (`POL-012`, `POL-013`), Unity licence and asset disclosure (`POL-014`). Each row carries source URL, date checked (2026-12-30), the conservative value used, owner and next review date. Where a limit is time-sensitive the consuming section says **verify current platform policy**.

## 3. Store and launch assets

### 3.1 Store checklist per platform (verify current requirements for every cell)

| Platform | App icon | Feature/cover image | Screenshots | Video | Short/long description | Keywords/category | Age rating | Submission notes |
|---|---|---|---|---|---|---|---|---|
| Google Play (Android) | `AST-STORE-001` 512x512 (verify current size) | `AST-STORE-004` 1024x500 feature graphic | 6 captured screenshots (`AST-SHOT-001..006`) phone landscape 16:9/20:9 — verify current count/size | Optional preview video from real footage (storyboard `AST-VIDEO-001`) — verify current rules | Short ≤ 80 chars, full ≤ 4000 chars — verify current limits | Puzzle, Casual, Story; keywords in metadata | IARC questionnaire (PEGI 3 / ESRB E expected) | AAB, Data Safety form, privacy policy URL, target API level (`POL-005`), families policy check |
| App Store (iOS) | `AST-STORE-001` 1024x1024 | — (use icon + screenshots) | 6 screenshots, landscape, 6.7"/6.5"/5.5" and iPad if tablet-supported — verify current sizes | Optional preview from real footage | Subtitle ≤ 30, promotional text ≤ 170, description ≤ 4000 — verify current limits | Games / Puzzle / Adventure | Age rating questionnaire (4+ expected) | IPA, App Privacy labels (`POL-002`), privacy policy URL, encryption compliance, minimum iOS (`POL-006`) |
| Steam (Windows) | `AST-STORE-001` | `AST-STORE-002` header capsule 920x430, `AST-STORE-003` library capsule 600x900 — verify current sizes | 6 screenshots at 1920x1080 | Optional trailer from real footage | Short/long description, feature bullets — verify limits | Puzzle, Casual, Story-Rich | Steam content survey (`POL-008`) | Build depots, Steamworks review (`POL-007`), achievements not used |
| macOS | `AST-STORE-001` | `AST-STORE-002` | 6 screenshots at 1920x1080 | Optional | Same description as desktop | Same as Steam | Same rating band | Notarized universal build (`POL-009`), Steam macOS depot or direct |

### 3.2 Asset list (generated, all in `asset-engine.md` Batch 1)

| File name | Source asset | Dimensions | Format | Size limit | Locale variants | Owner |
|---|---|---|---|---|---|---|
| `store_icon_1024.png` | `AST-STORE-001` | 1024x1024 | PNG opaque | ≤ 1 MB | none | Artist |
| `store_header_920x430.png` | `AST-STORE-002` | 920x430 | PNG opaque | ≤ 2 MB | none | Artist |
| `store_library_600x900.png` | `AST-STORE-003` | 600x900 | PNG opaque | ≤ 2 MB | none | Artist |
| `store_feature_1024x500.png` | `AST-STORE-004` | 1024x500 | PNG opaque | ≤ 1 MB | none | Artist |
| `screenshot_01..06.png` | `AST-SHOT-001..006` (captured from build) | device native | PNG | verify store limits | none (English) | QA + Artist |

### 3.3 Copy and metadata

- **Short description (≤ 80 chars):** "Weave fashion memories and bring colour back to a grey city."
- **Long description (draft):** "Fashion Studio Merge — The Threads of Memory is a cozy story-driven puzzle adventure about clothes, colours and the memories they carry. As Mira, an apprentice designer in the city of Veloria, you inherit your grandmother's attic studio and discover the Weave Law: combine two fashion items and the new piece carries the aura colours of both. Read each customer's memory brief, deduce the colours their garment and accessory must carry, experiment with cloths, trims and keepsakes, and watch new patterns bloom onto your bench. Dress the mannequin, present the outfit, and bring a district's colour back. — 24 handcrafted commissions across 4 chapters, 143 discoverable items, 69 recipes, 24 collectible outfits, 7 restorable studio rooms. — No timers, no lives, no ads, no in-app purchases. One warm, complete story."
- **Feature bullets:** "Deduce, experiment and discover — a real puzzle, no timers"; "Every outfit tells someone's story — 24 clients and their memories"; "Restore Grandma's studio and the colours of four districts"; "143 patterns and pieces to collect"; "Calm by design: skippable story, free hints, no ads, no purchases".
- **What's New template:** "Small fixes and improvements to the studio. Thank you for playing!"
- **Keywords / category:** Puzzle, Casual, Story-rich, Cozy, Fashion; category Games > Puzzle.
- **Competitor differentiation:** unlike merge-2 item shops, the puzzle is deduction over a colour law and the reward is a character's restored memory; no ads, no energy, no FOMO.
- **Localized metadata:** English for launch; the same English strings are used on every platform until more languages ship.
- **Trademark / similarity summary:** name "Fashion Studio Merge — The Threads of Memory", studio "WaterWheelSite", Veloria, Mira, Odette; trademark search to be completed at M0 (`OQ-013`); no known identical game found in background research (verify at M0).
- **Store copy rule:** never claim retention, revenue, addiction or "best game"; no rankings, no fake scarcity (`references/ethics.md` rule 15).

### 3.4 Preview video storyboard (18 s, from real footage only)

| Time | Visual | On-screen text | Audio / music | Purpose |
|---|---|---|---|---|
| 0-3 s | Grey street, one lit studio window; thumb drags two cloth cards to pins and presses Weave | "Weave a memory back into colour" | `MUS-002` + `SFX-GP-005` | Hook in the first 3 seconds |
| 3-7 s | Discovery chain: petal bursts, chime pitch climb, item cards fly to the tray | "Read the colours. Find the pattern." | `SFX-GP-007` climbing steps | Show the core discovery loop |
| 7-11 s | Retired Pilot brief → Aviator Twill → Flight Jacket → Windblown Scarf → Present Outfit → reveal + colour bloom | "Every outfit tells a story" | `SFX-GP-018` fanfare | Show the payoff |
| 11-15 s | Quick cuts: Swatch Book filling, Cutting Room restored, Studio Map districts colouring in | "143 patterns. 24 outfits. One studio." | `MUS-013` | Show breadth and progress |
| 15-18 s | Title card over the emblem `AST-BRAND-001` | "Fashion Studio Merge — The Threads of Memory" | music resolves | Name, no pressure copy |

### 3.5 Screenshot plan (6, real gameplay only)

| # | Source | Caption | Feature proved |
|---|---|---|---|
| 1 | `AST-SHOT-001` studio mid-discovery | "Weave unexpected combinations" | Loom Bench, discovery burst, aura chips |
| 2 | `AST-SHOT-002` brief and blueprint | "Read a memory, weave it back" | Memory Brief, blueprint sockets, aura requirements |
| 3 | `AST-SHOT-003` presentation reveal | "Every outfit tells a story" | Outfit reveal and colour bloom |
| 4 | `AST-SHOT-004` Swatch Book | "Discover 143 patterns and pieces" | Collection |
| 5 | `AST-SHOT-005` restored Cutting Room | "Rebuild Grandma's studio" | Restorations |
| 6 | `AST-SHOT-006` Studio Map restored districts | "Bring Veloria's colours home" | World progression |

Screenshots are captured from release-candidate builds only; no composited UI; captions added in the store listing tool, not baked as misleading content.

## 4. Soft launch and launch/update checklist

- **Soft launch (mobile, 2-4 weeks `ASM`, 1-2 English markets, `ASM-023`):** sample ≥ 500 installs or 2 weeks; metrics: tutorial completion, commission completion by chapter, hint usage, soft-response rate, session length, crash-free sessions, store rating, reviews mentioning unanswered questions; gates: **Proceed** if crash-free ≥ 99.5%, tutorial completion ≥ 70%, D1 return ≥ 25% (informational), rating ≥ 4.2; **Tune** if any funnel step drops > 15% (fix copy/hints, never add pressure); **Fix** if crash or save defect (P0/P1 hotfix before continuing); **Stop** if the core enjoyment median < 3.5 in the content playtest (return to design). Exit criteria recorded in the Decision Log.
- **Launch/update checklist:** all store assets in required formats; privacy policy URL live; consent flow tested; data safety answers match `analytics-privacy.md`; age-rating questionnaire submitted; store copy reviewed against `references/ethics.md`; soft-launch gates met; update process and review response defined; rollback build kept one version back.
- **90-day post-launch plan with rollback:** weeks 1-2 monitor crashes and save reports, hotfix P0/P1; weeks 3-4 tune hints/clues from play data (never difficulty spikes or pressure); weeks 5-8 optional Update 1.1 content (only by the go/no-go rule in §1.3); weeks 9-12 Update 1.2 planning, satisfaction review (Thank You Test trend, reviews), accessibility follow-ups. Every change has a tested build and rollback to the previous version; review responses within 3 business days (`ASM`).

## 5. Legal, privacy and compliance

### 5.1 Ethics and policy summary

Ethics audit (`ethics-audit.md`): 46 rows, all PASS, 0 open FIX at design level; compliance sign-off owner: producer; build re-audit required before release (`HOLD — verification pending`). No mechanic launches with an open FIX.

### 5.2 Age rating and content descriptors

- **Target audience band:** 8+ family / casual (`ASM-004`); PEGI 3 and ESRB E expected.
- **Content descriptors:** none expected (no violence, no scary content, no language, no gambling, no purchases, no ads, no UGC, no social features, no data sharing beyond opt-in analytics). IARC/ESRB questionnaires must be completed honestly at submission (`POL-010`, `POL-011`).
- **Child-directed considerations:** no purchases, no external links, no chat, no notification requests, no behavioural advertising; analytics is opt-in with an equal "No thanks" card; the consent text is simple enough to read with a parent. Not enrolled in kids-only store programs; store rating must reflect the questionnaire.

### 5.3 Privacy policy and data inventory

| Data item | Purpose | Required? | Legal basis | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| `install_id` (random) | Key one install's events | Optional (only if share) | Consent | App-generated | Analytics endpoint (abstract upload adapter) | Until consent withdrawn | Withdraw in Settings clears id + queue | Analytics | Same; no ad id |
| `consent choice` (`share`/`decline`, version, time) | Remember the player's choice | Local only | Legitimate interest (functional) | Consent screen | Not shared | Local until reinstall | Reinstall / reset | Consent | Same |
| Analytics events (`ANL-001..034` params) | Improve onboarding, difficulty, quality | Optional (only if share) | Consent | In-game actions (no PII) | Analytics endpoint | 14 months (`ASM`) | Withdraw in Settings; endpoint deletion on request | Analytics | No behavioural ads; minimal fields |
| Crash/error codes (sanitized) | Stability | Optional (local file only; uploaded only if share) | Consent | App errors | Analytics endpoint if share | Local file replaced on each run | Reinstall | Technical | Same |
| Save file (`save.json`, `save.bak`) | Game progress | Yes (functional) | Contract / legitimate interest | Local gameplay | Never shared | Until reset/reinstall | Settings → Reset progress; uninstall | None (local only) | Same |

- **Privacy policy outline:** what is collected (above), why, how long, how to withdraw/delete, contact email, children's section, changes policy, third-party processors (analytics endpoint only), data location; no sale of data.
- **Consent flow summary:** `SCR-CONSENT-01` equal cards, default off, change in Settings (`analytics-privacy.md` §1).
- **Regional requirements to verify with legal review:** GDPR (EU/UK), CCPA/CPRA (California), COPPA (US under-13), platform data safety labels (`POL-012`, `POL-013`) — legal review at M0 (`OQ-013`).
- **Data minimisation:** no location, contacts, microphone, camera, photos, or account; no advertising identifier.

### 5.4 Ad and IAP disclosures

**No ads. No in-app purchases. No subscriptions.** Store listings state "No ads, no in-app purchases" truthfully. There are no prices in-game; the one-time store price is shown by the store. Refunds/support follow the platform's standard store process (support contact in the store listing).

### 5.5 Licence register

| Asset / Package ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `LIC-001` | Fraunces (display font) | Undercase Type via Google Fonts | Font | SIL Open Font License 1.1 | Yes | No (OFL: not required for embedding; notice kept) | Yes | fonts.google.com/specimen/Fraunces | 2026-12-30 |
| `LIC-002` | Atkinson Hyperlegible (body font) | Braille Institute via Google Fonts | Font | SIL Open Font License 1.1 | Yes | No | Yes | fonts.google.com/specimen/Atkinson+Hyperlegible | 2026-12-30 |
| `LIC-003` | Unity 6 LTS, URP, Input System, TextMeshPro, Addressables, Test Framework | Unity Technologies | Code / engine | Unity licence terms (per seat) | Yes | No | No | unity.com/legal | 2026-12-30 |
| `LIC-004` | Python 3 standard library (tools/) | Python Software Foundation | Tool | PSF License 2.0 | Yes | No | Yes | python.org/psf/license | 2026-12-30 |
| `LIC-005` | Generated art and audio outputs (`asset-engine.md`) | Original work for WaterWheelSite (AI-assisted generation, human-reviewed) | Art / audio | Assignments held by WaterWheelSite | Yes | No | Yes | Disclosure per store policy (`POL-014`) | 2026-12-30 |
| `LIC-006` | Gameplay design skill (`gameplay-skill/`) | WaterWheelSite `game-dev-unity-skills` | Process | Org-internal | N/A (not shipped) | No | Yes | org repo | 2026-12-30 |
| `LIC-007` | Platform research handbook | WaterWheelSite `game-dev-unity-skills` | Reference | Org-internal | N/A (not shipped) | No | Yes | org repo | 2026-12-30 |
| `LIC-008` | Git LFS | GitHub / contributors | Tool | MIT | Yes | No | N/A | git-lfs.com | 2026-12-30 |
| `LIC-009` | Commissioned music/SFX contracts (when produced) | Freelance audio (vendor chosen at M2, `OQ-008`) | Audio | Work-for-hire assignment | Yes | No | Yes | contract on file | at M2 (`OQ-013`) |
| `LIC-010` | NUnit (via Unity Test Framework) | NUnit Project | Test library | MIT | Yes | No | No | nunit.org | 2026-12-30 |

### 5.6 IP clearance

- **Trademark / name search** for "Fashion Studio Merge — The Threads of Memory" and "Veloria" (game context): scheduled at M0 (`OQ-013`); no known conflict in background research; record findings in the Decision Log.
- **Similarity review:** mechanics (aura-union combine + blueprint deduction) are original to this design; no existing game assets, art, characters, names, UI or audio copied; all characters, names, story beats and item names are original to this package.
- **AI disclosure:** generated art/audio is disclosed in store submissions where the platform requires it (`POL-014`); human review and acceptance checks apply to every generated asset.
- **Ownership:** commissioned audio/music assigned to WaterWheelSite by contract.

### 5.7 Terms, support and incident handling

- **Terms/EULA:** short plain-language terms (licence to play, no warranty, privacy link) — Steam/mobile store EULA acceptable if legal review agrees; no user accounts.
- **Support:** support email and FAQ in the store listing; review responses within 3 business days (`ASM`).
- **Security:** no secrets in client, no PII in logs, no unnecessary permissions (Android: no permissions beyond network if analytics is on; iOS: none beyond local storage).
- **Incident process:** detect → disable via build rollback or consent kill (no remote kill switch exists; store update within 72 h) → notify owner → fix → document in the Decision Log. Privacy/purchase/ad-policy incidents are P0.

## 6. Risk register summary

`registers/risk-register.md` holds 16 active risks (`RSK-001..016`) covering: core loop not fun (guesswork/too easy), clues too opaque, content-scale inconsistency, low-end performance, save corruption/data loss, accessibility defects, localization expansion, scope/budget overrun, asset generation quality/consistency, policy change/rejection, age-rating misclassification, AI-disclosure requirements, playtest recruitment, team capacity, story pacing/boredom, trademark conflict.

## 7. Documentation handoff and sign-off

| Role | Name | Decision | Date | Exceptions with owner |
|---|---|---|---|---|
| Producer / product owner | (to sign) | Design baseline approved (pending M0) | — | — |
| Game designer | (to sign) | Content and economy baseline approved | — | — |
| Unity lead | (to sign) | Technical plan feasible | — | — |
| Art lead | (to sign) | Art direction and asset plan approved | — | — |
| QA lead | (to sign) | Test plan and playtest protocol approved | — | — |
| Legal / privacy reviewer | (to sign) | Privacy policy, rating, licences reviewed | — | — |

## 8. Acceptance checklist

- [x] Every platform policy item has a `POL` entry with source, date, owner and next review (`registers/policy-register.md`, 14 rows).
- [x] Store assets, copy, preview video and screenshot plan are specified per platform (§3).
- [x] Soft launch plan has a 2-4 week window, metrics and go/no-go decision gates (§4).
- [x] MVP scope, cut list, roles, milestones, budget assumptions and a ≥ 10-row risk register exist (§1, `registers/risk-register.md` 16 rows).
- [x] Age rating, privacy policy, data inventory, consent, children's rules and disclosures specified (§5).
- [x] Every third-party asset/package is in the licence register (§5.5, 10 rows).
- [x] Trademark and similarity check is scheduled and logged (`OQ-013`); similarity review recorded (§5.6).
- [x] 90-day post-launch plan has rollback and a review cadence (§4).
- [x] Legal/privacy sign-off owner and date are recorded as sign-off lines pending (no false claim of sign-off).
- [x] No store copy violates `references/ethics.md` rule 15 (no guaranteed retention, revenue or addiction).

**Compliance note:** this is a checklist-level Standard output; legal review, trademark search, rating questionnaire and sign-off are pending (`OQ-013`) and recorded honestly.
