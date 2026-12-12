# Voce 180 (12 dic 2026): rifà le misure delle regate intere con la chiusura del gioco. Prende la corsa di uno strumento costruito su
# tests/collaudo_rotta_assoluta.py (misura_intere.py, misura_intere_leggero.py, misura_disimpegno.py, ...), la lascia identica fino all'arrivo
# del pilota e poi, invece di fermarsi, chiude la regata come il gioco (sv.torChiudi: le barche in acqua arrivano o restano fuori dalla
# finestra, primo arrivato x 1,5). Il risultato dello strumento resta quello di prima (preso prima della chiusura, contatti compresi);
# in più: dnfVeri (rivali davvero fuori dalla finestra), dietro (rivali senza arrivo quando arriva il pilota: il conto vecchio),
# finVera (arrivi dopo la chiusura), lim (la finestra). Non promuove né boccia.
# Uso: python sperimentale/voce-180/chiusa.py --da sperimentale/voce-176/misura_disimpegno.py --semi 9001-9010     |   --leggi gioco.txt patch.txt
#      --giri: anche i secondi di ogni giro di boa (da 20 m dalla boa a quando la si gira), per la voce 92; e (rim) ogni volta che un rivale torna a puntare il punto 2 sotto la boa
#      --controprova: al suo arrivo il pilota sposta di 3 km tutti i rivali ancora in acqua (il metro deve dare dnfVeri = dietro)
import asyncio, json, os, pathlib, re, statistics, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]

def corsa(script):
    p = ROOT / script; src = p.read_text()
    A_ = {"__file__": str(p)}; exec(src.split("async def corri")[0], A_); C = A_["C"]
    m = re.search(r"r = await q\.evaluate\(C, (\[[^\]]*\])\)", src); assert m, "argomenti della corsa non trovati"
    i = C.rfind("return { "); assert i > 0 and "fin:" in C[i:i + 400], "ultimo return senza fin"
    k, d = i + len("return "), 0
    for j in range(k, len(C)):   # fine dell'oggetto restituito, contando le graffe
        d += {"{": 1, "}": -1}.get(C[j], 0)
        if d == 0: break
    ctrl = "1" if "--controprova" in sys.argv else "0"
    chiudi = f"""(o => {{ const dietro = R.boats.filter(b => !b.me && b.fin === null).length;
      if ({ctrl}) for (const v of R.boats) if (!v.me && v.fin === null) v.S.x += 3000;
      sv.torChiudi(); return Object.assign(o, {{ dietro, dnfVeri: R.boats.filter(b => !b.me && b.dnf).length, finVera: R.boats.map(b => b.fin), lim: R.torLim ?? null }}); }})("""
    C = C[:k] + chiudi + C[k:j + 1] + ")" + C[j + 1:]
    if "--giri" in sys.argv:   # voce 92: per ogni barca e boa, secondi da quando entra a 20 m dalla boa da girare a quando la gira (campione ogni 0,25 s)
        w = "while (R.t < 1500 && R.phase !== 'done'){"; assert C.count(w) == 1, "ciclo della corsa non trovato"
        G = ("const giri = [], rim = [], gRp = R.boats.map(() => 0), gIn = R.boats.map(() => null), gLeg = R.boats.map(b => b.leg); let gAcc = 0;\n  " + w +
             " gAcc += dt; if (gAcc >= 0.25){ gAcc = 0; R.boats.forEach((b, i) => { if (b.leg !== gLeg[i]){ if (gIn[i] !== null && gLeg[i] >= 1) giri.push([i, gLeg[i], +(R.t - gIn[i]).toFixed(1)]);"
             " gIn[i] = null; gLeg[i] = b.leg; } if (b.rp === 2 && gRp[i] !== 2) rim.push([i, b.leg, b.p2 ? 1 : 0, +R.t.toFixed(1)]); gRp[i] = b.rp; const m = b.leg >= 1 && b.leg <= R.marks.length ? R.marks[b.leg - 1] : null;"
             " if (m && gIn[i] === null && Math.hypot(b.S.x - m.x, b.S.y - m.y) < 20) gIn[i] = R.t; }); }")
        C = C.replace(w, G, 1).replace("return Object.assign(o, { dietro,", "return Object.assign(o, { giri, rim, dietro,", 1)
        assert "{ giri, rim, dietro," in C
    return C, m.group(1)

async def corri(script, a, z):
    from playwright.async_api import async_playwright
    C, arg = corsa(script)
    os.set_blocking(sys.stdout.fileno(), True)
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            q = await b.new_page(); errs = []; q.on("pageerror", lambda e: errs.append(str(e)))
            await q.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200); await q.evaluate("() => { __sv.lungo = true; }")
            r = await q.evaluate(C, eval(arg)); await q.close(); print(json.dumps({"seme": s, **r, "errori": errs[:2]}), flush=True)
        await b.close()

def leggi(fs):
    R = {}
    for f in fs:
        X = [json.loads(l) for l in open(f) if l.startswith("{")]; R[f] = {x["seme"]: x for x in X}
    comuni = sorted(set.intersection(*(set(v) for v in R.values())))
    for f, D in R.items():
        X = [D[s] for s in comuni]; c = [k for x in X for k in x.get("cont", [])]
        print(f"{f}: {len(D)} regate ({len(comuni)} in comune), errori {sum(bool(x['errori']) for x in X)}, pilota non arrivato {sum(x['fin'][0] is None for x in X)}; "
              f"rivali DAVVERO fuori dalla finestra {sum(x['dnfVeri'] for x in X)} (in {sum(x['dnfVeri'] > 0 for x in X)} regate); "
              f"conto vecchio (dietro al pilota) {sum(x['dietro'] for x in X)}; contatti {len(c)} (dopo il via {sum(k['t'] >= 0 for k in c)})")
        arr = [v for x in X for v in x["finVera"][1:] if v is not None]
        if arr: print(f"   arrivo mediano dei rivali (chiusura del gioco) {statistics.median(arr):.1f} s")
        if "giri" in X[0]:
            g = [d for x in X for i, l, d in x["giri"] if i > 0]
            if g: print(f"   giri di boa dei rivali {len(g)}, mediana {statistics.median(g):.1f} s, oltre 60 s {sum(d > 60 for d in g)}, oltre 120 s {sum(d > 120 for d in g)}")
        if "rim" in X[0]:   # voce 92, revisore: ogni volta che un rivale torna a puntare il punto 2 sotto la boa; «dopo p2» = ci era già passato per questa boa (rimbalzo)
            r = [x for x in X for k in x["rim"] if k[0] > 0]; r2 = [(x["seme"], k[0], k[1]) for x in X for k in x["rim"] if k[0] > 0 and k[2]]
            print(f"   rivali verso il punto 2: {len(r)} volte, di cui dopo esserci già passati {len(r2)} (in {len(set(r2))} giri di boa)")
NOTE = {"--da", "--semi", "--leggi", "--giri", "--controprova"}   # 12 dic: un'opzione sconosciuta ferma lo strumento (un giro era partito con --giri ignorato)
for a in sys.argv[1:]:
    if a.startswith("--") and a not in NOTE: raise SystemExit("opzione sconosciuta: " + a)
if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
else: asyncio.run(corri(sys.argv[sys.argv.index("--da") + 1], *(int(x) for x in sys.argv[sys.argv.index("--semi") + 1].split("-"))))
