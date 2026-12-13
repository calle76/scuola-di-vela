# Proposta: onde, passo F (voce 88, fermata 1)

Scritta il 13 dicembre 2026 (Opus), su decisione di Ale dello stesso giorno (`DECISIONI.md`: «Ok la prima»). **Solo proposta: niente codice, né in `js/` né sul banco.** Si parte da `PROPOSTA-ONDE.md` (fine: passo E, 20 controlli su 29) e da `sperimentale/onde-88/REVISIONE-13dic.md`.

## Perché

Sul banco andare a S non rende: il pilota che orza e poggia sull'onda perde dal 3,4 al 6,3% di VMG in poppa rispetto alla prua ferma (O5b, `banco88e2_*.txt`). Prima di portare le onde nel gioco Ale vuole sapere se questo dipende dalla fisica che manca o dal pilota troppo semplice. Nel gioco conta: la lezione delle S (voce 87) e l'aiuto «prendi l'onda» si fanno solo se la tecnica rende per ragioni fisiche.

## Cosa manca oggi nel modello (motore del passo E)

1. **L'acqua nell'onda sta ferma.** Nelle onde vere l'acqua gira: sulla cresta va avanti con l'onda, nel cavo torna indietro (velocità orbitale). Oggi lo scafo, la deriva e il timone «sentono» la velocità della barca sul fondo, non quella rispetto all'acqua. Al suo posto c'è solo la spinta di Froude-Krylov (peso × pendenza, F141).
2. **Le onde vanno tutte nella stessa direzione** (onde «a cresta lunga», tutte dove va il vento). Le onde vere di un lago arrivano da un ventaglio di direzioni attorno al vento (onde «a cresta corta»). Con le onde tutte uguali, chi orza di 15° si mette di traverso a tutte. Nel mare vero, invece, si mette in poppa a una parte di loro.
3. **L'onda non fa girare la barca** (niente imbardata dall'onda: l'orza in poppa, la straorzata).
4. **Il vento apparente sull'onda c'è già in parte.** Il motore lo calcola dalla velocità della barca sul fondo, quindi quando l'onda spinge la barca avanti il vento apparente cambia già. Manca solo il pezzo che viene dal punto 1 (la barca va più veloce sul fondo perché va più veloce l'acqua).

## Un conto prima di tutto (onde del banco, SPM con 5 km e rampa D2)

| Vento | Hs | Onda di picco: lunghezza / velocità | Velocità dell'acqua (scarto tipo), mediata sullo scafo | Poppa piena in acqua piatta | Onda più veloce della barca di |
|---|---|---|---|---|---|
| 10 nodi | 0,16 m | 5,4 m / 5,7 nodi | 0,14 m/s (0,06 sullo scafo) | 4,5 nodi | 1,2 nodi |
| 12 nodi | 0,24 m | 6,3 m / 6,1 nodi | 0,19 m/s (0,11) | 5,1 nodi | 1,0 nodi |
| 15 nodi | 0,32 m | 7,6 m / 6,7 nodi | 0,23 m/s (0,16) | 6,2 nodi | 0,5 nodi |

**Cosa dice (previsione, scritta prima di misurare).** La velocità dell'acqua è piccola rispetto a quanto l'onda va più veloce della barca. Da sola dovrebbe cambiare poco: forse qualche decimo di punto a 15 nodi, quasi niente a 10. **Mi aspetto che il punto 1 da solo non faccia rendere le S.** Il punto 2 può contare di più, perché cambia la geometria proprio della manovra delle S. Lo scrivo adesso, così il risultato non si può raccontare dopo.

## Il modello (il più semplice con una base)

**F-a, la velocità dell'acqua nell'onda.** Teoria lineare delle onde in acqua profonda (Airy): ogni componente fa girare l'acqua con velocità orizzontale `a·ω·cos(fase)` nella direzione dell'onda, ridotta con la profondità come `e^(−k·z)`.
- La velocità si media sulla lunghezza dello scafo con lo stesso fattore sinc(kL/2) della spinta di oggi, e si prende a metà immersione (T/2, circa 4 cm). È un'**ipotesi** coerente con la spinta di oggi. La riduzione con la profondità vale meno del 5%.
- Le forze dell'acqua (resistenza dello scafo, resistenza indotta, deriva, timone, scarroccio) si calcolano sulla **velocità rispetto all'acqua**. Il vento apparente e la posizione si calcolano sulla **velocità sul fondo** (velocità rispetto all'acqua + velocità dell'acqua).
- **Attenzione a non contare due volte.** Per uno scafo corto rispetto all'onda, la spinta di Froude-Krylov è proprio la forza che fa accelerare la barca insieme all'acqua (con ω² = g·k, peso × pendenza = massa × accelerazione dell'acqua). Quindi nell'equazione scritta rispetto all'acqua la spinta di oggi va tolta della parte che diventa «l'acqua che si muove», e resta solo la differenza dovuta allo scafo lungo e alla direzione. Il controllo F0 (sotto) dice se è fatto bene.
- La componente della velocità dell'acqua di traverso alla prua entra nello scarroccio. La velocità verticale resta fuori. Fuori anche la massa aggiunta (pochi punti percentuali della massa, la segnalava il revisore): si dichiara.

**F-b, le onde a cresta corta.** Le stesse 30 componenti JONSWAP del passo E, ognuna con una direzione sua presa dal seme, distribuite attorno al vento con una legge di ventaglio standard (cos^(2s) del mezzo angolo, s dalla frequenza secondo Mitsuyasu). **La fonte va presa prima di scrivere codice**: il Coastal Engineering Manual (US Army Corps of Engineers, opera pubblica) la riporta nella parte II-1/II-2. Se nella fase 0 non la trovo scritta e leggibile, F-b non si fa e lo dico. La spinta di Froude-Krylov e la resistenza di Delft si calcolano componente per componente con il loro angolo, come già succede per la bolina.

**F-c, l'imbardata dall'onda: non in questo passo.** Serve un momento d'imbardata dall'onda (lo scafo inclinato sul fianco dell'onda che orza o poggia), e non ho una fonte per uno scafo di deriva. Nel mare vero rende le S **più difficili**, non più redditizie: non può essere la causa di O5b. Si riapre solo se F-a e F-b fanno rendere le S e poi nel gioco la barca risulta troppo docile in poppa con le onde.

**Il pilota (O5c, la tecnica).** Il pilota di O5b è uno solo, scelto a occhio. Per sapere se le S rendono serve una famiglia di piloti, scritta adesso:
- prua di base orzata di d0 = 0, 10, 20° rispetto alla migliore a prua ferma;
- quando la poppa si alza (spinta dell'onda in avanti), poggia di d1 = 5, 10, 20° oltre la base (al massimo 180°);
- prua che gira al massimo di 15 o 30°/s.

Sono 18 piloti. Il riferimento resta la prua ferma migliore fra 135° e 180°, come in O5. Il migliore si **sceglie sui semi 1-10** e si **controlla sui semi 11-20**, mai guardati (regola dei semi). La scotta resta fissa, la migliore in acqua piatta per la prua di base, come in O5. La pompata (una per onda, regola 42) resta fuori: è tecnica del giocatore, non del motore.

## Costanti nuove

| Costante | Valore | Fonte o ipotesi |
|---|---|---|
| Velocità orbitale | a·ω·e^(−k·T/2) | teoria lineare (CEM parte II-1; da citare dopo la fase 0) |
| Immersione T | 0,086 m | da F138 (B/T 12,9) |
| Media sullo scafo della velocità dell'acqua | sinc(kL/2), come la spinta | **ipotesi** |
| Ventaglio delle direzioni (solo F-b) | cos^(2s), s di Mitsuyasu | CEM (da verificare nella fase 0) |
| Famiglia dei piloti | 18, griglia qui sopra | **ipotesi** (è la tecnica, non la fisica) |

Nessuna taratura: niente che si scelga guardando i risultati.

## Criteri (attese nostre, scritte prima)

Banco del passo E (`motore88e.js` + `banco88.js`), semi 1-10 per la misura e 11-20 per la conferma. Un criterio passa se passa in tutti e due i gruppi. Tutti i numeri si riportano come escono.

| | Criterio | Soglia | Perché |
|---|---|---|---|
| F0 | **Controllo dello strumento:** barca senza vela e senza vento, ferma nelle onde di 12 e 15 nodi | deriva media sul fondo fra 0 e 3 volte la deriva di Stokes dello spettro (0,02-0,03 m/s); oscillazione della velocità sul fondo entro ±30% di quella dell'acqua mediata sullo scafo | se la spinta fosse contata due volte, la barca oscillerebbe il doppio |
| F1 | F-a e F-b con le onde spente | identiche al bit al passo E (e quindi a M) | non-regressione |
| F2 | I 20 controlli verdi del passo E (O1, O2 8 su 9, O3, O4, O6 a 10 nodi, O6b, O7b, O8) | restano verdi | il passo F non deve rompere la bolina né la poppa a prua ferma |
| F3 | O5 e O5b | soglie invariate (pilota > prua ferma) | si riportano |
| F4 | **O5c, le S rendono** | il miglior pilota della famiglia, scelto sui semi 1-10, sui semi 11-20 guadagna **almeno +1%** di VMG di poppa sulla prua ferma, a 12 e 15 nodi | sotto l'1% non c'è niente da insegnare: è la grandezza dello sbaglio fra un seme e l'altro |
| F5 | Le S non rendono troppo | guadagno di O5c **non oltre +12%** | il +19% di Schutt (F109) viene in gran parte dal rollio e dal vento apparente in acqua quasi piatta (voce 86), non dalle onde |
| F6 | Punte | la punta mediana in poppa con 15 nodi non oltre +60% sull'acqua piatta | oggi +29%; la prova grezza diceva 30-50% |
| F7 | 10 nodi | O5c riportato, senza soglia | con le onde 1,2 nodi più veloci della barca, che le S non rendano è plausibile (F144: «le onde passano sotto la barca») |

**Lettura dei risultati, scritta prima.**
- **F4 passa con F-a o F-b:** le S rendono per una ragione fisica. Si dice quale delle due la dà, e il passo dopo è la proposta per il gioco (motore, disegno, aiuto, voce 87).
- **F4 non passa con nessuna delle due:** nel modello le S in onde corte di lago non rendono per le onde. Il guadagno delle S andrebbe cercato nella voce 86 (rollio e vento apparente, Schutt), non qui. Si riporta, e decide Ale se le onde entrano nel gioco lo stesso (come fisica, senza la lezione delle S).
- **F2 si rompe:** non si ritocca niente. Si riporta quale controllo e di quanto.

## Lavoro

1. **Fase 0, ricerca breve (un'ora).** Formule della velocità orbitale e del ventaglio delle direzioni da una fonte pubblica (CEM), da aggiungere in `FONTI-PUBBLICHE.md`. Un'occhiata a Spyrou e altri sul surf in mari irregolari («celerità istantanea», in `LIBRERIA.md`), solo per vedere se trattano la velocità dell'acqua.
2. **Banco.** `fa_motore88.py` scrive `motore88f.js` con due interruttori (F-a; F-a + F-b). `banco88.js` riceve F0, O5c, F5 e F6. Tutte le varianti in un lancio, col freno (`tests/freno.py 64 55`), una misura per volta. `js/` non si tocca.
3. **Revisione indipendente** prima di riportare: un revisore separato rilegge il codice di F-a, cioè il punto del doppio conteggio.
4. **Fermata 2:** rapporto con i numeri, poi decide Ale.

## Rischi

- **Doppio conteggio** della spinta dell'onda: è l'errore più probabile. Lo guarda F0, e dopo il revisore.
- **F-b cambia anche la bolina:** onde da direzioni diverse frenano in modo diverso (la tabella di Delft dipende dall'angolo). F2 lo vede; se O6b esce, si riporta.
- **La famiglia dei piloti** sceglie il migliore su 18: un po' di fortuna nella scelta c'è sempre. Per questo il controllo si fa sui semi 11-20 e serve almeno +1%.
- **Nel gioco**, dopo: la velocità mostrata al giocatore (sul fondo o rispetto all'acqua), la moviola (ricalcola?) e i rivali, che hanno la stessa fisica ma non sanno fare le S. Sono cose del passo dopo, qui solo segnate.
- **Costo:** banco leggero (node, minuti); nel gioco 30 componenti per barca per passo, già oggi calcolate per la spinta.

## Cosa serve da Ale

1. Il via al passo F sul banco (fase 0 + F-a + F-b + famiglia di piloti), oppure solo F-a.
2. Niente altro: le costanti sono di fonte o dichiarate, e nessuna si sceglie dopo aver visto i numeri.

## Esito (13 dicembre 2026; via di Ale «f banco intero»; il gioco non cambia)

**Fase 0.** Fonti: Coastal Engineering Manual (F199, pubblico dominio): velocità dell'acqua eq. II-1-22; ventaglio delle direzioni II-1-166/167/168 («da validare con misure»). Scelta scritta prima di misurare: F-b col s_max della II-1-168 (dal vento e dal picco: viene 1,5-2,8, larghissimo) per il verdetto, s_max = 10 (Goda e Suzuki) solo come sensibilità («ab10»).

**Strumenti.** `fa_motore88f.py` scrive `motore88f.js` da `motore88e.js` (interruttore `ONDE_F`: vuoto = passo E, «a», «ab», «ab10»); `banco88f.js` = `banco88.js` + F0, F5, F6, O5c, velocità sul fondo; `f0_passo.js` (F0 col passo di calcolo scelto, aggiunto dopo, sotto); `sonda_f0.js` (diagnosi). Uscite `banco88f*_*.txt`.

**F1 (passo F spento = passo E al bit): passa** (diff di `banco88.js` con `motore88f.js` contro `banco88e2_misura.txt`: cambia solo la riga della temperatura).

**F0 non passa col passo del banco (0,05 s), per il metro e non per la fisica.** La barca senza vento va all'indietro di 0,03-0,14 m/s in tutte le varianti, e anche nel motore del passo E senza velocità dell'acqua (0,06-0,12 m/s): con 0,05 s le onde corte (periodo 0,5-0,7 s) si integrano male. Il rapporto delle oscillazioni invece passa sempre (1,01-1,08; il revisore: togliendo la correzione per il doppio conteggio va a 2,07, quindi il controllo lo vede). **Aggiunto dopo aver visto il rosso, dichiarato:** F0 col passo 0,00125 s (il gioco calcola a circa 0,004-0,006 s), semi 1 e 11, stesse soglie: **8 su 8** (deriva in avanti 0,012-0,034 m/s, 0,2-0,5 volte la deriva di Stokes; rapporto 1,05-1,08). Con la barca in moto il passo cambia le velocità di meno dello 0,1% (5 casi; il revisore: VMG 6,1441 / 6,1443 a 0,05 / 0,00125 s): i numeri del banco restano buoni.

**F4 (O5c, le S rendono almeno +1%): non passa in nessuna variante.** Miglior pilota scelto sui semi 1-10, controllato sugli 11-20, contro la prua ferma:

| Spazio d'acqua | Variante | 10 nodi (F7, solo riportato) | 12 nodi | 15 nodi |
|---|---|---|---|---|
| 5 km | F-a | −0,4% | −0,1% | −0,3% |
| 5 km | F-b (II-1-168) | −0,6% | −0,0% | +0,1% |
| 5 km | F-b, s_max 10 | +0,1% | −0,8% | −1,5% |
| 1 km (vento da terra) | F-a / F-b | −0,6% / −1,5% | −0,2% / −1,0% | −0,3% / −0,3% |
| 50 km (vento dal mare) | F-a / F-b | −0,0% / −0,1% | −0,5% / −0,7% | −0,2% / −1,1% |

Il revisore ha notato che la prua ferma di riferimento si riscegli sui semi 11-20 (sfavorisce il pilota fino a circa 0,5%): nei casi a 5 km l'angolo scelto sui semi 1-10 coincide con quello degli 11-20 (175°), salvo F-b s_max 10 a 12 nodi; il verdetto non cambia. O5c e F5 usano sempre i semi 1-10 e 11-20, quindi i lanci «conferma» li ripetono uguali (detto dal revisore).

**F5 (non oltre +12%) e F6 (punte non oltre +60%): passano ovunque.** **F2 (i 20 verdi del passo E restano verdi), a 5 km:** F-a sì (stessi rossi del passo E); F-b no: O2 15 nodi 135° (−1,2% e −1,9%), nella conferma anche O2 10 nodi 135° e 15 nodi 150°, e O6 10 nodi nella misura (2,5% contro 3%). Con F-b le onde arrivano anche di traverso e controvento (il revisore: con s_max della II-1-168 il 16-20% dell'energia va controvento) e frenano poppa e lasco.

**Spazio d'acqua (aggiunto su richiesta di Ale, solo riportato, soglie come sopra).** Con 1 km le onde (2-2,6 m, 3,3-3,9 nodi) sono più lente della barca in poppa: nessun guadagno (O2 da −1,2% a 0%), punte +2-5% (O4 rosso), bolina quasi senza freno (O6 0,8-4%). Con 50 km (onde di 0,5-1 m, lunghe 25-35 m, 12-14 nodi) le onde passano sotto la barca: in poppa le medie cambiano poco, le punte sì (fino a +28%), la bolina perde il 3-4%.

**Lettura (scritta prima: «F4 non passa con nessuna delle due: nel modello le S in onde corte di lago non rendono per le onde»).** Vale anche con 1 e 50 km. Il guadagno delle S, se c'è, va cercato nella voce 86 (rollio e vento apparente, Schutt) o in quello che il modello non ha (imbardata, pompata, planata). **Decide Ale** se le onde entrano nel gioco come fisica (consiglio di Claude: F-a, che non rompe niente del passo E e mette l'acqua che si muove; spazio d'acqua secondo la giornata da decidere a parte), e cosa fare della voce 87 (lezione delle S): con questa fisica la lezione non avrebbe niente da far vedere.

**Revisione indipendente (fatta prima di riportare):** nessun errore grave nel codice; segni, fasi e nessun doppio conteggio confermati (prova del mutante). Da dichiarare: e^(−kT/2) solo sulla velocità dell'acqua e non sulla spinta (+4,7% di oscillazione); velocità di traverso presa a 4 cm, mentre deriva e timone lavorano più in basso; massa aggiunta esclusa; il salto della velocità rispetto all'acqua quando gira la prua non ha un segno fisso (±1% seme per seme con F-b).
