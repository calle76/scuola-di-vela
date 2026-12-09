# Proposta: dire perché un premio del torneo c'è o non c'è (voce 172, 9 dic 2026, fermata 1)

Gioco 1.4.18 → 1.4.19. Cambia solo il testo della classifica finale e della registrazione; i premi assegnati restano gli stessi.

## Il fatto

9 dic, torneo di Ale (14:12, 14:32, 17:56, 18:19): nelle quattro regate nessun contatto con colpa sua e nessuna penalità (0 su tutte, dai file), ma alla classifica finale «niente nuovi» in bacheca (c'era solo un premio vecchio). Per il codice (`bacPremi`, `js/regate.js`) dovevano uscire «Fair play» (nessun contatto con colpa tua) e «Senza penalità» (nessun punto né giro).

Misurato il 9 dic con un pilota in torneo (4 regate di fila, fino alla classifica): su 25 tornei, i 6 senza colpe né penalità hanno dato tutti e due i premi; la lettera «colpa tua» corrisponde alle righe «Tu, contatto con…». **Il caso di Ale non è riprodotto.** Una prova con la pagina ricaricata a metà torneo non vale: dopo il ricaricamento le regate 3 e 4 vanno diversamente, quindi non confrontabili. Non sappiamo se è un difetto del gioco, del salvataggio dopo ore, o altro.

**Aggiunta (9 dic sera):** Ale ha giocato le quattro regate in momenti diversi, ricaricando la pagina fra una e l'altra. Controllato in Chromium (2 tornei, uno senza colpe e uno con una colpa alla regata 2): le righe del torneo (`tor.ris`) dopo il ricaricamento sono **identiche** a prima, comprese le lettere di colpa e le penalità. Il ricaricamento fra due regate completate non perde dati; resta da provare il ricaricamento **a regata in corso o a regata finita ma non ancora registrata** (`torAperta`), che potrebbe perdere o rigiocare una regata. Il caso di Ale non è ancora spiegato.

## Proposta

1. `bacPremi` oltre agli id dei premi restituisce, per ognuno dei quattro (Partenza perfetta, Fair play, Rimonta, Senza penalità), **sì o no e il motivo**: per esempio «Fair play: no, contatto con colpa tua alla regata 2», «Senza penalità: sì, 0 punti e 0 giri in 4 regate», «Partenza perfetta: no, la migliore è stata a 3,2 s dal via». I motivi si leggono dalle stesse righe che decidono i premi, non da un secondo conto.
2. La classifica finale del torneo mostra queste righe sotto «Nuovo in bacheca» (compatte, col riquadro dei premi già presente, senza uscire dal pannello a 1360x650).
3. La registrazione dell'ultima regata del torneo riceve una riga evento `premi_torneo` con le stesse quattro risposte, **se il file è ancora aperto alla chiusura del torneo** (il file si chiude pochi secondi dopo l'arrivo del giocatore: da verificare; se si chiude prima, le righe stanno solo nella classifica e, in più, la riga d'intestazione dell'ultima regata dice «torneo: regate N di 4, colpe tue: …, penalità: …», cose già note all'inizio di quella regata).
4. Il torneo ripreso dal salvataggio dice quante regate ha ricaricato (`regate_ricaricate`), così si vede se i dati delle prime regate sono arrivati.

## Criteri (scritti prima, attese nostre)

- **P1 (i motivi sono veri):** su 40 tornei col pilota (semi fissi), i quattro sì/no del testo coincidono con un conteggio indipendente fatto sulle liste di penalità e sulle linee di partenza di ogni regata: 40 su 40.
- **P2 (i premi non cambiano):** gli id assegnati sono identici al bit a quelli della 1.4.18 sugli stessi 40 tornei.
- **P3 (il pannello):** a 1360x650 senza pixel di eccesso, nel caso peggiore (4 premi con motivo lungo, torneo a 6 barche, con l'amico).
- **P4 (il metro misura):** due mutanti (il Fair play ignora la lettera `t`; il Senza penalità ignora i giri) cambiano almeno un sì/no del testo e il collaudo li vede.
- **P5 (come un giocatore):** pagina senza `#collaudo`, un torneo vero giocato dal pilota fino alla classifica, 0 errori della pagina, righe presenti.
- Ripetizioni: P1, P2 e P4 in Chromium e Firefox; dichiarato che 40 tornei sono pochi per eventi rari.

## Poi (parte B, solo se la A non spiega il caso di Ale)

Il caso di Ale va letto con le righe nuove alla prossima partita. Se «Fair play: no» compare senza una colpa vera, si ha il difetto e si cerca la causa nel salvataggio del torneo (`progress.torneo`: le righe `c`, `pp`, `g` e `dsq` ricaricate dopo ore); in quel caso una proposta a parte, col seme e il registro dei fotogrammi se serve (voce 119 B).

## Rischi

- Il testo in più riempie la classifica già lunga: P3 lo misura.
- Le regole dei premi non cambiano; se i motivi mostrano un premio dato male, si riporta com'è e si propone a parte.

## Cosa serve da Ale

Il via. Mod.: Sonnet (testo e collaudo); Opus solo se P2 non passa.
