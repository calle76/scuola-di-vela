# Voce 224: con piazzamenti veri, quanto spesso capita ogni esito della tappa di prova? Classifiche e sorteggi col codice del gioco (js/tappa.js), nessuna regata navigata. I rivali arrivano in ordine casuale, gli esperti un po' prima [ipotesi]; quante volte si vince la sfida e' un'ipotesi (50 e 80%).
# Uso: sorte.py FILE (uscita di misura_tappa.py)
import json, pathlib, sys
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[2]
X=[json.loads(l) for l in open(sys.argv[1]) if l.startswith('{')]
prof={"primi cinque (9 regate vere)":[5,1,4,1,2,1,1,2,1],"primi dieci (5 regate vere)":[6,3,3,6,9],"computer principiante":[r['posto'] for x in X for r in x['r']]}
JS="""([posti,N,pv,netta,seme])=>{ let s=seme; Math.random=()=>{ s=s+0x6D2B79F5|0; let t=Math.imul(s^s>>>15,1|s); t=t+Math.imul(t^t>>>7,61|t)^t; return ((t^t>>>14)>>>0)/4294967296; };
 const o={n:0,primo:0,dieci:0,sfOff:0,sfMig:0,sfPerde:0,sfNiente:0,caMig:0,saputo:0};
 for(let k=0;k<N;k++){ const t=tpNuova(); const reg=()=>{ const p=posti[Math.floor(Math.random()*posti.length)], a=t.av.map((v,i)=>[i+1,Math.random()-(v.liv==='esperti'?0.35:0)]).sort((x,y)=>x[1]-y[1]).map(x=>x[0]); a.splice(p-1,0,0); const r=[]; a.forEach((i,j)=>r[i]={fin:600+j*8,pp:0}); return r; };
  t.ris=[reg(),reg()]; o.n++; const pr=tpPrimo(t,0)===0; o.primo+=pr; o.dieci+=tpClass(t).findIndex(x=>x.i===0)<10;
  t.acc=1; const ok=Math.random()<pv; t.sf={r:tpPrimo(t,1),ok:ok?1:0,d:ok&&Math.random()<netta?12:0}; tpVoci(t); tpFine(t); const m=tpMig(t); o.saputo+=!!t.sa; o.sfOff+=t.off; o.sfMig+=m; o.sfPerde+=pr&&!m; o.sfNiente+=!t.off&&!m; t.acc=0; t.altro=0; t.off=0; o.caMig+=tpMig(t); }
 delete progress.tp; return o; }"""
with sync_playwright() as p:
    b=p.chromium.launch(); q=b.new_page(); q.goto((ROOT/"index.html").as_uri()+"?prova#collaudo"); q.wait_for_timeout(300)
    for n,P in prof.items():
        for pv in (.5,.8):
            r=q.evaluate(JS,[P,4000,pv,.5,224]); c=lambda k:round(100*r[k]/r['n'])
            print(f"{n} | vince la sfida {pv:.0%} | primo circolo {c('primo')}% dieci {c('dieci')}% || SFIDA: offerta {c('sfOff')}% migliori {c('sfMig')}% persa per la sfida {c('sfPerde')}% niente {c('sfNiente')}% || CAMPO: migliori {c('caMig')}%")
    b.close()
