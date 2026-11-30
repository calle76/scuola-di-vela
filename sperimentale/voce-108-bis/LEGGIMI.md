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
