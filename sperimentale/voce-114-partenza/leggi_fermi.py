# Voce 114, partenza a stati, passo 1 (8 dic 2026): legge le righe FERMO60 e FIN di sperimentale/voce-114/misura_114.py (giro «Misura», gioco.txt e patch.txt).
# S2: casi sulla base (almeno 20 in 450 regate); S1: casi con la patch (almeno -80%) e nessun «ultimo» oltre 45 s; arrivo mediano dei rivali (R1) e contatti.
# Uso: python leggi_fermi.py gioco.txt patch.txt
import json, statistics, sys
for f in sys.argv[1:]:
    fermi, arrivi, regate, nonarr, cont = [], [], 0, 0, 0
    for r in open(f, encoding="utf-8"):
        p = r.split(" ", 3)
        if p[0] == "FERMO60": fermi.append(json.loads(p[3]))
        elif p[0] == "FIN": d = json.loads(p[3]); regate += 1; arrivi += [x for x in d["riv"] if x is not None]; nonarr += sum(x is None for x in d["riv"])
        elif p[0] == "CONT": cont += 1
    oltre = [x for x in fermi if x["ultimo"] > 45]
    print(f"{f}: {regate} regate; rivali fermi (oltre 20 s sotto 1 nodo nei primi 60 s) {len(fermi)}, con l'ultimo secondo lento oltre 45 s {len(oltre)};"
          f" secondi mediani {statistics.median([x['s'] for x in fermi]) if fermi else '-'}; stati {sorted(set(str(x['st']) for x in fermi))}")
    print(f"   arrivo mediano dei rivali {statistics.median(arrivi):.1f} s, non arrivati {nonarr}, contatti {cont}")
