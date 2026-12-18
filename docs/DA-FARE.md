# Cose da fare, in ordine

**Il piano (Ale, 1° dic 2026):** si lavora **dalla prima riga della prima fase aperta**, fino in fondo. Criterio: **prima ciò su cui si tarano le altre**: giuria → partenza → vento → onde → rivali → carriera; gli abbellimenti alla fine. Ogni voce ha le sue due fermate.
**Una voce, una riga** (accorciata il 15 dic): cosa manca e dove sta il resto. Esiti e numeri stanno nella proposta; le voci chiuse si tolgono. Testo lungo di prima, con la storia di ogni voce: `archivio/DA-FARE-lunga-15dic.md` (`grep -n "| 114 |"`).
**Regola di Ale (17 nov):** i «via» grossi tutti insieme quando tornano i crediti; con pochi crediti solo testi, collaudi, proposte. I rivali si misurano sulle regate del torneo; la Scuola basta che non peggiori.
**Mod.:** Opus per motore, guida dei rivali, fisica e cause; Sonnet per testi, collaudi, proposte, correzioni piccole.

**Fasi 0, 2 e 3 chiuse** (pulizia, partenza, vento): quello che restava della partenza (114 A) e degli interruttori (112) è dentro la 114.

## Fase 1 — Giuria (riaperta il 15 dic)

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 195 | **Quello che resta della 192, con proposta nuova.** (A) Chi è sopravento con prue molto diverse dipende dal numero della barca (23 contatti registrati su 81 di regola 11); la media delle prue fa cadere le scene 15g e 15h. (B) L'esonero di chi scansa guardato all'inizio vero dell'accostata: giusto, ma il verdetto si rovescia a metà accostata (semaforo, seme 5 esperti) | `PROPOSTA-VOCE-192.md`, «Esito» | Opus |

**In corso (Ale, 15 dic):**

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 193 | **Fisica delle prossime barche, dal fiocco** (via di Ale, 18 dic): banchi a regime fatti, P1 e P2 passano, **P3 no** (con 8-10 m/s troppo lenta e troppo stretta; diagnosi: aprire le vele invece di un fattore, a 10 m/s resta sotto di 0,18). Prossimo: `motore2.js` in movimento per P4-P8 | `PROPOSTA-VOCE-193.md` («Esito»), `sperimentale/voce-193/` | Opus |
| 194 | **Il velista si muove come a bordo:** solo disegno. Pezzo 1 pubblicato (1.4.43); via ai pezzi 2 e 3 (Ale, 18 dic: «l'animazione per ora va bene; quando sarà completa in tutti i movimenti la miglioreremo nei particolari»). Pezzo 2 (dove sta seduto) in collaudo; pezzo 3 (scuffia, fonte F220) con criteri scritti. Poi i particolari, prolunga del timone compresa (oss. 170) | `PROPOSTA-VOCE-194.md` | Opus |

## Fase 4 — Onde

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 88 | **Onde: ferme fino al Gennaker** (Ale, 13 dic). Al Fiocco si rilancia il banco, già pronto, con la sua barca | `PROPOSTA-ONDE-PASSO-F.md`, `sperimentale/onde-88/BANCO-ONDE.md` | Opus |

## Fase 5 — Rivali completi

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 114 | **Guida dei rivali come macchina a stati.** Entrati: stato della guida (1.4.9), memorie (1.4.10-11), partenza passo 2 (1.4.13), sblocco fra rivali (1.4.25). Boe ferme dall'8 dic. Dentro anche: attesa prima del via (114 A, patch `v114e`), zig-zag (104), ingaggio prima di virare (Ale, 25 nov), pulizia degli interruttori V106, V122, V108 (112). **Casi veri da usare (oss. 165, 15 dic):** due rivali addosso a una barca ferma in attesa del via, uno che vira davanti ad Ale 2 s dopo il via. **Criteri già fissati:** alle boe prima F5 sotto 46 contatti; tornano verdi `avversari_deriva` caso 83 e `avversari1b` scenario 5 in Firefox | `PROPOSTA-VOCE-114.md`, `PROPOSTA-VOCE-114-PARTENZA.md`, `PROPOSTA-VOCE-114-BOE.md`, `PROPOSTA-VOCE-114A.md` | Opus |
| 196 | **Rivali misti, mai tutti uguali** (oss. 166): 1.4.44, sempre 2-3 esperti su 5 (1-2 su 3); collaudata sul PC, giro GitHub in corso | `PROPOSTA-ALLENAMENTO-MISTI.md` | Sonnet |
| 167 | **Carattere del rivale fisso per persona:** A e B1 entrate (1.4.15, 1.4.16); B2 (l'aggressivo copre) ferma dopo tre varianti, B3 e B4 con lei | `PROPOSTA-VOCE-167.md` §10 | Opus |
| 105 | **Chi ha la precedenza scansa all'ultimo:** giuria fatta (1.3.84); la guida (A2) **aspetta la 114** (Ale, 14 dic) | `PROPOSTA-VOCE-105.md` | Opus |
| 95 | **Rivali by the lee:** non fa guadagnare velocità, risparmia una strambata vicino a layline o boa. Aperta (Ale, 14 dic); prossimo: proposta | `PROPOSTA-STRAPOGGIO-86.md` | Sonnet |

## Fase 6 — Strumenti (in parallelo, quando servono)

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 102 | **Banco delle precedenze:** tappe 1-3 fatte (6800 scene); resta da completare per i livelli dopo (sorpassi e virate convergenti: pochi contatti veri) | `PROPOSTA-BANCO-PRECEDENZE.md` | Opus |
| 119 | **Errori dei giocatori salvati:** parte A fatta (1.4.8); la B (rifare il caso identico) solo se un file d'errore vero non basta a trovare la causa | `PROPOSTA-VOCE-119.md` | Opus |
| 166 | **Simulatore di carriere** (Ale, 8 dic): mille carriere a numeri, più qualche decina in acqua. Dopo la Fase 5 | `archivio/DA-FARE-lunga-15dic.md` | Opus |
| 120 | **Sensibilità delle costanti «ipotesi nostra»:** quali contano poco (si semplificano) e quali molto (si cerca una fonte) | — | Opus |

## Fase 7 — Carriera e storia

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 185 | **Carriera aperta:** decisa e simulata; si costruisce nella versione di prova (`?prova`), che resta un cantiere: si gioca la versione vecchia. Non urgente | `CARRIERA.md`, `PROPOSTA-CARRIERA-NEL-GIOCO.md` | Opus |
| 189 | **Sempre sei barche, campionato da 18, 3 tappe da 2:** decisa e simulata. **Nel gioco: non ora** (Ale, 15 dic: «basta scegliere dal menù, inutile lavorarci») | `CARRIERA.md` §1-2, `sperimentale/carriera-185/PROPOSTA-SEMPRE-SEI.md` | Opus |
| 191 | **Percorsi per barca e per giornata** (via al P1 di Ale, 18 dic): taratura delle lunghezze col vento leggero fatta su GitHub (giro 50231531134, semi 191301-191400), **risultati da leggere**: servono i registri di GitHub, che la modalità automatica blocca. Poi conferma sui semi 191001-191300 | `PROPOSTA-VOCE-191.md`, `sperimentale/voce-191/misura_lati.py` | Opus |
| 103 | **Carriera per tutti i livelli:** tappa (a) fatta (1.3.83); il resto nell'ordine di `CARRIERA.md` §10 | `PROPOSTA-CARRIERA-TAPPA-A.md` | Opus |
| 82 | **Rivali che crescono e imparano dai propri errori:** via di Ale (2 dic), riscritta sulla carriera aperta; i numeri vanno rifatti col campionato da 18 (la proposta dice 16). Mancano le liste dei nomi (Ale). Dopo la Fase 5 | `PROPOSTA-RIVALI-CHE-CRESCONO.md`, `PROPOSTA-RIVALI-CHE-IMPARANO.md` | Opus |
| 74 | **Storico dei rivali:** resta la riga a fine torneo (consigliata) | `PROPOSTA-STORICO-RIVALI.md` | Opus |
| 101 | **Marcatura:** marcano i 2-3 rivali veri della storia, anche fra loro; il Coach lo dice e consiglia quando marcare. Con la 103, tappa 5 | `CARRIERA.md` §7, `PROPOSTA-MARCATURA.md` | Opus |
| 59 | **Coach: domanda e manovra a fine regata** (decise il 14 dic), dentro la 103 | `CARRIERA.md` §6, `PROPOSTA-COACH-REGISTRATORE.md` | Opus |
| 141 | **Quattro Coach** (Maestro, Esigente, Ambizioso, Entusiasta): cambiano con chi ti prende e si ricordano di te. Volti: 12 immagini di Ale | `PROPOSTA-COACH-PERSONALITA.md` | Sonnet |
| 197 | **Coach più umani, con la 141** (Ale, 16 dic): prima le frasi a pezzi per ogni Coach, combinate dai fatti della regata (nessuna AI, non inventano); poi, solo se Ale vuole, prova in `sperimentale/` di un modello AI piccolo e gratuito sul computer di chi gioca, ancorato alle fonti del gioco. Niente a pagamento; giuria e rivali senza modello di linguaggio | `PROPOSTA-VOCE-197.md` | Sonnet |
| 69 | **Più espressioni del Coach** (immagini di Ale) | `PROPOSTA-COACH-ESPRESSIONI.md` | Sonnet |

## Fase 8 — Abbellimenti (Ale: alla fine, se non sconvolgono il codice)

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 128 | **Proclamazione** (pezzo 3; bacheca e momento decisivo fatti nella 1.3.92): proposta scritta, aspetta il via | `PROPOSTA-VOCE-128.md` | Sonnet |
| 142 | **Schermate di festa**, suoni da migliorare, menu | `menu-bozze/` | Sonnet |
| 58 | **Un volto per tutti i partecipanti** (immagini di Ale) | `PROPOSTA-SCHEDA-RIVALI.md` | — |

## Fase 9 — Chiusura di Deriva

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 39 | **Chiusura di Deriva:** mancano rivali migliori, punti da sistemare, uscita verso il Fiocco | `CARRIERA.md` §10 | — |
| 130 | **Manuale del giocatore:** bozza ferma al 4 ottobre, da riprendere a gioco quasi finito | `MANUALE-bozza.md` | Sonnet |
| 190 | **Con gli amici, in tre** (ultimo lavoro, Ale 14 dic): stesso codice, moviola a tre, coppa che passa di mano | `CARRIERA.md` §8 | Opus |

## Ferme finché non arriva qualcosa da fuori

| # | Cosa | Dove | Mod. |
| --- | --- | --- | --- |
| 125 | **Danni negli urti:** manca una fonte per la soglia di danno su uno scafo di deriva. Se entra in Deriva deve valere in tutti i livelli dopo (Ale, 4 dic) | `archivio/DA-FARE-lunga-15dic.md`, F15 44.1(b) | — |
| 43 | **Pilota «da giocatore»:** partenza sua senza contatti, quando serve al Coach | `PROPOSTA-PILOTA-GIOCATORE.md` §8-9 | — |
| 31 | **Fonti F86-F102:** cono d'ombra in poppa forse troppo lungo; idee per bolina, lezioni, circuiti | `FONTI-PUBBLICHE.md` | — |
| 136 | **Più lezioni sui salti di vento:** resta un'idea; se partisse, una cosa a parte dal gioco | `IDEA-LEZIONI-SALTI.md` | — |
| 129 | **Livelli dopo il Fiocco (Gennaker, con dentro la Tattica):** prima un prototipo della fisica | `DECISIONI.md`, `DUBBI-E-RICERCHE.md` §6 | — |
| 143 | **Edizione 3D** (Ale, 1° dic), fuori dal piano: prima un prototipo piccolo in `sperimentale/` | — | Opus |

## Le fai tu, Ale

- **14** — Copia fuori da GitHub: `bash tests/copia_su_disco.sh` ogni tanto.
- Domanda a Lucio sul finale (oss. 135); pagine di `racingrulesofsailing.org` in `fonti-pdf/`.
