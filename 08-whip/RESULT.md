# 08-whip result (rule fingerprint 1fb017bae4f31b12 for the rule as sealed; the released RULE.md had one private line replaced by a plain statement, so it no longer matches; written after the run, the rule unchanged)

3960 throws (k 1-72, q 1-3, bends 30-150 degrees), energy kept to 4e-8. Every throw in throws.csv; code in whip.py.

1. **Crack grows with k, then levels.** Median crack 1.69 at k=1, 2.71 at k=4, 3.55 at k=32, 3.65 at k=72; best throws reach 8. No k stands out. *Prediction 1 held.*
2. **The tip cracks at the edge.** Median distance 0.96 of full length; 2869 of 3960 above 0.8, 301 inside 0.5. *Prediction 2 held: targets go on the edge.*
3. **Turning-rate ratios at the crack** (counts within 3%): 1.25: 24; 4:3: 68; 1.4: 103; **3:2: 162**; 1.6: 82; 1.75: 53; 2:1: 240; 2.25: 373. The fifth stands clearly above both neighbours (162 against 103 and 82). 4:3 and 2:1 do not. *Prediction 3 broke, for 3:2 only.* Caveat: the bends are a coarse grid of five, so this wants a finer rerun before it counts.

The best cracks: lightest tip (k near 72), equal links (q=1), tightest bend (30 degrees), and, in the best throws, at the very edge.

## Finer rerun (same day; bends every 5 degrees, 10800 throws, throws-fine.csv, whip-fine.py)
Counts within 2%: 1.3: 194; 4:3: 179; 1.37: 227; 1.4: 176; 1.45: 137; **3:2: 135**; 1.55: 160; 1.6: 99; 1.9: 196; **2:1: 325**; 2.1: 481. The 3:2 bump is gone: it came from the coarse grid. No music ratio stands out. *Prediction 3 holds after all.* The edge holds again (median 0.97; 7773 of 10800 above 0.8).
