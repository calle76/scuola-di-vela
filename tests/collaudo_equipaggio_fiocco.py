# L'equipaggio del Fiocco avanti e indietro (voce 203, 1.5.9, docs/PROPOSTA-VOCE-203.md): solo disegno.
#   P1 a 6, 10 e 14 nodi, a 45, 90 e 170 gradi, sui due bordi: prodiere e timoniere entro 5 cm dalla tabella della proposta; controprova coi posti di prima
#   P2 10 virate, 10 strambate chiamate (E), 10 non chiamate, 10 farfalle (F) a 6-14 nodi, semi fissi: testa del prodiere al piu' 15 cm fra due fotogrammi, teste ad almeno 45 cm; controprova col passaggio da un lato all'altro in un fotogramma
#   P3 3 regate di Fiocco e 3 di Deriva (fino all'arrivo del pilota, al piu' 900 s): barche identiche al bit con e senza; P4 nella Deriva anche il velista e' identico al bit
#   P5 moviola vera: a ogni salto del cursore i due sono subito al posto giusto, senza aspettare
# PARTE=P1, P2, P3 (con P4) o P5: solo quel pezzo, per lanciarli separati; senza, tutti
# Uso: [BROWSER=firefox] [PARTE=P1] python tests/collaudo_equipaggio_fiocco.py
import asyncio, os, pathlib, sys
from playwright.async_api import async_playwright
URL = (pathlib.Path(__file__).resolve().parent.parent / "index.html").as_uri() + "?prova#collaudo"
PARTE = os.environ.get("PARTE", ""); assert PARTE in ("", "P1", "P2", "P3", "P5")
K = 4.7 / 4.2  # metri per unita' del disegno (barca a due)
SEMI = """const semina = s => { Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
  const libera = (kn, dal, raff) => { __sv.fast(0); document.getElementById("menu").hidden = true; document.getElementById("game").hidden = false; resize(); freeEnv.tws = kn; freeEnv.gusts = raff || 0; freeEnv.twd = 0; opt.autoSheet = true; startFree(true); S.comp = undefined; /* 1.5.14: come in regata; il compagno e' in collaudo_compagno.py */ S.boomSide = -Math.sign(dal); };
  const passo = (dal, qui) => { S.h = norm360((qui ? local : env).twd - dal); S.r = 0; ctl.tiller = 0; simulate(1 / 60, null); simTime += 1 / 60; drawBoat(); return velisti.get(S); };
"""
POSTI = "([kn, dal, on]) => { " + SEMI + """semina(203); __sv.v203(on); libera(kn, dal); for (let i = 0; i < 900; i++) passo(dal); const v = velisti.get(S); return [v.p.y, v.hipY, !!S.capsized]; }"""
MANOVRE = "([tipo, seme, gradua]) => { " + SEMI + """semina(seme); __sv.v194(gradua); const kn = 6 + 8 * Math.random(), s = Math.random() < 0.5 ? 1 : -1, d0 = tipo === "virata" ? 45 : 170; libera(kn, s * d0, 1); const farfa = tipo === "farfalla"; /* la farfalla si apre sul vento apparente del momento: con la rotta sul vento medio 2 su 10 restavano a 144 gradi */ for (let i = 0; i < 900; i++) passo(s * d0, farfa);
  const tasto = k => dispatchEvent(new KeyboardEvent("keydown", { key: k })), da = { salto: 0, vicini: 9, n: 0, lato: S.boomSide }; let p = null, scuffia = 0, farf = false;
  const segna = v => { if (S.capsized){ scuffia++; p = null; return; } const q = [v.p.x, v.p.y]; if (p) da.salto = Math.max(da.salto, Math.hypot(q[0] - p[0], q[1] - p[1])); p = q; da.vicini = Math.min(da.vicini, Math.hypot(q[0] - v.hx, q[1] - v.hy)); da.n++; farf = farf || S.farfallaOn; };
  if (tipo === "chiamata") tasto("e"); if (tipo === "farfalla") tasto("f"); const attesa = tipo === "chiamata" ? 120 : 1; for (let i = 0; i < attesa; i++) segna(passo(s * d0, farfa));
  const giro = 1.5 + 2 * Math.random(); /* secondi della manovra */
  for (let i = 0; i < 480; i++){ const f = Math.min(1, i / 60 / giro); if (tipo === "farfalla" && i === 200) tasto("f"); segna(passo(tipo === "virata" ? s * (d0 - 2 * d0 * f) : tipo === "farfalla" ? s * d0 : norm180(s * (d0 + 50 * f)), farfa)); } /* dopo la strambata esce a 140 gradi, poi orza al traverso e alla bolina */
  if (tipo !== "farfalla" && tipo !== "virata") for (let i = 0; i < 300; i++) segna(passo(-s * Math.max(50, 140 - i * 0.6)));
  return Object.assign(da, { scuffia, farf, chiesta: S.farfalla, awa: Math.abs(info.awa), cambiato: S.boomSide !== da.lato, kn }); }"""
REGATA = "([fio, seme, on]) => { " + SEMI + """const sv = __sv; sv.fast(0); semina(seme); sv.v203(on); sv.lungo = true; allSel.tri = allSel.giri = allSel.sei = false; allSel.chi = []; allFio = fio; allen = allNuovo(); Object.assign(allen.regate[0], { tws: [8, 11, 14][seme % 3], wind: 0 }); sv.simTime = 0; openItem(["r", "a"]);
  const R = sv.R, me = R.boats[0]; let h = 2166136261, hv = 2166136261, n = 0, vis = 0, sp = [9, -9]; const mescola = (h, L) => { const t = L.join(); for (let i = 0; i < t.length; i++) h = Math.imul(h ^ t.charCodeAt(i), 16777619); return h >>> 0; };
  while (n < 60 * 900 && me.fin === null){ sv.pilota(1 / 60); sv.run(1 / 60, 1); if (n % 12 === 0) draw(1 / 60); if (n % 60 === 0){ h = mescola(h, R.boats.map(b => [b.S.x, b.S.y, b.S.h, b.S.u, b.S.heel, b.S.hike])); for (const b of R.boats){ const v = sv.velista(b.S); if (v && v.hx !== undefined && !b.S.capsized){ vis++; hv = mescola(hv, [v.hx, v.hy, v.hipY, v.p ? v.p.y : 0]); if (v.p){ sp[0] = Math.min(sp[0], v.p.y); sp[1] = Math.max(sp[1], v.p.y); } } } } n++; }
  return { h, hv, vis, t: n / 60, arrivato: me.fin !== null, barche: R.boats.length, fio: !!S.fiocco, sp }; }"""
MOVIOLA = "() => { " + SEMI + """const sv = __sv; sv.fast(0); semina(7); sv.lungo = true; allSel.tri = allSel.giri = allSel.sei = false; allSel.chi = []; allFio = true; allen = allNuovo(); Object.assign(allen.regate[0], { tws: 14, wind: 0 }); sv.simTime = 0; openItem(["r", "a"]);
  const R = sv.R, me = R.boats[0]; let n = 0; while (n++ < 60 * 900 && me.fin === null){ sv.pilota(1 / 60); sv.run(1 / 60, 1); } rivApri(); if (!riv.on) return { chiusa: true }; let peggio = 0, provati = 0, y = [9, -9];
  for (let k = 0; k < 40; k++){ riv.pos = rivDur() * ((k * 17) % 40 + 0.5) / 40; rivApplica(); drawBoat(); if (S.capsized) continue; const v = velisti.get(S), g = postoProdiere(S), t = 1.12 + 0.22 * (1 - Math.pow(v.c * (1.5 - 0.5 * v.c * v.c), 2)) - postoGiusto(S);
    if (S.farfV > 0 && S.farfV < 1) continue; peggio = Math.max(peggio, Math.abs(v.p.y - g), Math.abs(v.hipY - t)); y = [Math.min(y[0], v.p.y), Math.max(y[1], v.p.y)]; provati++; } return { peggio, provati, y }; }"""
def atteso(kn, twa):  # tabella della proposta, metri da dove stanno oggi (avanti = negativo)
    k = (kn - 6) / 8
    return {45: (-0.30, 0), 90: (0, 0), 170: (-0.30 + 0.95 * k, -0.39 + 0.60 * k)}[twa]
async def main():
    ko, errs = [], []
    def chk(ok, t): print(("OK   " if ok else "NO   ") + t, flush=True); ok or ko.append(t)
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); fila = asyncio.Semaphore(1 if os.environ.get("BROWSER") == "firefox" else 3)  # in Firefox le pagine si bloccano a vicenda: tre insieme e una non si caricava in 30 s
        async def fai(js, arg=None):
            async with fila:
                g = await b.new_page(viewport={"width": 480, "height": 320}); g.on("pageerror", lambda e: errs.append(str(e))); await g.goto(URL); await g.wait_for_function("window.__sv"); r = await g.evaluate(js, arg); await g.close(); return r
        casi = [(kn, twa, s) for kn in (6, 10, 14) for twa in (45, 90, 170) for s in (1, -1)]
        async def posti(on): return await asyncio.gather(*[fai(POSTI, [kn, s * twa, on]) for kn, twa, s in casi])
        def scarti(L):
            out = []
            for (kn, twa, s), (py, hy, cap) in zip(casi, L):
                a = atteso(kn, twa); out.append((max(abs((py + 0.12) * K - a[0]), abs((hy - 1.12) * K - a[1])), kn, twa, s, cap))
            return out
        if PARTE in ("", "P1"):
            n, v = scarti(await posti(True)), scarti(await posti(False))
            chk(len(n) == 18 and all(x[0] <= 0.05 and not x[4] for x in n), f"P1 {sum(x[0] <= 0.05 for x in n)} casi su {len(n)} entro 5 cm, il peggiore {max(n)[0]*100:.1f} cm ({max(n)[1:4]})")
            chk(sum(x[0] > 0.05 for x in v) >= 8, f"P1 controprova, posti di prima: fuori {sum(x[0] > 0.05 for x in v)} casi su {len(v)}")
        if PARTE in ("", "P2"):
            for tipo in ("virata", "chiamata", "muta", "farfalla"):
                L = await asyncio.gather(*[fai(MANOVRE, [tipo, 2030 + i, True]) for i in range(10)])
                vera = [x["farf"] if tipo == "farfalla" else x["cambiato"] for x in L]
                chk(all(vera) and all(0 < x["salto"] * K <= 0.15 and x["vicini"] * K >= 0.45 and x["n"] > 400 for x in L), f"P2 {tipo}: {sum(vera)} manovre vere su {len(L)}, testa al piu' {max(x['salto'] for x in L)*K*100:.1f} cm fra due fotogrammi (15), teste ad almeno {min(x['vicini'] for x in L)*K*100:.0f} cm (45), fotogrammi da scuffiata {sum(x['scuffia'] for x in L)}")
            c = await asyncio.gather(*[fai(MANOVRE, ["chiamata", 2030 + i, False]) for i in range(3)]); chk(any(x["salto"] * K > 0.15 for x in c), f"P2 controprova, passaggio in un fotogramma: fino a {max(x['salto'] for x in c)*K*100:.1f} cm: il controllo cadrebbe")
        if PARTE in ("", "P3"):
            semi = [(f, s) for f in (True, False) for s in (1, 2, 3)]
            R = await asyncio.gather(*[fai(REGATA, [f, s, on]) for f, s in semi for on in (True, False)])
            cop = [(semi[i], R[2 * i], R[2 * i + 1]) for i in range(6)]
            chk(all(x["h"] == y["h"] and x["fio"] == k[0] and x["t"] > 200 for k, x, y in cop) and len({x["h"] for _, x, _ in cop}) == 6, "P3 regate identiche al bit " + str(sum(x["h"] == y["h"] for _, x, y in cop)) + " su 6; durata, arrivo del pilota: " + ", ".join(f"{'F' if k[0] else 'D'}{k[1]} {x['t']:.0f} s {'si' if x['arrivato'] else 'no'}" for k, x, _ in cop))
            D = [c for c in cop if not c[0][0]]; F = [c for c in cop if c[0][0]]
            chk(all(x["hv"] == y["hv"] and x["vis"] > 500 for _, x, y in D), f"P4 Deriva, velisti identici al bit in {sum(x['hv'] == y['hv'] for _, x, y in D)} regate su 3 ({sum(x['vis'] for _, x, _ in D)} posizioni)")
            chk(all(x["hv"] != y["hv"] and x["sp"][1] - x["sp"][0] > 0.3 for _, x, y in F), f"P4 controprova, nel Fiocco cambiano (rivali compresi): prodiere fra {min(x['sp'][0] for _, x, _ in F):.2f} e {max(x['sp'][1] for _, x, _ in F):.2f}")
        if PARTE in ("", "P5"):
            m = await fai(MOVIOLA); chk(not m.get("chiusa") and m["provati"] >= 20 and m["peggio"] < 0.02 and m["y"][1] - m["y"][0] > 0.3, f"P5 moviola: {m}")
        chk(not errs, f"nessun errore di pagina {errs[:2]}"); await b.close()
    print("ESITO:", "OK" if not ko else f"FALLITO ({len(ko)})"); sys.exit(1 if ko else 0)
asyncio.run(main())
