import numpy as np, math, itertools
E=math.e; rng=np.random.default_rng(58)
def mk(q,dur):
    L=np.array([1,1/q,1/q/q]); T=np.linspace(0,dur,int(dur*2000)+1); R=L.sum()
    def centre(w):
        Ex=np.exp(1j*np.outer(T,w)); z=Ex@L; v=np.abs((Ex*(1j*w))@L)
        pk=np.where((v[1:-1]>v[:-2])&(v[1:-1]>=v[2:]))[0]+1; order=pk[np.argsort(-v[pk])]; pick=[]
        for i in order:
            if all(abs(((np.angle(z[i])-np.angle(z[j])+np.pi)%(2*np.pi))-np.pi)>np.radians(30) for j in pick): pick.append(i)
            if len(pick)==3: break
        a,b,c=z[pick]; d=2*(a.real*(b.imag-c.imag)+b.real*(c.imag-a.imag)+c.real*(a.imag-b.imag))
        return complex((abs(a)**2*(b.imag-c.imag)+abs(b)**2*(c.imag-a.imag)+abs(c)**2*(a.imag-b.imag))/d,(abs(a)**2*(c.real-b.real)+abs(b)**2*(a.real-c.real)+abs(c)**2*(b.real-a.real))/d)/R
    return centre
for way,q,dur in itertools.product(("same","against"),(2.0,1.618034),(150,50)):
    w0=np.array([1,(E/2 if False else 4/3)*(1 if way=="same" else -1),4/3*E/2]); centre=mk(q,dur)
    out=[]
    for d in (0.03,0.01):
        cs=np.array([centre(w0*np.array(f)) for f in itertools.product((1-d,1,1+d),repeat=3)]); out.append((abs(cs.mean()),np.median(np.abs(cs))))
    rb=[abs(np.mean([centre(w0*(1+rng.uniform(-.03,.03,3))) for _ in range(27)])) for _ in range(10)]
    print("%-7s shrink %.3f run %3d | single (middle of cube) %.4f | cube 3%%: %.4f | cube 1%%: %.4f (singles %.4f) | random 27s at 3%%: middle %.4f worst %.4f"%(way,q,dur,out[0][1],out[0][0],out[1][0],out[1][1],np.median(rb),max(rb)))
