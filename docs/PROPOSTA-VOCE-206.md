# Voce 206: schermata della rotta ottimale più leggibile (fermata 1, 19 dicembre 2026)

**Chiesta da Ale (19 dic):** separare la rotta ottimale dalla migliore in assoluto, con pulsanti per accendere e spegnere le linee e i tratti (andata, ritorno…). Nel gioco non è cambiato niente: ci sono solo due bozze, `sperimentale/voce-206/` (`bozza.js`, `foto.py`).

**Cosa non va oggi:** le tre linee si disegnano una sopra l'altra; il riquadro con testo e pulsanti copre più di metà della mappa; nella colonna di destra restano timone, scotta e velocità, che a regata finita non servono.

## Le due bozze

- **A, pulsanti nel riquadro in basso.** Due file di pulsanti, linee e tratti, al posto del testo. La colonna di destra resta com'è. Il riquadro copre ancora metà della mappa.
- **B, tutto nella colonna di destra (consigliata).** In alto due schede, «Rotta ottimale» e «Migliore in assoluto». Sotto, i pulsanti delle linee (tu, ottimale, assoluta, fili, layline) e una tabella coi tratti: tempo della rotta, tuo, secondi persi. Un clic su una riga mostra solo quel tratto, ingrandito. Poi il Coach. In basso resta solo la barra della moviola, e la mappa è molto più grande.

In tutte e due: all'apertura si vedono solo la tua linea e quella della scheda; fili e layline sono spenti. La migliore in assoluto si calcola quando si apre la sua scheda, con la percentuale, come oggi col tasto V.

## Criteri (per la bozza scelta; soglie attese nostre)

| # | Cosa | Soglia |
| --- | --- | --- |
| V1 | Ogni pulsante accende e spegne solo la sua linea (punti del suo colore sulla mappa) | tutti, acceso e spento |
| V2 | Tratto scelto: si disegna solo quel tratto, tutto dentro la mappa e non coperto dalla barra | tutti i tratti, percorsi corti, lunghi e triangolo |
| V3 | Tempi della tabella | uguali a quelli di `rotSpiega`; la somma dei tratti è il totale |
| V4 | Pannello a 1360x650, caso peggiore (sei tratti, tre frasi del Coach) | 0 px di eccesso |
| V5 | Chiudendo, la colonna di destra torna com'era; moviola normale non cambiata | identiche |
| V6 | Tasti B e V, frasi del Coach cliccabili, calcolo con la percentuale | funzionano come oggi |
| V7 | Rotta calcolata e regata | identiche: cambia solo il disegno |

**Costanti:** nessuna di fisica; margini e colori sono scelte nostre. **Fonti:** non servono. **Rischi:** i collaudi che leggono il testo di oggi (`collaudo_coach`, `collaudo_rotta_leggibile`, `collaudo_rotta_assoluta`) vanno aggiornati; sugli schermi bassi la tabella può non starci (V4).

## Esito: 1.4.60 (19 dicembre 2026; Ale ha scelto la B)

`collaudo_rotta_schermata.py`, cinque regate del torneo col pilota (una lunga a sei tratti, quattro corte, due delle quali a triangolo):

| # | Esito |
| --- | --- |
| V1 | 15 prove su 15: colori contati sulla schermata per le tre linee, disegno intercettato per fili e layline |
| V2 | 42 viste su 42: linee dentro la mappa e sopra la barra |
| V3 | tempi uguali a `rotSpiega`, somme uguali al totale, nelle due schede |
| V4 | 0 px di eccesso, pagina e colonna, con sei tratti e tre frasi lunghe del Coach |
| V5 | colonna e moviola normale identiche dopo la chiusura |
| V6 | V, B, frasi del Coach e percentuale funzionano |
| V7 | calcolo e frasi del Coach non toccati; regate uguali al riferimento in `collaudo_coach` |

**Dal revisore** (niente di grave), corretti: lato sbagliato nella scheda assoluta se la linea si taglia a lato già iniziato; lo spazio dopo un clic su una scheda ripremeva la scheda invece di fare pausa; pulsanti della moviola fuori dal riquadro con finestre strette; colonna che poteva restare nascosta se la moviola non si apriva. Ognuno ha il suo controllo nel collaudo, tranne l'ultimo, che nel gioco non si sa far succedere.

**Differenze dalla bozza:** resta la riga coi tasti e il tempo della moviola; sulle boe solo il nome.
