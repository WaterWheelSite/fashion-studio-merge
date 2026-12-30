#!/usr/bin/env python3
"""Generate animation-audio.md from spec_anim.py and spec_audio.py."""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fsm_data as D  # noqa: E402
import spec_anim as SN  # noqa: E402
import spec_audio as AU  # noqa: E402

DATE = D.DATE


def esc(x):
    return str(x).replace("|", "/").replace("\n", " ").strip()


def main():
    anims = SN.get_anims()
    sfx = AU.get_sfx()
    mus = AU.get_music()
    haps = AU.get_haptics()
    counts = Counter(a["kind"] for a in anims)
    sfx_variants = sum(s["variants"] for s in sfx)
    mus_outputs = sum(len(m["stems"]) for m in mus)
    L = []
    L.append("# Animation and Audio — Fashion Studio Merge: The Threads of Memory\n")
    L.append(f"Owners: animation/art lead and audio lead. Feedback timings, the intensity ladder, the pentatonic pitch rule, colour combo and reward IDs are owned by "
             "`references/game-feel-and-reward.md` and the values in `reward-map.md`. Measurable accessibility and photosensitivity rules are owned by "
             f"`accessibility-localization.md`. All prompt outputs are in `asset-engine.md`. Generated {DATE} from `tools/spec_anim.py` and `tools/spec_audio.py`.\n")
    L.append(f"**Inventory:** {len(anims)} animation definitions ({counts.get('sheet', 0)} sprite-sheet driven, {counts.get('procedural', 0)} procedural tweens) · "
             f"{len(sfx)} SFX bases / {sfx_variants} variant outputs · {len(mus)} music cues / {mus_outputs} stem outputs · {len(haps)} haptic patterns.\n")
    L.append("## 1. Animation principles and rules\n")
    L.append("- **Animate what communicates state, character, input or payoff.** No decorative loop runs over the bench centre; ambient motion stays low-opacity and pauses with Pause, modals or offscreen.\n"
             "- **Latency:** visible/audible feedback begins within **100 ms** of input (`references/game-feel-and-reward.md`; `PARAM-009`); button press travel completes in ≤80 ms; every animation has a deterministic end state.\n"
             "- **Interrupt and cancel:** every row states its interrupt behaviour. Presentation animations never change logical state: the rules layer commits first (the item is already discovered), then the animation plays; skipping or a second tap snaps to the committed state.\n"
             "- **Timing and easing:** short actions ease out; releases use a small overshoot (≤6%); no animation locks input longer than its stated duration; at most one buffered action is accepted.\n"
             "- **Reduced motion:** every row has a reduced-motion replacement (static outline, instant swap, or card plus text). The toggle is independent and persists.\n"
             "- **Sound-off:** every critical cue has a visual, text or haptic substitute; no meaning is carried by sound alone.\n"
             "- **Photosensitivity:** no animation exceeds 3 flashes per second; no full-screen white flash; the hottest reward step is a localised warm gold glow.\n"
             "- **2.5D rules:** top-left 45 degree light never flips; buttons travel exactly their bevel height (primary 10 px, secondary 8 px, icon 6 px); parallax factors far 0.15 / mid 0.40 / near 0.80 / foreground 1.20; reduced motion sets parallax to 0 and stops ambient drift; squash and stretch stays ≤8% so silhouettes stay readable.\n"
             "- **Performance:** sprite sheets are small (largest sheet 1792x512) and pooled; max 48 confetti pieces at Level 5 and 96 at Level 6 milestones only; max 40 active particles at once; offscreen ambient layers pause; no per-frame allocations in gameplay animation paths.\n")
    L.append("## 2. Animation register\n")
    L.append("Every `ANM` ID used in `screens-and-ui.md`, `mechanics.md`, `reward-map.md` or `asset-engine.md` is defined here. Durations are milliseconds; `loop` is `Yes` or `No`.\n")
    L.append("| Anim ID | Target | Trigger | Description | Duration (ms) | Easing | Loop? | Layers | Interrupt behaviour | Reduced-motion alternative | Sound ID | Haptic | Priority |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for a in anims:
        L.append(f"| `{a['id']}` | {esc(a['target'])} | {esc(a['trigger'])} | {esc(a['desc'])} | {a['dur']} | {a['easing']} | {a['loop']} | {esc(a['layers'])} | {esc(a['interrupt'])} | {esc(a['reduced'])} | {esc(a['sound'])} | {a['haptic']} | {a['priority']} |")
    L.append("")
    L.append("### 2.1 Button and control state coverage\n")
    L.append("Every interactive control uses the shared state set: idle shimmer (`ANM-UI-007`), hover lift (`AST-UI-001-hover` / `AST-UI-002-hover`), focus ring pulse (`ANM-UI-006`), press-down (`ANM-UI-004`, 70 ms, travel = bevel height), release spring-back (`ANM-UI-005`, 160 ms, 6% overshoot), disabled/locked wiggle (`ANM-UI-008`), soft error shake (`ANM-UI-009`), success flash (badge `ANM-UI-017` / stamp `ANM-UI-019`) and toggle/tab/slider states (`ANM-UI-010`, `ANM-UI-011`, `AST-UI-006-pressed`). A button with only a colour change fails delivery; press travel, shadow change and timings are specified in the rows above.\n")
    L.append("### 2.2 Ambient layer coverage (2.5D worlds)\n")
    L.append("Each chapter has four parallax layers (`AST-BG-001..016`), each with its own looping ambient animation `ANM-AMB-001..016`: far (parallax 0.15, 16 s loop), mid (0.40, 14 s), near (0.80, 10 s), foreground (1.20, 12 s, 60% opacity, frame edges only). Studio dust motes (`ANM-AMB-017`) and hanging-thread sway (`ANM-AMB-018`) add quiet life and pause during weaving, modals and reduced motion. Speeds, loop lengths and pause rules are in the rows; ambient motion never crosses the bench centre above 12% opacity.\n")
    L.append("### 2.3 Colour-combo animation pairing\n")
    L.append("The 6-step colour ladder in `reward-map.md` pairs each step with a discovery chime pitch and a VFX sheet: step 1 tick (`ANM-FX-001`, `SFX-GP-004` / `SFX-GP-007-v1`), step 2 discovery pop (`ANM-FX-002`, `SFX-GP-007`), step 3 chain (`ANM-FX-003`, `SFX-GP-008`), step 4 rekindle / socket complete (`ANM-FX-004`, `ANM-FX-012`, `SFX-GP-013`), step 5 present payoff (`ANM-END-001`, `ANM-FX-007`, `SFX-GP-018`), step 6 chapter/finale milestone (`ANM-END-002`, `ANM-END-003`, `ANM-END-005`, `MUS-012` / `MUS-015`).\n")
    L.append("## 3. Audio direction\n")
    L.append("- **Mood:** a warm storybook music box in a lamplit attic — felt piano, nylon guitar, celesta, music box, clarinet, violin, cello, small brass, brushed percussion. Chapter 3 thins to muted strings and a single warm line; Chapter 4 returns full and luminous.\n"
             "- **Tempo range:** 66-118 BPM. Keys: D major as the home key of the theme, G major for the studio, C major for the map, A minor / D minor for the grey season, F major for the attic.\n"
             "- **Character sound personality:** each character has a short signature motif on one instrument (see `SFX-CHAR-001..024`), no spoken words; the portrait animation and nameplate carry the same identity visually.\n"
             "- **Intended feeling:** menu = welcome and wonder; studio = calm focus; discovery = bright delight; payoff = proud celebration; afterglow = warm closure; grey season = tender, not frightening.\n")
    L.append("## 4. SFX register\n")
    L.append("| Sound ID | Sound name | Target / character | Action or state | Description | Variants | Length (ms) | Pitch range | Priority | Mix group | Sound-off visual substitute |\n|---|---|---|---|---|---|---|---|---|---|---|")
    for s in sfx:
        L.append(f"| `{s['id']}` | {esc(s['name'])} | {esc(s['target'])} | {esc(s['moment'])} | {esc(s['desc'])} | {s['variants']} | {s['length_ms']} | {esc(s['pitch'])} | {s['priority']} | {s['group']} | {esc(s['sound_off'])} |")
    L.append("")
    L.append("Pitch and variation rules follow `references/game-feel-and-reward.md`: discovery chimes climb the major pentatonic scale C5-D5-E5-G5-A5-C6-D6-E6 across a discovery chain (up to two octaves) and reset when the chain ends; repeated actions use 3-5 variants with 2-4% random pitch variation; a 150-300 ms quiet dip is inserted before each payoff (`SFX-GP-009` and `SFX-GP-018`).\n")
    L.append("## 5. Music system\n")
    L.append("| Music ID | Track / layer | When it plays | Mood | Tempo (BPM) | Key | Length (s) | Loop points | Fade in / out (ms) | Stems (outputs) |\n|---|---|---|---|---|---|---|---|---|---|")
    for m in mus:
        stems = "; ".join(f"{s[0]}: {s[1]}" for s in m["stems"])
        L.append(f"| `{m['id']}` | {esc(m['name'])} | {esc(m['when'])} | {esc(m['mood'])} | {m['bpm'] or 'free'} | {m['key']} | {m['length_s']} | {esc(m['loop'])} | {m['fade_in']} / {m['fade_out']} | {esc(stems)} |")
    L.append("")
    L.append("**Adaptive studio music:** `MUS-002` (base) always plays in the studio; `MUS-003` (flow layer) fades in 400 ms when weaving starts and during discovery chains, and fades out after 6 s without a weave; `MUS-004` (bloom layer) fades in 200 ms for 12 s after each discovery. Layers are beat-locked (84 BPM, G major, 32/24 s multiples of 8 bars) so they can enter and leave on bar boundaries. Chapter 3 uses `MUS-008`; Chapter 4 uses `MUS-009`; post-game uses `MUS-016`.\n"
             "**Transitions:** menu to map 600 ms crossfade; map to brief 500 ms; brief to studio 400 ms; studio to presentation 150 ms cut into `MUS-011`/`MUS-012`; win stinger `MUS-013` over a −6 dB ducked music bus; chapter complete `MUS-014`; ending `MUS-015`.\n"
             "**Silence rules:** 250 ms quiet dip before the presentation fanfare (`SFX-GP-018`) and before the discovery bloom (`SFX-GP-009`).\n"
             "**Pause behaviour:** music ducks −12 dB in Pause and Settings; audio focus loss (call, app switch, tab blur) fades music to 0 over 150 ms and resumes over 300 ms.\n")
    L.append("## 6. Mixing, technical and sound-off\n")
    L.append("- **Mixer groups:** Master, Music, SFX, UI, Characters, Ambience. Default levels: Music −4 dB, SFX 0 dB, UI −3 dB, Characters −2 dB, Ambience −12 dB. Player sliders: Master, Music, SFX.\n"
             "- **Loudness target:** −16 LUFS integrated, peaks below −1 dBTP (ASM; verify per platform). Music bus sits at −14 LUFS under SFX.\n"
             "- **Ducking:** music dips −6 dB under presentation fanfares and chapter stings (attack 60 ms, release 400 ms).\n"
             "- **Voice limit and priority:** max 12 simultaneous SFX; priority P0 > P1 > P2 > P3; steal lowest priority, then oldest; discovery chimes and fanfares never stolen.\n"
             "- **Pitch variation and anti-repetition:** variants rotate without immediate repeat; pitch variation per the register.\n"
             "- **Formats and import:** 48 kHz masters, mono SFX, stereo music; Ogg Vorbis quality 6 in builds; loops carry metadata; music streamed, SFX loaded in small banks per screen; SFX pool of 16 AudioSources.\n"
             "- **Audio focus handling:** calls, notifications, app background and web tab switches duck or mute and restore safely; audio unlocks on the first tap.\n"
             "- **Sound-off mode:** the whole game is completable with sound off. Every critical cue has a visual substitute listed in the SFX register: discovery = banner + card + glow; no-resonance/fray/knot = VFX plus caption text; chimes = badge/stamp + count-up; presentation = outfit art + confetti + banner; ambient layers are visual-only. Subtitles and captions are always available for story beats (`SCR-STORY-01`).\n")
    L.append("## 7. Haptics map\n")
    L.append("| Haptic ID | Event | Pattern | Strength | Platform support | Off switch |\n|---|---|---|---|---|---|")
    for h in haps:
        L.append(f"| `{h['id']}` | {esc(h['event'])} | {esc(h['pattern'])} | {h['strength']} | {esc(h['support'])} | {esc(h['off'])} |")
    L.append("")
    L.append("Haptics are optional and never the only feedback; the Haptics toggle is independent in Settings.\n")
    L.append("## 8. Audio asset list and acceptance criteria\n")
    L.append(f"- Audio outputs: {len(sfx)} SFX bases ({sfx_variants} variants) and {len(mus)} music cues ({mus_outputs} outputs). Every output has a prompt row in `asset-engine.md` (Batch 8 and Batch 9); fonts and procedural animations are source-only.\n"
             "- Licences: all sound and music are original commissions or original generated work for WaterWheelSite; no third-party sample libraries without a licence record (`release-legal.md`).\n")
    L.append("**Acceptance checklist**\n")
    L.append("- [x] Every animation and sound ID has a trigger, duration/timing, priority and sound-off or reduced-motion substitute.\n"
             "- [x] Every category that exists (screens, buttons, objects, characters, win/fail, tutorial, ambient layers) has real `ANM` IDs with the required columns.\n"
             "- [x] Buttons have the full state animation set with exact ms timings and depth travel.\n"
             "- [x] Every background and foreground layer has an ambient loop ID.\n"
             "- [x] Every colour-combo step has its animation and pitch pairing.\n"
             "- [x] Music layers, triggers, transitions, mixer groups, ducking, voice limit and mute are set.\n"
             "- [x] Loudness target and per-platform verification are stated.\n"
             "- [x] Reduced-motion alternatives, photosensitivity limits and the sound-off path are complete.\n"
             "- [x] Haptics have a map, toggle and non-haptic fallback.\n"
             "- [x] Licences are recorded for every sound, track and font (see `release-legal.md`).\n")
    L.append("**Compliance note:** all IDs are generated from the specs and cross-checked by `tools/validate_package.py`; "
             f"{len(anims)} animations, {len(sfx)} SFX bases, {len(mus)} music cues and {len(haps)} haptic patterns.\n")
    out = DOCS / "animation-audio.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"animation-audio.md: {len(anims)} ANM, {len(sfx)} SFX bases/{sfx_variants} outputs, {len(mus)} MUS/{mus_outputs} outputs, {len(haps)} HAP")


if __name__ == "__main__":
    main()
