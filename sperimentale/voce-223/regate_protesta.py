# Voce 223, criteri R3-R5 su molte regate: per il giro «Misura» di GitHub (python regate_protesta.py --semi 7310-7429). Senza la protesta nel gioco non misura niente e lo dice.
import os, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
if not (R / "js" / "protesta.js").exists(): print("gioco senza protesta: niente da misurare"); sys.exit(0)
os.execv(sys.executable, [sys.executable, "-u", str(R / "tests" / "collaudo_protesta.py")] + sys.argv[1:])
