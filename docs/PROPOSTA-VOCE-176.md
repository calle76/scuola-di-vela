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
