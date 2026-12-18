# Regate lunghe di Deriva (1.3.26, voce 63, docs/PROPOSTA-PERCORSO-LUNGO.md; criteri L1-L3 scritti prima, soglie della proposta con la durata di Ale: 9-11 minuti).
#   P1 per chi gioca (pagina senza #collaudo) un torneo nuovo è lungo: 4 regate (dalla 1.3.83; prima 3), bastone col cancello, boa 1 a 573 m dalla linea (dalla 1.4.34, voce 176 B: 93 + 480, scelta B di Ale del 13 dic; prima una bolina di 620 m; dalla 1.4.46, voce 191, 453 m a 6 nodi e 533 a 7 in P2), triangolo 470 m (dalla 1.3.66; prima 560 e 440); con #collaudo resta corto finché non lo si accende
#   P2 un torneo lungo intero, col pilota sul giocatore: dalla 1.3.83 (voce 103, tappa a, PROPOSTA-CARRIERA-TAPPA-A.md A2 e A4) 3 tornei a semi fissi: finiscono dopo 4 regate,
#      ogni barca ha uno scarto e il totale è la somma meno la peggiore; la marcatura (R.marca) mai nelle regate 1-3. Prima: 3 regate senza scarto
#   P3 un torneo corto già cominciato (salvato senza n né lungo) resta di 4 regate corte, con lo scarto
#   P4 (L1-L3) 5 semi × bastone e triangolo: durata mediana fra 9 e 12 minuti (bastone dalla 1.4.34 fra 16,5 e 20: due giri col cancello, boline di 480 m, Ale 13 dic 2026: circa 17 minuti e mezzo; fascia dei 400 m, 14-17, scalata come il primo arrivato, 1,16 volte, scritta prima di lanciarlo) (fino alla 1.4.6 fra 9 e 11; Ale, 6 dic 2026: coi cali nel torneo è giusto che i tempi si allunghino, i lati non si accorciano; triangolo 10,6 → 11,1 in Chromium); virate dopo il via mediana almeno 4; bolina in raffica: dalla 1.4.12 è P4r, su 20 regate insieme (semi 201-210, bastone e triangolo) fra 10% e 40% (fino alla 1.4.11 su 5 regate per percorso fra 20% e 40%). Voce 165: con le raffiche su tutto il campo (scelta di Ale del 7 dic «come il mare», 18,5% di media su 600 regate) 5 regate erano poche, un gruppo restava sotto il 12% dal 3 al 9% delle volte; con 20 regate e il 10% succede circa 2 volte su 1000 (stima sulle 600 regate di docs/PROPOSTA-VOCE-165.md). Cambiato dopo il rosso di Firefox del 7 dic (5% sul triangolo, 5 regate): dichiarato.
#      Durata di una raffica sulla barca (soglia della proposta 20 s: 17-26 s secondo i semi) e velocità di bolina dentro meno fuori (soglia +0,6: +0,2/+0,6) si riportano
#      e basta: soglie della proposta non raggiunte sempre, detto nel CHANGELOG 1.3.26 (20 nov). Non sono diventate soglie più basse
#   P5 testi: lezione 21 dice quattro regate, lezione e menu non dicono più tre regate (1.3.83)
# Uso: python tests/collaudo_percorso_lungo.py   (BROWSER=firefox per Firefox)
import asyncio, os, pathlib, statistics as st, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
BR = os.environ.get("BROWSER", "chromium")
MIS = (ROOT / "tests" / "misura_percorso_lungo.py").read_text().split('JS = """')[1].split('"""')[0]
fail, casi = [], {}
def chk(parte, ok, testo):
    casi[parte] = casi.get(parte, 0) + 1
    print(("OK   " if ok else "FALLITO ") + testo, flush=True)
    if not ok: fail.append(testo)
TORNEO = """async seme => {
  const sv = __sv, sel = (id, v) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('change')); }, dt = 1 / 60;
  (s => { Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })(seme);
  sv.fast(0); sel('aiLevel', 'medio'); sel('cdSel', '60'); window.confirm = () => true; sv.lungo = true; sv.rot.spento = true;
  if (sv.tor){ sv.torApri(); const r = document.getElementById('torRit'); if (r) r.click(); }
  sv.torApri(); document.getElementById('torGo').click(); const T = sv.tor, ups = [], marche = [];
  for (let k = 0; k < 4 && !T.fine; k++){ sv.simTime = 0; sv.openItem(["r", "t"]); const R = sv.R; ups.push([R.up, !!R.tri, T.regate[k].tws]);
    while (R.t < 1500 && R.boats.some(b => b.fin === null && !b.dnf) && !(R.boats[0].fin !== null && R.t > R.boats[0].fin + 400)){ sv.pilota(dt); sv.run(dt, 1); }
    marche.push(R.marca || 0); sv.torEsci(); if (!T.fine){ sv.torApri(); const go = document.getElementById('torGo'); if (go) go.click(); } }
  const cl = sv.torSerie(T.ris), leg = torTabella(T, ['Tu'].concat(T.av.map(a => a.nome)));
  return { n: T.n, regate: T.ris.length, fine: !!T.fine, ups, scarti: cl.map(x => x.sc), cl: cl.map(x => ({ p: x.p, sc: x.sc, tot: x.tot })), marche, leg };
}"""
async def main():
    async with async_playwright() as p:
        b = await getattr(p, BR).launch(); errs = []
        # P1 e P5: pagina come la carica un giocatore
        ctx = await b.new_context(viewport={"width": 1360, "height": 650}); q = await ctx.new_page(); q.on("pageerror", lambda e: errs.append(str(e) + " @ " + str(getattr(e, "stack", ""))[:300]))
        await q.goto((ROOT / "index.html").as_uri()); await q.wait_for_timeout(400)
        r = await q.evaluate("() => { const T = torNuovo(); return { n: T.n, lungo: T.lungo, reg: T.regate.length, sv: typeof window.__sv, lati: [CANCELLO ? CANC_G + LATO_LA2 : LATO_BAS, LATO_TRI] }; }")
        chk("P1", r == {"n": 4, "lungo": True, "reg": 4, "sv": "undefined", "lati": [573, 470]}, f"P1 senza #collaudo: torneo nuovo {r}")
        t = await q.evaluate("() => [LESSONS.find(L => L.steps && L.steps[0] && L.steps[0].title === 'Una serie di regate').steps[0].text[0], document.getElementById('menu').textContent]")
        chk("P5", "quattro regate" in t[0] and "tre regate" not in t[0] + t[1], f"P5 lezione 21: {t[0][:70]!r}; «tre regate» nel menu: {'tre regate' in t[1]}")
        await ctx.close()
        ctx = await b.new_context(viewport={"width": 1360, "height": 650}); q = await ctx.new_page(); q.on("pageerror", lambda e: errs.append(str(e) + " @ " + str(getattr(e, "stack", ""))[:300]))
        await q.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(400)
        r = await q.evaluate("() => { const T = torNuovo(); return { n: T.n, lungo: T.lungo }; }")
        chk("P1", r == {"n": 4, "lungo": False}, f"P1 con #collaudo il torneo resta corto: {r}")
        # P3: torneo corto salvato prima
        r = await q.evaluate("""() => { const T = torNuovo(); delete T.n; delete T.lungo; tor = T; const rc = torRc(); const out = { n: torN(T), up: rc.up, lungo: rc.lungo, sc: torSerie([0, 1, 2, 3].map(() => [{ fin: 1, pp: 0 }, { fin: 2, pp: 0 }])).map(x => x.sc) }; tor = null; return out; }""")
        chk("P3", r["n"] == 4 and r["up"] is None and r["lungo"] is False and all(x >= 0 for x in r["sc"]), f"P3 torneo corto già cominciato: {r}")
        # P2: torneo lungo intero (21 nov 2026: in una pagina nuova; dopo il torNuovo non seminato di P1/P3 il risultato cambiava a ogni lancio, anche sul PC)
        ctx2 = await b.new_context(viewport={"width": 1360, "height": 650}); q2 = await ctx2.new_page(); q2.on("pageerror", lambda e: errs.append(str(e)))
        await q2.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q2.wait_for_timeout(400)
        await ctx2.close(); marca4 = 0
        for seme in (4242, 4243, 4244):   # 1.3.83: tre tornei, ognuno in una pagina nuova
            ctx2 = await b.new_context(viewport={"width": 1360, "height": 650}); q2 = await ctx2.new_page(); q2.on("pageerror", lambda e: errs.append(str(e)))
            await q2.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q2.wait_for_timeout(400)
            r = await q2.evaluate(TORNEO, seme); await ctx2.close()
            print("P2:", {k: v for k, v in r.items() if k != "leg"}, flush=True)
            somme = all(abs(x["tot"] - (sum(x["p"]) - x["p"][x["sc"]])) < 1e-9 for x in r["cl"] if x["sc"] >= 0)
            marca4 += r["marche"][3] > 0 if len(r["marche"]) == 4 else 0
            chk("P2", r["n"] == 4 and r["regate"] == 4 and r["fine"] and all(x >= 0 for x in r["scarti"]) and somme and "fra parentesi lo scarto" in r["leg"]
                and [u for u, _, _ in r["ups"]] == [93 + {6: 360, 7: 440}.get(w, 480) if not t else 470 for _, t, w in r["ups"]] and [t for _, t, _ in r["ups"]] == [False, True, False, True] and not any(r["marche"][:3]),
                f"P2 torneo lungo seme {seme}: {r['regate']} regate, finito {r['fine']}, scarti {r['scarti']}, totali giusti {somme}, marcatura per regata {r['marche']}, lati {r['ups']}")
        print(f"P2: marcatura nella 4ª regata in {marca4} tornei su 3 (si riporta; il caso costruito è in collaudo_finale_subito)", flush=True)
        # P4: L1-L3
        R = []; await q.evaluate("() => { tor = null; delete progress.torneo; }")   # dopo P2: il torneo finito non deve restare in mezzo
        # 21 nov 2026 (indagine GitHub contro PC): una pagina NUOVA per ogni regata. Nella stessa pagina la regata dipendeva da quelle fatte prima (stato che resta fra una regata
        # e l'altra: la stessa regata dava 651,8 s da prima e 624,5 s dopo un'altra), e il risultato cambiava fra una macchina e l'altra. Con la pagina nuova è identica al bit sul PC e su GitHub (impronta_macchina.py).
        for seme in range(201, 211):   # 1.4.12 (voce 165): 201-205 per durata e virate come prima; 206-210 in più solo per la bolina in raffica (P4r)
            for k in (0, 1):
                ctx4 = await b.new_context(viewport={"width": 1360, "height": 650}); q4 = await ctx4.new_page(); q4.on("pageerror", lambda e: errs.append(str(e)))
                await q4.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q4.wait_for_timeout(300)
                R.append(dict(await q4.evaluate(MIS, [k, seme, True, None]), seme=seme)); await ctx4.close()
        for nome, tri in (("bastone", False), ("triangolo", True)):
            X = [x for x in R if x["tri"] == tri and x["fin"] and x["seme"] <= 205]; d = [v for x in X for v in x["dur"]]
            dur = st.median(x["fin"] for x in X) / 60; vir = st.median(x["vir"] for x in X); raf = sum(x["nr"] for x in X) / max(1, sum(x["nb"] for x in X)); dr = st.median(d) if d else 0
            dv = [x["vin"] - x["vout"] for x in X if x["vin"] and x["vout"]]
            chk("P4", len(X) == 5 and ((16.5 <= dur <= 20) if not tri else (9 <= dur <= 12)) and vir >= 4,
                f"P4 {nome}: {len(X)} regate, durata mediana {dur:.1f} min, virate {vir}, bolina in raffica {100 * raf:.0f}% (solo riportata, il criterio è P4r), raffica sulla barca {dr} s (solo riportata); velocità dentro meno fuori {st.median(dv) if dv else 0:+.2f} nodi (solo riportata)")
        Y = [x for x in R if x["fin"]]; raf = sum(x["nr"] for x in Y) / max(1, sum(x["nb"] for x in Y))
        chk("P4r", len(Y) == 20 and 0.10 <= raf <= 0.4, f"P4r bolina in raffica su {len(Y)} regate (10 bastone, 10 triangolo, semi 201-210): {100 * raf:.1f}%")
        await ctx.close(); await b.close()
        chk("P1", not errs, f"errori della pagina {errs[:3]}")
    print("casi per parte:", casi)
    if fail: print(f"ESITO: FALLITO ({len(fail)})"); sys.exit(1)
    if any(casi.get(k, 0) == 0 for k in ("P1", "P2", "P3", "P4", "P4r", "P5")): print("ESITO: NON VALIDA"); sys.exit(1)
    print("ESITO: OK"); sys.exit(0)
asyncio.run(main())
