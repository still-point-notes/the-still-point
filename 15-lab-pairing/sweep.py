import math
E=math.e
def partner(a):
    t=math.log(a)/a; lo,hi=1.0+1e-12,E
    for _ in range(200):
        m=(lo+hi)/2
        if math.log(m)/m<t: lo=m
        else: hi=m
    return (lo+hi)/2
prev=None
for a in range(3,73):
    k=partner(a)*math.log(a)
    if a in (3,4,7,8,9,12,24,35,36,37,48,60,72): print("a=%2d  b=%.6f  a*b*c=%.6f  a^b=%.4f"%(a,partner(a),k,a**partner(a)))
    if prev is not None and int(prev)!=int(k): print("   >>> a whole number (%d) is crossed between a=%d and a=%d"%(int(k),a-1,a))
    prev=k
print("at e itself: a=b=e, a*b*c = e = %.6f"%E)
for k in (3,4,5):
    lo,hi=2.8,500.0
    for _ in range(200):
        m=(lo+hi)/2
        if partner(m)*math.log(m)<k: lo=m
        else: hi=m
    print("exactly %d at a=%.6f, b=%.6f"%(k,lo,partner(lo)))
