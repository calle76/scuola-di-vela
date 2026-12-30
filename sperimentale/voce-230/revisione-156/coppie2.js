// node coppie.js cartella etichetta A(=no|numero) manovre venti N seme0 uscita : N prove per casella, varianti a caso con seme (uguali per le due versioni)
const M=require("../../manovre/manovre.js"),fs=require("fs");
const [,,dir,et,A,man,venti,N,seme,out,barca="fiocco",chi="tu"]=process.argv;
const G=M(dir); if(A!=="no") G.w("FIOCCO.barca.acquaLat="+A);
const rng=s=>()=>{s=(s*16807)%2147483647;return (s-1)/2147483646};
const R=[],TGS=[];for(let n=0;n<=180;n++)if(Number.isInteger((20+n/60)*60))TGS.push(n/60);/* il passo 0 deve cadere giusto, se no C0 e u0 restano 0 */
if(TGS.length<100)throw new Error('tg '+TGS.length);
for(const id of man.split(",")){const m={...M.ELENCO.find(x=>x.id===id)}; if(process.env.LANCIO) m.lancio=+process.env.LANCIO;
 for(const kn of venti.split(",").map(Number)){const r=rng(+seme+Math.round(kn*10)); for(let i=0;i<5;i++)r();
  for(let i=0;i<+N;i++){const v={gain:15+15*r(),tg:TGS[Math.floor(TGS.length*r())],k:.85+.4*r(),ai:[18+8*r(),3+2*r(),-3+6*r()]};
   const q=G.corri(m,kn,barca==="fiocco",chi,v,{specchio:i%2}); delete q.T; if(!q.prep&&!q.u0)throw new Error('u0 zero'); R.push({id,kn,i,v,...q});}}}
fs.writeFileSync(out,JSON.stringify({et,versione:G.versione,R}));
