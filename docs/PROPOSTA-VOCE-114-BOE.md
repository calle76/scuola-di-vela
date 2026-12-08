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
