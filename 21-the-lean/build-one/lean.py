import numpy as np, math
E=math.e; Q=(1+5**.5)/2; L=np.array([1,1/Q,1/Q/Q]); R=L.sum()
W0=np.array([1,-4/3,4/3*E/2])
def centre(w,Tmax=50,ph=None):
    T=np.linspace(0,Tmax,int(1200*Tmax)+1)
    Ex=np.exp(1j*(np.outer(T,w)+(0 if ph is None else ph))); z=Ex@L; v=np.abs((Ex*(1j*w))@L)
    pk=np.where((v[1:-1]>v[:-2])&(v[1:-1]>=v[2:]))[0]+1; order=pk[np.argsort(-v[pk])]; pick=[]
    for i in order:
        if all(abs(((np.angle(z[i])-np.angle(z[j])+np.pi)%(2*np.pi))-np.pi)>np.radians(30) for j in pick): pick.append(i)
        if len(pick)==3: break
    a,b,c=z[pick]; d=2*(a.real*(b.imag-c.imag)+b.real*(c.imag-a.imag)+c.real*(a.imag-b.imag))
    return complex((abs(a)**2*(b.imag-c.imag)+abs(b)**2*(c.imag-a.imag)+abs(c)**2*(a.imag-b.imag))/d,(abs(a)**2*(c.real-b.real)+abs(b)**2*(a.real-c.real)+abs(c)**2*(b.real-a.real))/d)/R
N=2000
def crowd(w0,slip,Tmax=50,mode="start",seed=63):
    rng=np.random.default_rng(seed); out=[]
    for _ in range(N):
        w=w0*(1+rng.uniform(-slip,slip,3))
        if mode=="start": c=centre(w,Tmax)
        elif mode=="turned":
            a=rng.uniform(0,2*np.pi); c=centre(w,Tmax,np.array([a,a,a]))*np.exp(-1j*a)
        elif mode=="loose": c=centre(w,Tmax,rng.uniform(0,2*np.pi,3))
        out.append(c)
    out=np.array(out); m=out.mean(); se=np.sqrt((np.abs(out-m)**2).mean()/N)
    return m,se,np.median(np.abs(out))
def show(name,r):
    m,se,med=r; print("%-44s lean %.5f at %6.1f deg  (wander %.5f; single whip misses %.5f)"%(name,abs(m),np.degrees(np.angle(m)),se,med))
c0=centre(W0); print("un-nudged whip: centre miss %.5f at %.1f deg"%(abs(c0),np.degrees(np.angle(c0))))
print("-- guess 2: size of slips")
for s in (.01,.02,.03,.06): show("slip %d%%"%round(s*100),crowd(W0,s))
print("-- guess 3: length of run")
for T in (50,100,200,400): show("run %d"%T,crowd(W0,.03,T))
print("-- guess 4: the start")
show("all start along one line (as before)",crowd(W0,.03))
show("each whip turned a random way, turned back",crowd(W0,.03,mode="turned"))
show("each arm starts at its own angle",crowd(W0,.03,mode="loose"))
print("-- yardstick: exact whip 1,-2,4")
E1=np.array([1.,-2,4]); c1=centre(E1); print("un-nudged: miss %.6f"%abs(c1))
for s in (.01,.03): show("exact whip, slip %d%%"%round(s*100),crowd(E1,s))
show("exact whip, slip 3%, arms at own angles",crowd(E1,.03,mode="loose"))
