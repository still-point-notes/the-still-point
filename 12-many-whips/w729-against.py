import numpy as np
exec(open(__file__.replace('w729-against.py','throw27.py')).read().split('rows=[];cs=[]')[0])
GA=G*np.array([1,-1,1])
res=[]
for seed in (1,2):
    r=np.random.default_rng(seed); cs=[centre(GA*(1+r.uniform(-.03,.03,3)),1+r.uniform(-.03,.03)) for _ in range(729)]
    m=np.mean(cs); res.append(m); print(f'against, random 729, seed {seed}: averaged centre {m:.5f}, miss {abs(m):.5f}; single median {np.median(np.abs(cs)):.5f}')
print(f'against: gap between the two batches {abs(res[0]-res[1]):.5f}')
