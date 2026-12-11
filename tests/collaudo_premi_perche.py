# Premi del torneo con il perché (1.4.19, voce 172, docs/PROPOSTA-PREMI-PERCHE.md; criteri scritti prima, 9 dic 2026).
#   P1  i sì/no e i motivi sono veri: (a) 48 tornei costruiti coi fatti messi nella regata 2 (come collaudo_bacheca T1): sì/no uguali all'atteso e,
#       per Fair play e Senza penalità col «no», il motivo nomina la regata 2; (b) N tornei veri col pilota (4 regate di fila, semi fissi): per ogni premio
#       il sì/no del testo coincide con un conteggio INDIPENDENTE fatto sullo stato della regata (liste di penalità «Tu, contatto con…», me.pp/dsq/R.need,
#       me.tLinea/fuori), non sulle righe del torneo. Il conteggio indipendente vale per Partenza, Fair play e Senza penalità; la Rimonta si confronta solo con P2.
#   P2  i premi assegnati sono identici a quelli della 1.4.18: la funzione vecchia è copiata qui sotto e confrontata con bacPremi sulle stesse righe; e il
#       testo coincide con «nuovi» (ogni premio del testo col sì è nei «nuovi», e viceversa).
#   P3  pannello a 1360x650 senza pixel di eccesso nella classifica finale, anche col torneo a 6 barche (caso peggiore).
#   P5  intestazione della registrazione: la riga «# torneo (1.4.19): …» c'è nelle regate di torneo (prima regata: «prima regata»; dalla seconda: «N regate già
#       registrate» e i quattro premi), (fuori dal torneo la riga manca per costruzione: `R.tor` falso; NON provato dal collaudo, dichiarato).
# Uso: python tests/collaudo_premi_perche.py [--tornei N]   (default 40; --veloce: 6)   BROWSER=firefox per l'altro browser
import asyncio, itertools, os, pathlib, random, sys
from playwright.async_api import async_playwright
QUI = pathlib.Path(__file__).resolve().parent
BASE = ((pathlib.Path(os.environ["RADICE"]) if os.environ.get("RADICE") else QUI.parent) / "index.html").as_uri()
VELOCE = "--veloce" in sys.argv
NT = int(sys.argv[sys.argv.index("--tornei") + 1]) if "--tornei" in sys.argv else (6 if VELOCE else 40)
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
errori = []
def no(m): errori.append(m); print("  NO  " + m, flush=True)
NOMI = {"partenza": "Partenza perfetta", "fair": "Fair play", "rimonta": "Rimonta", "pulito": "Senza penalità"}

def torneo(linea, fuori, colpa, rimonta, pen):   # come collaudo_bacheca: 4 regate, 4 barche, i fatti nella regata 2
    ris = []
    for r in range(4):
        riga = [dict(fin=600.0 + 10 * i, pp=0, b=100.0 + i, l=3.0) for i in range(4)]
        if r == 1:
            riga[0]["l"] = linea
            if fuori: riga[0]["x"] = True
            if colpa: riga[2]["c"] = colpa
            if rimonta:
                riga[0]["b"] = 200.0; riga[0]["fin"] = 590.0 if rimonta == "primo" else 700.0
            if pen == "pp": riga[0]["pp"] = 1
            if pen == "g": riga[0]["g"] = 2
        ris.append(riga)
    return {"av": [{"nome": "X"}, {"nome": "Y"}, {"nome": "Z"}], "ris": ris}
def atteso(linea, fuori, colpa, rimonta, pen):
    out = []
    if linea <= 1 and not fuori: out.append("partenza")
    if colpa != "t": out.append("fair")
    if rimonta == "primo": out.append("rimonta")
    if not pen: out.append("pulito")
    return out

VECCHIA = """(T) => { const ris = T.ris, io = ris.map(r => r[0]), out = [];   /* bacPremi della 1.4.18, copiata */
    if (io.some(o => o.l !== undefined && o.l <= 1 && !o.x)) out.push("partenza");
    if (!ris.some(r => r.slice(1).some(o => (o.c || "").includes("t")))) out.push("fair");
    if (ris.some(r => { const b = r.filter(o => o.b !== undefined); if (r[0].b === undefined || b.length < r.length || r[0].fin === null || r[0].dsq) return false;
      const ultimo = b.every(o => o === r[0] || o.b < r[0].b), p = __sv.torPunti(r)[0]; return ultimo && p <= 3; })) out.push("rimonta");
    if (io.every(o => !o.pp && !o.g && !o.dsq)) out.push("pulito");
    return out; }"""
TORNEO = """([seme, sei]) => { const sv = __sv; __seed(seme); delete sv.progress.torneo; delete sv.progress.stagione; delete sv.progress.bacheca; sv.torApri(); if (sei) document.getElementById('torN6').click(); return sv.tor ? -1 : 1; }"""
CORRI = """async (seme) => { const sv = __sv, dt = 1 / 60; __seed(seme); document.getElementById("torGo").click();
  const R = sv.R, me = R.boats[0]; sv.run(dt, 120); const intest = (sv.ses && sv.ses.torn) || null; while (R.t < 1500 && R.boats.some(b => b.fin === null && !b.dnf)){ if (me.fin === null && !me.dnf) sv.pilota(dt); sv.run(dt, 1); }
  const pl = R.penList.slice();
  const f = { pp: me.pp || 0, dsq: !!me.dsq, need: R.need || 0, l: me.tLinea === undefined ? null : Math.round(me.tLinea * 100) / 100, x: !!me.fuori,
              colpe: pl.filter(s => /^Tu, contatto con /.test(s)).length, intest, tor: !!R.tor, all: !!R.all };
  document.getElementById("rTor").click(); return f; }"""
FINE = """() => { const T = __sv.tor; return { perche: T.fine ? T.fine.perche : null, nuovi: T.fine ? T.fine.nuovi : null, premi: __sv.st.bac.premi(T), vecchi: (%s)(T),
  det: __sv.st.bac.dettaglio(T), el: (document.getElementById('bacPerche') || {}).textContent || null }; }""" % VECCHIA
APRI = """() => { document.getElementById('torPerche').click(); return { el: (document.getElementById('bacPerche') || {}).innerText || null }; }"""
PANNELLO = """() => { const d = document.getElementById('torDlg'), q = document.getElementById('torBody'), r = d.getBoundingClientRect();
  const btn = [...q.querySelectorAll('button')].map(b => b.getBoundingClientRect().bottom);
  return { aperto: d.open, dentro: r.top >= 0 && r.bottom <= innerHeight, scorreRiquadro: d.scrollHeight - d.clientHeight, scorreContenuto: q.scrollHeight - q.clientHeight,
           larg: Math.max(d.scrollWidth - d.clientWidth, q.scrollWidth - q.clientWidth), pulsanti: btn.length && btn.every(b => b <= r.bottom && b <= innerHeight) }; }"""
def pannello(o, cosa):
    print(f"  P3 {cosa}: {o}")
    if not o["aperto"] or not o["dentro"] or o["scorreRiquadro"] > 0 or o["scorreContenuto"] > 0 or o["larg"] > 0 or not o["pulsanti"]: no(f"P3 {cosa}: {o}")
async def pagina(bt):
    pg = await bt.new_page(viewport={"width": 1360, "height": 650}); await pg.add_init_script(SEME)
    pg.on("pageerror", lambda e: no(f"errore pagina: {e}"))
    await pg.goto(BASE + "#collaudo"); await pg.wait_for_timeout(300)
    await pg.evaluate("() => { __sv.fast(0); const e = document.getElementById('cdSel'); e.value = '60'; e.dispatchEvent(new Event('change')); }")
    return pg

async def main():
    async with async_playwright() as p:
        bt = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        pg = await pagina(bt)
        # P1a: 48 tornei costruiti
        casi = list(itertools.product([0.8, 1.0, 1.2], [False, True], [None, "t", "s"], [None, "primo", "quarto"], [None, "pp", "g"]))
        random.Random(5).shuffle(casi); casi = casi[:48]; giusti = 0
        for c in casi:
            T = torneo(*c)
            det = await pg.evaluate("T => __sv.st.bac.dettaglio(T)", T); righe = await pg.evaluate("T => __sv.st.bac.perche(T)", T)
            ok = {d["id"] for d in det if d["ok"]} == set(atteso(*c)) and len(righe) == 4 and all(r.startswith(NOMI[d["id"]] + ": " + ("sì" if d["ok"] else "no")) for r, d in zip(righe, det))
            if c[2] == "t": ok = ok and "regate 2" in next(d["motivo"] for d in det if d["id"] == "fair")
            if c[4]: ok = ok and "regate 2" in next(d["motivo"] for d in det if d["id"] == "pulito")
            if ok: giusti += 1
            else: no(f"P1a {c}: {righe}")
        print(f"P1a: {giusti} tornei su {len(casi)} con sì/no e motivi giusti")
        # P1b, P2, P3, P5: tornei veri
        sin = {"partenza": [0, 0], "fair": [0, 0], "pulito": [0, 0], "rimonta": [0, 0]}   # (tornei col sì, tornei col no) visti
        ok1 = ok2 = 0; peggio = None
        for t in range(NT):
            pg2 = await pagina(bt)
            await pg2.evaluate(TORNEO, [900 + t, 0]); fatti = []
            for k in range(4): fatti.append(await pg2.evaluate(CORRI, (900 + t) * 100 + k))
            for k, f in enumerate(fatti):
                if not f["tor"] or f["all"]: no(f"P5 torneo {t} regata {k + 1}: non è di torneo {f}")
                elif k == 0 and not (f["intest"] and "prima regata" in f["intest"]): no(f"P5 torneo {t} regata 1: intestazione {f['intest']}")
                elif k > 0 and not (f["intest"] and f"{k} regate già registrate" in f["intest"] and all(NOMI[i] in f["intest"] for i in NOMI)): no(f"P5 torneo {t} regata {k + 1}: intestazione {f['intest']}")
            v = await pg2.evaluate(FINE)
            ind = {"partenza": any(not f["x"] and f["l"] is not None and f["l"] <= 1 for f in fatti), "fair": all(f["colpe"] == 0 for f in fatti),
                   "pulito": all(f["pp"] == 0 and not f["dsq"] and f["need"] == 0 for f in fatti)}
            det = {d["id"]: d["ok"] for d in v["det"]}; pe = v["perche"] or []
            bene = len(pe) == 4 and all(det[i] == ind[i] for i in ind) and all(r.startswith(NOMI[d["id"]] + ": " + ("sì" if d["ok"] else "no")) for r, d in zip(pe, v["det"]))
            if bene: ok1 += 1
            else: no(f"P1b torneo {t}: indipendente {ind}, testo {pe}, fatti {[(f['l'], f['x'], f['colpe'], f['pp'], f['need']) for f in fatti]}")
            for i in det: sin[i][0 if det[i] else 1] += 1
            nuovi = [n for n in (v["nuovi"] or []) if n.startswith("premio ")]
            sol = sorted(v["premi"]) == sorted(v["vecchi"]) and sorted(n[len("premio "):] for n in nuovi) == sorted(NOMI[i] for i in v["premi"])
            if sol: ok2 += 1
            else: no(f"P2 torneo {t}: nuovi {v['premi']}, 1.4.18 {v['vecchi']}, nuovi {nuovi}")
            pq = await pg2.evaluate(APRI)   # 1.4.20: i motivi stanno dietro il pulsante «Premi: perché?»
            if not pq["el"] or any(r not in pq["el"] for r in pe): no(f"P3 torneo {t}: «Premi: perché?» non mostra i motivi: {pq}")
            pannello(await pg2.evaluate(PANNELLO), f"torneo {t}, i motivi"); await pg2.evaluate("document.getElementById('torIndietro').click()")
            pn = await pg2.evaluate(PANNELLO)
            if not pn["aperto"] or pn["scorreRiquadro"] > 0 or pn["scorreContenuto"] > 0 or pn["larg"] > 0 or not pn["dentro"]: no(f"P3 torneo {t} classifica finale: {pn}")
            peggio = pn if peggio is None or pn["scorreContenuto"] > peggio["scorreContenuto"] else peggio
            await pg2.close()
            if (t + 1) % 10 == 0: print(f"  tornei {t + 1} fatti", flush=True)
        print(f"P1b: {ok1} tornei su {NT} col testo uguale al conteggio indipendente; P2: {ok2} su {NT} con gli stessi premi della 1.4.18; sì/no visti (sì, no): {sin}")
        print(f"P3 classifica finale, caso peggiore: {peggio}")
        # il metro misura: servono sia i sì sia i no per Fair play e Senza penalità, se no il controllo non vale
        for i in ("partenza", "fair", "pulito"):
            if NT >= 20 and (sin[i][0] == 0 or sin[i][1] == 0): print(f"  ATTENZIONE {i}: visti solo {sin[i]} (sì, no): il controllo indipendente non è stato messo alla prova nei due sensi")
        # P3: torneo a 6 barche
        pg3 = await pagina(bt); await pg3.evaluate(TORNEO, [999, 1])
        for k in range(4): await pg3.evaluate(CORRI, 99900 + k)
        v6 = await pg3.evaluate(FINE); pannello(await pg3.evaluate(PANNELLO), "classifica finale, torneo a 6 barche")
        await pg3.evaluate(APRI); pannello(await pg3.evaluate(PANNELLO), "i motivi, torneo a 6 barche")
        if not v6["perche"] or len(v6["perche"]) != 4: no(f"P3 6 barche: {v6['perche']}")
        await bt.close()
    print("\nESITO:", "OK" if not errori else f"FALLITO ({len(errori)})")
    sys.exit(1 if errori else 0)
if __name__ == "__main__": asyncio.run(main())
