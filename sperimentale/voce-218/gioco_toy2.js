// Modellino cinematico (NON il motore vero): 22 barche da 4,7 m. Confronta guida singola tipo cede214 e regista unico.
const E=process.env;const L=4.7,D=Math.PI/180,n180=a=>((a+540)%360+360)%360-180,ACC=25;
let sd=1;const rnd=()=>{sd=sd+0x6D2B79F5|0;let t=Math.imul(sd^sd>>>15,1|sd);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const pol=[[0,.3],[30,.6],[45,2],[60,2.3],[90,2.3],[120,2.1],[150,1.8],[180,1.7]];
const U=a=>{a=Math.abs(a);for(let i=1;i<pol.length;i++)if(a<=pol[i][0]){const p=pol[i-1],q=pol[i];return p[1]+(q[1]-p[1])*(a-p[0])/(q[0]-p[0])}return 1.7};
function ds(ax,ay,h,bx,by,k){ // distanza fra segmenti lunghi L
 const H=L/2,fx=Math.sin(h*D)*H,fy=-Math.cos(h*D)*H,gx=Math.sin(k*D)*H,gy=-Math.cos(k*D)*H;
 const a=[ax-fx,ay-fy,ax+fx,ay+fy],b=[bx-gx,by-gy,bx+gx,by+gy];
 const cr=(px,py,qx,qy,rx,ry)=>(qx-px)*(ry-py)-(qy-py)*(rx-px);
 if(cr(a[0],a[1],a[2],a[3],b[0],b[1])*cr(a[0],a[1],a[2],a[3],b[2],b[3])<0&&cr(b[0],b[1],b[2],b[3],a[0],a[1])*cr(b[0],b[1],b[2],b[3],a[2],a[3])<0)return 0;
 const pt=(px,py,s)=>{const ex=s[2]-s[0],ey=s[3]-s[1];let t=((px-s[0])*ex+(py-s[1])*ey)/(L*L);t=t<0?0:t>1?1:t;return Math.hypot(px-s[0]-ex*t,py-s[1]-ey*t)};
 return Math.min(pt(a[0],a[1],b),pt(a[2],a[3],b),pt(b[0],b[1],a),pt(b[2],b[3],a))}
// vento da nord (0). rotta voluta: bordi alternati; giu' 168, su 47. corridoio largo W; altezza HH, chi esce rientra dal lato opposto se libero
let W=120,HH=200,SC;
function voluta(s){return s.giu?n180(s.side*168):n180(s.side*47)} // twa=h (vento da 0): h>0 = mure a sinistra(vento da sinistra)
function prefer(s){if(SC==='boa'){const w=s.wp<WP.length?WP[s.wp]:null;const [tx,ty]=w;const b=Math.atan2(tx+s.off-s.x,-(ty-s.y))/D;
   if(Math.abs(b)<47)return s.side*47; return b}return voluta(s)}
const WP=[[9,-3],[-16,-10],[-45,30],[-60,200]];
function avanza(s,h,dt,fr){const d=n180(h-s.h),m=ACC*dt;s.h=n180(s.h+Math.max(-m,Math.min(m,d)));const t=fr?1.0:U(s.h);s.u+=(t-s.u)*(fr?dt/5.9*1.6:dt/3);s.x+=Math.sin(s.h*D)*s.u*dt*s.k;s.y-=Math.cos(s.h*D)*s.u*dt*s.k}
function guidaStato(s){ // aggiorna bordo e boa
 if(SC==='boa'){const[tx,ty]=WP[s.wp];if(Math.hypot(tx+s.off-s.x,ty-s.y)<6&&s.wp<3)s.wp++;const b=Math.atan2(tx+s.off-s.x,-(ty-s.y))/D;if(Math.abs(b)<47&&Math.abs(s.x-(tx+s.off))>Math.abs(ty-s.y)*1.07)s.side=-Math.sign(s.x-(tx+s.off))}
 else{if(s.x>W/2)s.side=-1;if(s.x<-W/2)s.side=1}}
const mure=s=>s.h>=0?-1:1; // vento da sinistra (h>0) = mure a sinistra: cede
function cede(a,b){ if(mure(a)!==mure(b))return mure(a)<0; // regola 10
 // sopravento cede (11) altrimenti chi e' dietro (12)
 const rx=b.x-a.x,ry=b.y-a.y,al=rx*Math.sin(a.h*D)-ry*Math.cos(a.h*D);if(Math.abs(al)>L)return al>0;return a.y<b.y}
const frena=h=>{h=Math.abs(h);return h>=45&&h<=110};
// --- guida singola: 2 s di decisione, stesse mure, gli altri dritti (o verso la prua annunciata se evitano)
function singola(B,t){for(const s of B){if(s.fino>t||(E.GIOC&&s.i===0))continue;const p=prefer(s);let bis=false;const V=B.filter(o=>o!==s&&Math.hypot(o.x-s.x,o.y-s.y)<30);
  const val=(h,fr)=>{let m=1e9,tau=15;for(const o of V){const de=cede(s,o);const g=sim(s,h,fr,o,o.ann);if(g.tc!==null&&(de||g.tc<3))tau=Math.min(tau,g.tc);if(de)m=Math.min(m,g.min)}return{tau,m}};
  const v0=val(p,false);if(v0.tau>=15&&v0.m>=Math.min(2*L,1e9)){s.dec=null;s.ann=null;s.fr=false;s.fino=t+.3;continue}
  if(!V.some(o=>cede(s,o))&&v0.tau>3){s.dec=null;s.ann=null;s.fr=false;s.fino=t+.3;continue}
  let best=null;for(let k=-18;k<=18;k++){const h=n180(p+k*5);if(Math.sign(h)!==Math.sign(s.h)||Math.abs(h)<45||Math.abs(h)>172)continue;if(Math.abs(p)>100&&Math.abs(h)<90)continue;
   for(const fr of frena(h)?[false,true]:[false]){const v=val(h,fr),viet=v.m<2*L?1:0,c=viet*1000+1/Math.max(.05,v.tau)*(viet?50:1)+Math.abs(k*5)/90+(fr?.2:0)-(viet?v.m:0);if(!best||c<best.c)best={c,h,fr,viet}}}
  ST.dec++;if(best&&best.viet)ST.viet++;
  if(best){s.dec=best.h;s.ann=best.h;s.fr=best.fr;s.fino=t+2}else{s.dec=null;s.ann=null;s.fino=t+.3}}}
function sim(s,h,fr,o,ann){let ax=s.x,ay=s.y,ah=s.h,bx=o.x,by=o.y,bh=o.h,au=s.u,min=1e9,tc=null;const ho=ann==null?o.h:ann,uh=Math.max(1.2,U(h));
 for(let t=0;t<=15;t+=.25){const d=Math.abs(ax-bx)+Math.abs(ay-by);if(d<40){const g=ds(ax,ay,ah,bx,by,bh);if(g<1.5&&tc===null)tc=t;if(g<min)min=g;}
  const m=ACC*.25,q=n180(h-ah);ah=n180(ah+Math.max(-m,Math.min(m,q)));const q2=n180(ho-bh);bh=n180(bh+Math.max(-m,Math.min(m,q2)));au=fr?Math.max(1.2,s.u*Math.exp(-t/5.9)):uh;
  ax+=Math.sin(ah*D)*au*.25;ay-=Math.cos(ah*D)*au*.25;bx+=Math.sin(bh*D)*o.u*.25;by-=Math.cos(bh*D)*o.u*.25}return{min,tc}}
// --- regista: tracce campionate ogni 0,5 s per 12 s; mossa = [scarto, durata, frena, cambio mure]
const N=24,TS=.5;const MO=[[0,0,0,0]];for(const d of[15,30,50,75])for(const g of[-1,1])for(const T of[3,7])MO.push([g*d,T,0,0]);MO.push([0,4,1,0],[0,8,1,0],[20,6,1,0],[-20,6,1,0],[0,0,0,1]);if(E.NOVIR)MO.pop();
function dritta(s){const X=new Float64Array(3*N);for(let i=0;i<N;i++){X[3*i]=s.x+Math.sin(s.h*D)*s.u*i*TS;X[3*i+1]=s.y-Math.cos(s.h*D)*s.u*i*TS;X[3*i+2]=s.h}return X}
function traccia(s,m,el){if(E.GIOC&&s.i===0)return dritta(s);const c={x:s.x,y:s.y,h:s.h,u:s.u,k:1,side:s.side,giu:s.giu,wp:s.wp,off:s.off};const X=new Float64Array(3*N);if(m[3])c.side=-c.side;
 for(let i=0;i<N;i++){X[3*i]=c.x;X[3*i+1]=c.y;X[3*i+2]=c.h;const t=i*TS+el;if(!m[3]&&!E.DRITTA)guidaStato(c);for(let j=0;j<2;j++){const c0=comando(c,m,t);if(c0.no&&i===0)return null;avanza(c,c0.h,TS/2,c0.fr)}}return X}
function comando(c,m,t){let h=prefer(c),fr=false,no=false;if(t<m[1]){const s=Math.sign(h)||1;let a=Math.abs(h)+m[0];if(m[2]&&!frena(a))no=true;fr=!!m[2];if(a<45||a>172){if(m[0]&&(a<41||a>180))no=true;a=Math.max(45,Math.min(172,a))}h=s*a}return{h,fr,no}}
const PC=new Float64Array(N);for(let i=0;i<N;i++)PC[i]=1-i/N*.7;
function urto(X,Y){let c=0;for(let i=0;i<N;i++){const dx=X[3*i]-Y[3*i],dy=X[3*i+1]-Y[3*i+1];if(dx*dx+dy*dy>70)continue;const g=ds(X[3*i],X[3*i+1],X[3*i+2],Y[3*i],Y[3*i+1],Y[3*i+2]);if(g<MARG)c+=PC[i]*(g<1.3?1000:60*(MARG-g))}return c}
let MARG=3;
function regista(B,t){const t0=process.hrtime.bigint();
 for(const s of B){if(s.m[3]&&t>=s.tm+.01){s.m=MO[0]}if(t-s.tm>=s.m[1]&&s.m!==MO[0])s.m=MO[0];s.X=traccia(s,s.m,t-s.tm)||traccia(s,MO[0],0)}
 const vic=new Map(B.map(s=>[s,B.filter(o=>o!==s&&Math.hypot(o.x-s.x,o.y-s.y)<45)]));
 const conf=s=>{let c=0;for(const o of vic.get(s))c+=urto(s.X,o.X);return c};
 for(let g=0;g<3;g++){const S=B.filter(s=>{s.cf=conf(s);return s.cf>20});if(!S.length)break;
  // prima chi deve cedere a piu' vicine in conflitto
  for(const s of S)s.pr=vic.get(s).reduce((a,o)=>a+(urto(s.X,o.X)>20?(cede(s,o)?1:-1):0),0);S.sort((a,b)=>b.pr-a.pr||a.i-b.i);
  let mosso=false;for(const s of S){const w=s.pr>=0?1:5;const cc=(m)=>(Math.abs(m[0])/90*Math.max(m[1],0)*4+(m[2]?m[1]*1.5:0)+(m[3]?30:0))*w+(m!==s.m&&t-s.tm<2?25:0);
   s.cf=conf(s);if(s.cf<20||(E.FERMI&&s.pr<0)||(E.GIOC&&s.i===0))continue;let best=s.cf+cc(s.m)-1,bm=null,bX=null;
   for(const m of MO){if(m===s.m)continue;const X=traccia(s,m,0);if(!X)continue;let c=cc(m);for(const o of vic.get(s)){c+=urto(X,o.X);if(c>=best)break}if(c<best){best=c;bm=m;bX=X}}
   if(bm){if(bm[3]){s.side=-s.side;s.m=MO[0];s.tm=t;s.X=bX;s.vir=t}else{s.m=bm;s.tm=t;s.X=bX}ST.cam++;mosso=true}}
  if(!mosso)break}
 let r=0;for(const s of B)if(conf(s)>=300)r++;ST.irr+=r;ST.dec++;const ms=Number(process.hrtime.bigint()-t0)/1e6;ST.ms+=ms;ST.max=Math.max(ST.max,ms)}
let ST;
function corri(sc,modo,seme,rum){SC=sc;sd=seme;const B=[];for(let i=0;i<22;i++){let s;let k=0;do{s={i,x:(rnd()-.5)*W,y:(rnd()-.5)*HH,giu:sc==='bolina'?false:sc==='poppa'?true:rnd()<.5,side:rnd()<.5?1:-1,u:1.7,k:.96+rnd()*.08,m:MO[0],tm:0,fino:0,wp:0,off:(rnd()-.5)*3};if(sc==='boa'){s.x=(rnd()-.5)*160;s.y=40+rnd()*200;s.giu=false}}while(B.some(o=>Math.hypot(o.x-s.x,o.y-s.y)<14)&&++k<500);s.h=prefer(s);B.push(s)}
 const T=sc==='boa'?200:300;let cg=0,cont=0,att=new Set(),strada=0,noise=B.map(()=>0),gir=0;const dt=.1;
 for(let n=0;n*dt<T;n++){const t=n*dt;for(const s of B)if(sc!=='boa'||s.wp<3){if(!s.vir||t-s.vir>12||sc==='boa')guidaStato(s)}
  if(modo==='singola')singola(B,t);else if(modo==='regista'&&n%5===0)regista(B,t);
  B.forEach((s,i)=>{let h,fr=false;if(modo==='singola'&&s.dec!=null){h=s.dec;fr=s.fr}else if(modo==='regista'){const c=comando(s,s.m,t-s.tm);h=c.h;fr=c.fr}else h=prefer(s);
   noise[i]+=(-noise[i]*.3+(rnd()-.5)*rum)*dt*3;const y0=s.y,h0=s.h;avanza(s,n180(h+noise[i]),dt,fr);gir+=Math.abs(n180(s.h-h0));if(sc!=='boa'){strada+=s.giu?s.y-y0:y0-s.y}else if(s.wp>=2&&!s.tg){s.tg=t;strada+=1}
   if(sc!=='boa'&&Math.abs(s.y)>HH/2){const y=-Math.sign(s.y)*(HH/2-.5);if(!B.some(o=>o!==s&&Math.hypot(o.x-s.x,o.y-y)<18)){s.y=y;if(modo==='regista')s.m=MO[0];s.dec=null;s.fino=0}}});
  for(let i=0;i<22;i++)for(let j=i+1;j<22;j++){const a=B[i],b=B[j],k=i*100+j;if(Math.abs(a.x-b.x)>9||Math.abs(a.y-b.y)>9){att.delete(k);continue}const g=ds(a.x,a.y,a.h,b.x,b.y,b.h);if(g<1.1){if(!att.has(k)){att.add(k);if(E.GIOC&&i===0)cg++;else cont++}}else if(g>2)att.delete(k)}}
 return{cg,cont,strada,gir}}
module.exports={corri};
if(require.main===module){const S=+process.argv[2]||8;for(const sc of['poppa','bolina','misto','boa'])for(const modo of(E.MODI||'niente,singola,regista').split(',')){ST={dec:0,viet:0,cam:0,irr:0,ms:0,max:0};let c=0,q=0,g=0,cg=0;const T0=Date.now();for(let s=1;s<=S;s++){const r=corri(sc,modo,s*7919,+(E.RUM||20));cg+=r.cg;c+=r.cont;q+=r.strada;g+=r.gir}
 console.log(sc,modo,E.GIOC?'col giocatore '+(cg/S).toFixed(1):'','contatti/corsa',(c/S).toFixed(1),'strada',(q/S).toFixed(0),'gradi girati',(g/S/22).toFixed(0),modo==='singola'?'vietate '+(100*ST.viet/ST.dec).toFixed(0)+'%':modo==='regista'?`ms/giro ${(ST.ms/ST.dec).toFixed(2)} max ${ST.max.toFixed(1)} irrisolte ${(ST.irr/ST.dec).toFixed(2)}`:'',(Date.now()-T0)+'ms')}}
