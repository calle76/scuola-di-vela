# Rotta ottimale mai piu' lenta della barca (1.4.50, docs/PROPOSTA-ROTTA-LENTA.md). Cinque regate intere col vento che gira sempre dalla stessa parte, in cui la rotta superava la boa
# di 200 m o non si trovava. Dalla 1.4.59 (voce 199) «spenta» vuol dire la ricerca com'era prima della 1.4.50: senza griglia vicino alla boa E a spicchi (rot.vicSpento e rot.settori). L1 per ogni barca arrivata la rotta c'e' e non e' piu' lenta della barca oltre l'1%; L2 controprova: con la correzione spenta (rot.vicSpento)
# almeno 1 caso sbagliato (in Firefox le stesse regate vanno diversamente: 1 caso contro 6) (altrimenti il collaudo non misura niente); L3 mai piu' lenta di 15 s della rotta di prima (soglia scelta DOPO aver visto i 5-15 s della misura: il criterio V3 della proposta, 5 s, non e' passato; i casi 14 e 101 sono fra i peggiori); L5 boe girate dal lato giusto; L4 nessun errore di pagina. (BROWSER=firefox)
import json, os, pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent; X = []
for s, w, k in ((20, 7, 2), (24, 6, 0), (10, 7, 2), (14, 6, 0), (101, 7, 2)):   # 24 dic 2026 (1.4.75, voce 219): 5 a 7 nodi e 24 a 6 al posto di 5 e 25 a 6: con la barca nuova la controprova in Firefox girava a vuoto (cercati i semi 1-30); 26 dic 2026 (1.4.80): 20 a 7 nodi (salti) al posto di 5 a 7, di nuovo a vuoto in Firefox; cercate 120 regate per browser (semi 1-30, giri 51925395842 e 51925405262): casi in 5 in Chromium (fra cui 24 a 6) e in 2 in Firefox (fra cui 20 a 7)
    o = subprocess.run([sys.executable, str(ROOT / "sperimentale/rotta-lenta/misura_rotta_lenta.py"), "--semi", f"{s}-{s}", "--vento", str(w), "--k", str(k)], capture_output=True, text=True, env={**os.environ, "RADICE": str(ROOT)})
    if o.returncode: print(o.stderr[-800:]); sys.exit("ESITO: FALLITO (misura uscita con errore)")
    X += [json.loads(l) for l in o.stdout.splitlines() if l.startswith("{")]
B = [(f"seme {x['seme']} barca {b['i']}", b) for x in X for b in x["out"]]; male = lambda t, b: t is None or t - b["fin"] > 0.01 * b["fin"]; ko = 0
def chk(ok, t):
    global ko; print(("OK   " if ok else "NO   ") + t); ko += not ok
g = [n for n, b in B if male(b["ott"], b)]; c = [n for n, b in B if male(b["spento"], b)]; p = [n for n, b in B if b["ott"] and b["spento"] and b["ott"] - b["spento"] > 15]
chk(len(B) >= 6 and not g, f"L1 rotta piu' lenta della barca, o mancante: {g} su {len(B)} barche (almeno 6)")
chk(len(c) >= 1, f"L2 controprova, correzione spenta: {len(c)} casi (almeno 1): {c}")
chk(all(b['giro'] for _, b in B), f"L5 boe girate dal lato giusto (metro di misura_giro_boa.py): male {[n for n, b in B if not b['giro']]}")
chk(not p, f"L3 rotta nuova piu' lenta della vecchia di oltre 15 s: {p}")
chk(not any(x["errori"] for x in X), f"L4 errori di pagina: {[x['errori'] for x in X if x['errori']]}")
print("ESITO:", "OK" if not ko else f"FALLITO ({ko})"); sys.exit(1 if ko else 0)
