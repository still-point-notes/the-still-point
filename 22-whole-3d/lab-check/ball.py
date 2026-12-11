import numpy as np
rng=np.random.default_rng(61)
L=np.array([1,.5,.25]);W=np.array([1,4,16.])
N=200000;t=np.arange(N)*2*np.pi/N
z=sum(L[k]*np.exp(1j*W[k]*t) for k in range(3))
v=sum(1j*L[k]*W[k]*np.exp(1j*W[k]*t) for k in range(3))
def peaks(a):
    return np.where((a>np.roll(a,1))&(a>=np.roll(a,-1)))[0]
r=np.abs(z);s=np.abs(v)
ps=peaks(s);pr=peaks(r)
top=ps[s[ps]>0.999*s.max()]
print("speed peaks:",len(ps),"highest ones:",len(top),"at turns",np.round(t[top]/(2*np.pi),5),"speed",np.round(s[top],6),"distance",np.round(r[top],9))
full=pr[r[pr]>0.999*r.max()]
print("stretch peaks:",len(pr),"full ones:",len(full),"at turns",np.round(t[full]/(2*np.pi),5),"distance",np.round(r[full],9))
print("lesser speed peaks (speed, distance):",[(round(float(s[i]),3),round(float(r[i]),3)) for i in ps if i not in top])
C=np.array([[z[i].real,z[i].imag,0] for i in top])
def rot():
    q=rng.normal(size=4);q/=np.linalg.norm(q);a,b,c,d=q
    return np.array([[a*a+b*b-c*c-d*d,2*(b*c-a*d),2*(b*d+a*c)],[2*(b*c+a*d),a*a-b*b+c*c-d*d,2*(c*d-a*b)],[2*(b*d-a*c),2*(c*d+a*b),a*a-b*b-c*c+d*d]])
R=[rot() for _ in range(2000)]
P=np.array([C@Rm.T for Rm in R])
print("all cracks distance from 0: min %.12f max %.12f"%(np.linalg.norm(P,axis=2).min(),np.linalg.norm(P,axis=2).max()))
def ball(Q):
    A=2*(Q[1:]-Q[0]);b=(Q[1:]**2).sum(1)-(Q[0]**2).sum()
    c=np.linalg.solve(A,b);return c,np.linalg.norm(Q[0]-c),np.linalg.cond(A)
def run(pick,name):
    miss=[];rad=[];cond=[]
    for _ in range(10000):
        c,rr,k=ball(pick());miss.append(np.linalg.norm(c));rad.append(rr);cond.append(k)
    miss=np.array(miss);rad=np.array(rad);cond=np.array(cond)
    print(name,": worst miss of middle %.2e, radius from %.10f to %.10f, worst-conditioned %.1e"%(miss.max(),rad.min(),rad.max(),cond.max()))
run(lambda:np.array([P[i,rng.integers(3)] for i in rng.choice(2000,4,replace=False)]),"four rings")
def three_one():
    i,j=rng.choice(2000,2,replace=False);return np.vstack([P[i],P[j,rng.integers(3)]])
run(three_one,"three and one")
# cracks read roughly: add an error of 0.001 to each crack
def noisy(pick):
    m=[]
    for _ in range(10000):
        c,_,_=ball(pick()+rng.normal(scale=0.001,size=(4,3)));m.append(np.linalg.norm(c))
    m=np.array(m);return np.median(m),np.percentile(m,95),m.max()
print("cracks read with error 0.001, miss of middle (median, 95%%, worst): four rings %.4f %.4f %.3f"%noisy(lambda:np.array([P[i,rng.integers(3)] for i in rng.choice(2000,4,replace=False)])))
print("                                                      three and one %.4f %.4f %.3f"%noisy(three_one))
# four points on one circle of the ball
a=rng.uniform(0,2*np.pi,4);Q=np.array([[1.75*np.cos(x),1.75*np.sin(x),0] for x in a])
A=2*(Q[1:]-Q[0]);print("four points on one ring: rank of the fit",np.linalg.matrix_rank(A),"(3 needed to fix a ball)")
