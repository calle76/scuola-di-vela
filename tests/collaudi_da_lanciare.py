# Quali collaudi lanciare per una modifica (voce 177 a, 12 dicembre 2026; docs/PROPOSTA-VOCE-177.md).
# Legge le righe cambiate di index.html e js/ (git diff), ne prende i nomi (funzioni, proprietà, costanti, id
# della pagina) e la funzione che le contiene, e cerca quei nomi negli script dei collaudi elencati in
# tests/lancia_tutti.sh. Un nome che compare in troppi collaudi (più di --comuni, default 12) è «comune»:
# non sceglie da solo, si riporta a parte. Sempre dentro: i controlli veloci (polare, raffiche_e_virate,
# impronta1b, versione) e, se cambia la guida dei rivali (regate.js), i collaudi con un confronto al bit su
# una versione vecchia (tag vX.Y.Z nello script), perché i loro numeri di riferimento possono spostarsi.
# Non lancia niente: stampa l'elenco, i motivi e la riga pronta per --solo (lancia_tutti.sh e il giro GitHub).
# Uso:
#   python3 tests/collaudi_da_lanciare.py                 # modifiche non ancora committate (contro HEAD)
#   python3 tests/collaudi_da_lanciare.py v1.4.24 v1.4.25 # fra due versioni
#   python3 tests/collaudi_da_lanciare.py --patch file.patch
# Limite dichiarato: trova i collaudi che NOMINANO ciò che è cambiato. Un collaudo che lo usa senza nominarlo
# (per esempio una regata intera che passa da una funzione cambiata) non esce: per quelli resta il giro completo.
import pathlib, re, subprocess, sys, collections

ROOT = pathlib.Path(__file__).resolve().parents[1]
COMUNI = 12
args = sys.argv[1:]
if "--comuni" in args:
    i = args.index("--comuni"); COMUNI = int(args[i + 1]); del args[i:i + 2]

PAROLE_JS = set("""function const let var return if else for while break continue new this true false null undefined typeof
instanceof void delete switch case default try catch finally throw async await of in do class extends super yield import export
Math floor round ceil abs min max sqrt atan2 cos sin hypot PI random push length slice splice filter forEach reduce some every find
indexOf includes join split map keys values entries Object Array String Number Boolean JSON parse stringify toFixed parseInt
parseFloat isNaN isFinite document window getElementById querySelector addEventListener style textContent innerHTML className
classList add remove contains toggle display none block value checked setTimeout clearTimeout requestAnimationFrame console log
Date now startsWith endsWith trim replace test match sort concat fill from assign localStorage getItem setItem removeItem""".split())


def diff_testo():
    if args and args[0] == "--patch":
        return pathlib.Path(args[1]).read_text(encoding="utf-8")
    cmd = ["git", "diff", "-U0"] + (args[:2] if args else ["HEAD"]) + ["--", "index.html", "js/"]
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=True).stdout


def file_nuovo(nome):
    """Il testo del file dopo la modifica (per trovare la funzione che contiene la riga)."""
    try:
        if len(args) >= 2 and args[0] != "--patch":
            return subprocess.run(["git", "show", f"{args[1]}:{nome}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        return (ROOT / nome).read_text(encoding="utf-8")
    except Exception:
        return ""


RE_FUN = re.compile(r"(?:function\s+([A-Za-z_$][\w$]*)\s*\(|(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?(?:\([^)]*\)|[A-Za-z_$][\w$]*)\s*=>)")


def funzione_di(righe, n):
    """Nome della funzione più vicina sopra la riga n (contata da 1), cercando all'indietro."""
    for i in range(min(n, len(righe)) - 1, -1, -1):
        m = RE_FUN.search(righe[i])
        if m:
            return m.group(1) or m.group(2)
    return None


def nomi_da_riga(riga, html):
    riga = re.sub(r"/\*.*?\*/", " ", riga)
    riga = re.sub(r"(^|[^:])//.*$", r"\1", riga)       # i commenti non contano
    if html:
        out = set(re.findall(r'id="([\w-]+)"', riga)) | set(re.findall(r"getElementById\(['\"]([\w-]+)", riga))
        return out
    riga = re.sub(r"(['\"`])(?:\\.|(?!\1).)*\1", " ", riga)   # nemmeno i testi fra virgolette
    return {w for w in re.findall(r"[A-Za-z_$][\w$]{3,}", riga) if w not in PAROLE_JS}


def collaudi():
    """(nome nel lanciatore, script) dai campi di TESTS in lancia_tutti.sh."""
    out = []
    for r in (ROOT / "tests/lancia_tutti.sh").read_text(encoding="utf-8").splitlines():
        m = re.match(r'\s*"([^"|]+)\|(py|node)\|[^|]*\|[01]\|[^|]*\|([^"]+)"', r)
        if m:
            out.append((m.group(1), m.group(3).split()[0]))
    return out


diff = diff_testo()
nomi = collections.defaultdict(set)   # nome -> file js dove è cambiato
funzioni = collections.defaultdict(set)
cambiati = set()
corrente, righe_nuove, html = None, [], False
lunghe = []   # righe oltre 250 caratteri: (segno, nomi, file)
for r in diff.splitlines():
    if r.startswith("+++ "):
        p = r[4:].strip()
        corrente = p[2:] if p.startswith("b/") else (None if p == "/dev/null" else p)
        if corrente:
            cambiati.add(corrente); html = corrente.endswith(".html"); righe_nuove = file_nuovo(corrente).splitlines()
        continue
    if r.startswith("@@") and corrente and not html:
        m = re.search(r"\+(\d+)", r)
        f = funzione_di(righe_nuove, int(m.group(1))) if m else None
        if f: funzioni[f].add(corrente)
        continue
    if corrente and (r.startswith("+") or r.startswith("-")) and not r.startswith(("+++", "---")):
        if len(r) > 250:   # riga lunghissima (l'oggetto dei collaudi in avvio.js): contano solo i nomi che cambiano, dopo
            lunghe.append((r[0], nomi_da_riga(r[1:], html), corrente)); continue
        for w in nomi_da_riga(r[1:], html):
            nomi[w].add(corrente)
piu = set().union(*[n for seg, n, f in lunghe if seg == "+"]) if lunghe else set()
meno = set().union(*[n for seg, n, f in lunghe if seg == "-"]) if lunghe else set()
for seg, n, f in lunghe:
    for w in n - (meno if seg == "+" else piu):
        nomi[w].add(f)

elenco = collaudi()
testi = {}
for nome, script in elenco:
    p = ROOT / "tests" / script
    t = p.read_text(encoding="utf-8", errors="replace") if p.exists() else ""
    testi[nome] = re.sub(r"(?m)^\s*(#|//).*$", "", t)   # i commenti degli script non contano

CODICE = "\n".join(f.read_text(encoding="utf-8", errors="replace") for f in sorted((ROOT / "js").glob("*.js")) if f.name != "suoni-dati.js")
def e_codice(w):
    """Un nome conta se nel codice è usato come nome (chiamato, assegnato, letto come proprietà), non solo come parola di un testo."""
    w = re.escape(w)
    return re.search(r"(\.%s\b|\b%s\s*(\(|=[^=]|:|\+\+|--|\[)|(function|const|let|var)\s+%s\b|\b%s\s*[,;)\]])" % (w, w, w, w), CODICE) is not None
for w in [w for w in nomi if not e_codice(w)]:
    del nomi[w]
nomi.pop("VERSIONE", None)   # cambia a ogni versione: ci pensa collaudo_versione.py, sempre dentro
tutti_i_nomi = set(nomi) | set(funzioni)
presenze = {w: [n for n in testi if re.search(r"(?<![\w$])" + re.escape(w) + r"(?![\w$])", testi[n])] for w in tutti_i_nomi}
scelti = collections.defaultdict(list)
comuni = []
for w, chi in sorted(presenze.items()):
    if not chi: continue
    if len(chi) > COMUNI:
        comuni.append((w, len(chi))); continue
    for n in chi:
        scelti[n].append(w + ("()" if w in funzioni else ""))

sempre = ["polare.js", "raffiche_e_virate.js", "impronta1b.js", "collaudo_versione.py"]
for n in sempre:
    if n in testi: scelti[n].append("sempre")
if "js/regate.js" in cambiati:
    for n, t in testi.items():
        if re.search(r"\bv\d+\.\d+\.\d+\b", t) and "rev-parse" not in t or re.search(r"git (show|worktree|archive)", t):
            scelti[n].append("confronto con una versione vecchia (guida dei rivali cambiata)")

print(f"File cambiati: {', '.join(sorted(cambiati)) or 'nessuno in index.html e js/'}")
print(f"Funzioni toccate: {', '.join(sorted(funzioni)) or '-'}")
print(f"Nomi nelle righe cambiate: {len(nomi)}; trovati in qualche collaudo: {sum(1 for w in presenze if presenze[w])}")
if comuni:
    print("Nomi comuni (in più di %d collaudi, non scelgono da soli): %s" % (COMUNI, ", ".join(f"{w} ({k})" for w, k in comuni)))
def forte(motivo):
    """Un motivo è forte se è una funzione toccata, un nome composto (rinvioVia, RINVIO_D) o una regola fissa;
    una parola semplice minuscola (oggi, forza, misure) può essere anche una parola qualunque dello script."""
    w = motivo.removesuffix("()")
    return motivo.endswith("()") or " " in motivo or motivo == "sempre" or re.search(r"[A-Z_0-9$]", w) is not None
forti = {n: m for n, m in scelti.items() if any(forte(x) for x in m)}
deboli = {n: m for n, m in scelti.items() if n not in forti}
print(f"\nCollaudi da lanciare: {len(forti)} su {len(elenco)} (più {len(deboli)} da guardare, solo per parole semplici)")
for n in sorted(forti, key=lambda n: (n not in sempre, n)):
    print(f"  {n}: {', '.join(sorted(set(forti[n])))[:160]}")
if deboli:
    print("Da guardare (una parola semplice in comune, spesso un caso):")
    for n in sorted(deboli):
        print(f"  {n}: {', '.join(sorted(set(deboli[n])))[:160]}")
solo = sorted({re.sub(r"\s.*$", "", n).removesuffix(".py") for n in forti if n not in sempre})
# 12 dic 2026 (voce 179): GitHub rifiuta il giro se il nome del gruppo (che contiene «solo») è troppo lungo: con 18 nomi il giro non partiva.
# Si stampano più righe, ognuna sotto LUNGH_SOLO caratteri, da lanciare come giri separati.
LUNGH_SOLO = 220
if solo:
    righe, cur = [], []
    for n in solo:
        if cur and len(",".join(cur + [n])) > LUNGH_SOLO: righe.append(cur); cur = []
        cur.append(n)
    righe.append(cur)
    print("\nPer il giro mirato" + (f" ({len(righe)} giri separati: un elenco troppo lungo fa fallire il giro)" if len(righe) > 1 else "") + ":")
    for r in righe: print("  -f solo=" + ",".join(r))
else: print("\nNessun collaudo mirato oltre ai controlli veloci.")
print("Limite: escono solo i collaudi che nominano ciò che è cambiato; il giro completo a fine blocco resta.")
