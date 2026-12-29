# Sponsor a contratto (1.3.9, tappa 4, docs/PROPOSTA-SPONSOR.md, criteri S1-S7 scritti prima). Pagina con #collaudo, carriera; stagioni «a numeri»:
# a ogni tappa l'ordine della tua batteria esce dallo stesso sorteggio dei rivali (stEstrai, tu con forza 0), e la tappa si chiude con stChiudiTappa.
#   S1 gli obiettivi dicono il vero: 200 stagioni (con tappe lasciate a caso): ogni obiettivo «raggiunto»/«mancato» ricontrollato qui sui dati salvati
#      (classifica, ordine di ogni tappa, tappe lasciate), 0 errori
#   S2 i gradini seguono la regola: le stesse stagioni in fila come una carriera (si accetta un'offerta a caso): ogni insieme di offerte a fine contratto è quello
#      della tabella, ricalcolato qui; mai sotto il gradino 1; sempre almeno 2 offerte, almeno una zonale
#   S3 obiettivi né impossibili né regalati: per ogni tipo, giocatore a forza 0, 2000 stagioni: raggiunto fra il 20% e l'80% (soglia della proposta);
#      «nessuna tappa lasciata» non si misura così (dipende solo da chi gioca) e si riporta a parte
#   S4 il Fiocco: primi 3 del nazionale → offerta, 200 su 200 di quei casi; altrimenti mai (a stato pulito)
#   S5 ricarica a metà contratto: uguale; «Azzera i progressi» lo cancella; un salvataggio della 1.2.39 col diritto si apre con l'offerta del gradino 3; il nazionale
#      senza sponsor nazionale non si apre, con sì
#   S6 le regate non cambiano: polare.js, raffiche_e_virate.js, impronta1b.js, collaudo_stagione e collaudo_nazionale (lanciati a parte)
#   S8 (1.3.75, Ale 27 nov) al rinnovo un solo obiettivo di posto: migliorare il posto appena fatto (migl = posto, n = posto - 1, o 1); ogni «davanti a» ha lo sponsor
#      del rivale (sp), diverso da quello dell'offerta e dello stesso gradino; almeno 10 rinnovi e 10 «davanti» controllati, 0 errori
#   S9 (1.4.95, dalla revisione separata della 1.4.94) a stagione finita: di un contratto di due stagioni dice «finita la 1ª» (non «questa è la 2ª») coi risultati della prima; un contratto firmato dopo la fine
#      non si giudica sulla stagione già corsa: gli obiettivi sono da fare finché non si corre; 20 stagioni. Col nazionale finito fra i primi 6 e la finale ancora da correre dice già com'è andata, sia di un
#      contratto di una stagione sia alla prima e alla seconda di due (l'esito si scrive dopo la finale); almeno 8 casi per tipo
#   S7 lo sponsor a 1360x650 con 3 offerte, un contratto con 2 obiettivi e il Fiocco: 0 px di eccesso; Chromium e Firefox, pagina senza #collaudo; 0 errori
import asyncio, json, os, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (ROOT / "index.html").as_uri()
BR = os.environ.get("BROWSER", "chromium")
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
BREV = {"done": {}, "best": {}, "clean": {}, "exam": {"superato": True, "voto": 30, "n": 34, "ripasso": []}, "brevetto": {"data": "2026-11-15"}, "dvBenvenuto": "2026-11-15"}   # 1.3.23: il benvenuto in Deriva già visto (lo controlla collaudo_carriera_file)
fail, casi = [], {}
def chk(parte, ok, testo):
    casi[parte] = casi.get(parte, 0) + 1
    if not ok: fail.append(testo); print("FALLITO " + testo, flush=True)

# una stagione a numeri; lascia: probabilità di lasciare una tappa. Ritorna i dati per il ricontrollo
STAG = """([circ, lascia]) => { const S = progress.stagione = stNuova(null, circ);
  for (let k = 0; k < 4; k++){ const tp = stTappa(S);
    if (Math.random() < lascia){ stChiudiTappa(null); continue; }
    const T = torNuovo(S, tp.bat[0].length - 1), o = stEstrai(tp.bat[0]), nomi = ["*", ...T.av.map(a => a.nome)];
    T.ris = [0, 1, 2, 3].map(() => nomi.map(id => ({ fin: o.indexOf(id) + 1, pp: 0 }))); stChiudiTappa(T); }
  const fin = !!progress.finaleSp; if (fin){ finNumeri(progress.finaleRivali, 6); finChiudiSp(); delete progress.finale; } /* 1.3.83: fra i primi 6 del nazionale le offerte arrivano dopo la finale (qui lasciata) */
  const cl = stClassifica(S);
  return { circ, cl: cl.map(x => [x.id, x.tot]), ordini: S.tappe.map(t => stOrdine(S, t)), rit: S.tappe.map(t => !!t.rit), pos: S.fine.pos }; }"""

FERMA = "  const fin = !!progress.finaleSp;"; TAPPE = "\n".join(r for r in STAG.split("\n") if not r.startswith(FERMA)); assert TAPPE != STAG   # le quattro tappe e basta: fra i primi 6 del nazionale la finale resta da correre
def verifica(ob, d):   # l'obiettivo sui dati salvati, fatto qui
    ids = [x[0] for x in d["cl"]]
    if ob["t"] == "posto": return ids.index("*") + 1 <= ob["n"]
    if ob["t"] == "podio": return any(not r and 0 < o.index("*") + 1 <= 3 for o, r in zip(d["ordini"], d["rit"]) if "*" in o)
    if ob["t"] == "ritiri": return not any(d["rit"])
    return ids.index("*") < ids.index(ob["r"])

def regola(c, esiti):   # i gradini delle offerte a fine contratto, dalla tabella della proposta
    tutti = all(all(e) for e in esiti); qualcuno = any(any(e) for e in esiti)
    g = c["g"]; gr = sorted({g, min(4, g + 1)}) if tutti else [g] if qualcuno else [max(1, g - 1)]
    return gr

async def main():
    async with async_playwright() as p:
        b = await getattr(p, BR).launch(); errs = []
        async def pagina(salv=BREV, hash_="#collaudo"):
            ctx = await b.new_context(viewport={"width": 1360, "height": 650}); q = await ctx.new_page(); q.on("pageerror", lambda x: errs.append(str(x)))
            q.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
            await q.add_init_script(SEME); await q.goto(BASE + hash_)
            await q.evaluate("d => { localStorage.clear(); localStorage.setItem('scuolaVelaModo', 'carriera'); localStorage.setItem('scuolaVelaLivello', 'deriva'); if (d) localStorage.setItem('scuolaVelaCarriera.v1', d); }", json.dumps(salv) if salv else None)
            await q.reload(); await q.wait_for_timeout(300); return ctx, q
        # ---- S1, S2, S4: una carriera di 200 stagioni a numeri
        ctx, q = await pagina()
        await q.evaluate("() => __seed(4242)")
        n_ob = err1 = err2 = fio_si = fio_ok = 0; viste_g = set(); passi = 0; n_rin = n_dav = err8 = 0
        NOMI = await q.evaluate("() => SP_NOMI")
        for k in range(200):
            D = await q.evaluate("() => JSON.parse(JSON.stringify(spDati()))")
            if D["offerte"]:   # si accetta un'offerta a caso
                i = await q.evaluate("O => Math.random() < 0.5 ? O.indexOf(Math.max(...O)) : Math.floor(Math.random() * O.length)", [o["g"] for o in D["offerte"]])   # metà delle volte la più alta: così la carriera arriva anche al gradino 4
                await q.evaluate("i => { const D = spDati(), o = D.offerte[i]; D.c = { ...o, esiti: [] }; D.offerte = []; }", i)
                D = await q.evaluate("() => JSON.parse(JSON.stringify(spDati()))")
            c = D["c"]; circ = c["circ"] if c else "zon"
            fio_prima = D.get("fiocco", False)
            d = await q.evaluate(STAG, [circ, 0.08])
            D2 = await q.evaluate("() => JSON.parse(JSON.stringify(spDati()))")
            if c:
                viste_g.add(c["g"])
                es = (D2["c"]["esiti"][-1] if D2["c"] else D2["storia"][-1]["esiti"][-1])
                for ob, v in zip(c["ob"], es):
                    n_ob += 1
                    if verifica(ob, d) != v: err1 += 1; print(f"  S1 stagione {k}: {ob} → gioco {v}, qui {verifica(ob, d)}", flush=True)
                if not D2["c"]:   # contratto finito: le offerte
                    passi += 1; att = regola(c, D2["storia"][-1]["esiti"]); og = [o["g"] for o in D2["offerte"]]
                    base = og[:len(att)]
                    ok = base == att and len(og) >= 2 and any(o["circ"] == "zon" for o in D2["offerte"]) and min(og) >= 1
                    if not ok: err2 += 1; print(f"  S2 stagione {k}: contratto {c['g']} esiti {D2['storia'][-1]['esiti']} → offerte {og}, attese {att} (+ riempimento)", flush=True)
                    for o in D2["offerte"]:
                        if o.get("rinnovo"):
                            n_rin += 1; po = [x for x in o["ob"] if x["t"] == "posto"]
                            if len(po) != 1 or po[0].get("migl") != d["pos"] or po[0]["n"] != max(1, d["pos"] - 1): err8 += 1; print(f"  S8 stagione {k}: rinnovo dopo il {d['pos']}° → {o['ob']}", flush=True)
            else:
                att = [2, 3] if d["pos"] <= 3 else [1, 2]; og = [o["g"] for o in D2["offerte"]]
                passi += 1
                if og[:2] != att: err2 += 1; print(f"  S2 prima stagione {k}: {d['pos']}° → offerte {og}, attese {att}", flush=True)
            for o in D2["offerte"]:
                for x in o["ob"]:
                    if x["t"] == "davanti":
                        n_dav += 1
                        if not x.get("sp") or x["sp"] == o["nome"] or x["sp"] not in NOMI[o["g"]]: err8 += 1; print(f"  S8 stagione {k}: {o['nome']} gradino {o['g']} → {x}", flush=True)
            if circ == "naz" and not fio_prima:
                if d["pos"] <= 3: fio_si += 1; fio_ok += 1 if D2.get("fiocco") else 0
                elif D2.get("fiocco"): fio_ok -= 1000
            if circ == "zon" and not fio_prima and D2.get("fiocco"): fio_ok -= 1000
        print(f"S1: {n_ob} obiettivi ricontrollati, {err1} sbagliati; S2: {passi} passaggi di offerte, {err2} sbagliati, gradini dei contratti visti {sorted(viste_g)}; S4: nazionali fra i primi 3 {fio_si}, Fiocco offerto {fio_ok}", flush=True)
        chk("S1", n_ob >= 200 and err1 == 0, f"S1 {n_ob} obiettivi, {err1} sbagliati")
        print(f"S8: rinnovi controllati {n_rin}, «davanti» controllati {n_dav}, sbagliati {err8}", flush=True)
        chk("S8", n_rin >= 10 and n_dav >= 10 and err8 == 0, f"S8 rinnovi {n_rin}, davanti {n_dav}, sbagliati {err8}")
        chk("S2", passi >= 50 and err2 == 0 and viste_g == {1, 2, 3, 4}, f"S2 {passi} passaggi, {err2} sbagliati, gradini visti {sorted(viste_g)}")
        chk("S4", fio_ok == fio_si, f"S4 Fiocco lungo la carriera: {fio_ok} su {fio_si}")
        # S4 costruito: 30 nazionali in cui finisci primo in ogni tappa e 30 in cui finisci ultimo, a stato pulito
        f4 = await q.evaluate("""() => { const r = { si: 0, no: 0 };
            for (const vinci of [true, false]) for (let s = 0; s < 30; s++){ progress.sponsor = { c: { g: 3, circ: "naz", nome: "x", durata: 1, ob: [{ t: "posto", n: 8 }], esiti: [] }, offerte: [], storia: [] };
              const S = progress.stagione = stNuova(null, "naz");
              for (let k = 0; k < 4; k++){ const tp = stTappa(S), T = torNuovo(S, tp.bat[0].length - 1), nomi = ["*", ...T.av.map(a => a.nome)];
                T.ris = [0, 1, 2, 3].map(() => nomi.map((id, i) => ({ fin: vinci ? i + 1 : (i === 0 ? 99 : i), pp: 0 }))); stChiudiTappa(T); }
              if (progress.finaleSp){ finChiudiSp(); delete progress.finale; } /* 1.3.83 */
              if (!!progress.sponsor.fiocco === (S.fine.pos <= 3)) r[vinci ? "si" : "no"]++; }
            return r; }""")
        chk("S4", f4["si"] == 30 and f4["no"] == 30, f"S4 Fiocco costruito: giusto in {f4['si']} nazionali vinti su 30 e {f4['no']} persi su 30")
        print("S4 costruito:", f4, flush=True)
        # ---- S3: forza 0, 2000 stagioni per circuito
        r = await q.evaluate("""() => { const out = {}; const conta = (k, v) => { out[k] = out[k] || [0, 0]; out[k][0] += v ? 1 : 0; out[k][1]++; };
            for (const circ of ["zon", "naz"]) for (let s = 0; s < 2000; s++){ const S = stNuova(null, circ);
              for (const tp of S.tappe) tp.ord = stEstrai(tp.bat.flat());
              S.fine = { pos: stClassifica(S).findIndex(x => x.id === "*") + 1 };
              const g = circ === "zon" ? [1, 2] : [3, 4];
              for (const gg of g) for (const d of [1, 2]) for (const ob of spObiettivi(gg, d)) if (ob.t !== "ritiri") conta(circ + " " + (ob.t === "posto" ? "entro il " + ob.n + "°" : ob.t === "davanti" ? "davanti a un rivale" : "podio di tappa"), spStato(ob, S).ok); }
            return out; }""")
        for k, (a, n) in sorted(r.items()):
            print(f"S3 {k}: {a} su {n} ({100 * a / n:.0f}%)", flush=True)
            chk("S3", 0.2 <= a / n <= 0.8, f"S3 {k}: {100 * a / n:.0f}% (soglia 20-80%)")
        await ctx.close()
        # ---- S9
        ctx, q = await pagina(); LEGGE = "() => { spMostra(() => {}); return document.getElementById('torBody').innerText.replace(/\\s+/g, ' '); }"; ESITI = ("raggiunto", "mancato", "dopo 4 tappe"); n9 = [0] * 4
        for k in range(20):
            await q.evaluate("s => { __seed(s); delete progress.stagione; const D = spDati(); D.c = { ...spOfferta(1, 2), circ: 'zon', durata: 2, esiti: [] }; D.offerte = []; D.storia = []; }", 900 + k)
            await q.evaluate(STAG, ["zon", 0]); t = await q.evaluate(LEGGE); n9[0] += "(finita la 1ª)" in t and "(questa è" not in t and any(e in t for e in ESITI)
            await q.evaluate("() => { progress.stagione = stNuova(null, 'zon'); }"); t = await q.evaluate(LEGGE); n9[1] += "(questa è la 2ª)" in t and not any(e in t for e in ESITI)
            await q.evaluate(STAG, ["zon", 0]); await q.evaluate(LEGGE); await q.evaluate("() => { document.getElementById('spOk' + progress.sponsor.offerte.findIndex(o => o.circ === 'zon')).click(); }")
            t = (await q.evaluate(LEGGE)).split("Contratto finito")[0]; n9[2] += t.count("Obiettivo: ") == await q.evaluate("() => progress.sponsor.c.ob.length") and not any(e in t for e in ESITI)
            await q.evaluate("() => { progress.stagione = stNuova(null, 'zon'); }"); t = (await q.evaluate(LEGGE)).split("Contratto finito")[0]; n9[3] += not any(e in t for e in ESITI)
        f9 = {}
        for tipo, durata, gia, scritta in (("una stagione", 1, 0, None), ("prima di due", 2, 0, "(finita la 1ª)"), ("seconda di due", 2, 1, "(finita la 2ª)")):
            v = f9[tipo] = [0, 0]
            for k in range(40):   # circa una su quattro finisce fra i primi 6
                await q.evaluate("([s, d, g]) => { __seed(s); delete progress.stagione; delete progress.finaleSp; delete progress.finale; const D = spDati(); D.c = { ...spOfferta(3, d), circ: 'naz', durata: d, esiti: g ? [[true, true]] : [] }; D.offerte = []; D.storia = []; }", [950 + k, durata, gia])
                await q.evaluate(TAPPE, ["naz", 0.1])
                if not await q.evaluate("() => finAttesa()"): continue
                t = await q.evaluate(LEGGE); v[0] += 1; v[1] += any(e in t for e in ESITI) and "Obiettivo: " not in t and "(questa è" not in t and (scritta is None or scritta in t)
        print("S9 finale ancora da correre (casi, giusti):", f9, flush=True); chk("S9", all(a == g >= 8 for a, g in f9.values()), f"S9 «Lo sponsor» con la finale ancora da correre: {f9}")
        print(f"S9 su 20: finita la prima di due {n9[0]}, cominciata la seconda {n9[1]}, contratto nuovo a stagione finita {n9[2]}, cominciata la stagione dopo {n9[3]}", flush=True)
        chk("S9", n9 == [20] * 4, f"S9 «Lo sponsor» a stagione finita: giusti {n9} su 20"); await ctx.close()
        # ---- S5
        ctx, q = await pagina()
        await q.evaluate("() => __seed(77)"); await q.evaluate(STAG, ["zon", 0]); await q.evaluate("() => { const D = spDati(), o = D.offerte[0]; D.c = { ...o, durata: 2, esiti: [] }; D.offerte = []; }")
        await q.evaluate(STAG, ["zon", 0]); await q.evaluate("() => saveProgress()")
        prima = await q.evaluate("() => JSON.stringify(progress.sponsor)"); await q.reload(); await q.wait_for_timeout(300); dopo = await q.evaluate("() => JSON.stringify(progress.sponsor)")
        chk("S5", prima == dopo and json.loads(dopo)["c"] and len(json.loads(dopo)["c"]["esiti"]) == 1, f"S5 ricarica a metà contratto: uguale {prima == dopo}")
        await q.evaluate("() => { showMenu(); document.getElementById('resetProg').click(); }"); await q.wait_for_timeout(100)
        chk("S5", await q.evaluate("() => !progress.sponsor"), "S5 «Azzera i progressi» cancella lo sponsor")
        await ctx.close()
        v139 = {**BREV, "stagioneFatta": {"pos": 2}, "nazionale": True, "zonalePrimo": "Marta Ferraresi", "deriva": {"data": "2026-11-15", "strada": "piazzamento"}}
        ctx, q = await pagina(v139)
        await q.click("#goTor"); await q.click("#stCirc"); await q.wait_for_timeout(100)
        o = await q.evaluate("() => ({ g: progress.sponsor.offerte.map(o => o.g), naz: document.getElementById('stNaz').disabled, inizia: document.getElementById('stInizia').disabled })")
        chk("S5", 3 in o["g"] and o["naz"] and o["inizia"], f"S5 salvataggio della 1.2.39 col diritto: offerte {o['g']}, nazionale spento {o['naz']}, stagione ferma finché non si sceglie {o['inizia']}")
        await q.click("#stSponsor"); i3 = await q.evaluate("() => progress.sponsor.offerte.findIndex(o => o.g === 3)"); await q.click(f"#spOk{i3}"); await q.click("#spIndietro"); await q.wait_for_timeout(100)
        o = await q.evaluate("() => ({ naz: document.getElementById('stNaz').disabled, zon: document.getElementById('stZon').disabled, tit: document.getElementById('torTitle').textContent })")
        chk("S5", not o["naz"] and o["zon"] and "nazionale" in o["tit"], f"S5 con lo sponsor nazionale: {o}")
        await ctx.close()
        # 1.3.12: lo stesso salvataggio con una stagione IN CORSO (prima lo sponsor nasceva vuoto e l'offerta del gradino 3 non arrivava più)
        TAPPA1 = """() => { const S = progress.stagione, tp = stTappa(S); const T = torNuovo(S, tp.bat[0].length - 1), o = stEstrai(tp.bat[0]), nomi = ["*", ...T.av.map(a => a.nome)];
          T.ris = [0, 1, 2, 3].map(() => nomi.map(id => ({ fin: o.indexOf(id) + 1, pp: 0 }))); stChiudiTappa(T); return !!S.fine; }"""
        LEGGI = "() => ({ g: progress.sponsor ? progress.sponsor.offerte.map(o => o.g) : null, naz: document.getElementById('stNaz').disabled })"
        for circ in ("naz", "zon"):
            ctx, q = await pagina(v139)
            await q.evaluate("c => { progress.stagione = stNuova(null, c); }", circ); await q.evaluate(TAPPA1)
            await q.evaluate("() => { delete progress.sponsor; saveProgress(); }"); await q.reload(); await q.wait_for_timeout(300)
            if circ == "naz":   # il nazionale in corso si finisce, poi si torna a «Stagione»; 1.3.83: fra i primi 6 prima la finale (qui lasciata)
                while not await q.evaluate(TAPPA1): pass
                await q.evaluate("() => { if (progress.finaleSp){ finNumeri(progress.finaleRivali, 6); finChiudiSp(); delete progress.finale; } saveProgress(); }"); await q.click("#goTor"); await q.click("#stCirc"); await q.wait_for_timeout(100)
            else:               # lo zonale in corso: si guarda «Lo sponsor», poi si lascia la stagione
                await q.click("#goTor"); await q.click("#stCirc"); await q.click("#stSponsor"); await q.click("#spIndietro"); await q.click("#stLascia"); await q.wait_for_timeout(100)
                await q.click("#stCirc"); await q.wait_for_timeout(100)
            o = await q.evaluate(LEGGI)
            chk("S5", bool(o["g"]) and 3 in o["g"], f"S5 salvataggio della 1.2.39 col diritto e una stagione in corso ({circ}): offerte {o['g']}")
            await ctx.close()
        # ---- S7
        pieno = {**BREV, "sponsor": {"c": {"g": 4, "circ": "naz", "nome": "Cantiere Tre Gabbiani", "durata": 2, "ob": [{"t": "posto", "n": 5}, {"t": "podio"}], "esiti": [[True, False]]},
                 "offerte": [{"g": 4, "circ": "naz", "nome": "Cantiere Tre Gabbiani", "durata": 1, "ob": [{"t": "posto", "n": 11, "migl": 12}, {"t": "podio"}], "rinnovo": True},   # 1.3.75: le frasi nuove più lunghe nel caso peggiore
                             {"g": 3, "circ": "naz", "nome": "Trasporti Maestrale Blu", "durata": 2, "ob": [{"t": "posto", "n": 10}]},
                             {"g": 2, "circ": "zon", "nome": "Cartiera di Valle Ventosa", "durata": 1, "ob": [{"t": "posto", "n": 5}, {"t": "davanti", "r": "Tommaso Brunelli", "sp": "Corderia del Faro Vecchio"}]}],
                 "storia": [{"nome": "Vetreria Isola Chiara", "g": 4, "durata": 1, "esiti": [[True, True]], "esito": "tutti"}], "fiocco": True}}
        ctx, q = await pagina(pieno, hash_="")
        await q.click("#goTor"); await q.click("#stCirc"); await q.wait_for_timeout(100); await q.click("#stSponsor"); await q.wait_for_timeout(150)
        m = await q.evaluate("""() => { const d = document.getElementById('torDlg'), bd = document.getElementById('torBody'), r = d.getBoundingClientRect();
            return { dentro: r.top >= 0 && r.bottom <= innerHeight, scorre: Math.max(d.scrollHeight - d.clientHeight, bd.scrollHeight - bd.clientHeight), larg: d.scrollWidth - d.clientWidth,
              offerte: document.querySelectorAll('#torBody .sp-off').length, sv: typeof window.__sv }; }""")
        chk("S7", m["dentro"] and m["scorre"] <= 0 and m["larg"] <= 0 and m["offerte"] == 3 and m["sv"] == "undefined", f"S7 lo sponsor a 1360x650, senza #collaudo: {m}")
        print("S7:", m, flush=True)
        await ctx.close()
        chk("S7", not errs, f"S7 errori della pagina: {errs[:3]}")
        await b.close()
    print("casi per parte:", casi)
    if fail: print(f"ESITO: FALLITO ({len(fail)})"); sys.exit(1)
    if any(casi.get(k, 0) == 0 for k in ("S1", "S2", "S3", "S4", "S5", "S7", "S9")): print("ESITO: NON VALIDA (una parte senza casi)"); sys.exit(1)
    print("ESITO: OK"); sys.exit(0)
asyncio.run(main())
