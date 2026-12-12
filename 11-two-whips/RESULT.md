# 11-two-whips result (written after the run; RULE unchanged; numbers in output.txt)

1. **Between: prediction 1 broke.** Just off the exact whip, the blend gets both. At s = 0.075 (speeds 1, -1.75, 3.78): strongest crack 0.9998, miss 0.0000. Most of the blend from s = 0.025 to 0.675 cracks at full strength and misses by under 0.2%. A few blends miss badly (s = 0.30, 0.60, 0.725: 8%, 29%, 48%), where the three strongest cracks bunch. Caveat: these blends reach full strength only over a long run (400 time units); the exact whip itself never does.
2. **Two whips: prediction 2 held.** Whip A finds the centre (off by 1e-6); whip G cracks at 0.9998; the shot from G's crack through A's centre passes the true centre within 9e-7 of reach. Strength 0.9998 and aim within 9e-7 together.

So the trade-off, as then stated, has two ways out (note added later: there was no general trade to get out of; see the front page, under Broke): a whip a step off the exact one (s about 0.075) does both by itself if given time; the starting two-whip process does both at once.

## Checked after the lab's throw (same day)
Same way round at speeds 1 : 4 : 16, in this weighted bola whip (32:1): crack strength 1.0 (0.99999999999), miss 4e-11 (one-whip.py, one-whip-output.txt). One whip has both: full strength and exact aim. Neither the blend nor the second whip is needed. Credit: the lab's 11-two-whips found it; this confirms it with the weights.
