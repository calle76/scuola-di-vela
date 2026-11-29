# Voce 104: lo zig-zag di chi «ci ripensa»

**Esito (29 nov 2026 sera): nessuna delle 7 varianti passa (lo zig-zag con le stesse mure cresce: 125 → 135-260), tabella in `sperimentale/voce-104/LEGGIMI.md`. Ale («ok 1»): la voce si ferma e si unisce alla 114 (guida dei rivali a stati), con questi numeri come base.**

*Proposta, fermata 1 (29 novembre 2026). Nessuna riga di codice nel gioco finché Ale non dà il via.*

## Cosa succede

Banco delle precedenze (voce 102, `PROPOSTA-BANCO-PRECEDENZE.md`, «Esito», problema 1):
- **stesse mure affiancate (F2):** circa 1 scena su 5 ha un rivale che va a zig-zag: 125 barche in 99 scene su 500, 130 in 106 nella conferma;
- **nell'80% dei casi è la barca che deve cedere;**
- **fino a 50 cambi di idea in 25 s:** nel seme 56 la Rossa, sopravento, accende e spegne «cedo» ogni 0,6 s per 15 s;
- **tempo perso:** mediana 5,7 s per chi lo fa;
- **lo stesso nei sorpassi (F3) e col giocatore (G3):** circa 1 barca su 5 (88 e 77, poi 97 e 98);
- l'aveva visto Ale nella regata del 28/11 alle 14:34 (oss. 155).

## Causa (letta nel codice, `cedeAvv1b` in `js/regate.js`)

A ogni passo la guida rifà la previsione «se vado dritto a questa velocità, passo a meno di due lunghezze dall'altra?». La previsione usa **la prua che la barca ha adesso**:
1. la barca vede il pericolo e si scosta (poggia o orza, «cedo»);
2. con la prua già scostata la previsione dice «passi» e la barca torna sulla rotta che voleva;
3. sulla rotta voluta la previsione ridice «non passi»: si ricomincia.

C'è già un freno («chi sta cedendo continua finché non ci si allontana»), ma vale solo finché le barche si avvicinano. Con le stesse mure, una volta scostate, le barche non si avvicinano più e il freno si spegne.

Una seconda causa possibile: il cambio di chi deve cedere (sopravento e sottovento si scambiano quando le prue cambiano). Il passo 0 dice quale delle due pesa di più.

## Modello più semplice

**Si smette di cedere solo se la rotta voluta passa libera.** Per decidere se smettere, la previsione si fa con la prua a cui la barca tornerebbe, non con quella scostata. Se tornando passerebbe a meno di due lunghezze, continua a cedere. Nessuna costante nuova: usa la stessa soglia di due lunghezze di adesso.

Varianti, **tutte provate nello stesso giro** (passo 1):

| | Cosa | Costante |
| --- | --- | --- |
| A | il modello qui sopra | nessuna |
| B | dopo aver cominciato a cedere, si cede almeno `T_MEM` secondi | `T_MEM` 2, 3 o 5 s (ipotesi nostre: più di un cambio di idea, che oggi arriva dopo 0,6-1,5 s; meno di uno scarto lungo, `SCARTO_MAX` = 25 s) |
| A+B | tutte e due, con `T_MEM` 2 s | `T_MEM` 2 s |

**Si sceglie:** A, se passa (non ha costanti); se no, la B col `T_MEM` più piccolo che passa; se no, A+B.

**Dove vale:** solo nelle regate di Deriva, dopo lo sparo, come le altre correzioni recenti della guida. La Scuola resta identica al bit. Prima del via c'è già la voce 108 (barche incollate), che è un'altra cosa.

## Passi

0. **Diagnosi (strumento, nessuna soglia):** nel giro del passo 1, per ogni cambio di idea si scrive perché è successo: «la previsione dice passi» oppure «è cambiato chi deve cedere». Serve a capire se il modello A colpisce la causa giusta. Se pesasse di più il cambio di chi cede, lo dico prima di scegliere.
1. **Guardia:** tutte le varianti insieme, su GitHub.
   - Banco tappa 1, semi 2001-3000: il gioco com'è c'è già (giro 46254804528).
   - Banco tappa 2, semi 12401-13600: anche qui c'è già (giro 46254807035).
   - Regate intere, semi 5001-5150, configurazione m4, percorso lungo.
2. **Conferma della variante scelta su semi mai guardati:**
   - banco tappa 1, semi 4001-5000;
   - banco tappa 2, semi 14801-16000;
   - regate intere, semi 5601-5750.
3. Collaudi dei rivali sul PC, uno per volta col freno, oppure su GitHub. Poi la versione.

## Criteri (soglie nostre, scritte adesso, prima di misurare)

| # | Cosa | Soglia |
| --- | --- | --- |
| Z0 | Lo strumento vede il difetto: barche a zig-zag nel gioco com'è, F2 | almeno 100 (se no la misura non vale) |
| Z1 | Barche a zig-zag in F2 (tappa 1) | al massimo 1/4 di quelle del gioco com'è |
| Z2 | Barche a zig-zag in F3 e G3 (tappa 2) | al massimo la metà |
| Z3 | Contatti per famiglia (F1-F5, G1-G3) | non più del 10% in più (con 0-1 contatti nel gioco: al massimo 1 in più) |
| Z4 | Tempo perso da chi cede, mediana in F2 | non più di oggi |
| Z5 | Chi doveva cedere ha ceduto, F1 e F2 | non meno di oggi meno 2 punti percentuali |
| Z6 | Regate intere: contatti e colpa del pilota | non più del 10% in più |
| Z7 | Regate intere: arrivo mediano; rivali non arrivati | non più di 2 s in più; non più del 10% in più |
| Z8 | Scuola: regate col seme (R3 di `collaudo_regole_15_16`), impronta | identiche |

## Rischi

1. **Chi cede più a lungo può finire più lontano dalla sua rotta** e perdere tempo: Z4 e Z7 lo vedono.
2. **Una barca che cede più a lungo può chiudere una terza barca:** Z3 conta i contatti di tutte le famiglie.
3. **Se la causa vera è il cambio di chi deve cedere**, il modello A serve a poco e la B diventa un freno a tempo, che nasconde il difetto invece di toglierlo: il passo 0 lo dice prima.
4. **Effetti sulle voci vicine:** la 105 A (chi ha la precedenza scansa all'ultimo) e la 108 (incollate prima del via) toccano la stessa funzione. Questa voce cambia solo chi cede, dopo lo sparo.

## Cosa serve da Ale

Il via.
