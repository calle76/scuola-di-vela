# Proposta: le onde nel motore (voce 88, fermata 1)

Scritta il 26 novembre 2026, **prima del via**: niente codice in `js/`. Ricerca, fonti e prova grezza: `sperimentale/onde-88/RICERCA-ONDE.md` (fonti F138-F145).

## Il punto di partenza

- **Oggi le onde sono solo disegnate** (dalla 1.0.23, `js/disegno.js`, `waveTilt`): la barca beccheggia e rolla, ma il motore non le vede.
- **La barca M** (voce 84, se Ale la accende) **va come le misure in bolina e al traverso**. Dal lasco alla poppa invece è più lenta del 21-30% rispetto ai dati di Binns e Bethwaite, che sono presi «con un po' di surf» (Day, F17).
- **La prova grezza** (`surf_grezzo.js`) è stata fatta con M, prua ferma e onde irregolari. In poppa la velocità media guadagna di solito il 2-7%, mentre le punte salgono del 30-50%. Il resto del guadagno viene dal timonare sull'onda: le S e lo strapoggio, cioè le voci 86 e 87.

**Ordine:** questa voce si costruisce sopra M. Se M non viene accesa, si rifà la prova sul banco con la barca di oggi prima di andare avanti.

## Il modello (il più semplice con una fonte)

1. **Le onde.** Altezza e periodo vengono dal vento e dallo spazio d'acqua libero (formule del Shore Protection Manual 1984, F142).
   - Sono onde irregolari: 5 componenti con fasi fisse, prese dal seme della corsa. Così regate, registrazioni e moviola restano uguali a ogni ripetizione.
   - Le onde vanno nella direzione del vento medio, non di quello che gira: le onde vere ci mettono minuti a girare.
   - Non c'è onda lunga del mare aperto (niente onde lunghe venute da lontano).
2. **La spinta dell'onda sulla barca** (Harris, Thomas, Renilson 1999, F141). È la forza di Froude-Krylov: il peso della barca per la pendenza dell'onda sotto lo scafo, ridotta per la lunghezza dello scafo (fattore sinc(kL/2)). Si somma alla spinta della vela lungo la prua, moltiplicata per il coseno dell'angolo fra la prua e la direzione delle onde. In bolina, nella media, questa forza vale circa zero.
3. **La resistenza in più di bolina** (F138 per lo scafo dell'ILCA, F143 per il fattore 0,55 dell'ORC a 45° dalle onde). Il coefficiente Caw viene dall'ILCA 6 con onde di 4 cm. Cresce col quadrato dell'altezza dell'onda. Vale con le onde da prua fino al traverso; con le onde da poppa è zero.
4. **Cosa resta fuori:**
   - lo sbandamento e l'imbardata dovuti all'onda (l'orza in poppa, la straorzata);
   - il beccheggio come grado di libertà;
   - le onde riflesse dalla costa.

   Il disegno di beccheggio e rollio resta com'è oggi, ma prende periodo e lunghezza dalle stesse onde del motore, così quello che si vede e quello che si sente coincidono. Già oggi il disegno usa 1,5-2,5 s, e il modello dà circa 1,9 s con 10 nodi e 5 km.
5. **Come se ne accorge il giocatore.**
   - L'onda è già disegnata.
   - In più c'è un **aiuto disattivabile** (principio 3): un segno quando la poppa si alza e conviene poggiare per prendere l'onda. Le onde invece sono fisica e non si spengono, come il vento che gira.

## Costanti nuove

| Costante | Valore | Fonte o ipotesi |
|---|---|---|
| Formule di altezza e periodo | SPM 1984 | F142 |
| Spazio d'acqua libero | **5 km** (lago grande o baia) | **ipotesi**: il gioco non dice dove si naviga. In futuro si potrebbe dare un valore diverso a ogni circuito |
| Spettro in 5 componenti | periodi fra 0,7 e 1,5 volte quello di picco, fasi dal seme | **ipotesi** (lo spettro intero non serve per un ordine di grandezza) |
| Lunghezza al galleggiamento | 3,381 m | F138 tab. 1 |
| Volume immerso | massa / densità dell'acqua | fisica |
| Coefficiente di resistenza in più Caw | 1,5 | F138, allargato da onde di 4 cm a onde di 20-30 cm: **ipotesi, fiducia bassa** |
| Fattore per la bolina a 45° | 0,55 | F143 (ORC) |
| Come cala la resistenza in più fra le onde da prua e il traverso | col coseno | **ipotesi** |

## Criteri (attese nostre, scritte prima)

Tutti sul banco, con M più le onde e 10 semi fissi; la conferma va fatta su altri 10 semi mai guardati.

| | Criterio | Soglia | Da dove |
|---|---|---|---|
| O1 | Sotto gli 8 nodi le onde non contano | velocità media cambiata meno dell'1% a ogni angolo | ORC (F143), F142 (onde sotto i 10 cm) |
| O2 | In poppa e al lasco, con 10-15 nodi e prua ferma, le onde aiutano | guadagno medio fra 0 e +12% | Day (F17): Binns surfa; Harris (F141) |
| O3 | Le onde da sole non bastano a pareggiare le misure | velocità con prua ferma **sotto** Binns e Bethwaite a 135-180° | se le superasse, la forza sarebbe troppo grande: il resto deve venire dalla tecnica |
| O4 | Le punte di velocità in poppa si vedono | punta almeno +20% sopra la velocità in acqua piatta, con 12-15 nodi | F141, F140 (la barca accelera sul fianco dell'onda) |
| O5 | Timonare sull'onda rende | un pilota che poggia quando la poppa si alza guadagna più della prua ferma | Day, F144 (qualitativa) |
| O6 | Di bolina le onde frenano | perdita di velocità 3-15% con 10 nodi, 8-25% con 15 | stima di `RICERCA-ONDE.md` (fiducia bassa: soglie larghe) |
| O7 | Di bolina non sotto le regate | VMG di bolina con 15 nodi non sotto 3,7 nodi | F134 (media di regata con più di 12 nodi: è un limite basso) |
| O8 | Ripetibile | stesso seme → stessa traccia, al bit; moviola e registrazioni uguali | regola del gioco |
| O9 | Spenta la forza delle onde, il motore è M al bit | impronta uguale | non-regressione |

**Un rischio già visibile su O6-O7.** M in acqua piatta fa 3,70 nodi di VMG con 15 nodi, cioè proprio la media delle regate. Se le onde le tolgono il 15%, scende a circa 3,15, sotto il limite basso.

Ci sono tre spiegazioni possibili:
- la stima della resistenza in più è troppo alta;
- M di bolina col vento forte è un po' lenta (−2,8% su Day);
- quelle regate (Coppa del mondo e Tokyo 2020, in mare) avevano onde lunghe che frenano meno di quelle corte di un lago.

Se O6 e O7 non passano insieme, si riporta e decide Ale. Il Caw non si ritocca per farli passare.

## Cosa si misura anche sul gioco (dopo il via, senza soglie nuove)

- Lezioni con almeno 8 nodi: quante si completano, come per la voce 84.
- Fasce dei tempi del pilota e medaglie.
- Avversari: hanno le stesse onde. Si guarda se il giocatore che timona sull'onda li batte di più; i piloti degli avversari che surfano sono un lavoro a parte.
- Registrazioni vecchie: se la moviola ricalcola la corsa, quelle fatte prima delle onde cambierebbero. Si controlla, e se serve si segna la versione nel file.

## Lavoro, in due passi

1. **Sul banco, in `sperimentale/onde-88/`.** Si usa una copia del motore M con le onde, senza toccare `js/`, e si misurano O1-O9. Poi ci si ferma e si riporta.
2. **Nel gioco, solo con un altro via.** Il motore, il disegno con le stesse onde, l'aiuto disattivabile, i collaudi e una versione nuova.

## Cosa serve da Ale

1. Il via al passo 1 (solo banco).
2. Lo spazio d'acqua libero: 5 km per tutti (lago grande o baia), oppure un valore diverso per ogni circuito.
3. Se l'aiuto «prendi l'onda» va fatto adesso o insieme alla voce 87 (la lezione a S).

## Decisioni di Ale (26 novembre 2026)

«Ok come dici tu»: **via al passo 1** (solo banco, sopra M; se M non si accende si rifà con la barca di oggi), **spazio d'acqua 5 km per tutti** (un valore per circuito solo se un giorno i circuiti avranno un luogo), **aiuto «prendi l'onda» con la voce 87**, dopo che O5 dice se timonare sull'onda rende.

## Ricerca di una misura vera (5 dicembre 2026, Opus, in autonomia; il codice non cambia)

Compito: trovare una misura di una deriva in onda, la condizione scritta per riaprire la voce (decisione (c) di Ale). **Esito: una misura trovata, piccola; quella che serve davvero non c'è.**

- **Trovata, F179 (Day, Cameron, Dai 2019):** scafo vero di uno skiff da 4,55 m in vasca, trainato dritto: onde di prua di 4 cm d'altezza, lunghe 1-2 m, resistenza in più dell'11 / 7 / 4% in media (onde più corte, più freno). **Confronto col modello della 88 (conto nostro):** con onde di 4 cm il nostro termine dà circa 2,2 N, cioè +10% della resistenza dell'ILCA in acqua piatta a 2 m/s (22 N, F138) e +2,5% a 4 m/s. **Stesso ordine di grandezza della misura**: a onde piccole il Caw preso da F138 (che era un calcolo, non una prova) non è fuori strada.
- **Cosa la misura non dice:** le onde della prova sono lunghe un quarto-mezzo scafo, quelle del modello (circa 5-6 m con 10 nodi) più di uno scafo e alte 20-30 cm; la barca era senza vele, senza sbandamento e senza beccheggio libero dalla vela (F145: la vela smorza i moti e abbassa la resistenza in più fino al 20%). **Il dubbio vero della 88, cioè O7 (VMG di bolina con 15 nodi a 3,24 contro 3,7), riguarda l'allargamento da 4 cm a 20-30 cm, e su quello la misura tace.**
- **Cercato e non trovato:** misure a vela di una deriva in onda (GPS di regata con l'altezza delle onde, prove con barca strumentata in mare formato). Gli studi GPS sulle regate olimpiche (F134, F171) non riportano le onde; Day 2017 (VPP del Laser, convalidato su un lago) dice esplicitamente che trascura le onde, che pure di bolina «rallentano in modo significativo»; Day e Nixon 2014 (resistenza del Laser in vasca) non ha prove in onda.
- **Cosa resta possibile (consiglio di Claude, decide Ale):** la voce resta **ferma** come deciso il 26 novembre. Se un giorno si volesse riaprirla senza misure nuove, l'unica strada onesta è la (b): una soglia sotto gli 8-10 nodi come l'ORC (F143) e il Caw lasciato a 1,5, dichiarando che a onde grandi è un'estrapolazione; F179 dice solo che il punto di partenza (onde piccole) è giusto. Una misura vera a vela potrebbe venire da una prova di Ale e Lucio, se un giorno ci fosse un registratore GPS su una deriva vera con mare formato: fuori dal progetto per ora.

## Seconda ricerca (13 dicembre 2026, Opus, su richiesta di Ale: «una lunga ricerca»; il codice non cambia)

**Esito: due cose nuove, una buona per la voce.** Una misura vera a vela su una deriva in onda continua a non esistere (cercato anche in tedesco, francese e giapponese, nelle tesi di Southampton, Strathclyde, Tasmania e Chalmers). Ma ci sono due fonti nuove che misurano o calcolano proprio quello che il modello della 88 ha allargato a occhio: **come cambia il freno quando le onde si allungano col vento**.

- **F196, metodo di Delft (Keuning, Vermeulen, ten Have 2006, dati CC0).** Formula del freno in onda (risposta per onde regolari, poi sommata sullo spettro) per uno scafo qualsiasi, ricavata dalla serie sistematica di Delft (scafi a vela, calcolo a strisce controllato con prove in vasca su 7 modelli). Vale per 0,20 ≤ Fn ≤ 0,45, onde da 100° a 180° (180 = di prua), λ/L da 0,5 a 4. **L'ILCA sta dentro la serie** (L/∇^⅓ 6,80, L/B 3,06, B/T 12,9, kyy/L 0,26 da F138; Cp non noto: provato 0,52-0,60, conta poco). Conto nostro (`sperimentale/onde-88/conto_delft.py`, uscita in `conto_delft.txt`), stesse onde del gioco (SPM, 5 km), bolina con onde a 140° dalla prua:

  | Vento | Hs | λ di picco / scafo | Delft | Modello 88 (Caw 1,5) |
  |---|---|---|---|---|
  | 6 nodi | 0,10 m | 1,05 | 6,0 N | 3,9 N |
  | 8 nodi | 0,15 m | 1,33 | 9,3 N | 8,0 N |
  | 10 nodi | 0,19 m | 1,60 | 12,4 N | 13,8 N |
  | 12 nodi | 0,24 m | 1,86 | 14,9 N | 21,7 N |
  | 15 nodi | 0,32 m | 2,23 | 19,2 N | **37,5 N** |
  | 18 nodi | 0,40 m | 2,59 | 23,5 N | **58,8 N** |

  **Cosa vuol dire.** Fino a 10 nodi i due conti coincidono. Sopra, il modello 88 frena il doppio: fa crescere il freno col quadrato dell'altezza, ma col vento le onde diventano anche più lunghe dello scafo e il freno per centimetro d'onda cala. È proprio il punto dove il banco della 88 non passava (O7: VMG di bolina con 15 nodi 3,24 contro almeno 3,7). Sotto gli 8 nodi Delft frena **di più** del modello 88 (le onde corte stanno sul picco della risposta), quindi O1 («sotto 8 nodi niente») non passerebbe nemmeno con Delft: la «soglia» dell'ORC (F143) nasce dal loro modo di stimare le onde dal vento, non dallo scafo.
  **Limiti (dichiarati):** scafi della serie a chiglia, dritti, senza appendici e senza vele (le vele smorzano: F145, fino a −20%); ILCA dentro i campi dei parametri ma più leggera di ogni yacht vero; nel file dei coefficienti c'è un errore segnalato (due celle uguali a Fn 0,25 e 0,30), non nelle celle usate qui (Fn 0,35-0,40, 120° e 140°).

- **F197, kayak olimpico K1 in vasca con onde (Tzabiras e altri 2010).** Unica misura trovata di una barca lunga come una deriva (K1, 5,2 m, 87 kg con l'atleta) in onde regolari: a 2,5 m/s, onde di 5 cm d'ampiezza, freno in più **+0,8%** con onde lunghe 3 scafi, **+8,3 / +7,0 / +11,7%** con onde lunghe 1,2 / 0,6 / 0,4 scafi; a 5 m/s +1,9% e +11,6%. Conto nostro: ricondotto alla stessa scala del modello 88 (Raw / ρgζ²B²/L, larghezza del kayak **stimata** 0,45 m, l'articolo non la dà) la misura a onde lunghe 1,2 scafi dà circa **1,4**; Delft per l'ILCA alla stessa lunghezza dà **2,2** con onde di prua come nella vasca e **1,1** a 140° come in bolina (il kayak è molto più stretto: atteso più basso); il Caw del modello 88 è **1,5**. Tre strade diverse, stesso ordine di grandezza. E conferma la tendenza di Delft: con onde molto più lunghe della barca il freno quasi sparisce.

**Cercato e non trovato (per non rifarlo):** prove a vela di derive con l'altezza delle onde (la tesi di Clark 2014, Laser strumentato, è in un lago scelto apposta senza onde; Binns 2002 confronta col Laser in acqua piatta); dati delle boe nelle regate olimpiche di Enoshima (solo previsioni: 0,5-2 m); misure di onde sul Garda (solo previsioni); l'articolo del 1993 di Gerritsma, Keuning e Versluis e la tesi di Levadou (1994, le prove in vasca da cui viene la conferma di F196): il deposito di Delft rifiuta lo scarico automatico (in `LIBRERIA.md`); le misure di Lake George (Young e Verhagen 1996, onde su un lago di 20 × 10 km) per controllare le altezze SPM: sito fuori servizio il 13 dic (in `LIBRERIA.md`).

**Consiglio di Claude (decide Ale).** La voce 88 si potrebbe riaprire **senza tarature nuove**: si sostituisce il termine di bolina «Caw costante» con la risposta di Delft per lo scafo dell'ILCA (una tabella fissa, calcolata una volta da F196), e si rifà il banco O1-O9 con le soglie di allora, sui semi di conferma. Atteso (non misurato): O7 molto più vicino (a 15 nodi metà del freno), O1 ancora no. La spinta in poppa (Froude-Krylov, F141) non cambia: Delft vale solo dal traverso in su. Costo: mezza giornata sul banco, niente nel gioco finché il banco non passa.

**Prova veloce sul banco (13 dic, su richiesta di Ale: «una prova veloce invece di mezza giornata»).** Variante `sperimentale/onde-88/motore88d.js`: la resistenza in più di bolina viene dalla tabella di Delft per l'ILCA (`delft_ilca.json`, calcolata una volta da F196, componente per componente delle 5 onde del banco), il resto del motore 88 uguale; stesse soglie O1-O9 di novembre, semi 1-10 e 11-20 (numeri uguali nei due gruppi a meno di un decimo di punto). Il file corretto di Delft ha due blocchi tolti dagli autori perché sbagliati (Fn 0,25 a 120°, Fn 0,35 a 100°): riempiti con la media dei vicini (in bolina non si usano). **Errore mio nel primo lancio:** angolo delle onde col segno girato (freno in poppa invece che in bolina); corretto il metro, non le soglie, uscita del lancio sbagliato tenuta (`banco88d_misura_segno_sbagliato.txt`).

| | Modello 88 (novembre) | Variante Delft | Soglia |
|---|---|---|---|
| O6 bolina 10 nodi | −6,3% | −3,9% | 3-15% ✔ |
| O6 bolina 15 nodi | −12,4% | **−5,2%** | 8-25% ✘ |
| O7 VMG di bolina 15 nodi | 3,24 | **3,50** | ≥ 3,7 ✘ |
| O1 sotto 8 nodi, bolina 45° | −4,5 / −5,9% | −4,1 / −4,2% | < 1% ✘ |
| O2, O4, O5 (poppa) | | uguali: la poppa non cambia | |

**Cosa dice.** Con Delft la bolina con 15 nodi perde la metà (VMG da 3,24 a 3,50) ma resta sotto 3,7. E **O6 e O7 non possono passare insieme**: la barca M in acqua piatta fa già 3,70, quindi una perdita di almeno l'8% (O6) la porta per forza sotto 3,40. Il conflitto era nelle nostre soglie di novembre (O6 era una stima nostra a fiducia bassa, O7 viene da regate in mare con onde lunghe), non nel freno. Delft, l'unica fonte con prove in vasca dietro, dice una perdita del 4-5%. Sotto gli 8 nodi le onde frenano ancora del 4% di bolina (O1): con Delft non sparisce.

**Revisione indipendente (13 dic) e passo E, scritto prima di misurarlo.** Il revisore (rapporto in `sperimentale/onde-88/REVISIONE-13dic.md`) ha confermato che il codice di D e D2 è giusto e ha trovato:
- **(grave)** con 5 onde eterne di uguale altezza, in poppa la barca si aggancia a una di loro (7 nodi 180°: 3,42 = celerità dell'onda da 2 m; 15 nodi 180°: 6,02 = onda da 6,1 m, quindi rallenta). Con 25 componenti O2 e O4 passano: erano rossi per il banco, non per la fisica;
- **(grave)** il freno di bolina dipende dalla scomposizione, perché il pettine 0,7-1,5 Tp taglia la coda corta dello spettro (17% dell'energia), dove Delft frena di più;
- **(grave)** la tabella di Delft era per 123 kg (F138), il motore pesa 160;
- **D3 va ritirata.** Il taglio z > π è da scafo a scatola, non da scafo affusolato, ed è arrivata dopo che D2 non passava O1 a 7 nodi: aggiustata per passare;
- **D2 ha una base ma la rampa (5-11 nodi) è scelta, non ricavata**, e Bautzen sta sotto la rampa. Sulle soglie fissate dopo aver visto i risultati: la conferma sui semi 11-20 qui non protegge, perché i semi cambiano le medie di meno di 0,1 punto (regola dei semi vuota per questo banco).
- **O7 non può passare con nessun freno.** La barca M in acqua piatta fa 3,696, già sotto 3,7. La regola scritta prima (riga 67) diceva: se O6 e O7 non passano insieme, si riporta e decide Ale.

**Passo E (criteri e scelte fissati prima del lancio).**
1. Mare: 30 componenti con le ampiezze di uno spettro JONSWAP (γ 3,3, Hs e Tp come prima), frequenze fra 0,75 e 3 volte quella di picco, una a caso dentro ciascuna delle 30 fasce uguali (dal seme), fasi a caso. Somma delle energie = Hs²/16.
2. D3 tolta. D2 tenuta com'è (rampa 5-11 nodi), senza ritararla su Bautzen: va controllata su un altro lago mai guardato (Lake George, quando il sito torna su).
3. Tabella di Delft rifatta per 160 kg (immersione scalata col volume).
4. Soglie O1-O8 invariate. In più un controllo dello strumento, E1: il freno medio di bolina (10 e 15 nodi, 45°) della somma delle componenti deve stare entro ±15% dell'integrale sullo spettro intero.
5. O6 e O7 si riportano come escono. In più, **soglie scritte dopo i risultati di oggi** (proposta del revisore): O6b, perdita di VMG a 15 nodi fra il 2,5% e il 10%, cioè la perdita di Delft (circa 5%) ±50%; O7b, VMG ≥ 3,70 × (1 − 0,10) = 3,33.

**Risultati del passo E (13 dic; `motore88e.js`, `banco88e_*.txt`, `e1.txt`).** Semi 1-10 e 11-20: **18 controlli su 24**, gli stessi nei due gruppi (D3 ne passava 15 e 14, novembre 12). Ora i semi danno fasce vere (per esempio 15 nodi 180°: 6,22-6,44 e 6,25-6,59), quindi la conferma conta di nuovo.
- **Passano:** O1 (sotto 8 nodi, al massimo −0,7%), O3, O4 (punte +26-30%), O8, O2 in 8 casi su 9 (poppa e lasco con 12-15 nodi da +1,3% a +6,7%), O6 a 10 nodi (4,2% e 3,9%).
- **E1 non passa per poco:** il freno dalla somma delle componenti contro lo spettro intero dà da +2,5% a +15,7%, un caso su sei sopra la soglia del 15% (10 nodi, seme 1). Lo strumento sbaglia per eccesso, quindi è un po' severo con la bolina.
- **O2 a 10 nodi 135°:** −1,1% e −1,2%, rosso in tutte le varianti. Causa non trovata (ipotesi del revisore: resistenza più che quadratica).
- **O5 rosso:** il pilota sull'onda non guadagna (da −0,5% a −1,6%). Il pilota parte da 170-175° e può poggiare solo di 5-10°: la regola non distingue «non rende» da «non può». Va rifatto il pilota, con la soglia invariata.
- **O6 a 15 nodi 6,0% e 5,9%** (soglia 8-25%, rosso) e **O7 3,473 e 3,477** (soglia 3,7, rosso, impossibile). Con le soglie scritte dopo i risultati O6b (2,5-10%) e O7b (≥ 3,33) passerebbero: **decide Ale** (regola della riga 67).

**13 dic, Ale accetta O6b e O7b** (`DECISIONI.md`). **Pilota di O5, scritto prima di rilanciare (O5b).** Il pilota di O5 parte dall'angolo migliore a prua ferma (170-175°) e può poggiare solo fino a 180°. O5b: il pilota tiene 15° più orzato del migliore a prua ferma e, quando l'onda spinge, poggia fino a 10° oltre (al massimo 180°), sempre a 15°/s. Soglia invariata: VMG di poppa del pilota maggiore di quella a prua ferma. O5 di prima resta nel banco e si riporta.

**Risultati con O5b, O6b, O7b (13 dic; `banco88e2_*.txt`, resto del banco uguale al bit al passo E).** Semi 1-10 e 11-20: **20 controlli su 29**, uguali nei due gruppi. O6b passa (perdita 6,0% e 5,9%), O7b passa (VMG 3,473 e 3,477). **O5b non passa:** il pilota a S (15° più orzato, poggia di 10° oltre il migliore a prua ferma quando l'onda spinge) perde dal 3,4% al 6,3% contro la prua ferma (10 nodi −6,3/−6,0%, 12 nodi −4,1/−3,4%, 15 nodi −4,9/−5,2%). Nel modello andare a S non rende: oggi le onde spingono la barca solo lungo la prua (niente velocità dell'acqua nell'onda, niente imbardata, niente vento apparente che cambia sull'onda). Non ho ritoccato niente per farlo passare. Errore mio, corretto prima di leggere i numeri: due controlli nuovi messi fuori dal ciclo del banco, il programma si fermava.
