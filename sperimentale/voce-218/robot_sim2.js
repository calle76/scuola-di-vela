// GIOCATTOLO cinematico, non il gioco: poppa 480 m, 23 rivali, vento da nord, y cresce verso sud.
const D=Math.PI/180,L=4.7,TURN=25,H=+process.argv[3]||12,DT=.5,N=23,ER=+process.argv[4]||.06,GAPT=+process.argv[5]||5;
const n180=a=>((a+180)%360+360)%360-180;
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const pol=a=>{a=Math.abs(a);return a<60?1.6:a<90?2.3:a<130?2.7:a<150?2.5:a<165?2.2:2.0};
const pt=(px,py,qx,qy,rx,ry)=>{const ex=rx-qx,ey=ry-qy,k=Math.max(0,Math.min(1,((px-qx)*ex+(py-qy)*ey)/(ex*ex+ey*ey)));return Math.hypot(px-qx-ex*k,py-qy-ey*k)};
const cr=(px,py,qx,qy,rx,ry)=>(qx-px)*(ry-py)-(qy-py)*(rx-px);
function gap(a,b){const d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(d>L+4)return d-L;const h=L/2,s=p=>{const x=Math.sin(p[2]*D)*h,y=-Math.cos(p[2]*D)*h;return[p[0]-x,p[1]-y,p[0]+x,p[1]+y]},A=s(a),B=s(b);
 if(cr(...A,B[0],B[1])*cr(...A,B[2],B[3])<0&&cr(...B,A[0],A[1])*cr(...B,A[2],A[3])<0)return 0;
 return Math.min(pt(A[0],A[1],...B),pt(A[2],A[3],...B),pt(B[0],B[1],...A),pt(B[2],B[3],...A))}
// prua assoluta h; twa con segno = n180(0-h): >0 mure a sinistra? segno solo per distinguere; dritta = tk 1
const twa=h=>n180(-h);
function turnTo(h,t,step){ // gira passando per il sud (poppa), mai per il nord
 const a=((h%360)+360)%360,b=((t%360)+360)%360,d=b-a;return Math.abs(d)<=step?b:a+Math.sign(d)*step}
function sim(s,hT,k,T,out){let x=s.x,y=s.y,h=s.h,u=s.u;for(let i=0;i<=T/DT+.01;i++){out.push([x,y,h]);const h2=turnTo(h,hT,TURN*DT);let g=Math.sign(twa(h2))!==Math.sign(twa(h));h=h2;if(g)u*=.75;u+=(pol(twa(h))*k-u)*DT/3;x+=Math.sin(h*D)*u*DT;y-=Math.cos(h*D)*u*DT}return out}
function race(seed,M){const mode=M[0]==='c'?'coord':M==='solo'?'solo':'react',G=M.includes('g'),AN=M.includes('a'),HO=M.includes('h');const R=rng(seed),B=[];let cont=0,nov=0,dec=0,ops=0,tg=0;const touch={};
 for(let i=0;i<N;i++){const tk=R()<.7?1:-1;B.push({i,x:(R()-.5)*24,y:0,t0:i*GAPT+R()*5,tk,h:tk>0?205:155,u:2,k:1+(R()-.5)*.12,gy:15+R()*50,on:false,fin:null,plan:null,until:0,hT:tk>0?205:155,n:0})}
 const want=(b,t)=>{const gx=0,gy=480,dx=gx-b.x,dy=gy-b.y,a=Math.atan2(dx,dy)/D; // angolo dal sud verso est
  if(Math.abs(a)>25)return 180-a; if(Math.abs(b.x)>90&&b.tk*(b.x<0?1:-1)>0){b.tk=-b.tk;b.gy=t+30+R()*50} if(t>b.gy){b.tk=-b.tk;b.gy=t+30+R()*50} return 180+b.tk*25};
 const cede=(a,b)=>{const ta=a.h>180?1:-1,tb=b.h>180?1:-1;return ta!==tb?ta<0:(a.y<b.y)}; // mure a sinistra cede; stesse mure: sopravento (piu' a nord) cede
 for(let step=0;step<6000;step++){const t=step*.1;const act=B.filter(b=>b.on&&b.fin===null);
  for(const b of B)if(!b.on&&t>=b.t0&&act.every(o=>Math.hypot(o.x-b.x,o.y-b.y)>9)){b.on=true;b.t1=t;act.push(b)}
  const due=act.filter(b=>t>=b.until-1e-9);
  if(mode==='coord')due.sort((a,b)=>cede(a,b)-cede(b,a)||a.i-b.i);
  for(const b of due){dec++;const w=want(b,t);const near=act.filter(o=>o!==b&&Math.hypot(o.x-b.x,o.y-b.y)<(mode==='coord'?Math.min(60,2*2.7*H*.8+5):30));
   if(mode==='solo'){b.hT=w;b.until=t+1;continue}
   const c=[];const tkNow=b.h>180?1:-1;
   for(let a=8;a<=90;a+=mode==='coord'?10:5){c.push(180+tkNow*a);if(G)c.push(180-tkNow*a)} c.push(w);if(mode==='coord')c.push(b.hT);
   let best=null,bc=1e9,any=false;
   const ob=near.map(o=>mode==='coord'&&o.plan?{o,p:o.plan,off:Math.round((t-o.pt)/DT)}:{o,p:sim(o,!AN&&!o.ann?o.h:o.hT,o.k,H,[]),off:0});
   if(mode!=='coord'&&!near.some(o=>cede(b,o)||Math.hypot(o.x-b.x,o.y-b.y)<7)){b.hT=w;b.ann=false;b.until=t+.5;continue}
   for(const h of c){if(!G&&Math.sign(h-180)!==tkNow&&h!==w)continue;const p=sim(b,h,b.k,H,[]);let tc=99,mg=99;
    for(const q of ob){for(let j=0;j<p.length;j++){const z=q.p[Math.min(q.p.length-1,j+q.off)];if(j+q.off>=q.p.length)break;ops++;const g=gap(p[j],z);if(g<2+.06*j*DT){if(mode!=='coord'&&!cede(b,q.o)&&j*DT>3)break;tc=Math.min(tc,j*DT);break}}}
    const cost=(tc<99?1000-tc*20:0)+Math.abs(n180(h-w))/90+(Math.sign(h-180)!==tkNow&&Math.sign(w-180)===tkNow?.35:0)+(Math.abs(n180(h-b.hT))>12?.1:0);
    if(cost<bc){bc=cost;best={h,p,ok:tc===99}}}
   if(!best)best={h:w,p:sim(b,w,b.k,H,[]),ok:false};
   if(!best.ok)nov++;b.hT=best.h;b.ann=true;b.plan=best.p;b.pt=t;b.until=t+(mode==='react'&&!HO?2:best.ok?1:.5)}
  for(const b of act){const h2=turnTo(b.h,b.hT,TURN*.1);if((h2>180)!==(b.h>180)){b.u*=.75;tg++}b.h=h2;const gust=1+ER*Math.sin(t/7+b.i*1.7);b.u+=(pol(twa(b.h))*b.k*gust-b.u)*.1/3;b.x+=Math.sin(b.h*D)*b.u*.1;b.y-=Math.cos(b.h*D)*b.u*.1;if(b.y>450)b.fin=t-b.t1}
  for(let i=0;i<act.length;i++)for(let j=i+1;j<act.length;j++){const a=act[i],b=act[j];if(a.fin!==null||b.fin!==null)continue;const d=Math.hypot(a.x-b.x,a.y-b.y),k=a.i+'-'+b.i;if(d>8)delete touch[k];else if(!touch[k]&&d<L+1.3&&gap([a.x,a.y,a.h],[b.x,b.y,b.h])<1.2){touch[k]=1;cont++}}
 }
 const f=B.filter(b=>b.fin!==null);return{cont,nov,dec,ops,tg,arr:f.length,fin:f.reduce((a,b)=>a+b.fin,0)/f.length}}
const S=+process.argv[2]||10;
for(const m of (process.argv[6]||'solo,r,ra,rh,rg,rga,rgah,c,cg').split(',')){const t0=Date.now(),a=[];for(let s=1;s<=S;s++)a.push(race(s,m));const q=k=>a.reduce((x,y)=>x+y[k],0)/S;console.log(m.padEnd(10),'contatti',q('cont').toFixed(1),'senza scelta',(100*q('nov')/q('dec')).toFixed(1)+'%','strambate/barca',(q('tg')/N).toFixed(1),'arrivate',q('arr'),'tempo',q('fin').toFixed(1),'ops',Math.round(q('ops')/6000),'/0,1s  ms/regata',((Date.now()-t0)/S).toFixed(0))}
