# Voce 176: cancello di poppa e boa di disimpegno nel bastone (12 dicembre 2026, Opus, in autonomia; via di Ale: «solo fonti e proposta, niente codice»)

**Fermata 1. Il codice del gioco non cambia.**

## Cosa c'è oggi

Le regate lunghe a bastone (`LATO_BAS` 620 m) sono: partenza – boa di bolina lasciata a sinistra – arrivo in poppa sulla linea di partenza (±12 m dalla boa). Una boa sola, un giro solo: il cancello oggi **non ha dove stare** (in fondo alla poppa c'è l'arrivo), la boa di disimpegno sì.

## Fonti (lette il 12 dic)

| | Cosa dice (parafrasi) |
| --- | --- |
| **F15** RRS 2025-2028 (copia locale) | *Definizioni, «Sail the Course» (b)(3):* al cancello si passa **fra le due boe**, venendo dalla boa precedente. **18.1(a):** la 18 vale fra barche che devono lasciare **la stessa boa dallo stesso lato** con almeno una nella zona: due barche dirette alle due boe diverse del cancello non sono in regola 18 fra loro. **18.4** (strambare nella zona): **non vale alla boa di un cancello**. **32.2(c):** il percorso si può ridurre arrivando fra le boe del cancello. **33:** il lato dopo un cancello si può cambiare. *Appendice S, percorsi LA e WA:* «Partenza – 1 – 1a – 2s/2p – …», cioè boa di bolina, **boa di disimpegno 1a**, cancello 2s/2p (s = lasciata a dritta, p = a sinistra) |
| **F186** World Sailing, *Race Management Manual*, marzo 2018 (§J.2.3, §J.3.4, §J.3.1) | **Cancello:** di solito alla boa di poppa; serve a chi vuole andare a sinistra nella bolina dopo, che gira la boa di destra senza attraversare la flotta che scende. Larghezza **minimo 7 lunghezze** (una lunghezza libera fra le zone di 3), **di solito 9-10, al massimo 10**. **Boa di disimpegno:** **50-100 m** a sinistra della boa 1 (a destra se si gira a dritta); allontana chi ha girato dalla flotta che ancora risale; distanza e angolo dipendono dal tipo di barca (si chiede alla classe). La linea di partenza sta di solito circa 0,05 miglia (circa 90 m) sottovento alla boa di poppa |
| **F187** RYA, «Gate marks», pagina per i circoli | Almeno 7 lunghezze, consigliate **8-10**; il cancello va messo **perpendicolare al vento di poppa** e bilanciato (metà flotta per parte); se una boa manca e non è sostituita (RRS 34), secondo il Q&A 2009-034 non c'è più cancello e la boa rimasta non ha lato: consigliano un'istruzione «la boa rimasta si lascia a sinistra» |
| *Sailing World* (articolo, solo dall'estratto della ricerca: in `LIBRERIA.md`) | Disimpegno a **8-10 lunghezze**, così il tratto fra 1 e 1a è un traverso; un esempio a circa 30 m |

Con la barca del gioco (4,2 m): cancello di 9-10 lunghezze = **38-42 m**; disimpegno 50-100 m o 8-10 lunghezze = **35-100 m**: le fonti non coincidono, per le derive piccole il valore basso.

## Proposta: due tappe

**Tappa A — boa di disimpegno (piccola).** Percorso: partenza – 1 (a sinistra) – **1a** (a sinistra) – arrivo in poppa come oggi. 1a a **50 m** a sinistra della boa 1, di traverso al vento (ipotesi nostra, il valore basso di F186). Tocca: le boe del percorso (`R.marks`), il giro delle boe dei rivali (già generale: `roundCheck` su `R.marks[b.leg - 1]`), il disegno, la moviola, il registratore, il Coach («dove hai perso»), le lezioni che descrivono il bastone. La regola 18 c'è già per tutte le boe da girare: alla 1a vale com'è.

**Tappa B — cancello (grande).** Serve un secondo giro: «partenza – 1 – 1a – 2s/2p – 1 – 1a – arrivo» (LA2 di F15), con i lati accorciati perché la regata non duri il doppio (per esempio 2 × 400 m invece di 620, da misurare sul tempo di oggi). Cancello di **40 m** (9,5 lunghezze), perpendicolare al vento medio. Tocca molto di più:
- **Percorso e giro:** «passare fra le due boe venendo da sopravento», poi girare una delle due; arrivo fra le boe se si riduce (32.2(c)) non serve.
- **Rivali:** scelgono la boa del cancello: quella più sottovento (il vento è girato), quella dal lato del vento che stanno cercando nella bolina dopo, o quella con meno barche; per gli esperti anche la vicinanza (meno strada). Costante nuova: quanto pesa ciascun motivo (ipotesi).
- **Giuria:** la 18 fra barche dirette alla **stessa** boa del cancello; fra boe diverse no (18.1(a)); la 18.4 non vale al cancello (oggi nel gioco la 18.4 non c'è, quindi niente da togliere). Nuovi casi nel banco dei casi ufficiali (voce 139), se ce ne sono sul cancello.
- **Coach e lezioni:** una lezione di Deriva («quale boa del cancello») e il Coach che lo dice dopo la regata.

**Criteri che proporrei (da confermare al via; semi di guardia e conferma come sempre):**
- A1 durata della regata lunga entro ±5% (A) o ±10% (B) di oggi.
- A2 contatti alla boa 1 e alla 1a, sommati, non oltre quelli di oggi alla boa 1 (la 1a serve a separare).
- B1 con il cancello squadrato e vento senza salti, i rivali si dividono fra 40 e 60% per boa; con un salto persistente, almeno il 60% sceglie la boa più sottovento.
- B2 contatti al cancello non oltre +10% di quelli di oggi alla boa di poppa (che oggi non c'è: si confronta con la boa 1).
- B3 banco della giuria: nessun verdetto di regola 18 fra barche dirette a boe diverse del cancello (controllo con campione non vuoto: almeno 20 incroci guardati).
- Sempre: N0 interruttore spento = gioco identico al bit; pannello a 1360x650; collaudi scelti da `collaudi_da_lanciare.py`.

**Rischi.** (1) Con 4-6 barche il disimpegno separa poco: il guadagno è più di realismo che di gioco. (2) Il cancello con due giri cambia la durata delle regate e tutte le tarature fatte sui 620 m (salti lenti, giornate, lato con più vento): va misurato prima. (3) I rivali che scelgono la boa del cancello sono un pezzo nuovo della guida: le voci sui rivali si misurano sul torneo.

## Cosa serve da Ale

1. **Il via alla tappa A** (piccola, chiara, valori dalle fonti).
2. **Una scelta per la tappa B:** il cancello porta con sé il secondo giro. Vanno bene **due giri più corti** (stessa durata) nelle regate lunghe? Oppure il cancello solo in un percorso nuovo a scelta nell'allenamento?
3. Domanda per il velista (da aggiungere a `DOMANDE-AL-VELISTA.md`): nelle regate di derive che conosce, il disimpegno a che distanza è, e il cancello quanto è largo?

## Tappa A: criteri fissati al via (12 dicembre 2026, prima di scrivere codice)

Via di Ale il 12 dic. Boa **1a** a 50 m a sinistra della boa 1 guardando il vento, alla stessa altezza (`fromWF(-50, -up)`), da lasciare a sinistra; **solo nelle regate lunghe a bastone del torneo e dell'allenamento** (`rc.lungo && !tri`), con un interruttore (`DISIMPEGNO`). Le regate brevi, le lezioni e il triangolo non cambiano.
- **N0** interruttore spento: regate identiche al bit a oggi; `polare`, `raffiche_e_virate`, `impronta1b` identici.
- **A0** (il metro misura davvero) in ogni regata tutte le barche arrivate hanno girato la 1a nell'ordine giusto; almeno 200 regate guardate.
- **A1** durata media della regata (arrivo del primo) entro +5% di oggi.
- **A2** contatti nella zona delle boe di bolina (boa 1 più 1a) non oltre quelli di oggi alla boa 1.
- **A3** rivali non arrivati non oltre +5% di oggi (il criterio W3 della 178).
- **A4** il pilota del collaudo arriva in tutte le regate.
- Semi: guardia 177001-177300, conferma 177301-177600 (mai guardati); 10 e 12 nodi alternati come nel torneo. Strumento: le regate intere della voce 168 (`misura_intere.py`).
- Poi: pannello a 1360x650, collaudi scelti da `collaudi_da_lanciare.py` su GitHub, revisore a contesto pulito.
- **Precisato prima di misurare:** lo strumento è `sperimentale/voce-176/misura_disimpegno.py` (regate intere col pilota, **solo regate a bastone**: nel torneo le dispari sono triangoli, dove non cambia niente). A2 conta i contatti dopo il via con una delle due barche a meno di 13,6 m (tre lunghezze) dalla boa 1 **o dal punto dove sta la 1a**, misurati dalle posizioni delle barche: lo stesso metro con e senza la boa. N0 si misura con `v176a_n0.patch` (stesso codice, senza l'aggancio che accende la boa): arrivi identici al bit al gioco di oggi.

## Tappa A: esito sui semi di guardia (12 dicembre 2026) — non entra

Giri: guardia 48919419231 (un pezzo del gioco di oggi fallito su GitHub, semi 177151-177180, rifatto nel giro 48921720626 sulla 1.4.28, che ha le regate identiche alla 1.4.27); N0 48921723437. 300 regate a bastone per parte, 10 e 12 nodi.

| Criterio | Oggi | Con la boa di disimpegno | |
| --- | --- | --- | --- |
| A0 tutte le arrivate hanno girato tutte le boe (e la 1a c'è) | 300 su 300, 1 boa | 300 su 300, 2 boe | passa |
| A1 arrivo del primo (≤ +5%) | 603,5 s | 616,5 s (+2,2%) | passa |
| A2 contatti a meno di 13,6 m dalle boe di bolina (non oltre oggi) | 3 | 4 | **non passa** |
| A3 rivali non arrivati (≤ +5%) | 277 | 315 (+13,7%) | **non passa** |
| A4 pilota non arrivato | 0 | 0 | passa |
| N0 boa spenta: regate identiche al bit | — | 300 su 300 | passa |

**Non si fa la conferma: la tappa A non entra.** Lettura (non misura): (1) **il problema che la boa risolve nel gioco quasi non c'è**: 3 contatti alla boa di bolina in 300 regate con 4 barche, quindi A2 non può mostrare un miglioramento (3 contro 4 è rumore); (2) tutti i non arrivati, con e senza boa, sono rivali ancora in poppa quando la regata si chiude (nessuno resta alla 1a); i rivali arrivati hanno lo stesso distacco dal primo (11,6 contro 11,9 s); il criterio A3 è lo stesso che ha fermato la 178 e reagisce a ogni regata più lunga di qualche secondo; (3) i debiti di regola 18 salgono da 765 a 1185 (una zona in più). **Decisione per Ale:** la boa di disimpegno serve qui solo al realismo del percorso; tenerla spenta, o accettarla anche se i rivali fuori tempo crescono? Prima di riprovare andrebbe guardato perché la finestra d'arrivo scarta più rivali quando la regata si allunga (vale anche per la 178).

**Rivista il 12 dic (voce 180, `PROPOSTA-VOCE-180.md`):** il numero di A3 contava i rivali dietro al pilota al suo arrivo. Chiudendo la regata come il gioco, i rivali davvero fuori dalla finestra sono **0 su 300 regate, con e senza la boa**: A3 passa. Stessi semi (177001-177300), stessa soglia, patch riportata sulla 1.4.30 senza cambiare il codice (`sperimentale/voce-180/v176a_1430.patch`). Restano da fare, se Ale la vuole nel gioco, la conferma (177301-177600) e i collaudi.

**Conferma (12 dic, giro 48982087003, semi 177301-177600):** A0 300 su 300, A1 +2,5%, A2 3 → 2, A3 0 → 0, A4 0: passano tutti. **Entrata nella 1.4.31** (Ale: «sì la voglio»; A2 della guardia, 3 → 4, accettato per realismo).

**Revisore a contesto pulito sulla 1.4.31 (12 dic):** nessun grave; tre medi. (1) le misure sono a 10-12 nodi, ma una regata su quattro del torneo è a 6-8: **criterio aggiunto prima di guardare** (giro 48985920338, semi 176101-176700 mai usati, `chiusa.py --da misura_intere_leggero.py --giri`, gioco 1.4.30 contro patch 1.4.31): rivali davvero fuori dalla finestra non oltre +5% e non più di 3 in più; arrivo mediano dei rivali entro +5%; giri di boa oltre 60 s non più di oggi. (2) «0 → 0» dice poco: si riporta anche il margine fra l'ultimo arrivato e la finestra. (3) i debiti di regola 18 (zone di boa con un obbligo di spazio, non penalità) salgono: guardia 765 → 1185, conferma 806 → 1328 (+55% e +65%), perché c'è una boa in più; vanno nel rapporto.

**Regate leggere (giri 48985920338 e 48986845746, semi 176101-176700, 600 regate per parte, 6-8 nodi, bastone e triangolo come nel torneo; le stesse regate al bit nei due giri):** rivali davvero fuori dalla finestra 1 → 1 (passa); arrivo mediano dei rivali 799,8 → 811,3 s (+1,4%, passa); margine dell'ultimo arrivato dalla finestra: mediana 299 → 306 s, minimo 107 → 107. **Giri di boa dei rivali oltre 60 s: 43 → 46 (soglia «non più di oggi»: non passa)**; alla boa di bolina 43 su 1800 → 45 su 1800, alla seconda boa 0 su 899 → 1 su 1799; oltre 120 s 3 → 4. Mediana del giro 14,9 → 12,8 s. Il primo giro (48985920338) non aveva i giri: lo strumento con `--giri` non era ancora su GitHub (lezione in `METODO.md`). **Ale, 12 dic: accettato, la boa entra nella 1.4.31.**

## Tappa B: proposta (12 dicembre 2026, sera; via di Ale: «ok fallo», «segui i regolamenti, fai percorsi reali»)

### Cosa dicono le fonti (rilette oggi)

- **F15, Appendice S (percorsi standard):** il bastone con disimpegno e arrivo in poppa è il percorso **LA**: LA2 = partenza – 1 – 1a – cancello (2s/2p) – 1 – 1a – arrivo; LA3 e LA4 aggiungono un giro ciascuno. Il comitato indica il percorso entro il segnale di avviso (S 7.1).
- **F186, Manuale di gestione delle regate di World Sailing:** §J.4 ha anche **LA1** (partenza – 1 – 1a – arrivo, il percorso del gioco di oggi); il numero dopo la lettera è il numero di giri. §F.4.10: la lunghezza del percorso si sceglie conoscendo la velocità delle barche a quel vento, per arrivare al **tempo obiettivo** del primo arrivato. Appendice 1 (pag. 45): nel bastone **partenza e arrivo 0,05 miglia (circa 93 m) sottovento al cancello**. §J.2.3: cancello di 7-10 lunghezze, di solito 9-10. §J.3.4: disimpegno a 50-100 m (già nel gioco, 50 m).
- **Istruzioni di regata di un circolo italiano** (`fonti-pdf/Istruzioni-Lupidi-18.pdf`, campionato invernale di derive, 2018): percorso indicato col pennello numerico; «la lunghezza del percorso sarà decisa in base all'intensità del vento», durata circa 50 minuti.

### Il modello più semplice

**B1, il cancello (questa tappa).** Nelle regate lunghe a bastone (torneo e allenamento) il percorso diventa **LA2**. Regate brevi, lezioni, esercizi, Scuola e triangolo non cambiano.
- **Geometria:** linea di partenza e arrivo come oggi; il **cancello** è sull'asse del campo, **93 m sopravvento alla linea** (F186), largo **40 m** (9,5 lunghezze), perpendicolare al vento medio della regata (F187). La boa 1 è a una bolina `L_LA2` sopra il cancello, il disimpegno 50 m a sinistra come oggi.
- **Lunghezza:** la durata resta quella di oggi (tempo obiettivo del gioco: le regate lunghe di 9-11 minuti, decisione di Ale del 20 nov). `L_LA2` si sceglie fra tre valori (230, 260, 290 m: stima dal percorso di oggi, 620 m su e giù più il disimpegno, contro quattro lati più 2 × 93 m) sui semi di guardia: quello con l'arrivo mediano del primo più vicino a oggi a 10-12 nodi. Il gioco dice il percorso nel testo della regata («Percorso LA2: …»).
- **Giro del cancello:** si passa fra le due boe venendo dal disimpegno e si gira una delle due a scelta, lasciando la boa di sinistra (guardando il vento) a sinistra e quella di destra a destra, come «2p» e «2s» di F15.
- **Rivali, quale boa (ipotesi nostre):** a 60 m dal cancello scelgono la boa **più sottovento** nel vento che sentono in quel momento, se è più bassa di almeno 1 lunghezza (4 m); altrimenti quella più vicina alla loro rotta. Gli esperti, a parità, quella dal lato dove hanno girato meglio la prima bolina (il lato del loro bordo più lungo). Nessun numero a caso nuovo.
- **Giuria:** la regola 18 vale fra barche dirette alla **stessa** boa del cancello, non fra boe diverse (18.1(a)); la 18.4 nel gioco non c'è. Le zone delle due boe (3 lunghezze, 12,6 m) non si toccano con 40 m di cancello.
- **Tutto il resto che usa il percorso:** strada fatta e distacchi (voce 183) per più giri, classifica, freccia («Cancello: boa di sinistra o di destra»), scritte sulle boe, panne, moviola, registratore, Coach, nome del lato nel pannello («di bolina, 2° giro»).

**B2, la lunghezza secondo il vento (tappa dopo, separata).** Come nelle regate vere (F186 §F.4.10; istruzioni italiane §20) il comitato del gioco accorcerebbe il percorso col vento leggero per restare nel tempo obiettivo: oggi a 6-8 nodi le regate durano 1,3 volte. Si fa dopo B1 e si misura a parte, per non mescolare due cambi (lezione della 167).

### Criteri (soglie scritte prima, attese nostre)

Semi di guardia 186001-186300 e di conferma 186301-186600 (mai usati), regate lunghe del torneo, metà principianti e metà esperti, venti del torneo (una su quattro leggera); regate chiuse come il gioco (`chiusa.py`). Chromium; la conferma anche in Firefox.

- **B0 percorso:** tutte le barche arrivate hanno passato 1, 1a, il cancello (fra le due boe), 1, 1a nell'ordine giusto, in ogni regata. Controprova: con un rivale che salta il cancello (mutante) lo strumento lo segnala.
- **B1 durata:** arrivo mediano del primo a 10-12 nodi entro ±5% di oggi (1.4.33, stessi semi); a 6-8 nodi entro ±10%.
- **B2 scelta della boa del cancello:** con le giornate senza salto persistente ogni boa fra 35 e 65% dei passaggi dei rivali; con il salto persistente almeno il 60% dei passaggi sulla boa più sottovento. Si scrive accanto il numero di passaggi (almeno 300 per gruppo).
- **B3 contatti al cancello:** per passaggio, non oltre 1,1 volte quelli alla boa 1 per giro di boa, nelle stesse regate.
- **B4 giuria:** nelle regate e nel banco, nessun verdetto di regola 18 fra due barche dirette a boe diverse del cancello, con almeno 20 incroci del genere guardati (campione non vuoto).
- **B5 rivali davvero fuori tempo** (`chiusa.py`): non oltre lo 0,5% dei rivali.
- **B6 distacchi:** 0 disaccordi fra classifica e distacco (`misura_distacchi.py`); `collaudo_distacchi.py` D1 verde.
- **B7 tattica del vento (solo riportata, non decide):** vantaggio di chi va sul lato più ventoso nelle regate leggere (voce 178) e di chi vira sui salti (voce 171), prima e dopo. Con lati più corti è probabile che cali: se cala oltre la metà lo dico ad Ale prima di chiudere.
- **N0:** interruttore spento = 1.4.33 identico al bit; regate brevi, Scuola e triangolo identici al bit anche acceso; pannello a 1360x650 nel caso peggiore; collaudi scelti da `collaudi_da_lanciare.py`, nei due browser; revisore prima del rapporto.

### Rischi

1. **Lati più corti** (circa 260 m invece di 620): salti lenti (171), giornate e lato più ventoso (178) sono tarati sui 620 m; B7 lo misura, B2 (lunghezza secondo il vento) non lo risolve.
2. **La guida dei rivali al cancello è nuova:** contatti e rallentamenti si misurano (B3); il cancello porta più giri di boa per regata (4 invece di 2).
3. **Strada e distacchi con più giri** (183): la strada deve crescere sempre lungo tutto il percorso; B6.
4. **Lezioni di Deriva** che descrivono il percorso lungo: da rileggere e, se serve, adattare (voce 87 ferma, non toccata).

### Cosa serve da Ale

Niente adesso: il via c'è. Nella prossima pagina per il velista c'è la domanda C4 (giri, durata, accorciare col vento leggero).

### Aggiornamento (12 dic sera, Ale: «se i tratti sono così corti non si fanno manovre»; «sì, 15 minuti»)

Superato il punto «Lunghezza» sopra: i lati non si accorciano a 260 m. **Decisione di Ale:** le regate lunghe a bastone col cancello durano **circa 15 minuti** (prima 9-11).
- `L_LA2` si sceglie fra **450, 480 e 510 m** sui semi di guardia: quello con l'arrivo mediano del primo, a 10-12 nodi, più vicino a 15 minuti.
- **B1 diventa:** arrivo mediano del primo a 10-12 nodi fra 14,25 e 15,75 minuti (±5%); a 6-8 nodi lo riporto e basta (lo sistema la tappa B2).
- **B8 nuovo, manovre:** virate più strambate per regata, del primo e della media dei rivali, non meno di oggi (1.4.33, stessi semi). Lo stesso per le virate per bolina, se il lato è più corto di oggi.
- B7 (tattica del vento) resta riportato; con lati di 450-510 m il rischio 1 è più piccolo.

### Esito della tappa B, prima misura (13 dicembre 2026, notte; patch `sperimentale/voce-176b/v176b.patch`, strumento `misura_cancello.py`)

**Lato scelto sui semi di guardia** (186001-186100, 200 regate a bastone per variante; giri 49027401861, 49027409922, 49027418227, 49027426408). Bolina sopra il cancello di 400, 430, 460 e 480 m: il primo arriva a 15,0 / 15,8 / 16,8 / 17,4 minuti a 12 nodi e a 15,7 / 16,8 / 17,8 / 18,4 minuti a 10 nodi. Scelto **400 m**. Nella proposta c'erano 450-510 m: una regata di prova (seme 186001, 480 m) arrivava a 16,5 minuti, quindi **prima dei semi di guardia** ho aggiunto 400 e 430.

**Conferma** (semi mai usati 186301-186600, 600 regate a bastone, Chromium; giro 49035826692; prima la 1.4.33, poi la patch):

| Criterio | Soglia | 1.4.33 | Cancello | Esito |
|---|---|---|---|---|
| B0 percorso, cancello saltato | 0, e il mutante lo vede | – | 0; mutante: 80 su 80 visti (giro 49035834504) | sì |
| B1 durata del primo, 12 / 10 nodi | 14,25-15,75 min | 10,0 / 10,7 | 14,85 / 15,73 | sì (10 nodi sul bordo) |
| B2 senza salto persistente, boa di destra | 35-65% | – | 37% (1812 passaggi) | sì, di poco |
| B2 salto persistente, boa più bassa | almeno 60% | – | 100% (588); vale per costruzione | sì |
| B3 contatti per passaggio al cancello / per giro della boa 1 | non oltre 1,1 volte | 5 su 2400 (0,0021) | 17 su 2400 (0,0071) contro 6 su 4794 (0,0013): **5,5 volte** | **no** |
| B4 verdetti 18 fra boe diverse del cancello | 0, almeno 20 incroci | – | 0 su 404 | sì |
| B5 rivali davvero fuori tempo | non oltre 0,5% | 0 su 1800 | 1 su 1800 (0,06%) | sì |
| B6 disaccordi classifica/distacco | 0 | 0 su 527 256 | **1** su 797 082 | **no**, di un caso |
| B8 manovre per regata, pilota / rivali | non meno di oggi | 14,8 / 11,5 | 23,3 / 18,6 | sì |
| B8 virate per bolina, pilota / rivali | non meno di oggi | 9,6 / 8,0 | **7,3 / 6,2** (−24%, −23%) | **no** |

**Vento leggero** (186301-186400, 6-7 nodi, solo riportato; giro 49035944126): il primo arriva a 20,2 minuti a 7 nodi e a 22,0 a 6 nodi (oggi 13,6 e 14,7): 1,5 volte. È il lavoro della tappa B2 (percorso più corto col vento leggero). Senza salto persistente la boa di destra scende al 31%; contatti al cancello 5 su 800 passaggi.

**Non ancora fatti:** Firefox, collaudi mirati, B7 (tattica del vento: c'è lo strumento della 178 per il lato più ventoso; per i salti non c'è uno strumento), revisore.

### Seconda conferma, con le boline di 480 m (Ale, 13 dic: «B»), soglie scritte prima di vedere i risultati

Semi nuovi 187001-187300 (600 regate a bastone, Chromium; giro 49042022924). Cambia solo **B1:** con 480 m i semi di guardia davano 17,35 minuti a 12 nodi e 18,37 a 10 nodi; la soglia diventa **16,5-19,0 minuti** a 10-12 nodi (circa ±5% attorno a quelle misure). **B8:** le virate per bolina, del pilota e dei rivali, non meno di oggi (oggi 9,6 e 8,0). Tutte le altre soglie restano quelle scritte sopra, B3 compreso.

**Esito della seconda conferma** (13 dic, giro 49042022924; 1.4.33 e patch sugli stessi semi):

| Criterio | Soglia | 1.4.33 | Cancello 480 m | Esito |
|---|---|---|---|---|
| B0 cancello saltato | 0 | – | 0 (600 su 600 regate arrivate in ordine) | sì |
| B1 primo, 12 / 10 nodi | 16,5-19,0 min | 10,05 / 10,63 | 17,30 / 18,37 | sì |
| B2 senza salto persistente, boa di destra | 35-65% | – | **24%** (1780 passaggi) | **no** |
| B2 salto persistente, boa più bassa | almeno 60% | – | 100% (620) | sì |
| B3 contatti per passaggio al cancello / boa 1 | non oltre 1,1 volte | 3 su 2400 | 21 su 2398 (0,0088) contro 8 su 4798 (0,0017): **5,2 volte** | **no** |
| B4 verdetti 18 fra boe diverse | 0, almeno 20 incroci | – | 0 su 420 | sì |
| B5 rivali fuori tempo | non oltre 0,5% | 0 su 1800 | 2 su 1800 (0,11%) | sì |
| B6 disaccordi classifica/distacco | 0 | 0 su 527 226 | **2** su 928 496 | **no** |
| B8 manovre per regata, pilota / rivali | non meno di oggi | 14,6 / 11,6 | 26,1 / 20,9 | sì |
| B8 virate per bolina, pilota / rivali | non meno di oggi | 9,48 / 8,08 | **8,30 / 6,94** (−12%, −14%) | **no** |

**Cause guardate dopo i risultati (13 dic):**
- **B3:** dei 21 contatti al cancello, **9 sono col pilota delle misure scuffiato**: arriva in poppa a circa 3 m/s, orza di colpo per girare la boa e si rovescia (sonda `sonda_pilota.py`, seme 187065: rovesciato da 518,5 a 529,5 s, il rivale lo tocca appena si raddrizza). Il percorso di prima non aveva mai un'orzata da poppa a bolina. Fra soli rivali: 5 al cancello su 2398 passaggi (0,0021) contro 4 alla boa 1 su 4798 (0,0008), **2,5 volte**: pochi casi, ma sempre sopra la soglia.
- **B2:** quando le due boe sono quasi alla stessa altezza (meno di 4 m), il rivale prende la più vicina, e si arriva dalla boa di disimpegno, cioè da sinistra. La boa di sinistra è anche la più bassa nel 56% dei passaggi (1001 su 1780).
- **B8:** le boline sono più corte (573 e 480 m contro 620): in proporzione (0,85) le virate per bolina dei rivali sarebbero 6,9, misurate 6,94. Le virate per metro di bolina restano le stesse; per regata le manovre crescono del 79-80%.
- **B6:** i 2 casi sono tre barche ferme alla stessa strada al cancello (1103 m), una delle quali non l'aveva ancora nella memoria della strada (aggiornata ogni 0,5 s): «quando ci è arrivata» restava sconosciuto e l'ordinamento si rompeva. **Corretto** in `quando()` (chi ha già la strada ma non ancora nella memoria ci è arrivato adesso); i semi 187171 e 187298 rifatti: 0 disaccordi.

### Terza conferma (13 dic), soglie scritte prima di vedere i risultati

Semi nuovi **188001-188300** (600 regate a bastone), **Chromium e Firefox**, patch con la correzione di B6. Soglie **identiche alla seconda conferma** (B1 16,5-19,0 minuti; tutte le altre come sopra, B6 compreso: 0). Solo riportati, non decidono: le scuffie del pilota per lato, i contatti al cancello col pilota fermo e quelli fra soli rivali (nuove righe di `misura_cancello.py`).

**Esito della terza conferma** (13 dic, semi 188001-188300, 600 regate a bastone; Chromium giro 49044025246, Firefox giro 49044027669):

| Criterio | Soglia | Chromium: 1.4.33 / cancello | Firefox: 1.4.33 / cancello | Esito |
|---|---|---|---|---|
| B0 cancello saltato | 0 | – / 0 | – / 0 | sì |
| B1 primo, 12 / 10 nodi | 16,5-19,0 min | 10,02-10,69 / 17,37-18,46 | 10,02-10,66 / 17,36-18,37 | sì |
| B2 boa di destra senza salto | 35-65% | 21% (1844) | 20% (1844) | no, accettata (Ale, 13 dic) |
| B2 boa più bassa col salto | almeno 60% | 100% (555) | 100% (556) | sì |
| B3 contatti cancello / boa 1 | non oltre 1,1 volte | 0,0067 / 0,0017 = 3,9 volte | 0,0067 / 0,0023 = 2,9 volte | no, accettata |
| B3 solo riportato: col pilota fermo; fra soli rivali | – | 3; 0,0025 contro 0,0013 (1,9 volte) | 5; 0,0021 contro 0,0010 (2,1 volte) | – |
| B4 verdetti 18 fra boe diverse | 0, almeno 20 incroci | 0 su 413 | 0 su 359 | sì |
| B5 rivali fuori tempo | non oltre 0,5% | 0 / 2 su 1800 | 0 / 0 su 1800 | sì |
| B6 disaccordi | 0 | 0 / **0 su 931 170** | 0 / **0 su 931 644** | sì (con la correzione) |
| B8 manovre per regata, pilota / rivali | non meno di oggi | 14,6-11,4 / 26,5-21,1 | 14,5-11,3 / 26,5-21,1 | sì |
| B8 virate per bolina, pilota / rivali | non meno di oggi | 9,48-7,95 / 8,35-7,02 | 9,44-7,95 / 8,38-7,03 | no, accettata |

**Scuffie del pilota delle misure** (solo riportate): nella 1.4.33 già 71 (Chromium) e 81 (Firefox) in poppa su 600 regate; col cancello 168 e 200 sul lato verso il cancello. Il pilota è la guida dei rivali sulla fisica del giocatore e non cazza la scotta orzando: è un limite dello strumento. Per chi gioca resta un rischio da provare giocando (girare il cancello orzando con la scotta lascata).

**Revisore (13 dic, un agente indipendente sulla patch):** verso di giro delle due boe, passaggio fra le boe, scelta della boa, testi a schermo e regate senza cancello: giusti. Trovati e corretti: (1) **medio**, la guida dei rivali al cancello: chi era più di 4 m fuori dalla boa senza esserci passato in mezzo veniva rimandato sopra (punto P2, 10 m fuori), ma da P2 la stessa condizione scattava di nuovo e il bersaglio rimbalzava fra P0 e P2; ora vale solo sotto la linea del cancello; (2) piccolo, nessun avviso al giocatore che passa fuori dal cancello: ora «Sei passato fuori dal cancello: torna sopra e passa fra le due boe»; (3) piccolo, sul lato 6 la strada scendeva di qualche metro girando il disimpegno: ora non scende. Riportato e lasciato così: la correzione di `quando()` vale in tutte le regate (non solo col cancello): la guida e le tracce non cambiano, ma in rari casi alla pari cambiano classifica mostrata, posto salvato per la moviola e frasi del Coach, cioè quello che era sbagliato.

### Quarta conferma (13 dic), soglie scritte prima

La correzione (1) cambia la guida dei rivali al cancello: semi nuovi **189001-189300**, Chromium e Firefox, soglie identiche alla terza conferma (quelle già fuori restano accettate da Ale se non peggiorano oltre la terza).

**Esito della quarta conferma** (13 dic, semi 189001-189300, 600 regate a bastone; Chromium giro 49046348533, Firefox giro 49046354197):

| Criterio | Soglia | Chromium: 1.4.33 / cancello | Firefox: 1.4.33 / cancello | Esito |
|---|---|---|---|---|
| B0 cancello saltato | 0 | – / 0 | – / 0 | sì |
| B1 primo, 12 / 10 nodi | 16,5-19,0 min | 10,02-10,66 / 17,31-18,32 | 10,05-10,62 / 17,32-18,39 | sì |
| B2 boa di destra senza salto | 35-65% | 23% (1808) | 22% (1808) | no, accettata; meglio della terza (21%, 20%) |
| B2 boa più bassa col salto | almeno 60% | 100% (591) | 100% (592) | sì |
| B3 contatti cancello / boa 1 | non oltre 1,1 volte | 0,0058 / 0,0031 = 1,9 volte | 0,0038 / 0,0019 = 2,0 volte | no, accettata; meglio della terza (3,9, 2,9) |
| B3 solo riportato: col pilota fermo; fra soli rivali | – | 3; 0,0017 contro 0,0013 | 3; 0,0017 contro 0,0017 | – |
| B4 verdetti 18 fra boe diverse | 0, almeno 20 incroci | 0 su 428 | 0 su 410 | sì |
| B5 rivali fuori tempo | non oltre 0,5% | 2 / 1 su 1800 | 1 / 0 su 1800 | sì |
| B6 disaccordi | 0 | 0 / 0 su 925 635 | 0 / 0 su 926 653 | sì |
| B8 manovre per regata, pilota / rivali | non meno di oggi | 14,7-11,4 / 26,1-20,7 | 14,7-11,5 / 26,3-20,7 | sì |
| B8 virate per bolina, pilota / rivali | non meno di oggi | 9,53-7,98 / 8,32-6,97 | 9,57-7,96 / 8,38-6,95 | no, accettata; **i rivali un punto sotto la terza** (87,3% di oggi contro 88,3% e 88,4%): alla lettera peggiora, di poco |

**Scuffie dei rivali** (solo riportate): 2 e 1 su 1200 regate col cancello (1.4.33: 0), tutte nei primi due lati, principianti a 12 nodi. **Chiusa** come deciso da Ale il 13 dic (numeri simili alla terza), con la riga di B8 detta qui.

**Collaudi mirati:** giri 49045720495, 49045727134, 49045734031 (patch prima della correzione del revisore) e 49050227545 (patch finale: percorso lungo, freccia, distacchi, torneo, giri degli avversari, coach, registratore): verdi tranne `regole_15_16` R3 in Firefox (11 su 12), uguale col gioco senza patch (giro 49047655940): cambio al bit vecchio, dichiarato nella 1.4.34.
