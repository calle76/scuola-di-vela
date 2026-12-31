# Proposta: più rivali verso la barca giuria (voce 114 A, 11 dic 2026, fermata 1)

Nessun codice cambiato. Nasce dalle risposte del velista (F182).

## Il fatto

- **Il velista:** negli ultimi 3 minuti si sta «ammassati sulla barca giuria, per partire mure a dritta sopravvento», girando per cercare spazio; «pochi contatti».
- **Altre fonti:** F99 (forum): molti si ammassano al comitato negli ultimi 30-40 s, chi è lento ci parte anche in seconda fila. F168 (Alberti): l'estremo favorito è il più affollato. **Contro:** F169 dice mai agli estremi, al centro l'aria è più pulita. Quindi l'ammassarsi è quello che fa la flotta, non sempre la scelta migliore.
- **Il gioco:** i posti sono uguali su tutta la linea (3 rivali: −24, 2, 24 m; 5 rivali: −28, −14, 0, 14, 28 m, mescolati a caso, ±3 m). Nessuna preferenza.
- **Già provato:** quattro guide nuove per l'attesa non sono entrate (4-5 dic); la quinta sì (1.4.13). Qui **non si tocca la guida**, solo dove ognuno ha il posto.

## Modello più semplice

I posti si spostano verso la barca giuria e restano distinti (ipotesi nostre):

| | posti oggi | posti nuovi |
| --- | --- | --- |
| 3 rivali | −24, 2, 24 | −16, 8, 26 |
| 5 rivali | −28, −14, 0, 14, 28 | −20, −4, 8, 18, 28 |

Il più a sinistra resta: a centro linea c'è chi segue F169. Chi va dove resta a caso (niente differenza esperti/principianti: non c'è fonte). Solo regate lunghe di Deriva; interruttore spento = identico al bit. «Girare per cercare spazio» **non** si fa: riporterebbe gli zig-zag tolti con la 1.4.13.

## Criteri (attese nostre, scritte prima di misurare; banco F6L su GitHub, 1200 regate per gruppo di semi, scelta su uno e conferma su un altro)

- **V1** rivali nella metà della linea verso la giuria allo sparo: almeno **60%** (la base di oggi si misura prima).
- **V2** contatti fra rivali prima del via: non più di **+10%** (il velista: «pochi contatti»).
- **V3** zig-zag prima del via: non più di +10%.
- **V4** partiti entro 15 s: non oltre −2 punti; anticipate: non oltre +3 punti.
- **V5** contatti nelle regate intere: non più di +5%.
- **V6** il giocatore che parte a centro linea non prende più colpe di oggi (+10% al più).

## Rischi

- Posti più vicini (da 14 a 10 m con 5 rivali) vogliono dire più contatti: è il rischio vero, e V2 decide. Se non passa, si riprova **una volta** solo con 3 rivali, poi si chiude.
- È il parere di una persona e di un forum: se costa contatti, non vale la pena.

**Serve da Ale:** il via.

## Esito (11 dic 2026, via di Ale): NON entra, V1, V2 e V3 non passano

1200 partenze lunghe (semi 61001-62200, giro 48784592179), `sperimentale/partenza-velista/posti.patch`:

| | oggi | posti nuovi | criterio | esito |
|---|---|---|---|---|
| V1 rivali nella metà verso la giuria allo sparo | 46,7% | 55,0% | almeno 60% | no |
| V2 contatti prima del via | 721 | 1051 (**+46%**) | +10% | no |
| V3 zig-zag prima del via | 2210 | 2587 (+17%) | +10% | no |
| V4 partiti entro 15 s / anticipate | 85,3% / 11,9% | 87,2% / 8,3% | −2 / +3 punti | sì |

**La riprova «solo 3 rivali»** è già dentro questi numeri (le regate da 3 sono separate e la patch lì è la stessa): contatti 93 → 146 (+57%), V1 55,3%. Non passa, quindi si chiude senza un secondo giro. V5 e V6 e i semi di conferma non misurati (inutili). Da tenere: i rivali partono meglio e anticipano meno; il prezzo sono i contatti.
