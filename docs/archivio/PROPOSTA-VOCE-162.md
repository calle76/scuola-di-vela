# Proposta: il momento decisivo più vario (voce 162, oss. 162)

*6 dicembre 2026, Claude. Fermata 1: niente codice nel gioco. Decisione di Ale dello stesso giorno in `DECISIONI.md`.*

## Cosa chiede Ale

Oggi il momento decisivo (voce 128, pezzo 2, `js/moviola.js` `rivDeciso`) è sempre «il tratto di 25 s in cui hai guadagnato più posti». Ale vuole anche:
- **posti persi**: dove la regata ti è sfuggita;
- **salto di vento**: preso bene o male;
- **la manovra fatta meglio**: pulita, senza zig-zag né ripensamenti, quella che ha deciso il resto della regata; **la boa solo se è lei quella manovra**.

Il via no: lo commenta già il Coach.

## Modello (il più semplice che regge)

**Un metro solo per tutti:** i metri di percorso che ti mancano in più della rotta ottimale, secondo per secondo. È la curva che il Coach usa già per la frase «clou» (`coaClou`, `js/rotta.js`). Guadagno = la curva che scende, perdita = la curva che sale. Così quattro tipi diversi si confrontano fra loro senza pesi inventati.

A fine regata si cercano i candidati, uno per tipo:

| Tipo | Come si trova | Peso (per ordinarli) |
| --- | --- | --- |
| Posti guadagnati | Come oggi: il tratto di `RIV_DEC` = 25 s col guadagno di posti più grande | metri recuperati sulla rotta ottimale nello stesso tratto |
| Posti persi | Lo stesso conto all'inverso | metri persi nello stesso tratto |
| Salto di vento | Un salto di almeno `SALTO_MIN` = 10° nel vento registrato (`rot.reg`, come la frase del lato del campo). **Preso bene** se entro `SALTO_RIT` = 20 s sei sulle mure che usa la rotta ottimale dopo il salto; **preso male** se no | metri guadagnati o persi nei `SALTO_FIN` = 60 s dopo il salto |
| Manovra fatta meglio | Una virata o una strambata **pulita**: nessun'altra virata o strambata tua nei `ZZ` = 15 s prima e dopo (niente zig-zag né ripensamenti). Vale se ti fa guadagnare metri nei `MAN_FIN` = 60 s dopo **e** se il posto che hai 60 s dopo lo tieni fino all'arrivo (il «resto della storia»). Il giro di boa entra solo se la manovra cade entro 10 s dall'evento «boa» | metri guadagnati nei 60 s dopo |

**Cosa si vede:**
- in moviola un segno per ogni tipo trovato, **al massimo 3**, in ordine di peso;
- la schermata finale annuncia **il più pesante**, con la frase del suo tipo, per esempio «Il momento decisivo: virata pulita a 3:12, +40 m sulla rotta ottimale» oppure «Il momento decisivo: il salto di 4:05, preso male (−25 m)»;
- se i pesi sono tutti sotto `DEC_MIN` = 10 m, resta il segno dei posti guadagnati com'è oggi.

## Costanti

Tutte **ipotesi nostre**, da scegliere sui semi di guardia e confermare su altri mai guardati (regola dei semi):
- `SALTO_MIN` = 10° (oggi la frase del lato del campo usa 2 `SCARSO` = 12°);
- `SALTO_RIT` = 20 s;
- `SALTO_FIN` = `MAN_FIN` = 60 s (come `COA_FIN`);
- `ZZ` = 15 s;
- `DEC_MIN` = 10 m.

## Fonti

Non diamo nessun consiglio di manovra nostro. «Preso bene» vuol dire «sulle mure della rotta ottimale del gioco», che viene dalla polare e dal vento registrato. I salti nella rotta ottimale vengono da F150, F151 e F157, già usate per la voce 137.

## Criteri (soglie nostre, scritte prima)

- **D1 varietà:** regate col pilota, Deriva, rivali principianti, semi 9001-9040 (guardia) e 9041-9080 (conferma). Nessun tipo vince in più del 70% delle regate, e ogni tipo vince almeno una volta su 40. Il pilota vira poco e bene, quindi la manovra rischia di vincere troppo spesso: si riporta com'è.
- **D2 posti persi:** caso costruito in cui il giocatore perde 2 posti in 20 s: il segno c'è, al tempo giusto (±5 s).
- **D3 salto:** salto costruito di 20°. Virando entro 10 s sulle mure giuste: «preso bene». Senza virare: «preso male».
- **D4 manovra pulita:** su tutte le regate di D1, 0 manovre scelte con un'altra virata entro 15 s, e almeno 5 manovre scelte (altrimenti il controllo è vuoto).
- **D5 boa:** una manovra scelta lontano più di 10 s da un evento «boa» non si chiama mai «giro di boa».
- **D6 pannello:** schermata finale a 1360x650 senza pixel di troppo, anche con la frase più lunga.
- **D7 non-regressione:** sono solo conti a fine regata, quindi le 450 regate del giro «Misura» restano identiche al bit. I collaudi della moviola e del Coach restano verdi in Chromium e Firefox.

## Rischi

- Il pilota non è un giocatore: i tipi che vincono con lui possono essere diversi da quelli che vincerebbero con Ale. La varietà vera la dicono le regate di Ale e Lucio.
- La rotta ottimale ha già dei limiti noti (per esempio la nota di Ale: «la rotta ottimale gira molto dopo la boa»). Dove sbaglia lei, sbaglia anche il peso.
- Il «resto della storia» (tenere il posto fino all'arrivo) toglie le manovre buone fatte prima di una scuffia o di una penalità: è voluto, ma va detto.

## Lavoro

Un pezzo solo in `js/moviola.js` (`rivDeciso`) che legge i dati di `js/rotta.js` (la curva di `coaClou`, `rot.reg`, gli eventi di virata già registrati in `riv`), più un collaudo nuovo `tests/collaudo_momenti.py` (D1-D6). Stima: una sessione media.
