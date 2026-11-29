#!/bin/bash
# Legge per intero un giro di collaudi.yml su GitHub (29 novembre 2026, «ottimizzare ogni volta che si impara»): scarica il registro di ogni
# pezzo in tests/output/giri/NOME/ (fuori da git) e stampa, pezzo per pezzo, browser, parte, i collaudi FALLITI, il controllo G6 e il riepilogo.
# Uso: bash tests/leggi_giro.sh ID_DEL_GIRO NOME [--dettaglio]   (--dettaglio: anche il testo dei falliti, dei «da controllare» e dei noti)
# Da Claude Code serve uscire dalla sandbox verso github.com, api.github.com e productionresultssaN.blob.core.windows.net (dove GitHub tiene i registri; N visti da 0 a 32: dichiararli tutti, da 0 a 39).
r=$1; n=$2; D="$(dirname "$0")/output/giri/$n"; mkdir -p "$D"
echo "=== $n (giro $r): $(gh run view "$r" --json conclusion --jq .conclusion)"
gh api "repos/calle76/scuola-di-vela/actions/runs/$r/jobs" --paginate --jq '.jobs[] | "\(.id)\t\(.name)\t\(.conclusion)"' | while IFS=$'\t' read -r id nome concl; do
  f="$D/$id.txt"; gh api --allow-escape-sequences "repos/calle76/scuola-di-vela/actions/jobs/$id/logs" > "$f" 2>/dev/null
  t=$(sed -E 's/^[0-9TZ:.-]+ //' "$f")
  b=$(grep -m1 -oE "BROWSER: (chromium|firefox)" <<< "$t" | cut -d' ' -f2)
  [ -z "$b" ] && { echo "  $nome: $concl"; continue; }
  rossi=$(sed -n '/^FALLITI:$/,/^DA CONTROLLARE:$/p' <<< "$t" | grep -oE "^  - [a-z_0-9]+\.py" | sed 's/^  - //' | tr '\n' ' ')
  g6=$(grep -cE '^File cambiati' <<< "$t")
  echo "  $nome ($concl): rossi: ${rossi:-nessuno}$([ "$g6" -gt 0 ] && echo ' | G6 ROSSO')"
  grep -m1 -E '^Riepilogo:' <<< "$t" | sed 's/^/      /'
  [ "$3" = "--dettaglio" ] && sed -n '/^FALLITI:$/,/^OK:$/p' <<< "$t" | grep -vE '^OK:$' | sed 's/^/      /'
done
