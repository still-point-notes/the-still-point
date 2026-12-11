import numpy as np, math, csv, sys
rng=np.random.default_rng(27); T=np.linspace(0,150,300001); S=np.array([1,.5,.25]); far=S*32/33; R=far.sum(); e=math.e
G=np.array([1,4/3,4/3*e/2])
def centre(w,push):
    E=np.exp(1j*np.outer(T*push,w)); v=np.abs((E*(1j*w))@far); z=E@far
    pk=np.where((v[1:-1]>v[:-2])&(v[1:-1]>=v[2:]))[0]+1; order=pk[np.argsort(-v[pk])]; pick=[]
    for i in order:
        if all(abs(((np.angle(z[i])-np.angle(z[j])+np.pi)%(2*np.pi))-np.pi)>np.radians(30) for j in pick): pick.append(i)
        if len(pick)==3: break
    a,b,c=z[pick]; d=2*(a.real*(b.imag-c.imag)+b.real*(c.imag-a.imag)+c.real*(a.imag-b.imag))
    ux=(abs(a)**2*(b.imag-c.imag)+abs(b)**2*(c.imag-a.imag)+abs(c)**2*(a.imag-b.imag))/d
    uy=(abs(a)**2*(c.real-b.real)+abs(b)**2*(a.real-c.real)+abs(c)**2*(b.real-a.real))/d
    return complex(ux,uy)/R
rows=[];cs=[]
for i in range(243*1+27*0):
    w=G*(1+rng.uniform(-.03,.03,3)); push=1+rng.uniform(-.03,.03)
    c=centre(w,push); cs.append(c); rows.append([i,*np.round(w,5),round(push,5),round(c.real,6),round(c.imag,6),round(abs(c),6)])
cs=np.array(cs)
with open(sys.argv[1],'w',newline='') as fh:
    wr=csv.writer(fh); wr.writerow(['throw','w1','w2','w3','push','cx','cy','miss']); wr.writerows(rows)
print('single throws: median miss',round(float(np.median(abs(cs))),4),' mean miss',round(float(np.mean(abs(cs))),4))
b=[cs[k*27:(k+1)*27].mean() for k in range(9)]
print('9 batches of 27, averaged centre miss:',[round(abs(x),4) for x in b])
print('  batch averages, median miss',round(float(np.median(np.abs(b))),4))
print('3 batches of 81:',[round(abs(cs[k*81:(k+1)*81].mean()),4) for k in range(3)])
print('all 243:',round(abs(cs.mean()),4))
# robust: median centre (outliers from bunched cracks)
print('median-of-27 centres:',[round(abs(np.median(cs[k*27:(k+1)*27].real)+1j*np.median(cs[k*27:(k+1)*27].imag)),4) for k in range(9)])
