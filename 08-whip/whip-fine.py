import numpy as np, csv, sys
ks=np.arange(1,73); qs=np.linspace(1,3,6); bends=np.radians(np.arange(30,151,5))
K,Q,B=[a.ravel() for a in np.meshgrid(ks,qs,bends,indexing='ij')]
N=K.size
m=np.stack([np.ones(N),1/K,1/K**2],1)
L=np.stack([np.ones(N),1/Q,1/Q**2],1); L/=L.sum(1,keepdims=True)
S=np.flip(np.cumsum(np.flip(m,1),1),1)              # S_k = sum of masses from k outward
Smax=np.empty((N,3,3))
for i in range(3):
    for j in range(3): Smax[:,i,j]=S[:,max(i,j)]
LL=L[:,:,None]*L[:,None,:]*Smax
def acc(th,w):
    d=th[:,:,None]-th[:,None,:]
    M=LL*np.cos(d); f=-(LL*np.sin(d)*(w[:,None,:]**2)).sum(2)
    return np.linalg.solve(M,f[:,:,None])[:,:,0]
th=np.stack([np.zeros(N),B,2*B],1); w=np.stack([np.ones(N),np.zeros(N),np.zeros(N)],1)
def tipv(th,w): return np.stack([(-L*np.sin(th)*w).sum(1),(L*np.cos(th)*w).sum(1)],1)
def tipp(th): return np.stack([(L*np.cos(th)).sum(1),(L*np.sin(th)).sum(1)],1)
def energy(th,w):
    v=0
    for k in range(3):
        vx=(-L[:,:k+1]*np.sin(th[:,:k+1])*w[:,:k+1]).sum(1); vy=(L[:,:k+1]*np.cos(th[:,:k+1])*w[:,:k+1]).sum(1)
        v=v+0.5*m[:,k]*(vx**2+vy**2)
    return v
E0=energy(th,w); vref=np.sqrt(2*E0/m.sum(1))
best=np.zeros(N); where=np.zeros(N); rat=np.zeros((N,3))
dt=0.002
for step in range(6000):
    k1=acc(th,w); a1=w
    k2=acc(th+dt/2*a1,w+dt/2*k1); a2=w+dt/2*k1
    k3=acc(th+dt/2*a2,w+dt/2*k2); a3=w+dt/2*k2
    k4=acc(th+dt*a3,w+dt*k3); a4=w+dt*k3
    th=th+dt/6*(a1+2*a2+2*a3+a4); w=w+dt/6*(k1+2*k2+2*k3+k4)
    sp=np.linalg.norm(tipv(th,w),axis=1)/vref
    up=sp>best; best[up]=sp[up]; where[up]=np.linalg.norm(tipp(th),axis=1)[up]; rat[up]=w[up]
drift=np.abs(energy(th,w)/E0-1)
with open(sys.argv[1],'w',newline='') as fh:
    c=csv.writer(fh); c.writerow(['k','q','bend_deg','crack','where','w1','w2','w3','energy_drift'])
    for i in range(N): c.writerow([K[i],round(Q[i],2),round(np.degrees(B[i])),round(best[i],4),round(where[i],4)]+[round(x,4) for x in rat[i]]+[f'{drift[i]:.1e}'])
print(N,'throws; max energy drift',drift.max())
