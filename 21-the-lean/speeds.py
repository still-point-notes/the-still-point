# Which difference made the two builds disagree? One crack-finder, every arm at its
# own random start, 150 whips a line; only the speeds and the arms change.
# Python 3 and numpy. A few minutes.
import numpy as np, math
g = (1 + 5 ** .5) / 2
ARMS = {"1, 1/2, 1/4": np.array([1, .5, .25]), "the same, weighted 32 to 1": np.array([1, .5, .25]) * 32 / 33,
        "golden": np.array([1, 1 / g, 1 / g / g])}
SPEEDS = {"1, 4, 16": [1, 4, 16], "1, -2, 4": [1, -2, 4],
          "1, 4/3, 2e/3": [1, 4 / 3, 2 * math.e / 3], "1, -4/3, 2e/3": [1, -4 / 3, 2 * math.e / 3]}
def miss(w, arms, start, T=150, n=300001):
    t = np.linspace(0, T, n); e = np.exp(1j * (np.outer(t, w) + start))
    z = e @ arms; v = np.abs((e * w) @ arms)
    pk = np.where((v[1:-1] > v[:-2]) & (v[1:-1] >= v[2:]))[0] + 1; pick = []
    for i in pk[np.argsort(-v[pk])]:
        if all(abs(np.angle(z[i] / z[j])) > math.pi / 6 for j in pick): pick.append(i)
        if len(pick) == 3: break
    a, b, c = z[pick]
    m = np.array([[(b - a).real, (b - a).imag], [(c - a).real, (c - a).imag]])
    x = np.linalg.solve(m, [(abs(b) ** 2 - abs(a) ** 2) / 2, (abs(c) ** 2 - abs(a) ** 2) / 2])
    return math.hypot(*x) / arms.sum()
for s, w in SPEEDS.items():
    for a, arms in ARMS.items():
        rng = np.random.default_rng(21)
        m = [miss(np.array(w) * (1 + rng.uniform(-.03, .03, 3)), arms, rng.uniform(0, 2 * math.pi, 3)) for _ in range(150)]
        print("%-14s arms %-27s typical miss %.5f of reach" % (s, a, np.median(m)), flush=True)
