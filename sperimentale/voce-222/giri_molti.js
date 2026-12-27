// Voce 222 §21 A, E8: rivale del Fiocco, due giri di penalita: sbandamento massimo con 9 guide per 12 momenti di partenza. Uso: node giri_molti.js CARTELLA_DEL_GIOCO NODI
const d=process.argv[2],M=require(d+"/sperimentale/manovre/manovre.js"),N=M(d),m=M.ELENCO.find(x=>x.id==="giri"),kn=+process.argv[3],X=[];
for(const v of M.VAR)for(let tg=0;tg<3;tg+=.25)X.push(N.corri(m,kn,true,"rivale",{...v,tg},{}));
const h=X.map(r=>r.hMax).sort((a,b)=>a-b),q=p=>h[Math.floor(p*(h.length-1))].toFixed(1);
console.log(d.split("/").pop(),kn,"nodi",X.length,"prove | mediana",q(.5),"90%",q(.9),"max",q(1),"| oltre 35:",h.filter(x=>x>35).length,"| scuffie",X.filter(r=>r.sc!==null).length);
if(kn===20)console.log("  le 9 della mappa:",M.VAR.map(v=>N.corri(m,20,true,"rivale",v,{}).hMax.toFixed(1)).join(" "));
