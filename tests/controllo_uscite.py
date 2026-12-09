# Controllo delle uscite dei collaudi (voce 170, 9 dicembre 2026). Il giro (tests/lancia_tutti.sh) giudica i collaudi «chiari» SOLO dal codice
# d'uscita: 0 = OK. Otto collaudi stampavano «ESITO: FALLITO» ma uscivano sempre con 0, e il giro li segnava OK (collaudo_sei_barche falliva
# così dal 14 novembre). Qui, senza lanciare niente: ogni collaudo Python «chiaro» del giro deve avere almeno un'uscita che può valere
# qualcosa di diverso da 0 (sys.exit, exit o SystemExit con un argomento che non sia lo 0 scritto e basta).
# Esce con 1 se uno non ce l'ha, o se non ha controllato niente. Uso: python3 tests/controllo_uscite.py [cartella dei collaudi]
import pathlib, re, sys

QUI = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent
ECCEZIONI = {"impronta_macchina.py": "indagine del 21 nov, non boccia mai (scritto in testa): stampa solo numeri da confrontare"}
USCITA = re.compile(r"\b(?:sys\.exit|SystemExit|exit)\(\s*([^)]*)\)")

def main():
    voci = re.findall(r'^\s*"[^"|]+\|py\|chiaro\|[^|]*\|[^|]*\|([^"\s]+)', (QUI / "lancia_tutti.sh").read_text(encoding="utf-8"), re.M)
    script = sorted(set(voci)); senza = []
    for s in script:
        if s in ECCEZIONI: continue
        f = QUI / s
        if not f.exists(): senza.append(s + " (file mancante)"); continue
        arg = [a.strip() for a in USCITA.findall(f.read_text(encoding="utf-8"))]
        if not any(a and a != "0" for a in arg): senza.append(s)
    print(f"collaudi chiari controllati: {len(script) - len(ECCEZIONI)} (fuori, dichiarati: {', '.join(ECCEZIONI)}); senza un'uscita diversa da 0: {len(senza)}" + (": " + ", ".join(senza) if senza else ""))
    ok = bool(script) and not senza
    print("ESITO:", "OK" if ok else "FALLITO")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
