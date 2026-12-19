# Voce 199, criteri S1-S7 (docs/PROPOSTA-VOCE-199.md): nelle stesse regate intere (misura_rotta_fiocco.py: giocatore col Fiocco, pilota) la rotta nuova e quella vecchia (rot.settori),
# con la tabella della Deriva e del Fiocco, contro la barca a numeri. Uso: python sperimentale/voce-199/misura_199.py --semi 301-302 [--vento 6,8,10,12,14] [--k 0,2] | --leggi a.txt ...
import asyncio, json, os, pathlib, statistics as st, sys
F = pathlib.Path(__file__).resolve().parents[1] / "fiocco-f2" / "misura_rotta_fiocco.py"; G = {"__file__": str(F), "__name__": "m"}
src = F.read_text(); assert src.count("return { num,") == 1
exec(src.replace("return { num,", """const V = {}, M = R.marks, dist = (p, q, m) => { const dx = q.x - p.x, dy = q.y - p.y, l = dx * dx + dy * dy, f = l > 0 ? clamp(((m.x - p.x) * dx + (m.y - p.y) * dy) / l, 0, 1) : 0; return Math.hypot(p.x + dx * f - m.x, p.y + dy * f - m.y); };
  const sopra = r => { let n = 0, di = 0; for (let j = 1; j < r.lati.length; j++){ const m = M[o.taglio.leg - 2 + j]; if (!m || m.g) continue; di++; const P = r.punti.filter(p => p.t >= r.lati[j - 1] - 1e-9 && p.t <= r.lati[j] + 1e-9); let d = 1e9; for (let i = 1; i < P.length; i++) d = Math.min(d, dist(P[i - 1], P[i], m)); n += d < 1.99; } return [n, di]; };
  const prova = (f, v) => { S.fiocco = f; rot.settori = v; const a = performance.now(), x = rotCalcola(0), ms = Math.round(performance.now() - a); S.fiocco = true; rot.settori = false; return x ? { t: +x.tempo.toFixed(1), ms, giro: gv(x), sopra: sopra(x) } : null; };
  for (const [n, f] of [['D', false], ['F', true]]){ const a = seme % 2 ? [false, true] : [true, false]; for (const v of a) V[n + (v ? 'v' : 'n')] = prova(f, v); }
  return { V, num,"""), G)
def leggi(fs):
    X = [json.loads(l) for f in fs for l in open(f) if l.startswith("{")]; X = [x for x in X if "V" in x]; lento = lambda t, v: t is None or t["t"] - v > 0.01 * v
    print(f"{len(X)} regate, errori di pagina {sum(bool(x['errori']) for x in X)}")
    for n, nome, num in (("D", "Deriva", "numD"), ("F", "Fiocco", "num")):
        Z = [x for x in X if x.get(num)]; a = [x for x in Z if lento(x["V"][n + "n"], x[num])]; b = [x for x in Z if lento(x["V"][n + "v"], x[num])]; N = [(x["V"][n + "n"], x["V"][n + "v"], x) for x in X]; T = [(p, q, x) for p, q, x in N if p and q]
        print(f"{nome}: S1 nuova piu' lenta della barca a numeri oltre l'1% o mancante {len(a)} su {len(Z)} ({100 * len(a) / len(Z):.1f}%) {[(x['seme'], x['k'], x['tws']) for x in a][:6]}; S2 vecchia {len(b)} ({100 * len(b) / len(Z):.1f}%)")
        print(f"   S4 boe girate male: nuova {sum(not p['giro'] for p, q, x in T)}, vecchia {sum(not q['giro'] for p, q, x in T)} su {len(T)}; S5 passaggi sopra la boa appena girata: nuova {sum(p['sopra'][0] for p, q, x in T)}, vecchia {sum(q['sopra'][0] for p, q, x in T)} su {sum(p['sopra'][1] for p, q, x in T)} giri")
        d = sorted(p["t"] - q["t"] for p, q, x in T); print(f"   S6 nuova piu' lenta della vecchia di oltre 5 s: {sum(v > 5 for v in d)} su {len(d)}, la peggiore {d[-1]:+.1f} s; mediana {st.median(d):+.1f} s ({st.median((p['t'] / q['t'] - 1) * 100 for p, q, x in T):+.2f}%), la migliore {d[0]:+.1f} s")
        print(f"   S7 tempo di calcolo nuova/vecchia, mediana {st.median(p['ms'] / max(1, q['ms']) for p, q, x in T):.2f}; nuova {st.median(p['ms'] for p, q, x in T):.0f} ms, la piu' lunga {max(p['ms'] for p, q, x in T)} ms")
    A = [x for x in X if x["fin"]]; c = [x for x in A if x["V"]["Fn"] is None or x["V"]["Fn"]["t"] - (x["fin"] - x["pen"]) > 0.01 * (x["fin"] - x["pen"])]; print(f"S3 Fiocco, rotta piu' lenta della barca guidata o mancante: {len(c)} su {len(A)} arrivate")
if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
elif "settori" not in (G["GIOCO"] / "js/rotta.js").read_text(): print("gioco senza la correzione: niente da misurare")
else: asyncio.run(G["corri"](*(int(x) for x in sys.argv[sys.argv.index("--semi") + 1].split("-"))))
