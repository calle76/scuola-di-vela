// node impronte.js cartella A barca : impronta sha256 di tutte le tracce fitte (non arrotondate) di 3 varianti su manovre e venti
const M=require("../../manovre/manovre.js"),h=require("crypto");
const [,,dir,A,barca,venti="4,10,16,22,30"]=process.argv,G=M(dir);if(A!=="no")G.w("FIOCCO.barca.acquaLat="+A);
const fio=barca==="fiocco",H=h.createHash("sha256");let n=0,p=0;const per={};
for(const m of M.ELENCO)for(const chi of ["tu","rivale"])if(M.fa(m,chi,fio))for(const kn of venti.split(",").map(Number))for(const v of [M.VAR[0],M.VAR[4]]){const q=G.corri(m,kn,fio,chi,v,{fine:1});const s=JSON.stringify(q);H.update(s);per[[m.id,chi,kn].join("|")]=h.createHash("md5").update((per[[m.id,chi,kn].join("|")]||"")+s).digest("hex").slice(0,8);n++;p+=q.T.length;}
console.log(G.versione,"A="+A,barca,"prove",n,"campioni",p,H.digest("hex").slice(0,24));require("fs").writeFileSync(`/tmp/claude-1000/rev156/imp_${G.versione}_${A}_${barca}.json`,JSON.stringify(per));
