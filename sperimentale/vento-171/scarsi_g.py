# Voce 171, G2: tests/misura_piloti_salto.py lanciato solo se il gioco ha una giornata forzata (sul gioco senza patch non serve: la riga di confronto è «oggi»). Uso: come quello.
import pathlib, runpy, sys
R = pathlib.Path(__file__).resolve().parents[2]
if 'GIORNATA_FORZA = "' not in (R / "js" / "regate.js").read_text(): print("saltato: gioco senza giornata forzata"); sys.exit(0)
sys.path.insert(0, str(R / "tests")); sys.argv[0] = str(R / "tests" / "misura_piloti_salto.py"); runpy.run_path(sys.argv[0], run_name="__main__")
