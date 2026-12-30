# L'elenco degli avvenimenti (voce 226, js/avvenimenti.js, 1.4.99; docs/PROPOSTA-MAPPA-AVVENIMENTI.md): il gioco e lo strumento leggono le stesse schede.
#   A1 (V1) nessuna scelta del gioco fuori dall'elenco, nei due versi: i bottoni delle scelte in nuovo.js, tappa.js, inverno.js, conti.js, posti.js, storie.js e giornale.js sono quelli delle schede «gioco»; e in quei file nessuna probabilita' scritta a mano (restano vento, sorteggi alla pari e batterie)
#   A2 (V2) stessa situazione e stessi sorteggi, il gioco e il motore dello strumento danno lo stesso esito e consumano gli stessi numeri: 1000 casi per il nuovo, 1000 per la sfida, 1000 per il campo, tutti gli esiti visti
#      Limite: se un numero cambia nell'elenco cambia per tutti e due, e qui resta verde; che i numeri siano quelli della versione di prima lo dice sperimentale/trama/confronto.py
#   A3 le storie d'inverno: chi c'entra e quali possono nascere, 1000 inverni contro la regola riscritta in Python
# Uso: python tests/collaudo_avvenimenti.py [A1 A2 A3]   (BROWSER=firefox)
import collections, os, pathlib, random, re, sys
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]; BR = os.environ.get("BROWSER", "chromium"); QUALI = sys.argv[1:] or ["A1", "A2", "A3"]
if set(QUALI) - {"A1", "A2", "A3"}: sys.exit("prove che non esistono: " + " ".join(sorted(set(QUALI) - {"A1", "A2", "A3"})))
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
bad = []
def chk(ok, m):
    print(("OK   " if ok else "FALLITO ") + m, flush=True)
    if not ok: bad.append(m)
PREP = """s => { __seed(s); setModo('carriera'); MEMORIA.setItem(LIV_KEY, 'deriva'); livello = 'deriva'; __sv.fast(0);
  progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, dvBenvenuto: '2026-12-01' }; tor = null; torBozza = null; stBozza = null; saveProgress(); showMenu(); }"""
NUOVO = """N => { const q = []; progress.stagione = undefined; rivaleTr(NUO); /* le doti si sorteggiano la prima volta: nel gioco a inizio stagione */ for (let j = 0; j < N; j++){ const caso = [{ sc: 0 }, { sc: 1, u: 0 }, { sc: 1, u: 1 }][j % 3], D = diaDati(); D.nuo = { ...caso };
  __seed(5000 + j); nuoDecidi(); const a = Math.random(); __seed(5000 + j); const L = AVV.esiti(AVV.SCHEDE.nuovo[['no', 'siKo', 'siOk'][j % 3]], {}, Math.random, 1).map(x => x.fa), b = Math.random();
  q.push([j % 3, D.nuo.es, L.includes('cresceMolo') ? 'molo' : L.includes('cresce') ? 'cresce' : 'resta', a === b]); } return q; }"""
SFIDA = """N => { const q = [], t = tpNuova(); for (let j = 0; j < N; j++){ __seed(90000 + j); const ord = () => { const f = Array.from({ length: 24 }, (_, i) => [Math.random(), i]).sort((a, b) => a[0] - b[0]), x = []; f.forEach((z, k) => { x[z[1]] = { fin: 500 + k, pp: 0 }; }); return x; };
  const ok = j % 2, d = ok ? j % 21 : 0; t.acc = 1; t.sf = { r: 1, ok, d }; t.ris = [ord()]; __seed(7000 + j); tpVoci(t); t.ris[1] = t.ris[0]; const r1 = t.ris[0]; tpFine(t); const a = Math.random();
  const posto = 1 + r1.filter(z => z.fin < r1[0].fin).length; __seed(7000 + j); const L = AVV.esiti(AVV.SCHEDE.sfida[ok ? 'siOk' : 'siKo'], { posTappa: posto, netta: d >= 10 }, Math.random, 1).map(x => x.t), b = Math.random(), c = s => L.some(x => x.includes(s));
  q.push([[t.sa, t.off, t.altro].join(), [c('prima della seconda') ? 1 : c('solo dopo') ? 2 : 0, c('barca sopra') ? 1 : 0, c('manda un altro') ? 1 : 0].join(), a === b, ok, posto <= 10]); } return q; }"""
CAMPO = """N => { const q = [], t = tpNuova(), B = MISSIONS[2].bands; for (let j = 0; j < N; j++){ const m = j % 4; t.campo = [m ? B[m - 1] - 1 : 900]; t.g[1].verso = j % 8 < 4 ? 1 : -1; __seed(3000 + j); tpDice(t); const a = Math.random();
  __seed(3000 + j); const L = AVV.esiti(AVV.SCHEDE.campo.si, { medaglia: m }, Math.random, 1), b = Math.random(); q.push([m, t.lato === t.g[1].verso, L[0].b > 0, a === b, L.length]); } return q; }"""
INVERNO = "casi => casi.map(([toc, fin, u]) => AVV.nati('i', { contatti: toc, qui: () => true, fin }, u).map(([s, chi]) => [s.g, chi]))"
with sync_playwright() as pw:
    br = getattr(pw, BR).launch(); err = []; pg = br.new_context(viewport={"width": 1360, "height": 650}); pg.add_init_script(SEME); pg = pg.new_page(); pg.on("pageerror", lambda e: err.append(str(e)))
    pg.goto((ROOT / "index.html").as_uri() + "?prova#collaudo"); pg.wait_for_timeout(200); pg.evaluate(PREP, 1)
    if "A1" in QUALI:
        src = {f: re.sub(r"/\*.*?\*/", "", (ROOT / "js" / f"{f}.js").read_text(), flags=re.S) for f in ("nuovo", "tappa", "inverno", "diario", "conti", "posti", "storie", "giornale")}; tutto = "\n".join(src.values())
        S = pg.evaluate("() => Object.entries(AVV.SCHEDE).map(([id, s]) => [id, s.stato, s.bot ? [...s.bot, ...(s.botSt || [])] : null, s.g || null, s.m])"); elenco = {b for s in S if s[1] == "gioco" for b in s[2] or []}
        gioco = set(re.findall(r'\b(?:tpBot|b)\("(\w+)"', tutto)); chk(gioco == elenco and len(gioco) >= 11, f"A1 i {len(gioco)} bottoni delle scelte sono quelli dell'elenco" + (f"; solo nel gioco {sorted(gioco - elenco)}, solo nell'elenco {sorted(elenco - gioco)}" if gioco != elenco else ""))
        chk(all(s[2] and len(s[2]) == {'sfida': 6, 'campo': 4, 'beneficenza': 4, 'lamentele': 4, 'cena': 4, 'giornale': 4}.get(s[0], 2) for s in S if s[1] == "gioco") and not any(s[2] for s in S if s[1] != "gioco"), f"A1 schede «gioco»: {sum(s[1] == 'gioco' for s in S)}, ognuna coi suoi due bottoni; le altre {sum(s[1] != 'gioco' for s in S)} non ne hanno")
        storie = {int(x) for x in re.findall(r"(\d+): (?:r|\(\)) => \(\{ st:", src["inverno"])}; chk(storie == {s[3] for s in S if s[1] == "gioco" and s[4] == "i"} and len(storie) >= 2, f"A1 le storie d'inverno del gioco sono quelle dell'elenco: {sorted(storie)}")
        # ogni sorteggio rimasto nei file delle scelte: vento, verso e scelte alla pari
        tiri = re.findall(r".{0,11}Math\.random\(\)[^;,})]{0,30}", tutto); a_mano = [x for x in tiri if not re.search(r"Math\.floor\(Math\.random\(\) \* |Math\.random\(\) < 0\.5 \? (10 : 12|1 : -1)|rnataSorte\(", x)]
        chk(not a_mano and len(tiri) >= 8, f"A1 probabilità scritte a mano nel gioco: {len(a_mano)} su {len(tiri)} sorteggi {a_mano or ''}"); chk(len(re.findall(r"AVV\.(?:tira|nati)\(", tutto)) >= 8, "A1 il gioco tira dall'elenco")
    if "A2" in QUALI:
        q = pg.evaluate(NUOVO, 1000); g = sum(x[1] == x[2] and x[3] for x in q); v = {(x[0], x[1]) for x in q}; chk(g == 1000 and len(v) == 7, f"A2 il nuovo: stesso esito e stessi sorteggi {g} su 1000, casi visti {len(v)} su 7")
        q = pg.evaluate(SFIDA, 1000); g = sum(x[0] == x[1] and x[2] for x in q); v = {(x[3], x[0]) for x in q}; pos = sum(x[4] for x in q); chk(g == 1000 and len(v) == 20 and 200 < pos < 800, f"A2 la sfida: {g} su 1000, casi visti {len(v)} su 20, fra i primi dieci {pos}")
        q = pg.evaluate(CAMPO, 1000); g = sum(x[1] == x[2] and x[3] and x[4] == 1 for x in q); v = {(x[0], x[1]) for x in q}; chk(g == 1000 and len(v) == 8, f"A2 il campo: {g} su 1000, casi visti {len(v)} su 8")
    if "A3" in QUALI:
        rnd = random.Random(226); casi = []
        for _ in range(1000): casi.append([[rnd.choice(["Ada", "Bea", "Ciro", "Dino"]) for _ in range(rnd.choice([0, 0, 1, 2, 3, 5]))], rnd.choice([0, 1, 2, 3, 4]), rnd.choice([None, 0, 3, 15])])
        r = pg.evaluate(INVERNO, casi); g = 0; visti = collections.Counter()
        for (toc, fin, u), x in zip(casi, r):
            n = collections.Counter(toc); prima = list(dict.fromkeys(toc)); att = []
            if n and u != 3: att.append([3, max(prima, key=lambda k: (n[k], prima.index(k)))])
            if fin in (2, 3) and u != 15: att.append([15, True])
            g += x == att; visti[tuple(a[0] for a in att)] += 1
        chk(g == 1000 and min(visti.values()) > 30 and len(visti) == 4, f"A3 storie possibili e chi c'entra: {g} inverni su 1000, {dict(visti)}")
    chk(not err, f"nessun errore di pagina {err[:3]}"); br.close()
print("ESITO: " + ("OK" if not bad else f"FALLITO ({len(bad)})")); sys.exit(1 if bad else 0)
