# Il diario della carriera (voce 141, js/diario.js, 1.4.90; docs/PROPOSTA-INVERNO-DI-PROVA.md §3). Criteri scritti prima del codice (K1, K3, K5, K6, K7, K9); K2, K4, K8 sono delle storie, che non ci sono ancora.
#   K1 il diario dice il vero: 40 regate col pilota (10 tornei), riga letta dal SALVATAGGIO e confrontata coi dati delle barche in acqua (fin, dsq, giri, linea, contatti), conto scritto qui; una riga per regata
#   K1b 600 registri costruiti (contatti di ogni colpa, squalifiche, ritiri, fuori tempo, fuori linea, giri, punti): ogni tipo almeno 20 volte
#   K1c stagioni e finale: due stagioni finte hanno i numeri giusti; poi una stagione vera coi pulsanti (nazionale a 6 barche, 4 tappe, una lasciata, finale lasciata)
#   K1d distacco dalla rotta ottimale: prima (col pulsante vero) o dopo la registrazione, uguale al conto fatto qui; mai aperta, o aperta nella regata prima: il campo non c'è
#   K3 stesso seme, prova contro 1.4.89: 10 regate identiche al bit;  K6 senza ?prova: identiche al bit, salvataggio uguale alla 1.4.89 e senza «diario»; nel gioco libero della prova niente diario
#   K5 pagina chiusa di colpo (risultato provvisorio) 10 volte: una riga sola, come il registro;  K7 salvataggi vecchi (zonale a metà, nazionale, finale in attesa) si aprono e registrano;  K9 192 righe piene sotto 100 KB
# Uso: python tests/collaudo_diario.py [K1 K1b K1c K1d K3 K5 K7 K9]   (BROWSER=firefox; TORNEI=10; SEME0=9100)
import os, pathlib, random, subprocess, sys, tempfile, json
from playwright.sync_api import sync_playwright
from guida_vecchia import GUIDA_VECCHIA
ROOT = pathlib.Path(__file__).resolve().parents[1]; RIF = "v1.4.89"
BR = os.environ.get("BROWSER", "chromium"); NT = int(os.environ.get("TORNEI", 10)); S0 = int(os.environ.get("SEME0", 9100))
QUALI = sys.argv[1:] or ["K1", "K1b", "K1c", "K1d", "K3", "K5", "K7", "K9"]
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
bad = []
def chk(ok, m):
    print(("OK   " if ok else "FALLITO ") + m, flush=True)
    if not ok: bad.append(m)
APRI = "([m, s]) => { setModo(m); __sv.fast(0); __seed(s); __sv.torApri(); }"
CORRI = """([seme, ritiro]) => { const sv = __sv, dt = 1 / 60; __seed(seme); document.getElementById('torGo').click(); const R = sv.R, me = R.boats[0];
  if (ritiro){ window.confirm = () => true; sv.run(dt, 60); document.getElementById('rRet').click(); sv.run(dt, 1); }
  else while (me.fin === null && !me.dnf && R.t < 1500){ sv.pilota(dt); sv.run(dt, 1); }
  __sv.torChiudi();
  return { firma: R.boats.map(b => [b.fin, b.pp || 0, !!b.dnf, !!b.dsq, b.S.x, b.S.y, b.S.h].join()).join('|'), lim: R.torLim, need: R.need || 0, tws: __sv.tor.regate[__sv.tor.ris.length - 1].tws,
    b: R.boats.map(b => ({ nome: b.me ? '*' : null, fin: b.fin, dsq: !!b.dsq, l: b.tLinea === undefined ? null : b.tLinea, x: !!b.fuori, c: b.toccate || '', pp: b.pp || 0, ret: !!b.ret })), nomi: __sv.tor.av.map(a => a.nome) }; }"""
AVANTI = "() => document.getElementById('rTor').click()"
SALVATO = "() => JSON.parse(MEMORIA.getItem(STORE) || '{}')"
def vera(d, k):
    """la riga attesa, dalle barche"""
    val = [i for i, b in enumerate(d["b"]) if b["fin"] is not None and not b["dsq"] and b["fin"] <= (d["lim"] if d["lim"] is not None else 1e9)]
    arr = lambda i: round(d["b"][i]["fin"] * 10 + 1e-9)
    e = {"t": "l", "k": k, "p": 1 + sum(arr(i) < arr(0) for i in val if i) if 0 in val else 0, "n": len(d["b"]), "w": d["tws"]}
    io = d["b"][0]
    if io["l"] is not None: e["l"] = io["l"]
    if io["x"]: e["x"] = 1
    if d["need"]: e["g"] = d["need"]
    if io.get("pp"): e["pp"] = io["pp"]
    if io["dsq"]: e["q"] = 1
    elif e["p"] == 0 and io.get("ret"): e["e"] = 1
    c = [[n, b["c"]] for n, b in zip(d["nomi"], d["b"][1:]) if b["c"]]
    if c: e["c"] = c
    return e
def uguale(r, e):
    r = {k: v for k, v in r.items() if k not in ("d", "s", "o")}
    if abs(r.get("l", -99) - e.get("l", -99)) > 0.0051: return False
    return {k: v for k, v in r.items() if k != "l"} == {k: v for k, v in e.items() if k != "l"}
with sync_playwright() as pw, tempfile.TemporaryDirectory() as td:
    br = getattr(pw, BR).launch(); err = []
    def pagina(root=ROOT, q="?prova", store=None):
        ctx = br.new_context(viewport={"width": 1360, "height": 650}); ctx.add_init_script(SEME); ctx.set_default_timeout(180000); pg = ctx.new_page()
        pg.on("pageerror", lambda e: err.append(str(e))); pg.on("dialog", lambda d: d.accept())
        pg.goto((pathlib.Path(root) / "index.html").as_uri() + q + "#collaudo"); pg.wait_for_timeout(250); return ctx, pg
    if "K1" in QUALI:
        n = ok = 0; tipi = {"sei_barche": 0, "punti": 0, "arrivo": 0, "ritiro": 0, "giri": 0, "contatti": 0}
        for t in range(NT):
            ctx, pg = pagina(); naz = t % 2 == 1
            if naz: pg.evaluate("s => { __seed(s); setModo('carriera'); progress.nazionale = true; progress.stagione = stNuova(null, 'naz'); saveProgress(); }", S0 + t)
            pg.evaluate(APRI, ["carriera", S0 + t])
            for k in range(4):
                d = pg.evaluate(CORRI, [(S0 + t) * 10 + k, t % 5 == 4 and k == 2]); r = pg.evaluate(SALVATO)["diario"]["r"]; e = vera(d, k); e["t"] = 0 if naz else "l"; n += 1
                giusto = len(r) == k + 1 and uguale(r[-1], e); ok += giusto
                if not giusto: print("   diversa:", r[-1], e)
                tipi["sei_barche"] += e["n"] == 6; tipi["punti"] += "pp" in e; tipi["arrivo"] += e["p"] > 0; tipi["ritiro"] += e["p"] == 0; tipi["giri"] += "g" in e; tipi["contatti"] += "c" in e
                pg.evaluate(AVANTI)
            fin = pg.evaluate(SALVATO); chk("torneo" not in fin and len(fin["diario"]["r"]) == 4, f"K1 torneo {t + 1}: chiuso e tolto, le 4 righe restano")
            ctx.close()
        chk(ok == n == NT * 4 and tipi["arrivo"] and tipi["ritiro"] and tipi["sei_barche"] >= NT // 2 * 4, f"K1 righe giuste {ok} su {n}; casi {tipi}")
    if "K1b" in QUALI:
        ctx, pg = pagina(); pg.evaluate("() => setModo('carriera')"); rnd = random.Random(7); casi = []; conta = dict.fromkeys(["pp", "tempo", "cs", "ct", "cst", "dsq", "rit", "x", "g", "senza_l"], 0)
        for _ in range(600):
            ris = []
            for i in range(6):
                b = {"fin": None if rnd.random() < .15 else round(rnd.uniform(400, 700), 1), "pp": 0}
                if rnd.random() < .9: b["l"] = round(rnd.uniform(0, 30), 2)
                if rnd.random() < .12: b["x"] = True
                if rnd.random() < .12: b["dsq"] = True; b["fin"] = None
                if i == 0 and rnd.random() < .3: b["pp"] = rnd.choice([2, 4])
                if i == 0 and rnd.random() < .3: b["g"] = rnd.choice([1, 2, 4])
                if i and rnd.random() < .25: b["c"] = rnd.choice(["s", "t", "st"])
                ris.append(b)
            casi.append(ris); io = ris[0]; conta["dsq"] += "dsq" in io; rit = rnd.random() < .5; ris[0]["_r"] = rit; conta["rit"] += io["fin"] is None and "dsq" not in io and rit; conta["tempo"] += io["fin"] is None and "dsq" not in io and not rit; conta["pp"] += io["pp"] > 0; conta["x"] += "x" in io; conta["g"] += "g" in io; conta["senza_l"] += "l" not in io
            for b in ris[1:]:
                if "c" in b: conta["c" + b["c"]] += 1
        nomi = ["Uno", "Due", "Tre", "Quattro", "Cinque"]
        out = pg.evaluate("""([casi, nomi]) => casi.map(ris => { diaScrivi({ ris: [ris], regate: [{ tws: 11 }], av: nomi.map(nome => ({ nome })) }, 0, { boats: [{ ret: ris[0]._r }] }); return progress.diario.r[progress.diario.r.length - 1]; })""", [casi, nomi]); g = 0
        for ris, r in zip(casi, out):
            e = vera({"b": [{"fin": b["fin"], "dsq": "dsq" in b, "l": b.get("l"), "x": "x" in b, "c": b.get("c", ""), "pp": b["pp"], "ret": b.get("_r")} for b in ris], "lim": None, "need": ris[0].get("g", 0), "tws": 11, "nomi": nomi}, 0); g += uguale(r, e)
        chk(g == 600 and min(conta.values()) >= 20, f"K1b costruite giuste {g} su 600; casi {conta}"); ctx.close()
    if "K1c" in QUALI:
        ctx, pg = pagina(); pg.evaluate("() => setModo('carriera')")
        s = pg.evaluate("""() => { const io = [{ fin: 500, l: 1 }, { fin: 510 }], av = [{ nome: 'Uno' }], g = { tws: 10 }, f = x => diaScrivi({ ris: [io], regate: [g], av, ...x }, 0);
          f({}); for (let s = 0; s < 2; s++){ progress.stagione = stNuova(null, 'zon'); for (let t = 0; t < 4; t++){ f({ st: t }); saveProgress(); loadProgress(); } f({ finale: true }); } f({}); return progress.diario.r.map(x => [x.s, x.t]); }""")
        chk(s == [[0, "l"]] + [[n, t] for n in (1, 2) for t in (0, 1, 2, 3, "f")] + [[2, "l"]], f"K1c stagioni e finale: {s}"); ctx.close()
        ctx, pg = pagina(); pg.evaluate("() => { __seed(3); setModo('carriera'); progress.nazionale = true; progress.stagione = stNuova(null, 'naz'); saveProgress(); }")
        for t in range(4):
            pg.evaluate(APRI, ["carriera", 40 + t])
            for k in range(1 if t == 2 else 4): pg.evaluate(CORRI, [400 + 10 * t + k, True]); pg.evaluate(AVANTI)
            if t == 2: pg.evaluate("() => document.getElementById('torRit').click()")
        pg.evaluate("() => { progress.finaleSp = true; progress.finale = true; saveProgress(); __sv.torApri(); document.getElementById('torRit').click(); }")
        d = pg.evaluate(SALVATO); s = [[x["s"], x["t"], x.get("k"), x.get("z", 0), x.get("e", 0)] for x in d["diario"]["r"]]
        att = [[1, t, k, 0, 1] for t in range(4) for k in range(1 if t == 2 else 4)]; att.insert(9, [1, 2, None, 1, 0]); att.append([1, "f", None, 1, 0])
        chk(s == att and d["stagione"].get("fine"), f"K1c stagione vera coi pulsanti: {len(s)} righe, attese {len(att)}" + ("" if s == att else f" {s}")); ctx.close()
    if "K1d" in QUALI:
        for prima in (True, False):
            ctx, pg = pagina(); pg.evaluate(APRI, ["carriera", S0]); d = pg.evaluate("""async ([seme, prima]) => { const sv = __sv, dt = 1 / 60; __seed(seme); document.getElementById('torGo').click(); const R = sv.R, me = R.boats[0];
              while (me.fin === null && !me.dnf && R.t < 1500){ sv.pilota(dt); sv.run(dt, 1); }
              if (!prima) sv.torChiudi(); const senza = prima ? null : 'o' in progress.diario.r[0]; if (prima){ document.getElementById('finRot').click(); for (let i = 0; i < 600 && !rot.res; i++) await new Promise(f => setTimeout(f, 50)); } else rotSalva(rotCalcola(0)); const ott = rot.res.ott; if (prima) sv.torChiudi();
              return { senza, atteso: Math.round((me.fin - rot.barche[0].taglio.t) - (ott.tempo - ott.t0)) }; }""", [S0 * 10, prima])
            o = pg.evaluate(SALVATO)["diario"]["r"]; chk(len(o) == 1 and o[0].get("o") == d["atteso"] and d["senza"] is not True, f"K1d rotta aperta {'prima' if prima else 'dopo'}: {o[0].get('o')} s, atteso {d['atteso']}")
            pg.evaluate("() => { if (riv.on) rivChiudi(); }"); pg.evaluate(AVANTI); pg.evaluate(CORRI, [77, True]); o = pg.evaluate(SALVATO)["diario"]["r"]; chk(len(o) == 2 and "o" not in o[1], "K1d la regata dopo, rotta mai aperta: nessun distacco"); ctx.close()
    if "K3" in QUALI:
        subprocess.run(f"git -C '{ROOT}' archive {RIF} index.html js | tar -x -C '{td}'", shell=True, check=True); ug = [0, 0]; sv = 0
        for j in range(10):
            f = []; salvi = []
            for root, q in ((td, ""), (ROOT, ""), (ROOT, "?prova")):
                ctx, pg = pagina(root, q); pg.evaluate(GUIDA_VECCHIA); pg.evaluate(APRI, ["carriera", S0 + 50 + j]); f.append(pg.evaluate(CORRI, [S0 + 500 + j, False])["firma"]); salvi.append(pg.evaluate(SALVATO)); ctx.close()
            ug[0] += f[0] == f[2]; ug[1] += f[0] == f[1]
            for x in salvi[:2]:
                if x.get("torneo"): x["torneo"].pop("ver", None)
            sv += salvi[0] == salvi[1] and "diario" not in salvi[1] and "diario" in salvi[2] and bool(salvi[1].get("torneo"))
        chk(ug[0] == 10, f"K3 prova contro {RIF}: identiche {ug[0]} su 10"); chk(ug[1] == 10 and sv == 10, f"K6 senza ?prova: identiche {ug[1]} su 10, salvataggi uguali e senza diario {sv} su 10")
        ctx, pg = pagina(); pg.evaluate(APRI, ["libero", 5]); pg.evaluate(CORRI, [5, True]); chk("diario" not in pg.evaluate(SALVATO), "K6 gioco libero della prova: niente diario"); ctx.close()
    if "K5" in QUALI:
        g = arr = 0
        for j in range(10):
            ctx, pg = pagina(); pg.evaluate(APRI, ["carriera", S0 + 80 + j])
            pg.evaluate("""([s, sec]) => { __seed(s); document.getElementById('torGo').click(); for (let i = 0; i < sec * 60 && R.boats[0].fin === null; i++){ __sv.pilota(1 / 60); __sv.run(1 / 60, 1); } const me = R.boats[0]; if (me.fin === null) me.dnf = me.ret = true; torProvv(); window.__salvo = MEMORIA.getItem(STORE); }""", [j, 20 + 25 * j if j < 6 else 1500])
            salvo = pg.evaluate("() => __salvo"); pg2 = ctx.new_page(); pg2.on("pageerror", lambda e: err.append(str(e)))
            pg.close(); pg2.goto((ROOT / "index.html").as_uri() + "?prova#collaudo"); pg2.evaluate("s => { MEMORIA.setItem(STORE_C(), s); }".replace("STORE_C()", "KEYS('carriera')[0]"), salvo)
            for _ in range(2):
                pg2.reload(); pg2.wait_for_timeout(200); pg2.evaluate("() => { setModo('carriera'); __sv.torApri(); }")
            d = pg2.evaluate(SALVATO); r = d["diario"]["r"]; io = d["torneo"]["ris"][0][0]; arr += io["fin"] is not None; g += r[0].get("l") == io.get("l") and r[0].get("pp", 0) == io["pp"] and r[0].get("e", 0) == (io["fin"] is None and not io.get("dsq")) and len(r) == 1 and len(d["torneo"]["ris"]) == 1 and (r[0]["p"] == 0) == (d["torneo"]["ris"][0][0]["fin"] is None) and "provv" not in d["torneo"]; ctx.close()
        chk(g == 10 and arr >= 2, f"K5 pagina chiusa di colpo e riaperta due volte: una riga sola e giusta {g} su 10 (già arrivato in {arr})")
    if "K7" in QUALI:
        for nome, prep in (("zonale a metà", "progress.stagione = stNuova(null, 'zon'); stChiudiTappa(null);"), ("nazionale", "progress.nazionale = true; progress.stagione = stNuova(null, 'naz');"), ("finale in attesa", "progress.finale = true; progress.finaleSp = true;")):
            ctx, pg = pagina(); pg.evaluate("() => { setModo('carriera'); " + prep + " saveProgress(); }"); pg.reload(); pg.wait_for_timeout(250)
            r = pg.evaluate("""fin => { setModo('carriera'); __sv.fast(0); tor = null; const T = fin ? torNuovoFinale() : torNuovo(progress.stagione, 5); T.ris = []; tor = progress.torneo = T; torRegistra([{ fin: 500, l: 2 }, ...T.av.map(() => ({ fin: 510 }))]); return JSON.parse(MEMORIA.getItem(STORE)).diario.r; }""", nome.startswith("finale"))
            atteso = "f" if nome.startswith("finale") else 1 if "zonale" in nome else 0
            chk(len(r) == 1 and r[0]["t"] == atteso and r[0]["s"] == (0 if atteso == "f" else 1) and r[0]["p"] == 1, f"K7 {nome}: {r}"); ctx.close()
    if "K9" in QUALI:
        ctx, pg = pagina(); pg.evaluate("() => setModo('carriera')")
        kb = pg.evaluate("""() => { const T = { ris: [[{ fin: null, dsq: true, x: true, g: 4, l: 12.34 }, ...Array(5).fill({ fin: 512.3, c: 'st' })]], regate: [{ tws: 12 }], st: 3, av: Array(5).fill({ nome: 'Massimiliano B.' }) }; for (let i = 0; i < 192; i++) diaScrivi(T, 0); progress.diario.r.forEach(x => x.o = 123); return JSON.stringify(progress.diario).length / 1024; }""")
        chk(kb < 100, f"K9 192 regate, righe tutte piene: {kb:.1f} KB (soglia 100)"); ctx.close()
    chk(not err, "errori della pagina: " + str(err[:3])); br.close()
print("ESITO: " + ("OK" if not bad else f"FALLITO ({len(bad)})")); sys.exit(1 if bad else 0)
