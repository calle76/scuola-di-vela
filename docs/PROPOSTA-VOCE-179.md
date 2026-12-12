# Proposta: una regata su quattro del torneo a 6-8 nodi (voce 179)

*12 dicembre 2026, Claude (Opus), fermata 1: il codice del gioco non cambia. Decisione di Ale del 12 dic in `DECISIONI.md` (voci 178 e 179).*

## Com'è oggi (letto nel codice, 1.4.28)

- `torNuovo` (`js/regate.js`): ogni regata del torneo sorteggia direzione (`wind`, multipli di 45°) e forza: **10 o 12 nodi, metà e metà**. Nelle tappe della stagione la forza è quella della tappa (`tp.tws`), uguale per le quattro regate.
- La giornata «vento leggero» (`GIORNATA_D.leggero`, 1.4.27: salti di 10-15°, mezza oscillazione 60-100 s, cali più lunghi) scatta solo con `tws <= 8`: **oggi non scatta mai**.
- La finestra d'arrivo (`torFinestra`) è il tempo del primo arrivato × 1,5: si allunga da sola con le regate più lente.
- La barca ha la polare da 4 a 20 nodi; la misura della 178 (900 regate intere a 6-8 nodi) ha già mostrato che il gioco a quei venti gira senza errori e che i rivali non arrivati sono circa uno per regata, come a 10-12.

## Il modello più semplice

In ogni torneo **esattamente una regata su quattro** (sorteggiata) ha 6, 7 o 8 nodi (sorteggiati, uguali probabilità); le altre restano come oggi. Vale ovunque c'è il torneo lungo: torneo singolo, allenamento, tappe della stagione, finale. Nella Scuola niente.

- **Come senza toccare il resto:** i due numeri a caso nuovi (quale regata e quanti nodi) si pescano **alla fine** di `torNuovo`, dopo rivali e caratteri; così rivali, direzioni e forze delle altre regate restano quelli di oggi per lo stesso seme. Cambiano i numeri a caso usati dopo (le regate): i confronti al bit dei collaudi del torneo passano alla versione nuova.
- **Con un amico** (codice della stagione) i numeri escono già dal codice (`stRnd`): tutti e due vedono la stessa regata leggera.
- Interruttore `LEGGERA` (acceso alla fermata 2 se i criteri passano); spento = gioco identico al bit.
- **Testi:** il riquadro prima della regata dice già i nodi; l'elenco delle tappe della stagione dice i nodi della tappa: diventa «10 nodi (una regata 6-8)». Da rileggere: riquadro del torneo, `IL-GIOCO.md`, lezioni che citano 10-12 nodi.
- Conseguenza voluta: la giornata «vento leggero» comincia a esistere (circa 3 regate leggere su 10, come scritto nella 1.4.27).

Scelta tecnica di Claude (dichiarata): «una su quattro» letta come **esattamente una per torneo**, non «ogni regata col 25%» (con questa, un torneo su tre non ne avrebbe nessuna).

## Criteri (soglie scritte ora, attese nostre; semi di guardia 9001-9300, conferma 9301-9600 mai usati)

| # | Cosa | Soglia |
| --- | --- | --- |
| N0 | Interruttore spento: `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` e confronti al bit dei collaudi | identici |
| L1 | Su 1000 tornei sorteggiati: regate leggere per torneo | 1 in tutti; 6, 7 e 8 nodi ciascuno fra 28 e 38% |
| L2 | Rivali non arrivati e contatti nelle regate leggere (900 regate intere, pilota dei collaudi) contro le stesse a 10-12 | non oltre +10% (più largo del 5% della 178: qui cambia il vento di tutta la regata, non un dettaglio) |
| L3 | Il pilota arriva | 100% |
| L4 | Durata delle regate leggere | riportata; mediana non oltre 1,6 volte quella a 10 nodi (polare a 45°: 3,7 contro 5,2 nodi = 1,4) |
| L5 | Distacco esperti − pilota a 6-8 nodi | riportato (oggi a 10-12: circa −21 s; alla 178 a 6-8: −32 s) |
| L6 | Giornata «vento leggero»: quante regate leggere la pescano | riportato; atteso circa 30% |
| K7 | Pannello a 1360x650 con «6 nodi» nel riquadro | zero pixel in più |
| T | Collaudi del torneo, della stagione e dell'amico | verdi (confronti al bit rifatti sulla versione nuova) |

## Rischi

- **L2 è il nodo già visto** nella 176 A e nella 178: più regate lente, più rivali fuori dalla finestra. Se L2 non passa: prima si guarda dove sono quei rivali alla chiusura (il punto del revisore sulla 178), poi si decide.
- La giornata «vento leggero» non è mai stata giocata né collaudata dentro un torneo: salti di 10-15° ogni 60-100 s possono rendere la regata molto a caso. L6 la conta; Ale la prova giocando.
- Con meno vento il pilota dei collaudi potrebbe uscire dalle fasce di alcuni collaudi tarati a 10-12 nodi: si vedrà nel giro mirato.

## Dopo

Se entra, si riprova la **178** (lato con più vento) sulle regate leggere, guardando prima i rivali non arrivati.

**Costo:** basso nel codice (una manciata di righe in `torNuovo` più i testi), medio nelle misure (un giro «Misura» e il giro mirato dei collaudi del torneo). Opus per il codice, Sonnet per i testi.

**Serve da Ale:** il via («via 179»).

## Esito (12 dicembre 2026; via di Ale; entra nella 1.4.29)

| # | Soglia | Misura | Esito |
| --- | --- | --- | --- |
| N0 | interruttore spento identico | `LEGGERA` false: il codice nuovo non pesca numeri a caso; controlli veloci identici; L1 sul gioco senza patch: 0 regate leggere su 1000 tornei (il metro vede lo zero) | passa |
| L1 | 1 per torneo; 6/7/8 fra 28 e 38% | 1000 tornei su 1000 con una; 33,3 / 33,4 / 33,3%. Direzioni, rivali e regate non leggere uguali a prima in 1000 tornei su 1000 (`misura_l1.py`) | passa |
| L2 | non arrivati e contatti non oltre +10% | guardia 9001-9300: non arrivati 285 → 309 (+8,4%), contatti 200 → 113 (−44%); **conferma 9301-9600: 282 → 291 (+3,2%), 211 → 136 (−36%)** | passa |
| L3 | pilota arriva 100% | 600 su 600 in tutti e due i venti | passa |
| L4 | durata ≤ 1,6 volte | 812 contro 621 s mediani: 1,31 (guardia 1,30, conferma 1,32) | passa |
| L5 | distacco esperti − pilota, riportato | 10-12 nodi −27,4 s; 6-8 nodi −37,9 s: col vento leggero i rivali restano più indietro (come alla 178) | riportato |
| L6 | giornata «vento leggero», riportato | lettura del codice (`giornataPesca`): con 8 nodi o meno la scelta «mare» diventa «leggero», cioè il 30% delle regate leggere; le misure L2-L4 la contengono già | riportato |
| K7 | pannello | «6 nodi» è più corto di «10 nodi»; `collaudo_pannello` 1360x650 e 1360x768 verdi | passa |
| T | collaudi | giro mirato verde nei due browser (vedi `CHANGELOG.md` 1.4.29) | passa |

**Strumenti:** `sperimentale/voce-179/misura_l1.py`, `leggi_l2.py`; regate intere con `sperimentale/voce-168/misura_intere.py` (10-12) e `voce-178/misura_intere_leggero.py` (6-8), giri Misura 48947039265 e 48947041720, nessun errore della pagina. Le regate intere sono state misurate sul gioco 1.4.28 col vento forzato: è lo stesso gioco della regata leggera, senza bisogno della patch.

**Da tenere d'occhio:** L5 dice che col vento leggero gli esperti sono circa 10 s più lontani dal pilota: le regate leggere sono un po' più facili. **Prossimo passo della voce:** riprovare la 178 (lato con più vento) su queste regate, guardando prima dove sono i rivali non arrivati.
