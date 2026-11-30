# Voce 108, parte A rifatta (30 nov 2026, via di Ale)

Base: 1.3.88 (parte B accesa, A spenta). La parte A della 1.3.88 (gira di 30° lontano dall'altra barca per 10 s) staccava le coppie di rivali (103 -> 7) ma portava tocchi con una terza barca (S10 43 -> 52) e partenze fuori linea (433 -> 509). Proposta: `docs/PROPOSTA-VOCE-122-108.md`, parte A; il resto resta com'era.

## Due varianti (patch accanto al gioco com'è, stesse regate)

- **`linea.patch`**: come la A di prima, ma prima del via non gira se la prua nuova porta verso la linea, e mai (prima o dopo il via) se dentro 45° dalla prua nuova c'è una terza barca a meno di `R_TERZA` = 10 m: in quei casi **rallenta** (vela lasca, prua della guida di sempre) finché gli scafi sono a 2 m o per 10 s.
- **`rallenta.patch`**: prima del via rallenta sempre, dopo il via gira come la A di prima.

Costanti nuove, ipotesi nostre: `R_TERZA` 10 m, settore 45°.

## Criteri (attese nostre, scritte prima di misurare; giro «Misura», `misura_separazione.py --conf m4 --lungo`, semi 5301-5600, 900 regate)

| # | Criterio | Soglia |
| --- | --- | --- |
| S2r | Prima del via, coppie sotto 0,5 m per più di 10 s **con un rivale in colpa** (la parte A non guida il pilota: cambio dichiarato prima, sulla misura del 30 nov 103 col gioco) | al massimo 15 |
| S3 | 90% delle coppie staccate di 0,5 m | al massimo 8 s |
| S10 | Rivale in colpa che tocca una terza barca entro 10 s | non più del gioco com'è |
| F | Partenze fuori linea (`fuori`) | al massimo +5% sul gioco com'è |
| S4 | Contatti e colpa del pilota | al massimo +10% |
| — | Non arrivati, S5 | si riportano |

Si sceglie la variante che passa tutti i criteri; se nessuna, si riporta e la A resta spenta. Conferma sui semi 5601-5900 (mai guardati) per la variante scelta.

## Risultati (giri 46369254956 «linea» e 46369268258 «rallenta»; gioco 1.3.88 nello stesso giro, nessun errore)

| | gioco 1.3.88 | linea | rallenta | soglia |
| --- | --- | --- | --- | --- |
| S2r incollate, rivale in colpa | 107 | 108 | 113 | al massimo 15: **NO** |
| S3 90% staccate | 16,8 s | 13,1 s | 13,2 s | 8 s: **NO** |
| S10 terza barca | 43 | 39 | 42 | non di più: sì |
| F fuori linea | 433 | 412 | 408 | +5%: sì |
| S4 contatti / colpa del pilota | 1058 / 313 | 1064 / 329 (+5%) | 1079 / 329 | +10%: sì |
| non arrivati, S5 | 1005, 7 | 1035, 9 | 1019, 8 | si riportano |

Rallentare prima del via non stacca le barche incollate: sono già lente o ferme tutte e due. E nella variante «linea» la prua lontana dall'altra barca, prima del via, porta quasi sempre verso la linea, quindi rallenta quasi sempre. Nessuna delle due passa.

**Terza variante, `ritrovo.patch`** (stessi criteri, scritta prima di misurarla): prima del via, se la prua lontana porta verso la linea e mancano più di `T_RIPOS` = 40 s (costante che c'è già), il rivale in colpa **torna al punto di ritrovo** e rifà l'avvicinamento, cioè il riposizionamento che il gioco ha già. Se manca meno tempo, o se ha già cominciato la partenza, rallenta. Dopo il via, e per la terza barca, fa come «linea».

**«ritrovo»** (giro 46372094977): S2r 109, S3 13,2 s, S10 41, fuori linea 410, contatti 1078, colpa del pilota 327, non arrivati 1039: **NO**. Le 107 coppie incollate del gioco nascono tutte fra -40 e -10 s (mediana -21 s; 94 con le stesse mure; regole 11 e 15): sono le barche in attesa vicino alla linea, e lì il ritorno al ritrovo non scatta mai.

**Quarta e quinta variante, `margine1.patch` e `margine2.patch`** (stessi criteri, scritte prima): come «linea», ma prima del via il rivale gira verso la linea purché sia ad almeno `M_LINEA` lunghezze (1 o 2) dalla linea; più vicino rallenta. La terza barca come in «linea».

**«margine 1» e «margine 2»** (giri 46373520033 e 46373535175; gioco 1.3.88 come sopra: S2r 107, S3 16,8 s, S10 43, fuori 433, contatti 1058, colpa del pilota 313):

| | margine 1 | margine 2 | soglia |
| --- | --- | --- | --- |
| S2r | **13** | 41 | al massimo 15 |
| S3 | **6,7 s** | 8,7 s | al massimo 8 s |
| S10 | **37** | 42 | non più di 43 |
| F fuori linea | 488 (**+12,7%**) | 467 (+7,9%) | al massimo +5% |
| S4 contatti / colpa del pilota | 1043 / 327 (+4,5%) | 1051 / 328 | +10% |
| non arrivati, S5 | 982, 6 | 1004, 9 | si riportano |

«Margine 1» passa tutto tranne le partenze fuori linea (+12,7% contro +5%); «margine 2» non stacca abbastanza. La soglia non si cambia da soli: si chiede ad Ale se 55 partenze fuori linea in più su 900 regate (i rivali poi tornano indietro) valgono le coppie staccate.

## Conferma e chiusura (30 nov)

Conferma di «margine 1» sui semi mai guardati 5601-5900 (giro 46384665591): S2r 87 → 13, S3 13,0 → 6,4 s, S10 41 → **50** (non passa), fuori linea 443 → 476 (+7,4%), contatti 1125 → 1117, colpa del pilota 333 → 317. Ale accetta «margine 1» così. Nel gioco come 1.3.91 (`gioco-1.3.91.patch`). Prova scartata dopo il giro mirato: non girare verso la linea se la si toccherebbe prima dello sparo; il caso 83 non cambiava (5 su 10), perché lì la causa è uno stacco 110 s prima del via, non la virata verso la linea.
