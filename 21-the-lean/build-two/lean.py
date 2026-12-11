import numpy as np, math, sys
# Same whip and centre-finder as 12-many-whips/throw27.py, with a start angle per arm and a run length.
S = np.array([1, .5, .25]); far = S * 32 / 33; R = far.sum(); e = math.e
G = np.array([1, 4 / 3, 4 / 3 * e / 2])
DT = 150 / 300000

def centre(w, push, phi, tmax):
    T = np.arange(0, tmax + DT / 2, DT)
    E = np.exp(1j * (np.outer(T * push, w) + phi)); v = np.abs((E * (1j * w)) @ far); z = E @ far
    pk = np.where((v[1:-1] > v[:-2]) & (v[1:-1] >= v[2:]))[0] + 1; order = pk[np.argsort(-v[pk])]; pick = []
    for i in order:
        if all(abs(((np.angle(z[i]) - np.angle(z[j]) + np.pi) % (2 * np.pi)) - np.pi) > np.radians(30) for j in pick): pick.append(i)
        if len(pick) == 3: break
    a, b, c = z[pick]; d = 2 * (a.real * (b.imag - c.imag) + b.real * (c.imag - a.imag) + c.real * (a.imag - b.imag))
    ux = (abs(a)**2 * (b.imag - c.imag) + abs(b)**2 * (c.imag - a.imag) + abs(c)**2 * (a.imag - b.imag)) / d
    uy = (abs(a)**2 * (c.real - b.real) + abs(b)**2 * (a.real - c.real) + abs(c)**2 * (b.real - a.real)) / d
    return complex(ux, uy) / R

def lot(seed, W, randstart, tmax):
    r = np.random.default_rng(seed); cs = []
    for _ in range(729):
        w = W * (1 + r.uniform(-.03, .03, 3)); push = 1 + r.uniform(-.03, .03)
        phi = r.uniform(0, 2 * np.pi, 3) if randstart else np.zeros(3)
        cs.append(centre(w, push, phi, tmax))
    return np.mean(cs)

case = sys.argv[1]; way = sys.argv[2]
W = G if way == 'same' else G * np.array([1, -1, 1])
rs, tmax = {'A': (False, 150), 'B': (True, 150), 'C': (False, 600)}[case]
m = [lot(s, W, rs, tmax) for s in (1, 2)]
print(f'{case} {way:7s}: lot1 ({m[0].real:+.5f},{m[0].imag:+.5f}) off {abs(m[0]):.5f} | lot2 ({m[1].real:+.5f},{m[1].imag:+.5f}) off {abs(m[1]):.5f} | gap {abs(m[0]-m[1]):.5f}', flush=True)
