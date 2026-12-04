# Invarianti (1.3.86, voce 116, docs/archivio/PROPOSTA-VOCE-116.md): regate intere col pilota e semi fissi; a ogni passo il gioco controlla da solo sei regole
# (I1 scafi non compenetrati, I2 una colpa per contatto, I3 numeri finiti e possibili, I4 boe in ordine, I5 tempo in avanti, I6 penalità non negative)
# e scrive in R.inv quelle rotte. Qui si leggono R.inv e R.invConti (quante volte ha controllato ogni regola).
#   Scuola: seme s, regata s % 4 (bastone, raffiche, salti di vento, giri di penalità); torneo di Deriva: regata s % 4, principianti i semi dispari, esperti i pari.
#   V2: in ogni regata ogni regola controllata almeno una volta (I1 conta le coppie in gara), tranne I2 che c'è solo dove ci sono contatti; in tutto almeno 1 coppia a meno di 4,4 m (I1v) e 20 contatti (I2).
#   V4: nessuna riga in R.inv (se ce ne sono si stampano tutte: un difetto trovato, non si allarga la soglia).
# Uso: python collaudo_invarianti.py [--semi 1-20] [--solo scuola|torneo]   (BROWSER=firefox; RADICE=cartella per una copia del gioco, per i mutanti)
import asyncio, json, os, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
GIOCO = pathlib.Path(os.environ["RADICE"]).resolve() if os.environ.get("RADICE") else ROOT
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
a, b_ = arg("--semi", "1-20").split("-"); SEMI = range(int(a), int(b_) + 1)
SOLO = arg("--solo")
LIMITE = 900  # secondi simulati al massimo per regata

SEMINA = "(s => { Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })"
FINE = """
  const dt = 1 / 60; let n = 0;
  while (R.t < LIM && R.phase !== 'done' && n < LIM * 60 + 7200){ if (R.boats[0].fin === null) sv.pilota(dt); sv.run(dt, 1); n++; }
  for (let j = 0; j < 30; j++) sv.run(dt, 1);
  return { inv: R.inv || [], conti: R.invConti || null, contatti: R.invConti ? R.invConti.I2 : 0, t: Math.round(R.t), giri: R.giriSpinta || 0 };
}"""
SCUOLA = """([seme, LIM]) => {
  const sv = __sv, cd = document.getElementById('cdSel'); sv.fast(0);
  """ + SEMINA + """(seme);
  sv.simTime = 0; cd.dispatchEvent(new Event('change'));
  const R = sv.R;""" + FINE
TORNEO = """([k, seme, LIM]) => {
  const sv = __sv, sel = (id, v) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('change')); };
  const semina = () => """ + SEMINA + """(seme * 7 + k);
  sv.fast(0); sel('aiLevel', seme % 2 ? 'principianti' : 'esperti'); sel('cdSel', '60'); window.confirm = () => true;
  if (sv.tor){ sv.torApri(); document.getElementById('torRit').click(); }
  semina(); sv.torApri(); document.getElementById('torGo').click();
  const T = sv.tor; T.ris.length = 0; for (let j = 0; j < k; j++) T.ris.push([0, 1, 2, 3].map(i => ({ fin: i + 1, pp: 0 })));
  T.regate[k] = { tws: seme % 2 ? 12 : 10, wind: (seme % 8) * 45 };
  semina(); sv.simTime = 0; sv.openItem(["r", "t"]);
  const R = sv.R;""" + FINE
REGOLE = ["I1", "I2", "I3", "I4", "I5", "I6"]

async def main():
    tipi = [t for t in ("scuola", "torneo") if not SOLO or SOLO == t]
    falli, righe, tot = [], [], {r: 0 for r in REGOLE + ["I1v"]}; regate = contatti = giri = mucchi = 0
    print(f"invarianti: semi {SEMI[0]}-{SEMI[-1]}, {', '.join(tipi)}, browser {os.environ.get('BROWSER', 'chromium')}, gioco {GIOCO}", flush=True)
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for tipo in tipi:
            for s in SEMI:
                errs = []
                pg = await br.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e)))
                await pg.goto((GIOCO / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
                if tipo == "scuola":
                    await pg.evaluate("r => openItem(['r', r])", s % 4); await pg.wait_for_timeout(100)
                    r = await pg.evaluate(SCUOLA, [s, LIMITE])
                else:
                    r = await pg.evaluate(TORNEO, [s % 4, s, LIMITE])
                await pg.close(); regate += 1; contatti += r["contatti"]
                nome = f"{tipo} seme {s} regata {s % 4 + 1}"
                c = r["conti"] or {}
                for k in tot: tot[k] += c.get(k, 0)
                manca = [k for k in REGOLE if k != "I2" and not c.get(k)]  # I2 si controlla solo dove ci sono contatti: in tutto almeno 20 (V2), non in ogni regata (corretto dopo il giro della 1.3.86, dichiarato)
                giri = max(giri, r.get("giri", 0)); mucchi += r.get("giri", 0) > 1
                print(f"  {nome}: t {r['t']} s, contatti {r['contatti']}, giri di spinta {r.get('giri', 0)}, controlli {json.dumps(c)}, righe {len(r['inv'])}" + (f", errori {errs[:1]}" if errs else ""), flush=True)
                if manca: falli.append(f"V2 {nome}: regole mai controllate {manca}")
                if errs: falli.append(f"{nome}: errore della pagina {errs[0]}")
                for e in r["inv"]: righe.append(f"{nome}: {e['regola']} a {e['t']} s, {e['barca']}: {e['valore']}")
        await br.close()
    print(f"giri di spinta (voce 123): al massimo {giri} in un passo, regate con piu' di un giro {mucchi}")
    print(f"regate {regate}, contatti {contatti}, controlli in tutto {json.dumps(tot)}")
    if tot["I1v"] < 1: falli.append("V2: nessuna coppia a meno di 4,4 m (I1 non ha guardato niente)")
    if contatti < 20: falli.append(f"V2: contatti {contatti} su almeno 20 (I2 ha guardato poco)")
    if regate != len(SEMI) * len(tipi): falli.append(f"regate misurate {regate} su {len(SEMI) * len(tipi)}")
    for x in righe: print("ROTTA", x)
    if righe: falli.append(f"V4: {len(righe)} righe di invarianti rotte")
    print("ESITO:", "OK (%d regate, %d contatti, nessuna invariante rotta)" % (regate, contatti) if not falli else "FALLITO, " + "; ".join(falli[:8]))
    sys.exit(1 if falli else 0)
asyncio.run(main())
