import numpy as np, math
T=np.linspace(0,400,2000001); S=np.array([1,.5,.25]); mu=32; far=S*mu/(1+mu); R=far.sum(); e=math.e
A=np.array([1,-2,4.]); G=np.array([1,4/3,4/3*e/2])
def run(w):
    E=np.exp(1j*np.outer(T,w)); v=np.abs((E*(1j*w))@far); z=E@far; vmax=(np.abs(w)*far).sum()
    pk=np.where((v[1:-1]>v[:-2])&(v[1:-1]>=v[2:]))[0]+1; order=pk[np.argsort(-v[pk])]; pick=[]
    for i in order:
        if all(abs(((np.angle(z[i])-np.angle(z[j])+np.pi)%(2*np.pi))-np.pi)>np.radians(30) for j in pick): pick.append(i)
        if len(pick)==3: break
    a,b,c=z[pick]; d=2*(a.real*(b.imag-c.imag)+b.real*(c.imag-a.imag)+c.real*(a.imag-b.imag))
    ux=(abs(a)**2*(b.imag-c.imag)+abs(b)**2*(c.imag-a.imag)+abs(c)**2*(a.imag-b.imag))/d
    uy=(abs(a)**2*(c.real-b.real)+abs(b)**2*(a.real-c.real)+abs(c)**2*(b.real-a.real))/d
    return v[order[0]]/vmax, math.hypot(ux,uy)/R, complex(ux,uy), z[order[0]]
print('s, strongest crack, miss')
rows=[]
for s in np.linspace(0,1,41):
    st,miss,_,_=run((1-s)*A+s*G); rows.append((s,st,miss)); print(f'{s:.3f} {st:.4f} {miss:.4f}')
_,_,cA,_=run(A); stG,_,_,zG=run(G)
# line from G's crack through A's centre: distance of the true centre (0) from that line
dvec=cA-zG; dist=abs((0-zG).real*dvec.imag-(0-zG).imag*dvec.real)/abs(dvec)/R
print(f'two whips: strength {stG:.4f}, A centre off 0 by {abs(cA)/R:.2e}, aim error {dist:.2e}')
