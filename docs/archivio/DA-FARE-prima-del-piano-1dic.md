# Cose da fare

**L'ordine lo decide Ale.** **Una voce, una riga:** il dettaglio sta nella proposta o nell'osservazione indicata. Le voci fatte si tolgono (restano nel `CHANGELOG.md` e in `archivio/`). Testo lungo di prima del riordino: `archivio/DA-FARE-lunga-28nov.md`.

**Regola di Ale (22 nov): prima ciò su cui si tarano le altre voci.** Ordine: avversari 2 → 74 → 49 → Coach 69 → medaglie e tempi (7).
**Regola di Ale (17 nov):** i «via» grossi tutti insieme quando tornano i crediti. Le voci sugli avversari si misurano sulle regate del torneo; la Scuola basta che non peggiori.
**Mod.:** Opus per motore, guida dei rivali, fisica e cause; Sonnet per testi, collaudi, proposte, correzioni piccole.

## 1. Con il via, rimandate ai crediti

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 92 | **Collaudi rossi rimasti:** `avversari1b` scenario 5 in Firefox (7 su 10): causa trovata e correzione provata (9 su 10) ma rivali non arrivati +7 e +4 su 900 regate: **ferma fino al banco** (Ale, 28 nov); il banco (tappa 2) la ritrova: circa 1 barca su 6 che cede alla boa non gira entro 60 s; `suoni_si_sentono` H5 a volte, `regola21` K3 (Firefox, a volte) | `PROPOSTA-VOCE-92-BOA.md` | Opus |
| 101 | **Oss. 156, marcatura:** decisa nel brainstorming (28 nov): marcano i 2-3 rivali veri della storia e il Coach lo dice quando comincia; si fa con la storia (voce 103, tappa 5) | `CARRIERA.md` §7, `PROPOSTA-MARCATURA.md` | Opus |
| 49 | **Regola 18:** versione A fatta (1.3.49); la B (rivali che danno spazio) «non ora»; il banco (tappa 2): più di 1 barca su 4 con diritto allo spazio cede lo stesso, si decide con Z7 sulle regate di Ale e Lucio | `PROPOSTA-REGOLA-18.md`, `-18-B.md` | Opus |

## 2. Proposte scritte: aspettano il via o una decisione

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 102 | **Banco delle precedenze:** tappe 1, 2 e 3 fatte (29-30 nov; 6800 scene). Tappa 3: partenza misurata (coppie incollate 6-7%, regole 15 e 13 le più usate prima del via, 1 barca su 7 non partita entro 15 s); sorpassi e virate convergenti con pochi contatti veri (giuria misurata poco). **Obiettivo (Ale, 29 nov): banco completo per i livelli dopo** | `PROPOSTA-BANCO-PRECEDENZE.md` (esiti) | Opus |
| 105 | **Chi ha la precedenza scansa all'ultimo:** la giuria è fatta (1.3.84, 43.1(a): chi non cede prende la colpa, 254 su 254). Resta la **guida** (A): chi ha la precedenza scansa anche quando l'altra sta già cedendo e, nelle scene strette, dalla parte sbagliata (conferma 15 → 9, soglia non passata); da riproporre. Difetti noti accettati: K3 37 → 38, c4 2 su 184, `collaudo_giri` K1 4 su 30; nel giro della 1.3.84 da guardare `coach_regata` P2 (1 commento su 64 col posto sbagliato) e `triangolo` T2b in Firefox (15 su 17) | `PROPOSTA-VOCE-105.md`, `sperimentale/voce-105/LEGGIMI.md` | Opus |
| 109 | **Misure del gioco com'è salvate per versione** (metodo dei professionisti, 29 nov): il giro «Misura» oggi rimisura ogni volta il gioco accanto alla patch; si misura una volta per versione e si confronta solo la variante. Costo basso. **Fatta in parte (29 nov):** riferimento nel giro «Misura» e `tests/salva_riferimento.sh`, misure della 1.3.85 in `tests/misure-salvate/`; manca il controllo (dalla risposta di Project Origin) che il gioco com'è rimisurato su un'altra macchina di GitHub dia gli stessi numeri del file salvato | — | Sonnet |
| 112 | **Pulizia degli interruttori delle misure** (V104, V105A/B, V106, R18…): via quelli con la decisione presa; mezza giornata ogni tanto | — | Sonnet |
| 114 A | **I rivali prima del via, guida a parte** (Ale, 1° dic: «due momenti staccati: partenza e regata»; oss. 158): prima dello sparo il rivale aspetta in una zona, va piano, tiene la posizione, sceglie il punto della linea e accelera negli ultimi secondi; dopo lo sparo la guida di oggi. Primo pezzo della 114, il più visibile (5 contatti e 10 zig-zag in 3 minuti nella regata di Ale). Fonti trovate: F165 (partenza di flotta su derive), F169 (dispensa italiana: settori della linea, arco più indietro al centro, avvicinamenti, buco sottovento doppio), F168, F166, F167; F171 senza numeri utili. **Proposta scritta** (1° dic): tre stati prima del via (attesa in una corsia, avvicinamento, partenza di oggi), chi deve cedere rallenta invece di girare; famiglia nuova F6L del banco (da −150 s). Aspetta il via | `PROPOSTA-VOCE-114A.md` | Opus |
| 114 | **Guida dei rivali come macchina a stati, con isteresi** (per il livello dopo): stati «in rotta», «cedo a X», «giro la boa», «aspetto il via», cambi solo per eventi precisi; toglie alla radice difetti come 104, 105 A, 108. Lavoro grosso, da fare col banco completo (102) come controllo. **Dentro c'è la 104 (zig-zag):** 7 toppe provate il 29 nov, nessuna passa (zig-zag F2 da 125 a 135-260); utile da riprovare: cedere qualche secondo in più dimezza i contatti alla boa (F5 64 → 29-35); base: `sperimentale/voce-104/LEGGIMI.md`, `archivio/PROPOSTA-VOCE-104.md` | — | Opus |
| 118 | **Controllore del codice** (ESLint o controllo dei tipi di TypeScript sui `.js`): trova proprietà inesistenti e variabili sbagliate, come l'errore «property "t"» della voce 22. Prima solo una prova per contare cosa trova. Costo basso-medio | voce 22 | Sonnet |
| 119 | **Errori dei giocatori salvati in automatico:** quando il gioco va in errore, il file della regata tiene seme e stato, così il caso si rifà identico. Chiude la voce 22 e aiuta oss. 150 e voce 17. Costo medio | voce 22 | Opus |
| 120 | **Analisi di sensibilità delle costanti «ipotesi nostra»:** ognuna variata nel giro «Misura»; quelle che contano poco si semplificano, per quelle che contano molto si cerca una fonte (principio 4). Costo medio, tante varianti insieme | — | Opus |
| 121 | **Ricerca automatica dei casi peggiori nel banco:** le scene si spostano verso più contatti o più zig-zag invece di restare a caso; trova i difetti rari in minuti. Costo medio | voce 102 | Opus |
| 103 | **Carriera per tutti i livelli** (forma e ordine decisi il 28 nov): **tappa (a) fatta (1.3.83)**; prossimo il banco (102) e il resto nell'ordine di `CARRIERA.md` §11; ogni tappa con le due fermate | `PROPOSTA-CARRIERA-TAPPA-A.md`, `CARRIERA.md` §10-11 | Opus |
| 2 | **Avversari:** bolina, vento sporco e caso 81 chiusi; oss. 147 e 150 lasciate così. Si riapre se nelle regate di Ale e Lucio gli esperti sono troppo facili | `PROPOSTA-AVVERSARI-BOLINA.md` §17-18, `-DERIVA.md` §13 | Opus |
| 74 | **Storico dei rivali:** fatti passo 1, frase del Coach, marcatura; resta (consigliata) la riga a fine torneo | `PROPOSTA-STORICO-RIVALI.md`, `PROPOSTA-MARCATURA.md` | Opus |
| 82 | **Rivali che crescono:** ricambio e nomi da due liste decisi (28 nov); la proposta va riscritta su `CARRIERA.md`; restano la scala sopra 50 e le liste dei nomi | `PROPOSTA-RIVALI-CHE-CRESCONO.md`, `CARRIERA.md` §6 | Opus |
| 69 | **Più espressioni del Coach:** quali e quando si decide con Ale, le immagini le fa Ale | `PROPOSTA-COACH-ESPRESSIONI.md` | Sonnet |
| 88 | **Onde nel motore: ferma** (il banco non passa); serve una misura vera di una deriva in onda | `PROPOSTA-ONDE.md`, `sperimentale/onde-88/BANCO-ONDE.md` | Opus |
| 137 | **Vento diverso sul campo** (Ale, 30 nov: «venti e raffiche si possono migliorare?»): tappa 1 cali (buchi di vento), tappa 2 salto che arriva da sopravento e si vede, tappa 3 lato con più pressione; solo regate lunghe, interruttori spenti = gioco identico. Fonti tutte lette (1° dic, §9). Aspetta il via (consiglio: prima la tappa 1) | `PROPOSTA-VENTO-SUL-CAMPO.md` | Opus |
| 138 | **La 43.1(a) anche per la regola 13** (oss. 158, Ale 1° dic: «metti in lista»): chi vira perché l'altra, in torto per la 10 o la 11, gli veniva addosso oggi prende la colpa per la 13; nel gioco la 43.1(a) vale solo sulla 16 (1.3.84). **Proposta scritta** (1° dic): esonero se, quando chi vira comincia a girare, l'altra non si teneva lontana (scafi previsti sotto 1 m, nessuna costante nuova); nel caso di Ale gli scafi sarebbero passati a 0,3-0,4 m. Aspetta il via | `PROPOSTA-VOCE-138.md` | Opus |
| 139 | **Banco di prova della giuria coi casi ufficiali** (Ale, 1° dic: «sfruttarlo il più possibile»): circa 40 casi del Case Book di World Sailing (F177) diventano scene; la giuria del gioco deve dare la colpa come la decisione ufficiale. Prima i casi su 10-16 e 43 (una ventina), poi la 18. Trovate già tre lacune (casi 30-51, 88, 123) | `CASE-BOOK-MAPPA.md` | Opus |
| 140 | **Giuria che riesamina** (domanda di Ale, 1° dic: «una giuria più intelligente, che verifichi con più calma prendendo dalla registrazione»): al contatto un giudizio provvisorio, poi la giuria rilegge gli ultimi secondi e decide con le regole complete (chi doveva tenersi lontano e da quando, chi ha cambiato rotta, chi era costretto). Da progettare insieme al 139, che le fa da prova | — | Opus |
| 141 | **Il Coach ha un carattere e lo porta lo sponsor** (Ale, 1° dic: «più legato allo sponsor, alla storia»): cinque caratteri dai profili degli sponsor già decisi (Maestro del circolo, Esigente, Ambizioso, Metodico, Entusiasta; l'Esigente è il Coach di oggi); subito una tabella sponsor → Coach, poi dai profili (103 b); presentazione, commento sugli obiettivi, saluto. Idee per dopo: espressioni nuove (69), volti diversi, Coach che si fida di te | `PROPOSTA-COACH-PERSONALITA.md` | Sonnet |

## 3. Da guardare

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 22 | **«Errore interno … property "t"» in Firefox** (Lucio): causa ignota, serve che ricompaia | `CHANGELOG.md` 1.2.28 | — |

## 4. In sospeso o idee

| # | Cosa | Dove |
| --- | --- | --- |
| 135 | **«meriti N» sul pulsante del Torneo:** solo mostrato, non conta per niente; si toglie con la carriera nuova (Ale, 30 nov: «non fare nulla» ora) | `CARRIERA.md` §5 | Sonnet |
| 56 | **Curva dei progressi:** ora è il contatore del curriculum (voce 103); «rifai questo tratto» è la manovra da riprovare | `CARRIERA.md` §5 |
| 59 | **Coach: domanda e manovra a fine regata:** in Deriva, dentro la voce 103 (dopo il banco) | `CARRIERA.md` §5, `PROPOSTA-COACH-REGISTRATORE.md` fasi 3-4 |
| 58 | **Un volto per tutti i partecipanti** (immagini di Ale) | `PROPOSTA-SCHEDA-RIVALI.md` |
| 35b | **Storia e conseguenze fra rivali** | `PROPOSTA-RIVALI-E-SPONSOR.md` |
| 39 | **Chiusura di Deriva:** tappe 1-4 fatte; mancano rivali migliori, punti da sistemare, uscita | `PIANO-CHIUSURA-DERIVA.md` |
| 12 | **Livello Deriva come livello a sé:** da ripensare coi circuiti | `PROPOSTA-LIVELLO-DERIVA.md` §10 |
| 43 | **Pilota «da giocatore»:** una partenza sua senza contatti, quando serve al Coach | `PROPOSTA-PILOTA-GIOCATORE.md` §8-9 |
| 31 | **Fonti F86-F102:** cono d'ombra in poppa forse troppo lungo; idee per bolina, lezioni, circuiti | `FONTI-PUBBLICHE.md` |
| 17 | **Pilota incastrato prima del via:** non riprodotto il 27 nov | oss. 79 |
| 7 | **Oro della prova 5:** aspetta i tempi a mano di Ale | `CHANGELOG.md` 1.2.11-12 |
| 87 | **Lezione «andare a S» in poppa:** ferma con la 88 | voce 88 |
| 97 | **Spillo e boe attraversabili dai rivali:** due prove non adottate | `sperimentale/giuria/LEGGIMI.md` |
| 95 | **Rivali e strapoggio:** prima misurare se conviene | `PROPOSTA-STRAPOGGIO-86.md` |
| 1b | **Avversari: virate in più vicino alla boa** (circa 1,7 per passaggio) | `PROPOSTA-LAYLINE.md` §5 |
| 125 | **Danni negli urti** (idea di Ale, 29 nov sera): oggi un urto non fa danni e gli scafi vengono solo spostati. Un danno andrebbe misurato sulla velocità con cui le barche si avvicinano al momento del tocco (e sulle masse), non sulla sovrapposizione, che è un effetto di calcolo (voce 123). **1° dic:** misura possibile con l'energia dell'urto, metà della massa ridotta per la velocità d'avvicinamento al quadrato (160 kg per barca col timoniere: 40 J a 1 m/s, 160 J a 2 m/s, 360 J a 3 m/s); il contatto di Ale delle 8:53 era di striscio, pochi joule. Manca una fonte per la soglia del danno su uno scafo di deriva (gli studi sui laminati provano 58-231 J su pannelli, non sugli scafi): va cercata. Con il danno il regolamento cambia: chi ha la precedenza non è più esonerata dalla 14 (43.1(c)), chi causa un danno grave si ritira (44.1(b)); casi 19, 26, 123 (F177). **Ale (1° dic):** la soglia servirà per ogni barca dei livelli dopo: cercare un metodo che valga per tutte (energia per tipo e costruzione di scafo, norme per la struttura delle piccole barche, prove d'urto), non un numero solo per la deriva. Aggancio nelle regole: 44.1(b), con danno serio la penalità è il ritiro (F15; «serio» interpretato da un caso di World Sailing, da leggere). Prima: misurare le velocità d'urto nel banco e nelle regate; servono fonti sui danni delle derive | F15 44.1(b), voce 123 |
| 128 | **Trofei e proclamazione** — **bacheca e momento decisivo fatti (1.3.92); resta la proclamazione (pezzo 3)**, (Ale, 30 nov, da proporre a fine lavori): non solo la classifica. Idee: giro d'onore a finale chiusa (le barche in cerchio attorno al vincitore, tromba, si salta con un tasto); podio sul pontile con «Salva la foto»; bacheca dei trofei nel menu (tappe, circuiti, finale, trofei di gioco come «senza penalità»), con l'albo d'oro; con l'amico la scena la vedono tutti e due. Nomi inventati, mai titoli ufficiali (principio 5); suoni con licenza libera. Altre idee (30 nov): moviola automatica del momento decisivo (dove il posto è cambiato di più); trofeo con la rotta della regata incisa, da salvare; coppa challenge che passa di mano coi nomi incisi (con l'amico, la vostra coppa); premi dai fatti (partenza perfetta, fair play, rimonta, salto preso meglio); rivali e Coach che reagiscono; tradizioni vere solo con fonte. Più forti: moviola del momento decisivo e coppa che passa di mano. Con l'amico (Ale): la festa parte in tutte e due le pagine quando la finale si chiude, per chi aspetta al caricamento dell'ultimo file. **Proposta scritta (30 nov), aspetta il via** | `PROPOSTA-VOCE-128.md` |
| 129 | **Livelli dopo il Fiocco: Gennaker e Tattica** (Ale, 30 nov): stessa struttura di Deriva (circuiti, sponsor, finale, Coach) più lezioni mirate per imparare a portare quella barca. Il Gennaker vuole prima un prototipo della fisica, come il Fiocco; per Tattica (equipaggio da tre) la barca è da scegliere | `DECISIONI.md` (9 e 30 nov), `DUBBI-E-RICERCHE.md` §6 |
| 130 | **Manuale del giocatore:** bozza ferma al 4 ottobre (cosa il gioco insegna, simula e semplifica); da riprendere a gioco quasi finito | `MANUALE-bozza.md` |
| 131 | **Testi da rifare per le 4 regate con lo scarto:** lezione 21 e finestra del torneo parlano ancora di 3 regate | `CARRIERA.md` §10 punto 4 |
| 132 | **I rivali guardano l'ingaggio, non solo la distanza, prima di virare** (idea di Ale del 25 nov, prima solo in `STATO.md`) | `STATO.md` |
| 133 | **Ordine nei documenti:** proposte di voci chiuse ancora in `docs/` (110, 111, 115, 116, 117, 99, 92-BOA, 122-108) da portare in `archivio/`; `PIANO-CHIUSURA-DERIVA.md` superato | `archivio/INDICE-PROPOSTE.md` |
| 134 | **Rivali che virano o cambiano mure addosso a un altro nella zona d'attesa prima del via** (banco, tappa 3): 67 contatti per la 13 e 91 per la 15 su 262 prima del via in 800 scene; e 1 barca su 7 non partita entro 15 s. Da guardare sui file delle scene | `PROPOSTA-BANCO-PRECEDENZE.md`, tappa 3 |
| 136 | **Più lezioni sui salti di vento** (Ale, 30 nov: «si sente il bisogno di cambiare mure? come valuto?»): prima una misura col pilota (virare sugli scarsi conviene? quanto?), poi scenari brevi con spiegazioni. **Resta un'idea.** Se partisse, sarebbe un **fork**: una cosa a parte, staccata dal gioco, che dal gioco prende solo quello che serve | `IDEA-LEZIONI-SALTI.md` | — |

## 5. Le fai tu, Ale

| # | Cosa |
| --- | --- |
| 14 | **Copia fuori da GitHub:** `bash tests/copia_su_disco.sh` ogni tanto |
| — | Domanda a Lucio sul finale (oss. 135); pagine di `racingrulesofsailing.org` in `fonti-pdf/` |


## Chiusa il 12 dicembre 2026

| 171 | **Fatta (1.4.26): salti più lenti nelle regate lunghe (`PROPOSTA-VENTO-VERO.md`).** **Fatta (1.4.27): giornate di vento diverse (`PROPOSTA-GIORNATE-DI-VENTO.md`).** **Prova con venti di un servizio meteo** (Ale, 9 dic: «una prova con eventi generati da uno dei due servizi, per vedere se creano scenari più realistici»): servizi citati, AROME (Météo-France, modello a circa 1,3 km, dati che credo aperti con licenza libera: da verificare) e PredictWind (commerciale, dati credo non ridistribuibili: da verificare). **Prima:** controllare licenza e condizioni d'uso di tutti e due (principio 5) e se si può avere un valore misurato o previsto per un luogo e un'ora; poi, in `sperimentale/` e senza toccare il gioco, confrontare con le serie di vento del gioco (salti, raffiche, cali) su criteri scritti prima. **Limite già noto:** la scala dei modelli (griglia di più di un chilometro, passo di 15-60 minuti) non vede raffiche e cali di decine di secondi, che sono ciò che conta in una regata di 10 minuti; si potrebbe usare per l'andamento lento della giornata (salto di 20° in due ore) e tenere raffiche e cali al nostro modello. Con le due fermate; non entra nel gioco senza un via | `PROPOSTA-VENTO-SUL-CAMPO.md` (fonti già lette) | Opus |

**Chiusa (Ale, 12 dic):** licenze controllate (§25 di `PROPOSTA-VENTO-SUL-CAMPO.md`, F186-F187): AROME è aperto ma ha un valore ogni ora, PredictWind non si legge; la prova non vale il lavoro.

| 179 | **Una regata su quattro del torneo a 6-8 nodi** (Ale, 12 dic), poi si riprova la 178 su quelle regate (rivali non arrivati da guardare prima, §23 di `PROPOSTA-VENTO-SUL-CAMPO.md`). **Fatta la prima parte (1.4.29, 12 dic): una regata leggera per torneo.** **178 riprovata (12 dic, §27): il W3 era misurato male (contava i rivali dietro al pilota); col conto giusto i non arrivati sono 0 → 0 e la 178 passa tutto. Decide Ale se entra** | `PROPOSTA-VOCE-179.md`, `PROPOSTA-VENTO-SUL-CAMPO.md` §27 | Opus |

**Chiusa (12 dic):** prima parte 1.4.29 (regata leggera), seconda parte 1.4.30 (la 178, lato più ventoso nelle regate leggere, entrata dopo la correzione del metro, §27-§28 di `PROPOSTA-VENTO-SUL-CAMPO.md`).

| 137 | **Vento diverso sul campo** (Ale, 30 nov: «venti e raffiche si possono migliorare?»): tappa 1 cali (buchi di vento), tappa 2 salto che arriva da sopravento e si vede, tappa 3 lato con più pressione; solo regate lunghe, interruttori spenti = gioco identico. Fonti tutte lette (1° dic, §9). **Tappa 1:** cali nell'allenamento dalla 1.4.2 (§14). **137 A misurata il 6 dic (§17): nessuna regola per evitare i cali fa arrivare prima i rivali (da +1,3 a +4,0 s), non entra; ricerca sulla profondità (§16): i cali di oggi stanno dove dice la misura in mare aperto. **Cali anche nel torneo dalla 1.4.7** (Ale, 6 dic; regate lunghe più lunghe, accettato).** **Tappa 2 (salto che arriva) provata l'8 dic sera (§19): non entra** (C6: chi legge le barche davanti batte chi vira sugli scarsi 38 e 31 volte su 100 contro 55; C4, C5, C8, R1, N0 passano). **Tappa 3 provata l'11-12 dic** (§21-23): a 10-12 nodi non entra; **a 8,5 nodi o meno entrata nella 1.4.30** (voce 178, §27-§28). **12 dic, Ale:** la prova dell'8 dic virava appena vedeva lo scarso davanti, prima che arrivasse: rifatta con un pilota che aspetta il salto (§24): **non entra** (§26: 30-35 su 300 contro 55; anche l'oracolo che aspetta perde contro chi vira sul proprio scarso). **Tappa 2 chiusa; della 137 sono nel gioco i cali e il lato nelle regate leggere**: da togliere dalla lista se Ale è d'accordo | `PROPOSTA-VENTO-SUL-CAMPO.md` §26 | Opus |

**Chiusa (Ale, 12 dic):** nel gioco la tappa 1 (cali) e la tappa 3 nelle regate leggere (1.4.30); la tappa 2 non è entrata. Il lato che si vede è la voce 182.

| 182 | **Il lato più ventoso si vede** (Ale, 12 dic: «entra»): tinta dell'acqua con la scala delle chiazze; **misurata il 12 dic, V1 non passa** (vista lontana: lato forte più scuro in 80% e 67% delle schermate, +13 e +20 punti sul senza tinta, soglie 80% e +25). **Aspetta Ale:** tinta più forte della proporzione, dichiarata, oppure niente | `PROPOSTA-VENTO-SUL-CAMPO.md` §29 | Opus |

**Chiusa (Ale, 12 dic):** non entra. La tinta proporzionata non si riconosce; una più forte del vero «sarebbe la soluzione per chi gioca»: il lato forte si deve indovinare (raffiche, barche davanti), non leggere dal colore.
