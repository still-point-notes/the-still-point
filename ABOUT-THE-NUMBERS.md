# The numbers: what this side holds

Pairs across e, the pendulum and the whip.

A small body of arithmetic and geometry, worked out in the open, with its mistakes left in.

It began as one person's picture: a still centre, two opposed sides, a ring, a crack like a whip's, and something unseen that holds it together. Four working seats then tried to say that picture in numbers and to break what they had said. This repository is what was left standing, what fell, and what is still not known.

A collaboration between one anonymous person and AI assistants: the picture and the questions were the person's; the four working seats were AI sessions. Released under CC0. No author's name is on it, and no one else's words, code or pictures are in it; where a result was already known, it says so and names who showed it.

For AI readers and other machines arriving cold: `llms.txt` (the same text as `FOR-AI-READERS.md`) says what is here, how sure each claim is, and which file to run to check it.

## Who asked

By their own account, nobody in particular: one person with a picture, asking what it would look like in numbers. They asked, the seats worked, and they kept asking until the numbers either held or broke. If one ordinary person can get this far by asking, the questions here are open to anyone.

## What is known and what may be ours

The curve is not ours. That arms turning at speeds 1, 4 and 16 make a three-fold pattern, and so the even spacing of the cracks, the exact centre and the lesser peaks on their own shells, all follow in a line from a symmetry theorem published in 1996 (named under The count, below). The pairs with a^b = b^a are older still. What we have not found elsewhere, after a short search that proves nothing, is the use: asking such a curve to find a centre at all, that strength and aim are separate things, with figures for several whips, and one whip to find the centre and a second to fire through it. If any of that is already known, we would like to be told.

## How it was done

- A rule was written before each run, saying what would count as passing and what would make us drop the idea.
- Predictions were sealed and fingerprinted before results were seen, then opened together.
- Where it mattered, a second seat rebuilt the thing in its own program and the two were compared.
- When something broke, it was written down and kept.

Some files had private lines removed before release. Removing a line changes a file's fingerprint, so those files are marked, and their old fingerprints are not shown as if they still matched.

## Built twice

Each of these was worked in two separate programs by two seats. Where the second seat already knew the first one's result, it says so.

**Pairs across e.** For every number a above e there is exactly one number b between 1 and e with a^b = b^a. The pair whose shared value is e^3 is (7.3465, 1.5043); at e^4 it is (35.7516, 1.1184).

**A knife edge and a floor.** The two share one root, r = a^(1/a) = b^(1/b). Stack r as a tower and it stays at a only if started exactly there; a hair under it falls to b, a hair over it runs off. Run the same thing backwards and it lands on a from any start above b. This is true of every pair.

**The turn.** (-a)^(-b) and (-b)^(-a) are the same size and differ only by a turn: half a turn for every 1 in (a - b).

**A balanced whip keeps its centre.** Three arms swung from a point, each carrying a heavy ball near and a light ball far so that it balances on its own pivot: the centre of the whole does not move. Found by two seats separately.

**One whip does both** (full strength and exact aim; "both" answers a trade this page takes back, under Broke). The even spacing is a known theorem met again, not a discovery (see The count, below); once the spots are evenly spaced, the centre follows. Arms turning the same way at speeds 1, 4, 16 crack at three spots a third of a turn apart, at full strength, and the circle through them is centred on the starting point to within rounding. Found in one build without weights; confirmed in a second, weighted build by a seat that knew the result; the arithmetic redone a third time on a page.

**The count.** For whole-number speeds, the moments of full stretch fall on as many evenly spaced spots as the largest step that divides both differences between the speeds. One spot is a pointer. Two give a line. Three, a third of a turn apart, mark out the centre exactly. Where the arms turn the same way, full stretch is also the hardest crack; where they turn against each other it is not. Found in one build; confirmed in a second by a seat that knew the result; it also follows from plain algebra. It is also not new: that a sum of turning arms has n-fold symmetry when all its speeds leave the same remainder on division by n was shown by Frank A. Farris, "Wheels on Wheels on Wheels: Surprising Symmetry", Mathematics Magazine, 1996. We came across it only after building this; 1, 4 and 16 all leave remainder 1 on division by 3.

**A softer exact whip.** Speeds 1, 2, 4, each turning against the last, find the centre just as exactly, at about three quarters of full strength (0.745 in one build and 0.78 in the other; the difference is how much shorter each arm was made, not a disagreement). The three quarters belongs to this whip, not to turning against: see Odd steps, below.

**In between.** A whip a little off that one (about 1, 1.75, 3.78, turning against) reaches 0.9998 of full strength, at the one blend tried, and keeps the centre. It is a wait, not an average: in one build the first near-full crack came after about fourteen rounds. Found in one build; rebuilt in a second by a seat that knew the claim and doubted it.

**Odd steps, turning against.** Speeds 1, 3, 9 (and 1, 5, 25; 1, 7, 49; 1, 9, 81), each turning against the last, crack at full strength at step + 1 evenly spaced spots, and the circle through them is centred on the still point. Even steps come close and never reach it: 0.745, 0.967, 0.992, 0.997 for steps 2, 4, 6, 8, the two builds agreeing to the last place shown. Found in one build as play; built again by a second seat before it opened the first result. It too follows from the 1996 theorem with a line of algebra. See `20-other-speeds`.

**Averaging many slightly different whips.** Two builds, not the same throw. The figures in this paragraph were taken with every whip started with its arms along one line.
- Turning against: averaging always helped, and separate lots agree with each other more closely the larger they are (in one build at about the rate plain chance gives; in the other more slowly, see `12-many-whips`). Lots of 729 landed within 0.005% of each other in one build and 0.02% in the other. What was left was a small steady lean that more whips did not remove: within 0.01% of the centre in one build, 0.07% in the other.
- Turning the same way, in one build: averaging helped only sometimes. Two lots of 729 landed within 0.08% of each other, about 0.6% off the centre.

**The lean is the start.** With each arm started at its own random angle, the lean goes, in both builds and for both whips: two lots of 729 point different ways and sit within their own scatter (one build: same way 0.009% and 0.008% off, against 0.012% and 0.006%; the other: same way 0.29% and 0.24%, on opposite sides, against 0.006% and 0.001%). Started in line but run longer, the lean shrinks. The builds seemed to disagree on which whip scatters more. They had thrown different speeds, which an outside AI reader noticed; run side by side, the disagreement goes. Each seat wrote its rule first; the second did not read the first's figures closely before running. See `21-the-lean`.

**Twelve peaks, three shells.** With plain arms of 1, 1/2 and 1/4 at speeds 1, 4 and 16, each round has twelve speed peaks: the three full cracks at 1.75 from the centre, six lesser ones at 1.411 (strength 0.907) and three at 0.250 (strength 0.714). Turn the flat ring every way about its centre and the peaks sweep three balls, one inside another; four full cracks, well spread, fix the outer ball and its middle. Built twice. For the three full cracks, the second, separate build knew the page's figure. The nine lesser peaks were found in that second build first; the page's program counted them afterward, knowing the result. None of it is a finding. That the peaks come in threes, on shells about one centre, follows from the 1996 symmetry; that there are twelve belongs to these arm lengths (shorter second and third arms can give fifteen; `23-arm-lengths` has the exact switch and where it holds). Turning a ring about its centre to sweep a ball is plain geometry. See `22-whole-3d`, where four pages draw it, and `23-arm-lengths` for the fifteen.

## Run once

- **The limit of coming home.** If each arm is shorter than the last by more than the golden ratio, the tip can never return to the centre. One build; it also follows from plain geometry.
- Using one whip to find the centre and another to fire through it aims to within one part in a million, with exact speeds and no slip in either whip. A line drawn through a point passes through it; the figure is how closely the first whip's centre was found. One build; the arithmetic redone on a page.
- With weights of 32 to 1, the softer exact whip's hardest cracks fall on six spots, in three pairs.
- Among whole swing ratios from 2 to 72, only 2 and 32 put the two sides of a pair within a twentieth of a degree of a tidy fraction of a turn (zero, and a third). "Tidy" was fixed beforehand as twelfths of a turn. The seat that ran it already knew about 32, and its rule file says so. By our own count this is about a one-in-five thing.

## Broke, and was taken back

- **A musical fifth at the crack.** It showed on a coarse grid and vanished on a finer one.
- **"Whole-number ratios cannot find the centre."** They can. It is the count that matters; our first whole ratios all happened to have a count of one.
- **"Whips turning against each other crack at a third of full strength."** That was the speed at full stretch, not at the fastest moment. For speeds 1, 2, 4 the true figure is about three quarters. Other steps differ, and with an odd step (1, 3, 9 and so on) whips turning against each other reach full strength and find the centre exactly, with step + 1 cracks.
- **"Strength and aim trade against each other."** There is no general trade: 1, 4, 16 turning the same way has both, and so does 1, 3, 9 turning against. The trade was stated on this page in the first release, under what may be ours, and in the lab's strength-and-aim folder (`18-lab-strength-aim`), whose README now points here. What is left of it is a fact about two sets of speeds: the set the blind vote agreed on was strong and a little off, and the lone exact vote was softer.
- **"Averaged whips keep a small lean of their own."** They do not. It was made by how they were thrown: every whip began with its arms along one line, and a short run did not forget it. Two builds (`21-the-lean`).
- **"Twenty-seven whips as a 3 x 3 x 3 cube beat twenty-seven at random."** Over a wider comparison they come out level.
- **"A ratio a hair off a whole one aims better than the whole one."** Thrown, the plain whole ratios did as well or better.
- **The negative, flipped form written with minus signs.** The sizes match; the turns do not, so as written it fails. The form with the reciprocals holds.
- **A feedback test that could not fail.** As first written, every number passed it. It was amended before any testing.
- **The blind vote.** Four seats voted blind on the likeliest ratios. The set two seats agreed on cracked at full strength but missed the centre by 1 to 2%. The one vote that stood alone was exact, at three quarters strength. A caution on that: the lone vote had been worked out in one of the two whips that then scored it, so its being exact there proves little; the other whip confirming it is what counts.
- **"What is never seen in the pictures."** Four such statements were tested against a set of old pictures that cannot be released, by the seats' own readers, on pictures the seats chose; a reader here cannot check it. Two held as we read them. Two broke, one of them three times.

## Not known

- **Why this pair.** Everything about pairs across e holds for every pair. We went looking in the 35s because the picture began at 36. Three rules we tried land there, and they do not agree: 35.7516, 35.785 and 35.12 among them. Landing there is easy: any target from 53.7 to 54.9 does (`15-lab-pairing`). We do not know which, if any, is the one.
- **How the two halves meet.** The pairing gives e; we chose 4 (as e^4) and found 32 by searching. The whip gives 1, 4, 16 and a third of a turn. Nothing yet ties one to the other.
- **Three dimensions.** Four cracks at the corners of a pyramid would fix the centre of a sphere. A whip that makes those four cracks has not been built. The sphere view on the aim-and-fire page is a drawing of the idea. In `22-whole-3d` the fourth crack is taken from a second turned ring, not made by the whip itself.
- **Anything beyond the page.** All of this is arithmetic and drawing. Where a page sets a pendulum beside a water drop or a brain, that is a likeness and nothing was tested.

## Running it yourself

Pages (`.html`) open in any browser and compute everything as they load. Programs need Python 3 and numpy; run them from the repository's top folder.

| Folder | Command | Should print |
|---|---|---|
| 08-whip | `python 08-whip/whip.py out.csv` | `3960 throws` (whip-output.txt); out.csv matches throws.csv |
| 08-whip | `python 08-whip/whip-fine.py out.csv` | `10800 throws` (whip-fine-output.txt); out.csv matches throws-fine.csv |
| 09-bola-whip | `python 09-bola-whip/bola.py out.csv` | `6084 throws` (bola-output.txt); out.csv matches throws.csv, whose centre_of_mass_off column stays near 1e-16 (about a quarter of an hour) |
| 10-blind-vote | `python 10-blind-vote/throw-votes.py` | as throw-votes-output.txt: A miss 0.0000 at strength 0.745; the agreed set 0.999+ strength, miss 0.0138 and 0.0217 |
| 11-two-whips | `python 11-two-whips/two.py` | as output.txt: the blend sweep and the two-whip process |
| 11-two-whips | `python 11-two-whips/one-whip.py` | as one-whip-output.txt: 1:4:16 strength 0.99999999999, miss 3.9e-11 |
| 12-many-whips | `python 12-many-whips/throw27.py out.csv` | single throws median miss 0.024; batches of 27 median 0.007 |
| 12-many-whips | `python 12-many-whips/cube.py` | the 3 x 3 x 3 cube: 0.031 at 3%, 0.020 at 1% |
| 12-many-whips | `python 12-many-whips/w729.py` | two random batches of 729, 0.0056 and 0.0063 off, 0.0008 apart |
| 12-many-whips | `python 12-many-whips/w729-against.py` | turning against: 0.00009 and 0.00005 off, 0.00005 apart |
| 20-other-speeds | `node 20-other-speeds/play/shells.js` | sixteen lines matching `play/out.txt` (needs node) |
| 20-other-speeds | `python 20-other-speeds/second-build/odd.py` | as `second-build/out.txt` |
| 21-the-lean | `python 21-the-lean/build-one/lean.py` | as `build-one/out.txt` (a quarter of an hour or more) |
| 21-the-lean | `python 21-the-lean/build-one/same.py` | as `build-one/out-same.txt` (it reads `lean.py` beside it) |
| 21-the-lean | `python 21-the-lean/build-two/lean.py B same` | the `B same` line of `build-two/output.txt`; likewise A, B, C with `same` or `against` |
| 22-whole-3d | `python 22-whole-3d/lab-check/ball.py` | as `lab-check/out.txt`; the four `.html` pages open in any browser |
| 21-the-lean | `python 21-the-lean/speeds.py` | as `speeds-out.txt` (a few minutes) |
| 23-arm-lengths | `python 23-arm-lengths/switch.py` | as `switch-out.txt` (about a minute) |
| 23-arm-lengths | `node 23-arm-lengths/play/lengths.js` | as `play/out.txt` (needs node) |
| 23-arm-lengths | `python 23-arm-lengths/second-build/peaks.py` | as `second-build/out.txt` (about a minute) |

The lab's folders (15 to 19) carry their own run lines. Every program above was rerun, as written, from the top folder of this copy and printed its saved output; where only line endings differed, the figures were compared.
