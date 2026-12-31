# Terza barca (129): secondo modello delle velocità

Segue `PRIMO-MODELLO.md`. Codice: `modello_velocita_2.py`. Sempre un conto fermo, fuori dal gioco.

## Cosa cambia
- **Raddrizzamento, una regola per tutte le barche:** al trapezio il peso sta a mezza larghezza + 0,95 m; seduti fuori bordo a mezza larghezza + 0,35 m (ipotesi). Lo 0,95 viene da F281: 2 m su una barca larga 2,10. Per il 49er fa **2,40 m**, non i 2,0 indicati nel primo rapporto, che non tenevano conto delle ali.
- **Lasco della randa** (F17): di bolina si può ridurre l'angolo della randa, oltre a smagrire le vele.
- **Aria su scafo, albero e persone** calcolata dalla larghezza, come in F17 e nei documenti ORC, invece di un numero fisso.
- **Taratura:** ancora un solo numero (moltiplicatore della resistenza), sul 49er con F230 e con F287 fino a 13,5 nodi.
- Ipotesi sulle barche nuove: equipaggio 29er 130 kg (uno al trapezio, uno seduto), RS800 140 kg (due al trapezio); RS800 randa 11,8 e fiocco 4,2 (la fonte dà 16 in tutto), albero 7,0 m; braccio in proporzione all'altezza.

## Prova, scritta prima di calcolare e prima di aprire i grafici della 29er
| | Criterio (soglie nostre) |
|---|---|
| D1 | 29er, velocità misurate in acqua (Klampfer, tesi di Vienna 2018, figure 40, 42, 44, armo normale; centro dei punti): bolina a 7 e 9 nodi, poppa a 11. Scarto medio entro il 12%, nessuno oltre il 20%. Qui niente 95%: sono tratti senza manovre |
| D2 | Rapporto dei tempi su un bastone, vento 7 nodi, contro i compensi americani (F123, fascia 2): 29er/49er 1,217 e RS800/49er 1,113. Scarto entro l'8% tutti e due |
| D3 | 49erFX, stesse soglie di C1 e C2. **Non è una prova pulita:** l'abbiamo già guardata |
| D4 | Moltiplicatore fra 0,7 e 1,3, estremi esclusi |
| D5 | Angolo migliore in poppa fra 125° e 150° per 29er, RS800 e 49er |

## Risultati (1° gennaio 2027)
Criteri, codice e previsioni sulla 29er precedono la lettura dei grafici (commit `8a952ac`; previsioni in `modello_velocita_2.txt`, misure in `leggi_29er.txt`). **Non passa: tre criteri su cinque falliscono, due di poco.**

| | Esito |
|---|---|
| D1 29er in acqua | **Non passa.** Bolina 7 nodi: 5,15 contro 4,25 (+21%); bolina 9 nodi: 6,71 contro 8,51 (−21%); poppa 11 nodi: 10,40 contro 10,32 (+1%). Medio 14,4% (limite 12), massimo 21% (limite 20) |
| D2 tempi in regata | **Passa.** 29er/49er 1,217 contro 1,217 (0%); RS800/49er 1,134 contro 1,113 (+1,9%) |
| D3 49erFX | **Non passa, di poco.** Utile: medio 10,4%, massimo 20,8%. Barca: medio 8,6%, massimo 22,1%. Prima erano 13,7 e 27, 11,9 e 34 |
| D4 moltiplicatore | **Non passa:** 0,55. Lo scafo preso da F179 in proporzione al peso frena quasi il doppio di quanto serve |
| D5 angoli in poppa | Passa: 140°, 146°, 146° |

Sul 49er, i dieci casi usati per regolare: scarto medio 7% circa, massimo 16% (poppa a 6,5 nodi).

## Quanto pesano
- I due errori di bolina della 29er vanno in versi opposti, e la misura sale da 4,25 a 8,51 nodi con appena 2 nodi di vento in più. Quel giorno c'erano raffiche a 12-15 nodi: può pesare il vento segnato, ma non è dimostrato. Il primo grafico ha anche pochi punti riconosciuti (99 pixel contro 519 e 444).
- D2 non dipende dal vento misurato né dal valore assoluto del moltiplicatore preso da solo: dice che le differenze **fra** le barche tornano. I pesi degli equipaggi e alcune vele della RS800 sono però ipotesi nostre.
- Il moltiplicatore 0,55 è una toppa: nessuna fonte dice che lo scafo del 49er freni così poco. Va dichiarato nel prototipo.

## Dove fermarsi
Non si ritocca ancora questo conto: le prove pulite sono finite e ogni ritocco inseguirebbe numeri già visti. Per un gioco le velocità sono vicine a quelle vere fra 7 e 14 nodi di vento; sopra i 15 mancano onde e prua che s'infila. Passo dopo: la proposta del prototipo da guidare.
