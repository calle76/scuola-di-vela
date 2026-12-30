// 1.5.6: la stessa manovra con e senza drawBoat() a ogni passo: la traccia deve essere identica al bit, e la farfalla deve essersi mossa davvero
const M=require("../../manovre/manovre.js"),h=require("crypto"),G=M("/tmp/claude-1000/nuova156");
globalThis.__dis=false;globalThis.__n=0;globalThis.__mezzo=0;globalThis.__err={};
G.w(`(()=>{const P=simulate;simulate=function(dt,st){const o=P(dt,st);if(__dis){try{drawBoat();__n++;if(S.farfV>0&&S.farfV<1)__mezzo++;}catch(e){__err[e.message]=(__err[e.message]||0)+1;}}simTime+=dt;return o;};})()`);
for(const id of ["farfalla-metti","farfalla-togli","strambata-farf","virata","raf-trav-f"])for(const kn of [8,16,22]){const m=M.ELENCO.find(x=>x.id===id),R=[false,true].map(d=>{__dis=d;__mezzo=0;__n=0;const q=G.corri(m,kn,true,"tu",M.VAR[1],{fine:1});return [h.createHash("md5").update(JSON.stringify(q)).digest("hex").slice(0,10),q.T.length,__n,__mezzo];});
console.log(id,kn,R[0][0]===R[1][0]?"identica":"DIVERSA","campioni",R[0][1],"disegni",R[1][2],"a meta' farfalla",R[1][3]);}
console.log("errori",JSON.stringify(__err),"simTime",G.w("simTime"));
