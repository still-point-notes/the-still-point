import numpy as np, csv, sys, itertools, math
spec={'4:3':4/3,'3:2':1.5,'2:1':2.0,'5:2':2.5,'3:1':3.0,'e/2':math.e/2,'sqrt2':math.sqrt(2),'golden':(1+5**.5)/2}
vals=sorted(set(np.round(np.linspace(1.05,3,32),4)).union(spec.values()))
name={v:k for k,v in spec.items()}
S=np.array([1,0.5,0.25]); T=np.linspace(0,400,400001)
rows=[]
for mu in [2,4,32,72]:
    far=S*mu/(1+mu); near=S/(1+mu)
    for r2 in vals:
        for r3 in vals:
            w=np.array([1,r2,r2*r3])
            E=np.exp(1j*np.outer(T,w))
            z=E@far; v=np.abs((E*(1j*w))@far)
            # mass-weighted centre of the 8 end balls at a few moments
            cm=0
            for sgn in itertools.product([0,1],repeat=3):
                mass=np.prod([ (1 if s else mu)/(1+mu) for s in sgn])
                pos=sum((far[k] if sgn[k] else -near[k])*E[::50000,k] for k in range(3))
                cm=cm+mass*pos
            cmerr=np.abs(cm).max()
            pk=np.where((v[1:-1]>v[:-2])&(v[1:-1]>=v[2:]))[0]+1
            pk=pk[np.argsort(-v[pk])][:3]
            if len(pk)<3: err=float('nan')
            else:
                a,b,c=z[pk]
                d=2*(a.real*(b.imag-c.imag)+b.real*(c.imag-a.imag)+c.real*(a.imag-b.imag))
                if abs(d)<1e-12: err=float('nan')
                else:
                    ux=(abs(a)**2*(b.imag-c.imag)+abs(b)**2*(c.imag-a.imag)+abs(c)**2*(a.imag-b.imag))/d
                    uy=(abs(a)**2*(c.real-b.real)+abs(b)**2*(a.real-c.real)+abs(c)**2*(b.real-a.real))/d
                    err=math.hypot(ux,uy)/far.sum()
            rows.append([mu,r2,r3,name.get(r2,''),name.get(r3,''),f'{cmerr:.1e}',round(err,6) if err==err else 'none',round(v[pk].min()/ (far*w).sum(),5) if len(pk) else 0])
with open(sys.argv[1],'w',newline='') as fh:
    c=csv.writer(fh); c.writerow(['mu','w2/w1','w3/w2','name2','name3','centre_of_mass_off','triangulation_miss','crack_strength']); c.writerows(rows)
print(len(rows),'throws')
