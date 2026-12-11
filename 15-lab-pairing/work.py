import math
E=math.e
def partner(a):                 # the b<e with ln b/b = ln a/a (a>e)
    t=math.log(a)/a; lo,hi=1.0+1e-12,E
    for _ in range(200):
        m=(lo+hi)/2
        if math.log(m)/m<t: lo=m
        else: hi=m
    return (lo+hi)/2
def solve(f,lo=3.0,hi=200.0):   # find a>e with f(a)=0, f monotone on the range
    flo=f(lo)
    for _ in range(200):
        m=(lo+hi)/2
        if (f(m)>0)==(flo>0): lo=m
        else: hi=m
    return (lo+hi)/2
print("A1 a=36      b=%.6f  a^b=%.4f"%(partner(36),36**partner(36)))
print("A2 a=35      b=%.6f  a^b=%.4f"%(partner(35),35**partner(35)))
print("A3 a=35.5    b=%.6f  a^b=%.4f"%(partner(35.5),35.5**partner(35.5)))
a=solve(lambda x:x+partner(x)-36); print("A4 a+b=36   a=%.6f b=%.6f"%(a,partner(a)))
a=solve(lambda x:x*partner(x)-36); print("A5 a*b=36   a=%.6f b=%.6f"%(a,partner(a)))
a6=solve(lambda x:x**partner(x)-E**4); print("A6 a^b=e^4  a=%.6f b=%.6f  check a^b=%.6f e^4=%.6f  b*ln a=%.6f"%(a6,partner(a6),a6**partner(a6),E**4,partner(a6)*math.log(a6)))
for k in (54,55,72): a=solve(lambda x:x**partner(x)-k); print("A7 a^b=%d   a=%.6f b=%.6f"%(k,a,partner(a)))
for k in (3,5): a=solve(lambda x:x**partner(x)-E**k,lo=2.8); print("   (beside A6) a^b=e^%d  a=%.6f"%(k,a))
print()
def tower(t,y,n=200000):
    for k in range(n):
        try: y=t**y
        except OverflowError: return "runs off without end (after %d steps)"%k
        if y>1e300: return "runs off without end (after %d steps)"%k
    return "%.6f"%y
for a in (30,35.5,a6,36,40):
    b=partner(a); t=a**(1/a)
    print("C1 a=%.4f: a^b=%.6f b^a=%.6f t^(ab)=%.6f | t^a=%.6f (comes back to a) | tower from just under a ends %s; from just over a %s; from b ends %s (b=%.6f)"%(a,a**b,b**a,t**(a*b),t**a,tower(t,a*0.999),tower(t,a*1.001),tower(t,b,1000),b))
print("C2",3**3+4**3+5**3,6**3,6**2)
print("C3 tower up: 36^36 has %d digits; 36^(36^36) is beyond writing. Tower of roots down, from just under 36: ends at %s"%(len(str(36**36)),tower(36**(1/36),35.9)))
