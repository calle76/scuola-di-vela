# Fallimenti noti (1 novembre 2026, docs/PROPOSTA-COLLAUDI-SU-GITHUB.md §10): dice se un collaudo FALLITO è fallito
# esattamente come già sappiamo, così il giro diventa rosso solo per un fallimento nuovo o cambiato.
# Uso (lo chiama tests/lancia_tutti.sh):
#   noti.py esito  <nome nel giro> <browser> <file di uscita>   -> stampa NOTO, TEMPO, ALBIT o NUOVO, e un motivo
#   noti.py c-e    <nome nel giro> <browser>                    -> esce con 0 se il collaudo ha una voce «noto» per quel browser
#   noti.py righe  <file di uscita>                             -> stampa le righe di fallimento (per scrivere una voce nuova)
# L'elenco è in tests/fallimenti_noti.txt.
import re, sys, pathlib

ELENCO = pathlib.Path(__file__).with_name("fallimenti_noti.txt")
# Una «riga di fallimento»: un controllo che dice NO o FALLITO, l'elenco dei casi sbagliati non vuoto, un errore di Python.
FALLIMENTO = re.compile(r"(^|\s|:)(NO|FALLITO)(\s|:|;|$)|ESITO: NON VALIDO|casi sbagliati: \[(?!\])|Traceback|Error:")
RIASSUNTO = re.compile(r"^\s*(ESITO:|casi sbagliati:)")   # righe che riassumono le altre


def voci():
    """Le voci dell'elenco: (tipo, nome, browser, motivo, righe). Tipo «noto» (righe esatte) o «tempo» (frammenti)."""
    out, cur = [], None
    for riga in ELENCO.read_text(encoding="utf-8").splitlines():
        if riga.startswith("#") or not riga.strip():
            continue
        m = re.match(r"^(==|~~) (.+?) \| (chromium|firefox|tutti) \| (.+)$", riga)
        if m:
            cur = ("noto" if m[1] == "==" else "tempo", m[2].strip(), m[3], m[4].strip(), [])
            out.append(cur)
        elif cur is not None:
            cur[4].append(riga.rstrip())
    return out


def righe_fallimento(testo):
    return [r.rstrip() for r in testo.splitlines() if FALLIMENTO.search(r)]


def per(nome, browser):
    return [v for v in voci() if v[1] == nome and v[2] in (browser, "tutti")]


def dichiarati_al_bit():
    """Dalla prima voce del CHANGELOG.md (fino al secondo «## »): [(«v1.4.16», {nomi})] dalle righe «cambia al bit rispetto alla v…: a, b»."""
    righe, dentro = [], False
    for r in (pathlib.Path(__file__).resolve().parent.parent / "CHANGELOG.md").read_text(encoding="utf-8").splitlines():
        if r.startswith("## "):
            if dentro: break
            dentro = True
        elif dentro: righe.append(r)
    out = []
    for m in re.finditer(r"cambia al bit rispetto alla (v[0-9.]+[0-9]):\s*([^.\n]+)", "\n".join(righe)):
        out.append((m[1], {x.strip(" `*") for x in re.split(r"[,;]| e ", m[2]) if x.strip(" `*")}))
    return out


def esito(nome, browser, file):
    testo = pathlib.Path(file).read_text(encoding="utf-8", errors="replace")
    tutte = set(r.rstrip() for r in testo.splitlines())
    fall = righe_fallimento(testo)
    if any("Traceback" in r for r in fall):
        return "NUOVO", "errore di Python nell'uscita"
    # 8 dic 2026 (voce 169 A): un collaudo caduto SOLO su confronti al bit (righe col segno «[al bit]») va fra i CAMBIATI AL BIT, che non fanno
    # rosso, se la prima voce del CHANGELOG.md lo dichiara: una riga «cambia al bit rispetto alla vX.Y.Z: nome, nome» con la versione di
    # riferimento che compare nelle righe fallite. Non dichiarato (o dichiarato per un riferimento diverso): resta FALLITO, col motivo.
    singole = [r for r in fall if not RIASSUNTO.match(r)]
    if singole and all("[al bit]" in r for r in singole):
        stem = nome.split(" (")[0].removesuffix(".py"); breve = stem.removeprefix("collaudo_")
        for rif, nomi in dichiarati_al_bit():
            if all(rif in r for r in singole) and (stem in nomi or breve in nomi):
                return "ALBIT", f"cambiato al bit rispetto alla {rif}, dichiarato nel CHANGELOG"
        return "NUOVO", "cambiato al bit e NON dichiarato nella prima voce del CHANGELOG («cambia al bit rispetto alla vX.Y.Z: " + breve + "»): o la modifica non lo voleva, o il riferimento va spostato"
    motivi = []
    # 9 dic 2026 (voce 170): un collaudo può avere insieme un fallimento noto e una misura di tempo (collaudo_sei_barche: N2 noto, N4 tempo).
    # Allora, per la voce «==», le righe che contengono un frammento della voce «~~» e le righe di riassunto (ESITO, che cambia col numero) non
    # contano come «in più»; se una riga di tempo è caduta davvero, l'esito è TEMPO (DA CONTROLLARE su GitHub, FALLITO sul PC), non NOTO.
    tempo_fr = [f for t, _, _, _, rr in per(nome, browser) if t == "tempo" for f in rr]
    fall_n = [r for r in fall if not any(f in r for f in tempo_fr) and not RIASSUNTO.match(r)] if tempo_fr else fall
    tempo_cadute = [r for r in fall if tempo_fr and not RIASSUNTO.match(r) and any(f in r for f in tempo_fr)]
    for tipo, _, _, motivo, righe in per(nome, browser):
        if tipo == "noto":
            mancano = [r for r in righe if r not in tutte]
            in_piu = [r for r in fall_n if r not in righe]
            if not mancano and not in_piu:
                if tempo_cadute: return "TEMPO", motivo + "; in più solo misure di tempo: " + tempo_cadute[0][:120]
                return "NOTO", motivo
            if mancano:
                motivi.append("fallimento noto cambiato, manca: " + mancano[0][:160])
            if in_piu:
                motivi.append("fallimento in più: " + in_piu[0][:160])
        else:
            singole = [r for r in fall if not RIASSUNTO.match(r)]
            if singole and all(any(f in r for f in righe) for r in singole):
                return "TEMPO", motivo
            fuori = [r for r in singole if not any(f in r for f in righe)]
            if fuori:
                motivi.append("non solo misure di tempo: " + fuori[0][:160])
    return "NUOVO", ("; ".join(motivi) if motivi else "non è nell'elenco dei fallimenti noti")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["esito"] and len(a) == 4:
        s, m = esito(a[1], a[2], a[3]); print(s + "\t" + m)
    elif a[:1] == ["c-e"] and len(a) == 3:
        sys.exit(0 if any(v[0] == "noto" for v in per(a[1], a[2])) else 1)
    elif a[:1] == ["righe"] and len(a) == 2:
        print("\n".join(righe_fallimento(pathlib.Path(a[1]).read_text(encoding="utf-8", errors="replace"))))
    else:
        print(__doc__ or "uso: vedi la testa del file", file=sys.stderr); sys.exit(2)
