# Result: the lean came from the shared start (second build)

Rule: `RULE.md`, written before the run. Program `lean.py`, output `output.txt` (one `out-*.txt` per case). Two lots of 729 throws per case (seeds 1 and 2). Each lot's averaged centre is given as a fraction of the reach.

| Case | Turning | Lot 1 centre (off) | Lot 2 centre (off) | Gap |
|---|---|---|---|---|
| A: all arms start at 0, t to 150 | same way | (+0.0052, −0.0019), 0.0056 | (+0.0060, −0.0019), 0.0063 | 0.0008 |
| A | against | 0.00009 | 0.00005 | 0.00005 |
| B: each arm starts at a random angle | same way | (−0.0018, −0.0023), 0.0029 | (+0.0004, +0.0024), 0.0024 | 0.0052 |
| B | against | 0.00006 | 0.00001 | 0.00006 |
| C: start at 0, run 4× longer (t to 600) | same way | (+0.0019, −0.0006), 0.0020 | (+0.0014, −0.0000), 0.0014 | 0.0008 |
| C | against | 0.00001 | 0.00002 | 0.00000 |

- **A reproduces `12-many-whips` exactly** (0.0056 / 0.0063, gap 0.0008; against 0.00009 / 0.00005), so the program is the same.
- **B: the lean can no longer be told from scatter, and the two lots lie on opposite sides; they still sit 0.24% to 0.29% off.** By the rule, each lot is closer to 0 (0.0029, 0.0024) than twice the gap (0.0104), and the two lots now lie on opposite sides of the centre, not together in one direction. What is left is plain scatter: random starts make single throws noisier in this build, so the lots disagree by about 0.5%, but neither leans.
- **C: a longer run shrinks it.** Four times longer cuts the same-way lean from about 0.6% to about 0.15–0.2%. It still points the same way (+x): a short run that has not forgotten its start.
- **Against:** already near zero; with a random start or a longer run it drops to about 0.00001–0.00006, at the noise.

**So the "about 0.6% off" of the same-way lots of 729 is not a property of the whip.** It comes from every throw starting with its arms in one line and running too short to forget it. This agrees with the first build (`../build-one`).

To rerun: `python lean.py A same` (and `A against`, `B same`, `B against`, `C same`, `C against`); each prints one line of `output.txt`. Python 3 and numpy. Case C takes the longest.
