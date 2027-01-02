# Cose da fare, in ordine

**Riordinata il 31 dicembre 2026** (chiesto da Ale): voci doppie unite, voci già fatte tolte. Testo di prima: `archivio/DA-FARE-prima-del-riordino-31dic.md`; storia di ogni voce: `archivio/DA-FARE-lunga-31dic.md` e `-15dic.md` (`grep -n "| 114 |"`).
**Come si usa:** si lavora **dalla prima riga del primo blocco aperto**, fino in fondo. Criterio (Ale, 1° dic): prima ciò su cui si tarano le altre; abbellimenti alla fine. Ogni voce ha le sue due fermate. Una voce, una riga; **il file sta sotto 20 KB**.
**Regola di Ale (17 nov):** i «via» grossi tutti insieme quando tornano i crediti; con pochi crediti solo testi, collaudi, proposte. I rivali si misurano sulle regate del torneo; la Scuola basta che non peggiori.
**Mod.:** Opus per motore, guida dei rivali, fisica e cause; Sonnet per testi, collaudi, proposte, correzioni piccole.

## Cosa serve da Ale

- **Un via (proposta pronta):** 129 prototipo della terza barca; 128 proclamazione (non urgente). **Via già dato:** **211 (la prossima)**, 191 P2 (dopo la 218), 82 (dopo il blocco 3).
- **Da giocare, in ordine:** la 1.5.15 da prodiere (Fiocco, 10 e 14 nodi); da timoniere (Fiocco, 14 nodi, virate con E e senza, prodiere bravo e scarso); la stagione di prova con le scelte (224); una regata a 24 barche (216); la colonna stretta (198b); la protesta (223).
- **Da decidere, una alla volta:** il CV del compagno in numeri o parole, e se il compagno cresce (`TRAMA.md` §6); punteggio e finale della stagione a 24 (221, serve prima la proposta); i nomi dei rivali (82).
- **Da chiedere:** al velista C1-C6, I1 e I2 (`DOMANDE-AL-VELISTA.md`; la I2 serve alla 202); a Lucio il finale (oss. 135). Pagine di `racingrulesofsailing.org` in `fonti-pdf/`.
- **14** — Copia fuori da GitHub: `bash tests/copia_su_disco.sh` ogni tanto.

## Blocco 1 — Il Fiocco (Ale, 30 dic: «Vorrei lavorare sulla barca del fiocco»)

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 232 | **Chiusa nella 1.5.17.** Resta a parte: `colonna_stretta` P5, un contatto su 42 in cui la riga corta e la colpa registrata non coincidono, causa non trovata | `PROPOSTA-VOCE-232.md` §7 | Opus |
| 233, 229 | **La manovra a due e fare il prodiere.** Fatti in navigazione libera: tu prodiere (1.5.10, 1.5.12) e il compagno quando timoni tu (1.5.14), **li prova Ale** (da timoniere corretto nella 1.5.19, §14). Da prodiere senza sosta al centro: fatto nella 1.5.15 (§13), **lo prova Ale.** Poi, ognuno con la sua proposta e il suo via: prima della partenza e allenamento coi rivali, in tutti e due i ruoli (lì E è ancora quello vecchio); i rivali; le offerte da prodiere in carriera | `PROPOSTA-VOCE-233.md` §5, §11 e §13, `PROPOSTA-VOCE-229.md` §8, `CARRIERA.md` §3 | Opus |
| 222, 230, 193 | **Difetti rimasti della barca, in un giro solo:** Z toglie la forza del fiocco (oss. 209); con la barra veloce rallenta troppo poco, e virare in fretta costa meno che accompagnare; da 22 nodi al traverso dondola da sola (causa ignota) e la mappa legge la velocità in un istante invece che in media; scuffie sottovento virando in raffica a 19-22 nodi; `fiocco_banco.js` non passa (G1 a 30, 90 e 100 gradi, G6 tre barche ferme a 4 nodi); P6 della 193; rivale a 25-30 nodi; contatto a 469 s della regata `20261226-1807` | `PROPOSTA-VOCE-222.md`, `-230.md` §5 e §9, `-193.md`, `sperimentale/manovre/` | Opus |
| F3 | **Lezioni e carriera del Fiocco**, a manovre definitive: lezioni non obbligatorie sulle manovre a due (E, fiocco rimasto di là, farfalla, fiocco a collo; **avvisare sempre e «giù la testa»**, F272), che aumentano la Preparazione; nella stagione il quarto pezzo dell'usura, il fiocco, e il CV del compagno | `PROPOSTA-FIOCCO-NEL-GIOCO.md`, `PROPOSTA-FIOCCO-F2.md`, `CARRIERA.md`, `TRAMA.md` §6 | Opus |
| 198b | **Secondo tempo della colonna stretta** (Ale, 27 dic): dentro anche il timer e altre cose che oggi stanno sul mare. Prima Ale gioca la 1.4.91 e dice se la colonna va bene | `PROPOSTA-VOCE-198.md` | Opus |

## Blocco 2 — La regata a 24 barche (prima di tattica e stagione, che si tarano qui)

**Chiuso:** il numero di barche è 24 per tutte e due le barche (210, §9.26 della 218; Ale, 28 dic). **I ritardi alla partenza restano un limite dichiarato:** `e.patch` non passa la conferma, più contatti (218 §9.41).

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 218 | **Rivali che non si scontrano, quello che resta:** (1) con le tabelle della 1.4.88, a 24 barche, boe sbagliate 9 → 15 e contatti prima del via 53 → 70 su 60 regate, causa non nota: guardarli uno per uno; (2) 24 barche ricontrollate col codice finale (§9.23), giro completo, mappa; (3) **chiusura del blocco: pulizia e revisione critica di tutto, 219 compresa** (Ale). In gara i rivali cedono in media 254 s (oss. 199-200, 204, 211) | `PROPOSTA-VOCE-218.md` | Opus |
| 211 | **I rivali passano sopra le boe senza penalità** (Ale, 20 dic). Contato il 2 gen su 300 regate: 1,4 tocchi a regata in Deriva e 2,2 col Fiocco con 6 barche, 5,9 e 10,8 con 24; quasi metà proprio sopra; 144 giri a vuoto. **Provata il 2 gen** (`scelta-p.patch`): sopra la boa 0, tocchi −50/−59%, ma partenze tardi e contatti a 6 barche in più (§7). **Ale, 2 gen: così no, niente contatti in più**; si riprova. **LA PROSSIMA, via già dato: si riparte dal §8.** Guardare lì anche le boe dal lato sbagliato della 232 | `PROPOSTA-VOCE-211.md`, oss. 183 e 213 | Opus |
| 215 | **Molte barche fuori tempo a 24** (31 dic, Chromium: ne arrivano 7-10 su 24): capire se è la finestra d'arrivo, fatta per 6 barche, o la partenza affollata. Serve alla 221 | `tests/collaudo_allenamento_flotta.py` F1 | Opus |
| 214, 216 | **Chi parte tardi e chi non arriva: cause trovate (2 gen).** A 6 barche due terzi del ritardo è chi, oltre la linea, cede e se ne va di bolina invece di tornare. Variante `rientro-a.patch`: ritardi −37% in Deriva, contatti non in più, ma spillo toccato +25%; nel Fiocco contatti 109 → 113, **non entra**. **Ale: in Deriva entra con la 211.** Chi non arriva a 24 è fuori dalla finestra d'arrivo (1%), non perso. Fiocco a 24: affollamento dietro la linea | `PROPOSTA-VOCE-214.md`, in fondo | Opus |
| 219 | **Vele e venti, Deriva e Fiocco:** V1-V9 e tabelle dei rivali del Fiocco **fatti** (1.4.81, 1.4.88). **Resta:** la previsione della frenata che non conta `aiuto216` (l'aiuto resta, Ale) e la tabella di frenata della Deriva, troppo forte dell'11-13% | `PROPOSTA-VOCE-219.md` §28-29 | Opus |
| 213 | **Giuria: riconoscere chi sta già girando per cedere** (caso ufficiale 92, da 16 a 0 su 16 con la 1.4.63). Idea del revisore: chi cede «si tiene lontano» se passa libero con la prua vera **oppure** continuando a girare al ritmo che si vede. Prima la proposta coi criteri; rifare la scena c92 perché P passi davvero libera; provare anche le stesse mure | `PROPOSTA-VOCE-207.md` | Opus |
| 191 | **Percorsi per barca e per giornata**: P1 nel gioco (1.4.46). **P2, arrivo di lato: via di Ale il 24 dic, dopo la 218** (LGA e LRA dei disegni olimpici, a sorteggio per torneo); P3 trapezio solo se serve | `PROPOSTA-VOCE-191.md` | Opus |

## Blocco 3 — Rivali: testa e carattere (a guida sistemata)

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 217 | **Più tattica ai rivali** (Ale, 22 dic): dopo la 216 e la 218, a guida sistemata (Ale, 24 dic: «dare un senso alla loro regata»: ogni rivale ha un piano suo, che si vede da come corre). Pezzi piccoli, uno per volta, ognuno con fonte e misura (il pilota perde più posti, contatti non oltre una soglia scritta prima): lato favorito della linea, salti di vento in bolina, copertura di chi segue, dosi diverse per livello. **Base (Ale, 26 dic): la tattica va ai 4-6 rivali veri, abitudini fisse ai conosciuti, il resto è flotta (`DECISIONI.md`)** | proposta da scrivere | Opus |
| 114 | **Guida dei rivali come macchina a stati.** Entrati: stato della guida, memorie, partenza passo 2, sblocco fra rivali. Boe: **chiuse senza entrare** (dieci varianti); si riaprono solo con una previsione che conosca la curva del giro. Dentro anche: attesa prima del via (114 A, patch `v114e`), zig-zag (104), ingaggio prima di virare, interruttori V106, V122, V108 (112). **Casi veri:** oss. 165 e 172, regate di Ale del 21 dic 19:54 (M1) e del 22 dic 00:36 (816-856 s); dettaglio in `archivio/DA-FARE-lunga-31dic.md`. **Criteri fissati:** alle boe prima F5 sotto 46 contatti; verdi `avversari_deriva` caso 83 e `avversari1b` scenario 5 in Firefox | `PROPOSTA-VOCE-114.md`, `-114-PARTENZA`, `-114-BOE`, `-114A` | Opus |
| 105 | **Chi ha la precedenza scansa all'ultimo:** giuria fatta (1.3.84); la guida (A2) **aspetta la 114** (Ale, 14 dic) | `PROPOSTA-VOCE-105.md` | Opus |
| 167 | **Carattere del rivale fisso per persona:** A e B1 entrate (1.4.15, 1.4.16); B2 (l'aggressivo copre) ferma dopo tre varianti, B3 e B4 con lei | `PROPOSTA-VOCE-167.md` §10 | Opus |
| 95 | **Rivali by the lee:** non fa guadagnare velocità, risparmia una strambata vicino a layline o boa. Aperta (Ale, 14 dic); prossimo: proposta | `PROPOSTA-STRAPOGGIO-86.md` | Sonnet |
| 223 | **La protesta:** fatta nell'allenamento, spenta all'inizio (1.4.89). Resta: Ale la gioca; prima di portarla nel torneo, più incroci veri e il dubbio sulla giuria (oss. 212) | `PROPOSTA-VOCE-223.md` §8 | Opus |

## Blocco 4 — Carriera e storia (nella prova; ogni idea nuova prima in `TRAMA.md`)

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 224 | **Le scelte nella carriera** (Ale: «Che non siano rare. Che abbiano effetti. Non banali.»). Nella prova: tappa di prova, il nuovo, i migliori, usura, sfida, campo, tre storie, giornale (1.4.96-1.5.5): **le gioca Ale.** **Resta:** togliere 5 schede e rifarne 7 (`REVISIONE-AVVENIMENTI.md` §8); Affidabilità; riparazione che costa di più; perché qualche regata non finisce (12 su 600); Libretto di Deriva (la stagione vinta non vi entra); S8 non passa (principiante primo dei suoi 12 volte su 100, atteso 15-50). `PROPOSTA-VOCE-224.md` da parte, senza via | **`TRAMA.md`**, `PROPOSTA-SCELTE-CARRIERA.md`, `PROPOSTA-SCELTE-IN-STAGIONE.md`, `PROPOSTA-TELAIO-CARRIERA.md`, `PROPOSTA-USURA.md` | Opus |
| 226 | **La mappa degli avvenimenti** (Ale, 29 dic: «molto fedele a ciò che avrà il gioco», «per verificare velocemente aggiunte o cambiamenti»). Un elenco solo, letto dal gioco, dallo strumento che gioca centinaia di carriere e dalla mappa. **Fatta: 1.4.99** (`js/avvenimenti.js`, lo legge anche il gioco). Resta la regola: ogni scelta nuova passa prima dall'elenco. Da portare ad Ale, una domanda alla volta: ~~chi non c'è più~~ (deciso, `TRAMA.md` §1), scelte ovvie, no senza seguito, ripetizioni. | `PROPOSTA-MAPPA-AVVENIMENTI.md` | Opus |
| 221 | **La stagione unica a 24 barche** (Ale, 25-29 dic): flotta unica, sempre tutti in acqua. Nella prova la stagione è già una sola. **Con questa voce vanno via:** il riquadro «Torneo» dalla carriera (Ale, 31 dic), il segno `ritiri`, la frase «Il file non dice quali tappe hai lasciato», i due circuiti nella pubblica (non prima: Ale, «Ok aspettiamo»). **Da decidere, con una proposta:** punteggio e scarto, finale (F253-F254), tre nomi che mancano, quanti rivali con nome e carattere, penalità sul punteggio (20% di chi non arriva). Insieme: il quaderno dei posti. **Dopo** la 218 e la 215 | `PROPOSTA-VOCE-224.md`, `CARRIERA.md` §1-2, `PROPOSTA-VOCE-210.md`, `PROPOSTA-QUADERNO-DEI-POSTI.md` | Opus |
| 103 | **Carriera per tutti i livelli:** tappa (a) fatta (1.3.83); il resto nell'ordine di `CARRIERA.md` §10 | `PROPOSTA-CARRIERA-TAPPA-A.md` | Opus |
| 185 | **Carriera aperta nel gioco pubblico:** decisa e simulata; si costruisce in `?prova`, che resta un cantiere. Non urgente: è l'arrivo di 224 e 221 | `CARRIERA.md`, `PROPOSTA-CARRIERA-NEL-GIOCO.md` | Opus |
| 82 | **Rivali che crescono e imparano dai propri errori:** via di Ale (2 dic), riscritta sulla carriera aperta; i numeri vanno rifatti con 24 barche (la proposta dice 16). Mancano le liste dei nomi (Ale). Dopo il blocco 3 | `PROPOSTA-RIVALI-CHE-CRESCONO.md`, `PROPOSTA-RIVALI-CHE-IMPARANO.md` | Opus |
| 101 | **Marcatura:** marcano i 2-3 rivali veri della storia, anche fra loro; il Coach lo dice e consiglia quando marcare. Con la 103, tappa 5 | `CARRIERA.md` §7, `PROPOSTA-MARCATURA.md` | Opus |
| 141, 197, 59 | **Un Coach solo, il Maestro** (Ale, 27 dic): 31 storie e finale scritti, fermi; diario e inverno nella prova. **Giudizio di Ale (28 dic): così non va,** si riprende col riesame della storia (224), che è ancora da fare. Insieme: frasi a pezzi dai fatti della regata, senza AI (197; un modello piccolo e gratuito solo se Ale vuole); domanda e manovra a fine regata (59) | `DIALOGHI-CARRIERA.md`, `PROPOSTA-INVERNO-DI-PROVA.md`, `IDEE-CARRIERA-COACH.md`, `PROPOSTA-VOCE-197.md` | Opus |
| 74 | **Storico dei rivali:** resta la riga a fine torneo (consigliata) | `PROPOSTA-STORICO-RIVALI.md` | Opus |

## Blocco 5 — La terza barca (voce 129; è l'ultima, con dentro la Tattica)

**Deciso (Ale, 24 e 31 dic):** uno skiff a due col gennaker, **diverso** da Deriva e Fiocco («stavano diventando troppo uguali»); la 49er come riferimento per i numeri, senza nome nel gioco; niente catamarano. **Il passo 1 non aspetta gli altri blocchi:** un po' a ogni sessione, mentre girano le misure.

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 129.1 | **Fonti: quasi bastano per la proposta.** Ci sono: velocità in regata (F230), resistenza dello scafo fino a 11 nodi (F179), spinta delle vele con lo spinnaker su una deriva (F4), misure della barca (F277, F281), raddrizzamento (F280, F281), strambata 8-10 m e 12 s (F282), velocità per fascia di vento anche oltre i 15 nodi (F287), manovre e regolazioni (F277-F279, F284, F285). **Mancano:** resistenza sopra gli 11 nodi, secondi persi in virata, per issare e per ammainare | `FONTI-PUBBLICHE.md`, `LIBRERIA.md` | Sonnet |
| 129.2 | **Proposta e prototipo della fisica**, in `sperimentale/`: planata, due al trapezio, vento apparente che gira. **Due modelli delle velocità fatti (1 gen), nessuno passa tutto.** Il secondo sbaglia del 7% in media sul 49er e azzecca i tempi di 29er e RS800; scafo corretto a mano (0,55). **Proposta del prototipo da guidare scritta (2 gen), aspetta il via.** Siti per Ale in `SITI-DA-GUARDARE.md` | `PROPOSTA-TERZA-BARCA.md`, `sperimentale/voce-129/SECONDO-MODELLO.md` | Opus |
| 88 | **Onde:** ferme fino a questa barca (Ale, 13 dic); il banco è pronto, si rilancia con la sua barca | `PROPOSTA-ONDE-PASSO-F.md`, `sperimentale/onde-88/BANCO-ONDE.md` | Opus |
| 129.3 | **Barca nel gioco:** comandi (D è tenuto per il gennaker), ruoli di timoniere e prodiere, che qui fa anche il tattico; poi rivali, lezioni, medaglie | `IL-GIOCO.md`, `CARRIERA.md` §3 | Opus |
| 129.4 | **Carriera sulla terza barca:** gli sponsor e le loro richieste, la stagione, le storie | `CARRIERA.md` §3 e §10, `TRAMA.md` §5-6 | Opus |

## Strumenti (in parallelo, quando servono o con pochi crediti)

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 234 | **31 voci del giro senza una rottura finta registrata** (erano 42, contate il 31 dic 2026 cercando nei file; alcune sono state provate a mano da un revisore, ma non è ripetibile): si sa che passano, non che cadrebbero. **Fatte le 11 recenti** (righe `v234-`): tre collaudi su 11 non vedevano una rottura. Poi `protesta`, `colonna_stretta`, `regate`, `sei_barche`, `non_partite`. Una riga ciascuna in `tests/controprove.py` | `COLLAUDI.md` | Sonnet |
| 102 | **Banco delle precedenze:** tappe 1-3 fatte (6800 scene); resta da completare per i livelli dopo (sorpassi e virate convergenti: pochi contatti veri) | `PROPOSTA-BANCO-PRECEDENZE.md` | Opus |
| 166 | **Simulatore di carriere** (Ale, 8 dic): mille carriere a numeri, più qualche decina in acqua. Dopo il blocco 3 | `archivio/DA-FARE-lunga-15dic.md` | Opus |
| 120 | **Sensibilità delle costanti «ipotesi nostra»:** quali contano poco (si semplificano) e quali molto (si cerca una fonte) | — | Opus |
| 119 | **Errori dei giocatori salvati:** parte A fatta (1.4.8); la B (rifare il caso identico) solo se un file d'errore vero non basta a trovare la causa | `PROPOSTA-VOCE-119.md` | Opus |

## Alla fine — Abbellimenti e chiusura di Deriva

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 194 | **Il velista si muove come a bordo:** pezzi 1-3 pubblicati (1.4.43, 1.4.45). Restano i particolari (Ale: «quando sarà completa in tutti i movimenti la miglioreremo nei particolari»), prolunga del timone compresa (oss. 170); e la domanda di fisica: col vento leggero il velista sta dentro e lascia sbandare? (oggi a 6 nodi è sporto a metà) | `PROPOSTA-VOCE-194.md` | Opus |
| 200 | **Deriva, sbandamento che in virata non cambia lato e velocità persa in virata:** nel Fiocco sono fatti (1.4.54, 1.4.62); per la Deriva nel gioco nuovo, dove tutto è da tarare (Ale, 19 dic) | `PROPOSTA-VOCE-200.md` | Opus |
| 128 | **Proclamazione** (pezzo 3; bacheca e momento decisivo fatti nella 1.3.92): proposta scritta, aspetta il via | `PROPOSTA-VOCE-128.md` | Sonnet |
| 142 | **Schermate di festa**, suoni da migliorare, menu | `menu-bozze/` | Sonnet |
| 69 | **Più espressioni del Coach** (immagini di Ale) | `PROPOSTA-COACH-ESPRESSIONI.md` | Sonnet |
| 58 | **Un volto per tutti i partecipanti** (immagini di Ale) | `PROPOSTA-SCHEDA-RIVALI.md` | — |
| 39 | **Chiusura di Deriva:** mancano rivali migliori, punti da sistemare, uscita verso il Fiocco | `CARRIERA.md` §10 | — |
| 130 | **Manuale del giocatore:** bozza ferma al 4 ottobre, da riprendere a gioco quasi finito | `MANUALE-bozza.md` | Sonnet |
| 190 | **Con gli amici, in tre** (ultimo lavoro, Ale 14 dic): stesso codice, moviola a tre, coppa che passa di mano | `CARRIERA.md` §8 | Opus |

## Ferme, non si propongono finché non arriva qualcosa

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 220, 143 | **FERMO: non proporlo, lo riapre Ale (31 dic).** Gioco in 3D, regate d'altura con un cabinato: prima parte fatta (mare, cielo, tasto Misura); mancano L7 e l'avvio lento sul PC di Massimo (43,2 s) | `sperimentale/altura-3d/PROPOSTA.md` §11 | Opus |
| 125 | **Danni negli urti:** manca una fonte per la soglia di danno su uno scafo di deriva. Se entra in Deriva deve valere in tutti i livelli dopo (Ale, 4 dic) | `archivio/DA-FARE-lunga-15dic.md`, F15 44.1(b) | — |
| 43 | **Pilota «da giocatore»:** partenza sua senza contatti, quando serve al Coach | `PROPOSTA-PILOTA-GIOCATORE.md` §8-9 | — |
| 31 | **Fonti F86-F102:** cono d'ombra in poppa forse troppo lungo; idee per bolina, lezioni, circuiti | `FONTI-PUBBLICHE.md` | — |
| 136 | **Più lezioni sui salti di vento:** resta un'idea; se partisse, una cosa a parte dal gioco | `IDEA-LEZIONI-SALTI.md` | — |
