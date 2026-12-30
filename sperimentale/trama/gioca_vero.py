# Revisione degli avvenimenti: carriere intere nel gioco vero (?prova), premendo i pulsanti che vede chi gioca; le regate le corre un pilota automatico (#collaudo).
# Scrive ogni finestra letta (la storia come la legge il giocatore) e controlla: errori di pagina, finestre senza uscita, pixel di troppo a 1360x650, pagina ricaricata (stesso salvataggio, stessa finestra).
# Uso: python gioca_vero.py --semi A-B   oppure   python gioca_vero.py seme si|no|caso forte|debole [stagioni=4] > racconto.txt      LASCIA=1 lascia una stagione a meta'; RITIRO=0.1 quanto spesso si ritira da una tappa; FOTO=cartella
import json, os, pathlib, random, sys, time
from playwright.sync_api import sync_playwright
if "--semi" in sys.argv: # su GitHub (misura.yml): un seme per carriera; da lui escono risposte, forza, stagione lasciata, ritiri
    import subprocess
    a, b = map(int, sys.argv[sys.argv.index("--semi") + 1].split("-"))
    male = 0
    for s in range(a, b + 1):
        e = dict(os.environ, LASCIA="1" if s % 6 == 5 else "0", RITIRO="0.15" if s % 6 == 4 else "0"); print(f"@@@ {s} {['si', 'no', 'caso'][s % 3]} {['forte', 'debole'][s // 3 % 2]} lascia {e['LASCIA']} ritiro {e['RITIRO']}", flush=True)
        r = subprocess.run([sys.executable, __file__, str(s), ["si", "no", "caso"][s % 3], ["forte", "debole"][s // 3 % 2], "4"], env=e, stderr=subprocess.STDOUT); male += r.returncode != 0; print(f"@@@ fine {s} uscita {r.returncode}", flush=True)
    sys.exit(1 if male else 0)
ROOT = pathlib.Path(__file__).resolve().parents[2]; seme, modo, forza = int(sys.argv[1]), sys.argv[2], sys.argv[3]; STAG = int(sys.argv[4]) if len(sys.argv) > 4 else 4
LASCIA = os.environ.get("LASCIA") == "1"; RITIRO = float(os.environ.get("RITIRO", 0)); FOTO = os.environ.get("FOTO"); BR = os.environ.get("BROWSER", "chromium"); rnd = random.Random(seme)
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
CORRI = """liv => { const sv = __sv, dt = 1 / 60, me = R.boats[0]; let cap = 0; if (liv === 'forte' && !me.ai) Object.assign(me, { ai: aiParams('esperti'), side: 1, boardT: 0, boardMax: 40, rOff: 1, char: 'normale', startX: toWF(S.x, S.y)[0] * 0.5, capW: 0 });
  const t0 = R.t; while (me.fin === null && !me.dnf && R.t < 1800){ sv.pilota(dt); sv.run(dt, 1); } sv.run(dt, 1); return { t: Math.round(R.t - t0), fin: me.fin, dnf: !!me.dnf, tp: tor && tor.tp, testo: document.getElementById('rDoneText').innerText, n: R.boats.length }; }"""
ECC = "() => { const b = document.getElementById('torBody'), d = document.getElementById('torDlg'); return Math.max(b.scrollHeight - b.clientHeight, d.scrollHeight - d.clientHeight, b.scrollWidth - b.clientWidth, Math.ceil(d.getBoundingClientRect().height) - 650); }"
STATO = "() => ({ dlg: document.getElementById('torDlg').open, mode, testo: document.getElementById('torDlg').open ? document.getElementById('torBody').innerText : '', bot: [...document.querySelectorAll('#torBody button')].filter(b => !b.disabled && b.offsetParent).map(b => b.id), st: progress.stagione ? { fine: !!progress.stagione.fine, dia: progress.stagione.dia || 0, fatte: progress.stagione.tappe.filter(stFatta).length } : null, tor: !!progress.torneo, corsa: !!(R && R.phase !== 'done' && mode === 'race'), rTor: !document.getElementById('rTor').hidden && mode === 'race' })"
SALVA = "() => MEMORIA.getItem(STORE)"
SCELTE = [("nuoSi", "nuoNo"), ("sfSi", "sfNo"), ("fioSi", "fioNo"), ("cmpSi", "cmpNo"), ("lamSi", "lamNo"), ("benSi", "benNo"), ("cenSi", "cenNo"), ("lafSi", "lafNo"), ("ivtSi", "ivtNo"), ("rivSi", "rivNo"), ("gioSi", "gioNo"), ("grpSi", "grpNo"), ("spoSi", "spoNo"), ("migSi", "migNo"), ("invSi", "invNo")] # dalla 1.5.1 la sfida e la prova del Fiocco (js/conti.js), dalla 1.5.2 il campo (js/posti.js), dalla 1.5.4 le storie (js/storie.js)
MIG = "() => { const S = progress.stagione, m = migDi(), cl = stClassifica(S), n = S.tappe.filter(stFatta).length, att = [0, 1, 2].map(c => cl.find(x => nuoCir(x.id) === c).id), a = sfAltro(S); return [n, m.p[0] === '*' ? 1 : 0, JSON.stringify(m.p) === JSON.stringify(att) ? 1 : a && att[0] === '*' && m.p[0] !== '*' ? 2 : 0]; }"
esito = {"migliori": {}, "campo": [], "scelte": [], "ricaricate": 0, "ricarica_diversa": [], "eccesso": 0, "eccesso_dove": "", "bloccate": [], "regate": 0, "finestre": 0, "errori": [], "stagioni": 0}
def dice(*x): print(*x, flush=True)
with sync_playwright() as pw:
    br = getattr(pw, BR).launch(); ctx = br.new_context(viewport={"width": 1360, "height": 650}); ctx.add_init_script(SEME); ctx.set_default_timeout(45000); pg = ctx.new_page()
    pg.on("pageerror", lambda e: esito["errori"].append(str(e))); pg.on("dialog", lambda d: d.accept()); url = (ROOT / "index.html").as_uri() + "?prova#collaudo"
    pg.goto(url); pg.wait_for_timeout(200)
    pg.evaluate("s => { __seed(s); setModo('carriera'); MEMORIA.setItem(LIV_KEY, 'deriva'); livello = 'deriva'; __sv.fast(0); progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, dvBenvenuto: '2026-12-01' }; tor = null; torBozza = null; stBozza = null; saveProgress(); showMenu(); }", seme)
    letta = ""; iniziate = 0; lasciata = False; fermo = 0; t0 = time.time(); prima = None
    for passo in range(900):
        s = pg.evaluate(STATO); chiave = json.dumps([s["testo"], s["mode"], s["corsa"], s["rTor"]]); fermo = fermo + 1 if chiave == prima else 0; prima = chiave
        if fermo > 4: esito["bloccate"].append(s["testo"][:200] or s["mode"]); break
        if s["mode"] == "race" and not s["dlg"]:
            if s["corsa"]:
                r = pg.evaluate(CORRI, forza); esito["regate"] += 1; dice(f"   [regata {'di ' + str(r['n']) if r['tp'] is None else r['tp']}] {r['testo']}")
            pg.evaluate("() => { __seed(%d); }" % rnd.randrange(1 << 30)); pg.click("#finTor"); continue
        if not s["dlg"]:
            if iniziate >= STAG and s["st"] and s["st"]["fine"] and not s["tor"] and pg.evaluate("() => ivnChiusa(progress.stagione)"): break
            u = pg.evaluate("() => { const b = document.getElementById('goUsu'); return b ? b.innerText.replace(/\\s+/g, ' ') : ''; }")
            if u and u != letta: dice("   [menu] " + u); letta = u
            pg.click("#goTor"); continue
        esito["finestre"] += 1; e = pg.evaluate(ECC)
        if e > esito["eccesso"]: esito["eccesso"] = e; esito["eccesso_dove"] = s["testo"][:120]
        dice("\n".join("| " + x for x in s["testo"].split("\n") if x.strip()) + "\n|----")
        if FOTO: pg.screenshot(path=f"{FOTO}/{seme}-{passo:03d}.png")
        if rnd.random() < 0.12: # pagina ricaricata con la finestra aperta: stesso salvataggio, e da «Torneo» si torna a una finestra che esiste
            a = pg.evaluate(SALVA); pg.reload(); pg.wait_for_timeout(150); b = pg.evaluate(SALVA); esito["ricaricate"] += 1; pg.evaluate("s => { __seed(s); __sv.fast(0); }", rnd.randrange(1 << 30))
            if a != b: esito["ricarica_diversa"].append(s["testo"][:80])
            dice("   [pagina ricaricata]"); prima = None; continue
        if "migSi" in s["bot"] or "migAvanti" in s["bot"]: esito["migliori"][str(iniziate)] = pg.evaluate(MIG) # P1: dopo quante tappe, se tocca a te, se va chi deve (2: il Faro manda un altro)
        b = s["bot"]; scelta = next((c for c in SCELTE if c[0] in b), None)
        if scelta:
            q = scelta[0 if modo == "si" or modo == "caso" and rnd.random() < 0.5 else 1]; esito["scelte"].append([iniziate, q, s["st"]["fatte"] if s["st"] and not s["st"]["fine"] else -1]); dice(f"   >>> {q}"); pg.click("#" + q); continue
        if LASCIA and not lasciata and iniziate == 2 and s["st"] and s["st"]["fatte"] == 2 and "stCirc" in b and "stLascia" not in b: pg.click("#stCirc"); continue
        if LASCIA and not lasciata and "stLascia" in b and iniziate == 2: lasciata = True; dice("   >>> lascio la stagione"); pg.click("#stLascia"); continue
        if RITIRO and "torRit" in b and rnd.random() < RITIRO: dice("   >>> mi ritiro dalla tappa"); pg.click("#torRit"); continue
        if "stInizia" in b:
            if iniziate >= STAG and not lasciata or iniziate > STAG: break
            iniziate += 1; dice(f"\n######## STAGIONE {iniziate}"); pg.click("#stInizia"); continue
        if "cmpGo" in b: # il campo: i tempi in «Risalire il vento» sono scritti a caso, la prova non si naviga
            pg.click("#cmpGo"); esito["campo"].append(pg.evaluate("([f, n]) => { for (let i = 0; i < n; i++) tpProvaFatta(MISSIONS[2].bands[0] * f, false); tpTorna(); const t = progress.stagione.tappe[progress.torneo.st].po; return [t.lato, t.v]; }", [rnd.uniform(0.9, 1.6), rnd.choice([1, 2])])); continue
        via = next((x for x in ("migVai", "nuoGo", "sfGo", "torGo", "finApri", "invApri", "migAvanti", "stFinale", "stCirc", "torMenu", "stIndietro") if x in b and not (x == "torGo" and "stCirc" in b and s["st"] is None or x == "torGo" and "stCirc" in b and s["st"] and s["st"]["fine"] and "La finale" not in s["testo"] and not s["tor"])), None)
        if "stCirc" in b and "torMenu" in b and "torGo" not in b and "finApri" not in b and "invApri" not in b: via = "torMenu"
        if not via: esito["bloccate"].append("nessun pulsante: " + s["testo"][:200]); break
        pg.click("#" + via)
    p = json.loads(pg.evaluate(SALVA)); esito["stagioni"] = iniziate; esito["conti"] = p.get("diario", {}).get("conti", []); esito["diario"] = len(p.get("diario", {}).get("r", [])); esito["inverni"] = [q.get("st") for q in p.get("diario", {}).get("inv", [])]; esito["albo"] = [(a.get("pos"), a.get("v")) for a in p.get("albo", [])]; esito["secondi"] = round(time.time() - t0)
    if os.environ.get("SALVATO"): pathlib.Path(os.environ["SALVATO"]).write_text(json.dumps(p))
    br.close()
dice("ESITO " + json.dumps(esito, ensure_ascii=False)); sys.exit(1 if esito["errori"] or esito["bloccate"] or esito["ricarica_diversa"] else 0)
