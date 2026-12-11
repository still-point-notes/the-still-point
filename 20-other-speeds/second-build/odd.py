import numpy as np
N=400000;t=np.arange(N)*2*np.pi/N
def cc(P):
    A=2*np.c_[(P[1:]-P[0]).real,(P[1:]-P[0]).imag];b=np.abs(P[1:])**2-abs(P[0])**2
    x=np.linalg.lstsq(A,b,rcond=None)[0];return abs(complex(*x))
for name,L in (("plain 1, 1/2, 1/4",np.array([1,.5,.25])),("golden 1, .618, .382",np.array([1,.6180339887,.3819660113]))):
    print(name,"reach %.3f"%L.sum())
    for b in range(2,10):
        w=np.array([1.,-b,b*b]);Ex=np.exp(1j*np.outer(t,w));z=Ex@L;v=np.abs((Ex*(1j*w))@L)
        top=(np.abs(w)*L).sum();pk=np.where((v>np.roll(v,1))&(v>=np.roll(v,-1)))[0]
        best=pk[v[pk]>v.max()*0.999]
        c=cc(z[best]) if len(best)>=3 else float("nan")
        print("  1, -%d, %2d: hardest crack %.4f of the most possible | cracks that hard: %d | from centre %s | centre of their circle misses by %.1e | count rule says %d"%(b,b*b,v.max()/top,len(best),np.round(np.unique(np.round(np.abs(z[best]),4)),4),c,b+1))
