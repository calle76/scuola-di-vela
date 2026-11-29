# Voce 106 (29 nov, Ale: «che tempi di reazione hanno gli avversari?»): nelle regate intere di sperimentale/regola-17/misura_r17.py (--conf m4 --lungo), per ogni
# contatto: sep = secondi dal contatto finché gli scafi sono separati di almeno 0,5 m (distanza dei contorni, polySep), rit = secondi dal contatto al primo ritocco
# dopo la separazione (null se non si ritoccano entro 90 s). Misura della geometria: non dipende da come il gioco conta i contatti. Righe CONT come misura_r17.
# Uso: python sperimentale/voce-106/misura_separazione.py --semi 5301-5450 --conf m4 --lungo
import pathlib
P = pathlib.Path(__file__).resolve().parents[1] / "regola-17" / "misura_r17.py"
src = P.read_text(encoding="utf-8")
assert src.rstrip().endswith("asyncio.run(main())") and src.count('("t", "r", "r0",') == 1
src = src.replace('("t", "r", "r0",', '("t", "sep", "rit", "r", "r0",')
TRACCIA = ("sv.run(dt, 1); { const cl = R.contLog || []; for (const e of cl){ if (e.fine) continue; const A = R.boats[e.i], B = R.boats[e.j];"
           " const g = -polySep(hullWorld(A.S), hullWorld(B.S), A.S.x, A.S.y, B.S.x, B.S.y).pen;"
           " if (e.sep === undefined){ if (g >= 0.5) e.sep = +(R.t - e.t).toFixed(2); else if (R.t - e.t > 60){ e.sep = null; e.fine = 1; } }"
           " else if (g <= 0){ e.rit = +(R.t - e.t).toFixed(2); e.fine = 1; } else if (R.t - e.t > 90){ e.rit = null; e.fine = 1; } } } acc += dt;")
src = src.replace("asyncio.run(main())", "")
g = {"__file__": str(P), "__name__": "misura_sep"}; exec(compile(src, str(P), "exec"), g)
assert g["CORSA"].count("sv.run(dt, 1); acc += dt;") == 1
g["CORSA"] = g["CORSA"].replace("sv.run(dt, 1); acc += dt;", TRACCIA)
g["asyncio"].run(g["main"]())
