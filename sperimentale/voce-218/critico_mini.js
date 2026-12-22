// mini-flotta cinematica: usa le VERE cede214/cedeAvv1b/passaggio di regate.js (estratte come testo), barca = prua 25 gr/s + velocita' della polare. Non e' il motore vero.
const fs=require('fs'),J='/home/callle/scuola-di-vela/js/';
const L=fs.readFileSync(J+'regate.js','utf8').split('\n');const riga=r=>L.findIndex(x=>x.startsWith(r));
const pezzo=(a,b)=>L.slice(riga(a),riga(b)).join('\n');
let src=pezzo('  let V98 = true','  function* startTimeG').replace(/  \/\* 1\.4\.64 \(voce 210[\s\S]*$/,'')+'\n'+pezzo('  function cambiaBordo(b, ai)','  // 1.3.11 (docs/PROPOSTA-REGOLE-15-16')+'\n'+pezzo('  function cambiaBordoGuarda','  // ---- marcatura');
const VAR=process.argv[2]||'base', LATO=process.argv[3]||'poppa', TWS=+(process.argv[4]||6)*0.5144, NB=+(process.argv[5]||12), NR=+(process.argv[6]||60);
if(VAR.includes('ultima')) 0;
if(VAR.includes('gybe')){
  const k='    if (!C.length){ esci214(b);'; if(!src.includes(k)) throw 1;
  src=src.replace(k,`    if (Math.abs(norm180(twd - rotta)) > 130 && R.t - (b.tGybe ?? -1e9) > ${VAR.includes('10') ? 10 : 4} && devoA.some(o => tackOf(o) !== tackOf(b))) for (const a of ${VAR.includes('vmg') ? '[b.ang]' : '[150,155,160,165,170]'}){ const h = norm360(twd + lato * a); C.push({ h, fr: false, u: uPol(h), dev: ${VAR.includes('caro') ? 60 : 15}, gy: 1 }); }\n`+k);
  src=src.replace('    return sc.h;\n  }\n  function sim214Hold','    if (sc.gy){ R.nGy++; b.side = -b.side; b.boardT = 0; b.d214.tb = -b.d214.tb; b.d214.o = null; }\n    return sc.h;\n  }\n  function sim214Hold');
}
const D=fs.readFileSync(J+'rotta-dati.js','utf8').match(/const ROT_POL_F = (\{.*?\});/s)[1];
const pre=`const D2R=Math.PI/180,norm360=a=>((a%360)+360)%360,norm180=a=>{a=((a+180)%360+360)%360-180;return a},sgn=x=>x>0?1:x<0?-1:0,clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
let RINVIO_MAX=4,LB=4.7,RINVIO_D=9.4;let R; const windAt=()=>({twd:0,tws:${TWS}}),windOf=()=>0,tackOf=b=>sgn(norm180(0-b.S.h));const TOAST_LOG=false,V114S=true,ROT_POL_F=${D};
const ROT_TWA=[];for(let a=30;a<=180;a+=5)ROT_TWA.push(a);
function rotRiga(tws){const P=ROT_POL_F,kn=Math.max(P.tws[0],Math.min(P.tws[P.tws.length-1],tws*1.9438)),i=Math.min(P.tws.length-2,Math.floor(kn-P.tws[0])),f=kn-P.tws[i];return ROT_TWA.map(a=>{const j=(a-P.twa[0])/5;return[P.v[i][j]*(1-f)+P.v[i+1][j]*f,P.lee[i][j]*(1-f)+P.lee[i+1][j]*f]})}
const bearingTo=(s,m)=>norm360(Math.atan2(m.x-s.x,-(m.y-s.y))/D2R),guarda=()=>true,debito18=()=>null,subordinata=()=>0,espB=()=>1,mkOf=()=>null,toWF=(x,y)=>[x,-1000],k114=()=>1;let s0;
let simTime=0;
const latDi=(A,B)=>{const h=A.S.h*D2R;return(B.S.x-A.S.x)*Math.cos(h)+(B.S.y-A.S.y)*Math.sin(h)};
const lon=(A,B)=>{const h=A.S.h*D2R;return(B.S.x-A.S.x)*Math.sin(h)-(B.S.y-A.S.y)*Math.cos(h)};
function chiCede(A,B){const a=tackOf(A),c=tackOf(B);if(!!A.virando!==!!B.virando)return{cede:A.virando?A:B,regola:13};if(a!==c)return{cede:a<0?A:B,regola:10};if(lon(A,B)>LB)return{cede:A,regola:12};if(lon(A,B)<-LB)return{cede:B,regola:12};return{cede:latDi(A,B)*a>0?B:A,regola:11}}
const chiCede1516=(A,B)=>chiCede(A,B);
`;
const post=`
let seed;const rnd=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};Math.random=rnd;
const up=${LATO==='bolina'?1:0};
let tot=0,enc=0,opp=0,ok=0,nd=0,ndv=0,gy=0,dist=0,caus={},prua=0;
const ang0=vmgPoppa(${TWS});
for(let g=0;g<${NR};g++){seed=${process.argv[7]||1000}+g*7919;for(let k=0;k<10;k++)rnd();
 R={v214:true,fiocco:true,t:100,boats:[],marks:[1,1,1],nGy:0};
 for(let i=0;i<${NB};i++){let x,y;do{x=rnd()*120;y=rnd()*60}while(R.boats.some(o=>Math.hypot(o.S.x-x,o.S.y-y)<9));
  const e=rnd()<.5,ai={up:e?45+rnd()*3:49+rnd()*5,down:e?150+rnd()*5:142+rnd()*8,boardMin:e?35:25,boardMax:e?90:60,gain:18,react:5};const ang=up?ai.up:ang0+ai.down-155,side=rnd()<.5?1:-1;
  R.boats.push({S:{x,y,h:norm360(-side*ang),u:polU214(${TWS},ang)},ai,ang,side,boardT:rnd()*30,boardMax:ai.boardMin+rnd()*(ai.boardMax-ai.boardMin),leg:1,fin:null,dnf:false,cedeA:null,nd214:null,u214:null,ndCede:null})}
 const con={},inc={},dt=1/10;
 for(let n=0;n<10*120;n++){R.t+=dt;
  for(const b of ${VAR.includes('turni')?'[...R.boats].sort((p,q)=>tackOf(q)-tackOf(p))':'R.boats'}){const s=b.S,side=sgn(norm180(-s.h))||1;b.frena214=false;b.nd214=null;b.u214=null;b.boardT+=dt;
   if(b.boardT>b.boardMax)cambiaBordoGuarda(b,b.ai,0,b.ang);
   let des=-b.side*b.ang;
   if(!up){const tk=side;if(b.tackP&&tk!==b.tackP)b.tGybe=R.t;b.tackP=tk;}
   des=cede214(b,des,0,side,b.ai);b.ndCede=b.cedeA?des:null;${VAR.includes('ann')?'if(b.nd214==null)b.nd214=des;':''}
   let q=norm180(des-s.h);const st=Math.min(Math.abs(q),25*dt);const old=side;s.h=norm360(s.h+sgn(q)*st);
   const a=norm180(-s.h),sg=sgn(a);if(sg!==old&&Math.abs(a)<90){b.virando=true}if(b.virando&&Math.abs(a)>=42)b.virando=false;
   const ub=Math.abs(a)<30?0.6:polU214(${TWS},a);if(b.frena214&&s.u>1.2)s.u*=Math.exp(-dt*(1/5.9+1/2));else s.u+=(ub-s.u)*dt/4;
   s.x+=Math.sin(s.h*D2R)*s.u*dt;s.y-=Math.cos(s.h*D2R)*s.u*dt;dist+=Math.cos(a*D2R)*s.u*dt*(up?1:-1);}
  const B=R.boats;for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++){const A=B[i],Z=B[j],k=i+'-'+j,d=Math.hypot(A.S.x-Z.S.x,A.S.y-Z.S.y);
   if(inc[k]){if(d>3*LB)delete inc[k]}else if(d<2*LB&&tackOf(A)!==tackOf(Z)){inc[k]=1;enc++}
   if(d>8){delete con[k];continue}
   const h=q=>[Math.sin(q.S.h*D2R)*LB/2,-Math.cos(q.S.h*D2R)*LB/2],[ax,ay]=h(A),[zx,zy]=h(Z),m=distSeg(A.S.x-ax,A.S.y-ay,A.S.x+ax,A.S.y+ay,Z.S.x-zx,Z.S.y-zy,Z.S.x+zx,Z.S.y+zy);
   if(m<1.3){if(!con[k]){con[k]=1;tot++;const r=chiCede(A,Z);caus[r.regola]=(caus[r.regola]||0)+1;A.S.u*=.6;Z.S.u*=.6}const p=(1.35-m)/2+.02;A.S.x+=(A.S.x-Z.S.x)/d*p;A.S.y+=(A.S.y-Z.S.y)/d*p;Z.S.x-=(A.S.x-Z.S.x)/d*p;Z.S.y-=(A.S.y-Z.S.y)/d*p}}
 }
 nd+=R.n214||0;ndv+=R.n214v||0;gy+=R.nGy;
}
console.log('${VAR} ${LATO} ${process.argv[4]||6}kn barche ${NB} regate ${NR}: contatti',tot,(tot/${NR}).toFixed(2),'| incontri mure opposte',enc,'| per 100 incontri',(100*tot/enc).toFixed(1),'| regole',JSON.stringify(caus),'| decisioni senza scelta',(100*ndv/nd).toFixed(0)+'%','| strambate per cedere',gy,'| m utili per barca',(dist/${NR}/${NB}).toFixed(1),'| angolo VMG',ang0);
`;
fs.writeFileSync(__dirname+"/critico_gen_"+VAR+LATO+(process.argv[4]||6)+"_"+NB+"_"+NR+".js","(function(){"+pre+src+post+"})()");require(__dirname+"/critico_gen_"+VAR+LATO+(process.argv[4]||6)+"_"+NB+"_"+NR+".js");
