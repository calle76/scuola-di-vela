# G4: salvataggi nati con le versioni di prima (stagione finita, a meta', tappa di prova aperta, storia d'inverno risposta), aperti con quella di adesso
# Uso: python salvataggi_vecchi.py v1.4.92 v1.4.94 ... (cinque salvataggi per versione, aperti senza #collaudo)
import json,os,pathlib,subprocess,sys,tempfile
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[3]; VER=sys.argv[1:]
SEME="""(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
NASCE="""([seme, stagioni, tappe]) => { __seed(seme); setModo('carriera'); MEMORIA.setItem(LIV_KEY, 'deriva'); livello = 'deriva'; __sv.fast(0); progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, dvBenvenuto: '2026-12-01' }; tor = null; torBozza = null; stBozza = null; saveProgress(); showMenu();
  const reg = n => { const r = Array.from({ length: n }, () => ({ fin: Math.round((500 + 100 * Math.random()) * 10) / 10, pp: 0, ...(Math.random() < 0.12 ? { c: 't' } : {}) })); delete r[0].c; return r; }, el = i => document.getElementById(i);
  for (let y = 0; y <= stagioni; y++){ progress.stagione = ivnStagione(); stBozza = null; tor = null; torBozza = null; const D = progress.diario; if (D && D.nuo && D.nuo.sc === undefined){ D.nuo.sc = 1; D.nuo.u = 1; } saveProgress(); const ult = y === stagioni; let g = 0;
    while (!progress.stagione.fine && g < (ult ? tappe : 9)){ g++; tor = progress.torneo = torNuovo(progress.stagione); while (!tor.fine) torRegistra(reg(tor.av.length + 1)); tor = null; }
    if (ult && tappe < 4) { tor = progress.torneo = torNuovo(progress.stagione); torRegistra(reg(tor.av.length + 1)); saveProgress(); break; }
    if (progress.stagione.fine && progress.stagione.fine.mig) progress.stagione.fine.mig.da = 0; if (finAttesa()){ tor = progress.torneo = torNuovoFinale(); while (!tor.fine) torRegistra(reg(6)); } tor = null; torBozza = null; if (ult) break; __sv.torApri(); el('torDlg').open && el('invSi') && el('invSi').click(); el('torDlg').close(); }
  if (typeof tpNuova === 'function'){ tpNuova(); progress.tp.f = 'r2'; progress.tp.ris[0] = Array.from({ length: 24 }, (_, i) => ({ fin: 500 + i, pp: 0 })); progress.tp.sf = { r: tpPrimo(progress.tp, 1) }; progress.tp.acc = 0; }
  delete progress.torneoFine; saveProgress(); return JSON.stringify([STORE, MEMORIA.getItem(STORE), LIV_KEY, MEMORIA.getItem(LIV_KEY)]); }"""
tot=0; mal=0
with sync_playwright() as pw, tempfile.TemporaryDirectory() as td:
    br=pw.chromium.launch(); err=[]
    for v in VER:
        d=pathlib.Path(td)/v; d.mkdir(); subprocess.run(f"git -C {ROOT} archive {v} index.html js img | tar -x -C {d}",shell=True,check=True)
        for j,(st,tp) in enumerate([(1,2),(2,4),(0,1),(3,4),(1,4)]):
            c1=br.new_context(viewport={"width":1360,"height":650}); a=c1.new_page(); a.add_init_script(SEME); a.goto((d/"index.html").as_uri()+"?prova#collaudo"); a.wait_for_timeout(200)
            chiavi=json.loads(a.evaluate(NASCE,[j*31+7,st,tp])); c1.close()
            c2=br.new_context(viewport={"width":1360,"height":650}); p=c2.new_page(); e=[]; p.on("pageerror",lambda x:e.append(str(x))); p.goto((ROOT/"index.html").as_uri()+"?prova"); p.wait_for_timeout(150)
            ch=p.evaluate("() => [STORE, LIV_KEY]"); p.evaluate("([k, v, k2, v2]) => { setModo('carriera'); MEMORIA.setItem(k, v); MEMORIA.setItem(k2, v2); }",chiavi); p.goto("about:blank"); p.goto((ROOT/"index.html").as_uri()+"?prova"); p.wait_for_timeout(250)
            p.evaluate("() => { setModo('carriera'); showMenu(); }"); prima=json.loads(chiavi[1]); fin=[]
            for passo in range(4):
                if not p.evaluate("() => document.getElementById('torDlg').open"): 
                    if passo: break
                    p.click("#goTor")
                p.wait_for_timeout(60); fin.append(p.inner_text("#torBody")[:70].replace("\n"," ")); ids=p.evaluate("() => [...document.querySelectorAll('#torBody button')].filter(b => !b.disabled && b.offsetParent).map(b => b.id)")
                via=next((x for x in ("invSi","migAvanti","stCirc","stIndietro") if x in ids),None)
                if not via: break
                p.click("#"+via)
            p.evaluate("() => { if (document.getElementById('torDlg').open) document.getElementById('torDlg').close(); showMenu(); }"); tpok=None
            if p.query_selector("#goTp"): p.click("#goTp"); p.wait_for_timeout(60); tpok=p.inner_text("#torBody")[:60].replace("\n"," ")
            dopo=json.loads(p.evaluate("() => MEMORIA.getItem(STORE)")); perse=[k for k in prima if k not in dopo and k not in ("torneoFine",)]; r0=len((prima.get("diario") or {}).get("r",[])); r1=len((dopo.get("diario") or {}).get("r",[]))
            ok=not e and not perse and r0==r1 and bool(fin); tot+=1; mal+=not ok; print("OK  " if ok else "MALE",v,(st,tp),"chiavi perse",perse,"righe diario",r0,r1,"errori",e[:1],"|",fin[:3],"| tappa:",tpok,flush=True); c2.close()
    br.close()
print("salvataggi",tot,"male",mal)
