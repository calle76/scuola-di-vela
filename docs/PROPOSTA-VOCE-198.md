# Voce 198: colonna di destra più stretta (fermata 1, 27 dicembre 2026)

**Le prime bozze sono andate perse** (fatte fra il 20 e il 26 dicembre, mai salvate nel progetto; lezione: una bozza si salva nel progetto prima di mostrarla). Questa è la descrizione di Ale, a memoria, del 27 dicembre:

- la colonna di destra **si stringe**; in alto ci stanno **tutti i suggerimenti e i dati**, se sono attivi;
- «nodi» diventa l'**abbreviazione** (kn, il simbolo internazionale, già usato per la velocità);
- le due o tre **barre** (timone, randa, fiocco) restano, **più corte**;
- la classifica ha **solo i cognomi** (riscritti se lunghi): **i primi tre**, poi **io coi tre davanti e i tre dietro**, coi **distacchi** in tempo. Se non sono in cima al massimo sono **10 righe**;
- «così ci stava tutto, c'era poco da cambiare»;
- per i **contatti solo chi ha colpa** («Contatto: colpa tua»): la spiegazione arriva a fine regata;
- **in un secondo tempo**: il timer e altre cose che oggi si vedono sul mare.

## Bozza (27 dicembre): `sperimentale/voce-198/bozza.js`, foto in `docs/bozze-198/`

Colonna da **260 px** (oggi 390): il mare passa da 970 a 1100 px. A 1360x650, Chromium, 0 px di eccesso con Fiocco, 24 barche, tutti gli 8 dati attivi, 10 righe. Nelle foto posizione e distacchi del giocatore sono inventati, per avere le 10 righe. Provata anche a 300 px: ci sta, ma non serve.
Scelte mie: penalità «+1p» accanto al cognome; «Istruzioni» nella riga degli altri pulsanti; il consiglio su due righe (tre se non ci sta). Omonimi: oggi il gioco li distingue già col numero («Fontana 2»).

## Criteri (soglie attese nostre, scritte prima del codice nel gioco)

| # | Cosa | Soglia |
| --- | --- | --- |
| P1 | Eccesso a 1360x650, Chromium e Firefox, Deriva e Fiocco, 4-24 barche, tutti i dati attivi, il consiglio più lungo, il cognome più lungo | 0 px, nessuna riga tagliata |
| P2 | Righe della classifica, per ogni posto da 1 a 24 | primi tre + tre davanti + io + tre dietro, mai più di 10, senza doppioni |
| P3 | Lezioni, navigazione libera, moviola, rotta ottimale | 0 px di eccesso; quello che si leggeva si legge ancora |
| P4 | Regate a semi fissi | identiche al bit: cambia solo il disegno |
| P5 | La spiegazione intera del contatto | c'è a fine regata, per ogni contatto |

**Rischi:** le lezioni hanno testi lunghi, a 260 px potrebbero non starci (se no, la colonna si stringe solo in regata); con la vista più larga si vede più mare, e la mappa si centra in un altro punto.

## Esito (1.4.91, 27 dicembre 2026)

Via di Ale: «Ok», poi «Stringi i consigli piuttosto». P1-P5 passano, in Chromium e in Firefox; aggiunto P6 (consigli in due righe, con gli stessi verbi di manovra della frase intera).

- **Cambiato rispetto ai criteri:** lezioni, prove e rotta ottimale restano a 390 punti (P3 si legge così); sotto gli 860 punti di finestra la colonna sta sotto il mare, come prima. In navigazione libera è stretta.
- **P5:** 22 contatti veri del giocatore, 22 giusti. La prima misura dava 17 sbagliati su 22: il collaudo leggeva prima del verdetto, e la frase dell'attesa era ancora lunga. Corretti tutti e due.
- **Non provato:** come si gioca davvero col mare più largo: lo dice Ale.
- **Secondo tempo (198b):** il timer e le altre cose del mare dentro la colonna.
