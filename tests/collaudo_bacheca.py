# Voce 128, pezzo 1 (docs/PROPOSTA-VOCE-128.md, soglie scritte prima del codice): la bacheca.
#   T1 premi dai fatti: 48 tornei costruiti dal collaudo con i fatti noti (linea a 0,8 / 1,0 / 1,2 s, fuori linea, contatti con colpa tua o sua, ultimo alla
#      prima boa e poi primo / quarto, penalità e giri): i premi di bacPremi uguali a quelli calcolati qui, in tutti.
#   T2 coppa challenge: 30 sequenze di finali (albo d'oro a caso, da 1 a 30 finali): la bacheca dice chi la tiene e, se l'hai persa, chi te l'ha tolta: giusto in tutte.
#   T4 salvataggio senza bacheca (come prima della 1.3.91) e con un albo d'oro: la bacheca si apre, nasce vuota di coppe e mostra le finali dell'albo.
#   T6 pannello a 1360x650 col caso peggiore (tutte le coppe, 30 finali, tanti amici), Chromium e Firefox.
#   T3 momento decisivo (pezzo 2, segno sulla moviola): nelle 4 regate di T8, per browser, il segno c'è se e solo se il giocatore ha guadagnato posti in 25 s, ed è nel tratto
#      col guadagno più grande (ricalcolato qui dai posti registrati); «Rivedi» parte dal primo segno che non è il momento decisivo (o dal via), come prima.
#   T3b (1.3.94, voce 128 pezzo 4, Ale 1 dic): nelle stesse regate la riga «Il momento decisivo…» a fine regata c'è se e solo se c'è il segno, con la stessa scritta,
#      «Guardalo» apre la moviola 10 s prima del segno (inizio del tratto), il riquadro di fine regata sta dentro la finestra 1360x650.
#   T8 un torneo vero col pilota (4 regate): a torneo chiuso «Nuovo in bacheca» elenca la coppa (se sul podio) e i premi di bacPremi, e la bacheca li conta.
import asyncio, itertools, pathlib, random, sys
from playwright.async_api import async_playwright
QUI = pathlib.Path(__file__).resolve().parent
BASE = (QUI.parent / "index.html").as_uri()
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  window.__seed = v => { s = v; }; })();"""
errori = []
def no(m): errori.append(m); print("  NO  " + m, flush=True)
PANNELLO = """() => { const d = document.getElementById('torDlg'), q = document.getElementById('torBody'), r = d.getBoundingClientRect();
  const btn = [...q.querySelectorAll('button')].map(b => b.getBoundingClientRect().bottom);
  return { aperto: d.open, dentro: r.top >= 0 && r.bottom <= innerHeight, scorreRiquadro: d.scrollHeight - d.clientHeight, scorreContenuto: q.scrollHeight - q.clientHeight,
           larg: Math.max(d.scrollWidth - d.clientWidth, q.scrollWidth - q.clientWidth), pulsanti: btn.length && btn.every(b => b <= r.bottom && b <= innerHeight) }; }"""
def pannello(o, cosa):
    print(f"  T6 {cosa}: {o}")
    if not o["aperto"] or not o["dentro"] or o["scorreRiquadro"] > 0 or o["scorreContenuto"] > 0 or o["larg"] > 0 or not o["pulsanti"]: no(f"T6 {cosa}: {o}")

def torneo(linea, fuori, colpa, rimonta, pen):   # 4 regate, 4 barche; i fatti messi nella regata 2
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

CORRI = """async () => { const sv = __sv, dt = 1 / 60;
  document.getElementById("torGo").click();
  const R = sv.R, me = R.boats[0];
  while (R.t < 1500 && R.boats.some(b => b.fin === null && !b.dnf)){ if (me.fin === null && !me.dnf) sv.pilota(dt); sv.run(dt, 1); }
  if (me.fin === null && !me.dnf) return { fallita: "pilota non arrivato" };
  const rv = sv.riv, dec = rv.segni.filter(g => g.dec).map(g => ({ t: g.t, label: g.label, breve: g.breve || g.label, primo: !!g.primo, peso: g.peso || 0 })).sort((a, b) => b.primo - a.primo), /* 1.4.5 (voce 162): il primo e' il momento decisivo */ pos1 = rv.pos1.slice(), t0 = rv.all[0].t;
  const primo = rv.segni.find(g => g.t >= t0 && !g.dec), atteso = Math.min(Math.max((primo ? primo.t : 0) - 10 - t0, 0), rv.all[rv.all.length - 1].t - t0);
  const riga = document.getElementById("finDecRow"), fo = document.getElementById("finOv").getBoundingClientRect();
  const dRiga = { vista: !riga.hidden, testo: document.getElementById("finDecTxt").textContent, finDentro: fo.top >= 0 && fo.bottom <= innerHeight && fo.left >= 0 && fo.right <= innerWidth };
  if (!riga.hidden){ document.getElementById("finDec").click(); dRiga.pos = rv.pos; dRiga.atteso = dec.length ? Math.min(Math.max(dec[0].t - 10 - t0, 0), rv.all[rv.all.length - 1].t - t0) : null; dRiga.aperta = rv.on; document.getElementById("movEsc").click(); }
  document.getElementById("finRev").click(); const inizio = rv.pos; document.getElementById("movEsc").click();
  document.getElementById("rTor").click(); return { ok: true, dec, pos1, inizio, atteso, dRiga }; }"""
def deciso(pos1):
    best = None
    for i in range(len(pos1)):
        for j in range(i + 1, len(pos1)):
            if pos1[j][0] - pos1[i][0] > 25: break
            g = pos1[i][1] - pos1[j][1]
            if g > 0 and (best is None or g > best[0]): best = (g, pos1[i][0])
    return best

async def main():
    async with async_playwright() as p:
        for nomeB, bt in (("Chromium", p.chromium), ("Firefox", p.firefox)):
            br = await bt.launch(); pg = await br.new_page(viewport={"width": 1360, "height": 650}); await pg.add_init_script(SEME)
            pg.on("pageerror", lambda e: no(f"errore pagina {nomeB}: {e}"))
            await pg.goto(BASE + "#collaudo"); await pg.wait_for_timeout(300); await pg.evaluate("() => __sv.fast(0)")
            # T1
            casi = list(itertools.product([0.8, 1.0, 1.2], [False, True], [None, "t", "s"], [None, "primo", "quarto"], [None, "pp", "g"]))
            random.Random(5).shuffle(casi); casi = casi[:48]; giusti = 0
            for c in casi:
                v = await pg.evaluate("T => __sv.st.bac.premi(T)", torneo(*c))
                if v == atteso(*c): giusti += 1
                else: no(f"T1 {nomeB} {c}: {v}, atteso {atteso(*c)}")
            print(f"T1 {nomeB}: {giusti} tornei su {len(casi)} con i premi giusti")
            # T2
            rnd = random.Random(11); ok2 = 0
            for k in range(30):
                n = 1 + k; albo = [{"v": rnd.choice(["*", "Chiara Benedetti", "Andrea Tosi", "*"]), "pos": 1} for _ in range(n)]
                t = await pg.evaluate("""a => { const pr = __sv.progress; pr.albo = a; delete pr.bacheca; const d = document.getElementById('torDlg'); if (!d.open) d.showModal(); __sv.st.bac.mostra(() => {}); return document.getElementById('torBody').innerText; }""", albo)
                det = albo[-1]["v"]; tolta = None
                for i in range(n - 1, 0, -1):
                    if albo[i - 1]["v"] == "*" and albo[i]["v"] != "*": tolta = albo[i]["v"]; break
                buono = ("la tiene tu" in t) if det == "*" else (f"la tiene {det}" in t and ((f"Te l'ha tolta {tolta}" in t) if tolta else "Te l'ha tolta" not in t))
                if buono: ok2 += 1
                else: no(f"T2 {nomeB} albo {[x['v'] for x in albo]}: «{t[:300]}»")
            print(f"T2 {nomeB}: {ok2} sequenze su 30 col detentore giusto (e chi te l'ha tolta)")
            # T4
            t = await pg.evaluate("""() => { const pr = __sv.progress; delete pr.bacheca; pr.albo = [{ v: 'Andrea Tosi', pos: 2 }]; __sv.st.bac.mostra(() => {}); return document.getElementById('torBody').innerText; }""")
            if "Andrea Tosi" not in t or "Coppa del circuito" in t: no(f"T4 {nomeB}: «{t[:200]}»")
            else: print(f"T4 {nomeB}: salvataggio senza bacheca aperto, albo mostrato")
            # T6 caso peggiore
            await pg.evaluate("""() => { const pr = __sv.progress, sv = __sv.st.bac; delete pr.bacheca; pr.albo = Array.from({ length: 30 }, (_, i) => ({ v: i % 3 ? 'Chiara Benedetti' : '*', pos: 1 }));
              ['torneo', 'tappa', 'zon', 'naz', 'fin'].forEach(t => [1, 2, 3].forEach(p => { for (let i = 0; i < 12; i++) sv.coppa(t, p); }));
              pr.bacheca.premi = { partenza: 120, fair: 99, rimonta: 7, pulito: 45 }; pr.bacheca.ultima = '2026-11-30';
              ['Alessandro Massimil', 'Lucio', 'Giovanni Battista', 'Maria'].forEach((n, i) => { for (let k = 0; k < 5; k++) pr.bacheca.amici['C' + i + k] = { nome: n, tu: k % 2 + 1, lui: 2 - k % 2 }; });
              __sv.st.bac.mostra(() => {}); }""")
            pannello(await pg.evaluate(PANNELLO), f"{nomeB} bacheca piena")
            await pg.screenshot(path=str(QUI / "output" / f"bacheca_{nomeB}.png"))
            # T8
            await pg.evaluate("() => { document.getElementById('torDlg').close(); const pr = __sv.progress; delete pr.bacheca; delete pr.torneo; delete pr.stagione; __sv.torApri(); }")
            for r in range(4):
                await pg.evaluate("s => __seed(s)", 7700 + r)
                x = await pg.evaluate(CORRI)
                if "fallita" in x: no(f"T8 {nomeB} regata {r + 1}: {x['fallita']}"); continue
                b = deciso(x["pos1"]); d = x["dec"]
                if d and d[0]["peso"] > 0:   # 1.4.5 (voce 162): momenti nuovi; da 1 a 3, uno solo «Il momento decisivo», il piu' pesante, pesi da DEC_MIN (10 m) in su
                    ok3 = 1 <= len(d) <= 3 and d[0]["primo"] and d[0]["peso"] >= max(g["peso"] for g in d) and d[0]["label"].startswith("Il momento decisivo: ") and all(not g["label"].startswith("Il momento decisivo") and g["peso"] >= 10 for g in d[1:]) and d[-1]["peso"] >= 10
                else:   # ripiego: come nella 1.4.4
                    ok3 = (b is None and not d) or (b is not None and len(d) == 1 and abs(d[0]["t"] - 10 - b[1]) < 1e-6 and f"{b[0]} post" in d[0]["label"])
                ok3 = ok3 and abs(x["inizio"] - x["atteso"]) < 1e-6 and len(x["pos1"]) > 30
                print(f"  T3 {nomeB} regata {r + 1}: {len(x['pos1'])} posti registrati, guadagno massimo {b and b[0]}, segno {d and d[0]['label']}, Rivedi da {x['inizio']:.1f} s (atteso {x['atteso']:.1f})")
                if not ok3: no(f"T3 {nomeB} regata {r + 1}: {b} / {d} / {x['inizio']} {x['atteso']}")
                q = x["dRiga"]   # T3b (1.3.94, voce 128 pezzo 4): la riga a fine regata se e solo se c'è il segno, stessa scritta, «Guardalo» apre la moviola all'inizio del tratto
                ok3b = q["vista"] == bool(d) and q["finDentro"] and (not d or (q["testo"] == d[0]["breve"] + "." and q["aperta"] and abs(q["pos"] - q["atteso"]) < 1e-6))
                print(f"  T3b {nomeB} regata {r + 1}: riga {'vista' if q['vista'] else 'nascosta'} «{q['testo']}», Guardalo da {q.get('pos')} (atteso {q.get('atteso')}), riquadro dentro la finestra {q['finDentro']}")
                if not ok3b: no(f"T3b {nomeB} regata {r + 1}: {q} / {d}")
            v = await pg.evaluate("""() => { const T = __sv.tor, att = __sv.st.bac.premi(T), B = __sv.progress.bacheca, el = document.getElementById('bacNuovi');
              return { pos: T.fine && T.fine.pos, nuovi: T.fine && T.fine.nuovi, att, premi: B.premi, coppe: B.coppe, scritto: el ? el.textContent : null }; }""")
            print(f"T8 {nomeB}: posto {v['pos']}, nuovo in bacheca {v['nuovi']}, premi attesi {v['att']}, bacheca {v['premi']} {v['coppe']}")
            nomi = {"partenza": "Partenza perfetta", "fair": "Fair play", "rimonta": "Rimonta", "pulito": "Senza penalità"}
            ok8 = v["pos"] is not None and all(("premio " + nomi[a]) in v["nuovi"] for a in v["att"]) and all(v["premi"].get(a) == 1 for a in v["att"])
            ok8 = ok8 and ((v["pos"] <= 3) == any("Trofeo del circolo" in n for n in v["nuovi"])) and (not v["nuovi"] or (v["scritto"] and "Nuovo in bacheca" in v["scritto"]))
            if not ok8: no(f"T8 {nomeB}: {v}")
            pannello(await pg.evaluate(PANNELLO), f"{nomeB} torneo finito con «Nuovo in bacheca»")
            await br.close()
    print("\nESITO:", "OK" if not errori else f"FALLITO ({len(errori)})")
    sys.exit(1 if errori else 0)   # 9 dic 2026 (voce 170): prima usciva sempre con 0 e il giro, che decide dal codice d'uscita, lo segnava OK anche FALLITO
asyncio.run(main())
