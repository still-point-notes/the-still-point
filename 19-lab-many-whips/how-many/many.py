import numpy as np, math, itertools
E=math.e; Q=(1+5**.5)/2; L=np.array([1,1/Q,1/Q/Q]); R=L.sum(); T=np.linspace(0,50,60001); w0=np.array([1,-4/3,4/3*E/2])
def centre(w):
    Ex=np.exp(1j*np.outer(T,w)); z=Ex@L; v=np.abs((Ex*(1j*w))@L)
    pk=np.where((v[1:-1]>v[:-2])&(v[1:-1]>=v[2:]))[0]+1; order=pk[np.argsort(-v[pk])]; pick=[]
    for i in order:
        if all(abs(((np.angle(z[i])-np.angle(z[j])+np.pi)%(2*np.pi))-np.pi)>np.radians(30) for j in pick): pick.append(i)
        if len(pick)==3: break
    a,b,c=z[pick]; d=2*(a.real*(b.imag-c.imag)+b.real*(c.imag-a.imag)+c.real*(a.imag-b.imag))
    return complex((abs(a)**2*(b.imag-c.imag)+abs(b)**2*(c.imag-a.imag)+abs(c)**2*(a.imag-b.imag))/d,(abs(a)**2*(c.real-b.real)+abs(b)**2*(a.real-c.real)+abs(c)**2*(b.real-a.real))/d)/R
rng=np.random.default_rng(729)
pools=[np.array([centre(w0*(1+rng.uniform(-.03,.03,3))) for _ in range(2187)]) for _ in range(6)]
print("single whips: middle miss %.5f, worst %.5f"%(np.median(np.abs(np.concatenate(pools))),np.abs(np.concatenate(pools)).max()))
for N in (27,81,243,729,2187):
    av=np.array([p[:N].mean() for p in pools]); gap=max(abs(a-b) for a in av for b in av)
    print("%4d at a time: averaged miss middle %.5f worst %.5f | widest gap between six lots %.5f | repeatable: %s"%(N,np.median(np.abs(av)),np.abs(av).max(),gap,"yes" if gap<0.0002 else "no"))
allm=np.concatenate(pools).mean(); print("all 13122 together: at (%.5f, %.5f), miss %.5f"%(allm.real,allm.imag,abs(allm)))
for n in (3,9):
    lv=np.linspace(-.03,.03,n); cs=np.array([centre(w0*(1+np.array(f))) for f in itertools.product(lv,repeat=3)])
    print("grid %d x %d x %d (%d whips): averaged centre at (%.5f, %.5f), miss %.5f"%(n,n,n,n**3,cs.mean().real,cs.mean().imag,abs(cs.mean())))
