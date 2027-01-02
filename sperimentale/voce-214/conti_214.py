# Voce 214, guida unica: i due collaudi a conteggio (distacchi del triangolo T2b, momenti decisivi D1b) su piu' semi, gioco com'e' e con la patch. Giro «Misura»: --semi A-B
import pathlib, subprocess, sys
R = pathlib.Path(__file__).resolve().parents[2]; a, z = sys.argv[sys.argv.index("--semi") + 1].split("-")
for c, q in (("collaudo_triangolo.py", ("D1b", "D2b")), ("collaudo_momenti.py", ("D1", "ESITO"))):
    u = subprocess.run([sys.executable, str(R / "tests" / c), a, z], capture_output=True, text=True); L = [l for l in u.stdout.splitlines() if any(x in l for x in q)]
    print(f"== {a}-{z} {c} uscita {u.returncode}", *(L or [u.stderr[-400:]]), sep="\n", flush=True)
