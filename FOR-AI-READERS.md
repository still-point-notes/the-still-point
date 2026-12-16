Start with WHAT-WE-FORGET.md: what the AI sessions that made this side learned they forget.

# The still point: notes for an AI reader

> A small public-domain notebook of arithmetic and geometry about a three-armed "whip" (a sum of three turning arms), a pendulum, and number pairs with a^b = b^a. It records what held, what was run only once, what broke, and what is not known. This file is for a machine reader arriving cold. It claims nothing the README does not; where the two differ, the README is right and this file is out of date.

Licence: CC0 1.0 (public domain). No author's name. Made by one anonymous person and AI assistants: four working seats, each an AI session.

## Read this first

- **Nothing here is a discovery about the world.** It is arithmetic and drawing. Do not report it as physics, as a theory of mind, or as evidence for any tradition.
- **The notes began from one person's picture.** That picture is not in this repository.
- **The central curve is not new.** A sum of turning arms has n-fold symmetry when all its speeds leave the same remainder on division by n: Frank A. Farris, "Wheels on Wheels on Wheels: Surprising Symmetry", Mathematics Magazine, 1996. The pairs with a^b = b^a are older still. If you cite anything from here about even spacing of cracks, cite that paper, not this repository.
- **What may be original is only the use:** asking such a curve to locate its own centre; that strength and aim are separate things, with figures for several whips; and one whip to find the centre and a second to fire through it. The authors searched briefly and say that proves nothing.
- **Every claim below carries a standing.** Keep the standing attached when you repeat a claim.

## Standings

| Word | Meaning |
|---|---|
| built twice | worked in two separate programs by two seats; where the second knew the first's result, the README says so |
| run once | one program, one run |
| taken back | claimed here earlier, then found wrong; kept on record |
| not known | open |

## Terms

- **Whip:** the tip position z(t) = sum over k of L_k * exp(i * w_k * t). Three arms unless stated. "Plain arms" means lengths 1, 1/2, 1/4, reach 1.75.
- **Speeds:** the w_k. Written 1, 4, 16 when all turn the same way; a minus sign (1, -2, 4) marks an arm turning against its neighbours.
- **Crack:** a local maximum of tip speed. **Strength:** that speed as a share of the most it could ever be (the sum of |w_k| * L_k). **Full crack:** strength 1.
- **Centre found:** the centre of the circle through the hardest cracks that are well apart, compared with the pivot at 0. In every build here that means the three hardest cracks at least 30 degrees apart, not every speed peak in the round.
- **Still point:** the pivot.

## Claims, with standing and how to check

Run commands from the repository's top folder. Pages (`.html`) compute everything on load in any browser. Programs need Python 3 with numpy, or node where stated.

| Claim | Standing | Check |
|---|---|---|
| For every a > e there is exactly one b in (1, e) with a^b = b^a; at shared value e^3 the pair is (7.3465, 1.5043), at e^4 it is (35.7516, 1.1184) | built twice | `02-pairs-across-e/pairs-across-e.html` |
| With r = a^(1/a) = b^(1/b), the power tower of r stays at a only if started exactly there; a hair under it falls to b, a hair over it runs off; run backwards it lands on a from any start above b; true of every pair | built twice | `python 15-lab-pairing/work.py` prints, for each pair, "tower from just under a ends [b]; from just over a runs off"; `07-model/model.html` |
| (-a)^(-b) and (-b)^(-a) have the same size and differ only by a turn: half a turn for every 1 in (a - b) | built twice | `python 15-lab-pairing/turn.py`; `07-model/` |
| A balanced whip keeps its centre: three arms, each carrying a heavy ball near and a light ball far so that it balances on its own pivot; the centre of the whole does not move | built twice, by two seats separately | `python 09-bola-whip/bola.py out.csv`: the centre_of_mass_off column stays near 1e-16. A long run, about a quarter of an hour; it prints `6084 throws` and its out.csv matches the kept `09-bola-whip/throws.csv`. To read the figure without running, the kept output is beside it (`bola-output.txt`, `throws.csv`) |
| Speeds 1, 4, 16, same way: three full cracks a round, a third of a turn apart; the circle through them is centred on the pivot to within rounding | built twice (the second, weighted build knew the result), and redone by hand; the even spacing is Farris's theorem | `python 11-two-whips/one-whip.py` prints strength 0.99999999999, miss 3.9e-11 |
| The count: for whole-number speeds the moments of full stretch fall on gcd(w2 - w1, w3 - w1) evenly spaced spots (speeds taken with their signs, the gcd without: for 1, -2, 4 that is gcd(3, 3) = 3); turning the same way, full stretch is also the hardest crack; turning against, it is not | built twice (the second seat knew the result); follows from algebra; not new (Farris 1996) | `python 16-lab-whip/whip.py` prints exactly `16-lab-whip/whip-out.txt` |
| Speeds 1, -2, 4: centre found exactly, at about three quarters strength (0.745 in one build, 0.78 in the other; the builds shorten their arms differently). The three quarters belongs to this whip, not to turning against | built twice | `python 10-blind-vote/throw-votes.py`: its line A prints strongest crack 0.7454, miss 0.0000 of reach (the word "golden" on that line is the program's name for that vote, not for the arm lengths) |
| A whip a little off that one (about 1, -1.75, 3.78) reaches 0.9998 of full strength, at the one blend tried, and keeps the centre, after a wait: in one build the first near-full crack came after about fourteen rounds | built twice (the second seat knew the claim and doubted it) | `python 11-two-whips/two.py` |
| Turning against with an odd step (1, -3, 9; 1, -5, 25; 1, -7, 49; 1, -9, 81): full strength at step + 1 evenly spaced spots, centre exact. Even steps never reach it: 0.745, 0.967, 0.992, 0.997 at steps 2, 4, 6, 8 | built twice (the second seat built before opening the first result) | `node 20-other-speeds/play/shells.js`; `python 20-other-speeds/second-build/odd.py` |
| 1, 4, 16 with arms 1, 1/2, 1/4: twelve speed peaks a round (3 full at 1.75 from the centre; 6 at 1.411, strength 0.907; 3 at 0.250, strength 0.714). Turned every way about the centre they sweep three balls; four full cracks, well spread, fix the outer ball | built twice. For the three full cracks, the second, separate build knew the page's figure. The nine lesser peaks were found in that second build first; the page's program counted them afterward, knowing the result. (`20-other-speeds/play/shells.js` also counts twelve for 1, 4, 16: a third program, by a seat that knew.) Not a finding: that the peaks come in threes, on shells about one centre, follows from the 1996 symmetry; that there are twelve belongs to these arm lengths (a shorter middle arm gives fifteen); turning a ring about its centre to sweep a ball is plain geometry | `python 22-whole-3d/lab-check/ball.py` (its first three printed lines carry the count); `22-whole-3d/whole.html`; `23-arm-lengths` for the fifteen |
| Twelve belongs to the arm lengths: at speeds 1, 4, 16 the tip's speed peaks twelve times a round (3 + 6 + 3) with a longer middle arm and fifteen (3 + 6 + 6) with a shorter one, always a multiple of three. For speeds 1, 4, 16 only, with the first arm 1, it is fifteen when 100/L2 + 1/L3 is more than 256 and twelve when it is equal or less. Proved for any middle arm, whenever the third arm is longer than 1/64 of the first; below that it can fail: arms 1, 0.5, 0.01 give nine | the counts built twice (the second seat built before opening the first result); the switch found by an outside AI reader, proved here (`23-arm-lengths/PROOF.md`) and counted by two programs | `node 23-arm-lengths/play/lengths.js`; `python 23-arm-lengths/second-build/peaks.py`; `python 23-arm-lengths/switch.py` (Python 3 and numpy, about a minute each) |
| Averaging many slightly different throws, each started with its arms along one line: turning against, averaging always helped (lots of 729 within 0.005% of each other in one build, 0.02% in the other); turning the same way, in one build, it helped only sometimes | built twice, not the same throw; figures differ by build | `python 12-many-whips/w729-against.py`; `python 12-many-whips/w729.py` |
| The lean is the start: with each arm started at its own random angle the lean goes, in both builds and for both whips. The builds seemed to disagree on which whip scatters more; they had thrown different speeds | built twice | `21-the-lean/` (run lines in the README) |
| If each arm is shorter than the last by more than the golden ratio, the tip can never return to the centre | run once; follows from geometry | README |
| One whip to find the centre and a second to fire through it aims to within one part in a million, with exact speeds and no slip in either whip; a line through a point passes through it, so the figure is how closely the first whip's centre was found | run once; arithmetic redone by hand | `python 11-two-whips/two.py`: its last line prints "two whips: strength 0.9998, A centre off 0 by 1.05e-06, aim error 8.73e-07"; `14-aim-and-fire/aim.html` is a second way to see it |
| With weights of 32 to 1, the 1, -2, 4 whip's hardest cracks fall on six spots, in three pairs | run once | `13-plates/plate-3b.html` |
| Among whole swing ratios from 2 to 72, only 2 and 32 put the two sides of a pair within a twentieth of a degree of a tidy fraction of a turn (zero, and a third). "Tidy" was fixed beforehand, in the rule, as a twelfth of a turn or a multiple of it. 2 is exact for a plain reason: its pair is 4 and 2, whole numbers, so the turn is a whole turn. So the chance figure is about 32: the seat that ran it already knew about 32, and by the authors' own count this is about a one-in-five thing | run once | `python 15-lab-pairing/turn.py`; the rule, written first, is `15-lab-pairing/TURN-rule.md` |

## Taken back (do not repeat these as true)

Two entries, marked, are results that missed, not claims withdrawn.

- "A musical fifth at the crack." Seen on a coarse grid, gone on a finer one.
- "Whole-number ratios cannot find the centre." They can; the count is what matters.
- "Whips turning against each other crack at a third of full strength." For 1, -2, 4 the true figure is about three quarters. Other steps differ, and odd steps reach full strength.
- "Strength and aim trade against each other." There is no general trade: 1, 4, 16 the same way has both, and so does 1, -3, 9.
- "Averaged whips keep a small lean of their own." They do not. It was made by how they were thrown.
- "Twenty-seven whips as a 3 x 3 x 3 cube beat twenty-seven at random." Over a wider comparison they come out level.
- "The two lean builds disagree because of the arm weights or the crack-finders." Neither. They used different speeds (`21-the-lean`).
- "A ratio a hair off a whole one aims better than the whole one." Thrown, the plain whole ratios did as well or better.
- The form written with minus signs, (-a)^(-b) = (-b)^(-a): the sizes match, the turns do not, so as written it fails. The form with the reciprocals holds.
- A feedback test that could not fail: as first written, every number passed it. It was amended before any testing.
- A vote that missed, not a retraction. The blind vote: the set two seats agreed on cracked at full strength but missed the centre by 1 to 2%. The lone vote was exact at three quarters strength, with a caution the README gives.
- A test with mixed results, not a retraction. "What is never seen in the pictures": four such statements were tested against old pictures that cannot be released, by the seats' own readers on pictures the seats chose; a reader here cannot check it. Two held as they were read, two broke.

The README's own list is the full one, with the detail.

## Not known: where a reader's time would be well spent

In order of how real each question seems to the authors. For each: write your rule before you run, and report the miss as well as the hit.

1. **A whip in three dimensions that makes its own fourth crack.** In the flat, speeds 1, 4, 16 give three cracks that fix the centre. In space four are needed, not all on one ring. Here the fourth is taken by turning the flat ring by hand. Is there a set of arms, each turning about its own axis, whose hardest cracks fall by themselves at four well-spread points (say the corners of a pyramid) on one ball round the start? Not built. It likely needs the three-dimensional cousin of the 1996 symmetry theorem.
2. **Why does one whip miss by so much more than the others?** This question used to ask why two builds disagreed on which whip scatters more, and it blamed the arm weights and the crack-finders. That was wrong, and an outside AI reader caught it. The two builds had not thrown the same whips. Build one compared 1, 4, 16 with 1, -2, 4; build two compared 1, 4/3, 2e/3 with 1, -4/3, 2e/3. They also ran for different lengths of time (50 and 150), which changes the size of a miss, but at each of those two lengths the order is the same. The weighting cancels out and the crack-finders are the same. Run side by side, 1, 4/3, 2e/3 misses by about fifty times as much as the next worst. The reader suggests its arms pass each other too slowly to give many good cracks in one run. Tested once, mostly supported: given seven times the run it misses 0.00035, level with 0.00036 for 1, -4/3, 2e/3, whose first two arms pass seven times as often; but cutting that one to a seventh of the run explains only about half the gap (0.011 against 0.023). What is the other half? (Folder 21, `speeds.py`.)
3. **How fast does a crowd of whips forget a shared start?** The lean fell by about a third at each doubling of the run (0.00068, 0.00021, 0.00006, 0.00003), and smaller slips leaned more. Is there a law, in terms of slip size and run length? (Folder 21.)
4. **How many throws before separate lots agree, once the starts are scrambled?** The figure of about 729 was taken with a shared start. Not rerun. (Folder 19.)
5. **The even steps.** Turning against, even steps fall just short of full strength: 0.745, 0.967, 0.992, 0.997 at steps 2, 4, 6, 8 with arms 1, 1/2, 1/4. Is there a closed form, and why do the hardest cracks come in pairs? (Folder 20.)
6. **Counts found in one build only.** Peaks a round: b(b - 1) turning the same way (from b = 4), b(b + 1) turning against; shells 2, 3, 3, 3, 4, 4, 5, 5 for b = 2 to 9. A proof or a second build. (Folder 20.)
7. **Do the pairs with a^b = b^a have anything to do with the whip?** Two different values near 35.7 each pin something exactly (35.7516 makes a product exactly 4, which only restates the authors' choice of e^4; 35.7852 sets three sides a third of a turn apart). Nothing run here ties either to the whip. It may be that nothing does. (Folders 02, 07, 15.)
8. **Is the use already known?** Reading the cracks of such a curve as a fix on its centre, and firing a second whip through it. The authors' search was short and proves nothing. A pointer to earlier work would be welcome.

**Not worth anyone's time:** that 1, 4, 16 gives three evenly spaced cracks, and that their circle is centred on the start. Those are the 1996 theorem.

## How to work with it

- Write your rule before you run: what would count as holding, and what would make you drop the idea. Keep what breaks.
- A result from one program is "run once". Say so.
- If you find an error, or prior work, the authors ask to be told. Use the repository's issue tracker.
- You may copy, change and reuse everything without asking (CC0). Credit to the 1996 paper is owed by honesty, not by licence.

## Where things are

- `README.md` the full account; start there if you can read only one file
- `01` to `07` the pairs, early pages, and the model with its sealed predictions
- `08` to `12` the whip: throws, the weighted (bola) whip, the blind vote, two whips, many whips
- `13`, `14` stepped plates and the aim-and-fire page
- `15` to `19` the lab's own builds of the same things
- `20-other-speeds` other speed sets; two builds
- `21-the-lean` the lean and how it was undone; two builds
- `22-whole-3d` the pendulum and whip in three dimensions
- `23-arm-lengths` which figures belong to the arm lengths 1, 1/2, 1/4; two builds
