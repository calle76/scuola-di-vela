# Prototipo 3D d'altura, passo 1 (voce 220) — proposta del 27 dicembre 2026

**Via di Ale il 27 dicembre 2026** per il First 40.7 come modello e per la prima parte (mare, cielo, tasto Misura). Risultati al §11. I §1-10 sono la proposta com'era, salvo il PC di Massimo aggiunto al §7. `index.html` e `js/` non toccati. Tutto starà in `sperimentale/altura-3d/`.

**In breve:** un cabinato da 12 metri con le misure del First 40.7, mare a onde sommate, motore three.js (licenza MIT). Per primo si fa il mare e si misura se va liscio; la barca si costruisce solo se il mare passa.

## 1. Quale barca

Certificati di stazza ORC 2022-2024, contati per numero velico diverso (archivio pubblico `jieter/orc-data`):

| Modello | Barche | Nota |
|---|---|---|
| **First 40.7** | **134** | il più numeroso di tutti; 12 m, da crociera e regata d'altura |
| First 36.7 | 132 | quasi pari, più piccola |
| First 31.7 | 98 | piccola per l'altura |
| J/109 | 74 | buona seconda scelta |

I nomi scritti in modo diverso («First 40.7 SD», «Beneteau 40.7»…) non sono sommati.

**Scelta: First 40.7.** Da un certificato: lunghezza 11,92 m, larghezza 3,77, pescaggio 2,40, dislocamento 6836 kg, randa 49 m², genoa 51, spinnaker 111. Lo stesso certificato dà la velocità prevista a 8 andature e 8 venti. È una previsione di calcolo, non una misura in mare.

**Letteratura per la fisica.** Non ho trovato uno studio con misure in mare proprio su questa barca. Ci sono però:

- **Serie di Delft**: molti scafi di cabinati provati in vasca, con forma 3D, idrostatica e resistenza in rete (4TU, doi 10.4121/21501330, 21501375, 21501402). È la fonte più ricca per lo scafo.
- **ORC VPP Documentation 2026** (F232): forze delle vele e metodo di calcolo.
- **Keuning 2006** (F196): freno delle onde sui cabinati, già in casa.
- **Masuyama, barca «Fujin»** (34 piedi): forze sulle vele misurate in mare e simulazione della virata. Da leggere.

**Nel gioco la barca non avrà nome né marchio:** «cabinato di 12 metri», disegno nostro, senza loghi.

## 2. Quale regata, e il meteo (serve al passo 3)

**Scelta: il percorso della Rolex Middle Sea Race**, un giro della Sicilia con partenza e arrivo a Malta. È vicina, ha vulcani e isole da disegnare e passa per lo Stretto di Messina. Alternative: Fastnet, Caribbean 600.

| Dato | Dove | Si può usare? |
|---|---|---|
| Vento e onde ora per ora, anni passati | Open-Meteo (provato: risponde al largo della Sicilia) | sì: CC BY 4.0, gratis se non commerciale, con citazione e link |
| Lo stesso, alla fonte | ERA5, Copernicus | sì, CC BY 4.0 con citazione; per le onde licenza da ricontrollare |
| Percorso | istruzioni di regata | sì, sono fatti; il nome della regata nel gioco no |
| **Posizioni delle barche** | YB Tracking | **no senza permesso scritto**: vietano scarico automatico e ridistribuzione |

Per i rivali veri bisognerebbe quindi scrivere a YB o all'organizzatore. Il meteo basta per rigiocare «quel giorno».

## 3. Motore 3D

**three.js**, versione r188 (21 dicembre 2026), licenza MIT: si può usare e distribuire tenendo l'avviso di licenza. Una copia sta nella cartella, niente rete. Da r163 richiede WebGL 2. Lo impacchetto in un file normale, così la pagina si apre anche col doppio clic.

Babylon.js è una buona alternativa, ma più grande di quanto serve; scrivere tutto a mano costerebbe troppo.

**Il tuo PC, provato oggi** (Quadro FX 4800, schermo 1360x768): un disegno a pieno campo 1360x650 con 0, 8 e 24 onde per punto.

| Browser | WebGL 2 | Tempo per fotogramma (mediana) |
|---|---|---|
| Chrome | sì, con la scheda video | 16,7 ms in tutti e tre i casi (60 al secondo) |
| Firefox | sì | 50 ms in tutti e tre i casi (20 al secondo), anche a carico zero |

È una prova di pochi secondi per caso, non il prototipo: dice che si può provare, non che andrà liscio. Il Firefox è quello dei collaudi, non il tuo, e il tempo può dipendere dalla prova stessa. **Il PC di Lucio non lo conosco.**

## 4. La barca

- **Scafo** dalle sezioni di uno scafo di Delft con proporzioni vicine, portato alle misure del §1. Oggi il sito 4TU è in manutenzione: forma e licenza dei file di forma **non verificate**. Se non vanno bene, sezioni disegnate da noi.
- **Costruita con uno script**, non a mano: ogni misura si corregge e si rifà uguale. Blender non è installato e, che io ricordi, le versioni nuove vogliono una scheda più recente della tua; se servirà, si può usare senza finestra.
- **Particolari:** coperta, tuga con oblò, pozzetto, due ruote o barra (da vedere sulle foto), winch, candelieri e draglie, pulpiti, albero con crocette, sartie, boma, bulbo e timone. Randa e genoa con pancia, svergolamento, stecche e cuciture.
- **Luce:** ombre delle vele sulla coperta, vele un po' trasparenti in controluce.
- **Tetto di peso:** 60.000 triangoli e 40 chiamate di disegno (ipotesi nostra).
- Il timoniere non c'è in questo passo.

## 5. Il mare

- **Onde sommate** (Gerstner), direzione e altezza ricavate da uno spettro per il vento scelto: circa 12 grandi muovono la superficie, le piccole sono solo luce e rilievo.
- La **stessa formula** muove acqua e barca: lo scafo galleggia sull'onda che si vede.
- **Colore:** riflesso del cielo secondo l'angolo, scia di sole, verde nelle creste, schiuma dove l'onda è ripida, scia e baffo di prua legati alla velocità.
- **Cielo** calcolato con sole spostabile (mattina, mezzogiorno, tramonto), foschia all'orizzonte.
- Scartato per ora il mare con trasformata di Fourier: più bello da vicino, ma più pesante per la tua scheda. Resta la riserva se le onde sembrano ripetersi.

## 6. Comandi e fisica (semplice e dichiarata)

Timone con le frecce; telecamera col mouse (gira, avvicina) e un tasto per il giro automatico. Vento costante di 12 nodi, vele che si regolano da sole.

| Cosa | Come | Ipotesi nostra |
|---|---|---|
| Velocità | tende alla velocità della sua andatura, con ritardo da massa e resistenza | curva scritta da noi; il certificato serve solo da confronto |
| Rotta | il timone fa girare in proporzione alla velocità, con inerzia | tempi di risposta |
| Sbandamento | spinta laterale contro raddrizzamento | sbandamento di bolina |
| Beccheggio, rollio, sussulto | altezza dell'onda in più punti dello scafo, molla e freno | molle e freni |

Mancano, e la pagina lo scriverà: scarroccio, straorza, regolazione vele, raffiche, corrente, freno d'onda. La fisica vera è il passo 2.

## 7. Come si misura se va liscio

La pagina avrà un tasto **«Misura»**: 60 secondi sempre uguali (stesse onde, stesso giro di telecamera, stessa rotta), poi un riquadro da copiare con tempi, browser, scheda video e risoluzione. Lucio apre la pagina, preme il tasto e manda il testo. Tre livelli di qualità, scelti a mano; la misura dice sempre quale.

**Soglie, scritte prima (attese nostre). Tre giri di fila, devono passare tutti:**

**PC di prova: tre** (Ale, 27 dicembre): Ale, Lucio e Massimo. Per Massimo valgono le soglie di Lucio; PC e browser di Lucio e Massimo li dirà Ale.

| | Criterio | Ale (Chrome) | Lucio (Firefox), Massimo |
|---|---|---|---|
| L1 | Mediana del fotogramma | ≤ 17,5 ms | ≤ 17,5 ms |
| L2 | 95 fotogrammi su 100 sotto | 25 ms | 25 ms |
| L3 | Fotogrammi oltre 100 ms, tolti i primi 5 s | 0 | 0 |
| L4 | Fotogrammi contati in 60 s (la misura ha misurato) | ≥ 1800 | ≥ 1800 |
| L5 | Qualità con cui passa | almeno media | almeno media |
| L6 | Avvio della pagina | ≤ 10 s | ≤ 10 s |
| L7 | Temperatura del processore in 10 minuti | ≤ 72 °C | non misurata |

- **Ripiego dichiarato:** mediana ≤ 33,4 ms e 95% ≤ 50 ms vuol dire «giocabile, non liscio»: decide Ale, non conta come passato.
- Se passa solo con la qualità bassa: non passato.
- Se lo schermo di Lucio non è a 60 Hz lo scrivo e L1 si legge su quello.

**Fisica e immagine:**

| | Criterio | Soglia |
|---|---|---|
| F1 | Velocità a 12 nodi contro il certificato, 8 andature da 52° a 150° (da 7,28 a 8,22 nodi) | entro 15% in tutte |
| F2 | Rotta tenuta 10 minuti, 20 mari con seme fisso: valori impossibili o ribaltamenti | 0 su 20 |
| F3 | Stessa manovra a 30 e 60 fotogrammi al secondo: rotta finale | entro 2° |
| F4 | Acqua che entra in coperta o pozzetto attraverso lo scafo, 200 immagini a caso | 0 |
| B1 | «È bello?»: Ale e Lucio, 6 immagini fisse e 2 minuti di gioco | sì di tutti e due |

## 8. Ordine, con una fermata in mezzo

1. **Mare e cielo**, più una sagoma semplice al posto della barca, e il tasto Misura. **Fermata:** si misura sui due PC. Se L1-L3 non passano, si alleggerisce il mare o si chiude qui, prima di spendere sulla barca.
2. **Barca**, luce e ombre.
3. **Movimento, timone, telecamera**, scia.
4. Misure del §7, revisore a contesto pulito, immagini per Ale.

## 9. Rischi

- **La tua scheda è del 2008.** Ombre e trasparenze possono costare molto più della prova di oggi.
- **Lucio in Firefox:** se lì l'accelerazione è spenta, il 3D scatterà comunque.
- **«Fatto molto bene»** dipende dai particolari della barca: è la parte più lunga e quella dove rischio di più. Senza foto di riferimento verrebbe generica.
- Il certificato ORC è un dato pubblico, ma la licenza dei numeri non è chiara (il MIT dell'archivio copre il programma): si usa per confronto, non si copia la tabella nel gioco.

## 10. Fonti

- three.js: https://github.com/mrdoob/three.js (licenza letta); WebGL 2 da r163: https://github.com/mrdoob/three.js/wiki/Migration-Guide (dal riassunto della ricerca)
- Certificati ORC: https://github.com/jieter/orc-data (file ALL2022, ALL2023 e ALL2024 contati)
- Serie di Delft: https://doi.org/10.4121/21501330, https://doi.org/10.4121/21501375, https://doi.org/10.4121/21501402 (**solo dal riassunto della ricerca, sito in manutenzione**)
- Masuyama e altri, «Tacking Simulation of Sailing Yachts», SNAME 1995 (**non letto**)
- Open-Meteo: https://open-meteo.com/en/licence e https://open-meteo.com/en/terms (letti da un agente)
- ERA5: https://apps.ecmwf.int/datasets/licences/era5 (dal riassunto della ricerca)
- YB Tracking: https://www.ybtracking.com/raceviewerdatatermsofuse (letto da un agente)

## 11. Prima parte: che cosa è venuto fuori (27 dicembre 2026)

**Fatto:** mare, cielo con nuvole, tre posizioni del sole, sagoma della barca con ombre, scia, telecamera, tasto «Misura». Pagina: https://calle76.github.io/scuola-di-vela/sperimentale/altura-3d/

**PC di Ale, Chrome, qualità media, finestra 1360x650, tre giri da 60 s: esito «giocabile, non liscio».**

| Criterio | Soglia | Primo tentativo | Ultimo |
|---|---|---|---|
| Fotogrammi al secondo (non è una soglia) | — | 31 | 52 |
| L1 mediana | ≤ 17,5 ms | 33,3 **no** | 16,7 sì |
| L2 95 su 100 | ≤ 25 ms | 50 **no** | 33,4 **no** |
| L3 oltre 100 ms | 0 | 0 sì | 0 sì |
| L4 contati in 60 s | ≥ 1800 | 1857-1861 sì | 3098-3106 sì |
| L6 avvio | ≤ 10 s | 1,4 s sì | 1,4 s sì |
| L7 temperatura in 10 minuti | ≤ 72 °C | non fatta | non fatta (picco 51 °C in circa 5 minuti di prove) |

Le misure ufficiali in Chrome sono state quattro, una dopo ogni alleggerimento: 31, 43, 45, 52 al secondo. Durante la prima Ale aveva un altro browser aperto: può averla peggiorata.

**Firefox sullo stesso PC** (quello dei collaudi, un giro solo): 13 al secondo in media, 20 in bassa. Non passa. Non dice nulla di sicuro sul PC di Lucio.

**Misura di Ale, a mano, nel suo Chrome (27 dicembre, 16:55): esito «LISCIO», passano L1-L6.** Tre giri: 58,4, 58,4 e 58,5 al secondo; mediana 16,7 ms, 95% 16,8, 99% 33,3, massimo 50,1; nessuno oltre 100 ms; avvio 2,0 s; finestra 1360x628; un altro terminale aperto. **Vale questa**, perché è il browser con cui si gioca; quella qui sopra è di un Chrome comandato dallo script. Perché lo script vada più piano non è verificato. Resta da fare L7 (temperatura in 10 minuti).

**Che cosa ho cambiato per alleggerire:**
- rete del mare più rada lontano, e disegnata solo dove guarda la telecamera;
- onde lunghe calcolate ai vertici; sole e scia solo dove servono;
- ombre da una copia più semplice delle forme; materiali opachi per vele e coperta;
- **la qualità «media» liscia i bordi con un ritocco dell'immagine (FXAA) invece che con la scheda video (MSAA).** È un cambio deciso dopo aver visto i risultati: i cavi sottili diventano tratteggiati. La qualità alta tiene il metodo di prima.

**Che cosa non c'è:** riflesso della barca nell'acqua (costerebbe), ombra delle vele sull'acqua, timone. Il triangolino in basso allo specchio di poppa e i bordi a dentelli delle ombre sulle vele sono difetti della sagoma.

**Rischio per la seconda parte:** sul PC di Ale il margine è poco (un fotogramma su cento arriva a 33 ms). La sagoma pesa già quanto il tetto del §4 per i triangoli, ma la barca vera avrà materiali più ricchi.

**Misure di Lucio e Massimo** (arrivate il 31 dicembre, nel file `ALTURA 3D.odt`; tre giri da 60 s, qualità media):

| Criterio | Soglia | Lucio (27 dic, Firefox 153) | Massimo (30 dic, Edge 159) |
|---|---|---|---|
| Fotogrammi al secondo (non è una soglia) | — | 60,0 / 59,9 / 59,5 | 60,0 / 60,0 / 60,0 |
| L1 mediana | ≤ 17,5 ms | 16,7 sì | 16,7 sì |
| L2 95 su 100 | ≤ 25 ms | 16,7 sì | 16,9 / 16,8 / 16,8 sì |
| L3 oltre 100 ms dopo 5 s | 0 | 0 sì | 0 sì |
| L4 contati in 60 s | ≥ 1800 | 3601 / 3594 / 3568 sì | 3598 / 3599 / 3600 sì |
| L5 qualità | almeno media | media sì | media sì |
| L6 avvio | ≤ 10 s | 6,1 s sì | **43,2 s no** |
| 99 su 100 / massimo (non sono soglie) | — | 16,7-26,1 / 22,4-66,6 ms | 16,9-17,1 / 17,6-33,3 ms |
| Esito della pagina | — | liscio | giocabile, non liscio |

- Lucio: Intel HD Graphics (Firefox non dice quale precisamente), disegno 1920x947. Massimo: Intel UHD Graphics, disegno 1536x703. Tutti e due: 4 fili del processore, circa 92.000 triangoli, 64 chiamate di disegno.
- **I 43,2 s di Massimo sono l'unica soglia mancata; la causa non è verificata.** L'«avvio» va dall'apertura della pagina al primo disegno: comprende lo scaricamento (circa 610 KB), la preparazione della scheda video e l'eventuale tempo con la pagina in secondo piano (il browser non disegna, e prima del tasto Misura la pagina non se ne accorge). Per capirlo: Massimo ricarica due volte, tenendo la pagina davanti, e conta i secondi della scritta «Sto preparando il mare…».

**La barca si può fare?** Sì per la fermata del §8: L1-L3 passano sui tre PC (su quello di Ale con la sua misura a mano). Restano aperti L6 di Massimo (con il ripiego del §7 «decide Ale») e L7 sul PC di Ale. La barca aggiunge materiali e disegno: si rimisura, prima sul PC di Ale, che ha il margine più stretto (99 su 100 a 33,3 ms).

**Riferimenti della barca** (31 dicembre): disegni e foto del First 40.7 in `riferimenti/galleria.html`, solo sul PC di Ale (sono di altri: la cartella è fuori da git). Fonti: [Yachtsnet](https://mail.yachtsnet.co.uk/archives/beneteau-first-40-7/first-40-7.htm), [Practical Sailor](https://www.practical-sailor.com/sailboat-reviews/beneteau-40-7/), [Yachting World](https://www.yachtingworld.com/reviews/boat-tests/beneteau-first-40-7-review-from-the-archive), [Farr](https://www.farrdesign.com/yacht/354), [boat-specs](https://www.boat-specs.com/sailing/sailboats/beneteau/first-40-7-deep-draft). Visto nelle foto: **una ruota sola**, grande, con il trasto della randa subito a proravia (chiude il «due ruote o barra» del §4).

**Ale, 31 dicembre:** per ora non si va avanti, si aggiornano solo i documenti. La barca non è iniziata.

**Ricostruire la pagina:** `bash costruisci.sh CARTELLA`; controlli dei conti: `node prova_conti.mjs` (11 controlli, tutti verdi).
