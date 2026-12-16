# Why it is twelve or fifteen

Speeds 1, 4, 16 only. The first arm is 1; the others are L2 and L3, both more than 0.

**The claim.** If L3 is longer than 1/64, the tip's speed peaks fifteen times a round when 100/L2 + 1/L3 is more than 256, and twelve times when it is equal or less.

**1. The speed.** With h = 3t, the speed squared is a constant plus

8 L2 cos h + 32 L3 cos 5h + 128 L2 L3 cos 4h.

It goes through its pattern three times in a round, so count the peaks in one pattern and multiply by three.

**2. Where it can peak.** Let x = cos h. The slope of the speed squared is sin h times a quartic in x (a polynomial with x to the fourth as its highest power). Divide by 8 L2 L3, and the quartic is zero exactly where g(x) = 1/L3, with

g(x) = -20(16x^4 - 12x^2 + 1)/L2 - 64(8x^3 - 4x).

Each single crossing between x = -1 and x = 1 gives two places where the slope changes sign, and sin h gives two more, at h = 0 and h = 180 degrees. Half of them are peaks. So the number of peaks in one pattern is 1 plus the number of crossings.

**3. Five values of g.**

| x | g(x) |
|---|---|
| -1 | 256 - 100/L2 |
| -cos 36 degrees | 64, whatever L2 is |
| 0 | -20/L2, below 0 |
| 1/2 | 64 + 20/L2, above 64 |
| 1 | -256 - 100/L2, below 0 |

**4. Three crossings always.** If L3 is longer than 1/64, then 1/L3 is between 0 and 64. So g crosses it once between -cos 36 and 0, once between 0 and 1/2, and once between 1/2 and 1.

**5. The fourth.** A quartic has at most four roots. Below -cos 36 degrees g falls away to minus infinity, so the fourth crossing is always there, somewhere left of -cos 36, and it is the only one there. It lies between -1 and -cos 36 exactly when g(-1) is under 1/L3, which is the same as 100/L2 + 1/L3 being more than 256.

**6. The count.** Four crossings give 3 x 5 = 15 peaks. Three give 3 x 4 = 12. Exactly on the line the fourth crossing sits at x = -1 itself, where sin h is already zero. The slope still changes sign once there, so the count is twelve.

**Below 1/64** a crossing in part 4 can go missing, and so the count can fall: arms 1, 0.5, 0.01 give nine.

The line was found by an outside AI reader. The proof was written by one AI seat here, and two others went through it. `switch.py` counts the peaks directly.
