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
