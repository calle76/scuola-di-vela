# Giuria e casi ufficiali (voce 139, docs/PROPOSTA-VOCE-139.md): non-regressione della giuria sulle scene dei casi del Case Book di World Sailing
# (tests/banco_casi.py, scene in tests/banco_casi_scene.py). Per ogni scena l'esito di riferimento (concorda / non concorda / instabile, quante prove con la
# colpa giusta e la colpa data dal gioco) è salvato in tests/casi_rif.json; il collaudo rilancia il banco e confronta.
#   K1: nessuna scena «da rifare» (ogni scena ha almeno 14 prove valide su 16: la scena è successa come scritta; è geometria, non giuria).
#   K2: ogni scena ha lo stesso esito e le stesse colpe del riferimento. Se cambia, la giuria è cambiata: va bene solo se la modifica lo voleva, e
#       allora si rifà il riferimento (--salva) dicendolo nel CHANGELOG. Dalla 1.4.48 la scena c147c, «instabile» sia nel riferimento sia oggi,
#       si riporta ma non fa cadere (i suoi conti cambiano da un browser all'altro).
#   K3: le lacune note restano «NON concorda» finché la giuria non le corregge apposta (oggi nessuna). Corrette, ora devono concordare: c30 con la 1.3.96
#       (voce 138: 43.1(a) per chi cambia mure costretta), c51c con la 1.4.0 (voce 140 C: penalità alla terza barca che ha costretto).
# Uso: python tests/collaudo_casi.py [--salva] [--da USCITA_DI_BANCO_CASI]   (BROWSER=firefox; RADICE=copia del gioco). Circa 10 minuti sul PC.
import collections, json, os, pathlib, subprocess, sys
QUI = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(QUI))
RIF = QUI / "casi_rif.json"
import banco_casi_leggi as BL  # si usa solo esito(): le stesse soglie del lettore
print(f"Giuria e casi ufficiali: browser {os.environ.get('BROWSER', 'chromium')}", flush=True)
if "--da" in sys.argv:  # --da FILE: legge l'uscita di un giro di banco_casi.py già fatto invece di rilanciarlo
    p = subprocess.CompletedProcess([], 0, pathlib.Path(sys.argv[sys.argv.index("--da") + 1]).read_text(encoding="utf-8"), "")
else: p = subprocess.run([sys.executable, str(QUI / "banco_casi.py")], capture_output=True, text=True)
C = {c["id"]: c for c in (json.loads(r[r.find("CASO {") + 5:]) for r in p.stdout.splitlines() if "CASO {" in r)}
oggi = {}
for k, c in C.items():
    e = BL.esito(c); oggi[k] = {"esito": e["esito"], "ok": e.get("ok"), "val": e["val"], "colpe": dict(sorted(e.get("colpe", {}).items()))}
    print(f"  {k:6} caso {str(c['caso'] or '-'):>3}: {e['esito']}, colpa giusta {e.get('ok')}/{e['val']}, il gioco dà {oggi[k]['colpe']}")
if "--salva" in sys.argv:
    from banco_casi_scene import SCENE   # 15 dic 2026: un banco interrotto dopo 3 scene aveva riscritto il riferimento con 3 casi soli
    if p.returncode != 0 or len(C) != len(SCENE): print(f"NON salvato: banco incompleto ({len(C)} scene su {len(SCENE)}, uscita {p.returncode}) {p.stderr[-300:]}"); sys.exit(1)
    RIF.write_text(json.dumps(oggi, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("riferimento salvato in", RIF); sys.exit(0)
falli = []
if p.returncode != 0 or not C: falli.append("banco uscito con errore: " + str((p.stdout.splitlines()[-1:] + p.stderr.splitlines()[-3:])))
rif = json.loads(RIF.read_text(encoding="utf-8"))
rifare = [k for k, v in oggi.items() if v["esito"] == "da rifare"]
if rifare: falli.append(f"K1: scene da rifare {rifare}")
instab = lambda k: k in ("c147c",) and rif[k]["esito"] == oggi[k]["esito"] == "instabile"  # 1.4.48 (voce 195): una scena instabile prima e dopo cambia i conti da un browser all'altro (c147c: 9 e 10 su 16); si riporta, non fa cadere
for k in rif:
    if k in oggi and instab(k) and (oggi[k]["ok"], oggi[k]["colpe"]) != (rif[k]["ok"], rif[k]["colpe"]): print(f"  INSTABILE prima e dopo (non conta) {k}: prima {rif[k]['colpe']}, ora {oggi[k]['colpe']}")
diverse = [k for k in rif if k in oggi and not instab(k) and (oggi[k]["esito"], oggi[k]["ok"], oggi[k]["colpe"]) != (rif[k]["esito"], rif[k]["ok"], rif[k]["colpe"])]
mancano = [k for k in rif if k not in oggi]
for k in diverse: print(f"  CAMBIATA {k}: prima {rif[k]['esito']} {rif[k]['colpe']}, ora {oggi[k]['esito']} {oggi[k]['colpe']}")
if diverse or mancano: falli.append(f"K2: {len(diverse)} scene diverse dal riferimento {diverse}" + (f", mancano {mancano}" if mancano else ""))
if len(oggi) < len(rif) or not oggi: falli.append(f"K2: misurate {len(oggi)} scene su {len(rif)} (la misura non vale)")
for k, v in (("c30", "1.3.96"), ("c51c", "1.4.0")):
    if oggi.get(k, {}).get("esito") != "concorda": falli.append(f"K3: {k} {oggi.get(k, {}).get('esito')} (dalla {v} deve concordare)")
tot = collections.Counter(v["esito"] for v in oggi.values())
print("ESITO:", f"OK ({len(oggi)} scene uguali al riferimento: {dict(tot)})" if not falli else "FALLITO, " + "; ".join(falli))
sys.exit(1 if falli else 0)
