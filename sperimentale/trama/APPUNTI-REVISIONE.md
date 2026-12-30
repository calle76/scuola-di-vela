# Appunti della revisione degli avvenimenti (notte del 29-30 dicembre 2026)

Istruzioni: `docs/PROMPT-REVISIONE-AVVENIMENTI.md`. Rapporto finale: `docs/REVISIONE-AVVENIMENTI.md`. Qui, in ordine di tempo, tutto quello che ho provato, anche andato male. Il gioco (`index.html`, `js/`) non si tocca.

## 23:55 — Lettura

Letti: STATO, DA-FARE, TRAMA, CARRIERA, PROPOSTA-USURA, `js/avvenimenti.js`, `nuovo.js`, `inverno.js`, `tappa.js`, `diario.js`, `usura.js`, strumento, ESITO, DECISIONI del 29 dicembre.

**Già visto prima di scrivere i criteri** (lo dichiaro, perché non sono numeri «mai guardati»): ho rilanciato `node carriere.js 1001 1300` e l'ho confrontato con `conferma-1001-1300.txt`. **Il file salvato è vecchio:** ha `torna: 0.4`, cioè è di prima delle decisioni di Ale su seconda e terza carriera. Quindi la tabella principale di `ESITO.md` non descrive più l'elenco di oggi (es. scarso in Deriva 56% allora, 28% adesso; T7 senza fisse 27/34/58 allora, 15/24/46 adesso). I criteri T e P restano con le loro soglie.

## 00:20 — Criteri nuovi, scritti prima di misurarli

Le soglie sono attese mie, senza fonte. Prova: semi 1-300. Conferma: semi 20001-20300, mai usati da nessuno. Tre tipi, risposte a caso se non detto altro. T1-T8 e P1-P6 restano come in `README.md`.

| | Domanda | Soglia |
| --- | --- | --- |
| N1 | varietà | Coach, campo, sfida e regata dei migliori al massimo un terzo delle proposte; almeno 8 schede diverse a carriera (mediana), in ognuna delle tre |
| N2 | ritmo dentro la stagione (8 momenti in stagione, uno alla fine, uno d'inverno) | proposte attaccate a un'altra (momento prima) al massimo 40%; stagioni con 4 o più momenti di fila pieni al massimo 5%; stagioni con 4 o più momenti di fila senza proposte né seguiti al massimo 10%; stagioni con 3 o più seguiti nello stesso momento al massimo 5% |
| N3 | effetti a vuoto o che si annullano | seguiti sulla barca dell'anno dopo che non possono cambiare niente (sei già sulla barca più alta, è l'ultima stagione, la barca è già decisa da altro): al massimo 20%; stagioni con due o più spinte che si annullano (somma sotto 0,1): al massimo 10% di quelle che ne hanno due |
| N4 | strade senza uscita | chi scende di barca e ha ancora 4 stagioni davanti risale almeno nel 90% dei casi; dopo un rancore del circolo l'occasione per rimediare arriva almeno nel 50%; seguiti nati e mai detti (taciuti o ancora aperti alla fine) al massimo 10% di quelli rimandati |
| N5 | scelte che un tipo non vede mai | schede viste da meno del 5% delle persone di quel tipo: al massimo 2 per tipo |
| N6 | effetti veri | seguiti che sono solo una frase: al massimo un terzo; con la risposta a quella sola scheda forzata sì/no, almeno metà delle schede sposta qualcosa (barca, finali, titoli, circolo, fiducia) oltre il rumore |
| N7 | chi impara | chi ripete quello che gli è andato bene ha al massimo 15 punti in più di seguiti buoni di chi risponde a caso; schede con la stessa risposta migliore, netta (oltre 0,5), per tutti e tre i tipi: al massimo un quarto |
| N8 | contraddizioni sulla stessa persona nella stessa stagione | al massimo 1% delle persone; il controllo deve trovare un errore messo apposta |
| N9 | l'effetto grosso arriva più avanti (regola 5) | effetti grossi (barca decisa, spinta da 0,3 in su, squalifica, chi cresce o se ne va) nella stessa stagione: al massimo un terzo; schede il cui seguito dà qualcosa da fare: almeno metà |
| N10 | due partite non si somigliano | storie in comune fra due persone dello stesso tipo, prima carriera (comuni diviso totale): mediana al massimo 60% |
| N11 | scelte collegate fra loro | proposte che nascono da una scelta fatta prima: almeno un quinto |

**Sensibilità:** venti elenchi in cui ogni probabilità è moltiplicata a caso per 0,5, 1 o 1,5, più quattro tutti insieme (tutte a metà; tutte una volta e mezza; buone su e cattive giù; il contrario). Una conclusione **regge** se il verdetto è lo stesso in almeno 22 elenchi su 24; se no **dipende dai numeri**.

**Gioco vero:** G1 `confronto.py` tutto uguale e V3 entro 5 punti; G2 collaudi collegati verdi; G3 carriere intere coi pulsanti veri: 0 errori di pagina, 0 finestre senza uscita, dopo aver ricaricato la pagina stesso salvataggio e stessa finestra; G4 salvataggi delle versioni 1.4.92-1.4.99 aperti senza errori e senza perdere niente; G5 finestre a 1360x650 senza pixel di troppo.

## 00:45 — Criteri N, prova e conferma

`node revisione.js 1 300` e `20001 20300` (uscite in `revisione/`). **I verdetti sono gli stessi sui due gruppi.** Il controllo a `--guasti`: 5 errori messi apposta, 5 trovati.

- Passano: T1, T5, T7 senza fisse, N1 varietà, N2 attaccate, N2 seguiti insieme, N4a, N7a, N7b, N10.
- Non passano: T2 (chiamata 3-4%), T3, T6a, T6b, T7, P2, P4, N1 fisse (51-55%), N2 pieni (10-15%), N2 vuoti (14-21%), N3a (46-57% a vuoto), N3b, N4b (rimedio 14-40%), N4c (20-28%), N5 scarso (6 schede), N6a (35-43%), N8 (3-11%), N9a (48-71%), N11 (1%).
- **N8 è largo:** conta anche due fatti separati nella stessa stagione. Aggiunto dopo aver visto i numeri, e quindi dichiarato: solo quelle dette nello stesso momento, 6 / 4-5 / 1% (scarso / medio / forte). Resta sopra 1% per scarso e medio.
- N3a, perché a vuoto: ultima stagione della carriera 17-24%, barca già decisa da un'altra scelta 11-14%, spinta verso l'alto quando sei già sul Gennaker 3-19%, «a terra» sul Fiocco dalla seconda carriera 2-9% (nello strumento non scendi, perché la Deriva non c'è più).

## 00:55 — N6b, risposta forzata: soglie scritte prima di lanciare

600 persone per tipo (semi 30001-30600); per ogni scheda si forza solo quella risposta, sì o no, il resto a caso con gli stessi dadi. Conta chi la incontra. «Sposta» = differenza oltre 3,5 errori standard **e** oltre: barca media 0,1 gradini; finali 0,3 su 12 stagioni; barche con titolo 0,05; posto medio 0,3; circoli cambiati 0,15; fiducia 0,2.

**Esito N6b** (`revisione/forzata-30001-30600.txt`): 14 schede su 40 spostano qualcosa con le soglie scritte prima. La mia soglia sulla barca era severa (0,1 gradini in media su 12 stagioni = più di una stagione intera). Contando qualunque effetto oltre 3,5 errori standard, anche minuscolo: 24 su 40; **16 non spostano niente nemmeno così** (nuovo, coach, mig, beneficenza, vairesta, promessa, doppio, barcanuova, contatti, punto, nera, parRivale, litigio, chiude, inattesa, provasponsor). Sette spostano solo la fiducia, e la fiducia nell'elenco serve a una cosa sola: quanto spesso ti chiedono un'altra parola (`chiede`). Limite: «punto», «titolo», «barcanuova», «inattesa», «chiamata» hanno pochi casi in qualche tipo; dove dice «pochi casi» non è una prova di niente.

**Sensibilità** (`revisione/sensibilita-1-300.txt`): 28 verdetti su 28 reggono in almeno 22 elenchi su 24. Dipendono dai numeri: *quali* schede sono ovvie (nessuna lo è in tutti e 24; parCircolo 19, vairesta 18, chiude 17, doppio 16), e N2 pieni, T2, N2 attaccate, T7 senza fisse, N2 insieme se cambia quanto spesso arriva una proposta (`pAvv`, `pausa`).

## 01:15 — Lettura di nove persone (27 carriere), appunti a mano

`--racconta`: 5 medio, 3 forte, 7 scarso, 11 scarso (fino a C3 S3), 14 medio, 21 forte a caso; 8 medio e 16 scarso sempre sì; 9 forte sempre no. È un giudizio mio.

- **9 forte, sempre no:** 24 «no» di fila e la storia più vincente di tutte. Dire no non costa niente.
- **14 medio, C2 S3-S4 e 16 scarso, C3 S2-S3:** «il tuo posto va a un altro», «il contratto finisce», poi l'inverno scegli «Sicura» e resti dove sei. La frase è smentita dai fatti.
- **5 medio, C2 S1-S2:** la squadra chiude, scegli «ognuno per sé», «da solo non hai trovato posto». Un mese dopo sei ancora sul Fiocco, con lo stesso compagno, che «resta con te».
- **8 medio, C3 S1:** «il tuo circolo non ha dimenticato la sfida» detto due volte nello stesso momento, insieme a «il circolo che ti aveva sfidato ti vuole».
- **7 scarso, C3 S2:** «con T. Riva una stagione senza toccarvi», ma la scelta era di tre stagioni prima.
- **8 medio e 3 forte:** cambi circolo senza che nessuno te lo chieda, e all'inizio della carriera dopo sei di nuovo al Faro.
- Il Coach dice «coi numeri che va meglio» 3-6 volte a persona, sempre uguale. Il forte sul Gennaker fa Coach, campo, regata dei migliori e basta (21, C2-C3).

## 01:20 — Criteri aggiunti dopo la lettura, scritti prima di misurarli

| | Domanda | Soglia |
| --- | --- | --- |
| N12a | «perdi il posto» o «il contratto finisce», e invece non scendi | al massimo 10% |
| N12b | «c'è un posto», «ti vogliono loro», «ti offre un posto», «il posto c'è», «punta su di te», «hanno chiamato», e l'anno dopo non sali (sotto il Gennaker, non all'ultima stagione) | al massimo 25% |
| N12c | la stessa frase due volte nello stesso momento | al massimo 1% delle persone |
| N12d | «ognuno per sé» quando la squadra chiude, e la stagione dopo hai lo stesso compagno | al massimo 10% |
| N13 | sempre no non conviene | sempre no contro sempre sì: finali al massimo 3 punti in più, titoli 0,1 in più, per ogni tipo (**già visto** in T8b sui semi 1001-1300 che per il forte non è così: qui solo conferma, con l'errore) |

**Esito N12-N13** (`smentite.js`, semi 1-300 e 20001-20300; `revisione/smentite.txt`): N12a **non passa** (61-69 / 49-52 / 33-35% delle volte leggi che perdi il posto e non scendi: soprattutto «sicura», «chiude», «provino»); N12b non passa per scarso (37-45%) e medio nel primo gruppo (28%, nel secondo 25%: sul filo), passa per il forte (20%); N12c passa (0-1%, col guasto 100%); N12d **non passa** (15-21%); N13 **non passa** per medio e forte: chi dice sempre no arriva in finale 7,5-10,9 punti più spesso, e il forte vince 0,21-0,25 barche in più.

## 01:35 — Il gioco vero

- **G1, `confronto.py`: rotto dalla 1.5.0.** Al primo lancio 0 passi identici su 6.289: lo script toglieva solo i numeri di versione «1.4.x» e nel salvataggio c'è il conto nuovo dell'usura. Corretto lo script (non il gioco). Rifatto: **28.670 passi su 28.670 identici alla 1.4.98** (350 persone, 650 stagioni, 12.500 tappe di prova). V3: 9 su 9 entro 5 punti nel gruppo grande (semi 360000), 8 su 9 nell'altro (350000): «sfida persa, manda un altro» −6,0, ma a parità di situazione (V3b) −1,8; dipende da quali giocatori escono.
- **G3, `gioca_vero.py`** (nuovo): carriere intere coi pulsanti che vede chi gioca, regate corse dal pilota. Due tentativi andati male, colpa dello script: premeva «Avanti» del pannello, che a regata finita è coperto dalla schermata d'arrivo; quello giusto è «Classifica del torneo». Una regata costa circa 15-20 s su questo PC, una carriera intera un quarto d'ora: le mando su GitHub, `misura.yml`, un seme per pezzo.

## 02:00 — Esiti del gioco vero

- **G3** (`misura.yml`, giro 52655617556, semi 1-18, Chromium; `revisione/gioco-vero-1-18.txt`): 18 carriere su 18 finite, 74 stagioni, 760 regate, 175 ricariche uguali, 0 errori, 0 bloccate, 0 px. Scelte: 85, cioè 1,15 a stagione; stagioni senza scelte 26 su 74 (prima 0 su 18, seconda 12, terza 2, quarta 11, quinta 1 su 2).
- **G3 in Firefox, primo giro (52657146786): non valido, colpa dello script.** 12 carriere su 12 ferme alla prima ricarica («Navigation to about:blank is interrupted»). Il giro era verde lo stesso: lo script non faceva fallire il pezzo. Ora ricarica con `reload()`; rilanciato, giro 52657907653, semi 19-26.
- **G4** (`revisione/salvataggi_vecchi.py`): 30 salvataggi su 30 (cinque per versione: 1.4.92, 94, 96, 97, 98, 99), aperti senza `#collaudo`. Non provate 1.4.93 e 1.4.95.
- **G2:** i sei collaudi verdi nei due browser, tranne `collaudo_usura.py` U4 in Firefox. Rifatto in locale e guardato dentro: col seme 63 il giocatore urta davvero nei primi 5 secondi («Tu, contatto con Giorgio Pellegrini», regola 10), il gioco conta 1 urto e la prova non se lo aspettava. Corretta la prova, verde nei due browser. Primo sospetto sbagliato: colpi contati dopo l'uscita (14 semi, mai).
- **Difetto nel gioco:** la storia dei contatti conta anche quelli per colpa dell'altro (`ivnContatti`). Provato con un contatto solo, segnato `s`: «1 contatto anche quest'anno. A Stefano Valli avevi detto un'altra cosa.» Quanti sono: 16 regate col pilota (semi 900-907, 950-957), 24 contatti, 7 per colpa dell'altro.
- **Finestre guardate:** menu, Lunardi, migliori, finale, inverno, risposta, usura, tappa di prova (tre momenti). Niente tagliato. Trovato «Davide Lunardi 2».

## 02:10 — Perché conviene dire no

Le 7 scelte che fanno saltare una regata spostano le finali di −0,1/−0,4 ciascuna nel forte (N6b). Prova: copia dell'elenco con «salta» che non fa niente (`ELENCO=…`, `revisione/smentite-senza-salta.txt`). Sempre no meno sempre sì, finali: scarso −0,5 e 0,0; medio −2,8±1,3 e +0,4±1,4; forte +0,2±0,3 e +0,3±0,3 (prima +7,5/+10,9). Titoli del forte ancora +0,22±0,05 e +0,16±0,05. Ipotesi confermata sulle finali, non sui titoli.

## 03:00 — Revisore separato

Ha trovato quattro punti gravi, una decina medi e bassi: elenco in `docs/REVISIONE-AVVENIMENTI.md` §11. Ricontrollati da me con `revisione/controllo_revisore.js` (semi 20001-20300 e 60001-60300) e con `smentite.js` su sei elenchi cambiati (semi 1-150): aveva ragione. Prese dal revisore senza rifarle: N12d 28-40%, «il tuo posto va a un altro» da sola, il matrimonio (35% / mai), i titoli del forte che dipendono dai numeri: **nei miei sei elenchi restano fra +0,19 e +0,33, nei suoi dodici vanno da −0,08 a +0,23.** Non so quale dei due gruppi sia più severo: li scrivo come incerti.

## 03:30 — Ultimi due giri su GitHub

- **Firefox** (52657907653, semi 19-26): 8 carriere su 8, 32 stagioni, 342 regate, 92 ricariche uguali, 0 errori. Stagioni vuote 8 su 32. **G5 non passa:** 14 px nel seme 20, 8 px nel seme 26. Provato a rifarlo in locale con l'obiettivo sui contatti: 0 su 40, alta al massimo 582 su 585; con l'obiettivo sulle penalità la riga è più lunga.
- **S8** (52657142264, semi 224701-224800): 7 su 100, tappa mediana 18°, durata mediana 12,5 minuti. 5 regate su 200 non finite, posto 22-24, nessuna barca ancora in acqua: `torFinestra` chiude gli arrivi a un tempo fisso dopo il primo.
