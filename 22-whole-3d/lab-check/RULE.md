# A separate check of step 5 in whole.html: the rule, written before running

A second build, made apart from the page; the page's program is not reused. Reworded for release, so any earlier fingerprint of this file no longer matches.

What is run (ball.py):
1. Whip of three arms 1, 1/2, 1/4, speeds 1, 4, 16 turning the same way, from 0. One round in 200,000 steps. Find cracks two ways: peaks of tip speed, and peaks of distance from 0. Record count, distance from 0, and whether the two ways give the same moments.
2. Turn the flat ring 2,000 random ways about 0 (random rotations). Every crack's distance from 0 is recorded.
3. 10,000 times: pick four cracks from different turned rings at random, fit the one ball through them, record how far its middle is from 0 and its radius.
4. The same with three cracks from one ring and one from another.
5. Four cracks from one ring's plane cannot be picked (a ring has three), so instead: four points on one circle of the ball, to show no single ball is fixed.

The page's claim holds if: every crack sits at 1.75 from 0 (to rounding), and every fitted ball in 3 and 4 has its middle at 0 and radius 1.75 (to rounding). It fails if any does not.
Also noted, not a pass/fail: how badly the fit behaves when the four cracks are nearly on one ring.
