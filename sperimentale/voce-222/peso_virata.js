// Voce 222 §21: virata del Fiocco, 9 prove per vento: quando parte l'equipaggio, dove arriva, da che lato si inclina la barca. Circa 30 s.
// Uso: node sperimentale/voce-222/peso_virata.js [cartella del gioco, con js/ e sperimentale/manovre/]
const fs=require("fs"),path=require("path"),DIR=path.resolve(process.argv[2]||path.join(__dirname,"../.."));
const mp=path.join(DIR,"sperimentale/manovre/manovre.js");let t=fs.readFileSync(mp,"utf8");
const a="if (o.traccia && i % 12 === 0 && t >= -3";if(t.split(a).length!==2)throw 1;
t=t.replace(a,'if (o.ogni && t >= -1) o.ogni.push({t, h:norm180(-s.h)*z, awa:(me?info:b.info).awa*z, r:s.r*z, u:s.u*KN, heel:s.heel, lato:s.latoV, hike:s.hike, jib:c.jib, sheet:c.sheet}); '+a);
const Mo=require("module"),mm=new Mo(mp);mm.filename=mp;mm.paths=[];mm._compile(t,mp);const M=mm.exports,N=M(DIR);
const med=q=>q.slice().sort((x,y)=>x-y)[q.length>>1];
for(const chi of ["tu","rivale"])for(const kn of [4,5,6,7,8,10,12,14,16,18,20]){const X=[];
 for(const v of M.VAR){const o={ogni:[]},r=N.corri(M.ELENCO[0],kn,true,chi,v,o),T=o.ogni.filter(q=>q.t>=0);
  // vento apparente passa di lato
  const s0=Math.sign(T[0].awa),ic=T.findIndex(q=>Math.sign(q.awa)===-s0&&Math.abs(q.awa)<90),c=T[ic];
  const pre=T.slice(0,ic),i0=pre.findIndex((q,i)=>Math.abs(q.awa)<12&&q.u>1.944&&Math.abs(q.r)>25&&(i===0||q.hike<pre[i-1].hike));
  // sbandamento con segno fisso: + = verso il lato sottovento VECCHIO
  const l0=T[0].lato,H=T.map(q=>q.heel*(q.lato===l0?1:-1)),im=H.reduce((m,h,i)=>Math.abs(h)>Math.abs(H[m])?i:m,0);
  X.push({ant:i0<0?null:c.t-T[i0].t,r:i0<0?0:Math.abs(T[i0].r),hk0:T[0].hike,hkc:pre[pre.length-1].hike,max:H[im],tm:T[im].t-c.t,hc:H[ic],min:r.uMin,u0:r.u0,sec:r.fatta,sc:r.sc,r12:(q=>q?Math.abs(q.r):0)(pre.find(q=>Math.abs(q.awa)<12))});}
 const g=k=>{const q=X.map(x=>x[k]).filter(x=>x!==null);return q.length?med(q):NaN};
 console.log(chi.padEnd(7),String(kn).padStart(2),"nodi | sotto 12: gira",g("r12").toFixed(0),"gr/s | parte",X.filter(x=>x.ant!==null).length+"/9, prima del vento s",g("ant").toFixed(2),"| peso inizio",g("hk0").toFixed(2),"al vento",g("hkc").toFixed(2),"| sband max (+ lato sottov. vecchio)",g("max").toFixed(1),"a s",g("tm").toFixed(2),"| peggiore",X.reduce((m,x)=>Math.abs(x.max)>Math.abs(m)?x.max:m,0).toFixed(1),"| vmin",g("min").toFixed(1),"da",g("u0").toFixed(1),"| sec",g("sec").toFixed(1),"| scuffie",X.filter(x=>x.sc!==null).length);}
