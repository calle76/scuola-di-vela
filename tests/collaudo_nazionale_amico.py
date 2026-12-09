# Voce 126, parte 1 (docs/PROPOSTA-VOCE-126.md, soglie scritte prima del codice): il nazionale con un amico, col codice come lo zonale.
#   K2a stesso codice, stessa stagione: 20 codici del nazionale (…-EN / …-PN), Chromium contro Firefox, per chi crea (A) e per chi entra (B): tappe, venti, gruppo,
#       batterie (due da 6: A con 5 nazionali, B con gli altri 5) e tornei di ogni tappa identici; il codice si rilegge come nazionale; i 10 nazionali tutti presenti.
#   K2b stessa classifica nelle due pagine: 20 stagioni, A in Chromium e B in Firefox, tappe chiuse con risultati scritti dal collaudo e file scambiati dopo ogni tappa:
#       classifica identica dopo ogni tappa; ogni tappa ha i posti 1..12 (somma 78); le due batterie nell'ordine dei file.
#   K2c a stagione finita i rivali della finale sono 5 nazionali (mai l'amico); un codice del nazionale nella carriera è rifiutato con un messaggio; il codice
#       dello zonale si legge come prima ({seme, liv}, senza circ).
#   K7  pannello a 1360x650: finestra «Con un amico» col pulsante del nazionale, presentazione col codice, circuito con 12 righe dopo 4 tappe.
#   --vera: pagina senza #collaudo, Chromium e Firefox: entrare con un codice del nazionale e cominciare la stagione, 0 errori.
import asyncio, json, pathlib, random, sys
from playwright.async_api import async_playwright
QUI = pathlib.Path(__file__).resolve().parent
BASE = (QUI.parent / "index.html").as_uri()
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  window.__seed = v => { s = v; }; })();"""
errori = []
def no(m): errori.append(m); print("  NO  " + m, flush=True)

async def pagina(bt, coll=True, nome=""):
    ctx = await bt.new_context(viewport={"width": 1360, "height": 650}, accept_downloads=True)
    pg = await ctx.new_page(); await pg.add_init_script(SEME)
    pg.on("pageerror", lambda e: no(f"errore pagina {nome}: {e}"))
    pg.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
    await pg.goto(BASE + ("#collaudo" if coll else "")); await pg.wait_for_timeout(300)
    if coll: await pg.evaluate("() => { __sv.fast(0); }")
    return pg

VISTA = """([seme, liv, io]) => { const sv = __sv, S = sv.st.nuova({ seme, liv, io, circ: "naz" }), altro = io === "A" ? "B" : "A", can = id => id === "*" ? io : id === "@" ? altro : id;
  const tappe = S.tappe.map(t => { const b = [], col = t.col; t.bat.forEach((x, i) => { b[col[i]] = x.map(can); }); return { posto: t.posto, tws: t.tws, bat: b }; });
  const tornei = S.tappe.map((t, j) => { S.tappe.forEach((u, k) => { if (k < j) u.mio = u.bat[0].slice(); else delete u.mio; });
    const T = sv.st.torNuovo(S); return { liv: T.liv, st: T.st, regate: T.regate, av: T.av }; });
  return { codice: S.codice, circ: S.circ, liv: S.liv, gruppo: S.gruppo, canon: S.canon.map(can), tappe, tornei }; }"""

def finto(rnd, bat):   # risultati di un torneo scritti dal collaudo: 4 regate, 6 barche
    av = [{"nome": n} for n in bat[1:]]
    ris = [[dict(fin=None if rnd.random() < 0.05 else round(600 + rnd.random() * 120, 1), pp=0) for i in range(len(bat))] for _ in range(4)]
    return {"av": av, "ris": ris}

PANNELLO = """() => { const d = document.getElementById('torDlg'), q = document.getElementById('torBody'), r = d.getBoundingClientRect();
  const btn = [...q.querySelectorAll('button')].map(b => b.getBoundingClientRect().bottom);
  return { aperto: d.open, dentro: r.top >= 0 && r.bottom <= innerHeight, scorreRiquadro: d.scrollHeight - d.clientHeight, scorreContenuto: q.scrollHeight - q.clientHeight,
           larg: Math.max(d.scrollWidth - d.clientWidth, q.scrollWidth - q.clientWidth), pulsanti: btn.length && btn.every(b => b <= r.bottom && b <= innerHeight) }; }"""
def pannello(o, cosa):
    print(f"  K7 {cosa}: {o}")
    if not o["aperto"] or not o["dentro"] or o["scorreRiquadro"] > 0 or o["scorreContenuto"] > 0 or o["larg"] > 0 or not o["pulsanti"]: no(f"K7 {cosa}: {o}")

CLAS = """() => { const S = __sv.progress.stagione, io = S.io, altro = io === "A" ? "B" : "A", can = id => id === "*" ? io : id === "@" ? altro : id;
  return { cl: __sv.st.classifica(S).map(x => [can(x.id), x.p, x.tot, x.manca]), ord: S.tappe.map(t => { const o = __sv.st.ordine(S, t); return o && o.map(can); }),
           mio: S.tappe.map(t => t.mio ? t.mio.map(can) : null), amico: S.amico ? S.amico.tappe.map(o => o && o.map(can)) : null, bat: S.tappe.map(t => t.bat.map(b => b.map(can))) }; }"""

async def main():
    async with async_playwright() as p:
        ch = await p.chromium.launch(); ff = await p.firefox.launch()
        pc = await pagina(ch, nome="Chromium"); pf = await pagina(ff, nome="Firefox")
        naz = await pc.evaluate("() => __sv.st.nuova(null, 'naz').tappe[0].bat.flat().filter(id => id !== '*')")
        # K2a
        uguali = 0
        for k in range(20):
            seme = (k * 104729 + 12345) % (1 << 30); liv = "esperti" if k % 2 else "principianti"
            v = {}
            for nome, pg in (("C", pc), ("F", pf)):
                for io in "AB": v[nome + io] = await pg.evaluate(VISTA, [seme, liv, io])
            stessi = v["CA"] == v["FA"] and v["CB"] == v["FB"]
            strutt = all(v["CA"][x] == v["CB"][x] for x in ("codice", "liv", "gruppo", "canon", "tappe"))
            letto = await pc.evaluate("c => __sv.st.leggi(c)", v["CA"]["codice"])
            forma = all(len(t["bat"]) == 2 and len(t["bat"][0]) == 6 and len(t["bat"][1]) == 6 and t["bat"][0][0] == "A" and t["bat"][1][0] == "B"
                        and sorted(x for b in t["bat"] for x in b[1:]) == sorted(v["CA"]["gruppo"]) for t in v["CA"]["tappe"])
            tornei = all(len(T["av"]) == 5 for T in v["CA"]["tornei"])
            if stessi and strutt and forma and tornei and v["CA"]["circ"] == "naz" and v["CA"]["codice"].endswith("N") and letto == {"seme": seme, "liv": liv, "circ": "naz"} and len(v["CA"]["gruppo"]) == 10:
                uguali += 1
            else: no(f"K2a codice {v['CA']['codice']}: browser uguali {stessi}, A e B uguali {strutt}, batterie {forma}, tornei a 6 {tornei}, codice riletto {letto}")
        print(f"K2a: {uguali} codici su 20 con la stessa stagione in Chromium e Firefox, per chi crea e per chi entra")
        if uguali != 20: no(f"K2a: {uguali} su 20")
        # K2b
        rnd = random.Random(41); ok = 0; tappe = 0
        for k in range(20):
            seme = (k * 7919 + 4242) % (1 << 30)
            for pg, io in ((pc, "A"), (pf, "B")):
                await pg.evaluate("([seme, io]) => { const sv = __sv; delete sv.progress.torneo; sv.progress.stagione = sv.st.nuova({ seme, liv: 'esperti', io, circ: 'naz' }); }", [seme, io])
            buono = True
            for j in range(4):
                for pg in (pc, pf):
                    bat = await pg.evaluate("j => __sv.progress.stagione.tappe[j].bat[0]", j)
                    await pg.evaluate("T => __sv.st.chiudi(T)", finto(rnd, bat))
                fa = await pc.evaluate("() => __sv.st.file(__sv.progress.stagione)"); fb = await pf.evaluate("() => __sv.st.file(__sv.progress.stagione)")
                ea = await pc.evaluate("t => __sv.st.carica(__sv.progress.stagione, t)", fb); eb = await pf.evaluate("t => __sv.st.carica(__sv.progress.stagione, t)", fa)
                if ea or eb: no(f"K2b stagione {k} tappa {j + 1}: file rifiutato: {ea} / {eb}"); buono = False; continue
                ca = await pc.evaluate(CLAS); cb = await pf.evaluate(CLAS)
                if ca["cl"] != cb["cl"] or ca["ord"] != cb["ord"]: no(f"K2b stagione {k} tappa {j + 1}: classifiche diverse"); buono = False
                for c in (ca, cb):
                    for i in range(j + 1):
                        o = c["ord"][i]
                        if len(o) != 12 or sorted(o) != sorted(x for b in c["bat"][i] for x in b): no(f"K2b stagione {k} tappa {i + 1}: {len(o)} concorrenti"); buono = False
                        if [x for x in o if x in c["bat"][i][0]] != c["mio"][i] or [x for x in o if x in c["bat"][i][1]] != c["amico"][i]: no(f"K2b stagione {k} tappa {i + 1}: batterie non nell'ordine dei file"); buono = False
                    if sum(x[2] for x in c["cl"]) != 78 * (j + 1): no(f"K2b stagione {k} dopo la tappa {j + 1}: somma {sum(x[2] for x in c['cl'])}"); buono = False
                tappe += 1
            fin = await pc.evaluate("() => __sv.progress.finaleRivali")
            if not fin or len(fin) != 5 or any(x not in naz for x in fin): no(f"K2c stagione {k}: rivali della finale {fin}"); buono = False
            if buono: ok += 1
        print(f"K2b: {ok} stagioni su 20 con la stessa classifica nelle due pagine dopo ogni tappa ({tappe} tappe scambiate); finale: 5 nazionali, mai l'amico")
        if ok != 20: no(f"K2b: {ok} su 20")
        # K2c
        z = await pc.evaluate("() => __sv.st.leggi(__sv.st.codice(12345, 'esperti'))")
        print(f"  K2c codice dello zonale riletto: {z}")
        if z != {"seme": 12345, "liv": "esperti"}: no(f"K2c codice dello zonale: {z}")
        # K7 e rifiuto in carriera
        await pc.evaluate("() => { delete __sv.progress.stagione; delete __sv.progress.torneo; __sv.torApri(); document.getElementById('stCirc').click(); document.getElementById('stAmico').click(); }")
        n = await pc.evaluate("() => !!document.getElementById('stCreaN')")
        if not n: no("K7 pulsante del nazionale assente nel gioco libero")
        pannello(await pc.evaluate(PANNELLO), "finestra «Con un amico» col pulsante del nazionale"); await pc.screenshot(path=str(QUI / "output" / "nazionale_amico_codice.png"))
        await pc.evaluate("() => document.getElementById('stCreaN').click()")
        t = await pc.evaluate("() => document.getElementById('torBody').innerText")
        if "Nazionale con un amico" not in t: no("K7 presentazione: manca «Nazionale con un amico»")
        pannello(await pc.evaluate(PANNELLO), "presentazione col codice del nazionale"); await pc.screenshot(path=str(QUI / "output" / "nazionale_amico_presentazione.png"))
        await pc.evaluate("() => document.getElementById('stInizia').click()")
        for j in range(4):
            bat = await pc.evaluate("j => __sv.progress.stagione.tappe[j].bat[0]", j)
            await pc.evaluate("T => __sv.st.chiudi(T)", finto(rnd, bat))
        await pc.evaluate("() => { const S = __sv.progress.stagione, o = S.io === 'A' ? 'B' : 'A'; S.amico = { nome: 'Alessandro Massimil', tappe: S.tappe.map(t => t.bat[1].slice()) }; __sv.torApri(); document.getElementById('stCirc').click(); }")
        pannello(await pc.evaluate(PANNELLO), "circuito nazionale con un amico dopo 4 tappe"); await pc.screenshot(path=str(QUI / "output" / "nazionale_amico_circuito.png"))
        await pc.evaluate("() => document.getElementById('torDlg').close()")
        await pc.evaluate("() => localStorage.setItem('scuolaVelaModo', 'carriera')"); await pc.reload(); await pc.wait_for_timeout(300); await pc.evaluate("() => __sv.fast(0)")
        car = await pc.evaluate("""() => { const d = document.getElementById('torDlg'); if (!d.open) d.showModal(); __sv.st.amico(''); const n = !!document.getElementById('stCreaN');
          document.getElementById('stCodIn').value = '7K2M9Q-EN'; document.getElementById('stEntra').click();
          return { pulsanteNaz: n, msg: (document.querySelector('#torBody .manca') || {}).textContent || '' }; }""")
        print(f"  K2c in carriera: {car}")
        if car["pulsanteNaz"] or "gioco libero" not in car["msg"]: no(f"K2c carriera: {car}")
        await ch.close(); await ff.close()
        if "--vera" in sys.argv:
            for nome, bt in (("Chromium", p.chromium), ("Firefox", p.firefox)):
                br = await bt.launch(); n0 = len(errori)
                pg = await pagina(br, coll=False, nome=nome)
                await pg.evaluate("() => { const m = document.querySelector('#modoSel button[data-v=libero]'); m && m.click(); }")
                await pg.evaluate("() => { const d = document.querySelector('#livSel [data-v=deriva]'); d && d.click(); document.getElementById('goTor').click(); }"); await pg.wait_for_timeout(100)
                await pg.evaluate("() => { document.getElementById('stCirc').click(); document.getElementById('stAmico').click(); }")
                await pg.fill("#stCodIn", "7k2m9q-en"); await pg.evaluate("() => document.getElementById('stEntra').click()")
                testo = await pg.evaluate("() => document.getElementById('torBody').innerText")
                await pg.evaluate("() => document.getElementById('stInizia').click()"); await pg.wait_for_timeout(100)
                tit = await pg.evaluate("() => document.getElementById('torTitle').textContent")
                print(f"pagina vera {nome}: «{tit}», codice nel testo: {'7K2M9Q-EN' in testo}, errori {len(errori) - n0}")
                if tit != "Tappa 1 di 4" or "7K2M9Q-EN" not in testo or len(errori) > n0: no(f"pagina vera {nome}")
                await br.close()
    print("\nESITO:", "OK" if not errori else f"FALLITO ({len(errori)})")
    sys.exit(1 if errori else 0)   # 9 dic 2026 (voce 170): prima usciva sempre con 0 e il giro, che decide dal codice d'uscita, lo segnava OK anche FALLITO
asyncio.run(main())
