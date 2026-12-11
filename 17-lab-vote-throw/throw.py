import numpy as np, math
E=math.e; G=(1+5**.5)/2
sets=[("A (2, 2)",2,2,G),("B (e/2, 4/3)",E/2,4/3,32),("C (4/3, e/2)",4/3,E/2,32),("D (1.5043, 1.1184)",1.504348,1.118382,32),("chords (3/2, 9/8)",1.5,1.125,32),("golden, golden",G,G,G)]
T=np.linspace(0,300*2*math.pi,3000001)
def circ(a,b,c):
    d=2*(a.real*(b.imag-c.imag)+b.real*(c.imag-a.imag)+c.real*(a.imag-b.imag))
    if abs(d)<1e-7: return None
    ux=(abs(a)**2*(b.imag-c.imag)+abs(b)**2*(c.imag-a.imag)+abs(c)**2*(a.imag-b.imag))/d
    uy=(abs(a)**2*(c.real-b.real)+abs(b)**2*(a.real-c.real)+abs(c)**2*(b.real-a.real))/d
    return complex(ux,uy)
for name,r1,r2,mu in sets:
    for q in sorted({G,mu}):
        for way in ("against","same"):
            w2=-r1 if way=="against" else r1; w3=r1*r2
            z=np.exp(1j*T)+np.exp(1j*w2*T)/q+np.exp(1j*w3*T)/q**2; r=np.abs(z); full=1+1/q+1/q**2
            pk=np.where((r[1:-1]>r[:-2])&(r[1:-1]>=r[2:])&(r[1:-1]>=0.97*full))[0]+1
            P=z[pk]; n=len(P)
            if n:
                ang=np.sort(np.degrees(np.angle(P))%360); gaps=np.diff(np.append(ang,ang[0]+360)); gap=gaps.max()
            else: gap=float("nan")
            miss=[]; cannot=0
            for i in range(n-2):
                c=circ(P[i],P[i+1],P[i+2])
                if c is None or abs(c)>50: cannot+=1
                else: miss.append(abs(c)/full)
            med="cannot" if not miss else "%.4f"%np.median(miss)
            print("%-20s q=%-6.3f %-7s | cracks %4d | largest empty gap %5.1f deg | middle miss %s (%d of %d triples cannot) | nearest to 0: %.4f"%(name,q,way,n,gap,med,cannot,max(n-2,0),r.min()/full))
