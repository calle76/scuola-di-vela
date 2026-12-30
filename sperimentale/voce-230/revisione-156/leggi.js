const fs=require("fs"),O="/tmp/claude-1000/rev156/";
for(const v of [0,1,2]){const a=JSON.parse(fs.readFileSync(O+`tr155_${v}.json`)),b=JSON.parse(fs.readFileSync(O+`tr156_${v}.json`));
 const pre=[80*60+0,80*60+6*60*0][0]; const PRE=(20+[0,1.5,3][v])*240/ (a.length>9999?1:1); const n=Math.min(a.length,b.length);
 console.log("variante",v,"passi",a.length,b.length);
 for(let s=1;s<=Math.floor(n/240)&&s<=26;s+=1){const i=s*240-1,x=a[i],y=b[i];const seg=q=>q.slice(i-239,i+1);
  const st=(q,k)=>{const w=seg(q).map(z=>z[k]);return [Math.min(...w).toFixed(1),Math.max(...w).toFixed(1)].join("..")};
  const mf=q=>(seg(q).reduce((t,z)=>t+z[9],0)/240).toFixed(2);
  console.log(String(s).padStart(3),"s u",(x[0]*1.9438).toFixed(2),(y[0]*1.9438).toFixed(2),"| r",st(a,1),"/",st(b,1),"| heel",st(a,2),"/",st(b,2),"| barra",st(a,3),"/",st(b,3),"| flat",x[5].toFixed(2),y[5].toFixed(2),"pot",(x[15]||0).toFixed(2),"| freno medio N",mf(a),mf(b),"min/max",st(b,9),"| prua",st(b,10));}
}
