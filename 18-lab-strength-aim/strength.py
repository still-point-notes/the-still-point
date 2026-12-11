# Strength against aim for every whip (rule: RULE.md)
# Written out for release from the command that was first run inline; same sums.
import numpy as np, math
Q=(1+5**.5)/2; L=np.array([1,1/Q,1/Q/Q]); FULL=L.sum(); E=math.e
def circ(a,b,c):
    d=2*(a.real*(b.imag-c.imag)+b.real*(c.imag-a.imag)+c.real*(a.imag-b.imag))
    if abs(d)<1e-7: return None
    return complex((abs(a)**2*(b.imag-c.imag)+abs(b)**2*(c.imag-a.imag)+abs(c)**2*(a.imag-b.imag))/d,(abs(a)**2*(c.real-b.real)+abs(b)**2*(a.real-c.real)+abs(c)**2*(b.real-a.real))/d)
def throw(name,w,rounds):
    w=np.array(w,float); T=np.linspace(0,rounds*2*math.pi,rounds*20000+1)
    z=sum(L[j]*np.exp(1j*w[j]*T) for j in range(3)); v=sum(1j*w[j]*L[j]*np.exp(1j*w[j]*T) for j in range(3)); r=np.abs(z)
    pk=np.where((r[1:-1]>r[:-2])&(r[1:-1]>=r[2:])&(r[1:-1]>=0.97*FULL))[0]+1
    if r[0]>=0.97*FULL: pk=np.append(0,pk)
    P=z[pk]; st=np.abs(v[pk])/(L*np.abs(w)).sum()
    miss=[abs(c)/FULL for c in (circ(P[i],P[i+1],P[i+2]) for i in range(len(P)-2)) if c is not None and abs(c)<50]
    spots=len(set(np.round(np.angle(P),2)))
    print("%-26s speeds %-22s | crack spots %3d | strength share: strongest %.3f, middle %.3f | speed of tip at strongest crack %7.2f | aim miss %s"%(name,str(tuple(round(x,3) for x in w)),spots,st.max(),np.median(st),np.abs(v[pk]).max(),("%.4f"%np.median(miss)) if miss and spots>=3 else "cannot"))
for way in ("against","same"):
    for s in range(2,13): throw("%s step %d"%(way,s),(1,-s,s*s) if way=="against" else (1,s,s*s),3)
throw("group e/2,4/3 against",(1,-E/2,E/2*4/3),300); throw("group e/2,4/3 same",(1,E/2,E/2*4/3),300)
throw("group 4/3,e/2 against",(1,-4/3,E/2*4/3),300); throw("group 4/3,e/2 same",(1,4/3,E/2*4/3),300)
