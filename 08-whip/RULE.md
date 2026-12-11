# 08-whip The whip (written before it runs)

The idea: start from 0, the centre of everything; the motion is the crack of a whip whose weights swing at (at least) three orders of size.

**The whip (designer's method).** A chain of three links in one plane (the z-plane), hinged at the centre 0, no gravity: three arcs. A bola sits at each joint. The bolas come in two magnitudes, heavy and light, so each step out is lighter by one ratio k (masses 1, 1/k, 1/k^2), and each link is shorter by a ratio q (lengths 1, 1/q, 1/q^2, rescaled to total 1). One push: the first link starts turning, the outer two start bent back (a loop) and at rest. Then nothing else is added: energy is kept, so the whip runs on the one push.

**Thrown a bunch:** k from 1 to 72 and q from 1 to 3 on a grid, and bends from 30 to 150 degrees, a few thousand throws, each to the moment the tip is fastest (the crack).

**Measured, every throw kept (throws.csv):** the crack (fastest tip speed over the push's own tip speed), where the tip is when it cracks (distance from 0 over full length: 1 = the edge, 0 = the centre), and the three links' turning rates at the crack, as ratios.

**Said beforehand by the designer:**
1. The crack grows with k almost without limit (a lighter tip goes faster on the same energy); no k is special by the physics alone.
2. The tip cracks near the edge (distance above 0.8), not the centre: targets belong on the edge.
3. The three turning rates at the crack do not fall on 2:1, 3:2 or 4:3 more often than on their neighbours.
Drop 2 if most cracks fall inside 0.5. Drop 3 if those ratios come up clearly more than neighbours.

Not a test of truth: a whip of three arcs, run honestly, to see what the shape does.
