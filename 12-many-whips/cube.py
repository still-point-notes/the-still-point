import numpy as np, itertools
src=open(__file__.replace('cube.py','throw27.py')).read().split('rows=[];cs=[]')[0]
exec(src)
for d in [0.03,0.01]:
    cs=[centre(G*np.array(f),1.0) for f in itertools.product([1-d,1,1+d],repeat=3)]
    print(f'cube of 27 at {d:.0%}: averaged miss {abs(np.mean(cs)):.4f}; single median {np.median(np.abs(cs)):.4f}')
