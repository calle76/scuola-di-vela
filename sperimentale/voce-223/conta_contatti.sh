#!/bin/bash
# Voce 223: contatti del giocatore nelle stesse 77 regate del conteggio, per colpevole (dopo il via e prima). Legge e basta.
cd "$(dirname "$0")/../.."
for f in registrazioni/regata-202612*-intera.txt; do [[ $(basename $f) < regata-20261205 ]] && continue
awk '/^E .* contatto_barche .*colpa/ && / Tu /{q=($2<0)?"prima_del_via":"in_gara"; for(i=1;i<=NF;i++)if($i=="colpa"){print q, ($(i+1)=="Tu"?"colpa_del_giocatore":"colpa_del_rivale")}}' $f; done | sort | uniq -c
