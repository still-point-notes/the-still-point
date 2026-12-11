import numpy as np
N=600000;t=np.arange(N)*2*np.pi/N;w=np.array([1.,4,16]);Ex=np.exp(1j*np.outer(t,w));Ev=Ex*(1j*w)
def count(L):
    L=np.array(L);v=np.abs(Ev@L);z=np.abs(Ex@L)
    pk=np.where((v>np.roll(v,1))&(v>=np.roll(v,-1)))[0]
    d=np.round(z[pk],3);u,c=np.unique(d,return_counts=True)
    return len(pk),", ".join("%d at %.3f"%(n,x) for x,n in sorted(zip(u,c),reverse=True))
ms=sorted(set([round(x,2) for x in np.arange(.2,.801,.05)]+[round(x,2) for x in np.arange(.40,.501,.01)]))
print("third arm fixed at 0.25")
for m in ms: print("  middle %.2f: %2d peaks | %s"%((m,)+count([1,m,.25])))
print("third arm half the middle")
for m in ms: print("  middle %.2f: %2d peaks | %s"%((m,)+count([1,m,m/2])))
