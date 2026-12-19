# Voce 199, diagnosi: perche' la «rotta ottimale» perde contro la barca a numeri? Stessa regata, ricerca di oggi e varianti (rot.prova, solo in una copia del gioco: RADICE).
# Prima prova (6 regate, tabella nella proposta): spicchi di 2, 1 e 0,5 gradi contro strisce di 10 e 5 m. Ora: larghezza (str), passo (dt), debito della virata contato in avanzamento (prog), confini spostati a ogni passo (sf), strisce strette nei primi secondi del lato (ini, stri).
# Uso: RADICE=copia python sperimentale/voce-199/prova_ricerca.py --semi 1-2 --vento 8,14 --k 0
import pathlib, sys
F = pathlib.Path(__file__).resolve().parents[1] / "fiocco-f2" / "misura_rotta_fiocco.py"
G = {"__file__": str(F), "__name__": "m"}; exec(F.read_text().replace("return { num,", """const VAR = {};
  for (const [n, v] of [['vecchia', { sett: 1 }], ['nuova', {}]]){ rot.prova = v; rot.settori = !!v.sett; rot.dt = v.dt; S.fiocco = false; const a = performance.now(), x = rotCalcola(0); VAR[n] = x && [+x.tempo.toFixed(1), Math.round(performance.now() - a), gv(x), x.lati.map(q => +q.toFixed(1))]; S.fiocco = true; } rot.prova = null; rot.settori = false; rot.dt = undefined;
  return { VAR, num,"""), G)
import asyncio
asyncio.run(G["corri"](*(int(x) for x in sys.argv[sys.argv.index("--semi") + 1].split("-"))))
