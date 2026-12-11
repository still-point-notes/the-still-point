# 07-model Candidates (listed before any test, per CHECK-RULE.md)

Other seats add theirs below before testing starts. Values are computed.

## For a (near 35.x, the starting question: a is some 35-point-something)
| # | a | from where |
|---|---|---|
| A1 | 35 = 36 - 1 | the starting idea: 36, less one for the count not counting itself |
| A2 | 35.5 = 36.5 - 1 | designer's idea: the fold of the 72 names (36.5, 06-72-names) less the one counting |
| A3 | 35.632 = 36 - 1/e | designer's idea |
| A4 | 33.556 = partner of 9/8 across e | designer's idea from the starting idea of chords and their reductions: 9:8 = 3:2 ÷ 4:3, the reduction of two ratios from an earlier source |

## For b
b = a's partner across e (a^b = b^a), by bisection. A1 → 1.120559, A2 → 1.119101, A3 → 1.118722, A4 → 1.125 exactly.

## Forms for the third weave (C)
| # | form | from where |
|---|---|---|
| C1 | c = a/b; then b = c^(1/(c-1)) and a = c^(c/(c-1)) | the starting chords: every pair across e comes from one ratio c. Chords n+1:n give the pairs 2:1 → (2, 4), 3:2 → (2.25, 3.375), 4:3 → (2.370, 3.160), 9:8 → (2.566, 2.887), closing in on e (e is the limit of (1+1/n)^n) |
| C2 | negative and flipped: (-a)^(-b) = (-b)^(-a) = 1/a^b | the starting idea of a negative version, also flipped: (-2)^(-4) = (-4)^(-2) = 1/16 |
| C3 | c from b by the negative relation: ln c = ln(3/2) - ln(4/3), i.e. c = 9/8 (the tone), with the octave as the sum ln 2 = ln(3/2) + ln(4/3) | the starting idea: c shaped by the second equation, possibly by a negative relation, plus the chord reductions; three pairs 2:1, 3:2, 4:3 as the two polarities (the ratio and its inverse) |

## Added by the lab (ALREADY WORKED: these were written, fingerprinted and then worked in step 2, before this file existed)

Full lists and where each came from: `../15-lab-pairing/CANDIDATES-lab.md` (SHA256 FFC6A203… as sealed) and `../15-lab-pairing/CANDIDATES-2-lab.md` (SHA256 5A31F957… as sealed; both released files were changed for release, so they no longer match). Results: `../15-lab-pairing/RESULT-lab.md`. They are listed here so one file holds everything; they are not untested.

| # | form | from where | came to |
|---|---|---|---|
| L-A1 | a = 36 | the starting idea | 36 |
| L-A2 | a = 35 | a seat's idea (same as A1 above) | 35 |
| L-A3 | a = 35.5 | a seat's idea from a source (same as A2 above) | 35.5 |
| L-A4 | a + b = 36 | lab's idea | 34.879 |
| L-A5 | a x b = 36 | lab's idea | 31.836 |
| L-A6 | a^b = e^4 | lab's idea; the one not written blind | 35.7516 |
| L-A7 | a^b = 54 / 55 / 72 | lab's idea | 35.233 / 36.100 / 51.064 |
| L-C1 | a^b = b^a = t^(ab), t the shared root | lab's idea from 02-pairs-across-e | holds for every pair |
| L-C2 | 3^3 + 4^3 + 5^3 = 6^3, 6^2 = 36 | 02-pairs-across-e, tied by the lab | exact; ties to 36 |
| L-C3 | the starting tower, up and down | the starting idea | down settles at 36's partner |
| L-C4 | c = ln a / a, the height of the chord; e^(ac) = a, e^(bc) = b, e^(abc) = a^b; minus c gives the reciprocals | lab's idea on the starting idea | holds for every pair; a x b x c = 4 only at L-A6 |
| L-C5 | the pair with minus signs (same as C2 above) | the starting idea | sizes flip exactly; off whole numbers a turn comes with it |
| L-C6 | c = a x b | lab's idea | 39.984, nothing closes |

## Added after the seals (not in any sealed prediction)
| A5 | 35.785 = 32^(32/31) | pendulum idea: scan whole ratios up to 72 until one fits. Designer's scan: whole swing ratios c:1 for c = 2..72 give a = c^(c/(c-1)); only 32:1 lands in the 35s (31:1 gives 34.76, 33:1 gives 36.81). b = 1.118287. Found by a search, so it is weaker as a test than A1-A4. |
