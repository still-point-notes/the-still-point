import numpy as np, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"lean.py")).read().split("N=2000")[0])
def lots(w0,mode,seed):
    rng=np.random.default_rng(seed);out=[]
    for _ in range(1458):
        w=w0*(1+rng.uniform(-.03,.03,3))
        out.append(centre(w,50,None if mode=="line" else rng.uniform(0,2*np.pi,3)))
    out=np.array(out);a,b=out[:729].mean(),out[729:].mean();se=np.sqrt((np.abs(out-out.mean())**2).mean()/729)
    return a,b,se,np.median(np.abs(out))
for name,w0 in (("same way 1, 4, 16",np.array([1.,4,16])),("against 1, -2, 4",np.array([1.,-2,4]))):
    for mode in ("line","own angles"):
        a,b,se,med=lots(w0,mode,64)
        print("%-18s %-10s lot A %.5f at %6.1f deg | lot B %.5f at %6.1f deg | wander of a lot %.5f | single whip %.5f"%(name,mode,abs(a),np.degrees(np.angle(a)),abs(b),np.degrees(np.angle(b)),se,med),flush=True)
