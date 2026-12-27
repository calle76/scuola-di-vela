// Voce 222 §27: virata del Fiocco e 470 misurato (F4 fig. 5-6) sulla stessa scala, secondi contati dal vento in prua. Uso: node virata_curve.js [cartella del gioco]. PV: istante del vento in prua letto dalla prua del grafico, a occhio (circa 0,3 s)
const path=require("path"),R=require("path").join(__dirname,"../.."),M=require(R+"/sperimentale/manovre/manovre.js"),N=M(path.resolve(process.argv[2]||R)),V={...M.ELENCO.find(m=>m.id==="virata"),fine:22};
const F4=JSON.parse(require("fs").readFileSync(__dirname+"/f4_velocita.json"));
const PV={"fig5 blu":1.5,"fig5 rosso":2.4,"fig5 verde":3.7,"fig6 blu":2.1,"fig6 rosso":3.1,"fig6 verde":4.3};
const at=(P,t)=>{for(let i=1;i<P.length;i++)if(P[i][0]>=t){const a=P[i-1],b=P[i];return a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0]);}return P[P.length-1][1];};
const tt=[-2,-1,0,1,2,3,4,5,6,7,8,10,12,14];
const riga=(nome,P,v0,pv)=>{const S=(a,b)=>{let s=0;for(let t=a;t<b-1e-9;t+=.1)s+=(1-at(P,t)/v0)*.1;return s;};let m=[9e9,0];for(let t=0;t<pv+4;t+=.05){const v=at(P,t);if(v<m[0]-1e-9)m=[v,t];}let t8=null;for(let t=m[1];t>=0;t-=.05)if(at(P,t)>=.8*v0){t8=t;break;}let t9=null;for(let t=m[1];t<20;t+=.1)if(at(P,t)>=.9*v0){t9=t;break;}
 console.log(nome.padEnd(22)+tt.map(t=>(100*at(P,pv+t)/v0).toFixed(0).padStart(4)).join("")+` | min ${(100*m[0]/v0).toFixed(0)}% a ${(m[1]-pv).toFixed(1)}; 90% a ${(t9-pv).toFixed(1)}; dal min ${(t9-m[1]).toFixed(1)}; persi ${S(0,pv+12).toFixed(2)} s; da 80% al min ${(m[1]-t8).toFixed(2)}`);};
console.log("s dal vento in prua   "+tt.map(t=>String(t).padStart(4)).join(""));
for(const k in F4){const P=F4[k].map(([t,v])=>[t-5,v]),q=P.filter(p=>p[0]<=0);riga("470 "+k,P,q.reduce((a,p)=>a+p[1],0)/q.length,PV[k]);}
const G={rosso:{barra:45,barraVel:14,barraTorna:50},blu:{barra:45,barraVel:35,barraTorna:50},verde:{barra:30,barraVel:8,barraTorna:50},tastiera:{}};
for(const fio of [true,false])for(const [n,g] of Object.entries(G))for(const kn of (process.argv[3]||"12.2,13.2").split(",").map(Number)){const r=N.corri({...V,...g},kn,fio,"tu",{gain:22,ai:[18,5,0],tg:0,k:1.05},{traccia:1,fine:1}),T=r.T;const i=T.findIndex(z=>z[0]>0&&z[3]>0),pv=T[i-1][0]+.05*(-T[i-1][3])/(T[i][3]-T[i-1][3]);
 riga((fio?"F ":"D ")+n+" "+kn,T.map(z=>[z[0],z[4]]),r.u0,pv);console.log("   prua".padEnd(22)+tt.map(t=>(T.find(z=>z[0]>=pv+t-1e-6)||T[T.length-1])[3].toFixed(0).padStart(4)).join("")+"   sband "+tt.map(t=>(T.find(z=>z[0]>=pv+t-1e-6)||T[T.length-1])[5].toFixed(0).padStart(4)).join(""));}
