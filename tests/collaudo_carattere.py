# Collaudo del carattere dei rivali fisso per persona (1.4.15, voce 167 A, docs/PROPOSTA-VOCE-167.md §3). Senza regate: solo tornei creati.
#   A-K1: 30 carriere (semi 1-30) x 20 tornei (zonale a 4 barche, stagione nazionale, finale): ogni nome ha sempre lo stesso carattere; si contano i confronti (> 1000)
#   A-K2: 100 carriere (semi 1-100): in ogni gruppo nato esattamente 3 aggressivi, 3 prudenti, 4 normali (zonale) e 2, 4, 4 (nazionale)
#   A-K3: aggressivi per flotta: 100 carriere x 10 tornei per tipo; media fra 0,8 e 1,2 per il torneo a 4 barche e per il nazionale
#   A-K6: con un amico (semi 1-50, zonale e nazionale, A e B, tutte le tappe e la finale): stesso nome, stesso carattere in tutte e due le pagine;
#         con --vecchio DIR (la pagina di una versione di prima, per esempio v1.4.14 estratta con git archive) venti, doti e numeri di guida identici a quella
# Uso: python tests/collaudo_carattere.py [--vecchio DIR]   (BROWSER=firefox per Firefox)
import asyncio, json, os, pathlib, sys
from playwright.async_api import async_playwright
RADICE = pathlib.Path(os.environ.get("RADICE") or pathlib.Path(__file__).resolve().parent.parent)
VECCHIO = pathlib.Path(sys.argv[sys.argv.index("--vecchio") + 1]) if "--vecchio" in sys.argv else None
URL = lambda d: (d / "index.html").as_uri() + "#collaudo"
ZON = ["Marta Ferraresi", "Davide Lunardi", "Irene Moretto", "Tommaso Brunelli", "Lucia Pavan", "Nicola Serafini", "Sara Fontana", "Pietro Gallo", "Elena Zanin", "Matteo Bortolin"]

CARRIERA = """([seme, nt]) => { const sv = __sv, P = sv.progress; window.confirm = () => true;
  (s => { Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })(seme);
  delete P.rivali; delete P.torneo; delete P.stagione; delete P.finaleRivali;
  const out = [];
  for (let t = 0; t < nt; t++){
    const tipo = t % 3, T = tipo === 0 ? sv.st.torNuovo(null) : tipo === 1 ? sv.st.torNuovo(sv.st.nuova(null, 'naz')) : sv.st.fin.nuova();
    out.push({ tipo, av: T.av.map(a => [a.nome, a.char]) });
  }
  const g = {}; for (const [n, v] of Object.entries(P.rivali || {})) g[n] = v.car;
  return { out, g }; }"""

AMICO = """([seme, circ, io]) => { const sv = __sv, P = sv.progress; window.confirm = () => true;
  delete P.torneo; delete P.stagione;
  const S = sv.st.nuova(Object.assign({ seme, liv: 'esperti', io }, circ ? { circ } : {})), out = [];
  for (let i = 0; i < S.tappe.length; i++){
    S.tappe.forEach((t, j) => { if (j < i) t.mio = t.mio || [1]; else { delete t.mio; delete t.ord; } });
    const T = sv.st.torNuovo(S);
    out.push({ av: T.av.map(a => [a.nome, a.char]), resto: JSON.stringify({ regate: T.regate, ai: T.av.map(a => [a.nome, a.ai]) }) });
  }
  return out; }"""

async def corri(pg, f, args):
    return await pg.evaluate(f, args)

async def main():
    nome = os.environ.get("BROWSER", "chromium"); falli = []; righe = []
    async with async_playwright() as p:
        br = await getattr(p, nome).launch()
        async def apri(d):
            pg = await br.new_page(viewport={"width": 1360, "height": 650}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto(URL(d)); await pg.wait_for_timeout(500)
            await pg.evaluate("() => { localStorage.clear(); }"); await pg.reload(); await pg.wait_for_timeout(500)
            return pg, errs
        pg, errs = await apri(RADICE)
        # A-K1
        confronti = 0
        for c in range(1, 31):
            r = await corri(pg, CARRIERA, [c, 20]); visto = {}
            for t, x in enumerate(r["out"]):
                for n, ch in x["av"]:
                    if n in visto:
                        confronti += 1
                        if visto[n] != ch: falli.append(f"A-K1 carriera {c}, torneo {t}: {n} {ch} invece di {visto[n]}")
                    visto[n] = ch
                    if r["g"].get(n) != ch: falli.append(f"A-K1 carriera {c}: {n} in acqua {ch}, salvato {r['g'].get(n)}")
        righe.append(f"A-K1: {confronti} confronti in 30 carriere x 20 tornei, sbagliati {sum(1 for f in falli if f.startswith('A-K1'))}")
        if confronti <= 1000: falli.append(f"A-K1 non misurato abbastanza: {confronti} confronti")
        # A-K2 e A-K3
        gruppi = 0; agg = {0: [], 1: []}
        for c in range(1, 101):
            r = await corri(pg, CARRIERA, [10000 + c, 30])
            for lista, atteso in ((ZON, [3, 3, 4]), ([n for n in r["g"] if n not in ZON], [2, 4, 4])):
                v = [r["g"].get(n) for n in lista]
                if len(v) != 10: falli.append(f"A-K2 carriera {c}: gruppo di {len(v)}"); continue
                gruppi += 1
                k = [v.count("aggressiva"), v.count("prudente"), v.count("normale")]
                if k != atteso: falli.append(f"A-K2 carriera {c}: {k} invece di {atteso}")
            for x in r["out"]:
                if x["tipo"] in agg and len(agg[x["tipo"]]) < 1000: agg[x["tipo"]].append(sum(1 for _, ch in x["av"] if ch == "aggressiva"))
        righe.append(f"A-K2: {gruppi} gruppi controllati (atteso 200)")
        if gruppi != 200: falli.append(f"A-K2: {gruppi} gruppi invece di 200")
        for tipo, nomeT in ((0, "torneo a 4 barche"), (1, "nazionale (5 rivali)")):
            v = agg[tipo]; m = sum(v) / len(v); dist = [v.count(i) for i in range(4)]
            righe.append(f"A-K3 {nomeT}: {len(v)} tornei, media {m:.2f} aggressivi per flotta, flotte con 0/1/2/3: {dist}")
            if len(v) < 1000: falli.append(f"A-K3 {nomeT}: solo {len(v)} tornei")
            if not 0.8 <= m <= 1.2: falli.append(f"A-K3 {nomeT}: media {m:.2f} fuori da 0,8-1,2")
        # A-K6
        car = {}; casi = 0; resti = {}
        for seme in range(1, 51):
            for circ in (None, "naz"):
                for io in ("A", "B"):
                    for i, x in enumerate(await corri(pg, AMICO, [seme, circ, io])):
                        resti[(seme, circ, io, i)] = x["resto"]
                        for n, ch in x["av"]:
                            k = (seme, n)
                            if k in car:
                                casi += 1
                                if car[k] != ch: falli.append(f"A-K6 seme {seme} {circ or 'zonale'} {io} tappa {i}: {n} {ch} invece di {car[k]}")
                            car[k] = ch
        righe.append(f"A-K6: {casi} confronti con l'amico (zonale e nazionale, pagine A e B)")
        if casi < 1000: falli.append(f"A-K6 non misurato abbastanza: {casi}")
        if VECCHIO:
            pv, ev = await apri(VECCHIO); uguali = diversi = 0
            for (seme, circ, io, i), resto in resti.items():
                if i == 0:
                    vecchi = await corri(pv, AMICO, [seme, circ, io])
                if vecchi[i]["resto"] == resto: uguali += 1
                else:
                    diversi += 1
                    if diversi <= 3: falli.append(f"A-K6 seme {seme} {circ or 'zonale'} {io} tappa {i}: venti o doti diversi dalla versione di prima")
            righe.append(f"A-K6 con la versione di prima: {uguali} tornei identici (venti, doti, numeri di guida), {diversi} diversi")
            if ev: falli.append(f"errori della pagina vecchia: {ev[:3]}")
        if errs: falli.append(f"errori della pagina: {errs[:3]}")
        await br.close()
    print(f"Browser: {nome}")
    for r in righe: print(r)
    for f in falli[:30]: print("FALLITO:", f)
    print("ESITO:", "OK" if not falli else f"{len(falli)} FALLITI")
    sys.exit(1 if falli else 0)

asyncio.run(main())
