# Voce 114, le boe a stati (fermata 1, 8 dicembre 2026)

*Ale: «Scrivi pure» (8 dic); **via alla proposta e 49 B chiusa (8 dic, «Sì»)**. Questa è solo la proposta: niente codice nel gioco finché Ale non dà il via. Gioco alla 1.4.15. Le misure da cui parte sono in fondo a `PROPOSTA-VOCE-114.md` («Misura prima della proposta delle boe» e «Le stesse cose nelle regate registrate»).*

## Da dove si parte

**Le misure dell'8 dic** (450 regate lunghe simulate, giro 48044820766; 87 regate registrate):

| | prima del via | alla boa (entro 40 m) | acqua libera |
| --- | --- | --- | --- |
| contatti per regata, simulate | 0,38 | **0,06** (25 in tutto, 16 col pilota) | 0,04 |
| contatti per regata, registrate dalla 1.3.84 | 3,50 | **0,21** | 0,36 (con la linea) |
| zig-zag di rotta per regata, simulate | 1,48 | **1,04** (467) | 1,00 (452) |
| coppie incollate per regata, simulate | 0,55 | 0,22 | 0,82 |
| giri della boa, simulate | — | mediana 20,1 s; **23 su 1799 oltre 60 s** (1,3%) | — |

**Cosa dicono, in ordine di peso:**

1. **Alla boa i contatti sono già pochi.** Uno ogni 17 regate simulate, uno ogni 5 regate giocate; quasi tutti col giocatore. Non sono il problema principale.
2. **Lo zig-zag alla boa sì.** Dopo i primi 30 s, quasi la metà degli zig-zag (467 su 1011) avviene entro 40 m da una boa, dove le barche passano una piccola parte del tempo (quanta, si misura al passo 0). La causa vista il 7 dic in due casi rifatti alla moviola: la barca vuole virare per la boa, una rivale con la precedenza è a 15 m, e la guida passa a ogni istante da «cedo» a «non cedo». Dalla 1.4.10 la memoria che ha tolto lo zig-zag in acqua libera **è spenta entro 40 m dalla boa**, perché accesa lì rompeva lo scenario 5 di `collaudo_avversari1b` (tre rivali insieme alla boa).
3. **Qualche giro lento.** 1,3% dei giri oltre 60 s nelle regate; nel banco circa 1 barca su 6 che cede alla boa non gira entro 60 s (voce 92). Lo scenario 5 è rosso in Firefox (8 su 10), noto dal 6 dic: **criterio della 114, tornare verdi**.
4. **La regola 18 nella guida non serve ancora.** Il criterio Z7 della 49 B (24 nov) era: «si fa se nelle regate di Ale e Lucio c'è almeno un contatto ogni cinque regate alla boa in cui il rivale doveva lo spazio». Nelle 33 regate registrate dalla 1.3.49 con le boe si aprono 133 debiti di spazio e **nessun contatto avviene con un debito aperto**. Consiglio: la 49 B resta fuori anche da qui (decide Ale).

## Il modello più semplice plausibile

Uno stato **BOA** per ogni rivale, come ARRIVO, ATTESA e AVVICINAMENTO della partenza (1.4.13). Ci si entra a 40 m dalla boa verso cui si va; si esce quando la boa è girata (cambio di tratto) e la barca ne è a 40 m, o dopo 15 s dal giro. Il nome dello stato c'è già (`b.st114 = "boa"`, 1.4.9): oggi è solo scritto, non cambia la guida.

Dentro lo stato BOA cambia una cosa sola, **come si cede a una barca che va alla stessa boa**:

- **oggi:** a ogni passo si rifà la previsione, si decide chi cede e si sceglie uno scarto di 15°, 28°, 45° o 60° da una parte o dall'altra; senza memoria.
- **proposta:** chi deve cedere **tiene la rotta per la boa e rallenta** (vela lasca, come chi cede in ATTESA dalla 1.4.13, `frena114`), finché l'altra è passata: ha girato la boa, o la distanza fra le due cresce da 2 s, o sono passati T_BOA s. La decisione «cedo a X» si prende all'ingresso e non si rifà dentro la cessione. Solo se la distanza prevista scende sotto D_EMERG (1 lunghezza) usa lo scarto di oggi, una volta.

Fuori dallo stato BOA tutto resta com'è nella 1.4.15. Chi ha la precedenza, e per quale regola, si decide come oggi (10-13, 15-16); la 18 continua a decidere solo colpa e semaforo.

**Perché rallentare invece di scartare:** lo scarto vicino alla boa fa uscire la barca dalla sua rotta per la boa, e appena l'altra si allontana un poco la guida la riporta dentro: è lo zig-zag. Rallentare lascia la prua dov'è, e la barca riparte sulla stessa rotta. In partenza la stessa idea (chi cede in ATTESA rallenta) è entrata nella 1.4.13, dentro la macchina a stati che ha tolto il 57% dei contatti prima del via dei principianti (quanto sia merito del solo «rallenta» non è stato misurato). Il «frena e passa dietro» alla boa è un'**ipotesi nostra**: lo chiediamo al velista (domanda B13 in `DOMANDE-AL-VELISTA.md`), la sua risposta vale come una fonte.

**Costanti nuove** (ipotesi di Claude, due estremi come dal 2 dic):

| Costante | Principiante | Esperto | Perché |
| --- | --- | --- | --- |
| T_BOA, durata massima della cessione rallentando | 12 s | 8 s | un giro della boa dura 20 s in mediana: la cessione non deve durare più di mezzo giro; l'esperto riparte prima |
| D_EMERG, distanza prevista sotto cui si scarta | 1 lunghezza | 1 lunghezza | come nella 114 (§3) |

## Passi

0. **Sonda, senza cambiare niente in acqua** (mezza giornata). (a) Nella misura delle regate intere, il tempo passato da ogni rivale in ogni zona, per avere gli zig-zag al minuto e non solo per regata. (b) Dieci zig-zag alla boa scelti a caso (seme fisso), rifatti con `traccia_114.py`: di ognuno, lo stato della guida e se la barca cedeva. **Se in meno di 6 su 10 la causa è il «cedo / non cedo» con una barca diretta alla stessa boa, mi fermo e lo dico** invece di provare il modello.
1. **Lo stato BOA col «rallenta»**, sotto un interruttore spento di partenza (`V114B`), una giornata. Una sola variante, più una seconda solo se la prima non passa BZ1 per poco: T_BOA 8/5 s. Le due si dichiarano ora, prima di misurare.

Superato il tempo, mi fermo e decide Ale.

## Criteri (soglie di Claude, scritte ora; base: la 1.4.15 sugli stessi semi)

| # | Cosa | Soglia |
| --- | --- | --- |
| BZ0 | il metro vede: zig-zag alla boa sulla base | almeno 100 (oggi 467: sì) |
| BZ1 | zig-zag di rotta alla boa, regate intere | **almeno −50%** |
| BZ2 | contatti alla boa, regate intere | al più la base +20% (25 → 30) |
| BZ3 | contatti nel banco F5 (boa con 2-3 barche), 600 scene | al più la base +5% e un contatto |
| BZ4 | giri della boa oltre 60 s, regate intere | non più della base (23); oltre 120 s non più della base (1) |
| BZ5 | mediana del giro della boa | ±10% (20,1 s) |
| BZ6 | coppie incollate alla boa | al più +20% (101 → 121) |
| BZ7 | prima del via, primi 30 s, acqua libera: contatti e zig-zag | ±5% (lo stato vale solo alla boa) |
| BZ8 | arrivo mediano dei rivali; non arrivati | ±1%; al più +5% |
| K | `avversari1b` scenario 5, Chromium e Firefox | **10 su 10** (oggi Firefox 8 su 10) |
| K2 | `avversari_deriva` (caso 83 noto), `giri_avversari`, `collaudo_boa`, `collaudo_giro_boa`, `regola18`, `triangolo` | verdi o noti, in Chromium e Firefox |
| S | la Scuola | non peggiora (regola di Ale) |

Il metro dello zig-zag è quello della sola traiettoria (7 dic): non guarda `cedeA`, quindi non sparisce perché la guida smette di cambiare idea. Rallentare toglie zig-zag anche perché la barca gira meno: per questo BZ4, BZ5 e BZ8 controllano che le barche non restino ferme alla boa.

**Semi** (controllati: mai usati): regate intere di guardia 32001-32150 (la base è già misurata, giro 48044820766), di conferma 32151-32300; banco F5 di guardia 61001-64600, di conferma 64601-68200 (`--tappa 2 --fam F5`, 600 scene ciascuno). Le soglie valgono sui semi di conferma; quello che passa solo sulla guardia non entra.

## Rischi

- **Code alla boa:** chi rallenta si fa raggiungere da chi arriva dietro, anche dal giocatore. Si guardano i contatti di colpa del giocatore alla boa (dentro BZ2) e le coppie (BZ6).
- **Barche ferme vicino alla boa** (come nella voce 92): BZ4 e lo scenario 5.
- **Il pilota non è un giocatore:** gira largo e stretto in modo diverso da Ale e Lucio. Dopo l'entrata servono 4-6 regate intere giocate (allenamento, bastone, rivali esperti) per rifare il confronto delle registrazioni.

## Cosa resta fuori (dichiarato)

La regola 18 nella guida (49 B, vedi sopra); chi ha la precedenza che scansa all'ultimo (105 A); prendere lo spazio all'interno; la boa di partenza e quella d'arrivo. Dopo le boe: la parte B della 167 (aggressività tattica), poi la 166.

## Cosa serve da Ale

1. Il via (o le correzioni) a questa proposta.
2. Decidere se la 49 B si chiude (nessun contatto con un debito di spazio aperto in 33 regate registrate).
3. Quando c'è, portare la domanda B13 al velista.

## Passo 0, misurato (8 dic 2026)

Giro 48052346652: le stesse 450 regate della base (semi 32001-32150, Chromium, 0 errori), con la sonda in `misura_boe_114.py`; le regate sono identiche al bit a quelle del giro 48044820766 (righe dei giri delle boe uguali). Lettore: `leggi_boe_114.py`.

**(a) Zig-zag al minuto**, sul tempo passato dai rivali in ogni zona:

| zona | minuti dei rivali | zig-zag | al minuto |
| --- | --- | --- | --- |
| prima del via | 1350 | 666 | 0,49 |
| primi 30 s | 675 | 865 | 1,28 |
| boa (40 m) | 1177 | 467 | **0,40** |
| linea | 429 | 92 | 0,21 |
| acqua libera | 11290 | 452 | **0,04** |

Alla boa lo zig-zag è **10 volte più fitto** che in acqua libera, quasi come prima del via.

**(b) Le cause** (classi scritte nello strumento prima di lanciarlo): degli zig-zag alla boa, **C1 (il «cedo / non cedo» con una barca diretta alla stessa boa) 362 su 467, 78%**; C2 (lo stesso con una barca d'altro tratto, quasi sempre una che ha appena girato o sta per girare) 73, 16%; C3 (cede acceso fisso) 12; C4 (guida di base) 20. Nel 76% dei casi la guida era già nello stato «boa».

**10 casi scelti a caso (seme 114), letti uno per uno:** 6 sono chiaramente C1 (la barca passa da «cedo» a «non cedo» con una barca a 5-15 m diretta alla stessa boa e la prua va di qua e di là); 2 lo sono in parte (il «cede» si accende solo per 1-2 s, con l'altra a 20-23 m); 2 no (una barca che gira la boa largo, con una virata e un'orzata del giro, classificata C1 per un «cede» acceso un istante). Due dei sei sono lo stesso episodio, 3 s dopo. **La soglia del passo 0 (almeno 6 su 10) è raggiunta, al limite.**

**Due cose che non sapevamo** (contate sulle tracce a 2 campioni al secondo, quindi per difetto):
- **l'altra barca è spesso il pilota, cioè il giocatore:** in 171 dei 362 casi C1 la barca cede, almeno per un momento, al pilota; in 240 a un rivale (alcuni a tutti e due);
- **in 73 casi C1 su 362 (20%) le due barche cedono ciascuna all'altra nello stesso momento.** Le due guide non sono d'accordo su chi ha la precedenza (probabilmente perché una giudica con le regole 15-16 e l'altra con le 10-13, o per la memoria della 1.4.11; da verificare). Col modello proposto, se tutte e due rallentano restano ferme insieme: **rischio nuovo**, da controllare al passo 1 con BZ4, BZ5 e le coppie (BZ6).

## Cessioni reciproche (8 dic; Ale: «fai prima il passo più breve e vai avanti»)

**Causa trovata leggendo il codice:** `chiCede(A, B)` giudica la regola 11 (chi è sopravento) dalla prua di A, e la 12 (chi è dietro) provando prima A. Con prue molto diverse, come alla boa fra chi arriva e chi riparte, la risposta cambia a seconda di chi chiede. La giuria chiede sempre nell'ordine «numero più basso prima» (`aggiornaPrecedenze`, contatti, semaforo); la guida dei rivali dal proprio punto di vista (`cedeAvv1b`). Così due barche possono cedere ciascuna all'altra, e un rivale può decidere diversamente dalla giuria. Su 2 semi di prova si vedono anche altre due fonti: la memoria della 1.4.11 rimasta accesa quando la precedenza è passata all'altra, e casi in cui la regola di base dice una cosa e la barca ne fa un'altra (15-16 o altro, da contare).

**Correzione** (difetto chiaro, senza proposta; `sperimentale/voce-114/canonico.patch`, interruttore `V114C`): la guida chiede chi cede nello stesso ordine della giuria. La giuria non cambia. Misura: `misura_boe_114.py` con le righe REC (ogni episodio di cessione reciproca: memoria, regole di base dai due lati, zona).

**Criteri** (soglie di Claude, scritte prima di misurare; base: 1.4.15 sugli stessi semi):

| # | Cosa | Soglia |
| --- | --- | --- |
| CR0 | il metro vede: episodi di cessione reciproca sulla base | almeno 100 |
| CR1 | episodi di cessione reciproca, tutte le zone | almeno −30% |
| CR2 | zig-zag alla boa | non oltre +5% |
| CR3 | contatti per zona (prima del via, primi 30 s, boa, acqua libera) | non oltre +5% e un contatto |
| CR4 | giri della boa oltre 60 s; mediana del giro | non più della base; ±10% |
| CR5 | zig-zag prima del via e nei primi 30 s; non arrivati | ±5%; non oltre +5% |
| K | `avversari1b`, `avversari_deriva` (caso 83 noto), `giri_avversari`, `regola18`, `regole_15_16`, Chromium e Firefox | verdi o noti |

Semi: guardia 32001-32150, conferma 32151-32300 (mai usati). Passa solo se passa sui semi di conferma.

### Esito delle cessioni reciproche (8 dic)

Giri in `sperimentale/voce-114/giri_B.txt`; confronto `confronta_boe.py`. Gioco com'è dai riferimenti `tests/misure-salvate/v1.4.15/regateboe-*` (stesse regate, al bit).

| | guardia (32001-32150) | conferma (32151-32300) |
| --- | --- | --- |
| **canonico** (solo l'ordine della giuria): episodi | 1025 → 1031 (**CR1 no**) | 1147 → 1149 (**CR1 no**) |
| …di cui con le regole di base diverse dai due lati | 27 → 4 | 40 → 4 |
| …contatti alla boa; giri oltre 60 s | 25 → 28 (CR3 no); 23 → 26 (CR4 no) | 31 → 28; 23 → 20 |
| **canonico-m** (in più la memoria della 1.4.11 si cancella se l'altra mi cede): episodi | 1025 → 292 (−72%, sì) | 1147 → 362 (−68%, sì) |
| …zig-zag alla boa | 467 → 514 (+10%, CR2 no) | 552 → 454 (−18%, sì) |
| …contatti alla boa | 25 → 34 (CR3 no) | 31 → 19 (sì) |
| …zig-zag in acqua libera (non è un criterio) | 452 → 495 (+10%) | 443 → 503 (+14%) |

L'85% delle cessioni reciproche viene dalla memoria della 1.4.11 (una barca lontana dalla sua boa continua a cedere, l'altra decide da capo e cede anche lei), non dall'ordine delle regole. **canonico** fa quello che deve (le risposte diverse dai due lati spariscono) ma da sola non cambia il totale: non entra. **canonico-m** passa tutto sui semi di conferma e non passa sui semi di guardia; alla boa i due gruppi vanno in direzioni opposte (con 20-35 contatti è il caso), mentre lo zig-zag in acqua libera cresce su tutti e due. Collaudi di **canonico** (giri 48055717263, 48055731798): Scuola non più identica al bit a v1.4.15 (`regola18` Z1, `regole_15_16` R3: atteso, cambia la guida), `giri_avversari` G12 in Firefox 166 su 167 (lo stesso difetto noto, prima 151 su 152); nessun difetto nuovo. Per **canonico-m** i collaudi non sono stati lanciati.

## Passo 1, misurato (8 dic): non entra

Patch `boa1.patch` (stato BOA sopra canonico). Scelte dichiarate prima di misurare: lo stato vale solo nell'avvicinamento (entro 40 m dalla boa da girare, dopo i primi 30 s), con l'altra barca diretta alla stessa boa; una cessione finita non ricomincia con la stessa barca prima del giro. Giri 48059858929 (guardia), 48059875138 (conferma).

| # | guardia | conferma |
| --- | --- | --- |
| **BZ1** zig-zag alla boa, −50% | 467 → 343 (**−27%, no**) | 552 → 401 (**−27%, no**) |
| BZ2 contatti alla boa, +20% | 25 → 36 (no) | 31 → 29 (sì) |
| BZ4 giri oltre 60 s / 120 s | 23 → 26 (no) / 1 → 1 | 23 → 15 / 0 → 0 (sì) |
| BZ5 mediana del giro | 20,1 → 20,2 s (sì) | 20,4 → 20,4 s (sì) |
| BZ6 coppie alla boa | 101 → 89 (sì) | 92 → 98 (sì) |
| BZ7 contatti e zig-zag fuori dalla boa, ±5% | acqua libera −11% e −14%, zig-zag primi 30 s −8% (no) | contatti in acqua libera −18%, zig-zag +5,2% (no) |
| BZ8 non arrivati | 486 → 432 (sì) | 475 → 474 (sì) |
| cessioni reciproche alla boa | 238 → 330 | 262 → 367 |

BZ8 dice solo i non arrivati: **l'arrivo mediano dei rivali lo strumento non lo registra** (errore mio, visto dopo il lancio). BZ3 (banco F5) e i collaudi K non sono stati lanciati: BZ1 non passa già.

**Cosa dice:** il «rallenta» toglie un quarto degli zig-zag alla boa, sempre lo stesso quarto su tutti e due i gruppi di semi, non la metà. Gli zig-zag che restano sono ancora per il 67-70% «cedo / non cedo» (C1), quasi tutti nello stato BOA: la frenata finisce presto (dopo T_BOA, quando la distanza cresce, o per l'uscita d'emergenza a meno di una lunghezza prevista, frequente alla boa dove le barche stanno a 5-10 m) e dopo si torna alla guida di prima. E come temuto le cessioni reciproche alla boa crescono (+39%, +40%): chi frena tiene il «cedo» fisso mentre l'altra decide da capo. La seconda variante dichiarata (T_BOA 8/5 s) era solo per un mancato di poco: non la provo. **Il gioco resta alla 1.4.15.** Decide Ale.

## Proposta nuova (18 dicembre 2026; fermata 1, nessun codice)

**Cosa ha insegnato il passo 1:** il «rallenta» toglieva un quarto degli zig-zag, sempre lo stesso quarto. Quelli rimasti erano ancora «cedo / non cedo» dentro lo stato BOA, per due ragioni: la cessione finiva presto (T_BOA, la distanza che cresce, l'uscita d'emergenza a 5-10 m, frequente alla boa) e dopo si tornava a decidere da capo a ogni passo; e chi frenava teneva il «cedo» mentre l'altra decideva da sola, così le cessioni reciproche crescevano (+40%).

**Il modello nuovo, una cosa sola: alla boa la decisione si prende una volta e vale per tutte e due le barche.**
1. **Una decisione per coppia, non per barca:** entrando entro 40 m dalla stessa boa, la coppia ha un solo «chi cede», preso con l'ordine della giuria (come la correzione «canonico» dell'8 dic) e scritto nella coppia; tutte e due lo leggono. Le cessioni reciproche spariscono per costruzione.
2. **La decisione resta finché una delle due ha girato la boa**, o finché la distanza supera i 25 m (ipotesi nostra: oltre la zona di tre lunghezze). Non scade dopo un tempo fisso.
3. **Chi cede passa dietro invece di frenare:** punta a un punto 1,5 lunghezze dietro la poppa dell'altra (ipotesi nostra), con la rotta di oggi per arrivarci, e torna alla rotta per la boa quando l'altra ha girato. Rallenta solo se quel punto è più vicino di una lunghezza. Lo scarto d'emergenza di oggi resta solo sotto una lunghezza di distanza prevista, e anche allora la decisione non cambia.

**Costanti nuove (ipotesi nostre):** D_FINE 25 m; dietro di 1,5 lunghezze; nessuna differenza fra principiante ed esperto alla prima prova (l'esperto più deciso si prova dopo, se serve).

**Criteri:** gli stessi BZ0-BZ8, K, K2 e S di sopra, con due cambi dichiarati prima di misurare:
- **la base è il gioco alla 1.4.46** (dalla 1.4.15 sono cambiati la boa di disimpegno, il cancello, la seconda bolina e il lato più ventoso), rimisurata sugli stessi semi;
- **in più CR, le cessioni reciproche alla boa:** almeno −80% (per costruzione dovrebbero sparire; quelle che restano dicono dove la coppia non è riconosciuta);
- e lo strumento registra anche l'arrivo mediano dei rivali (BZ8 l'8 dic non lo aveva).

**Semi** (mai usati): regate intere di guardia 114001-114150, conferma 114151-114300; banco F5 di guardia 68201-71800, conferma 71801-75400. Passa solo se passa sui semi di conferma.

**Rischi:** chi passa dietro con barche di velocità molto diversa può allungare il giro della boa (BZ4, BZ5); una terza barca che arriva cambia le coppie mentre la decisione è presa (le coppie con una terza barca entro 10 m si contano a parte); la guida dei rivali che passa dietro alla boa deve restare dentro la regola 18 vista dalla giuria (K2 `regola18`).

**Modello:** Opus. **Via di Ale: 19 dic («Ok via 114»).**

## Prove di sviluppo della proposta nuova (19 dicembre 2026)

Semi di sviluppo 31001-31050 (150 regate), scelti per non toccare quelli di guardia e conferma. Base: il gioco alla 1.4.48-1.4.50 (la guida dei rivali è la stessa), non la 1.4.46 scritta sopra: la 114 si tara sulla giuria nuova. Strumento corretto durante la prova: un pezzo era caduto scrivendo e il giro restava verde con 20 regate in meno; ora cade il giro, e `confronta_boe.py` rifiuta due liste di regate diverse.

| Variante | zig-zag alla boa | contatti alla boa | giri oltre 60 s | cessioni reciproche |
| --- | --- | --- | --- | --- |
| soglie | −50% | +20% | non di più | −80% |
| **boa2**, come scritta (130 regate comuni, giro 50446689272) | 213 → 128 (−40%) | 10 → 20 | 4 → 15 | 76 → 41 |
| **b**: si ridecide se una vira; chi rallenta non scende sotto 1,2 m/s; niente «dietro» se gira oltre 45° | 258 → 182 (−29%) | 14 → 17 | 5 → 8 | 88 → 74 |
| **c**: solo la decisione unica, scarto di oggi | 258 → 245 (−5%) | 14 → 11 | 5 → 20 | 88 → 70 |
| **d**: come b, e chi è più vicino alla boa non passa dietro | 258 → 222 (−14%) | 14 → 21 | 5 → 13 | 88 → 95 |
| **a**: come b, senza il limite dei 45° | 258 → 205 (−21%) | 14 → 34 | 5 → 31 | 88 → 100 |

(a, b, c, d: giri 50447544689, 50447547541, 50447550659, 50447553754; della a ho unito io i pezzi, GitHub non era riuscito a salvare l'allegato finale.)

**Cosa si è visto, scena per scena** (`traccia_boe.py`, cinque contatti) **e contando gli zig-zag rimasti:**
1. la decisione restava anche dopo una virata, quando la regola è un'altra;
2. chi rallentava si piantava alla boa (0,2-1 m/s) e chi arrivava lo urtava;
3. la decisione unica toglie davvero il «cedo / non cedo» (classe C1, da 207 a 57 nella b), ma nascono zig-zag con la barca che cede sempre e cambia lato di scarto (C3, da 8 a 70);
4. le cessioni reciproche rimaste vengono per 62 su 74 dalla memoria della 1.4.11, e metà sono con una barca che ha appena girato, che la coppia non vedeva;
5. **errore mio nelle prove a, b, c, d:** quando non si passa dietro, la barca scartava anche con l'altra lontana. I loro numeri valgono come diagnosi, non come giudizio sull'idea.

**Varianti e-h** (tutte con: coppia anche con chi ha appena girato, la memoria della 1.4.11 non vale dentro la coppia, il lato dello scarto si tiene, si comincia a cedere sotto 2 lunghezze previste e si smette sopra 3): **e** passa dietro; **f** come e, con la prua tenuta 2 s; **g** senza passare dietro; **h** come g, con la prua tenuta 2 s. **Se nessuna arriva alle soglie sui semi di sviluppo mi fermo e riporto**, senza usare i semi di guardia.

### Esito delle varianti e-h: nessuna passa, mi fermo (19 dic)

| | soglia | e | f | g | h |
| --- | --- | --- | --- | --- | --- |
| zig-zag alla boa (258) | −50% | 163, −37% | 146, −43% | 133, −48% | **97, −62%** |
| **contatti alla boa (14)** | al più 16 | **43** | **41** | **35** | **34** |
| giri oltre 60 s (5) | 5 | 4 | 5 | 8 | 8 |
| cessioni reciproche (88) | −80% | 30, −66% | 22, −75% | 15, −83% | 19, −78% |
| contatti in acqua libera (4) | ±5% | 8 | 10 | 7 | 10 |
| zig-zag in acqua libera (178) | ±5% | 144 | 172 | 156 | 175 |
| arrivo mediano dei rivali | ±1% | +0,9% | +0,7% | +0,4% | +1,0% (appena fuori) |
| non arrivati (143) | +5% | 143 | 138 | 145 | 134 |

(Giri 50448956006, 50448958417, 50448961210, 50448963691. Prima del via e nei primi 30 s identico; coppie e mediana del giro dentro.) Semi di guardia e conferma **non usati**; banco F5 e collaudi K non lanciati. **Il gioco non cambia.**

**Cosa dice:** la decisione unica, la coppia con chi ha appena girato e la prua tenuta fanno quello che devono: meno zig-zag e molte meno cessioni reciproche. Ma i contatti più che raddoppiano in tutte e quattro. Nella h sono 34: 25 fra barche dello stesso tratto, 16 fra rivali e 18 col giocatore (il pilota). In almeno due delle sei scene guardate (31001 e 31038) le barche arrivano quasi parallele e si stringono: chi cede tiene il suo lato, il lato non libera, e nessuno rallenta. **Lo zig-zag di oggi, in quei casi, evitava l'urto.**

**Prossima prova, se Ale vuole (ipotesi, non misurata):** dalla h, quando nessuno scarto dal lato scelto lascia 2 lunghezze, chi cede rallenta senza piantarsi (mai sotto 1,2 m/s) finché l'altra è avanti, e può cambiare lato una volta sola se sta per urtare. Una variante sola, stessi semi di sviluppo e stesse soglie; se i contatti restano oltre 16, la voce si chiude così e la guida alla boa resta quella di oggi.

### Ultima prova, variante i: non passa, la parte delle boe si chiude (19 dic; via di Ale: «Si fai la prova»)

Dalla h: quando nessuno scarto dal lato tenuto lascia 2 lunghezze e l'altra è avanti o di fianco, chi cede rallenta (non lasca più sotto 1,2 m/s); se passerebbe a meno di una lunghezza può cambiare lato una volta. Patch `boa5i.patch`, giro 50451959473, stessi semi 31001-31050, base identica a quella delle altre.

| | base | i | soglia | |
| --- | --- | --- | --- | --- |
| zig-zag alla boa | 258 | 115 (−55%) | −50% | sì |
| **contatti alla boa** | 14 | **25** | al più 16 | **no** |
| **giri oltre 60 s** | 5 | **12** | 5 | **no** |
| cessioni reciproche | 88 | 17 (−81%) | −80% | sì |
| contatti / zig-zag in acqua libera | 4 / 178 | 6 / 139 | ±5% | no / no (−22%, in meglio) |
| coppie alla boa; mediana del giro; arrivo mediano; non arrivati | 74; 17,5 s; 1050,0 s; 143 | 56; 17,5 s; 1054,2 s; 144 | | sì |

Rallentare aiuta (contatti 34 → 25 rispetto alla h) ma non basta. In una delle due scene riguardate (31001) chi cede non rallenta affatto: la previsione è in linea retta e dice «passi», mentre l'altra sta per piegare attorno alla boa. **Ipotesi, non misurata:** per riaprire la voce servirebbe una previsione che conosca la curva del giro, per tutte e due le barche. **Il gioco non cambia**; semi di guardia e conferma mai usati, restano buoni.
