const M=require("../../manovre/manovre.js");
const [,,dir,out,parte]=process.argv,G=M(dir),L=[["virata","tu"],["virata","rivale"],["virata-raf","tu"],["virata-raf","rivale"],["raf-trav","tu"],["raf-trav","rivale"],["raf-trav-f","tu"],["mollate","tu"],["poggiata","tu"],["poggiata","rivale"],["raf-bolina","tu"],["raf-bolina","rivale"],["raf-bolina-f","tu"],["parte-bolina","tu"],["parte-bolina","rivale"],["giri","rivale"]];
const X=[];for(const [id,chi] of L)for(const kn of M.VENTI)if(id==="giri"||kn>=14)X.push(G.casella(M.ELENCO.find(m=>m.id===id),kn,true,chi,9,false));
require("fs").writeFileSync(out,JSON.stringify(X));
