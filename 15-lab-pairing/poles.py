import math
E=math.e
def partner(a):
    t=math.log(a)/a; lo,hi=1.0+1e-12,E
    for _ in range(200):
        m=(lo+hi)/2
        if math.log(m)/m<t: lo=m
        else: hi=m
    return (lo+hi)/2
def ring(k):
    lo,hi=2.8,500.0
    for _ in range(200):
        m=(lo+hi)/2
        if partner(m)*math.log(m)<k: lo=m
        else: hi=m
    return lo
for k in (3,4):
    a=ring(k); b=partner(a); c=math.log(a)/a
    y=b*1.01
    for _ in range(400): y=math.log(y)/c
    z=a*5
    for _ in range(400): z=math.log(z)/c
    print("ring %d: a=%.6f b=%.6f c=%.6f a/b=%.4f a-b=%.4f a+b=%.4f a*b=%.4f"%(k,a,b,c,a/b,a-b,a+b,a*b))
    print("   ghost turn at a side: %.2f deg (b half-turns); at b side: %.2f deg (a half-turns)"%((180*b)%360,(180*a)%360))
    print("   backward loop from just over b ends %.6f, from 5a ends %.6f"%(y,z))
    print("   pull at b going forward: ln b = %.6f ; pull at a going backward: 1/ln a = %.6f ; ln a = %.6f ; ln a * ln b = %.6f (= %d*c = %.6f)"%(math.log(b),1/math.log(a),math.log(a),math.log(a)*math.log(b),k,k*c))
a3,a4=ring(3),ring(4); b3,b4=partner(a3),partner(a4)
print("across rings: a4/a3=%.4f b3/b4=%.4f a3*b4=%.4f a4*b3=%.4f a3+a4=%.4f b3+b4=%.4f c3/c4=%.4f"%(a4/a3,b3/b4,a3*b4,a4*b3,a3+a4,b3+b4,(math.log(a3)/a3)/(math.log(a4)/a4)))
