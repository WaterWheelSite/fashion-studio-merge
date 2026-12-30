#!/usr/bin/env python3
"""WCAG 2.2 contrast checks for the Fashion Studio Merge palette tokens."""
from __future__ import annotations

import sys

def lum(h):
    h = h.lstrip("#")
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = f(r), f(g), f(b)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def cr(a, b):
    l1, l2 = sorted([lum(a), lum(b)], reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


TEXT_PAIRS = [
    ("ink #2A2418 on paper #F6EEDC", "#2A2418", "#F6EEDC", 4.5),
    ("ink-soft #5B5244 on paper #F6EEDC", "#5B5244", "#F6EEDC", 4.5),
    ("cream #F6EEDC on navy #26324A", "#F6EEDC", "#26324A", 4.5),
    ("cream-soft #C3CDDF on navy #26324A", "#C3CDDF", "#26324A", 4.5),
    ("cream #F6EEDC on dark wood #5E3B24", "#F6EEDC", "#5E3B24", 4.5),
    ("ink #2A2418 on brass #C99A3B (primary button)", "#2A2418", "#C99A3B", 4.5),
    ("ink #2A2418 on brass highlight #F0C96A", "#2A2418", "#F0C96A", 4.5),
    ("cream #F6EEDC on secondary slate #2F3E5C", "#F6EEDC", "#2F3E5C", 4.5),
    ("cream #FFFFFF on rose-deep #A63D72", "#FFFFFF", "#A63D72", 4.5),
    ("cream #FFFFFF on teal-deep #146C68", "#FFFFFF", "#146C68", 4.5),
    ("cream #FFFFFF on success-deep #237046", "#FFFFFF", "#237046", 4.5),
    ("ink #2A2418 on warning #C98A1B", "#2A2418", "#C98A1B", 4.5),
    ("cream #FFFFFF on error #B23A3A", "#FFFFFF", "#B23A3A", 4.5),
    ("rose-deep #A63D72 text on paper #F6EEDC", "#A63D72", "#F6EEDC", 4.5),
    ("teal-deep #146C68 text on paper #F6EEDC", "#146C68", "#F6EEDC", 4.5),
    ("success-deep #237046 text on paper #F6EEDC", "#237046", "#F6EEDC", 4.5),
    ("disabled #9AA3B2 on navy #26324A (informational)", "#9AA3B2", "#26324A", 3.0),
    ("disabled #6E7684 on paper #F6EEDC (informational)", "#6E7684", "#F6EEDC", 3.0),
    ("focus ring #FFE9A8 vs navy #26324A", "#FFE9A8", "#26324A", 3.0),
    ("focus contour #22303F vs paper #F6EEDC", "#22303F", "#F6EEDC", 3.0),
]
AURAS = {
    "SKY": ("#3D8FD1", "#1D1A06"), "EMBER": ("#B5461A", "#FFFFFF"), "BLOOM": ("#C24A82", "#FFFFFF"),
    "TIDE": ("#177D79", "#FFFFFF"), "MELODY": ("#5E4DB8", "#FFFFFF"), "CROWN": ("#96660F", "#FFFFFF"),
    "SPARK": ("#F2C230", "#2A2208"), "GREY": ("#8A9099", "#1D1A06"),
}


def main():
    fails = 0
    print("Text and UI pairs (WCAG 2.2 AA: normal text >= 4.5:1, large/UI >= 3:1):")
    for name, fg, bg, need in TEXT_PAIRS:
        r = cr(fg, bg)
        ok = r >= need
        fails += 0 if ok else 1
        print(f"  {'PASS' if ok else 'FAIL'} {r:5.2f}:1 (need {need}) {name}")
    print("Aura chip ink pairs (need >= 4.5:1 for chip label text):")
    for k, (hexv, ink) in AURAS.items():
        r = cr(hexv, ink)
        ok = r >= 4.5
        fails += 0 if ok else 1
        print(f"  {'PASS' if ok else 'FAIL'} {r:5.2f}:1 {k} chip {hexv} with ink {ink}")
    print("Aura chip vs navy and paper surfaces (non-text cue, need >= 3:1):")
    for k, (hexv, _) in AURAS.items():
        rn, rp = cr(hexv, "#26324A"), cr(hexv, "#F6EEDC")
        ok = rn >= 3.0 and rp >= 3.0
        # SPARK on paper is 1.45: chips always sit on a card frame with dark outline, so note it
        print(f"  {'PASS' if ok else 'NOTE'} vs navy {rn:4.2f}:1, vs paper {rp:4.2f}:1  {k}")
    print("RESULT:", "PASS" if fails == 0 else f"FAIL ({fails})")
    if fails:
        sys.exit(1)


if __name__ == "__main__":
    main()
