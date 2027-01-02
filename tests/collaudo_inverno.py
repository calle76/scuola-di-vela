# La stagione corta e l'inverno (voce 141, js/inverno.js, 1.4.92; docs/PROPOSTA-INVERNO-DI-PROVA.md §3): solo ?prova in carriera.
#   K2 / K4  STAG carriere di 3 stagioni con risultati inventati qui: ogni frase letta dalla finestra vera e confrontata con quella rifatta in Python dai risultati (non dal diario); almeno 20 casi per storia, tutti i rami visti
#   K3 stesso seme, con e senza una storia aperta: 10 regate identiche al bit (tappa della stagione corta);  K6 senza ?prova: 10 regate e il salvataggio come alla 1.4.91, sponsor compresi
#   K5 pagina chiusa col riquadro aperto e dopo la scelta: 10 su 10 stessa storia, una riga sola, scelta salvata;  K7 salvataggi della prova di prima (nazionale lungo con lo sponsor, finale in attesa) finiscono come sono nati
#   K9 (1.4.95, Ale: «Non esiste più zonale e nazionale. È solo una stagione unica.»): nella prova, in carriera, le due parole non si leggono più in nessuna finestra della stagione; nella v1.4.94
#      si leggevano (è il metro), e il resto dei testi è uguale parola per parola
#   K8 riquadri a 1360x650, testi più lunghi: 0 px di eccesso;  G il giro coi pulsanti veri: stagione, tappa da 2 regate, inverno, scelta, stagione dopo;  C la riga del Coach dopo un contatto
# Uso: python tests/collaudo_inverno.py [K2 K3 K5 K6 K7 K8 K9 G C]   (BROWSER=firefox; STAG=90; SEME0=9200)
import os, pathlib, random, re, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
from guida_vecchia import GUIDA_VECCHIA
ROOT = pathlib.Path(__file__).resolve().parents[1]; RIF = "v1.4.91"
BR = os.environ.get("BROWSER", "chromium"); STAG = int(os.environ.get("STAG", 90)); S0 = int(os.environ.get("SEME0", 9200))
QUALI = sys.argv[1:] or ["K2", "K3", "K5", "K6", "K7", "K8", "K9", "G", "G2", "C"]
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
SEME += " addEventListener('DOMContentLoaded', () => { if (typeof AVV !== 'undefined') { AVV.riempie = () => false; if (typeof spoNasce !== 'undefined') spoNasce = () => {}; } });" # 1.5.4: qui le storie della lista (js/storie.js) restano spente: prenderebbero i posti vuoti; le prova collaudo_storie.py
bad = []
def chk(ok, m):
    print(("OK   " if ok else "FALLITO ") + m, flush=True)
    if not ok: bad.append(m)
SALVATO = "() => JSON.parse(MEMORIA.getItem(STORE) || '{}')"
INIZIO = "s => { __seed(s); setModo('carriera'); __sv.fast(0); progress.stagione = ivnStagione(); Object.assign(progress.diario.nuo, { sc: 0, es: 'resta' }); saveProgress(); }" # 1.4.97: il nuovo, gia' risposto e senza seguito: qui le tappe si registrano senza «Vai» e la sua riga resterebbe; la prova collaudo_nuovo.py (U5)
APRI = "() => { tor = null; __sv.torApri(); return document.getElementById('torBody').innerText; }"
BOX = "() => { const b = document.getElementById('invBox'); return b ? [...b.querySelectorAll('p')].map(p => p.innerText) : null; }"
TAPPA = "() => { const T = torNuovo(progress.stagione); tor = progress.torneo = T; return { n: T.n, nomi: T.av.map(a => a.nome) }; }"
FINALE = "() => { const T = torNuovoFinale(); tor = progress.torneo = T; return { n: T.n, nomi: T.av.map(a => a.nome) }; }"
REG = "r => { torRegistra(r); }"
CORRI = """seme => { const sv = __sv, dt = 1 / 60; __seed(seme); document.getElementById('torGo').click(); const R = sv.R, me = R.boats[0];
  while (me.fin === null && !me.dnf && R.t < 1500){ sv.pilota(dt); sv.run(dt, 1); } sv.torChiudi();
  return R.boats.map(b => [b.fin, b.pp || 0, !!b.dnf, !!b.dsq, b.S.x, b.S.y, b.S.h].join()).join('|'); }"""
num = lambda x: str(int(x)) if x == int(x) else str(x).replace(".", ",")
punti = lambda x: num(x) + (" punto" if x == 1 else " punti")
def righe(rnd, forza, giri, toc):
    """una regata inventata: [tu, 5 rivali]; forza: quanto vai forte (0-1)"""
    ris = [{"fin": round(500 + rnd.uniform(0, 100) * (1 - forza), 1), "pp": 0}] + [{"fin": round(500 + rnd.uniform(0, 100), 1), "pp": 0} for _ in range(5)]
    while len({r["fin"] for r in ris}) < 6:
        for r in ris: r["fin"] = round(r["fin"] + rnd.choice([0, .1, .2]), 1)
    for r in ris[1:]:
        if rnd.random() < toc: r["c"] = rnd.choice(["s", "t", "st"])
    colpe = sum(r.get("c", "").count("t") for r in ris[1:])
    if colpe: ris[0]["g" if giri else "pp"] = colpe * (2 if giri else 1)
    if giri and colpe and rnd.random() < .3: ris[0]["dsq"] = True; ris[0]["fin"] = None
    return ris
def serie(tutte):
    """punti della serie, regole di regata riscritte: 7 a chi non arriva, 1,4 a penalità, scarto da 4 regate"""
    P = []
    for ris in tutte: P.append([7 if r["fin"] is None else min(7, 1 + sum(o["fin"] is not None and o["fin"] < r["fin"] for o in ris) + 1.4 * r["pp"]) for r in ris])
    tot = [sum(p[i] for p in P) - (max(p[i] for p in P) if len(P) >= 4 else 0) for i in range(6)]
    return [round(t, 1) for t in tot]
with sync_playwright() as pw, tempfile.TemporaryDirectory() as td:
    br = getattr(pw, BR).launch(); err = []
    def pagina(root=ROOT, q="?prova"):
        ctx = br.new_context(viewport={"width": 1360, "height": 650}); ctx.add_init_script(SEME); ctx.set_default_timeout(180000); pg = ctx.new_page()
        pg.on("pageerror", lambda e: err.append(str(e))); pg.on("dialog", lambda d: d.accept())
        pg.goto((pathlib.Path(root) / "index.html").as_uri() + q + "#collaudo"); pg.wait_for_timeout(250); pg.evaluate("() => { if (typeof migChiudi === 'function'){ window.__mig0 = migChiudi; migChiudi = () => {}; } if (typeof sfDecidi === 'function') sfDecidi = () => {}; }"); return ctx, pg # 1.4.98: la regata dei migliori la prova collaudo_nuovo.py (U10, U11); 1.5.1: la sfida collaudo_conti.py
    def stagione(pg, rnd, forza, toc, lascia=False, via=(), fino=99):
        """corre a registro la stagione in corso; torna i fatti contati qui"""
        F = {"c": {}, "toccati": set(), "z": 0, "rp": 0, "rn": 0, "n": 0, "ok": True, "insieme": set(), "box": None, "txt": []}
        def conta(nomi, ris):
            F["n"] += 1; F["rn"] += 1; F["insieme"] |= set(nomi); io = ris[0]; F["rp"] += bool(io.get("pp") or io.get("g") or io.get("dsq"))
            for nome, r in zip(nomi, ris[1:]):
                if r.get("c"): F["toccati"].add(nome)
                if "t" in r.get("c", ""): F["c"][nome] = F["c"].get(nome, 0) + r["c"].count("t") # dalla 1.5.1 solo quelli per colpa mia
        for t in range(4):
            if t == 3 or t == fino: F["box"] = (pg.evaluate(APRI), pg.evaluate(BOX))[1]; F["cl3"] = pg.evaluate("() => progress.stagione.tappe.slice(0, 3).map(t => t.ord)")
            if t == fino: return F
            if t in via: pg.evaluate(TAPPA); pg.evaluate("() => { torMostra(''); document.getElementById('torRit').click(); }"); F["z"] += 1; continue
            d = pg.evaluate(TAPPA); F["ok"] &= d["n"] == 2
            for k in range(2): r = righe(rnd, forza, False, toc); conta(d["nomi"], r); pg.evaluate(REG, r)
        F["ord"] = pg.evaluate("() => progress.stagione.tappe.map(t => t.ord)"); iscr = F["ord"][0]
        tot = {i: sum(o.index(i) + 1 for o in F["ord"]) for i in iscr}; F["pos"] = pg.evaluate("() => progress.stagione.fine.pos"); F["ok"] &= sum(v < tot["*"] for v in tot.values()) < F["pos"] <= sum(v <= tot["*"] for v in tot.values())
        F["f"] = None
        if F["pos"] <= 6:
            if lascia: pg.evaluate(APRI); pg.click("#torRit"); F["f"] = "z"; F["v"] = pg.evaluate("() => progress.albo[progress.albo.length - 1].v"); return F
            d = pg.evaluate(FINALE); F["ok"] &= d["n"] == 4; tutte = []
            for k in range(4): r = righe(rnd, forza, k >= 2, toc); conta(d["nomi"], r); tutte.append(r); pg.evaluate(REG, r)
            s = serie(tutte); a = pg.evaluate("() => progress.albo[progress.albo.length - 1]"); F["f"] = a["pos"]; F["v"] = a["v"]; iv = 0 if a["v"] == "*" else d["nomi"].index(a["v"]) + 1
            F["ok"] &= s[iv] == min(s) and sum(x < s[0] for x in s) < a["pos"] <= sum(x <= s[0] for x in s); F["x"] = round(s[0] - min(s), 1)
        else: F["v"] = pg.evaluate("() => progress.stagione.fine.finV")
        return F
    def esito(q, F):
        """la frase attesa sulla storia dell'inverno prima: (ramo, testo)"""
        tit = F["f"] == 1; r = q["r"]
        if q["st"] == 3:
            n = F["c"].get(r, 0)
            if n: return ("3 " + ("sì" if q["sc"] else "no") + ", contatti", f"{n} contatt{'o' if n == 1 else 'i'} per colpa tua anche quest'anno. " + (f"A{'d' if r[0] == 'A' else ''} {r} avevi detto un'altra cosa." if q["sc"] else f"Da {r} non aspettarti proposte."))
            if r not in F["insieme"]: return ("3 mai insieme", f"Quest'anno tu e {r} non avete mai corso insieme.")
            suoi = r in F["toccati"]
            if suoi: return ("3 sì, solo colpa sua", f"Una stagione intera senza contatti per colpa tua. {r} ha chiesto se vuoi correre insieme, un giorno.") if q["sc"] else ("3 no, solo colpa sua", f"Nessun contatto per colpa tua con {r}. È passata da sola.")
            return ("3 sì, nessun contatto", f"Una stagione intera senza toccarvi. {r} ha chiesto se vuoi correre insieme, un giorno.") if q["sc"] else ("3 no, nessun contatto", f"Nessun contatto con {r}. È passata da sola.")
        if q["sc"]:
            if tit: return "15 titolo", "Titolo. Un anno fa " + ("eri a pari punti." if not q["x"] else ("ti mancava " if q["x"] == 1 else "ti mancavano ") + punti(q["x"]) + ".")
            if F["f"]: return "15 in finale", f"{6 if F['f'] == 'z' else F['f']}° in finale. L'anno scorso {q['p']}°. Il conto resta aperto."
            return "15 fuori", f"Quest'anno niente finale. Il conto con {r} resta aperto."
        coda = ("Ed è arrivato anche il titolo." if not F["z"] else "Però è arrivato il titolo.") if tit else None; quota = lambda a, b: a / b if b else 9
        if F["z"]: return "15 cambio, tappe lasciate", f"Obiettivo mancato: hai lasciato {F['z']} tapp{'a' if F['z'] == 1 else 'e'} su 4. " + (coda or "Adesso i conti aperti sono due.")
        ok = quota(F["rp"], F["rn"]) < quota(q["rp"], q["rn"]) - 1e-9 or F["rp"] == 0
        return "15 cambio, " + ("raggiunto" if ok else "mancato") + (" e titolo" if tit else ""), f"Obiettivo {'raggiunto' if ok else 'mancato'}: regate con penalità {F['rp']} su {F['rn']}, l'anno scorso {q['rp']} su {q['rn']}. " + (("Ed è arrivato anche il titolo." if ok else "Però è arrivato il titolo.") if tit else "Il titolo può aspettare." if ok else "Adesso i conti aperti sono due.")
    if "K2" in QUALI:
        rami = {}; n = ok = casi = 0; conta = {3: 0, 15: 0, 0: 0}; esempi = {}
        def vedi(ramo, att, avuto):
            global n, ok # noqa
            rami[ramo] = rami.get(ramo, 0) + 1; n += 1; g = att == avuto; ok += g; esempi.setdefault(ramo, avuto)
            if not g and n - ok < 6: print("   diversa:", ramo, "\n     attesa", att, "\n     avuta ", avuto)
        n = ok = 0; fatti = True; iscritti = True
        for j in range(STAG):
            rnd = random.Random(S0 + j); ctx, pg = pagina(); pg.evaluate(INIZIO, S0 + j); q = None; u = None
            for a in range(3):
                forza = rnd.choice([0, 0, .5, .9]) if q and q['st'] == 15 else rnd.choice([.15, .4, .5, .6, .6]); toc = rnd.choice([0, 0, .03, .15]); F = stagione(pg, rnd, forza, toc, lascia=rnd.random() < .1, via=rnd.choice([(), (), (), (1,), (0, 2), (0, 1, 2, 3)]) if q and q["st"] == 15 and not q["sc"] else ()); fatti &= F["ok"]
                # il riquadro prima dell'ultima tappa: solo storia 15, «Ci riprovo»
                if q and q["st"] == 15 and q["sc"]:
                    tot = {i: sum(o.index(i) + 1 for o in F["cl3"]) for i in F["cl3"][0]}; b = (F["box"] or [""])[0]; m = re.match(r"Sei (\d+)°", b); pos = int(m[1]) if m else 0; io = tot["*"]
                    vero = sum(v < io for v in tot.values()) < pos <= sum(v <= io for v in tot.values()); sesto = sorted(tot.values())[5]
                    if pos <= 6:
                        m2 = re.search(r"portata\. (.+) è (\d+)°\.$", b); pv = int(m2[2]) if m2 else 0; vero &= bool(m2) and m2[1] == q["r"] and sum(v < tot[q["r"]] for v in tot.values()) < pv <= sum(v <= tot[q["r"]] for v in tot.values()); vedi("15 ultima tappa, fra i 6", True, vero)
                    else: vedi("15 ultima tappa, fuori" + (" a pari" if io == sesto else ""), f"Sei {pos}°, " + ("a pari punti col" if io == sesto else f"a {punti(io - sesto)} dal") + " 6° posto, l'ultimo che va in finale. Prima quella, poi il titolo." if vero else "?", b)
                elif F["box"] is not None: vedi("riquadro di troppo", None, F["box"])
                pg.evaluate(APRI); box = pg.evaluate(BOX); att = []; sv = pg.evaluate(SALVATO); inv = sv["diario"]["inv"]; r = inv[-1]; casi += 1; conta[r["st"]] += 1
                if len(inv) != a + 1: fatti = False
                if q:
                    ramo, t = esito(q, F); vedi(ramo, t, box.pop(0) if box else None)
                puo3 = bool(F["c"]) and not any(x["st"] == 3 for x in inv[:-1]); # 1.5.4: una volta per carriera
                puo15 = F["f"] in (2, 3) and u != 15
                if not puo3 and not puo15:
                    c = f"{F['pos']}° nel circuito"; t = c + f": fuori dalla finale. L'ha vinta {F['v']}." if F["f"] is None else c + f", poi hai lasciato la finale. L'ha vinta {F['v']}." if F["f"] == "z" else c + ", poi hai vinto la finale." if F["f"] == 1 else c + f", {F['f']}° in finale. Ha vinto {F['v']}."
                    vedi("nessuna storia, " + ("fuori" if F["f"] is None else "lasciata" if F["f"] == "z" else "vinta" if F["f"] == 1 else "in finale"), [t], box); q = None; u = 0; fatti &= r["st"] == 0 and not pg.is_disabled("#stInizia")
                else:
                    fatti &= pg.is_disabled("#stInizia"); fatti &= (r["st"] == 3 and puo3) or (r["st"] == 15 and puo15); rami[f"a sorte, esce la {r['st']}"] = rami.get(f"a sorte, esce la {r['st']}", 0) + (puo3 and puo15)
                    bott = pg.evaluate("() => ['invSi', 'invNo'].map(i => [...document.getElementById(i).children].map(x => x.innerText))")
                    if r["st"] == 3:
                        m = max(F["c"].values()); vedi("3 domanda", [True, f"Quest'anno {m} contatt{'o' if m == 1 else 'i'} per colpa tua con {r['r']}. L'anno prossimo siete ancora nello stesso campionato. Come vuoi fare?", f"Obiettivo in più: nessun contatto per colpa tua con {r['r']} per tutta la stagione."], [F["c"].get(r["r"]) == m, box[0] if len(box) == 1 else box, bott[0][1]]); q = {"st": 3, "r": r["r"]}
                    else:
                        x = F["x"]; vedi("15 domanda", [f"{F['f']}° in finale, " + (f"a {punti(x)} da " if x else "a pari punti con ") + f"{F['v']}, che l'anno prossimo difende il titolo. Tu cosa vuoi fare?", "Stessa barca. " + ("Meno regate con penalità: quest'anno " + f"{F['rp']} su {F['rn']}." if F["rp"] else "Ancora nessuna regata con penalità.")], [box[0] if len(box) == 1 else box, bott[1][1]]); q = {"st": 15, "r": F["v"], "x": x, "p": F["f"], "rp": F["rp"], "rn": F["rn"]}
                    q["sc"] = int(rnd.random() < .5); pg.click("#invSi" if q["sc"] else "#invNo"); u = r["st"]; b = pg.evaluate(BOX)[-1]
                    vedi(f"{q['st']} risposta {'sì' if q['sc'] else 'no'}", {(3, 1): "Gliel'ho detto. Ha risposto che vale per tutti e due.", (3, 0): "Va bene. Però se lo ricorda.", (15, 1): "Allora quest'anno si corre per il titolo.", (15, 0): "Allora quest'anno si corre senza penalità."}[(q["st"], q["sc"])], b)
                    fatti &= pg.evaluate(SALVATO)["diario"]["inv"][-1].get("sc") == q["sc"]
                vecchi = sorted(F["ord"][0]); pg.click("#stInizia"); nuovi = sorted(pg.evaluate("() => progress.stagione.tappe[0].bat.flat()")); iscritti &= vecchi == nuovi; ob = pg.inner_text("#torBody"); m = re.search(r"Obiettivo dell'inverno: .*", ob)
                att = None if not q or q["st"] == 3 and not q["sc"] else "Obiettivo dell'inverno: " + (f"nessun contatto per colpa tua con {q['r']}. Finora 0." if q["st"] == 3 else "il titolo." if q["sc"] else (f"meno regate con penalità dell'anno scorso ({q['rp']} su {q['rn']})" if q["rp"] else "nessuna regata con penalità") + ". Finora 0.")
                vedi("obiettivo in tappa" if att else "nessun obiettivo", att, m[0] if m else None)
            ctx.close()
        for k in sorted(rami): print(f"      {rami[k]:4d}  {k}: {str(esempi.get(k, ''))[:170]}")
        chk(ok == n, f"K2 frasi giuste {ok} su {n}, {casi} inverni; storia 3: {conta[3]}, storia 15: {conta[15]}, nessuna: {conta[0]}"); chk(conta[3] >= 20 and conta[15] >= 20, "K2 almeno 20 casi per storia")
        chk(fatti, "K2 2 regate a tappa e 4 in finale, posti e distacchi veri, una riga per inverno, «Inizia» spento finché non rispondi"); chk(iscritti, "K2 gli iscritti dell'anno dopo sono gli stessi")
        attesi = ["3 sì, contatti", "3 no, contatti", "3 sì, nessun contatto", "3 no, nessun contatto", "3 sì, solo colpa sua", "3 no, solo colpa sua", "15 titolo", "15 in finale", "15 fuori", "15 cambio, raggiunto", "15 cambio, mancato", "15 cambio, raggiunto e titolo", "15 cambio, tappe lasciate", "15 ultima tappa, fra i 6", "15 ultima tappa, fuori", "a sorte, esce la 3", "a sorte, esce la 15", "nessuna storia, fuori", "nessuna storia, lasciata", "nessuna storia, vinta", "nessuna storia, in finale"]
        manca = [x for x in attesi if not rami.get(x)]; chk(not manca, f"K4 rami visti {len(attesi) - len(manca)} su {len(attesi)}" + (f", mancano {manca}" if manca else ""))
    STORIA = lambda st, sc, r="stagione.tappe[0].bat[0][1]", s=0: "() => { const stagione = progress.stagione; diaDati().inv = [{ s: %d, st: %d, r: %s, n: 2, p: 2, x: 3, rp: 4, rn: 12%s }]; saveProgress(); }" % (s, st, r, "" if sc is None else ", sc: %d" % sc)
    if "K3" in QUALI:
        g = 0
        for j in range(10):
            f = []
            for con in (0, 1):
                ctx, pg = pagina(); pg.evaluate(INIZIO, S0 + j)
                if con: pg.evaluate(STORIA(3 if j % 2 else 15, 1))
                pg.evaluate("s => { __seed(s); __sv.torApri(); }", S0 + 300 + j); ob = "Obiettivo dell'inverno" in pg.inner_text("#torBody"); f.append(pg.evaluate(CORRI, S0 + 400 + j)); f.append(ob); ctx.close()
            g += f[0] == f[2] and not f[1] and f[3]
        chk(g == 10, f"K3 regate identiche al bit con e senza la storia: {g} su 10")
    if "K6" in QUALI:
        subprocess.run(f"git -C '{ROOT}' archive {RIF} index.html js | tar -x -C '{td}'", shell=True, check=True); g = t = 0
        for j in range(10):
            f = []
            for root in (td, ROOT):
                ctx, pg = pagina(root, ""); pg.evaluate(GUIDA_VECCHIA); pg.evaluate("s => { __seed(s); setModo('carriera'); __sv.fast(0); progress.nazionale = true; spDati().offerte = spOfferteDa([3]); progress.stagione = stNuova(null, 'naz'); saveProgress(); __sv.torApri(); }", S0 + j)
                x = [pg.inner_text("#torBody"), pg.evaluate(CORRI, S0 + 500 + j)]
                pg.evaluate("s => { __seed(s); const giu = { fin: 510, pp: 0 }; while (tor && !tor.fine) torRegistra([{ fin: 500, pp: 0 }, ...tor.av.map((a, i) => ({ fin: 510 + i, pp: 0 }))]); while (stTappa(progress.stagione)){ tor = progress.torneo = torNuovo(progress.stagione); while (!tor.fine) torRegistra([{ fin: 500, pp: 0 }, ...tor.av.map((a, i) => ({ fin: 510 + i, pp: 0 }))]); } tor = null; __sv.torApri(); }", S0 + 600)
                x.append(pg.inner_text("#torBody")); pg.evaluate("s => { __seed(s); tor = progress.torneo = torBozza; while (!tor.fine) torRegistra([{ fin: 500, pp: 0 }, ...tor.av.map((a, i) => ({ fin: 510 + i, pp: 0 }))]); torMostra(''); }", S0 + 650); x.append(pg.inner_text("#torBody"))
                pg.evaluate("s => { __seed(s); tor = null; __sv.torApri(); stBozza = null; stMostra('', true); }", S0 + 700); x.append(pg.inner_text("#torBody")); x.append(re.sub(r'"ver":"[^"]*"', "", str(pg.evaluate("() => MEMORIA.getItem(STORE)")))); f.append(x); ctx.close()
            g += f[0] == f[1]; t += "sponsor" in f[1][3] and "diario" not in f[1][5]
            if f[0] != f[1] and j == 0: print("   diversi i pezzi", [i for i in range(6) if f[0][i] != f[1][i]])
        f = []
        for root in (td, ROOT):
            ctx, pg = pagina(root, ""); f.append(pg.evaluate("""() => { const out = [], leggi = () => out.push(document.getElementById('torBody').innerText), r = () => [{ fin: 500, pp: 0 }, ...tor.av.map((a, k) => ({ fin: 510 + k, pp: 0 }))];
              for (const [m, prep] of [['libero', () => {}], ['libero', () => { progress.stagione = stNuova(null, 'zon'); }], ['libero', () => { progress.stagione = stNuova(null, 'naz'); }], ['libero', () => { progress.stagione = stNuova({ seme: 77, liv: 'esperti', io: 'A' }); }], ['libero', () => { progress.stagione = stNuova({ seme: 78, liv: 'esperti', io: 'B', circ: 'naz' }); }], ['carriera', () => { progress.stagione = stNuova(null, 'zon'); }], ['carriera', () => {}]]){
                __seed(12); setModo(m); progress = { done: {}, best: {}, clean: {}, brevetto: { data: '2026-12-01', nome: 'P' } }; tor = null; torBozza = null; stBozza = null; prep(); __sv.torApri(); leggi();
                for (let t = 0; t < (progress.stagione ? 4 : 1); t++){ tor = progress.torneo = torNuovo(progress.stagione); while (!tor.fine){ torRegistra(r()); torMostra(''); leggi(); } } tor = null;
                if (progress.stagione){ stMostra('', false); leggi(); } stMostra('', true); leggi(); __sv.torApri(); leggi(); if (m === 'carriera'){ openBenvenuto(); out.push(document.getElementById('dvBody').innerText); document.getElementById('derivaDlg').close(); out.push(librettoDHtml()); } out.push(JSON.stringify(progress).replace(/"ver":"[^"]*"/g, '')); }
              return out; }""")); ctx.close()
        # 1.4.93: a fine tappa la finestra nomina le coppe (novità voluta, provata in collaudo_fine_regata.py F3): si tolgono dal confronto e si contano, tutto il resto deve restare uguale
        via = re.compile(r"(?:oro|argento|bronzo): Coppa (?:di tappa|del circuito \w+)(?:; )?"); con = [sum(bool(via.search(t)) for t in v) for v in f]; f = [[via.sub("", t) for t in v] for v in f]
        # 1.4.94: «Deriva superata» non c'è più (provata in collaudo_deriva_superata.py): la riga del benvenuto, quella del libretto e il dato «zonalePulita» si tolgono dal confronto e si contano
        sup = re.compile(r'\nDeriva si supera [^\n]*|<p class="manca" id="libDManca">.*?</p>|"zonalePulita":true,?|,"zonalePulita":true'); cop = [sum(bool(sup.search(t)) for t in v) for v in f]; f = [[sup.sub("", t) for t in v] for v in f]
        dir_ = " Stagione finita fra i primi 3: diritto al nazionale."; nd = [sum(dir_ in t for t in v) for v in f]; f = [[t.replace(dir_, "") for t in v] for v in f] # 1.4.94: la frase nuova nella finestra di fine stagione
        for a, b in [(a, b) for a, b in zip(*f) if a != b][:2]: k = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b))); print("   diversi:", repr(a[max(0, k - 60):k + 80]), "\n     adesso", repr(b[max(0, k - 60):k + 80]))
        chk(f[0] == f[1] and len(f[0]) > 60 and con[0] == 0 < con[1] and cop[1] == 0 < cop[0] and nd[0] == 0 < nd[1], f"K6 gioco libero, zonale, nazionale, con un amico, benvenuto e libretto: {sum(a == b for a, b in zip(*f))} testi uguali su {len(f[0])}, tolte le coppe nominate in {con[1]} finestre (nella {RIF} {con[0]}) e «Deriva superata» in {cop[0]} testi della {RIF} (adesso {cop[1]}), e la frase nuova sul diritto in {nd[1]} (nella {RIF} {nd[0]})")
        chk(g == 10 and t == 10, f"K6 senza ?prova come la {RIF}: regata, finestre, stagione, finale, sponsor e salvataggio {g} su 10")
    if "K9" in QUALI:
        RIF9 = "v1.4.94"; t9 = pathlib.Path(td) / "k9"; t9.mkdir(exist_ok=True); subprocess.run(f"git -C '{ROOT}' archive {RIF9} index.html js | tar -x -C '{t9}'", shell=True, check=True)
        NOMI9 = re.compile(r"[^.\n:;]*(?:zonal|nazional)[^.\n;]*", re.I)
        # cosa cambia dalla v1.4.94, e nient'altro
        CAMBI = [("Guida dei rivali\ndi oggi\nguardano tutte (prova)\n", ""), ("Guida dei rivalidi oggiguardano tutte (prova)", ""), ("vento, giornata o guida dei rivali scelti", "vento o giornata scelti"), ("in 12: gli iscritti del nazionale, niente sponsor", "in 12, niente sponsor"), ("I primi sei del nazionale", "I primi sei del circuito"), ("Coppa del circuito zonale", "Coppa del vecchio circuito"),
                 ("ha vinto il circuito zonale due anni fa", "ha vinto il circuito due anni fa"), ("salita dal circuito zonale l'anno scorso", "nel circuito dall'anno scorso"), ("ircuito nazionale", "ircuito"),
                 ("I nazionali sono in media più forti", "I rivali del secondo gruppo sono in media più forti"), ("\nZonale\n", "\nPrimo gruppo\n"), ("\nNazionale\n", "\nSecondo gruppo\n"),
                 (" Stagione finita fra i primi 3: diritto al nazionale.", ""), (" Fra i primi 3: diritto al nazionale.", ""), (" Per il diritto al nazionale bisogna finire fra i primi 3.", ""), ("ircuito zonale", "ircuito"),
                 ("Punti come nel regolamento di regata: 1 al primo, 2 al secondo e così via, 7 a chi non arriva o si ritira; con due regate niente scarto. Vince chi ha meno punti. Un contatto con colpa vale 1,4 punti in più. Il torneo si salva dopo ogni regata: se esci o chiudi la pagina a regata iniziata, quella",
                  "Punti: 1 al primo, 2 al secondo e così via, 7 a chi non arriva o si ritira; niente scarto, vince chi ne ha meno. Un contatto con colpa vale 1,4 punti in più. Se esci a regata iniziata, quella")] # l'ultimo: 1.5.1, tappa da due regate
        VIA9 = "torGo|torRit|stInizia|stLascia|torMenu|stCarica|stSalva|invSi|invNo|stRiprendi|stAmico|stFinale|invApri"
        ARR9 = "[{ fin: 500.1, pp: 0, l: .5, b: 300 }, ...tor.av.map((a, i) => ({ fin: 600.1 + 9 * i, pp: 0, l: 3, b: 200 + i }))]"
        RIAPRI9 = "([s, f]) => { __seed(7); const [p, t] = JSON.parse(s); progress = p; tor = t && progress.torneo ? progress.torneo : null; torBozza = null; stBozza = null; document.querySelectorAll('dialog[open]').forEach(d => d.close()); eval(f); }"
        def leggi_tutto(root): # il seme si rimette dentro ogni passo: fra un passo e l'altro la pagina disegna e consuma numeri a caso, di più su un computer lento
            """tutte le finestre della prova in carriera, dal benvenuto al secondo anno: per ogni momento la finestra e quello che apre ogni suo pulsante; poi le stagioni cominciate prima, che finiscono come sono nate"""
            ctx, pg = pagina(root); T = []; msg = []; pg.on("dialog", lambda d: msg.append(d.message)); leggi = lambda k, sel="#torBody": T.append((k, re.sub(r"V\. \d+\.\d+\.\d+", "V.", re.sub(r"[ \t]+", " ", pg.inner_text(sel) + "\n" + pg.evaluate("s => [...document.querySelectorAll(s + ' [title], ' + s + ' [aria-label]')].map(e => (e.title || '') + '\\n' + (e.getAttribute('aria-label') || '')).join('\\n')", sel)))))
            def giro(k, apri):
                salvo = pg.evaluate("() => JSON.stringify([progress, tor])"); pg.evaluate(RIAPRI9, [salvo, apri]); leggi(k)
                for i in pg.evaluate("v => [...document.querySelectorAll('#torBody button:not([disabled])')].map(b => b.id).filter(x => x && !new RegExp(v).test(x))", VIA9):
                    pg.evaluate(RIAPRI9, [salvo, apri]); pg.evaluate("i => { __seed(11); const b = document.getElementById(i); b && b.click(); }", i); leggi(k + " > " + i)
                pg.evaluate(RIAPRI9, [salvo, apri])
            def chiedi(k, apri, i): # la domanda di conferma di un pulsante; poi tutto torna com'era
                salvo = pg.evaluate("() => JSON.stringify([progress, tor])"); msg.clear(); pg.evaluate(RIAPRI9, [salvo, apri]); pg.evaluate("i => { __seed(12); document.getElementById(i).click(); }", i); T.append((k + " > conferma", "\n".join(msg) or "NESSUNA DOMANDA")); pg.evaluate(RIAPRI9, [salvo, apri])
            pg.evaluate("() => { __seed(5); setModo('carriera'); MEMORIA.setItem(LIV_KEY, 'deriva'); livello = 'deriva'; __sv.fast(0); progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, bacheca: { coppe: { zon: [1, 0, 0], naz: [0, 1, 0] }, premi: {}, amici: {} } }; tor = null; openBenvenuto(); }")
            pg.evaluate("() => { if (typeof nuoStagione === 'function') nuoStagione = () => { const D = diaDati(); if (!D.dod) D.dod = stDodicesimo(); }; }") # 1.4.97: senza il nuovo, che ha il suo collaudo; resta la colonna dei circoli
            leggi("benvenuto", "#dvBody"); pg.evaluate("() => { document.getElementById('derivaDlg').close(); showMenu(); }"); leggi("menu", "#menu")
            if pg.query_selector("#goAll"): giro("allenamento", "allApri()")
            giro("prima della stagione", "torApri()"); giro("stagione nuova", "torApri(); stMostra('', true)")
            pg.evaluate("() => { __seed(6); progress.stagione = ivnStagione(); tor = null; saveProgress(); }")
            for t in range(4):
                giro(f"tappa {t + 1}, prima", "torApri()"); giro(f"tappa {t + 1}, il circuito", "torApri(); stMostra('', false)"); pg.evaluate("() => { __seed(13); tor = progress.torneo = torNuovo(progress.stagione); torRegistra(" + ARR9 + "); }"); giro(f"tappa {t + 1}, fra le regate", "torApri()")
                pg.evaluate("() => { __seed(14); torRegistra(" + ARR9 + "); torMostra(''); }"); leggi(f"tappa {t + 1}, finita"); pg.evaluate("() => stMostra('', false)"); leggi(f"tappa {t + 1}, classifica"); pg.evaluate("() => { tor = null; document.getElementById('torDlg').close(); }")
            pg.evaluate("() => showMenu()"); leggi("menu a fine stagione", "#menu"); giro("dopo la stagione", "torApri()"); pg.evaluate("() => { __seed(8); tor = progress.torneo = torNuovoFinale(); torRegistra(" + ARR9 + "); torMostra(''); }"); leggi("finale, fra le regate")
            pg.evaluate("() => { __seed(15); while (!tor.fine) torRegistra(" + ARR9 + "); torMostra(''); }"); leggi("finale, finita"); pg.evaluate("() => { tor = null; document.getElementById('torDlg').close(); }"); giro("dopo la finale", "torApri()"); giro("inverno", "torApri(); stMostra('', true)")
            chiedi("finale, ritiro", "tor = null; torBozza = torNuovoFinale(); progress.finaleSp = true; torMostra(''); tor = progress.torneo = torBozza; torMostra('')", "torRit")
            for circ, mio in (("zon", 500.1), ("zon", 990.1), ("naz", 500.1)): # copiate dalla carriera pubblica alla prima apertura della prova, da un file, o nate nella prova prima della 1.4.92
                nome = f"stagione di prima, {circ} {'vinta' if mio < 600 else 'persa'}"; pg.evaluate("c => { __seed(9); progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, dvBenvenuto: '2026-12-01' }; tor = null; progress.stagione = stNuova(null, c); saveProgress(); }", circ)
                giro(nome + ", all'inizio", "torApri()"); chiedi(nome + ", lasciarla", "torApri(); stMostra('', false)", "stLascia")
                for t in range(4):
                    pg.evaluate("() => { __seed(16); tor = progress.torneo = torNuovo(progress.stagione); torMostra(''); }"); leggi(f"{nome}, tappa {t + 1}"); pg.evaluate("() => { __seed(17); while (!tor.fine) torRegistra(" + ARR9.replace("500.1", str(mio)) + "); torMostra(''); }"); leggi(f"{nome}, tappa {t + 1} finita"); pg.evaluate("() => stMostra('', false)"); leggi(f"{nome}, classifica {t + 1}"); pg.evaluate("() => { tor = null; document.getElementById('torDlg').close(); }")
                giro(nome + ", dopo", "torApri()"); pg.evaluate("() => showMenu()"); leggi(nome + ", menu", "#menu")
            T.append(("storie dei rivali", "\n".join(pg.evaluate("() => [...RIVALI_ZONALE, ...RIVALI_NAZIONALE].map(r => storiaDi(r[0]))")))); lib = pg.evaluate("() => { __seed(18); setModo('libero'); progress = { done: {}, best: {}, clean: {}, brevetto: { data: '2026-12-01', nome: 'P' } }; tor = null; stBozza = null; torApri(); stMostra('', true); return document.getElementById('torBody').innerText + storiaDi('Chiara Benedetti'); }"); ctx.close(); return T, lib
        (V, libV), (N, libN) = leggi_tutto(t9), leggi_tutto(ROOT); att = []
        for k, x in V:
            for a, b in CAMBI: x = x.replace(a, b)
            if "La finale del circuito" in x: x = x.replace("Il torneo si salva dopo ogni regata: se esci", "Se esci").replace("Il vento è quello di un campo di regata vero, con raffiche e salti insieme. ", "") # 1.5.2 e 1.5.3: nella finale mancavano 8-10 px in Firefox
            att.append((k, x))
        tp = [sum("Tappa di prova" in x for _, x in W) for W in (V, N)]; N = [(k, re.sub(r"\s*⚑?\s*Tappa di prova\s*\n?\s*(?:da cominciare|finita[^\n]*|regata \d|fra le due regate)", "", re.sub(r"Regatante\s+Circolo", "Regatante", re.sub(r"[ \t]*\b(?:Faro Vecchio|Molo Lungo|Punta Serena)\b[ \t]*", " ", x)))) for k, x in N] # 1.4.96: la voce nuova del menu, provata in collaudo_tappa.py
        us = sum("La tua barca" in x for _, x in N); N = [(k, re.sub(r"\s*⛵?\s*La tua barca\s*\n?\s*(?:a posto|(?:scafo|albero|vela) (?:segnat|rovinat)[oa])", "", x)) for k, x in N]; chk(us == 1, f"K9 «La tua barca» solo nel menu della stagione corta: {us} volta") # 1.5.0: provata in collaudo_usura.py
        fr = [{re.sub(r"\s+", " ", f).strip() for _, x in W for f in NOMI9.findall(x)} for W in (V, N)]; div = [(a, b) for a, b in zip(att, N) if a != b]
        for a, b in div[:2]: print("   diversi:", a[0], b[0], repr(a[1][:300]), "\n     adesso", repr(b[1][:300]))
        chk(len(N) >= 100 and len(fr[0]) >= 20 and not fr[1] and not any(x == "NESSUNA DOMANDA" for _, x in N), f"K9 prova in carriera: {len(N)} finestre lette, frasi con «zonale» o «nazionale» {len(fr[1])} (nella {RIF9} {len(fr[0])})" + "".join("\n      " + x[:140] for x in sorted(fr[1])[:4]))
        chk(len(V) == len(N) and not div, f"K9 il resto dei testi è uguale: {sum(a == b for a, b in zip(att, N))} finestre su {len(V)}, tolti i {len(CAMBI)} cambi voluti e la «Tappa di prova» in {tp[1]} menu (nella {RIF9} {tp[0]})")
        chk(libV == libN and "Il circuito zonale" in libN and "zonale due anni fa" in libN, "K9 nella prova, gioco libero: tutto come nella " + RIF9)
    if "K5" in QUALI:
        g = 0
        for j in range(10):
            rnd = random.Random(S0 + 700 + j); ctx, pg = pagina(); pg.evaluate(INIZIO, S0 + 700 + j); stagione(pg, rnd, .7, .3); testi = []
            for giro in range(3):
                pg.evaluate("() => { setModo('carriera'); }"); pg.evaluate(APRI); testi.append(pg.evaluate(BOX)); inv = pg.evaluate(SALVATO)["diario"]["inv"]
                if giro == 1: pg.click("#invSi" if j % 2 else "#invNo"); testi.append(pg.evaluate(BOX))
                pg.reload(); pg.wait_for_timeout(150)
            inv = pg.evaluate("() => { setModo('carriera'); return progress.diario.inv; }"); g += len(inv) == 1 and inv[0]["st"] > 0 and testi[0] == testi[1] != testi[2] == testi[3] and inv[0]["sc"] == (1 if j % 2 else 0); ctx.close()
        chk(g == 10, f"K5 riaperta tre volte: stessa storia, una riga, scelta salvata {g} su 10")
    if "K7" in QUALI:
        ctx, pg = pagina()
        r = pg.evaluate("""() => { __seed(4); setModo('carriera'); __sv.fast(0); progress.nazionale = true; D = spDati(); D.c = { ...spOfferta(3, 1), esiti: [] }; const S = progress.stagione = stNuova(null, 'naz'), r = i => [{ fin: 500, pp: 0 }, ...Array.from({ length: i }, (_, k) => ({ fin: 510 + k, pp: 0 }))], n = [];
          tor = progress.torneo = torNuovo(S); torRegistra(r(5)); saveProgress(); return JSON.stringify(D.c); } """)
        pg.reload(); pg.wait_for_timeout(200)
        x = pg.evaluate("""() => { setModo('carriera'); __sv.fast(0); __sv.torApri(); const n = [], corri = () => { const r = [{ fin: 500, pp: 0 }, ...tor.av.map((a, k) => ({ fin: 510 + k, pp: 0 }))]; while (!tor.fine) torRegistra(r); n.push(tor.ris.length); };
          corri(); while (stTappa(progress.stagione)){ tor = progress.torneo = torNuovo(progress.stagione); corri(); } tor = null; __sv.torApri(); const fin = torBozza.finale; tor = progress.torneo = torBozza; corri(); tor = null; __sv.torApri(); const box = !!document.getElementById('invBox'); stMostra('', true);
          return { n, fin, box, c: JSON.stringify(progress.sponsor.c), off: progress.sponsor.offerte.length, spento: document.getElementById('stInizia').disabled, sponsor: !!document.getElementById('stSponsor') }; }""")
        pg.click("#stInizia"); y = pg.evaluate("() => [progress.stagione.corta, torBozza.n]")
        chk(x["n"] == [4] * 5 and x["fin"] and not x["box"] and x["c"] == r and not x["off"] and not x["spento"] and not x["sponsor"] and y == [True, 2], f"K7 nazionale lungo cominciato prima: finisce a 4 regate, contratto intatto, poi la stagione corta: {x['n']} {y}"); ctx.close()
        for nome, prep in (("zonale a metà", "progress.stagione = stNuova(null, 'zon'); tor = progress.torneo = torNuovo(progress.stagione); torRegistra(r()); torRegistra(r());"), ("finale in attesa", "progress.nazionale = true; progress.stagione = stNuova(null, 'naz'); for (let t = 0; t < 4; t++){ tor = progress.torneo = torNuovo(progress.stagione); while (!tor.fine) torRegistra(r()); }"), ("offerte da scegliere", "progress.nazionale = true; spDati().offerte = spOfferteDa([3]);")):
            ctx, pg = pagina(); pg.evaluate("() => { __seed(6); setModo('carriera'); __sv.fast(0); const r = () => [{ fin: 500, pp: 0 }, ...tor.av.map((a, k) => ({ fin: 510 + k, pp: 0 }))]; " + prep + " saveProgress(); }"); pg.reload(); pg.wait_for_timeout(200)
            y = pg.evaluate("""() => { setModo('carriera'); __sv.fast(0); __sv.torApri(); const r = () => [{ fin: 500, pp: 0 }, ...tor.av.map((a, k) => ({ fin: 510 + k, pp: 0 }))], n = []; let testi = '';
              while (tor || torBozza.finale || torBozza.st !== undefined){ if (!tor) tor = progress.torneo = torBozza; while (!tor.fine) torRegistra(r()); n.push(tor.ris.length); torMostra(''); testi += document.getElementById('torBody').innerText; if (progress.stagione.fine){ stMostra('', false); testi += document.getElementById('torBody').innerText; } tor = null; __sv.torApri(); }
              return [n, /sponsor/i.test(testi)]; }"""); pg.click("#stCirc"); pg.click("#stInizia"); z = pg.evaluate("() => [progress.stagione.corta, torBozza.n]")
            chk(all(a == 4 for a in y[0]) and not y[1] and z == [True, 2], f"K7 {nome}: {y} poi stagione corta {z}"); ctx.close()
        ctx, pg = pagina(); pg.evaluate("() => { __seed(5); setModo('carriera'); saveProgress(); __sv.torApri(); }"); pg.click("#stCirc"); pg.click("#stInizia"); y = pg.evaluate("() => [progress.stagione.corta, torBozza.n, 'inv' in (progress.diario || {})]"); chk(y == [True, 2, False], f"K7 carriera senza niente: parte la stagione corta {y}"); ctx.close()
    if "K8" in QUALI:
        ctx, pg = pagina(); ecc = {}
        SF = "() => { const b = document.getElementById('torBody'), d = document.getElementById('torDlg'); return [b.scrollHeight - b.clientHeight, d.scrollHeight - d.clientHeight, b.scrollWidth - b.clientWidth, Math.round(d.getBoundingClientRect().height)]; }"
        L = "[...RIVALI_NAZIONALE].map(r => r[0]).sort((a, b) => b.length - a.length)[0]"
        pg.evaluate(INIZIO, 31); F = stagione(pg, random.Random(3), .7, .2)
        prep = "(prima, ora) => { const s = progress.stagione.dia, L = " + L + "; progress.stagione.fine.pos = 5; progress.stagione.fine.f = { p: 2, v: L, x: 10.6 }; progress.stagione.mig = { da: 0, p: ['*', L, L], a: [], r: { p: 6, v: L, x: 0 } }; diaDati().inv = [{ s: s - 1, r: L, n: 12, p: 3, x: 10.6, rp: 11, rn: 12, ...prima }, { s, r: L, n: 12, p: 3, x: 10.6, rp: 11, rn: 12, ...ora }]; stBozza = null; tor = null; __sv.torApri(); return document.getElementById('invBox').innerText; }"
        for nome, a, b in (("15 cambio + storia 3", {"st": 15, "sc": 0}, {"st": 3}), ("3 + storia 15", {"st": 3, "sc": 1}, {"st": 15}), ("3 no + storia 15", {"st": 3, "sc": 0}, {"st": 15}), ("15 + storia 3 risposta", {"st": 15, "sc": 0}, {"st": 3, "sc": 1}), ("senza storia", {"st": 15, "sc": 0}, {"st": 0})):
            pg.evaluate("([a, b]) => (" + prep + ")(a, b)", [a, b]); ecc["inverno " + nome] = pg.evaluate(SF)
            if BR == "chromium" and os.environ.get("FOTO"): pg.screenshot(path=os.environ["FOTO"] + "/inverno-" + nome.replace(" ", "_").replace("+", "e") + ".png")
        pg.evaluate("() => { stMostra('', false); }"); ecc["stagione finita"] = pg.evaluate(SF)
        for sc in (0, 1):
            pg.evaluate(INIZIO, 32 + sc); pg.evaluate("s => { diaDati().inv = [{ s: 0, st: 15, r: " + L + ", p: 2, x: 10.6, rp: 11, rn: 12, sc: s }]; saveProgress(); }", sc); pg.evaluate(APRI); ecc[f"tappa con obiettivo {sc}"] = pg.evaluate(SF); stagione(pg, random.Random(5), .15, .3, fino=3)
            pg.evaluate("() => stMostra('', false)"); ecc[f"stagione dopo 3 tappe {sc}"] = pg.evaluate(SF); chk(bool(pg.evaluate(BOX)) == bool(sc), f"K8 riquadro prima dell'ultima tappa solo con «Ci riprovo» ({sc})")
            if BR == "chromium" and os.environ.get("FOTO"): pg.screenshot(path=os.environ["FOTO"] + f"/ultima-{sc}.png")
        for k, v in ecc.items(): print("     ", k, v)
        chk(all(max(v[:3]) <= 0 for v in ecc.values()), f"K8 {len(ecc)} finestre senza eccesso, la più alta {max(v[3] for v in ecc.values())} px"); ctx.close()
    def dico_no(pg): # 1.5.1 e 1.5.2: sfida, campo e migliori
        while (q := next((i for i in ("#sfNo", "#cmpNo", "#fioNo", "#migNo", "#migAvanti") if pg.query_selector(i)), None)): pg.click(q)
    if "G" in QUALI:
        ctx, pg = pagina(); pg.evaluate("() => { __seed(8); progress = { done: {}, best: {}, clean: {} }; setModo('carriera'); progress.brevetto = { data: oggi(), nome: 'Prova' }; saveProgress(); showMenu(); }"); pg.evaluate("() => __sv.torApri()"); pg.click("#stCirc"); t0 = pg.inner_text("#torBody"); pg.click("#stInizia"); pg.click("#nuoNo"); passi = [] # 1.4.97: la proposta del nuovo
        RIT = "() => { __sv.fast(0); __sv.run(1 / 60, 60); document.getElementById('rRet').click(); __sv.run(1 / 60, 1); document.getElementById('rTor').click(); return document.getElementById('torBody').innerText; }"
        for t in range(4):
            for k in range(2): dico_no(pg); pg.click("#torGo"); x = pg.evaluate(RIT)
            passi.append(("Quattro regate" not in x) and "niente scarto" in x and "tre regate" not in x and "R2" in x and "R3" not in x)
            if t < 3: pg.click("#torMenu"); pg.evaluate("() => __sv.torApri()")
        inverno = pg.is_visible("#invApri"); pg.click("#invApri"); b = pg.evaluate(BOX); pg.click("#stInizia"); d = pg.evaluate(SALVATO)
        chk("sponsor" in t0 and "Lo sponsor" not in t0 and all(passi) and inverno and b and "nel circuito: fuori dalla finale" in b[0] and d["stagione"]["corta"] and "fine" not in d["stagione"] and len([r for r in d["diario"]["r"]]) == 8, f"G giro coi pulsanti: 4 tappe da 2 ritirate, inverno «{b and b[0]}», stagione nuova"); ctx.close()
    if "G2" in QUALI:
        # storia 15 «Ci riprovo»: dalla tappa 3 appena finita, «Avanti», i migliori (1.5.2), poi il riquadro del Coach e «Vai alla tappa 4» apre la tappa 4; e lasciando la stagione il dodicesimo resta
        ctx, pg = pagina(); pg.evaluate(INIZIO, 9); pg.evaluate("() => { migChiudi = window.__mig0; }"); pg.evaluate(STORIA(15, 1)); d12 = pg.evaluate("() => progress.diario.dod"); stesso = 0
        for t in range(3): pg.evaluate(TAPPA); [pg.evaluate(REG, righe(random.Random(t * 9 + k), .5, False, 0)) for k in range(2)]
        pg.evaluate("() => torMostra('')"); pg.click("#migVai"); m = "La regata dei migliori" in pg.inner_text("#torBody"); dico_no(pg); e = pg.inner_text("#stIndietro"); pg.click("#stIndietro"); x = pg.inner_text("#torBody"); chk(m and e == "Vai alla tappa 4" and "Tappa 4 di 4" in x and "Inizia la tappa" in x, f"G «{e}» porta alla tappa 4")
        for _ in range(8): pg.evaluate("() => { delete progress.rivali; stMostra('', false); document.getElementById('stLascia').click(); }"); pg.click("#stCirc"); pg.click("#stInizia"); stesso += d12 in pg.evaluate("() => progress.stagione.tappe[0].bat.flat()")
        chk(d12 and stesso == 8, f"G stagione lasciata e ricominciata: stesso dodicesimo iscritto ({d12}) {stesso} su 8"); ctx.close()
        ctx, pg = pagina(); pg.evaluate(INIZIO, 10); stagione(pg, random.Random(1), .9, 0); pg.evaluate(APRI); pg.click("#stIndietro"); chk(not pg.evaluate("() => document.getElementById('torDlg').open") and pg.is_visible(".menu-head"), "G «Torna al menu» dall'inverno porta al menu"); ctx.close()
    if "C" in QUALI:
        ctx, pg = pagina(); pg.evaluate(INIZIO, 51); g = 0; frasi = []
        x = pg.evaluate("""() => { const S = progress.stagione, out = []; for (const [st, k, ok, c] of [[0, 0, false, 't'], [0, 1, false, 't'], [0, 1, false, 's'], [1, 2, true, 'st'], [3, 1, false, 's']]){ const T = torNuovo(S); T.st = st; T.av = S.tappe[st].bat[0].slice(1).map(nome => ({ nome })); T.ris = Array(k).fill([]); tor = T;
            R = { tor: true, torOk: ok, boats: [{ me: true }, ...T.av.map((a, i) => i === 2 ? { toccate: c } : {})] }; const nome = T.av[2].nome, j = S.tappe.findIndex((t, i) => i > st && t.bat[0].includes(nome)); out.push([ivnContatto(), nome, j - st, st, j]); }
          tor = { finale: true, av: [{ nome: 'Uno' }], ris: [[], [], []], n: 4 }; R = { tor: true, boats: [{}, { toccate: 't' }] }; out.push([ivnContatto(), 'Uno']); tor.ris = [[]]; out.push([ivnContatto(), 'Uno']); R.boats[1] = {}; out.push([ivnContatto()]);
          tor = { st: 0, av: [{ nome: 'Uno' }, { nome: 'Due' }, { nome: 'Tre' }], ris: [], n: 2 }; R = { tor: true, boats: [{}, { toccate: 's' }, { toccate: 'tt' }, { toccate: 'ss' }] }; out.push([ivnContatto()]); diaDati().inv = [{ s: 0, st: 3, r: 'Tre', sc: 1 }]; out.push([ivnContatto()]); R = null; out.push([ivnContatto()]); return out; }""")
        def q(r): return "" if r[4] < 0 else "alla prossima tappa" if r[2] == 1 else f"alla tappa {r[4] + 1}"
        att = [f"{x[0][1]} ha preso male il contatto. Vi ritrovate alla prossima regata."] + [r[1] + (" ha preso male il contatto." + (f" Vi ritrovate {q(r)}." if q(r) else "") if c else " dice che la colpa era tua. La moviola dice di no" + (f", ma vi ritrovate {q(r)}" if q(r) else "") + ".") for r, c in zip(x[1:5], (1, 0, 1, 0))] + ["Uno ha preso male il contatto. Vi ritrovate l'anno prossimo.", "Uno ha preso male il contatto. Vi ritrovate alla prossima regata.", "", "Due ha preso male il contatto. Vi ritrovate alla prossima regata.", "Tre dice che la colpa era tua. La moviola dice di no, ma vi ritrovate alla prossima regata.", ""]
        for r, a in zip(x, att):
            g += r[0] == a; print("     ", r[0] or "(niente)")
            if r[0] != a: print("      attesa:", a)
        ctx.close(); ctx, pg = pagina(); pg.evaluate(INIZIO, 52); pg.evaluate("() => __sv.torApri()"); pg.evaluate("""() => { const sv = __sv, dt = 1 / 60; __seed(520); document.getElementById('torGo').click(); const me = R.boats[0]; while (me.fin === null && !me.dnf && R.t < 1500){ sv.pilota(dt); sv.run(dt, 1); } R.boats.forEach(b => { delete b.toccate; }); R.boats[2].toccate = 's'; }""")
        pg.evaluate("() => document.getElementById('finRot').click()"); pg.wait_for_function("() => rot.on && rot.res && rot.res.coach", timeout=180000); vera = pg.evaluate("() => { const e = document.getElementById('invCont'); return e && e.innerText; }")
        w = pg.evaluate("""() => { rot.res.coach = [{ t: 100, peso: 50, txt: "Qui hai perso di più: fra 12:34 e 13:34 la rotta ottimale ha guadagnato 188 m di percorso su di te. Il vento era girato di 14° contro di te e la rotta ottimale ha virato (lezione 11)." },
              { t: 200, peso: 40, txt: "Fra 12:34 e 13:34 eri nel cono d'ombra di Giorgio Pellegrini: circa 18 s persi." }, { t: 300, peso: 30, txt: "Hai tagliato la linea 14 s dopo il via; allo sparo andavi a 1,2 nodi (lezione 18)." }]; tor.av[1].nome = 'Giorgio Pellegrini'; coaMostra(); rivMostra(); const righe = document.querySelectorAll('#coachFrasi li').length, H = innerHeight;
            const c = document.getElementById('coach').getBoundingClientRect(), p = document.getElementById('coach').parentElement, d = document.documentElement; return { righe, ecc: Math.max(d.scrollWidth - innerWidth, d.scrollHeight - H, 0), fuori: Math.max(0, Math.round(c.bottom - H), Math.round(-c.top)), scorre: Math.max(0, p.scrollHeight - p.clientHeight), dove: p.id }; }""")
        if os.environ.get("FOTO"): pg.screenshot(path=os.environ["FOTO"] + "/coach.png")
        chk(vera and "dice che la colpa era tua" in vera and w["righe"] == 4 and not w["ecc"] and not w["fuori"], f"C regata vera, rotta aperta: «{vera}»; caso peggiore {w}")
        chk(g == len(att), f"C riga del Coach dopo il contatto: {g} su {len(att)}"); ctx.close()
    chk(not err, "errori della pagina: " + str(err[:3])); br.close()
print("ESITO: " + ("OK" if not bad else f"FALLITO ({len(bad)})")); sys.exit(1 if bad else 0)
