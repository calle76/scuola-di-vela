# Voce 199, diagnosi: perche' la «rotta ottimale» perde contro la barca a numeri? Stessa regata, ricerca di oggi e varianti (rot.prova, solo in una copia del gioco: RADICE).
# sett: gradi per spicchio (oggi 2); asse: al posto degli spicchi, strisce larghe N metri lungo la retta verso la boa, e in ognuna il punto piu' avanti.
# Uso: RADICE=copia python sperimentale/voce-199/prova_ricerca.py --semi 1-2 --vento 8,14 --k 0
import pathlib, sys
F = pathlib.Path(__file__).resolve().parents[1] / "fiocco-f2" / "misura_rotta_fiocco.py"
G = {"__file__": str(F), "__name__": "m"}; exec(F.read_text().replace("return { num,", """const VAR = {};
  for (const [n, v] of [['oggi', null], ['sett1', { sett: 1 }], ['sett05', { sett: 0.5 }], ['asse10', { asse: 10 }], ['asse5', { asse: 5 }]]){ rot.prova = v; S.fiocco = false; const a = performance.now(), x = rotCalcola(0); VAR[n] = x && [+x.tempo.toFixed(1), Math.round(performance.now() - a), gv(x), x.lati.map(q => +q.toFixed(1))]; S.fiocco = true; } rot.prova = null;
  return { VAR, num,"""), G)
import asyncio
asyncio.run(G["corri"](*(int(x) for x in sys.argv[sys.argv.index("--semi") + 1].split("-"))))
