// quanto conta lasciar strambare / frenare chi cede in poppa: solo geometria (scafi segmenti, u da polare Fiocco)
const fs=require('fs');const src=fs.readFileSync('/home/callle/scuola-di-vela/js/rotta-dati.js','utf8');
const P=(new Function(src.replace(/^\s*import.*$/mg,'')+';return ROT_POL_F'))();
const D=Math.PI/180,L=4.7;
const u=(kn,a)=>{a=Math.abs(a);const i=P.tws.indexOf(kn);let j=P.twa.findIndex(x=>x>=a);if(j<1)j=1;if(j<0)j=P.twa.length-1;const f=(a-P.twa[j-1])/(P.twa[j]-P.twa[j-1]);return P.v[i][j-1]*(1-f)+P.v[i][j]*f};
for(const kn of[6,10,14]){let b=0,B=0;for(const a of P.twa)if(a>=120){const v=u(kn,a)*Math.cos((180-a)*D);if(v>b){b=v;B=a}}console.log(kn,'nodi: angolo VMG poppa',B,'u',u(kn,B).toFixed(2))}
let s=12345;const r=()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const nrm=a=>((a+540)%360)-180;
function dseg(a,b,c,d){const pt=(p,q,z)=>{const ex=z[0]-q[0],ey=z[1]-q[1],k=Math.max(0,Math.min(1,((p[0]-q[0])*ex+(p[1]-q[1])*ey)/(ex*ex+ey*ey)));return Math.hypot(p[0]-q[0]-ex*k,p[1]-q[1]-ey*k)};const cr=(p,q,z)=>(q[0]-p[0])*(z[1]-p[1])-(q[1]-p[1])*(z[0]-p[0]);
 if(cr(a,b,c)*cr(a,b,d)<0&&cr(c,d,a)*cr(c,d,b)<0)return 0;return Math.min(pt(a,c,d),pt(b,c,d),pt(c,a,b),pt(d,a,b))}
// b: prua h0 -> h, gira 25 gradi/s; vento da nord (twd 0). twa=-h
function sim(b,h,v,o,T){let min=1e9,dav=false,x=b.x,y=b.y,ox=o.x,oy=o.y;const dh=h-b.h;for(let t=0;t<=T;t+=.25){const hh=Math.abs(dh)<=25*t?h:b.h+Math.sign(dh)*25*t;const f=[Math.sin(hh*D),-Math.cos(hh*D)],g=[Math.sin(o.h*D),-Math.cos(o.h*D)];
 const d=dseg([x-f[0]*L/2,y-f[1]*L/2],[x+f[0]*L/2,y+f[1]*L/2],[ox-g[0]*L/2,oy-g[1]*L/2],[ox+g[0]*L/2,oy+g[1]*L/2]);
 if(d<min){min=d;const ex=x-ox-g[0]*L/2,ey=y-oy-g[1]*L/2;dav=t>0&&ex*g[0]+ey*g[1]>0&&Math.hypot(ex,ey)<3*L}
 x+=f[0]*v*.25;y+=f[1]*v*.25;ox+=g[0]*o.u*.25;oy+=g[1]*o.u*.25}return{min,dav}}

// and=poppa|bolina; divieto: 2L = regola del gioco, 1 m = solo non toccarsi (e mai davanti alla prua entro 3 L)
for(const and of['poppa','bolina'])for(const kn of[6,10,14])for(const n of[1,3,5]){let casi=0;const c={oggi2L:0,camb2L:0,oggi1L:0,camb1L:0,oggi1m:0,camb1m:0};
 const A=()=>and==='poppa'?150+r()*22:45+r()*4;
 while(casi<400){const a0=A(),b={x:0,y:0,h:a0,u:u(kn,a0)};const O=[];for(let k=0;k<n;k++){const a=A(),m=k===0?-1:(r()<.5?-1:1);let x,y;do{x=(r()*2-1)*30;y=(r()*2-1)*30}while(Math.hypot(x,y)>30||Math.hypot(x,y)<2*L);O.push({x,y,h:m<0?360-a:a,u:u(kn,a)*(0.9+r()*.2)})}
  if(sim(b,b.h,b.u,O[0],15).min>=1)continue;casi++;
  const val=(h)=>{const v=u(kn,h>180?360-h:h)*(and==='bolina'&&h>180?0.7:1);let mn=[true,true,true];for(const o of O){const d0=Math.hypot(o.x,o.y)-L,q=sim(b,h,v,o,15),dv=o.h>180&&h<180&&q.dav;[2*L,L,1].forEach((lim,i)=>{if(dv||q.min<Math.min(lim,d0-.05))mn[i]=false})}return mn};
  const S=[],G=[];if(and==='poppa'){for(let h=90;h<=172;h+=5)S.push(h);for(let h=188;h<=215;h+=5)G.push(h)}else{for(let h=45;h<=135;h+=5)S.push(h);for(let h=-50;h>=-60;h-=5)G.push(h)}
  const vs=S.map(val),vg=G.map(h=>{if(h<0){/* virata: accosta passando dal vento */const hh=h;const v=u(kn,-hh)*0.7;let mn=[true,true,true];for(const o of O){const d0=Math.hypot(o.x,o.y)-L,q=sim(b,hh,v,{...o},15);[2*L,L,1].forEach((lim,i)=>{if(q.min<Math.min(lim,d0-.05))mn[i]=false})}return mn}return val(h)});
  ['2L','1L','1m'].forEach((k,i)=>{const s1=vs.some(z=>z[i]),g1=vg.some(z=>z[i]);if(!s1)c['oggi'+k]++;if(!s1&&!g1)c['camb'+k]++})}
 console.log(and,kn,'nodi, vicine',n,Object.entries(c).map(([k,v])=>k+' '+(v/4).toFixed(0)+'%').join(' '))}
