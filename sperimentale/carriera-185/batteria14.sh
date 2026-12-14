# Batteria intera della carta (T5 di PROPOSTA-SINGOLE.md), con la taratura del 14 dic.
# Uso: bash batteria14.sh PREFISSO "primo ultimo" ["primo ultimo" ...]   es.: bash batteria14.sh tb14 "1 200" "4001 4200"
# Le uscite vanno in PREFISSO-NOME-primo-ultimo.txt. Prima del 14 dic stava in $TMPDIR ed è andata persa con la sessione.
cd "$(dirname "$0")"
P=$1; shift
X='"passo":0,"pari":1'
J="{\"porta_tappa\":1,\"peso_sotto\":0.6,\"p_porta\":1,\"porta_premio\":3,\"fortuna_singola\":1,\"una_porta\":1,\"porta_affid\":1,\"fortuna_meriti\":55,\"giu\":0.3,\"fortuna_stagione\":1,\"sostituzione\":0.15,\"eventi\":1,\"campione\":0.2,\"assente\":0.1,\"ritmo\":0.7,\"sost_min\":1,\"consigli\":1,$X}"
for g in "$@"; do set -- $g
node eventi14.js $1 $2 "{\"ritmo\":0.7,\"sost_min\":1,\"consigli\":1,$X}" > $P-R-$1-$2.txt
node ritmo14.js $1 $2 "{\"sost_min\":1,\"consigli\":1,$X}" > $P-K-$1-$2.txt
node consigli14.js $1 $2 "{$X}" > $P-G-$1-$2.txt
S2_PROFILO=audace node singole.js $1 $2 "$J" > $P-singole-$1-$2.txt
node decisioni14.js $1 $2 "{\"fortuna_stagione\":1,\"sostituzione\":0.15,\"eventi\":1,\"campione\":0.2,\"assente\":0.1,\"ritmo\":0.7,\"sost_min\":1,\"consigli\":1,$X}" > $P-dec-$1-$2.txt
node sost14.js $1 $2 "{\"eventi\":1,\"campione\":0.2,\"assente\":0.1,\"ritmo\":0.7,\"sost_min\":1,\"consigli\":1,$X}" > $P-X-$1-$2.txt
node fortuna14.js $1 $2 "{\"sostituzione\":0.15,\"eventi\":1,\"campione\":0.2,\"assente\":0.1,\"ritmo\":0.7,\"sost_min\":1,\"consigli\":1,$X}" > $P-F-$1-$2.txt
node controllo_carta.js $1 $2 > $P-carta-$1-$2.txt 2>&1; node avviso_carta.js $1 $2 >> $P-carta-$1-$2.txt
done
echo fatto
