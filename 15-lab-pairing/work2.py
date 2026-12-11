import math, cmath
E=math.e
def partner(a):
    t=math.log(a)/a; lo,hi=1.0+1e-12,E
    for _ in range(200):
        m=(lo+hi)/2
        if math.log(m)/m<t: lo=m
        else: hi=m
    return (lo+hi)/2
lo,hi=30.0,40.0
for _ in range(200):
    m=(lo+hi)/2
    if m**partner(m)<E**4: lo=m
    else: hi=m
A=(lo+hi)/2
for a in (A,30.0,40.0,4.0):
    b=partner(a); c=math.log(a)/a
    print("a=%.6f b=%.6f c=%.8f (ln b/b=%.8f)"%(a,b,c,math.log(b)/b))
    print("   pairs: a*c=%.6f (ln a=%.6f)  b*c=%.6f (ln b=%.6f)  a*b=%.6f  a*b*c=%.6f"%(a*c,math.log(a),b*c,math.log(b),a*b,a*b*c))
    up=(math.exp(a*c),math.exp(b*c),math.exp(a*b*c)); dn=(math.exp(-a*c),math.exp(-b*c),math.exp(-a*b*c))
    print("   up: %.6f %.6f %.6f (a^b=%.6f) | down: %.6f %.6f %.6f | products: %.6f %.6f %.6f"%(up+(a**b,)+dn+tuple(u*d for u,d in zip(up,dn))))
    z=complex(-a)**(-b); z2=complex(-b)**(-a)
    print("   C5: (-a)^(-b) size %.6f turn %.2f deg | (-b)^(-a) size %.6f turn %.2f deg | 1/(a^b)=%.6f"%(abs(z),math.degrees(cmath.phase(z)),abs(z2),math.degrees(cmath.phase(z2)),a**-b))
print("chord at the top: a=b=e, c=1/e=%.6f"%(1/E))
