import numpy as np, math
T=np.linspace(0,400,4000001); S=np.array([1,.5,.25]); e=math.e
sets={'B: e/2 then 4:3 (32:1)':((1,e/2,e/2*4/3),32),'C: 4:3 then e/2 (32:1)':((1,4/3,4/3*e/2),32),
      'A: 1, -2, 4 (golden)':((1,-2,4),1.618),'A speeds at 32:1':((1,-2,4),32),'D: 1.5043, 1.1184 (32:1)':((1,1.5043,1.5043*1.1184),32)}
def circ(a,b,c):
    d=2*(a.real*(b.imag-c.imag)+b.real*(c.imag-a.imag)+c.real*(a.imag-b.imag))
    ux=(abs(a)**2*(b.imag-c.imag)+abs(b)**2*(c.imag-a.imag)+abs(c)**2*(a.imag-b.imag))/d
    uy=(abs(a)**2*(c.real-b.real)+abs(b)**2*(a.real-c.real)+abs(c)**2*(b.real-a.real))/d
    return math.hypot(ux,uy)
for k,(w,mu) in sets.items():
    w=np.array(w,float); far=S*mu/(1+mu); R=far.sum()
    E=np.exp(1j*np.outer(T,w)); v=np.abs((E*(1j*w))@far); z=E@far; vmax=(np.abs(w)*far).sum()
    pk=np.where((v[1:-1]>v[:-2])&(v[1:-1]>=v[2:]))[0]+1
    top=pk[v[pk]>0.999*vmax]; spots=sorted(set(np.round(np.degrees(np.angle(z[top]))%360).astype(int)%360))
    order=pk[np.argsort(-v[pk])]; pick=[]
    for i in order:
        if all(abs(((np.angle(z[i])-np.angle(z[j])+np.pi)%(2*np.pi))-np.pi)>np.radians(30) for j in pick): pick.append(i)
        if len(pick)==3: break
    miss=circ(*z[pick])/R if len(pick)==3 else float('nan')
    print(f'{k}: strongest crack {v[order[0]]/vmax:.4f} of full; exact-crack spots {spots}; three spread cracks triangulate to {miss:.4f} of reach; their strength {v[pick].min()/vmax:.3f}')
