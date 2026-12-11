import numpy as np, math
T=np.linspace(0,2*math.pi,8001)[:-1]
QS=np.linspace(1.001,3,2000)
targets={"b4 1.1184":1.118382,"9/8":1.125,"b3 1.5043":1.504348,"3/2":1.5,"golden 1.618":(1+5**.5)/2,"2":2.0}
def roots(al,be):
    # exact centre passes: q^2 + q e^{i al t} + e^{i be t} = 0 with q real > 1
    t=np.linspace(0,2*math.pi,400001); out=set()
    for sg in (1,-1):
        q=(-np.exp(1j*al*t)+sg*np.sqrt(np.exp(2j*al*t)-4*np.exp(1j*be*t)+0j))/2
        im=q.imag; idx=np.where((np.sign(im[:-1])!=np.sign(im[1:]))&(q.real[:-1]>1.0005)&(np.abs(im[:-1])<0.05)&(np.abs(im[1:])<0.05))[0]
        for i in idx:
            f=im[i]/(im[i]-im[i+1]); qq=q.real[i]+f*(q.real[i+1]-q.real[i])
            tt=t[i]+f*(t[1]-t[0]); z=qq*qq+qq*np.exp(1j*al*tt)+np.exp(1j*be*tt)
            if abs(z)<1e-3: out.add(round(float(qq),4))
    return sorted(out)
throws=0; allpass=[]
for way in ("against","same"):
    for s in range(2,13):
        w=(1,-s,s*s) if way=="against" else (1,s,s*s)
        al,be=w[1]-1,w[2]-1; count=math.gcd(abs(al),abs(be))
        # the grid of throws
        mins=[]; 
        for q in QS:
            z=np.exp(1j*T)+np.exp(1j*w[1]*T)/q+np.exp(1j*w[2]*T)/q**2
            mins.append(np.abs(z).min()); throws+=1
        mins=np.array(mins)
        z=np.exp(1j*T)+np.exp(1j*w[1]*T)/1.3+np.exp(1j*w[2]*T)/1.69; r=np.abs(z); full=1+1/1.3+1/1.69
        edge=int(((r>full-1e-6)).sum())
        grid_last=QS[mins<0.004].max() if (mins<0.004).any() else None
        rs=roots(al,be); allpass+= [(way,s,q) for q in rs]
        print("%-7s s=%2d speeds %s | count %d | full stretch %d times a round | centre passes at q = %s | (grid: last q brushing centre %s)"%(way,s,w,count,edge,rs,None if grid_last is None else round(float(grid_last),3)))
print("throws:",throws,"| centre passes found:",len(allpass),"| largest q of any:",max(q for _,_,q in allpass))
hits=[(w,s,q,n) for w,s,q in allpass for n,v in targets.items() if abs(q-v)<0.005]
print("hits on targets:",hits)
print("by luck expected about %.1f"%(0.03*len(allpass)))
