# Banco delle precedenze: tante situazioni piccole, comportamento e giuria

28 novembre 2026, sera. Idea di Ale: «un collaudo/simulatore di tantissime situazioni diverse in cui le barche devono gestire le precedenze; registrare come si comportano e, nei contatti, come si comporta la giuria; piccoli file come le regate grandi, passati in rassegna con statistiche e problemi». **Fermata 1: solo proposta, nessun codice.** Da discutere nella sessione di brainstorming.

## Perché

Oggi un difetto delle precedenze si trova solo quando capita ad Ale o a Lucio (oss. 154, 155: voci 98, 99). Le scene costruite sono poche e fisse (`collaudo_avversari1b` 5 tipi, `collaudo_regole_15_16` 19 casi); le misure grandi del giro «Misura» contano i contatti ma non guardano le singole situazioni.

## Cosa si costruisce (modello più semplice)

1. **Generatore** (`tests/banco_precedenze.py`): scene da 20-30 s con 2 o 3 barche, tutte guidate dalla guida dei rivali (il giocatore spostato lontano, come in `avversari1b`), in una regata di Deriva con vento costante (regole 15, 16 e 18 accese). Ogni scena da un seme: famiglia e parametri sorteggiati.
   Famiglie: **F1** incrocio con mure diverse; **F2** stesse mure affiancate; **F3** sorpasso da dietro (sopravento e sottovento); **F4** virata o strambata davanti a un'altra; **F5** arrivo alla boa in zona (regola 18); **F6** partenza sulla linea. Parametri: distanze 2-30 m, angoli, velocità 50-110% della polare, vento 8-16 nodi, andatura (bolina, traverso, poppa).
   Variante «col giocatore»: la barca 0 guidata dal pilota dei collaudi con una rotta fissa, per vedere la giuria quando a sbagliare è il giocatore.
2. **Un file piccolo per scena**, nel formato delle registrazioni (righe S, B, E), più una riga di riassunto: chi ha ceduto e da quando, contatti con colpa e regola, semaforo mostrato, tempo perso per barca, manovre strane.
3. **Due pagelle.**
   - *Comportamento:* contatto sì/no; chi doveva cedere ha ceduto (e quanto prima del punto più vicino); chi aveva la precedenza ha tenuto la rotta (regola 16); tempo perso rispetto alla stessa barca da sola; piantate (sotto 0,5 nodi per 5 s); barche che finiscono lontano (oltre 40 m dalla rotta di prima); virate o strambate inutili; zig-zag di chi «ci ripensa» (sezione sotto).
   - *Giuria:* colpa e regola a ogni contatto, confrontate con il riferimento qui sotto.
4. **Riferimento per la giuria** (nessun giudice esperto, `CLAUDE.md`):
   - *scene pulite* (geometria semplice, esito chiaro dalle regole di F15): l'esito atteso si scrive prima, da una tabella costruita sulle regole 10-18 parafrasate, come i casi R1 di oggi;
   - *tutte le altre*: **controlli di coerenza** scritti prima, per esempio: (c1) colpa mai a una barca che andava dritta ed è stata urtata da dietro da una barca con le stesse mure; (c2) il semaforo mostrato nei 2 s prima del contatto dice la stessa cosa della colpa; (c3) la 15 solo dentro T15 da un cambio di precedenza; (c4) la colpa non cambia spostando l'istante del contatto di un passo; (c5) a parità di scena specchiata (destra/sinistra) la colpa va alla barca specchiata;
   - i casi che nessuna delle due strade sa giudicare si segnano «dubbi» e non si giudicano.
5. **Lettore** (`tests/banco_leggi.py`): statistiche per famiglia (contatti ogni 100 scene, colpe per regola, controlli falliti, manovre strane) e l'elenco dei casi peggiori con il loro file. Claude guarda a mano i peggiori e porta ad Ale solo i problemi veri.
6. **Dove gira:** migliaia di scene sul giro «Misura» di GitHub (accetta già `--semi`); sul PC solo poche scene per provare lo strumento, col freno.

## Casi noti che il banco deve ritrovare (prova dello strumento)

Ale (28 nov): «lo si può inserire con altri problemi per fare tutto un calderone?». Sì per la ricerca (uno strumento solo), no per le correzioni: ognuna resta una voce a sé, misurata da sola sulle stesse scene, per sapere quale cambia cosa. I problemi già noti servono a provare lo strumento: **se il banco non li ritrova, non guarda bene** (criterio scritto ora: almeno 4 dei 6 ritrovati nella tappa in cui c'è la loro famiglia).

| Caso noto | Famiglia | Dove è descritto |
| --- | --- | --- |
| rivale che passa sopra la boa nel verso sbagliato dopo il punto 2 e perde il giro | F5 | voce 92, `PROPOSTA-VOCE-92-BOA.md` |
| rivale che dopo aver ceduto alla boa scende 14 m sotto (punto 2), giro 25 s dopo | F5 | voce 99 (b), `archivio/PROPOSTA-VOCE-99.md` |
| rivale che per scendere al punto 2 va di lasco fino a 40 m di lato | F5 | `PROPOSTA-VOCE-92-BOA.md`, esito C1 |
| rivale con diritto allo spazio (regola 18) che cede lo stesso | F5 | voce 49 B, oss. 155 |
| zig-zag di chi «ci ripensa» | F2, F3 | sezione sotto, oss. 155 |
| sorpasso da sottovento (regola 17) | F3s | sezione sotto, voce 100 |

## Manovra strana da contare: lo zig-zag di chi «ci ripensa»

Domanda di Ale (28 nov): un rivale dietro o a fianco va a zig-zag strettissimo. Causa letta nel codice e vista nel file 28/11 14:34: a ogni istante la guida (`cedeAvv1b`) rifà la previsione a velocità costante; appena scostata, la previsione dice «passi» e torna verso la rotta voluta, poi di nuovo «non passi». Fra 385 e 392 s la Blu passa da «cede a Tu» a «non cede» 5 volte in 7 s, la prua segue (119° → 139° → 110° → 135° → 76°) e la velocità scende da 5,6 a 4,3 nodi. Freni già presenti: chi cede continua finché non ci si allontana; la 16 accesa resta almeno `T16_TENUTA` (1 s).

Nel banco, per ogni barca e scena (scritto ora, prima di misurare):
- **cambi di idea:** quante volte lo stato «cede a X» si accende o si spegne verso la stessa barca in 10 s; **zig-zag** = almeno 3 cambi in 10 s con la prua che gira ogni volta di almeno 10° (`G16`);
- **costo:** velocità persa e tempo perso rispetto alla stessa barca nella stessa scena da sola;
- **dove:** famiglia, distanza dalla boa, angolo fra le prue.

Il banco dice quanto è frequente e dove; la correzione (più memoria della decisione presa) diventa una voce a sé, con le due fermate e le misure come le altre.

## Domanda da tenere aperta: la regola 17 (voce 100)

Il 28 novembre la regola 17 è risultata quasi assente nelle regate simulate (5 casi su 900 regate, nessuno con colpa al pilota: `sperimentale/voce-100/LEGGIMI.md`). Ma quelle regate le guida il pilota dei collaudi, che non sorpassa mai di proposito da sottovento. Il banco la riguarda apposta:

- nella famiglia **F3** (sorpasso da dietro) una sotto-famiglia **F3s**: chi supera da sottovento entro 2 lunghezze, rivale o giocatore, con la sopravento che tiene la rotta;
- per ogni scena F3s si annota: contatto, colpa e regola date dal gioco, e la colpa che darebbe la 17 (la sottovento che sta sopra la sua rotta propria di più di `G17`, 5°, come nella proposta della voce 100);
- **criterio scritto ora:** la 17 «si sente mancare» se in F3s almeno 1 contatto su 10 cambierebbe colpa con la 17, o se le scene F3s col giocatore danno al giocatore sopravento una colpa che la 17 toglierebbe in almeno 1 caso su 20. Sotto queste soglie la voce 100 si chiude.

## Criteri (soglie nostre, da confermare nel brainstorming)

- **Lo strumento vede:** su 1000 scene, almeno 50 contatti; in ogni famiglia almeno 5 (altrimenti la famiglia si rifà più stretta, dichiarandolo).
- **Le scene pulite si scrivono prima:** almeno 20 per famiglia, con l'esito atteso, prima di lanciare la prima misura.
- **Ripetibile:** stessa scena, stesso seme, stesso esito al byte in Chromium; Chromium e Firefox confrontati e le differenze contate (oggi lo scenario 5 cambia fra i due).
- **Non tocca il gioco:** `index.html` e `js/` invariati; serve solo, se manca, un aggancio di misura in `#collaudo`.
- Il banco **trova** problemi, non li corregge: ogni problema trovato diventa una voce di `DA-FARE.md` con le due fermate.

## Costanti nuove (ipotesi nostre)

Durata della scena 20-30 s; «lontano» 40 m (la stessa distanza di «vicino alla boa» della guida); piantata 0,5 nodi per 5 s (come `avversari1b`).

## Rischi

- Le scene costruite non sono regate vere: completano le registrazioni di Ale e Lucio, non le sostituiscono.
- La giuria si controlla solo contro le regole scritte e la coerenza, non contro una persona.
- Troppe segnalazioni: il lettore ordina per gravità e Claude ne porta poche.
- Costo: medio-grande (Opus), due tappe. Tappa 1: generatore con F1 e F2, file, lettore, controlli c1-c3; si guarda se trova problemi veri. Tappa 2: F3-F6, variante col giocatore, c4-c5.

## Fonti

F15 (World Sailing, RRS 2025-2028), regole 10-18, già usate dal gioco; nessun testo copiato.

## Tappa 1 pronta per il via (29 novembre 2026, Opus)

Rilettura dopo `CARRIERA.md` (§5 e §11): il banco viene prima di tutto il resto, e la domanda del Coach userà **solo i tipi di contatto che il banco ha verificato**. Quindi il lettore scrive anche l'elenco «tipi verificati» (famiglia, regola, esito) che la voce 59 potrà usare. Le soglie «da confermare» qui sopra le fisso ora io (scelte tecniche, `DECISIONI.md`); non cambiano dopo aver visto i numeri.

**Cosa entra nella tappa 1:** famiglie F1 (incrocio con mure diverse) e F2 (stesse mure affiancate, compresa la convergenza lenta che fa nascere lo zig-zag); generatore, file per scena, lettore, controlli c1-c3, cambi di idea e zig-zag. F3-F6, F3s, variante col giocatore, c4-c5 nella tappa 2.

**Agganci che ci sono già (nessun cambio a `index.html` né a `js/`):** le scene si costruiscono come in `collaudo_avversari1b` (rivali messi a mano a regata in corso, giocatore a 5 km), però nella regata dei giri di Deriva (`openItem(["r", 3]`, regole 15, 16 e 18 accese, come `collaudo_regole_15_16`), con i salti di vento spenti; a ogni passo si legge `b.cedeA` (a chi sta cedendo la guida), `R.prec` (chi ha la precedenza e da quando), e a ogni contatto `R.contLog` (istante, colpa, regola, distanza dalla boa). Il semaforo esiste solo per il giocatore: **c2 nella tappa 1 diventa «la precedenza in `R.prec` nei 2 s prima del contatto dà torto alla stessa barca della colpa»**; il semaforo vero va nella tappa 2 con la variante col giocatore.

**Scena:** 25 s a passo 1/60 s, vento costante da 8, 12 o 16 nodi se la regata lo permette (altrimenti quello della regata, dichiarato come in `collaudo_regola17`), andatura bolina per F1 e bolina o traverso per F2; parametri sorteggiati dal seme (distanza al punto d'incontro 2-30 m, angolo di convergenza 0-20° in F2, velocità 50-110% della polare). Apertura e corsa in un solo `evaluate`, pagina nuova per scena (`collaudi-stato-della-pagina`). La stessa scena si corre anche con ciascuna barca **da sola** (le altre a 5 km) per il tempo perso.

**Semi:** 1-1000 per guardare e tarare il lettore; 1001-2000 per la conferma, mai guardati prima (`regola-dei-semi`). Sul PC solo 20 scene col freno per provare lo strumento; le 2000 sul giro «Misura» di GitHub, in Chromium e Firefox.

**Scene pulite, scritte prima della prima misura** (20 per famiglia, esito dalle regole 10-13, 15, 16 parafrasate da F15): F1 con incontro a 10-30 m, prue a 90° circa, nessuna manovra recente: chi è mure a sinistra cede (regola 10), nessun contatto; F2 con 6-12 m di lato, stesse mure, nessuna manovra recente: la sopravento sta lontana (11). Se c'è un contatto, la colpa attesa è quella; se l'esito non è quello, è un problema vero.

**Criteri della tappa 1 (soglie nostre, fisse da ora):**
- *T1 lo strumento vede:* sulle 1000 scene di guardia almeno 30 contatti in tutto e almeno 10 per famiglia; altrimenti la famiglia si stringe (distanze più corte), lo dico e rimisuro tutto.
- *T2 ripetibile:* 50 scene rifatte due volte in Chromium uguali al byte; Chromium contro Firefox: differenze contate, non soglia.
- *T3 controlli che misurano davvero:* ogni controllo c1-c3 riporta quanti casi ha guardato, e un controllo con 0 casi non conta come passato.
- *T4 casi noti:* dei 6 casi noti, nella tappa 1 si può ritrovare solo lo zig-zag (F2): deve comparire almeno una volta nelle 1000 scene; se no, il conteggio dello zig-zag non guarda bene. Gli altri 5 (F3s, F5) aspettano la tappa 2, dove vale il «4 su 6».
- *T5 il gioco non cambia:* `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` come prima; `index.html` e `js/` non toccati.

Il banco non promuove e non boccia il gioco: riporta i numeri per famiglia, i casi peggiori col loro file e i problemi che sembrano veri, ognuno da far diventare una voce. **Costo:** un pomeriggio di Opus per la tappa 1, più un giro «Misura» su GitHub. **Rischio principale:** la regata dei giri ha i suoi rivali sorteggiati dal seme (bravura diversa): si fissa il seme anche prima di aprire la regata, come in `collaudo_regola17`, e la bravura di ogni barca si scrive nel riassunto della scena.

## Esito della tappa 1 (29 novembre 2026, Opus)

Strumento: `tests/banco_precedenze.py` (generatore, 3 corse per scena: insieme, A da sola, B da sola) e `tests/banco_leggi.py` (lettore). Gioco invariato (`polare.js`, `raffiche_e_virate.js`, `impronta1b.js` verdi; `index.html` e `js/` non toccati). Prima della misura, dopo 20 scene di prova dello strumento, una correzione dichiarata del **sorteggio** (non delle soglie): 1 seme su 5 dentro le fasce delle scene pulite, che altrimenti in F2 erano 2 su 500. Il traverso di F2 passa alla tappa 2 (dichiarato nel generatore prima di misurare). Giri «Misura» su GitHub: 46207610913 (Chromium 1-1000), 46207617618 (Firefox 1-1000), 46207624547 (Chromium 1-50 rifatti), 46208823761 (Chromium 1001-2000, conferma).

| | semi 1-1000 | conferma 1001-2000 |
| --- | --- | --- |
| T1 contatti (≥ 30; ≥ 10 per famiglia) | 39 (F1 24, F2 15): sì | 48 (F1 37, F2 11): sì |
| scene pulite (≥ 20 per famiglia) | F1 130, F2 104; contatti 1 (seme 729) | F1 138, F2 94; contatti 0 |
| controlli c1 / c2 / c3 (casi, falliti) | 2/0, 19/0, 3/0 | 2/0, 21/1 (seme 1250), **0 casi** (non conta) |
| T4 zig-zag | 125 barche in 99 scene F2 su 500 | 130 barche in 106 scene F2 su 500 |
| chi doveva cedere ha ceduto | F1 477/500, F2 272/500 | F1 472/500, F2 270/500 |

- **T2 ripetibile:** 50 scene rifatte in Chromium uguali al byte (50 su 50). Chromium contro Firefox: nessuna riga identica (i numeri differiscono nei decimali), stessi contatti in 974 scene su 1000, contatti in tutto 39 e 39, zig-zag 131 e 129.
- **T3:** c3 guardato in 3 casi nel primo gruppo, in nessuno nella conferma: misurato poco, va ripreso nella tappa 2 (F4, virata davanti).

**Problemi trovati (veri, guardati a mano):**
1. **Zig-zag di chi «ci ripensa» (F2), frequente:** in circa 1 scena su 5 delle stesse mure affiancate; nell'80% dei casi è la barca che deve cedere; fino a 50 cambi di idea in 25 s (seme 56: la Rossa sopravento accende e spegne «cedo» ogni 0,6 s per 15 s); tempo perso mediano di chi lo fa 5,7 s. Compare anche in 8 scene pulite su 104. Diventa la voce 104.
2. **Nell'incrocio, chi ha la precedenza scansa all'ultimo nella stessa direzione di chi sta già passando dietro (F1):** metà dei contatti dell'incrocio (12 su 24, poi 22 su 37) sono con colpa alla mure a dritta per la regola 16; in tutti la mure a sinistra stava già cedendo, e in quasi tutti (11 e 21) la mure a dritta è passata a «cedo» negli ultimi 2 s (seme 729, scena pulita: la Rossa poggia di 21° in 1,3 s verso la Verde che poggiava per passarle dietro). La giuria è coerente con la 16 (ha cambiato rotta verso l'altra); il difetto è della guida, che scansa senza guardare che l'altra sta già cedendo. Diventa la voce 105.
3. **Giuria che dipende dall'istante (seme 1250, 1 contatto su 21):** la Verde, sottovento e con la precedenza, orza di 16° verso la Rossa; nell'istante del contatto risulta sopravento e prende la colpa per la 11, invece che per la 16. È il controllo c4 della tappa 2.

**Da non leggere come problemi:** «chi doveva cedere non ha ceduto pur passando a meno di 6,3 m» in F2 (61 e 52 scene, nessun contatto): la sopravento a 6 m sta già lontana, la misura è troppo larga (si stringe nella tappa 2). Tempo perso da chi cede nell'incrocio, mediana 5,5-5,6 s su 25 s (poggiata di 45-60°): sembra tanto, ma non ho una fonte per dirlo; da cercare nelle fonti prima di farne una voce.

**Tipi di contatto verificati per il Coach (CARRIERA.md §5):** solo **F1, regola 10** (27 contatti nei due gruppi, controlli senza errori, nessuna scena pulita con colpa sbagliata). F1 regola 16 è coerente ma nasce dal difetto 2; F2 regola 11 ha il caso 1250.

## Tappa 2: criteri scritti prima di misurare (29 novembre 2026, via di Ale)

Stesso generatore (`--tappa 2`), stessa regata nei salti, stessa registrazione. Semi nuovi: **10001-11200 per guardare, 11201-12400 per la conferma** (mai guardati prima). Sei famiglie, una per resto del seme diviso 6, 200 scene ciascuna per gruppo.

- **F3 sorpasso da dietro, stesse mure a dritta**: bolina, lasco (rotta a 106° dal vento verso l'arrivo, come `collaudo_regola17`) o poppa (170°); B dietro di 6-20 m, di lato da 8 m sottovento a 8 m sopravento, A al 50-90% di U0, B al 90-110%. **F3s** = B sottovento entro 2 lunghezze (0-8,4 m). Pulita: B dietro di 10-20 m, di lato al massimo 1 m, A al 50-70%: deve stare lontana B (regola 12).
- **F4 virata davanti**: A mure a sinistra a cui la guida chiede di virare, B mure a dritta a 2-30 m (come lo scenario 4 di `avversari1b`, con più distanze e angoli). Pulita: B dietro sulla stessa linea a 3-10 m: se c'è contatto, colpa ad A (regola 13 o 15).
- **F5 boa**: 2 o 3 barche a 15-50 m sotto la boa, mure a dritta, a 4-10 m l'una dall'altra, sovrapposte o no; scena di 70 s. Si misura: girata entro 60 s; discesa sotto la boa dopo aver ceduto (oltre 10 m); scostamento di lato dalla boa (oltre 40 m); chi ha diritto allo spazio (`R.zona`) e cede lo stesso per almeno 1 s all'altra.
- **G1, G2, G3 col giocatore** (barca 0 con prua e scotta fisse e velocità legata a quella del rivale, come `collaudo_regola17`; semaforo acceso, `R.semUntil`, come lo vede chi lo tiene acceso nel gioco, dichiarato): **G1** incrocio, il giocatore mure a dritta tiene la rotta; **G2** incrocio, il giocatore mure a sinistra non cede (colpa attesa al giocatore, 10); **G3** il rivale supera il giocatore da sottovento (F3s col giocatore sopravento). Qui c2 si fa col semaforo vero: nei 2 s prima del contatto rosso = colpa al giocatore, verde = colpa al rivale.
- **c4**: per ogni scena con contatto, la stessa scena con B avanti di un passo (1/60 s di strada lungo la sua prua); se in tutte e due c'è un contatto entro 1 s, la colpa deve andare alla stessa barca per la stessa regola. **c5**: per ogni scena F2/F3 con contatto, la scena specchiata sulle mure a sinistra; se c'è contatto, colpa alla stessa barca.
- **F6 partenza**: passa alla tappa 3 (dichiarato ora: la fase prima del via ha regole e guida sue, nessuno dei casi noti è lì).

**Criteri della tappa 2 (soglie nostre, fisse da ora):**
- *T1:* almeno 10 contatti in F3 e in F4 per gruppo; in F5 almeno 300 barche che arrivano alla boa; c4 e c5 almeno 20 casi ciascuno sui due gruppi insieme, altrimenti si dice «misurato poco».
- *T4 casi noti:* almeno **4 dei 6** ritrovati almeno una volta nel gruppo di guardia e di nuovo nella conferma: (1) barca che non gira entro 60 s dopo aver ceduto alla boa (voce 92); (2) discesa oltre 10 m sotto la boa dopo aver ceduto (99 b); (3) scostamento di lato oltre 40 m andando alla boa; (4) diritto allo spazio e cede lo stesso (49 B); (5) zig-zag in F3 o F5; (6) in F3s o G3 un contatto la cui colpa cambierebbe con la 17 (la sottovento sopra la sua rotta da sola di più di 5°, `G17`).
- *Regola 17* (voce 100): come scritto sopra, «si sente mancare» con almeno 1 contatto su 10 in F3s che cambierebbe colpa, o in G3 almeno 1 colpa al giocatore su 20 scene che la 17 toglierebbe.
- *T2* 50 scene rifatte uguali al byte; *T5* gioco invariato.
- Misura della tappa 1 da stringere (dichiarato): «chi doveva cedere non ha ceduto» conta solo se le due barche passano a meno di una lunghezza (4,2 m), non più 6,3.

**Correzioni dello strumento dopo il primo gruppo di guardia (10001-11200, giro 46209751465), dichiarate prima di rimisurare; le soglie non cambiano.** Si rifanno guardia e conferma con lo strumento corretto.
- F3: 0 contatti su 200 (T1 non passa): stretta a dietro 3-10 m, di lato ±5 m, A al 50-80%, B al 95-110% (pulita: dietro 6-10 m).
- F4: i 16 contatti erano tutti nel primo 0,6 s, con le barche messe a 2-4 m (meno di una lunghezza): si toccavano già messe in acqua. Distanza minima 4,5 m.
- c3: la registrazione è a 10 al secondo; nei 9 «falliti» (tutti G3) la precedenza cambiava nello stesso passo del contatto. Ora si guarda anche la riga subito dopo, e i casi «cambio nell'istante del contatto» si contano a parte.
- c5 anche in G3 (stesse mure, col giocatore): in F3 non c'erano contatti, quindi 0 casi.
- F5: tempo perso tolto (dopo il giro la misura verso la boa non vale) e zig-zag alla boa non contato fra i casi noti (si confonde con le virate del giro).

## Esito della tappa 2 (29 novembre 2026, Opus)

Giri «Misura» (Chromium, strumento corretto): 46210386522 guardia 10001-11200, 46210394023 conferma 11201-12400, 46210401138 ripetizione 10001-10050 (**50 su 50 uguali al byte**). 1200 scene per gruppo, nessun errore di pagina. Dichiarato dopo aver visto i due gruppi: i contatti del primo secondo (18 e 16, quasi tutti F3 messe a 3 m, meno di una lunghezza) sono barche messe in acqua sovrapposte e il lettore li toglie da statistiche e controlli; da lì venivano anche i 7 c1 falliti e i 2 casi «regola 17».

| | guardia | conferma |
| --- | --- | --- |
| G2: tu mure a sinistra non cedi; contatti, colpa al rivale (16) | 124, **113** | 140, **123** |
| G1: tu mure a dritta tieni la rotta; contatti | 0 | 0 |
| G3: il rivale ti supera da sottovento; contatti, colpe a te | 14, 0 | 17, 0 |
| F3 sorpasso fra rivali; contatti veri | 0 | 4 (regola 11) |
| F4 virata davanti; contatti veri | 3 (tutti 16 alla mure a dritta) | 0 |
| F5 barche alla boa; girate entro 60 s | 497; 411 | 495; 411 |
| (1) ha ceduto alla boa e non gira entro 60 s | 86 | 84 |
| (2) ha ceduto e scende oltre 10 m sotto la boa | 129 | 115 |
| (3) oltre 40 m di lato andando alla boa | 27 | 24 |
| (4) ha diritto allo spazio e cede lo stesso (≥ 1 s) | 140 | 136 |
| (5) zig-zag in F3 / G3 | 88 / 77 barche | 97 / 98 barche |
| c2 / c2s semaforo / c3 / c4 / c5 (casi, falliti) | 43/0, 9/2, 29/0, 166/1, 2/2 | 47/0, 15/2, 25/0, 187/1, 5/0 |

**Criteri.** T1 **non passa** per F3 (0 e 4 contatti veri) e F4 (3 e 0): i rivali che sorpassano o virano davanti quasi non si toccano, quindi lì la giuria è misurata poco; F5 sì (497 e 495 barche); c4 sì (353 casi); **c5 misurato poco** (7 casi). T4: **5 casi noti su 6** ritrovati in tutti e due i gruppi (1, 2, 3, 4 alla boa; 5 lo zig-zag); il 6 (regola 17) no: nessun contatto vero in F3s. T2 sì, T5 sì (gioco non toccato).

**Problemi trovati (veri):**
1. **Chi non cede viene premiato (G2, voce 105 dal lato del giocatore):** tu mure a sinistra vai dritto, il rivale mure a dritta scansa all'ultimo verso di te e la giuria dà a lui la 16 in circa 9 contatti su 10 (113 su 124, 123 su 140); a te la 10 solo 11 e 17 volte. Il semaforo ti dava rosso: in 4 dei 24 casi in cui il semaforo è rimasto fisso nei 2 s prima, diceva rosso e la colpa è andata al rivale. Stesso meccanismo dell'incrocio fra rivali della tappa 1 e dei 3 contatti veri di F4.
2. **Alla boa i casi noti sono frequenti:** circa 1 barca su 6 che ha ceduto non gira entro 60 s (voce 92), 1 su 4 scende oltre 10 m sotto la boa (99 b), 1 su 20 va oltre 40 m di lato, e **più di 1 su 4 ha diritto allo spazio e cede lo stesso** (49 B). Tempo mediano del giro 36 s.
3. **Zig-zag anche nei sorpassi:** circa 1 barca su 5 in F3 e G3.

**Giuria:** coerente dove si è potuto guardare (c2 90 casi senza errori, c3 54 senza errori, di cui 25 con il cambio di precedenza nello stesso istante del contatto, c4 2 su 353). **Regola 17 (voce 100):** col giocatore superato da sottovento 31 contatti, nessuna colpa a te: sotto la soglia scritta, quindi secondo il criterio la voce 100 si chiude; fra rivali (F3s) non c'è stato nessun contatto vero, cioè non misurata.

**Tipi di contatto verificati per il Coach:** resta solo l'incrocio con la regola 10 (tappa 1). I contatti di G3 (regola 15 al rivale che supera da sottovento e tocca) sono coerenti ma non guardati a mano uno per uno.

**Resta per la tappa 3:** F6 partenza; F3 e F4 con contatti veri (barche messe da una lunghezza in su ma più convergenti); c5 con più casi.

## Tappa 3: criteri scritti prima di misurare (30 novembre 2026, via di Ale)

Gioco della 1.3.91 (voce 108: il rivale in colpa si stacca). Stesso comando (`--tappa 3`), modulo nuovo `tests/banco_tappa3.py`. Semi nuovi: **20001-21200 per guardare, 21201-22400 per la conferma**. Tre famiglie, una per resto del seme diviso 3, 400 scene ciascuna per gruppo.

- **F6 partenza** (nuova): 3 rivali nella fase prima del via, a −45…−20 s, messi 8-40 m sotto la linea con posti di partenza (`startX`) vicini fra loro (scarto 0-8 m: vanno ad aspettare nello stesso punto), mure e prue sorteggiate, guida dei rivali vera (avvicinamento, attesa, partenza); la scena dura fino a 15 s dopo il via. Si misura: contatti prima e dopo il via, colpa e regola, **coppie incollate** (scafi sotto 0,5 m per più di 10 s dopo un contatto, come la voce 108), fuori linea, barche partite entro 15 s.
- **F3c sorpasso convergente**: come F3 della tappa 2 ma la barca dietro punta 5-20° verso quella davanti (sopravento o sottovento), così i contatti ci sono; pulita: B dietro 6-10 m sulla stessa linea e A al 50-70%, colpa attesa a B (regola 12).
- **F4c virata davanti convergente**: come F4 ma B a 4,5-12 m e con la prua 10-25° verso il punto in cui A finirà la virata; pulita: B dietro sulla stessa linea a 4,5-10 m, colpa attesa ad A (13 o 15).
- **c5** anche per F4c (specchio sulle mure a sinistra), oltre che per F3c; c4 per tutte.

**Criteri della tappa 3 (soglie nostre, fisse da ora):**
- *T1 lo strumento vede:* in ogni gruppo almeno 20 contatti prima del via in F6 e almeno 10 contatti veri (dopo il primo secondo) in F3c e in F4c; c5 almeno 20 casi sui due gruppi insieme, altrimenti «misurato poco».
- *Giuria:* c1 0 falliti; c4 e c5 al massimo 5% falliti; nelle scene pulite di F3c e F4c colpa e regola attese in almeno 9 contatti su 10.
- *Partenza (F6, nuova):* coppie incollate con un rivale in colpa al massimo il 10% dei contatti prima del via (la 1.3.91 sulle regate intere: 13 su 621); le altre misure di F6 si riportano.
- *T2* 50 scene rifatte uguali al byte; *T5* gioco invariato.
- Ogni problema trovato diventa una voce della lista, non si corregge qui.

## Esito della tappa 3 (30 novembre 2026, Opus)

Giri «Misura» sulla 1.3.91 (Chromium): 46395740708 guardia 20001-21200, 46395755758 conferma 21201-22400, 46395798421 ripetizione 20001-20050 (**50 su 50 uguali al byte**). Nessun errore di pagina. Correzione del lettore dichiarata dopo aver visto la guardia: **c5 vale solo con le stesse mure**; con la regola 10 lo specchio scambia le mure e quindi chi deve cedere, e la colpa che passa all'altra barca è giusta (6 e 9 casi, contati a parte).

| | guardia | conferma |
| --- | --- | --- |
| F6: contatti prima del via / dopo il via | 137 / 124 | 125 / 143 |
| F6: regole prima del via (10, 11, 13, 15, 16) | 13, 28, 37, 54, 5 | 16, 31, 30, 44, 4 |
| F6: coppie incollate (rivale in colpa) | **8** (5,8%) | **9** (7,2%) |
| F6: staccate a 0,5 m, mediana / 90% | 4,2 / 7,4 s | 4,2 / 8,6 s |
| F6: fuori linea / partite entro 15 s, su 1200 barche | 144 / 1038 | 170 / 1018 |
| F3c / F4c contatti veri | 8 / 7 | 6 / 9 |
| c4 / c5 (stesse mure) / c2 / c1 (casi, falliti) | 15/0, 5/0, 9/0, 0 | 14/0, 3/0, 10/0, 1/0 |
| zig-zag in F3c (barche su 800) | 187 | 149 |

**Criteri.** T1 sì per F6; **non passa per F3c e F4c** (6-9 contatti veri contro 10): anche puntate una verso l'altra, le barche guidate dai rivali quasi non si toccano. Buon segno per la guida, ma la giuria nei sorpassi e nelle virate resta misurata poco. Giuria: c4 0 falliti su 29, c5 0 su 8 (sotto i 20 casi: **misurato poco**), c1 1 caso; nelle scene pulite nessun contatto, quindi non misurate. **Partenza: sì** (coppie incollate 5,8% e 7,2%, soglia 10%). T2 sì, T5 sì.

**Problemi trovati (veri, da guardare):**
1. **Prima del via la regola più usata è la 15, poi la 13** (91 e 67 contatti su 262): barche che cambiano mure o virano nella zona d'attesa addosso a un'altra. La 13 (chi vira tiene lontano) dice che i rivali virano troppo vicino agli altri mentre aspettano.
2. **Circa 1 barca su 7 non è partita entro 15 s dal via** (162 e 182 su 1200), compresa quella che torna indietro dopo una partenza anticipata.
3. **Zig-zag frequente nei sorpassi convergenti** (circa 1 barca su 5): lo stesso difetto della voce 104, già unito alla 114.

**Tipi di contatto verificati per la domanda del Coach:** incrocio con la regola 10 (tappa 1); coerenza al passo (c4) su tutte le famiglie. Restano poco misurati sorpasso (12) e virata (13) fra rivali.
