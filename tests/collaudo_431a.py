# Regola 43.1(a) (voce 124, sperimentale/voce-124/LEGGIMI.md): chi non cede la precedenza non ci guadagna (1.3.84, voce 105). Prima di questo collaudo
# il mutante m03 (giuria della 43.1(a) spenta, sperimentale/mutanti/m03-431a-spenta.patch) lo vedevano solo i confronti al bit (voce 115).
# Scene G2 del banco delle precedenze (tests/banco_precedenze.py --tappa 2 --fam G2): tu mure a sinistra vai dritto e non cedi, il rivale mure a dritta
# scansa all'ultimo; la colpa del contatto va a te per la regola 10. Contatti del primo secondo esclusi come nei lettori del banco (barche messe in acqua).
#   Q1: almeno 10 contatti (se sono meno la misura non vale: non ha guardato niente).
#   Q2: almeno 9 su 10 con la colpa a te per la 10 (nel banco della voce 105: 124 su 124; senza la 43.1(a) circa 1 su 10). Soglie nostre.
# Uso: python tests/collaudo_431a.py [--semi 1-180]   (BROWSER=firefox; RADICE=copia del gioco)
import json, os, pathlib, subprocess, sys
QUI = pathlib.Path(__file__).resolve().parent
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
SEMI = arg("--semi", "1-180")
print(f"43.1(a): scene G2 dei semi {SEMI}, browser {os.environ.get('BROWSER', 'chromium')}", flush=True)
p = subprocess.run([sys.executable, str(QUI / "banco_precedenze.py"), "--tappa", "2", "--fam", "G2", "--semi", SEMI], capture_output=True, text=True)
scene = [json.loads(r[r.find("SCENA {") + 6:]) for r in p.stdout.splitlines() if "SCENA {" in r]
cont = [(s["seme"], c) for s in scene for c in s["cont"] if c["t"] >= 1]
giusti = [x for x in cont if x[1]["g"] == "G" and x[1]["r"] == 10]
print(f"scene {len(scene)}, contatti {len(cont)}, colpa a te per la 10: {len(giusti)}")
for seme, c in cont:
    if c not in [g for _, g in giusti]: print(f"  seme {seme}: contatto a {c['t']} s, colpa a {c['g']}, regola {c['r']}")
falli = []
if p.returncode != 0: falli.append("banco uscito con errore: " + (p.stdout.splitlines()[-1:] + p.stderr.splitlines()[-3:]).__str__())
if len(cont) < 10: falli.append(f"Q1: contatti {len(cont)} su almeno 10 (la misura non vale)")
elif len(giusti) < 0.9 * len(cont): falli.append(f"Q2: colpa a te per la 10 in {len(giusti)} su {len(cont)} (soglia 9 su 10)")
print("ESITO:", f"OK ({len(giusti)} su {len(cont)} contatti con la colpa a te per la 10)" if not falli else "FALLITO, " + "; ".join(falli))
sys.exit(1 if falli else 0)
