# Voce 111: lettore automatico delle regate di Ale e Lucio

*Proposta e lavoro insieme (29 novembre 2026 sera, Opus): Ale ha dato il via prima che la proposta esistesse. Le soglie qui sotto sono scritte prima di far girare il lettore sulle regate vere; le prove sui casi costruiti erano già fatte.*

## Perché

Le regate giocate da Ale e Lucio (`registrazioni/regata-….txt`, 80 regate dal 30 ottobre) sono la prova più vera, ma si leggono a mano, una per volta, partendo dai tasti M. Il banco (voce 102) cerca da solo zig-zag, contatti e barche incollate nelle scene simulate. Serve lo stesso sulle regate vere, con gli stessi conti, così un difetto del banco si ritrova (o no) nel gioco giocato.

## Modello più semplice

`tests/leggi_regate.py`: legge tutti i file (il file «-intera» di una regata, o i pezzi in ordine) col lettore di `tests/scene_strane.py` e cerca:

| Sigla | Cosa | Conto (lo stesso del banco o della voce indicata) |
| --- | --- | --- |
| Z | zig-zag | tre cambi di idea di fila («cede:X» che si accende o si spegne) in 10 s, con la prua girata di almeno 10° fra un cambio e l'altro (`banco_precedenze.py`) |
| I | barche incollate | contorni degli scafi a meno di 0,5 m per più di 10 s di fila (voce 106, misura della 108); sagoma e separazione copiate da `js/regate.js` |
| C2 | secondo contatto | la stessa coppia si tocca di nuovo entro 10 s (N5 della voce 106) |
| S1-S8 | scene strane | come `scene_strane.py` (S3 contatto cedendo, S4 contatto senza che nessuno ceda, …) |

Per ogni episodio stampa il tempo di regata (m:ss, come i marcatori) e il tasto M più vicino entro 20 s, così si apre la moviola al punto giusto. Non cambia niente nel gioco.

## Criteri (soglie nostre)

| # | Cosa | Soglia |
| --- | --- | --- |
| L1 | Casi costruiti: Z, I e C2 scattano su un caso e tacciono su uno simile (prua che non gira; 8 s invece di 12; secondo tocco dopo 14 s) | 3 su 3 |
| L2 | La sagoma è quella del gioco: separazione dei contorni su 500 coppie a caso uguale a `polySep` eseguito con node sul sorgente di `js/regate.js`, con coppie che si toccano e coppie che no | differenza sotto 1e-9 |
| L3 | Legge tutte le regate: ogni regata con almeno un fotogramma, nessun errore | tutte |
| L4 | **Caso noto:** regata del 29/11 alle 9:30, Ale e la Rossa rimaste vicine 14 s attorno a M5 (-2:10) col secondo tocco non contato (voce 106, gioco 1.3.84): il lettore trova un episodio I o C2 fra Tu e Rossa entro 20 s da M5 | sì |
| L5 | Tempo di lettura di tutte le regate sul PC | sotto 3 minuti |

Il numero di episodi trovati non ha soglia: si riporta com'è. Gli episodi nelle regate giocate con versioni vecchie (prima della 1.3.85 per i contatti) valgono per quella versione.

## Rischi

- **I file vecchi (formato 2, una riga al secondo)** danno tempi meno precisi: «più di 10 s» può sbagliare di un secondo.
- **Il giocatore non ha lo stato «cede»** nei file: Z e S1-S3 guardano solo i rivali.
- Le regate con la registrazione interrotta finiscono prima: il lettore lo dice con l'intervallo letto.

## Esito (29 novembre 2026 sera)

`python tests/leggi_regate.py` (tutte le regate di `registrazioni/`), `--dettaglio` per tutte le scene, `--prova` per i casi costruiti.

| # | Risultato |
| --- | --- |
| L1 | 3 su 3 (e 4 su 4 col conto T aggiunto); `scene_strane.py --prova` sempre OK |
| L2 | 500 coppie, 314 che si toccano: differenza massima col gioco 2e-15 |
| L3 | 84 regate, 599 minuti, 359 388 fotogrammi, nessun errore. **Due regate (06/11 16:02 e 17:58) sono vuote già nel file** («da t=-180 a t=-180», registrazione interrotta subito): **cambio dichiarato dopo aver visto**: il lettore le elenca a parte invece di segnarle come non lette |
| L4 | **Con i conti scritti prima: NO.** Il secondo tocco attorno a M5 è un episodio di 2,2 s a -2:17, 12,8 s dopo il primo contatto (-2:31), con gli scafi staccati di 3,1 m in mezzo: C2 guarda solo i contatti del file (la 1.3.84 non lo scriveva), I vuole più di 10 s sotto 0,5 m. **Cambio dichiarato dopo aver visto:** conto nuovo **T, tocco senza contatto** (contorni entro 0,1 m, perché le posizioni del file sono arrotondate a 0,1 m; nessun contatto della coppia nel file entro 2 s): trova -2:17 vicino a M5 e anche -3:06 vicino a M3 (staccate di 3,0 m) |
| L5 | 36 s |

**Cosa ha trovato** (regate giocate dalla 1.0 alla 1.3.84; nessuna ancora con la 1.3.85):

- **Zig-zag (Z): 432 episodi**, circa 5 per regata, uguale nelle 1.2 (219 in 39 regate) e nelle 1.3 (212 in 44). Conferma nelle regate vere quello che il banco vede nelle scene (voce 104, ora dentro la 114).
- **Barche incollate (I): 12**, 11 nelle 1.2 e 1 nella 1.3.13; 10 su 12 prima del via (fino a 87 s, Rossa e Verde l'8/11 alle 22:00). Concorda con la misura della voce 108 (prima del via sì, dopo quasi mai).
- **Tocchi senza contatto (T): 38**; 9 con gli scafi staccati di almeno 2 m dal tocco prima, cioè quelli che dalla 1.3.85 sarebbero contatti nuovi (gli ultimi due sono il caso M3/M5 di Ale). Servono regate giocate con la 1.3.85 per vedere che non ce ne sono più.
- Contatti cedendo (S3) 57, senza che nessuno ceda (S4) 30, coppie che si tengono (S8) 120.

**Prima regata con la 1.3.86 (29/11 17:49, torneo, regata 1):** contatti 9, zig-zag 23 (la voce 104 c'è ancora, come atteso), incollate 0, due tocchi senza contatto dopo un distacco di oltre 2 m (-1:24 Tu e Verde, 0:09 Rossa e Verde). **Non sono tocchi dimostrati:** contorni al minimo +0,065 e +0,026 m, mai sovrapposti; nello stesso file il contatto vero di -105,35 s cade con i contorni a 0,30 m, quindi sotto 0,3 m il file non distingue un tocco da uno sfioramento. Il lettore ora scrive il minimo dei contorni e «sovrapposti» o «forse solo sfiorati» (la soglia di T non è cambiata). Fra i tocchi **sovrapposti** dopo un distacco di almeno 2 m ce ne sono 6, tutti con versioni fino alla 1.3.84 (fra cui -2:17 vicino a M5 del 29/11 alle 9:30); con la 1.3.86, 0 su 1 regata: dato ancora troppo piccolo per dire che la 1.3.85 ha chiuso il caso.
