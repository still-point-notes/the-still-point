import numpy as np, math, itertools
Q=(1+5**.5)/2; L=np.array([1,1/Q,1/Q/Q]); R=L.sum(); T=np.linspace(0,50,200001); E=math.e
def centre(w):
    w=np.array(w,float); Ex=np.exp(1j*np.outer(T,w)); z=Ex@L; v=np.abs((Ex*(1j*w))@L)
    pk=np.where((v[1:-1]>v[:-2])&(v[1:-1]>=v[2:]))[0]+1; order=pk[np.argsort(-v[pk])]; pick=[]
    for i in order:
        if all(abs(((np.angle(z[i])-np.angle(z[j])+np.pi)%(2*np.pi))-np.pi)>np.radians(30) for j in pick): pick.append(i)
        if len(pick)==3: break
    if len(pick)<3: return None
    a,b,c=z[pick]; d=2*(a.real*(b.imag-c.imag)+b.real*(c.imag-a.imag)+c.real*(a.imag-b.imag))
    if abs(d)<1e-9: return None
    return complex((abs(a)**2*(b.imag-c.imag)+abs(b)**2*(c.imag-a.imag)+abs(c)**2*(a.imag-b.imag))/d,(abs(a)**2*(c.real-b.real)+abs(b)**2*(a.real-c.real)+abs(c)**2*(b.real-a.real))/d)/R
rng=np.random.default_rng(27)
for name,w0 in (("exact 1,-2,4",(1,-2,4)),("a little off 1,-1.75,3.78",(1,-1.75,3.78)),("group's set, against",(1,-E/2,E/2*4/3))):
    w0=np.array(w0,float); print("==",name,"| middle whip's own miss %.4f"%abs(centre(w0)))
    for d in (0.01,0.03):
        cube={k:centre(w0*(1+d*np.array(k))) for k in itertools.product((-1,0,1),repeat=3)}
        ok={k:c for k,c in cube.items() if c is not None and abs(c)<5}
        ms=np.array([abs(c) for c in ok.values()]); avg=np.mean(list(ok.values()))
        cor=np.mean([c for k,c in ok.items() if all(x!=0 for x in k)]); fac=np.mean([c for k,c in ok.items() if sum(x!=0 for x in k)==1])
        rb=[]
        for _ in range(10):
            cs=[centre(w0*(1+d*rng.uniform(-1,1,3))) for _ in range(27)]; cs=[c for c in cs if c is not None and abs(c)<5]; rb.append(np.mean(cs))
        print("  nudge %d%%: usable %d of 27 | single misses: middle %.4f worst %.4f | AVERAGE OF 27 at (%.4f, %.4f), miss %.4f | 8 corners %.4f | 6 faces %.4f | random 27s: misses middle %.4f, worst %.4f"%(d*100,len(ok),np.median(ms),ms.max(),avg.real,avg.imag,abs(avg),abs(cor),abs(fac),np.median(np.abs(rb)),np.max(np.abs(rb))))
