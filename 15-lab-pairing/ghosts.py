import math
E=math.e
def partner(a):
    t=math.log(a)/a; lo,hi=1.0+1e-12,E
    for _ in range(200):
        m=(lo+hi)/2
        if math.log(m)/m<t: lo=m
        else: hi=m
    return (lo+hi)/2
def solve(f,lo,hi):
    flo=f(lo)>0
    for _ in range(200):
        m=(lo+hi)/2
        if (f(m)>0)==flo: lo=m
        else: hi=m
    return (lo+hi)/2
turn=lambda x:(180*x)%360
print("a      b        turn of (-a)^(-b)  turn of (-b)^(-a)   (degrees, = 180*b and 180*a)")
for i in range(0,11):
    a=35+i/10; b=partner(a); print("%.1f  %.6f   %7.2f            %7.2f"%(a,b,turn(b),turn(a)))
for n in (30,32,34,36,38):
    a=solve(lambda x:x-partner(x)-n,25,45); b=partner(a)
    if 30<=a<=40: print("same ghost:   a-b=%d at a=%.6f b=%.6f  a*b*c=%.6f  turns %.2f %.2f"%(n,a,b,b*math.log(a),turn(b),turn(a)))
for n in (32,34,36,38,40):
    a=solve(lambda x:x+partner(x)-n,25,45); b=partner(a)
    if 30<=a<=40: print("mirror ghost: a+b=%d at a=%.6f b=%.6f  a*b*c=%.6f  turns %.2f %.2f"%(n,a,b,b*math.log(a),turn(b),turn(a)))
for nm,a in (("a^b=e^4",35.751604),("32:1",32**(32/31)),("36",36.0)):
    b=partner(a); print("%s: a-b=%.6f a+b=%.6f turns %.2f %.2f"%(nm,a-b,a+b,turn(b),turn(a)))
