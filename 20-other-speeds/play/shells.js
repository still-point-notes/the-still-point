const S=[1,.5,.25];
function run(W){
  const F=S.reduce((a,s,k)=>a+s*Math.abs(W[k]),0),N=2000000;
  const sp=t=>{let x=0,y=0;for(let k=0;k<3;k++){x-=W[k]*S[k]*Math.sin(W[k]*t);y+=W[k]*S[k]*Math.cos(W[k]*t);}return Math.hypot(x,y)/F;};
  const r=t=>{let x=0,y=0;for(let k=0;k<3;k++){x+=S[k]*Math.cos(W[k]*t);y+=S[k]*Math.sin(W[k]*t);}return Math.hypot(x,y);};
  const pk=[];let a=sp(-2*Math.PI/N),b=sp(0);
  for(let i=1;i<=N;i++){const v=sp(i*2*Math.PI/N);if(b>a&&b>=v){const t=(i-1)*2*Math.PI/N;pk.push({s:b,r:r(t)});}a=b;b=v;}
  const sh=[];pk.forEach(p=>{const m=sh.find(x=>Math.abs(x.r-p.r)<2e-4&&Math.abs(x.s-p.s)<2e-4);m?m.n++:sh.push({r:p.r,s:p.s,n:1});});
  sh.sort((x,y)=>y.s-x.s);
  return{total:pk.length,sh};
}
for(const sign of [1,-1])for(let b=2;b<=9;b++){
  const W=[1,sign*b,b*b],R=run(W);
  console.log((sign>0?'same   ':'against')+' 1:'+W[1]+':'+W[2]+'  peaks '+R.total+'  shells '+R.sh.length+'  | '+R.sh.map(x=>x.n+' at r='+x.r.toFixed(3)+' (strength '+x.s.toFixed(3)+')').join('; '));
}
