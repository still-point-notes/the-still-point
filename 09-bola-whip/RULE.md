# 09-bola-whip The fractal bola whip (written before it runs)

The idea: the whip is a fractal bola whip, weighted in balance about its axis, and its final cracks triangulate the centre.

**The whip (designer's reading).** Start at 0, the centre. Order 1: a bola, two balls of two magnitudes (heavy : light = μ) on one string through 0, weighted across the axis: the heavy ball sits near, the light one far, so they balance exactly on 0 (heavy x near = light x far). Order 2: each of those balls is itself a smaller bola of the same two magnitudes, balanced on that ball. Order 3: again. Three orders, 8 end balls (the cube's 8 corners). Each order spins at its own rate w1, w2, w3: three arcs, three waves. Because every bola balances on its own pivot, the push on a pivot never twists it, so each order keeps its own spin (exact, not assumed for convenience).

**The crack:** the lightest end ball (light at every order) is fastest when the three orders line up. Take three successive cracks and find the centre of the circle through them: the triangulation.

**Thrown a bunch:** w2/w1 and w3/w2 each over 40 values from 1.05 to 3 (including 4:3, 3:2, 2:1, 5:2, 3:1, and the non-whole e/2, sqrt 2, golden ratio), μ over 2, 4, 32, 72; 6400 throws.

**Said beforehand by the designer:**
1. The mass-weighted centre of the 8 end balls stays at 0 for every throw, at every moment (proper weighting across the axis = the centre never moves).
2. Triangulating from three cracks lands on 0 exactly when both speed ratios are whole-number ratios (chords) that bring all three into line, and misses by a wobble when either ratio is not.
3. μ changes the size of the whip, not whether the triangulation finds the centre.
Drop 2 if non-whole ratios triangulate as well as chords.
