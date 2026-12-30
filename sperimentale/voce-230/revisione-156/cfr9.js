const fs=require("fs"),O="/tmp/claude-1000/rev156/",a=JSON.parse(fs.readFileSync(O+"c155.json")),b=JSON.parse(fs.readFileSync(O+"c156.json"));
a.forEach((x,i)=>{const y=b[i];const d=["voto","sc","no","sband","sbandMax","prima","min","fine","sec","tSc"].filter(k=>x[k]!==y[k]&&(typeof x[k]!=="number"||typeof y[k]!=="number"||x.m==="giri"||Math.abs(x[k]-y[k])>=({sc:1,no:1}[k]||.3)));
 if(d.length)console.log(x.chi,x.m,x.kn,d.map(k=>k+" "+x[k]+"->"+y[k]).join("; "));});
const s=(q,k)=>q.reduce((t,x)=>t+(x[k]||0),0);console.log("caselle",a.length,"scuffie",s(a,"sc"),"->",s(b,"sc"),"non riuscite",s(a,"no"),"->",s(b,"no"));
