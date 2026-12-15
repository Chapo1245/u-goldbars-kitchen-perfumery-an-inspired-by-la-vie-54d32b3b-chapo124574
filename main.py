#!/usr/bin/env python3
"""Deterministic entry writer (stdlib only).

Recipe arithmetic (grams):
  top   = 0.7 + 0.5                 = 1.2
  heart = 1.0 + 0.5 + 0.5           = 2.0
  base  = 1.2 + 0.8 + 0.5 + 0.3     = 2.8
  oils  = 1.2 + 2.0 + 2.8           = 6.0
  total = 6.0 oils + 24.0 alcohol   = 30.0  (20% scent)
"""
import os

ENTRY = """Sweet Iris-Praline (inspired-by, not the original) — 30.0g spray
Fragrance oils, 0.1g scale, perfumer's alcohol (96%) 24.0g.
Top (1.2g): pear 0.7g, blackcurrant 0.5g.
Heart (2.0g): iris 1.0g, jasmine 0.5g, orange blossom 0.5g.
Base (2.8g): praline 1.2g, vanilla 0.8g, tonka bean 0.5g, patchouli 0.3g.
Oils 6.0g + alcohol 24.0g = 30.0g (20% scent).
1) Tare a clean 50ml glass spray bottle. Fresh pipette per oil: add base, heart, then top, taring between oils; swirl 30 sec.
2) Add alcohol, cap, shake 1 min, label with date.
3) Macerate 14 days dark; shake 10 sec daily in week 1, then leave alone.
4) Rest 48h; test on paper: fruit, powdery iris, warm praline-vanilla.
Safety: patch-test one spray inside your elbow; wait 24h, do not use if it itches or reddens.
"""

assert abs((0.7 + 0.5) - 1.2) < 1e-9
assert abs((1.0 + 0.5 + 0.5) - 2.0) < 1e-9
assert abs((1.2 + 0.8 + 0.5 + 0.3) - 2.8) < 1e-9
assert abs((1.2 + 2.0 + 2.8 + 24.0) - 30.0) < 1e-9
assert 1 <= len(ENTRY) <= 800, len(ENTRY)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
