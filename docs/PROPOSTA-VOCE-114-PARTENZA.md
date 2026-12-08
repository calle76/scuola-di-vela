# Voce 114, la partenza a stati (fermata 1, 7 dicembre 2026, notte)

*Via di Ale (7 dic, notte): «vai avanti; se i tocchi non si possono abbassare per gli esperti inutile insistere» (`DECISIONI.md`): P1 e P1b degli esperti si misurano e si riportano, ma non bocciano e non si fanno altre prove solo per loro.*

*Domanda di Ale (7 dic): «a parte le raffiche in partenza, il comportamento a stati come procede?». Via alla 114 già dato (5 dic: «si riprende dentro la 114, guida a stati»). Questa è solo la proposta: niente codice nel gioco finché Ale non la vede.*

## Da dove si parte

- **Quattro prove della 114 A (4-5 dic, `PROPOSTA-VOCE-114A.md`):** l'attesa a mure a dritta in una zona davanti al proprio posto (patch `v114e`) toglie il 73% degli zig-zag prima del via e il 92% della poppa veloce, e quasi dimezza i contatti dei principianti (−53%). **Non passa per gli esperti** (−18% contro −40% chiesto; P1b: più contatti dei principianti) **e fa partire meno rivali entro 15 s** (−3,4 punti contro −2 ammessi). La causa per gli esperti non è stata trovata: due ipotesi smentite.
- **Memoria in partenza (S1-S3, 7 dic):** prima del via la memoria toglie un quarto dei contatti e quasi metà degli zig-zag, ma tiene la barca nella manovra quando deve andare alla linea: due rivali non partono entro 60 s.
- **Regate di Ale del 7 dic (19:53 e 20:09, esperti):** 4 e 7 contatti prima del via; nella 20:09 la Grigia, sola sulla linea, quasi prua al vento, vira avanti e indietro a 0-2 nodi fino a 55 s dopo lo sparo. La misura dei «piantati» (sotto 0,2 m/s per 15 s di fila) non la vede, e `collaudo_partenze.py` (60 s) la lascia passare per 5 s.
- **Il vento è cambiato (1.4.12, voce 165):** prima del via le barche stavano in raffica il 61% del tempo, ora il 31%. Le misure della 114 A sono tutte col vento vecchio.

## Proposta: la partenza come macchina a stati

Ogni rivale, dall'apertura a 30 s dopo lo sparo, è in **uno stato solo**, scritto nella barca (`b.st`, già registrato dalla sonda della 1.4.9). Si cambia stato **solo per gli eventi della tabella**; ogni stato ha la sua guida e le sue regole per cedere.

| Stato | Cosa fa | Come cede | Si esce quando |
| --- | --- | --- | --- |
| **ARRIVO** (dall'apertura) | va alla propria zona d'attesa, senza poppa sopra V_ATT | come oggi (rotta), con la memoria della 1.4.11 | è dentro la zona → ATTESA; a −T_AVV → AVVICINAMENTO |
| **ATTESA** | come `v114e`: a dritta, piano, orzando per tenere la posizione | frena; se ferma poggia restando a dritta; memoria accesa | a −T_AVV → AVVICINAMENTO |
| **AVVICINAMENTO** | come oggi verso il punto vicino alla linea, a dritta | come oggi, **senza memoria** (la lezione di S1-S3) | la simulazione della partenza dice «vai» → LANCIO |
| **LANCIO** | come oggi: accelera per essere sulla linea allo sparo | come oggi, senza memoria | passa la linea dopo lo sparo → REGATA; è in anticipo → RIENTRO |
| **RIENTRO** | come oggi (rientro dopo l'anticipo) | come oggi | rientrata → LANCIO |
| **SBLOCCO** (nuovo) | poggia fino alla bolina larga a vela regolata e prende velocità, poi torna | come oggi | in AVVICINAMENTO, LANCIO o REGATA (fino a 60 s) sotto 1 nodo per più di T_SBL s → SBLOCCO; sopra 3 nodi → stato di prima |

**Perché così:** la parte che funzionava di ogni prova resta (attesa a dritta, memoria lontano dalla linea), quella che rompeva la partenza (la memoria nell'avvicinamento) si spegne con lo stato, e lo SBLOCCO toglie il caso della Grigia. Fuori dalla partenza la guida resta quella della 1.4.12.

**Costanti nuove** (due estremi, principiante ed esperto, come §3.1 della 114 A; ipotesi di Claude): `T_SBL` 8 s e 5 s; le altre sono quelle di `v114e`. **Prima prova per gli esperti (dichiarata ora, prima di misurare):** la zona d'attesa degli esperti profonda come quella dei principianti (4-9 lunghezze invece di 3-6). È la differenza fra i due gruppi non ancora provata.

## Passi

0. **Rimisurare la base col vento nuovo:** banco F6L e regate intere sulla 1.4.12, semi nuovi. **Scoperta scrivendo il passo 0:** il banco F6L della 114 A girava con la regata corta di `#collaudo`, quindi senza le raffiche della zona delle regate lunghe: le sue misure non vedevano né il vento vecchio né quello nuovo. Il banco ora ha `--lungo` (la regata lunga che gioca Ale) e `--campo on|off`; semi di guardia 29001-30200, di conferma 30201-31400 (mai usati). Se le raffiche sparse da sole hanno cambiato i contatti prima del via, i confronti partono da lì.
1. **SBLOCCO da solo** (piccolo, si misura da solo): il metro nuovo del rivale fermo (sotto 1 nodo per più di 20 s entro 60 s dallo sparo, anche se ogni tanto supera 1 nodo) e la correzione.
2. **La macchina a stati intera**, sotto un interruttore, due varianti per gli esperti (zona 3-6 e 4-9) nello stesso giro.

## Criteri (soglie di Claude, scritte ora; base: la 1.4.12 del passo 0)

Gli stessi della 114 A (§5: P1 −40% contatti prima del via per principianti ed esperti, P1b, P2 −60% zig-zag, P4 partite entro 15 s non oltre −2 punti, P5 anticipate, P6 `collaudo_partenze.py`, P7, R1 ±10%), più:

| # | Cosa | Soglia |
| --- | --- | --- |
| S1 | rivali fermi (metro nuovo del passo 1) nelle regate intere | almeno −80%, e nessuno oltre 45 s |
| S2 | il metro vede: sulla 1.4.12 almeno 20 casi in 450 regate | se no il metro va rifatto prima |
| S3 | memoria nelle regate dopo i primi 30 s | identica alla 1.4.12 (zig-zag in acqua libera e alle boe entro ±5%) |
| K | `collaudo_partenze.py`, `avversari1b`, `avversari_deriva` (caso 83 noto), `giri_avversari` | verdi in Chromium e Firefox |

**Una domanda per il velista (in `DOMANDE-AL-VELISTA.md`):** P1b chiede che gli esperti si tocchino meno dei principianti prima del via. In una flotta vera gli esperti stanno più vicini alla linea e più stretti: è davvero così? Se la risposta fosse «gli esperti si toccano quanto gli altri, ma partono meglio», P1b andrebbe cambiato con una decisione di Ale, prima di misurare.

**Semi:** da scegliere al passo 0, controllati mai usati. **Rischi:** stessi della 114 A (§6); in più lo SBLOCCO può far poggiare una barca addosso a una sottovento (si guardano i contatti di colpa del rivale nei 10 s dopo lo SBLOCCO).

## Passo 0, misurato (8 dic 2026)

Banco F6L con la regata lunga (`--lungo`), semi di guardia 29001-30200 (1200 scene, 4800 barche), Chromium, giro 47934452453; 1.4.11 contro 1.4.12 (raffiche su tutto il campo), nessun errore della pagina.

| | 1.4.11 | 1.4.12 (base) |
| --- | --- | --- |
| contatti prima del via, tutti | 1710 | 1545 (−10%) |
| principianti 3 / 5 rivali (a regata) | 0,57 / 2,56 | 0,53 / 2,45 |
| esperti 3 / 5 rivali (a regata) | 0,39 / 2,17 | 0,34 / 1,83 |
| zig-zag prima del via | 6082 | 5980 (−2%) |
| partite entro 15 s | 81,3% | 81,6% |
| anticipate | 14,2% | 13,7% |
| nodi mediani allo sparo, 3 / 5 rivali | 4,8-4,9 / 1,0-1,5 | 4,8-4,9 / 1,0-1,3 |

Le raffiche sparse tolgono un decimo dei contatti prima del via, più agli esperti (−14%) che ai principianti (−4%). **P1b ora è vero già nella base:** gli esperti si toccano meno dei principianti, con 3 e con 5 rivali. Da notare: **con 5 rivali la barca mediana allo sparo va a 1-1,3 nodi** e un rivale su quattro non parte entro 15 s; è la flotta ammassata sulla linea, la stessa delle partenze «disastrose» di Ale. La base dei criteri è la colonna 1.4.12.

## Passo 1, misurato (8 dic 2026): lo SBLOCCO non entra, il metro non vede il caso

Patch `sperimentale/voce-114-partenza/sblocco.patch` (T_SBL 8/5 s, sotto 1 nodo si conta, sopra 3 si esce, bolina larga a ai.up + 20°, solo dopo lo sparo: prima del via chi aspetta fermo vicino alla linea lo fa apposta, scelta dichiarata). Giri 47944105650 (regate intere, semi 31001-31150, 450 regate) e 47944124414 (F6L lungo, semi 29001-30200).

- **S2 non passa:** sulla 1.4.12 il metro FERMO60 (più di 20 s sotto 1 nodo nei primi 60 s dopo lo sparo) trova **0 casi in 450 regate** (soglia: almeno 20). Il metro misura davvero: con la soglia a 0 s, sul seme 31001, vede le barche al passaggio (1 s ciascuna). Il caso della Grigia (Ale, 7 dic 20:09) nelle regate simulate col pilota non si presenta.
- **Lo SBLOCCO quasi non scatta:** F6L identico salvo una barca (partite entro 15 s 3916 → 3917, anticipate 659 → 660); regate intere: contatti 427 → 428, non arrivati 499 → 505, arrivo mediano 604,0 s uguale.
- **Decisione (mia, dichiarata):** lo SBLOCCO non entra; un rimedio a un caso che non si riesce a riprodurre non si misura. Il caso della Grigia resta un'osservazione: se ricapitasse in una regata di Ale o Lucio, il file della regata dà il seme per riprodurlo. Si passa al passo 2, che attacca quello che il passo 0 ha visto davvero: la flotta ammassata sulla linea con 5 rivali (1-1,3 nodi allo sparo, un rivale su quattro non parte entro 15 s).

## Passo 2, misurato (8 dic 2026, notte, in autonomia): la macchina a stati

Patch `sperimentale/voce-114-partenza/stati-a.patch` e `stati-b.patch` (interruttore `V114S`; stati ARRIVO, ATTESA, AVVICINAMENTO, LANCIO, RIENTRO in `b.ps114`; attesa, frenata e costanti di `v114e` senza i posti secondo dove si nasce, che non servivano; memoria della 1.4.10-1.4.11 accesa solo in ARRIVO e ATTESA; frenata di chi cede solo in ATTESA). Variante a: zona degli esperti 3-6 lunghezze; b: 4-9 come i principianti. Base: la 1.4.12 dai riferimenti salvati `tests/misure-salvate/v1.4.12/` (i giri del passo 1). Giri in `giri.txt`.

**Prima misura (a e b), semi di guardia 29001-30200:** contatti prima del via −67% principianti, −55% esperti; zig-zag −71%; poppa veloce −82%; **ma partite entro 15 s 81,6% → 72,7% (a) e 70,4% (b), e il 29-31% delle barche allo sparo era oltre lo spillo** (1.4.12: 4,4%), in mediana 12 m fuori. Le varianti a e b quasi uguali; a un po' meglio sulle partenze: si va avanti con la a.

**Causa (sonda locale, 10 semi di guardia, traiettorie):** a −45 s la barca lascia la zona e va verso la linea a dritta con la prua fissa della bolina larga, a 6 nodi; con lo scarroccio e il vento locale fa circa 2 m di lato per ogni metro verso la linea (la zona era messa di lato per 1,4), arriva 10-35 m oltre lo spillo e lì aspetta ferma. **Correzione (`stati-c.patch`, una, dichiarata prima del giro):** dalla zona si va a dritta verso il punto d'attesa vicino alla linea, con la prua rifatta a ogni passo (al più il traverso), **solo se quel punto si prende su quelle mure** (più di ai.up + 4° dal vento); altrimenti l'avvicinamento di oggi, che sa fare i bordi (è quello che diceva la tabella). Prima prova scartata sulla sonda: puntare il punto ma tenendo sempre le mure a dritta (22 → 16 barche fuori su 42; con la c 6, la 1.4.12 5).

| criterio | soglia | guardia (29001-30200) | conferma (30201-31400, mai usati) | esito |
| --- | --- | --- | --- | --- |
| P1 principianti | −40% | 896 → 402 (−55%) | 907 → 393 (−57%) | sì |
| P1 esperti | −40% (non boccia, Ale) | 649 → 422 (−35%) | 658 → 459 (−30%) | no, riportato |
| P1b esperti meno dei principianti | sì (non boccia) | 422 > 402 | 459 > 393 | no, riportato |
| P2 zig-zag | −60% | 5980 → 2074 (−65%) | 5779 → 2194 (−62%) | sì |
| P3 contatti 13 e 15 in F6 | −30% | F6 parte a −45 s: la patch non agisce, identica al bit (12 semi, 4 scene) | — | **no, per costruzione** |
| P4 partite entro 15 s | non oltre −2 punti | 81,6 → 83,1% | 80,8 → 82,9% | sì |
| P5 anticipate (banco) | +3 punti al più | 13,7 → 13,1% | 14,4 → 13,1% | sì |
| P7 poppa sopra 4 nodi | −80% | −82% | −83% | sì |
| fuori dagli estremi allo sparo | riportato | 4,4 → 6,3% | 4,8 → 5,0% | — |
| nodi mediani allo sparo | riportato | 2,7 → 4,4 (5 rivali esperti 1,0 → 2,0; principianti 1,3 → 3,9) | 2,4 → 4,4 | — |

**Regate intere** (450, semi 31001-31150, guardia): contatti 427 → 423; **S3** zig-zag di rotta dopo 30 s 990 → 1035 (+4,5%, soglia ±5%: sì, al limite); **R1** −39,0 → −40,1 s (sì); non arrivati 499 → 514; arrivo mediano 604,6 → 602,1 s; errori 0. **Da notare: colpe del pilota 116 → 144**, quasi tutte per la regola 10 (14 → 40): i rivali ora arrivano alla linea mure a dritta, e il pilota automatico mure a sinistra li incrocia. Per il giocatore vero è la regola giusta (a dritta ha la precedenza), ma è un cambiamento che si sente: prima del via ci saranno più barche a dritta da cui stare lontano. Contatti fra 0 e 30 s 134 → 154 (+15%).

**Il problema del passo 0 (flotta ammassata con 5 rivali):** partite entro 15 s con 5 rivali 75,3 → 77,9% (conferma), nodi mediani allo sparo raddoppiati: migliora, non sparisce.

**Variante d (`stati-d.patch`: la c con la zona degli esperti 4-9, come chiedeva `DECISIONI.md` del 7 dic; la zona profonda era stata provata solo senza la correzione dello spillo).** Ale (8 dic notte) ha chiesto perché gli esperti «non bocciano»: è la lettura di Claude della sua frase del 7 dic, scritta in `DECISIONI.md`; con la d la domanda non serve più, perché gli esperti passano.

| criterio | soglia | guardia (29001-30200) | conferma (30201-31400) | esito |
| --- | --- | --- | --- | --- |
| P1 principianti | −40% | 896 → 402 (−55%) | 907 → 393 (−57%) | sì |
| P1 esperti | −40% | 649 → 368 (−43%) | 658 → 379 (−42%) | sì |
| P1b esperti meno dei principianti | sì | 368 < 402 | 379 < 393 | sì |
| P2 zig-zag | −60% | 5980 → 2391 (−60,0%) | 5779 → 2348 (**−59,4%**) | **no in conferma, di 0,6 punti** |
| P3 contatti 13 e 15 in F6 | −30% | invariati per costruzione | — | **no** |
| P4 partite entro 15 s | non oltre −2 punti | 81,6 → 83,9% | 80,8 → 83,9% | sì |
| P5 anticipate (banco) | +3 punti al più | 13,7 → 12,2% | 14,4 → 12,4% | sì |
| P7 poppa sopra 4 nodi | −80% | −80,2% | −81,2% | sì |
| fuori dagli estremi allo sparo | riportato | 4,4 → 4,4% | 4,8 → 4,1% | — |
| 5 rivali: partite entro 15 s | riportato | — | 75,3 → 79,7% | — |

**Regate intere della d** (450, semi 31001-31150): contatti 427 → 357 (−16%); colpe del pilota 116 → 111 (prima del via 68 → 51; dopo 30 s 9 → 22; regola 10 14 → 31); **S3** zig-zag di rotta dopo 30 s 990 → 963 (−2,7%, sì); **R1** −39,0 → −39,9 s (sì); non arrivati 499 → 529 (+6%); arrivo mediano 604,6 → 603,5 s; errori 0.

**Collaudi K con la c e con la d (giri mirati):** `avversari1b` e `avversari_deriva` verdi in Chromium e Firefox. `collaudo_partenze`: con la c rosso in Chromium per il criterio (1) (esperti con più richiami dei principianti) e per una Rossa che non parte entro 60 s con 60 s di preparazione; con la d resta solo il criterio (1): esperti 1,7% contro 0,0% e 10,0% contro 5,0%, tutti sotto i limiti del 20% e del 30%. È lo stesso difetto già noto in Firefox dalla 1.3.91 (`fallimenti_noti.txt`). `collaudo_giri_avversari` G12 rosso: **difetto vero della patch**: un rivale con un giro da scontare prima del via, nella zona d'attesa, teneva la vela lasca e, quasi fermo, non riusciva a poggiare per cominciare il giro. Correzione in `stati-e.patch` (la vela lasca della 114 non vale mentre si scontano i giri); nel banco F6L la e è identica alla d al bit (6 semi), regate intere e collaudi rifatti con la e (giri in `giri.txt`).

**Variante f (`stati-f.patch` = la d + «con giri da scontare non si aspetta»; la `stati-e` è tolta, la sua causa era sbagliata).** Il G12 rosso non veniva dalla vela lasca: sotto 0,6 m/s `giroAI` lascia la barca alla guida normale perché riparta, e prima del via, con la patch, la guida normale era l'attesa che la teneva ferma; il gioco ha già la regola «con un debito di giri non si aspetta fermi» (1.2.18) e la patch la scavalcava. Con la f: banco F6L identico alla d (non ha giri), regate intere stessi numeri della d; `collaudo_giri_avversari` verde in Chromium, **in Firefox G12 151 su 152**: un segmento a −45° dal vento e 0,46 m/s con variazione 0,0° nel primo secondo (la barca non gira né da una parte né dall'altra); con la d erano 147 su 153 e 169 su 172, tutti barche ferme a 52-60° (l'attesa). Sulla 1.4.12 senza patch lo stesso collaudo è verde (giro 47991638939). `P2` −59,4% accettato da Ale (8 dic, `DECISIONI.md`).

**Stato a fine notte:** la `stati-f` passa P1 (principianti ed esperti), P1b, P4, P5, P7, S3, R1 in guardia e conferma; P2 accettato; P3 non applicabile (F6 identica); K: `avversari1b` e `avversari_deriva` verdi, `collaudo_partenze` solo il criterio (1) (esperti 1,7% e 10% di richiami contro 0% e 5% dei principianti, sotto i limiti; stessa natura del noto in Firefox), `giri_avversari` G12 1 su 152 in Firefox. **Non è entrata nel gioco:** decide Ale se accettare i due come noti (allora 1.4.13 con i riferimenti al bit dei 5 collaudi portati alla v1.4.13 e la controprova a interruttore spento) o se cercare prima il caso del G12.

**Entrata nella 1.4.13 (8 dic, mattina).** Ale: «fai il piccolo controllo, se non è un problema aggiorna il gioco». Controllo (sonda nel collaudo su GitHub, giro 48007186143): il G12 rimasto è il seme 12, prima barca, a −80,8 s, con due contatti da scontare; a 45° dal vento rallenta da 0,7 a 0,4 m/s e sotto 0,6 m/s `giroAI` la lascia alla guida normale, che con giri da scontare è quella di sempre (la patch f non agisce): nasce dalle traiettorie diverse, non dagli stati. Messo fra i noti con il criterio (1) di `collaudo_partenze` in Chromium. Controprova a interruttore spento: i cinque collaudi al bit identici alla v1.4.11. Prova nella pagina senza `#collaudo` in Chromium e Firefox: stati attivi, nessun errore.
