// Voce 222 §21: Fiocco, quanto frena un rivale che lascia tutto, con le mani di oggi e con quelle lente (B, C, D). Uso: node sperimentale/voce-222/frena_mani.js NODI
const fs=require("fs"),J=p=>fs.readFileSync(require("path").join(__dirname,"../../js",p),"utf8");
const M=new Function(J("motore.js")+J("fiocco.js")+"\nreturn {stepFiocco,fioccoAuto,BOAT,norm180};")(),KN=1.943844,dt=1/60,kn=+process.argv[2],cl=(x,a,b)=>Math.max(a,Math.min(b,x));
const reg=A=>cl((Math.max(M.BOAT.minBoom,A-17)-M.BOAT.minBoom)/(M.BOAT.maxBoom-M.BOAT.minBoom),0,1);
const V={oggi:[0,"scotta"],"B: mani lente, fiocco dopo la randa":[1,"scotta"],"C: mani lente, fiocco mollato subito":[1,"subito"],"D: mani lente, fiocco lento insieme":[1,"lento"]};
for(const twa of [45,60,90,120])for(const [n,[lente,f]] of Object.entries(V)){
 const S={x:0,y:0,h:twa,u:1.5,vl:0,r:0,fiocco:true,farfalla:true},C={sheet:.3,tiller:0,jib:.3},E={twd:0,tws:kn/KN};let info={awa:-twa},v0,x0,y0,v3,m=0,t12=null,m12=null,tj=null,px,py;
 for(let i=-40*60;i<20*60;i++){const t=i/60,fr=i>=0;if(i===0){v0=S.u;px=S.x;py=S.y;}
  const a=fr?1:reg(Math.abs(info.awa)),d=(a-C.sheet)*Math.min(1,dt*3);C.sheet+=lente?cl(d,-.27*dt,.27*dt):d;
  const au=M.fioccoAuto(Math.abs(info.awa),S);
  if(f==="scotta")C.jib=C.sheet>.9?1:au;else if(f==="subito")C.jib=fr?1:au;else C.jib=fr?Math.min(1,C.jib+.27*dt):au;
  C.tiller=cl(M.norm180(S.h-twa)/18+S.r*.02,-1,1);for(let k=0;k<3;k++)info=M.stepFiocco(S,C,E,dt/3);
  if(fr){m+=Math.hypot(S.x-px,S.y-py);px=S.x;py=S.y;if(tj===null&&C.jib>=1)tj=t;if(v3===undefined&&t>=3)v3=S.u;if(t12===null&&S.u<1.2){t12=t;m12=m;}}}
 console.log(`${String(kn).padStart(2)} nodi ${String(twa).padStart(3)} gradi | ${n.padEnd(38)} | da ${(v0).toFixed(2)} m/s, persi in 3 s ${(v0-v3).toFixed(2)} | fiocco tutto mollato a ${tj===null?"mai":tj.toFixed(1)+" s"} | sotto 1,2 m/s dopo ${t12===null?"mai in 20 s":t12.toFixed(1)+" s, "+m12.toFixed(1)+" m"}`);}
