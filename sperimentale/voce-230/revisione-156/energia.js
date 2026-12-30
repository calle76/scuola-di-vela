// barra che oscilla attorno a una rotta: velocita' media e lavoro del termine, A=0 e A=100, stessa pagina 1.5.6
const M=require("../../manovre/manovre.js");
const G=M("/tmp/claude-1000/nuova156"),part=+process.argv[2];
const f=G.w(`(A,kn,twa,amp,T,u0)=>{FIOCCO.barca.acquaLat=A; const S={x:0,y:0,h:norm360(-twa),u:u0,vl:0,r:0,heel:0,heelRate:0,hike:.3,boomSide:-1,boom:0,fiocco:true,farfalla:true,capsized:false},C={sheet:.5,tiller:0,jib:.3},E={twd:0,tws:kn/KN};
 let info=passoBarca(S,C,E,0),W=0,Wp=0,D=0,vm=0,n=0,rm=0,dm=0; const dt=1/240,TE=BOAT.TE;
 for(let i=0;i<45*240;i++){const t=i*dt; if(i%4===0){const aA=Math.abs(info.awa); const tgt=Math.max(0,Math.min(1,(bomaAuto(aA,S)-BOAT.minBoom)/(BOAT.maxBoom-BOAT.minBoom))); C.sheet+=Math.max(-.27/60,Math.min(.27/60,tgt-C.sheet)); C.jib=fioccoAuto(aA,S); const d=norm180(S.h+twa); C.tiller=Math.max(-1,Math.min(1,(d/25+S.r*.02)*(S.u<-.1?-1:1)+(t>15?amp*Math.sin(2*Math.PI*(t-15)/T):0)));if(t>20)dm=Math.max(dm,Math.abs(d));}
  const u=S.u,r=S.r; info=passoBarca(S,C,E,dt); const sg=info.awa>=0?1:-1,vL=(info.side+275*u*r*D2R*sg)*Math.abs(u)/(Math.PI*.5*BOAT.rhoW*TE*TE*(u*u+rif84(u))),fa=A*vL*r*D2R*sg;
  if(!Number.isFinite(S.u))return{err:1}; if(scuffiaOra(S))return{sc:t}; if(t>20){n++;D+=S.u;W-=fa*u*dt;Wp+=Math.max(0,-fa*u*dt);vm+=S.u*Math.cos(norm180(-S.h)*D2R);rm=Math.max(rm,Math.abs(S.r));}}
 return {u:D/n*KN,vmg:vm/n*KN,W:W,Wp,rm,dm};}`);
let righe=[];
for(const kn of part?[4,16]:[10,20])for(const twa of [45,60,90,135,170])for(const amp of [0,.03,.1,.3,.7])for(const T of [.6,1.2,2.5,5]){if(!amp&&T!==.6)continue;const a=f(0,kn,twa,amp,T,1.5),b=f(100,kn,twa,amp,T,1.5);righe.push({kn,twa,amp,T,a,b});}
const ok=righe.filter(r=>r.a.u!==undefined&&r.b.u!==undefined);
console.log("prove",righe.length,"valide",ok.length,"scuffie A0",righe.filter(r=>r.a.sc!==undefined).length,"A100",righe.filter(r=>r.b.sc!==undefined).length);
const s=ok.map(r=>({...r,du:r.b.u-r.a.u,dv:Math.abs(r.b.vmg)-Math.abs(r.a.vmg)})).sort((x,y)=>y.du-x.du);
const p=r=>console.log(r.kn,r.twa,"amp",r.amp,"T",r.T,"rmax",r.b.rm.toFixed(1),"scarto rotta",r.b.dm.toFixed(0),"u",r.a.u.toFixed(3),"->",r.b.u.toFixed(3),"du",r.du.toFixed(4),"dVMG",r.dv.toFixed(4),"lavoro J",r.b.W.toFixed(1),"di cui +",r.b.Wp.toFixed(1));
console.log("piu' guadagno");s.slice(0,8).forEach(p);console.log("piu' perdita");s.slice(-4).forEach(p);
console.log("lavoro netto positivo:",ok.filter(r=>r.b.W>0.5).length,"massimo:");ok.map(r=>({...r,du:r.b.u-r.a.u,dv:Math.abs(r.b.vmg)-Math.abs(r.a.vmg)})).sort((x,y)=>y.b.W-x.b.W).slice(0,5).forEach(p);
// chi agita guadagna rispetto a barra ferma?
for(const [n,k] of [["A0","a"],["A100","b"]]){const g=ok.filter(r=>r.amp).map(r=>{const z=ok.find(q=>q.kn===r.kn&&q.twa===r.twa&&!q.amp);return z?{r,g:r[k].u-z[k].u}:null}).filter(Boolean).sort((x,y)=>y.g-x.g);console.log(n,"agitando rispetto a barra ferma: guadagni >0,02 nodi",g.filter(q=>q.g>.02).length,"su",g.length,"massimo",g.slice(0,3).map(q=>`${q.g.toFixed(3)} (${q.r.kn} n, ${q.r.twa}, amp ${q.r.amp}, T ${q.r.T})`).join("; "));}
