import numpy as np, itertools
exec(open(__file__.replace('w729.py','throw27.py')).read().split('rows=[];cs=[]')[0])
lv=np.linspace(-.03,.03,9)
grid=[centre(G*(1+np.array(f)),1.0) for f in itertools.product(lv,repeat=3)]
print(f'9x9x9 grid: averaged centre {np.mean(grid):.4f}, miss {abs(np.mean(grid)):.4f}')
res=[]
for seed in (1,2):
    r=np.random.default_rng(seed); cs=[centre(G*(1+r.uniform(-.03,.03,3)),1+r.uniform(-.03,.03)) for _ in range(729)]
    m=np.mean(cs); res.append(m); print(f'random 729, seed {seed}: averaged centre {m:.4f}, miss {abs(m):.4f}; median-centre miss {abs(np.median(np.real(cs))+1j*np.median(np.imag(cs))):.4f}')
print(f'gap between the two random batches: {abs(res[0]-res[1]):.4f}')
