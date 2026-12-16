# Twelve peaks or fifteen? Speeds 1, 4, 16, arms L1 = 1, L2, L3.
# With h = 3t, the tip's speed squared is a constant plus
#   8 L2 cos h + 32 L3 cos 5h + 128 L2 L3 cos 4h.
# At h = pi its second derivative is 8 L2 + 800 L3 - 2048 L2 L3. The innermost
# peaks split in two where that turns positive: 100/L2 + 1/L3 > 256.
# So: fifteen peaks when it is more than 256, twelve when it is equal or less.
# Proved for any middle arm, whenever the third arm is longer than 1/64 of the
# first (PROOF.md); below that it can fail: arms 1, 0.5, 0.01 give nine.
# For speeds 1, 4, 16 only. This counts the peaks directly. Python 3 and numpy.
import numpy as np
h = np.linspace(0, 2 * np.pi, 400000, endpoint=False) + 1e-6
def count(b, c):
    v = 8 * b * np.cos(h) + 32 * c * np.cos(5 * h) + 128 * b * c * np.cos(4 * h)
    return 3 * int(((v > np.roll(v, 1)) & (v >= np.roll(v, -1))).sum())
says = lambda b, c: 15 if 100 / b + 1 / c > 256 else 12
miss = sum(count(r, c) != says(r, c) for r in np.arange(.2, .951, .01) for c in (r * r, .25, r / 2))
print("three families, 228 sets of arms:", miss, "misses")
rng = np.random.default_rng(221)
pairs = rng.uniform(.03, 1.5, (1500, 2))
print("random arms, 1500 sets:", sum(count(b, c) != says(b, c) for b, c in pairs), "misses")
print("switch: third arm r*r at r = %.6f; third arm 0.25 at %.6f; third arm half the middle at %.6f"
      % ((100 + 11024 ** .5) / 512, 100 / 252, 102 / 256))
for b, c in ((.5, .01), (.5, .001), (2, .005)):
    print("third arm under 1/64, arms 1, %g, %g: counted %d, the line says %d" % (b, c, count(b, c), says(b, c)))
