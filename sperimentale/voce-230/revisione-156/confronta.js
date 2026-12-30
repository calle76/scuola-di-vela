const fs=require("fs"),[a,b]=process.argv.slice(2,4).map(f=>JSON.parse(fs.readFileSync(f)));
const k=x=>x.id+"|"+x.kn,ks=[...new Set(a.R.map(k))],med=q=>{q=q.filter(x=>x!=null).sort((x,y)=>x-y);return q.length?q[q.length>>1].toFixed(2):"-"},mean=q=>{q=q.filter(x=>x!=null);return q.length?(q.reduce((x,y)=>x+y,0)/q.length).toFixed(2):"-"};
console.log(a.et,"->",b.et);
for(const c of ks){const A=a.R.filter(x=>k(x)===c),B=b.R.filter(x=>k(x)===c),s=X=>X.filter(x=>x.sc!==null&&!x.prep).length,p=X=>X.filter(x=>x.prep).length;
 let so=0,sn=0;A.forEach((x,i)=>{const y=B[i];if(x.sc!==null&&y.sc===null)so++;if(x.sc===null&&y.sc!==null)sn++;});
 const f=(X,g)=>g(X); const col=(n,q)=>`${n} ${med(A.map(q))}->${med(B.map(q))} (media ${mean(A.map(q))}->${mean(B.map(q))})`;
 console.log(c.padEnd(16),"n",A.length,"scuffie",s(A),"->",s(B),`[solo prima ${so}, solo dopo ${sn}]`,"in prep",p(A),"->",p(B),"|",col("sband",x=>x.hMax),"|",col("u0",x=>x.u0),"|",col("fine",x=>x.sc===null?x.uFine:null),"|",col("tSc",x=>x.sc),"| fatta",A.filter(x=>x.fatta!==null).length,"->",B.filter(x=>x.fatta!==null).length,col("sec",x=>x.fatta));}
