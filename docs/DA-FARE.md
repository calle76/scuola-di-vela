# Cose da fare, in ordine

**Il piano (Ale, 1° dic 2026):** si lavora **dalla prima riga della prima fase aperta**, fino in fondo; ogni voce chiusa si toglie (resta nel `CHANGELOG.md` e in `archivio/`). Criterio: **prima ciò su cui si tarano le altre** (regola di Ale del 22 nov): giuria → partenza → vento → onde → rivali → carriera; gli abbellimenti alla fine. Ogni voce ha le sue due fermate; una voce, una riga. Lista di prima del piano: `archivio/DA-FARE-prima-del-piano-1dic.md`.
**Regola di Ale (17 nov):** i «via» grossi tutti insieme quando tornano i crediti; con pochi crediti solo testi, collaudi, proposte. Le voci sui rivali si misurano sulle regate del torneo; la Scuola basta che non peggiori.
**Mod.:** Opus per motore, guida dei rivali, fisica e cause; Sonnet per testi, collaudi, proposte, correzioni piccole.

## Fase 0 — Pulizia (fatta il 4 dic: 133, 131 e 109 chiuse, 112 rimandata alla 114)

Lista e documenti in ordine prima di cominciare.

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 112 | **Pulizia degli interruttori delle misure:** fatta la scelta del 4 dic: V106, V122, V108 (decisi, accesi) restano perché servono al banco (`banco_tocchi.py --v106`) e a quattro mutanti (i1, m04, m05, m03); V105A/B servono alla 105 aperta. Si toglie insieme alla 114, quando quelle righe si riscrivono comunque | — | Sonnet |

## Fase 1 — Giuria giusta (chiusa il 4 dic: 139, 138, 140 fatte; 144 lasciata così; 100 richiusa dopo il passo A, `archivio/PROPOSTA-VOCE-100.md`)

È il metro con cui si misura tutto il resto: prima il banco coi casi ufficiali, poi le correzioni. **139 fatta il 4 dic; 138 fatta il 4 dic (1.3.96: 43.1(a) per chi vira o cambia rotta costretta; il caso di Ale resta sul margine)** (`PROPOSTA-VOCE-139.md` «Esito»; `tests/collaudo_casi.py`): 31 scene da 24 casi, 21 concordano, 5 no, 3 no perché il gioco giudica solo i contatti, 2 instabili.

**170 (9 dic), in corso:** passo 1 e gruppi a-b fatti il 9 dic (`PROPOSTA-VOCE-170.md` «Esito»): giro `controprove.yml`, 17 collaudi con mutante e neutra; trovati 8 collaudi che uscivano sempre con 0 (corretti; `sei_barche` falliva di nascosto dal 14 nov) e `controllo_uscite.py` fra i controlli; `regola17` rinforzato (confronto con la correzione spenta). **Voce 170 chiusa il 9 dic** (gruppi c e d fatti, `esercizi_regata` rinforzato). **Da fare dopo la 170 (giro completo 48331805993, 9 dic):** (1) `collaudo_sei_barche.py` è l'unico rosso, in tutti e due i browser: l'elenco dei suoi N2 nei noti (righe «==» scritte il 9 dic dal giro 48177545748) non coincide più (Chromium: 6 regate con contatto nei primi 25 s contro 9; Firefox: 10 contro 7, con regate diverse): l'elenco esatto non è stabile fra un giro e l'altro; **fatto il 9 dic** (`PROPOSTA-SEI-BARCHE-N2.md`, «Esito»): pagina nuova per torneo e seme e corsa nello stesso evaluate; elenco N2 uguale in due giri su PC e in due giri GitHub, Chromium e Firefox (7 regate su 200); noti riscritti. (2) **fatto l'11 dic: 27 su 31** (`PROPOSTA-VOCE-170-RESTO.md`, fine). Resta il dubbio per Opus sul K1 della marcatura e i noti di `virate2`, che accettano qualunque numero.

**173 fatta (1.4.21).** La Blu che «cede» mentre orza: misurata l'11 dic, la memoria `b.cm` non è la causa degli scontri, lasciata così (`OSSERVAZIONI-GIOCANDO.md`, fine).

**174 fatta (1.4.23):** il Coach dice «potrebbe marcarti»; «viene a cercarti» ritirata da Ale.

**169 (8 dic), via di Ale, chiusa salvo E (con la 168):** A, B, C (1.4.17), D e le cose piccole fatte; nessun collaudo più «ambiguo» nel giro (`PROPOSTA-VOCE-169.md`, Esito e Seguito). Opus.

**168 chiusa (11 dic), non entra:** tolta la 18, nel caso vero resta la colpa per la 15; 1 verdetto su 450 regate (`PROPOSTA-VOCE-168.md`, Esito).

**163 chiusa il 6 dic (1.4.4):** la 13 citata senza virata era un confronto sbagliato che decideva anche colpe e guida (`CHANGELOG.md` 1.4.4).

## Fase 2 — Partenza ordinata

La confusione prima del via si vede a ogni regata; i cali di vento non la toccano.

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 114 A | **Rivali che si bloccano a vicenda: fatta (1.4.25).** **11 dic: posti verso la barca giuria provati, non entrano** (contatti prima del via +46%, `PROPOSTA-PARTENZA-VELISTA.md`, Esito). **I rivali prima del via, guida a parte** (Ale, 1° dic: «due momenti staccati: partenza e regata»; oss. 158): prima dello sparo il rivale aspetta in una zona, va piano, tiene la posizione, sceglie il punto della linea e accelera negli ultimi secondi; dopo lo sparo la guida di oggi. Primo pezzo della 114, il più visibile (5 contatti e 10 zig-zag in 3 minuti nella regata di Ale). Fonti trovate: F165 (partenza di flotta su derive), F169 (dispensa italiana: settori della linea, arco più indietro al centro, avvicinamenti, buco sottovento doppio), F168, F166, F167; F171 senza numeri utili. **Proposta scritta** (1° dic, **riscritta il 4 dic**: costanti a due estremi, contatori degli errori, partenze anticipate «contate, non cambiate» come consiglio, giuria nuova): tre stati prima del via (attesa in una corsia, avvicinamento, partenza di oggi), chi deve cedere rallenta invece di girare; famiglia nuova F6L del banco (da −150 s). **Da aggiungere (2 dic, rivali che imparano):** ogni costante nuova con due estremi, principiante ed esperto; da qui si registrano i contatori degli errori, senza effetto in acqua; aperto se includere le partenze anticipate (7 su 12 nelle regate del torneo del 1° e 2 dic; nella regata di Ale del 2 dic anche 9 contatti fra le barche prima del via e Blu che cede per 102 s su 180). **Via di Ale (4 dic). Passo 1 fatto** (banco F6L, misura della 1.4.0: 1540 contatti e 5134 zig-zag su 1200 regate prima del via); **passo 2 fatto** (1.4.1, contatori degli errori; C1 non passato di poco sugli zig-zag); **passo 3: due versioni provate e non entrate** (4 e 5 dic: corsia a mure alterne, poi attesa a dritta; la seconda passa P2 e P7 ma non P1 esperti, P1b, P4); **terza strada provata il 5 dic, non entrata** (i posti secondo dove si nasce non servono; esperti −15%, P4 −3,7 punti); anche la quarta prova («chi cede in zona frena sempre», 5 dic) non entrata: esperti −18%, P4 −3,4 punti. **Ale (5 dic): si riprende dentro la 114** (guida a stati), dalla patch `v114e`. Fase 2 chiusa così. Partenze anticipate: contate, non cambiate (consiglio di Claude, applicato) | `PROPOSTA-VOCE-114A.md`, `PROPOSTA-RIVALI-CHE-IMPARANO.md` | Opus |

## Fase 3 — Vento sul campo

L'ambiente in cui corrono i rivali: va fatto prima di tararli.

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 137 | **Vento diverso sul campo** (Ale, 30 nov: «venti e raffiche si possono migliorare?»): tappa 1 cali (buchi di vento), tappa 2 salto che arriva da sopravento e si vede, tappa 3 lato con più pressione; solo regate lunghe, interruttori spenti = gioco identico. Fonti tutte lette (1° dic, §9). **Tappa 1:** cali nell'allenamento dalla 1.4.2 (§14). **137 A misurata il 6 dic (§17): nessuna regola per evitare i cali fa arrivare prima i rivali (da +1,3 a +4,0 s), non entra; ricerca sulla profondità (§16): i cali di oggi stanno dove dice la misura in mare aperto. **Cali anche nel torneo dalla 1.4.7** (Ale, 6 dic; regate lunghe più lunghe, accettato).** **Tappa 2 (salto che arriva) provata l'8 dic sera (§19): non entra** (C6: chi legge le barche davanti batte chi vira sugli scarsi 38 e 31 volte su 100 contro 55; C4, C5, C8, R1, N0 passano). **Decide Ale:** un pilota che aspetta invece di anticipare (criterio nuovo) o la tappa 3 | `PROPOSTA-VENTO-SUL-CAMPO.md` | Opus |
| 171 | **Fatta (1.4.26): salti più lenti nelle regate lunghe (`PROPOSTA-VENTO-VERO.md`).** **Fatta (1.4.27): giornate di vento diverse (`PROPOSTA-GIORNATE-DI-VENTO.md`).** **Prova con venti di un servizio meteo** (Ale, 9 dic: «una prova con eventi generati da uno dei due servizi, per vedere se creano scenari più realistici»): servizi citati, AROME (Météo-France, modello a circa 1,3 km, dati che credo aperti con licenza libera: da verificare) e PredictWind (commerciale, dati credo non ridistribuibili: da verificare). **Prima:** controllare licenza e condizioni d'uso di tutti e due (principio 5) e se si può avere un valore misurato o previsto per un luogo e un'ora; poi, in `sperimentale/` e senza toccare il gioco, confrontare con le serie di vento del gioco (salti, raffiche, cali) su criteri scritti prima. **Limite già noto:** la scala dei modelli (griglia di più di un chilometro, passo di 15-60 minuti) non vede raffiche e cali di decine di secondi, che sono ciò che conta in una regata di 10 minuti; si potrebbe usare per l'andamento lento della giornata (salto di 20° in due ore) e tenere raffiche e cali al nostro modello. Con le due fermate; non entra nel gioco senza un via | `PROPOSTA-VENTO-SUL-CAMPO.md` (fonti già lette) | Opus |
| 175 | **Far sentire la raffica in poppa** (Ale, 11 dic). **Provata il 12 dic, non entra** (`PROPOSTA-VOCE-175.md`, esito): fruscio del vento nella raffica passa largo (S1 1,9-2,8 contro 1,6), schiuma nella scia no per poco (V1 0,387 contro 0,4 a 10 nodi sui semi 25-72). **Aspetta Ale:** ritarare la schiuma, oppure solo il fruscio | `PROPOSTA-VOCE-175.md` | Opus |
| 176 | **Cancello di poppa e boa di disimpegno nel bastone** (Ale, 11 dic). **Fonti e proposta fatte il 12 dic** (F186, F187, `PROPOSTA-VOCE-176.md`): tappa A disimpegno a 50 m (piccola), tappa B cancello di 40 m con due giri più corti (grande). **Via alla A (Ale, 12 dic)**; per la B aspetta Ale | `PROPOSTA-VOCE-176.md` | Opus |
| 179 | **Una regata su quattro del torneo a 6-8 nodi** (Ale, 12 dic), poi si riprova la 178 su quelle regate (rivali non arrivati da guardare prima, §23 di `PROPOSTA-VENTO-SUL-CAMPO.md`) | `DECISIONI.md` 12 dic | Opus |
| 180 | **Revisione all'indietro** (Ale, 12 dic): il revisore a contesto pulito (`REVISORE.md`) su una decina di esiti che hanno fatto entrare qualcosa nel gioco, prima barca, giuria e rivali; quello che trova si corregge col metodo solito; **se trova difetti, si estende ad altre vecchie decisioni** (Ale, 12 dic), a gruppi, nello stesso ordine; pezzi di codice delicati solo dove serve | `PROPOSTA-VOCE-177.md` | Sonnet (revisore), Opus (correzioni) |
| 181 | **Suoni stereo e suoni nuovi** (Ale, 12 dic; «se ci sono altri suoni vedi tu»). Oggi lo stereo c'è solo nel gabbiano, fermo. Nell'ordine: (a) il vento più forte dalla cassa del lato da cui arriva, leggero e disattivabile come gli aiuti; (b) i rivali vicini (acqua sullo scafo, vela che sbatte), più forti quanto più sono vicini, dal loro lato, al più i due più vicini; (c) il gabbiano che passa da una cassa all'altra; (d) da valutare con fonti: le chiamate a voce fra barche previste dal regolamento (spazio alla boa, spazio per virare, protesta), con termini verificati e registrazioni a licenza libera. Proposta con criteri prima del codice; la fisica non si tocca | `DECISIONI.md` 12 dic | Opus |

## Fase 4 — Onde

Dipendono dal vento. Prima una tornata di ricerca per una misura vera di una deriva in onda, poi si decide.

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 88 | **Onde nel motore: ferma** (il banco non passa); misura cercata il 5 dic: solo F179 (scafo in vasca, onde di 4 cm, stesso ordine del modello); a vela con onde vere nessuna | `PROPOSTA-ONDE.md`, `sperimentale/onde-88/BANCO-ONDE.md` | Opus |
| 87 | **Lezione «andare a S» in poppa:** ferma con la 88 | voce 88 | — |

## Fase 5 — Rivali completi

Con giuria, vento e onde fermi: guida a stati, spazio alla boa, niente zig-zag; poi la verifica sulle regate di Ale e Lucio.

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 114 | **Guida dei rivali come macchina a stati, con isteresi** — **7 dic: tappa 0 entrata (1.4.9, stato della guida e zig-zag di rotta per le misure); tappe 1 («cedo» come stato) e 2 (attesa sopra) provate e non entrate**: lo zig-zag della barca non cambia bloccando la decisione (la causa della 104 era sbagliata), partenze peggiori; contatti nelle regate −40/−58%. **Idea 1 fatta (sonda): il 59% degli zig-zag in F2 è chi ha la precedenza che scansa all'ultimo senza memoria, il 41% chi deve cedere.** H3 entrata nella 1.4.10, memoria di chi cede (M1b) nella 1.4.11 (7 dic). **Ora (8 dic): la partenza a stati** (`PROPOSTA-VOCE-114-PARTENZA.md`; passo 0 fatto, passo 1 SBLOCCO non entrato, passo 2 entrato nella 1.4.13 l'8 dic), **poi le boe** (Ale): **fermate l'8 dic (Ale):** passo 0 fatto, passo 1 («rallenta») non entrato (zig-zag alla boa −27% contro −50%), cessioni reciproche misurate, nessuna patch entrata; il gioco resta alla 1.4.15 (`PROPOSTA-VOCE-114-BOE.md`); alle boe prima F5 sotto 46 contatti (`PROPOSTA-VOCE-114.md`, fine) (per il livello dopo; **dentro anche la 114 A**, l'attesa prima del via, dalla patch `sperimentale/voce-114a/v114e.patch`: quattro prove, esperti −18% contro −40% richiesto, `PROPOSTA-VOCE-114A.md`): stati «in rotta», «cedo a X», «giro la boa», «aspetto il via», cambi solo per eventi precisi; toglie alla radice difetti come 104, 105 A, 108. Lavoro grosso, da fare col banco completo (102) come controllo. **Dentro c'è la 104 (zig-zag):** 7 toppe provate il 29 nov, nessuna passa (zig-zag F2 da 125 a 135-260); utile da riprovare: cedere qualche secondo in più dimezza i contatti alla boa (F5 64 → 29-35); base: `sperimentale/voce-104/LEGGIMI.md`, `archivio/PROPOSTA-VOCE-104.md`  **Dato del 6 dic (giro completo sulla 1.4.5):** `collaudo_avversari_deriva` caso 83 (giocatore fermo allo spillo) da 5 a 0 su 10, 2-3 rivali escono dalla linea in tutte le varianti: con la 1.4.4 i rivali non cedono piu' con la 13 sbagliata; e `collaudo_avversari1b` scenario 5 in Firefox 8 su 10 (in 2 varianti una barca su 3 non gira la boa entro 60 s; Chromium OK); accettati come noti (Ale, 6 dic): **criterio della 114, tornare verdi** | `PROPOSTA-VOCE-114.md` | Opus |
| 167 | **Carattere del rivale fisso per persona** (Ale, 8 dic: «perché la Ferraresi una volta è aggressiva e l'altra no? potrebbe diventarlo se cerca punti o se cerca di marcarmi, ma se no è una caratteristica di una persona»). Oggi prudente/normale/aggressiva si sorteggia a ogni torneo (`carattere`, un solo aggressivo per flotta); i tratti invece sono già personali (`rivaleTr`, salvati col nome). Proposta: carattere sorteggiato una volta col nome e salvato, più aggressivo solo con una ragione (punti che servono, marcatura). **A fatta (1.4.15, 8 dic):** carattere della persona, caccia prima del via spenta nel torneo; restano A-K4 e A-K5 su GitHub. **B provata l'8 dic (§10):** **B1 entrata nella 1.4.16 (8 dic)**; B2 (l'aggressivo copre) ferma dopo tre varianti (1,03-1,15 contro 2): la copertura non tiene; B3 e B4 ferme con lei; prepara la 82 | `PROPOSTA-VOCE-167.md` | Opus |
| 105 | **Chi ha la precedenza scansa all'ultimo:** la giuria è fatta (1.3.84, 43.1(a): chi non cede prende la colpa, 254 su 254). Resta la **guida** (A): chi ha la precedenza scansa anche quando l'altra sta già cedendo e, nelle scene strette, dalla parte sbagliata (conferma 15 → 9, soglia non passata); da riproporre. Difetti noti accettati: K3 37 → 38, c4 2 su 184, `collaudo_giri` K1 4 su 30; nel giro della 1.3.84 da guardare `coach_regata` P2 (1 commento su 64 col posto sbagliato) e `triangolo` T2b in Firefox (15 su 17) | `PROPOSTA-VOCE-105.md`, `sperimentale/voce-105/LEGGIMI.md` | Opus |
| 92 | **Collaudi rossi rimasti:** `avversari1b` scenario 5 in Firefox (7 su 10): causa trovata e correzione provata (9 su 10) ma rivali non arrivati +7 e +4 su 900 regate: **ferma fino al banco** (Ale, 28 nov); il banco (tappa 2) la ritrova: circa 1 barca su 6 che cede alla boa non gira entro 60 s; `suoni_si_sentono` H5 a volte, `regola21` K3 (Firefox, a volte) | `PROPOSTA-VOCE-92-BOA.md` | Opus |
| 95 | **Rivali e strapoggio:** prima misurare se conviene | `PROPOSTA-STRAPOGGIO-86.md` | — |
| 97 | **Spillo e boe attraversabili dai rivali:** due prove non adottate | `sperimentale/giuria/LEGGIMI.md` | — |
| 2 | **Avversari:** bolina, vento sporco e caso 81 chiusi; oss. 147 e 150 lasciate così. Si riapre se nelle regate di Ale e Lucio gli esperti sono troppo facili | `PROPOSTA-AVVERSARI-BOLINA.md` §17-18, `-DERIVA.md` §13 | Opus |

## Fase 6 — Strumenti (in parallelo, quando servono)

Fanno trovare e rifare i difetti; si inseriscono fra una fase e l'altra.

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 102 | **Banco delle precedenze:** tappe 1, 2 e 3 fatte (29-30 nov; 6800 scene). Tappa 3: partenza misurata (coppie incollate 6-7%, regole 15 e 13 le più usate prima del via, 1 barca su 7 non partita entro 15 s); sorpassi e virate convergenti con pochi contatti veri (giuria misurata poco). **Obiettivo (Ale, 29 nov): banco completo per i livelli dopo** | `PROPOSTA-BANCO-PRECEDENZE.md` (esiti) | Opus |
| 119 | **Errori dei giocatori salvati:** **parte A fatta (1.4.8,** file dell'errore scaricabile dal riquadro rosso e da «Regate registrate»). **Parte B (seme e registro dei fotogrammi, caso rifatto identico): non ora** (Claude, con delega di Ale, 6 dic): si fa se un file d'errore vero non basta a trovare la causa. Chiedere a Lucio e Ale di mandare il file se compare il riquadro rosso | `PROPOSTA-VOCE-119.md` | Opus |
| 121 | **Ricerca automatica dei casi peggiori nel banco: provata il 6 dic, S1 e S2 non passano** (S3-S6 sì): `tests/banco_cerca.py` amplifica un difetto già visto (circa 100 volte il caso) ma non trova prima del caso quelli rari, e sfrutta i bordi del metro. Resta in `tests/` come amplificatore; per riprovare, punteggio continuo vicino al difetto (§ «Esito»): non ora (Ale, 7 dic); si riprova nella 114 se servisse un cercatore | `PROPOSTA-VOCE-121.md` | Opus |
| 177 d | **Un agente in parallelo su una voce leggera** (resto della 177; a, b, c chiuse il 12 dic, `PROPOSTA-VOCE-177.md`). Ale: «la d no» per ora; si riprende solo se serve | `METODO.md` (12 dic) | Sonnet |
| 166 | **Simulatore di carriere** (Ale, 8 dic: «simulare una carriera, vederne un migliaio, capire come il giocatore arriva alla finale, come evolvono gli avversari, come reagiscono i Coach, come si propongono gli sponsor»). **Quando: dopo le boe della 114 e dopo la Fase 5 (motore dei rivali sistemato)**: prima la parte giocabile. Idea di Claude (8 dic): mille carriere «a numeri» (ordini d'arrivo dal modello del gioco, tutto il resto col codice vero: classifiche, passaggi di circuito, finale, sponsor, frasi del Coach) per tre giocatori-tipo, più qualche decina in acqua col pilota per controllare che i numeri tornino. **Registrare tutto ciò che serve** (Ale): percorso del giocatore (tappe, posti, punti, passaggi, finale), sponsor proposti/accettati/persi e quando, ogni frase del Coach e dei rivali (quali non escono mai, quali si ripetono), trofei e bacheca, storico e marcatura dei rivali, crescita dei rivali (dopo la 82), scenari mai raggiunti, errori della pagina. Con le due fermate | — | Opus |
| 120 | **Analisi di sensibilità delle costanti «ipotesi nostra»:** ognuna variata nel giro «Misura»; quelle che contano poco si semplificano, per quelle che contano molto si cerca una fonte (principio 4). Costo medio, tante varianti insieme | — | Opus |

## Fase 7 — Carriera e storia

Circuiti, sponsor, curriculum, rivali che crescono, Coach con carattere.

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 103 | **Carriera per tutti i livelli** (forma e ordine decisi il 28 nov): **tappa (a) fatta (1.3.83)**; prossimo il banco (102) e il resto nell'ordine di `CARRIERA.md` §11; ogni tappa con le due fermate | `PROPOSTA-CARRIERA-TAPPA-A.md`, `CARRIERA.md` §10-11 | Opus |
| 82 | **Rivali che crescono e imparano dai propri errori:** ricambio e nomi da due liste decisi (28 nov); **via di Ale (2 dic): tre bravure per fase (partenza, boe, navigazione), la crescita della stagione va soprattutto dove il rivale ha sbagliato** (stessa crescita totale, stesso tetto); dopo la giuria e la 114 A. La proposta va riscritta su `CARRIERA.md`; restano la scala sopra 50 e le liste dei nomi | `PROPOSTA-RIVALI-CHE-CRESCONO.md`, `PROPOSTA-RIVALI-CHE-IMPARANO.md`, `CARRIERA.md` §6 | Opus |
| 74 | **Storico dei rivali:** fatti passo 1, frase del Coach, marcatura; resta (consigliata) la riga a fine torneo | `PROPOSTA-STORICO-RIVALI.md`, `PROPOSTA-MARCATURA.md` | Opus |
| 101 | **Oss. 156, marcatura:** decisa nel brainstorming (28 nov): marcano i 2-3 rivali veri della storia e il Coach lo dice quando comincia; **9 dic (Ale): anche i rivali fra loro, e il Coach consiglia al giocatore di marcare se serve** (registrare chi marca chi); si fa con la storia (voce 103, tappa 5) | `CARRIERA.md` §7, `PROPOSTA-MARCATURA.md` | Opus |
| 59 | **Coach: domanda e manovra a fine regata:** in Deriva, dentro la voce 103 (dopo il banco) | `CARRIERA.md` §5, `PROPOSTA-COACH-REGISTRATORE.md` fasi 3-4 | — |
| 141 | **Il Coach ha un carattere e lo porta lo sponsor** (Ale, 1° dic: «più legato allo sponsor, alla storia»): cinque caratteri dai profili degli sponsor già decisi (Maestro del circolo, Esigente, Ambizioso, Metodico, Entusiasta; l'Esigente è il Coach di oggi); subito una tabella sponsor → Coach, poi dai profili (103 b); presentazione, commento sugli obiettivi, saluto. Idee per dopo: espressioni nuove (69), volti diversi, Coach che si fida di te | `PROPOSTA-COACH-PERSONALITA.md` | Sonnet |
| 69 | **Più espressioni del Coach:** quali e quando si decide con Ale, le immagini le fa Ale | `PROPOSTA-COACH-ESPRESSIONI.md` | Sonnet |

## Fase 8 — Abbellimenti (Ale: alla fine, se non sconvolgono il codice)

Schermate e momenti di festa sopra a un gioco fermo.

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 128 | **Trofei e proclamazione** — **bacheca e momento decisivo fatti (1.3.92); resta la proclamazione (pezzo 3)**, (Ale, 30 nov, da proporre a fine lavori): non solo la classifica. Idee: giro d'onore a finale chiusa (le barche in cerchio attorno al vincitore, tromba, si salta con un tasto); podio sul pontile con «Salva la foto»; bacheca dei trofei nel menu (tappe, circuiti, finale, trofei di gioco come «senza penalità»), con l'albo d'oro; con l'amico la scena la vedono tutti e due. Nomi inventati, mai titoli ufficiali (principio 5); suoni con licenza libera. Altre idee (30 nov): moviola automatica del momento decisivo (dove il posto è cambiato di più); trofeo con la rotta della regata incisa, da salvare; coppa challenge che passa di mano coi nomi incisi (con l'amico, la vostra coppa); premi dai fatti (partenza perfetta, fair play, rimonta, salto preso meglio); rivali e Coach che reagiscono; tradizioni vere solo con fonte. Più forti: moviola del momento decisivo e coppa che passa di mano. Con l'amico (Ale): la festa parte in tutte e due le pagine quando la finale si chiude, per chi aspetta al caricamento dell'ultimo file. **Proposta scritta (30 nov), aspetta il via** | `PROPOSTA-VOCE-128.md` | — |
| 142 | **Schermate di festa** (Ale, 1° dic): vittoria di una regata, fine torneo con podio e coppa, fine stagione col riassunto e il Coach; suoni da migliorare; menu (`docs/menu-bozze/`). Solo se non sconvolgono il codice | `docs/menu-bozze/` | Sonnet |
| 58 | **Un volto per tutti i partecipanti** (immagini di Ale) | `PROPOSTA-SCHEDA-RIVALI.md` | — |

## Fase 9 — Chiusura di Deriva

Deriva finita, manuale, uscita verso il Fiocco.

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 39 | **Chiusura di Deriva:** tappe 1-4 fatte; mancano rivali migliori, punti da sistemare, uscita | `CARRIERA.md` §10-11 (il piano vecchio: `archivio/PIANO-CHIUSURA-DERIVA.md`) | — |
| 7 | **Oro della prova 5:** primo tempo di Ale 4:51 (oro 285 s), e la posizione di nascita della barca gli pare strana (`OSSERVAZIONI-GIOCANDO.md`, fine) | `CHANGELOG.md` 1.2.11-12 | — |
| 130 | **Manuale del giocatore:** bozza ferma al 4 ottobre (cosa il gioco insegna, simula e semplifica); da riprendere a gioco quasi finito | `MANUALE-bozza.md` | — |

## Ferme finché non arriva qualcosa da fuori

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 125 | **Danni negli urti** (idea di Ale, 29 nov sera): oggi un urto non fa danni e gli scafi vengono solo spostati. Un danno andrebbe misurato sulla velocità con cui le barche si avvicinano al momento del tocco (e sulle masse), non sulla sovrapposizione, che è un effetto di calcolo (voce 123). **1° dic:** misura possibile con l'energia dell'urto, metà della massa ridotta per la velocità d'avvicinamento al quadrato (160 kg per barca col timoniere: 40 J a 1 m/s, 160 J a 2 m/s, 360 J a 3 m/s); il contatto di Ale delle 8:53 era di striscio, pochi joule. Manca una fonte per la soglia del danno su uno scafo di deriva (gli studi sui laminati provano 58-231 J su pannelli, non sugli scafi): va cercata. Con il danno il regolamento cambia: chi ha la precedenza non è più esonerata dalla 14 (43.1(c)), chi causa un danno grave si ritira (44.1(b)); casi 19, 26, 123 (F177). **Ale (1° dic, precisato il 4 dic):** se il danno entra in Deriva deve **restare in tutti i livelli dopo**, non sparire da un livello all'altro: per ogni barca nuova (Fiocco, Gennaker, Tattica) si cercherà la sua soglia; non serve un numero unico per tutte. Quindi, prima di farlo entrare qui, controllare che esista una strada per trovare la soglia anche per le barche dopo (stesso tipo di fonte: energia per tipo e costruzione di scafo, norme per la struttura delle piccole barche, prove d'urto). Aggancio nelle regole: 44.1(b), con danno serio la penalità è il ritiro (F15; «serio» interpretato da un caso di World Sailing, da leggere). Prima: misurare le velocità d'urto nel banco e nelle regate; servono fonti sui danni delle derive | F15 44.1(b), voce 123 | — |
| 43 | **Pilota «da giocatore»:** una partenza sua senza contatti, quando serve al Coach | `PROPOSTA-PILOTA-GIOCATORE.md` §8-9 | — |
| 31 | **Fonti F86-F102:** cono d'ombra in poppa forse troppo lungo; idee per bolina, lezioni, circuiti | `FONTI-PUBBLICHE.md` | — |
| 136 | **Più lezioni sui salti di vento** (Ale, 30 nov: «si sente il bisogno di cambiare mure? come valuto?»): prima una misura col pilota (virare sugli scarsi conviene? quanto?), poi scenari brevi con spiegazioni. **Resta un'idea.** Se partisse, sarebbe un **fork**: una cosa a parte, staccata dal gioco, che dal gioco prende solo quello che serve | `IDEA-LEZIONI-SALTI.md` | — |
| 129 | **Livelli dopo il Fiocco: Gennaker e Tattica** (Ale, 30 nov): stessa struttura di Deriva (circuiti, sponsor, finale, Coach) più lezioni mirate per imparare a portare quella barca. Il Gennaker vuole prima un prototipo della fisica, come il Fiocco; per Tattica (equipaggio da tre) la barca è da scegliere | `DECISIONI.md` (9 e 30 nov), `DUBBI-E-RICERCHE.md` §6 | — |

## Idee per dopo (fuori dal piano)

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 144 | **Lacune della giuria trovate dal banco (139c)** (casi 146 e 147): provata il 4 dic e non entrata; **Ale (4 dic): la lascia così**, resta l'idea per riprovare (la manovra dopo la quale le rotte vanno a collisione; scena del 146 da rifare) | `PROPOSTA-VOCE-144.md` «Esito» | Opus |
| 143 | **Edizione 3D** (Ale, 1° dic): seconda visuale nello stesso gioco, la vista dall'alto resta; prima un prototipo piccolo in `sperimentale/` (fluidità sui PC di Ale e Lucio), poi si decide; alla fine, versione da regalo con CD, libretto, custodia e copertina | — | Opus |

## Le fai tu, Ale

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 14 | **Copia fuori da GitHub:** `bash tests/copia_su_disco.sh` ogni tanto | — | — |
| — | Domanda a Lucio sul finale (oss. 135); pagine di `racingrulesofsailing.org` in `fonti-pdf/` | — | — |

## Tolte il 1° dicembre perché già dentro un'altra voce

134 → 114 A (contatti prima del via) · 56 e 12 → 103 (curva dei progressi, livello Deriva coi circuiti) · 135 → 103 (i «meriti» spariscono con la carriera nuova) · 22 e 17 → 119 (errori salvati in automatico) · 35b → 101 (storia fra rivali) · 1b e 132 → 114 (virate vicino alla boa, ingaggio prima di virare). Testo intero in `archivio/DA-FARE-prima-del-piano-1dic.md`.
