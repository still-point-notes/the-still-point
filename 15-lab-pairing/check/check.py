# Arithmetic check, points 3-5 with the amendment (rule fingerprint 0db4e719cab754df (as sealed; the released file had private wording changed, so it no longer matches)). Lab seat.
from decimal import Decimal as D, getcontext
import cmath, math
getcontext().prec=90
E=D(1).exp(); TOL=D("1e-6")
def partner(a):
    t=a.ln()/a; lo,hi=D(1)+D("1e-60"),E
    for _ in range(330):
        m=(lo+hi)/2
        if m.ln()/m<t: lo=m
        else: hi=m
    return (lo+hi)/2
def solve(f,lo,hi):
    flo=f(lo)>0
    for _ in range(330):
        m=(lo+hi)/2
        if (f(m)>0)==flo: lo=m
        else: hi=m
    return (lo+hi)/2
P=lambda x,y:(y*x.ln()).exp()
cands=[("A1 (designer) 35",D(35)),("A2 (designer) 35.5",D("35.5")),("A3 (designer) 36-1/e",D(36)-1/E),
 ("A4 (designer) partner of 9/8",solve(lambda x:partner(x)-D(9)/8,D(30),D(40))),
 ("A5 (designer, LATE) 32^(32/31)",P(D(32),D(32)/31)),
 ("L-A1 36",D(36)),("L-A4 a+b=36",solve(lambda x:x+partner(x)-36,D(30),D(40))),
 ("L-A5 a*b=36",solve(lambda x:x*partner(x)-36,D(25),D(40))),
 ("L-A6 a^b=e^4",solve(lambda x:P(x,partner(x))-E**4,D(30),D(40))),
 ("L-A7 a^b=54",solve(lambda x:P(x,partner(x))-54,D(30),D(40))),
 ("L-A7 a^b=55",solve(lambda x:P(x,partner(x))-55,D(30),D(40))),
 ("L-A7 a^b=72",solve(lambda x:P(x,partner(x))-72,D(40),D(60))),
 ("fairness 30",D(30)),("fairness 40",D(40))]
def ok(x): return "pass" if abs(x)<TOL else "FAIL"
def tower(t,y,target_a,b):
    for k in range(50):
        if y>D(10)**6: return "runs off (round %d)"%k
        y=P(t,y)
    if abs(y-target_a)<TOL: return "at a"
    if abs(y-b)<D("1e-3"): return "near b (%.6f)"%y
    return "at %.6f"%y
def ratio_loop(x):
    for _ in range(50):
        b=partner(x); c=x/b; x=P(c,c/(c-1))
    return x
for name,a in cands:
    b=partner(a); c_r=a/b; c_h=a.ln()/a; t=P(a,1/a); mid=P(a,b)
    print("=== %s : a=%.6f"%(name,a))
    print(" point 3: b=%.6f ; check a^b-b^a = %.1e"%(b,P(a,b)-P(b,a)))
    print(" point 4 C1 (ratio c=a/b=%.6f): a from c differs by %.1e -> %s ; b from c differs by %.1e -> %s"%(c_r,P(c_r,c_r/(c_r-1))-a,ok(P(c_r,c_r/(c_r-1))-a),P(c_r,1/(c_r-1))-b,ok(P(c_r,1/(c_r-1))-b)))
    af,bf=float(a),float(b); z1=complex(-af)**(-bf); z2=complex(-bf)**(-af); inv=1/float(mid)
    print(" point 4 C2 (minus signs): size diff %.1e, %.1e ; turns %.2f and %.2f deg ; equal as numbers: %s"%(abs(z1)-inv,abs(z2)-inv,math.degrees(cmath.phase(z1)),math.degrees(cmath.phase(z2)),"pass" if abs(z1-z2)<1e-6 and abs(z1-inv)<1e-6 else "FAIL"))
    print(" point 4 C3 (tone 9/8): b-9/8 = %.6f -> %s ; (ln2 = ln3/2 + ln4/3 exact: %.1e)"%(b-D(9)/8,ok(b-D(9)/8),D(2).ln()-(D(3)/2).ln()-(D(4)/3).ln()))
    print(" point 4 L-C1 (shared root): b^a-a^b %.1e, t^(ab)-a^b %.1e, t^a-a %.1e -> %s"%(P(b,a)-mid,P(t,a*b)-mid,P(t,a)-a,ok(max(abs(P(b,a)-mid),abs(P(t,a*b)-mid),abs(P(t,a)-a)))))
    print(" point 4 L-C4 (chord height c=%.8f): e^(ac)-a %.1e, e^(bc)-b %.1e, e^(abc)-a^b %.1e -> %s ; a*b*c=%.6f"%(c_h,(a*c_h).exp()-a,(b*c_h).exp()-b,(a*b*c_h).exp()-mid,ok(max(abs((a*c_h).exp()-a),abs((b*c_h).exp()-b),abs((a*b*c_h).exp()-mid))),a*b*c_h))
    h=D("1e-4")
    print(" point 5 tower loop: from a -> %s ; from a-1e-4 -> %s ; from a+1e-4 -> %s"%(tower(t,a,a,b),tower(t,a-h,a,b),tower(t,a+h,a,b)))
    r0,r1,r2=ratio_loop(a),ratio_loop(a-h),ratio_loop(a+h)
    print(" point 5 ratio loop (C1 fed back): from a -> %.6f ; from a-1e-4 -> %.6f ; from a+1e-4 -> %.6f"%(r0,r1,r2))
