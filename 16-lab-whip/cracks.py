# Second throw: where the cracks fall (rule: RULE-2-cracks.md)
# Written out for release from the command that was first run inline; same sums.
import numpy as np, math, itertools
def circ(p):
    (a,b,c)=p; d=2*(a.real*(b.imag-c.imag)+b.real*(c.imag-a.imag)+c.real*(a.imag-b.imag))
    if abs(d)<1e-9: return None
    ux=(abs(a)**2*(b.imag-c.imag)+abs(b)**2*(c.imag-a.imag)+abs(c)**2*(a.imag-b.imag))/d
    uy=(abs(a)**2*(c.real-b.real)+abs(b)**2*(a.real-c.real)+abs(c)**2*(b.real-a.real))/d
    return complex(ux,uy)
worst=0
for way in ("against","same"):
    for s in range(2,13):
        w=(1,-s,s*s) if way=="against" else (1,s,s*s); n=math.gcd(abs(w[1]-1),abs(w[2]-1))
        for q in (1.3,1.618):
            L=(1,1/q,1/q/q); ts=[2*math.pi*k/n for k in range(n)]
            pts=[sum(L[j]*np.exp(1j*w[j]*t) for j in range(3)) for t in ts]
            assert all(abs(abs(p)-sum(L))<1e-9 for p in pts)
            c=circ(pts[:3]) if n>=3 else None
            for mu in (2,4,32,72):
                T=np.linspace(0,6.283,500); tot=0; m=0
                for sg in itertools.product((0,1),repeat=3):
                    z=sum((L[j] if sg[j]==0 else -L[j]/mu)*np.exp(1j*w[j]*T) for j in range(3)); mass=np.prod([1 if x==0 else mu for x in sg]); tot=tot+mass*z; m+=mass
                worst=max(worst,np.abs(tot/m).max())
        print("%-7s s=%2d count %2d: crack spots %2d, %s apart; centre from first three: %s"%(way,s,n,n,"%.1f deg"%(360/n) if n>1 else "-", "one spot only, a pointer" if n==1 else "two spots, a line" if n==2 else "off 0 by %.1e"%abs(c)))
print("weighted middle of the 8 balls, largest drift from 0 over all:",worst)
