# La finale subito, prima degli sponsor, e i tornei lunghi a 4 regate (1.3.83, voce 103 tappa a, docs/PROPOSTA-CARRIERA-TAPPA-A.md; criteri scritti prima).
#   B2 10 nazionali in carriera chiusi fra i primi 6 (costruiti, semi 7001-...): prima della finale 0 offerte, «Inizia la stagione» spento («prima la finale»), dal menu del torneo
#      si apre la finale, 10 su 10; finale corsa (risultati scritti qui, registrati da torRegistra): offerte uscite (almeno 2, almeno una zonale), albo + 1, 10 su 10
#   B3 5 di quei 10 si ritirano dalla finale prima di correrla (pulsante «Ritirati»): albo + 1 col posto 6 e vincitore fra gli altri 5, offerte uscite, diritto chiuso, 5 su 5
#   B4 10 nazionali chiusi oltre il 6° posto: offerte subito, albo + 1 senza il tuo posto, vincitore fra i primi 6 della classifica e scritto a fine stagione, 10 su 10;
#      1000 estrazioni a semi fissi: vincitore sempre fra i 6
#   C1 salvataggio della 1.3.82 col diritto e le offerte già uscite (senza finaleSp): finale apribile, offerte non rifatte dopo la finale, «Inizia la stagione» come prima
#   A3 un torneo lungo salvato con 3 regate finisce dopo la 3ª, senza scarto
#   A4 marcatura costruita: in un torneo lungo di 4 regate scatta solo prima della 4ª (2 risultati: nessuna; 3 risultati con un duello aperto: sì)
#   D2 a 1360x650, pagina senza #collaudo: fine del nazionale con «Corri la finale» e finale finita con 4 regate a 6 barche e «Lo sponsor», 0 px di eccesso
# Uso: python tests/collaudo_finale_subito.py   (BROWSER=firefox per Firefox)
import asyncio, json, os, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (ROOT / "index.html").as_uri()
BR = os.environ.get("BROWSER", "chromium")
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
BREV = {"done": {}, "best": {}, "clean": {}, "exam": {"superato": True, "voto": 30, "n": 34, "ripasso": []}, "brevetto": {"data": "2026-11-15"}, "dvBenvenuto": "2026-11-15"}
fail, casi = [], {}
def chk(parte, ok, testo):
    casi[parte] = casi.get(parte, 0) + 1
    print(("ok      " if ok else "FALLITO ") + testo, flush=True)
    if not ok: fail.append(testo)

# un nazionale in carriera costruito: in ogni tappa sei al posto m della tua batteria (1-6); torna posto, offerte, finaleSp
NAZ = """([seme, m]) => { __seed(seme); delete progress.finale; delete progress.finaleSp; delete progress.torneo; tor = null; torBozza = null;
  progress.sponsor = { c: { g: 3, circ: "naz", nome: SP_NOMI[3][0], durata: 1, ob: [{ t: "posto", n: 8 }], esiti: [] }, offerte: [], storia: [] };
  const S = progress.stagione = stNuova(null, "naz");
  for (let k = 0; k < 4; k++){ const tp = stTappa(S), T = torNuovo(S, tp.bat[0].length - 1), nomi = ["*", ...T.av.map(a => a.nome)];
    T.ris = [0, 1, 2, 3].map(() => nomi.map((id, i) => ({ fin: i === 0 ? m : i < m ? i : i + 1, pp: 0 }))); stChiudiTappa(T); }
  const cl = stClassifica(S);
  return { pos: S.fine.pos, top6: cl.slice(0, 6).map(x => x.id), off: progress.sponsor.offerte.length, sp: !!progress.finaleSp, finV: S.fine.finV || null, albo: alb().length }; }"""
STATO_ST = """() => { stMostra("", true); const b = document.getElementById("stInizia"), sp = document.querySelector(".st-circ span:last-child");
  const fuori = { dis: !!(b && b.disabled), testo: sp ? sp.textContent : "" }; stMostra(""); fuori.fine = document.querySelector(".st-p") ? document.querySelector(".st-p").textContent : "";
  fuori.corri = !!document.getElementById("stFinale"); return fuori; }"""
CORRI_FIN = """() => { torApri(); const T = tor || torBozza; if (!T || !T.finale) return { finale: false };
  tor = progress.torneo = T; torBozza = null; const n = T.av.length + 1;
  for (let k = 0; k < torN(T); k++) torRegistra(Array.from({ length: n }, (_, i) => ({ fin: 100 + ((i + k) % n), pp: 0 })));
  const D = progress.sponsor; return { finale: true, fine: !!T.fine, off: D.offerte.length, zon: D.offerte.some(o => o.circ === "zon"), sp: !!progress.finaleSp, diritto: !!progress.finale, albo: alb().length, ultimo: alb()[alb().length - 1] }; }"""

async def main():
    async with async_playwright() as p:
        b = await getattr(p, BR).launch(); errs = []
        async def pagina(hash_="#collaudo", modo="carriera"):
            ctx = await b.new_context(viewport={"width": 1360, "height": 650}); q = await ctx.new_page(); q.on("pageerror", lambda x: errs.append(str(x)))
            q.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
            await q.add_init_script(SEME); await q.goto(BASE + hash_)
            await q.evaluate("([m, d]) => { localStorage.clear(); localStorage.setItem('scuolaVelaModo', m); localStorage.setItem('scuolaVelaLivello', 'deriva'); localStorage.setItem('scuolaVelaCarriera.v1', d); }", [modo, json.dumps(BREV)])
            await q.reload(); await q.wait_for_timeout(300); return ctx, q
        ctx, q = await pagina()
        # ---- B2 e B3
        dentro = fuori = rit = 0; posti = []; seme = 7000; ok2a = ok2b = ok3 = 0
        while dentro < 10 and seme < 7200:
            seme += 1; m = 2 + seme % 4
            d = await q.evaluate(NAZ, [seme, m])
            if d["pos"] > 6: continue
            dentro += 1; posti.append(d["pos"])
            s = await q.evaluate(STATO_ST)
            a = d["off"] == 0 and d["sp"] and s["dis"] and "prima la finale" in s["testo"] and s["corri"] and "ora la finale" in s["fine"]
            if dentro <= 5:   # B3: ritiro prima di correrla
                r = await q.evaluate("""() => { torApri(); const T = tor || torBozza, n0 = alb().length; if (!T || !T.finale) return { finale: false };
                  torMostra(""); const bt = document.getElementById("torRit"); if (!bt) return { finale: true, bottone: false }; bt.click();
                  const u = alb()[alb().length - 1]; return { finale: true, bottone: true, albo: alb().length - n0, pos: u.pos, vinc: T.av.map(x => x.nome).includes(u.v), off: progress.sponsor.offerte.length, sp: !!progress.finaleSp, diritto: !!progress.finale }; }""")
                ok = r.get("finale") and r.get("bottone") and r["albo"] == 1 and r["pos"] == 6 and r["vinc"] and r["off"] >= 2 and not r["sp"] and not r["diritto"]
                ok3 += ok; ok2a += a
                if not (ok and a): print(f"  B2/B3 seme {seme} ({d['pos']}°): prima {d} {s}; ritiro {r}", flush=True)
            else:
                n0 = d["albo"]; r = await q.evaluate(CORRI_FIN)
                ok = r["finale"] and r["fine"] and r["off"] >= 2 and r["zon"] and not r["sp"] and not r["diritto"] and r["albo"] == n0 + 1
                ok2a += a; ok2b += ok
                if not (ok and a): print(f"  B2 seme {seme} ({d['pos']}°): prima {d} {s}; dopo {r}", flush=True)
        print(f"B2/B3: posti nel nazionale {posti}", flush=True)
        chk("B2", any(4 <= x <= 6 for x in posti) and any(x <= 3 for x in posti), f"B2 posti visti {sorted(set(posti))}: servono sia 1-3 sia 4-6 (se no il metro non misura i primi 6)")
        chk("B2", dentro == 10 and ok2a == 10, f"B2 prima della finale: giusto in {ok2a} nazionali su {dentro} (attesi 10)")
        chk("B2", ok2b == 5, f"B2 dopo la finale corsa: offerte e albo giusti in {ok2b} su 5")
        chk("B3", ok3 == 5, f"B3 ritiro dalla finale: giusto in {ok3} su 5")
        # ---- B4
        ok4 = n4 = 0; seme = 7500
        while n4 < 10 and seme < 7700:
            seme += 1
            d = await q.evaluate(NAZ, [seme, 6])
            if d["pos"] <= 6: continue
            n4 += 1; s = await q.evaluate(STATO_ST)
            u = await q.evaluate("() => alb()[alb().length - 1]")
            ok = d["off"] >= 2 and not d["sp"] and d["finV"] in d["top6"] and u == {"v": d["finV"], "pos": None} and "ha vinto" in s["fine"] and not s["corri"]
            ok4 += ok
            if not ok: print(f"  B4 seme {seme}: {d} {s} albo {u}", flush=True)
        chk("B4", n4 == 10 and ok4 == 10, f"B4 nazionale oltre il 6°: giusto in {ok4} su {n4}")
        r = await q.evaluate("""() => { const S = progress.stagione, ids = stClassifica(S).slice(0, 6).map(x => x.id), c = {}; let fuori = 0;
            for (let s = 0; s < 1000; s++){ __seed(80000 + s); const v = stEstrai(ids, S)[0]; c[v] = (c[v] || 0) + 1; if (!ids.includes(v)) fuori++; }
            return { fuori, conta: ids.map(id => c[id] || 0) }; }""")
        chk("B4", r["fuori"] == 0 and sum(r["conta"]) == 1000, f"B4 1000 estrazioni: fuori dai 6 {r['fuori']}; vittorie dal 1° al 6° della classifica {r['conta']}")
        # ---- C1: salvataggio della 1.3.82
        r = await q.evaluate("""() => { __seed(7900); delete progress.finaleSp; delete progress.torneo; tor = null; torBozza = null;
            progress.sponsor = { c: null, offerte: [], storia: [] };
            const S = progress.stagione = stNuova(null, "naz"); for (const tp of S.tappe) tp.ord = stEstrai(tp.bat.flat()); S.fine = { pos: 2 };
            progress.finale = true; progress.finaleRivali = stClassifica(S).filter(x => x.id !== "*").slice(0, 5).map(x => x.id);
            progress.sponsor.offerte = spOfferteDa([3, 4]); const prima = JSON.stringify(progress.sponsor.offerte.map(o => o.nome));
            stMostra("", true); const dis = document.getElementById("stInizia").disabled, testo = document.querySelector(".st-circ span:last-child").textContent;
            torApri(); torMostra(""); const bott = !!document.getElementById("finApri"); document.getElementById("finApri").click();
            const T = torBozza; tor = progress.torneo = T; torBozza = null;
            for (let k = 0; k < torN(T); k++) torRegistra(Array.from({ length: 6 }, (_, i) => ({ fin: 100 + i, pp: 0 })));
            return { bott, finale: !!T.finale, dis, testo, uguali: JSON.stringify(progress.sponsor.offerte.map(o => o.nome)) === prima, sp: !!progress.finaleSp }; }""")
        chk("C1", r["bott"] and r["finale"] and r["dis"] and "prima scegli lo sponsor" in r["testo"] and r["uguali"] and not r["sp"], f"C1 salvataggio della 1.3.82: {r}")
        # ---- A3 e A4 (gioco libero)
        await ctx.close(); ctx, q = await pagina(modo="libero")
        r = await q.evaluate("""() => { __seed(7950); const T = torNuovo(); T.n = 3; T.lungo = true; T.regate = T.regate.slice(0, 3); tor = progress.torneo = T;
            for (let k = 0; k < 3; k++) torRegistra([0, 1, 2, 3].map(i => ({ fin: 100 + ((i + k) % 4), pp: 0 })));
            return { fine: !!T.fine, reg: T.ris.length, sc: torSerie(T.ris).map(x => x.sc) }; }""")
        chk("A3", r["fine"] and r["reg"] == 3 and all(x == -1 for x in r["sc"]), f"A3 torneo salvato con 3 regate: {r}")
        r = await q.evaluate("""() => { __seed(7960); tor = null; delete progress.torneo; const T = torNuovo(); T.n = 4; T.lungo = true;
            const riga = ord => ord.map(p => ({ fin: p, pp: 0 }));
            T.ris = [riga([1, 2, 3, 4]), riga([2, 1, 3, 4])]; const due = marcaScelta(T);
            T.ris.push(riga([1, 2, 4, 3])); const tre = marcaScelta(T); return { due, tre }; }""")
        chk("A4", r["due"] == -1 and r["tre"] >= 0, f"A4 marcatura costruita (torneo lungo di 4): dopo 2 regate {r['due']}, dopo 3 {r['tre']}")
        await ctx.close()
        # ---- D2: pagina senza #collaudo
        ctx, q = await pagina(hash_="")
        ECC = "() => { const d = document.getElementById('torDlg'), b = document.getElementById('torBody'), r = d.getBoundingClientRect(); return [Math.max(d.scrollHeight - d.clientHeight, b.scrollHeight - b.clientHeight), d.scrollWidth - d.clientWidth, Math.max(0, Math.round(r.bottom - innerHeight)), Math.max(0, Math.round(-r.top))]; }"
        d = await q.evaluate(NAZ, [7001, 1])
        await q.evaluate("() => { const d = document.getElementById('torDlg'); if (!d.open) d.showModal(); stMostra(''); }")
        z1 = await q.evaluate(ECC); c1 = await q.evaluate("() => !!document.getElementById('stFinale')")
        r = await q.evaluate(CORRI_FIN); await q.evaluate("() => { const d = document.getElementById('torDlg'); torMostra(''); if (!d.open) d.showModal(); }")
        z2 = await q.evaluate(ECC); c2 = await q.evaluate("() => [!!document.getElementById('finSp'), document.querySelectorAll('table.tor thead th').length, tor.n, typeof window.__sv]")
        chk("D2", max(z1) <= 0 and c1 and d["pos"] <= 6, f"D2 fine del nazionale ({d['pos']}°) con «Corri la finale» {c1}: eccesso {z1}")
        chk("D2", max(z2) <= 0 and c2[0] and c2[1] == 7 and c2[2] == 4 and c2[3] == "undefined", f"D2 finale finita (Lo sponsor, colonne, regate, __sv) {c2}: eccesso {z2}")
        await ctx.close(); await b.close()
        chk("errori", not errs, f"errori della pagina: {errs[:3]}")
    print(f"\n{BR}: controlli {casi}")
    print("ESITO:", "FALLITO" if fail else "OK")
    sys.exit(1 if fail else 0)
asyncio.run(main())
