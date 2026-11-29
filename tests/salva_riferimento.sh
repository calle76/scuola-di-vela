#!/bin/bash
# Voce 109: salva il «gioco com'è» di un giro «Misura» già fatto come riferimento della sua versione, in tests/misure-salvate/vX.Y.Z/NOME.txt.gz.
# Poi i giri «Misura» della stessa versione si lanciano con -f riferimento=tests/misure-salvate/vX.Y.Z/NOME.txt.gz e non rimisurano il gioco.
# NOME dice script, semi e argomenti, per esempio banco-t1-2001-3000 o regate-m4-lungo-5001-5150.
# Uso: bash tests/salva_riferimento.sh ID_DEL_GIRO NOME   (esce dalla sandbox: github.com, api.github.com e il deposito degli artefatti)
set -euo pipefail
ID=$1; NOME=$2
cd "$(dirname "$0")/.."
SHA=$(gh run view "$ID" --json headSha --jq .headSha)
VER=$(git show "$SHA:js/gioco.js" | grep -oE 'VERSIONE = "[0-9.]+"' | grep -oE '[0-9.]+')
ORA=$(grep -oE 'VERSIONE = "[0-9.]+"' js/gioco.js | grep -oE '[0-9.]+')
[ "$VER" = "$ORA" ] || echo "attenzione: il giro è della $VER, il gioco qui è alla $ORA (si salva sotto v$VER)"
T=$(mktemp -d)
gh run download "$ID" -n misura-tutto -D "$T"
[ -s "$T/gioco.txt" ] || { echo "il giro $ID non ha il gioco com'è"; exit 1; }
mkdir -p "tests/misure-salvate/v$VER"
gzip -9 -c "$T/gioco.txt" > "tests/misure-salvate/v$VER/$NOME.txt.gz"
echo "salvato tests/misure-salvate/v$VER/$NOME.txt.gz (giro $ID, commit ${SHA:0:7}, $(grep -c '' "$T/gioco.txt") righe)"
