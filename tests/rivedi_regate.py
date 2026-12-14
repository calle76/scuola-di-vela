# Rivede le regate registrate nuove (Ale, 14 dic 2026: «ogni regata registrata devi già rivedere le decisioni della giuria; tieni tu una statistica, oltre a vedere come si comportano gli avversari»).
# Per ogni regata di registrazioni/ che non è ancora in docs/STATISTICHE-REGATE.md: la giuria di oggi rilegge i contatti (tests/rigiudica_registrazioni.py --vento-vero)
# e il lettore conta il comportamento dei rivali (tests/leggi_regate.py). Aggiunge una riga per regata alla tabella; i casi con verdetto diverso vanno sotto, da guardare.
# Non è un collaudo: dice dove guardare. Un verdetto diverso non prova che sbagli il gioco (il rigiudicatore ha semplificazioni dichiarate nel suo file).
# Uso: .venv-collaudi/bin/python tests/rivedi_regate.py [--solo AAAAMMGG] [--prova]   (col freno: tests/freno.py 64 55 … davanti)
import pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
REG, TAB, PY = ROOT / "registrazioni", ROOT / "docs" / "STATISTICHE-REGATE.md", sys.executable
TESTA = """# Statistica delle regate registrate (giuria e rivali)

Aggiornata da `tests/rivedi_regate.py` a ogni regata nuova (Ale, 14 dic 2026). **Giuria:** i contatti rigiudicati con la giuria di oggi e il vento vero del file (`rigiudica_registrazioni.py --vento-vero`; regola 18 e altre non rigiudicabili contate a parte). **Rivali:** episodi del lettore (`leggi_regate.py`): Z zig-zag, I barche incollate, S1 cede ma si avvicina, S2 curva grande per cedere, S3 contatto cedendo, S4 contatto senza che nessuno ceda, S8 coppia che si tiene, T tocco senza contatto. Un verdetto diverso non prova che sbagli il gioco: si guarda a mano.

**Colonne della giuria:** Contatti = contatti con le traiettorie di tutte e due le barche; Con verdetto = rigiudicati e confrontabili col verdetto registrato; Uguali = stesso verdetto della giuria in regata; Colpevole diverso / Solo regola = verdetti diversi (stesso colpevole con un'altra regola, o colpevole cambiato); Senza verdetto = file prima della 1.3.46, rigiudicati ma senza niente da confrontare; Non rigiudicabili = regole che il rigiudicatore non rifà (18, 21, 14…). Contatti = Con verdetto + Senza verdetto + Non rigiudicabili, controllato a ogni riga. **Una differenza fra versioni diverse è attesa** (la giuria è cambiata, voci 138 e 140): da guardare sono i colpevoli diversi nelle regate della versione di oggi.

| Regata | Versione | Giocatore | Contatti | Con verdetto | Uguali | Colpevole diverso | Solo regola | Senza verdetto | Non rigiudicabili | Z | I | S1 | S2 | S3 | S4 | S8 | T |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
"""
COL = ["Z", "I", "S1", "S2", "S3", "S4", "S8", "T"]

def giuria(stamp):
    o = subprocess.run([PY, str(ROOT / "tests" / "rigiudica_registrazioni.py"), "--vento-vero", "--elenco", "--file", stamp], capture_output=True, text=True, cwd=ROOT).stdout
    n = lambda pat: sum(int(x) for x in re.findall(pat, o))
    dist = n(r"contatti distinti con le traiettorie di tutte e due le barche: (\d+)")
    rig, ug, nr = n(r"(?m)^rigiudicati: (\d+)$"), n(r"giuria di oggi = registrato: (\d+)"), n(r"non rigiudicati \([^)]*\): (\d+)")
    senza = n(r"senza verdetto registrato \(file prima della 1\.3\.46\), rigiudicati: (\d+)")
    diversi = [l.strip() for l in o.splitlines() if "OGGI DIVERSO" in l]
    if "errori pagina: []" not in o: raise SystemExit(f"rigiudica {stamp}: uscita inattesa\n{o[-800:]}")
    if dist != rig + senza + nr or len(diversi) != rig - ug: raise SystemExit(f"rigiudica {stamp}: i conti non tornano (contatti {dist}, con verdetto {rig}, senza {senza}, non rigiudicabili {nr}, diversi elencati {len(diversi)} contro {rig - ug})\n{o[-800:]}")
    colp = sum(1 for l in diversi if (m := re.search(r"registrato (\S+) \S+ \| oggi (\S+) ", l)) and m.group(1) != m.group(2))
    return dist, rig, ug, colp, rig - ug - colp, senza, nr, diversi

def rivali(files):
    o = subprocess.run([PY, str(ROOT / "tests" / "leggi_regate.py"), *map(str, files)], capture_output=True, text=True, cwd=ROOT).stdout
    ep = re.search(r"^episodi: (.*)$", o, re.M)
    c = {k: 0 for k in COL}
    for k, v in re.findall(r"\b(Z|I|S\d|T) [^,\d]*?(\d+)(?:,|$)", ep.group(1) if ep else ""):
        if k in c: c[k] = int(v)
    return c

def main():
    solo = sys.argv[sys.argv.index("--solo") + 1] if "--solo" in sys.argv else ""
    testo = TAB.read_text() if TAB.exists() else TESTA + "\n## Verdetti diversi da guardare\n"
    fatte = set(re.findall(r"^\| (\d{8}-\d{4}) \|", testo, re.M))
    stamps = sorted({re.match(r"regata-(\d{8}-\d{4})", f.name).group(1) for f in REG.glob("regata-*.txt") if re.match(r"regata-(\d{8}-\d{4})", f.name)})
    nuove = [s for s in stamps if s not in fatte and s.startswith(solo)]
    if "--prova" in sys.argv: nuove = nuove[-1:]
    righe, casi = [], []
    for s in nuove:
        files = sorted(REG.glob(f"regata-{s}*-intera.txt")) or sorted(REG.glob(f"regata-{s}*.txt"))
        d, r, u, colp, sr, senza, nr, el = giuria(s); c = rivali(files)
        testa = files[0].read_text(errors="ignore")[:4000] if files else ""
        vf, gf = re.search(r"gioco (\d+\.\d+\.\d+)", testa), re.search(r"^# giocatore: (.+)$", testa, re.M)
        v, g = (vf.group(1) if vf else "?"), (gf.group(1).strip() if gf else "?")
        righe.append(f"| {s} | {v} | {g} | {d} | {r} | {u} | {colp} | {sr} | {senza} | {nr} | " + " | ".join(str(c[k]) for k in COL) + " |")
        casi += [f"- {s}: {x}" for x in el]
        print(righe[-1], flush=True)
    if not righe: print("nessuna regata nuova"); return 0
    testa, _, coda = testo.partition("\n## Verdetti diversi da guardare\n")
    tab = testa.rstrip("\n") + "\n" + "\n".join(righe) + "\n"
    TAB.write_text(tab + "\n## Verdetti diversi da guardare\n" + coda.lstrip("\n") + ("\n".join(casi) + "\n" if casi else ""))
    tot = sum(int(x) for x in re.findall(r"^\| \d{8}-\d{4} \| [^|]+ \| [^|]+ \| \d+ \| \d+ \| \d+ \| (\d+) \|", TAB.read_text(), re.M))
    print(f"regate aggiunte {len(righe)}; colpevoli diversi nella tabella in tutto {tot}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
