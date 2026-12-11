import numpy as np, math, itertools
def run(w,q,dur):
    w=np.array(w,float); L=np.array([1,1/q,1/q/q]); T=np.linspace(0,dur,int(dur*4000)+1)
    Ex=np.exp(1j*np.outer(T,w)); z=Ex@L; v=np.abs((Ex*(1j*w))@L); vmax=(np.abs(w)*L).sum(); R=L.sum()
    pk=np.where((v[1:-1]>v[:-2])&(v[1:-1]>=v[2:]))[0]+1
    if len(pk)<3: return None
    order=pk[np.argsort(-v[pk])]; strong=pk[v[pk]>=0.99*vmax]
    pick=[]
    for i in order:
        if all(abs(((np.angle(z[i])-np.angle(z[j])+np.pi)%(2*np.pi))-np.pi)>np.radians(30) for j in pick): pick.append(i)
        if len(pick)==3: break
    if len(pick)<3: miss=float("nan"); worst=float("nan")
    else:
        a,b,c=z[pick]; d=2*(a.real*(b.imag-c.imag)+b.real*(c.imag-a.imag)+c.real*(a.imag-b.imag))
        ux=(abs(a)**2*(b.imag-c.imag)+abs(b)**2*(c.imag-a.imag)+abs(c)**2*(a.imag-b.imag))/d
        uy=(abs(a)**2*(c.real-b.real)+abs(b)**2*(a.real-c.real)+abs(c)**2*(b.real-a.real))/d
        miss=math.hypot(ux,uy)/R; worst=v[pick].min()/vmax
    return v[order[0]]/vmax, (T[strong[0]] if len(strong) else None), len(strong), miss, worst
def show(name,w,q):
    for dur in (10,50,400,2000):
        r=run(w,q,dur)
        print("%-28s q=%.3f run %4d | strongest %.4f | first 0.99 crack at %s | count of 0.99 cracks %4d | miss %.4f (weakest of the three used: %.3f)"%(name,q,dur,r[0],"never" if r[1] is None else "%.1f"%r[1],r[2],r[3],r[4]))
for q in (1.618034,2.0):
    show("exact 1,-2,4",(1,-2,4),q); show("off 1,-1.75,3.78",(1,-1.75,3.78),q)
print("neighbours, run 400, q=2")
for d2,d3 in itertools.product((-0.01,0,0.01),repeat=2):
    r=run((1,-1.75+d2,3.78+d3),2.0,400); print("  1, %.2f, %.2f | strongest %.4f | first 0.99 at %s | count %3d | miss %.4f"%(-1.75+d2,3.78+d3,r[0],"never" if r[1] is None else "%.1f"%r[1],r[2],r[3]))
