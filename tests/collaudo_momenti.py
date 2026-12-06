# Momento decisivo più vario (1.4.5; voce 162, docs/PROPOSTA-VOCE-162.md, criteri scritti prima del codice, 6 dic 2026).
# D1 varietà: regate del torneo col pilota (rivali principianti, semi dati): il tipo del momento decisivo (il segno più pesante) non supera il 70% delle regate
#    che ne hanno uno, e ognuno dei quattro tipi (guadagnati, persi, salto, manovra) vince almeno una volta.
# D2 posti persi, caso costruito (dati passati a rivCandidati): 2 posti persi fra 50 e 70 s: c'è il candidato «persi», col tratto che comincia a 50 s ±5 s.
# D3 salto, caso costruito: vento che gira di 20° a 100 s; guadagno sulla flotta dopo: «preso bene»; perdita: «preso male»; tratto a 100 s ±5 s.
#    (Nella proposta «bene» era «sulle mure della rotta ottimale»: cambiato col metro, sulla flotta, perché la rotta ottimale costa circa 1 s di calcolo; dichiarato nel CHANGELOG.)
# D4 manovra pulita: nelle regate di D1 nessuna manovra scelta con un'altra manovra del giocatore entro 15 s, e almeno 5 manovre scelte (il controllo non è vuoto).
# D5 boa: «giro di boa» se e solo se una boa è girata entro 10 s dalla manovra scelta.
# D6 schermata finale a 1360x650 con la frase breve più lunga possibile: riquadro dentro la finestra, niente scorrimento (la frase intera resta nella moviola).
# R1 (1.4.6, oss. 164): il file della regata ha una riga «momento_decisivo» per ogni momento, il decisivo per primo (file aperto, o l'ultimo salvato se la registrazione si è già chiusa).
# Più: nessun errore di pagina, e la pagina senza #collaudo si apre senza errori. Uso: collaudo_momenti.py [primo seme=9001] [ultimo=9040]
import asyncio, pathlib, sys, os, collections
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = open(ROOT / "tests/collaudo_moviola.py").read(); SEME = src.split('SEME = """')[1].split('"""')[0]
CORSA = """async (seme) => { const sv = __sv, dt = 1 / 60; sv.simTime = 0; __seed(seme); document.getElementById("torGo").click();
  const R = sv.R, me = R.boats[0]; while (R.t < 1500 && me.fin === null && !me.dnf){ sv.pilota(dt); sv.run(dt, 1); }
  return { fin: me.fin, dec: riv.segni.filter(g => g.dec).map(g => ({ t: g.t, tipo: g.tipo, peso: g.peso || 0, label: g.label, breve: g.breve || g.label, primo: !!g.primo })).sort((a, b) => b.primo - a.primo),
           man: riv.manT.map(x => x[0]), boe: riv.boeT.slice(), riga: document.getElementById("finDecTxt").textContent,
           reg: (sv.ses && sv.ses.on ? sv.ses.lines : typeof regPezzi !== "undefined" && regPezzi.length ? regPezzi[regPezzi.length - 1].testo.split(String.fromCharCode(10)) : []).filter(l => l.startsWith("E ") && l.includes(" momento_decisivo ")) }; }"""   # il file aperto, o quello già chiuso (se il giocatore arriva ultimo si chiude subito)
COSTRUITO = """() => {
  const fila = (n, f) => { const L = []; for (let t = 0; t <= n; t++) L.push(f(t)); return L; }, salva = [riv.pos1, riv.manT, riv.boeT], out = {};
  /* D2: 4 barche; rivali a 4 m/s, il giocatore a 4 m/s tranne fra 50 e 70 s (1 m/s): perde 60 m e 2 posti (da 1° a 3°) */
  let me = 1000; riv.pos1 = fila(200, t => { if (t > 0) me -= (t > 50 && t <= 70) ? 1 : 4; const r = 1000 - 4 * t + 5; return [t, t < 55 ? 1 : t < 70 ? 2 : 3, [me, r, r + 20, r + 40], 0]; });
  riv.manT = []; riv.boeT = []; out.D2 = rivCandidati();
  for (const v of [5, 3]){ let m = 1000; /* D3: vento da 0 a 20 gradi a 100 s; dopo il salto il giocatore va a v m/s, i rivali a 4 */
    riv.pos1 = fila(220, t => { if (t > 0) m -= t > 100 ? v : 4; const r = 1000 - 4 * t; return [t, 2, [m, r - 30, r + 30, r + 60], t < 100 ? 0 : 20]; });
    out["D3_" + v] = rivCandidati(); }
  [riv.pos1, riv.manT, riv.boeT] = salva; return out; }"""
D6 = """() => { const txt = "Momento decisivo: salto di vento preso male, 59:59.";   /* la frase breve più lunga possibile (anche «3 posti guadagnati in 25 s» e «strambata pulita a 59:59» sono più corte) */
  const ov = document.getElementById("finOv"), riga = document.getElementById("finDecRow"); riga.hidden = false; document.getElementById("finDecTxt").textContent = txt;
  const r = ov.getBoundingClientRect(), q = ov.firstElementChild || ov;
  return { visto: !ov.hidden && r.width > 0, dentro: r.top >= 0 && r.bottom <= innerHeight && r.left >= 0 && r.right <= innerWidth,
           scorre: Math.max(ov.scrollHeight - ov.clientHeight, q.scrollHeight - q.clientHeight, ov.scrollWidth - ov.clientWidth, document.documentElement.scrollHeight - innerHeight) }; }"""
async def main():
    br = os.environ.get("BROWSER", "chromium"); ko = []; a = int(sys.argv[1]) if len(sys.argv) > 1 else 9001; z = int(sys.argv[2]) if len(sys.argv) > 2 else 9040
    def chk(c, m):
        print("  OK " if c else "  NO ", m, flush=True)
        if not c: ko.append(m)
    async with async_playwright() as p:
        b = await getattr(p, br).launch(); vince = collections.Counter(); nman = viol = boa_ko = 0; errs = []; reg_ok = reg_n = 0
        for seme in range(a, z + 1):
            pg = await b.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.add_init_script(SEME); await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(200)
            await pg.evaluate("() => { __sv.fast(0); __sv.store = 'scuolaVelaSim.v1'; __sv.torApri(); }")
            r = await pg.evaluate(CORSA, seme); d = r["dec"]
            print(br, seme, "arrivo", r["fin"] and round(r["fin"]), [(g["tipo"], round(g["peso"])) for g in d], "|", r["riga"], flush=True)
            if d: vince[d[0]["tipo"]] += 1
            if d:   # R1 (1.4.6, oss. 164): nel file una riga per momento, il decisivo per primo, col testo della moviola
                reg_n += 1; ok = len(r["reg"]) == len(d) and r["reg"][0].split(" momento_decisivo ")[1].startswith("1 " + d[0]["tipo"] + " ") and r["reg"][0].endswith(d[0]["label"])
                reg_ok += ok
                if not ok: print("    file:", r["reg"], flush=True)
            if d and not (d[0]["primo"] and d[0]["peso"] >= max(g["peso"] for g in d) and r["riga"] == d[0]["breve"] + "." and sum(g["label"].startswith("Il momento decisivo") for g in d) == 1):
                ko.append(f"riga finale o momento decisivo sbagliati, seme {seme}"); print("  NO  riga finale:", r["riga"], d, flush=True)
            for g in d:
                if g["tipo"] != "manovra": continue
                nman += 1; altre = [t for t in r["man"] if abs(t - g["t"]) <= 15]
                if len(altre) != 1: viol += 1; print("    manovra non pulita:", g["label"], altre, flush=True)
                if ("giro di boa" in g["label"]) != any(abs(t - g["t"]) <= 10 for t in r["boe"]): boa_ko += 1; print("    boa sbagliata:", g["label"], r["boe"], flush=True)
            if seme == a:
                c = await pg.evaluate(COSTRUITO)
                p2 = [x for x in c["D2"] if x["tipo"] == "persi"]
                chk(p2 and abs(p2[0]["t"] - 10 - 50) <= 5 and "2 posti persi" in p2[0]["txt"], f"D2 posti persi costruiti: {p2[:1]}")
                for v, att in ((5, "bene"), (3, "male")):
                    s3 = [x for x in c[f"D3_{v}"] if x["tipo"] == "salto"]
                    chk(s3 and abs(s3[0]["t"] - 100) <= 5 and ("preso " + att) in s3[0]["txt"] and "20°" in s3[0]["txt"], f"D3 salto di 20° preso {att}: {s3[:1]}")
                s6 = await pg.evaluate(D6)
                chk(s6["visto"] and s6["dentro"] and s6["scorre"] <= 0, f"D6 schermata finale con la frase più lunga a 1360x650: {s6}")
            await pg.close()
        tot = sum(vince.values())
        print("momento decisivo per tipo:", dict(vince), "su", tot, "regate", flush=True)
        chk(tot >= 20 and max(vince.values()) <= 0.7 * tot, f"D1a nessun tipo oltre il 70%: {dict(vince)} su {tot}")
        chk(all(vince[k] >= 1 for k in ("guadagnati", "persi", "salto", "manovra")), f"D1b ogni tipo vince almeno una volta: {dict(vince)}")
        chk(viol == 0 and nman >= 5, f"D4 manovre scelte pulite: {nman - viol} su {nman} (servono almeno 5)")
        chk(boa_ko == 0 and nman >= 5, f"D5 «giro di boa» solo con una boa entro 10 s: {boa_ko} sbagliate su {nman}")
        chk(reg_n >= 20 and reg_ok == reg_n, f"R1 momenti nel file della regata: {reg_ok} su {reg_n} regate")
        chk(not errs, f"errori di pagina: {errs[:2]}")
        pg = await b.new_page(viewport={"width": 1360, "height": 650}); e2 = []; pg.on("pageerror", lambda e: e2.append(str(e)))
        await pg.goto((ROOT / "index.html").as_uri()); await pg.wait_for_timeout(500)
        chk(not e2 and await pg.evaluate("() => typeof window.__sv") == "undefined", f"pagina senza #collaudo: {e2[:2]}")
        await b.close()
    print("ESITO", br, "FALLITO (" + str(len(ko)) + ")" if ko else "OK"); sys.exit(1 if ko else 0)
asyncio.run(main())
