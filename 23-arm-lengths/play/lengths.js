function run(W,L){
  const F=L.reduce((a,s,k)=>a+s*Math.abs(W[k]),0),N=1000000,dt=2*Math.PI/N;
  const sp=t=>{let x=0,y=0;for(let k=0;k<3;k++){x-=W[k]*L[k]*Math.sin(W[k]*t);y+=W[k]*L[k]*Math.cos(W[k]*t);}return Math.hypot(x,y)/F;};
  const pos=t=>{let x=0,y=0;for(let k=0;k<3;k++){x+=L[k]*Math.cos(W[k]*t);y+=L[k]*Math.sin(W[k]*t);}return[x,y];};
  const pk=[];let a=sp(-dt),b=sp(0);
  for(let i=1;i<=N;i++){const v=sp(i*dt);if(b>a&&b>=v){
      // refine the peak by parabola through three samples
      const d=0.5*(a-v)/(a-2*b+v),t=(i-1+d)*dt;pk.push({s:sp(t),p:pos(t)});}
    a=b;b=v;}
  const top=Math.max(...pk.map(p=>p.s)),hard=pk.filter(p=>p.s>top-1e-6);
  const cx=hard.reduce((q,p)=>q+p.p[0],0)/hard.length,cy=hard.reduce((q,p)=>q+p.p[1],0)/hard.length;
  const rr=hard.map(p=>Math.hypot(p.p[0],p.p[1]));
  const sh=[];pk.forEach(p=>{const r=Math.hypot(p.p[0],p.p[1]);const m=sh.find(x=>Math.abs(x.r-r)<3e-4&&Math.abs(x.s-p.s)<3e-4);m?m.n++:sh.push({r,s:p.s,n:1});});
  return{top,n:hard.length,r:rr[0],spread:Math.max(...rr)-Math.min(...rr),miss:Math.hypot(cx,cy),total:pk.length,shells:sh.length,groups:sh.sort((x,y)=>y.s-x.s).map(x=>x.n).join('+')};
}
const sets=[];for(let i=4;i<=19;i++){const r=i/20;sets.push([1,r,r*r]);}
sets.push([1,0.618,0.382],[1,0.7,0.3],[1,0.3,0.7],[1,1,1]);
for(const W of [[1,4,16],[1,-2,4],[1,-3,9]]){
  console.log('speeds '+W.join(', '));
  for(const L of sets){const R=run(W,L);
    console.log('  arms '+L.map(x=>x.toFixed(4)).join(', ')+' | hardest '+R.top.toFixed(4)+' | cracks that hard '+R.n+' at '+R.r.toFixed(4)+' | middle of them misses by '+R.miss.toExponential(1)+' | peaks '+R.total+' ('+R.groups+') | shells '+R.shells);}
}
