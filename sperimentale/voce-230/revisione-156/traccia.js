// traccia passo per passo: raf-trav-f a kn nodi, variante 0; registra u,r,heel,tiller,awa,flat,drive,side, freno ricalcolato
const M=require("../../manovre/manovre.js"),fs=require("fs");
const [,,dir,et,A,kn,vi,out,id="raf-trav-f"]=process.argv;
const G=M(dir); if(A!=="no") G.w("FIOCCO.barca.acquaLat="+A);
globalThis.__tr=[];
G.w(`(()=>{const P=stepFiocco; stepFiocco=function(S,C,E,dt){const u=S.u,r=S.r,h=S.h,vl=S.vl; const o=P(S,C,E,dt); if(dt>0){const sg=o.awa>=0?1:-1,te=1; const TE=BOAT.TE, latD=o.side+275*u*r*D2R*sg, vL=latD*Math.abs(u)/(Math.PI*.5*BOAT.rhoW*TE*TE*(u*u+rif84(u))), fA=100*vL*r*D2R*sg;
 __tr.push([u,r,S.heel,C.tiller,o.awa,S.flat,o.drive,o.side,vL,fA,norm180(-h),E.tws,C.sheet,S.boom,C.jib,S.pot,vl,S.hike]);} return o;};})()`);
const m=M.ELENCO.find(x=>x.id===id),q=G.corri(m,+kn,true,"tu",M.VAR[+vi],{});
delete q.T;console.log(et,JSON.stringify(q),__tr.length);fs.writeFileSync(out,JSON.stringify(__tr));
