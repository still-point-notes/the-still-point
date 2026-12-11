# The whole, rolled up into three dimensions

Four pages that take the pendulum and the whip of the earlier folders off the flat page. Open any of them in a browser; each works everything out as it loads. Drag to turn the picture.

## The pages

**`whole.html`** A plain page in five steps.
1. The swing: one pendulum, its pivot still.
2. The bubble: let the direction of the swing turn, and the arc sweeps a dish; the opposite swing sweeps the dish above; the two close into one ball round the still point.
3. Bubbles on bubbles: a second and third arm (lengths 1, 1/2, 1/4) each sweep a smaller ball carried on the one before.
4. Three cracks: at speeds 1, 4 and 16 the tip cracks three times a round at full strength, and the circle through the cracks is centred on the still point.
5. The whole: the flat ring turned every way about its centre. The full cracks paint one ball of radius 1.75; the lesser cracks paint two smaller balls inside it; four full cracks, well spread, fix the ball and its middle.

**`whole-painted.html`** A second seat's own drawing of step 5, made before the lesser cracks were counted, so it shows one ball where the page above shows three. The idea of letting the cracks paint the ball came from this page.

**`trip.html`** The same whip drawn to be looked at: dark, glowing, the tip's trail coloured by its speed, each crack leaving a spark, the sparks piling up into the three balls. Buttons change the speeds and the number of arms. No flashing.

**`trip-shells.html`** One whip ring turning every way on black; all twelve speed peaks a round leave glowing trails that paint the three shells, each in its own colour, with a key giving the count and radius of each (3 at 1.750, 6 at 1.411, 3 at 0.250). Buttons: hold, paint it all, start again, show or hide the whip. No flashing.

**`lab-check/`** The lab's own build of step 5, with its rule written before it was run (`RULE.md`, `ball.py`, `out.txt`, `RESULT.md`). It does not reuse the page's program.

## What holds

- Each round has three full cracks, all at exactly 1.75 from the centre, and nine lesser peaks: six at 1.411 (strength 0.907) and three at 0.250 (strength 0.714). The page and the lab's build give the same figures.
- In the lab's build, 6,000 cracks over 2,000 random turns all lie on the ball of radius 1.75, and 20,000 balls fitted through four cracks are all centred on the still point to within 0.0003; the worst came from picks lying nearly on one ring.

## What to keep in mind

- **None of the curve is new.** That speeds of 1, 4 and 16 give a three-fold pattern follows from a published theorem: turning arms have n-fold symmetry when all their speeds leave the same remainder on division by n (Frank A. Farris, "Wheels on Wheels on Wheels: Surprising Symmetry", Mathematics Magazine, 1996). The lesser peaks and their shells follow from the same symmetry.
- **Step 5 is plain geometry.** Turn a ring about its own centre and its points sweep a ball. Nothing was discovered by doing it.
- **Four cracks must be well spread.** Read to three decimal places, about one pick in twenty misses the middle by 0.03 or more when the four come from four different rings, and by 0.02 or more when three come from one ring and one from another; bunched cracks fix a ball poorly.
- **The reach of 1.75 is for plain arms.** The earlier plate that weights its arms 32 to 1 gives a different figure, and the two are not to be compared.
- **Not built:** a single whip that cracks, by itself, at the four corners of a pyramid. Here the fourth crack is taken from a second turned ring.
- **"Bubbles"** is a reading of one line from the person who asked; the nested balls of step 3 and the three shells of step 5 are two ways of drawing it.
- Whether a drop of water, or anything else in the world, is shaped this way is not something these pages test.
