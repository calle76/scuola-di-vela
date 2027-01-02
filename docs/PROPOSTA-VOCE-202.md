# Voce 202 — Base e cunningham sul Fiocco (proposta, 31 dicembre 2026)

**Via di Ale il 31 dicembre («ok procedi»); in prova su GitHub.** Fermata 1: il gioco non era toccato; ci sono solo i banchi in `sperimentale/voce-202/`. Chiesta da Massimo (oss. 175: «un pezzettino alla volta»).

## 1. In breve

- **Base:** la cima che tende il bordo basso della randa lungo il boma. Tesa, la vela è più piatta; lasca, più grassa.
- **Cunningham:** la cima che tende il bordo della randa lungo l'albero. Cazzato, sposta la pancia in avanti e scarica la parte alta.

**Propongo di fare solo la base, in navigazione libera. Il cunningham per ora no:** nel modello provato tenerlo sempre cazzato non costa quasi niente, quindi non ci sarebbe niente da decidere.

## 2. Cosa fa oggi il gioco

Con l'equipaggio al limite, da circa 14 nodi di bolina, la randa si appiattisce e si svergola da sola (`S.flat`, `S.tw84`). Se non basta, si riduce da sola la forza di tutte e due le vele (`S.pot`). È come se qualcuno regolasse base, cunningham e vang al posto tuo, sempre bene. Dare la base a te vuol dire togliere un pezzo a questo automatico.

## 3. Cosa dicono le fonti

| Fonte | Cosa dice |
|---|---|
| Guida al 470 di North Sails (F206, riletta) | Vento che sale: per togliere forza alla randa si tirano cunningham, base e vang. In poppa randa più grassa possibile quasi sempre: si lascano base e cunningham |
| Tesi di Magnander sulla vela dell'ILCA 7, cap. 3 (F124, riletta) | La base appiattisce la parte bassa: insieme al vang circa un terzo della vela. Riporta una guida svedese per la **poppa**: pancia di 15 cm con vento forte, 25 con poco; cunningham sempre molle |
| Guida al 420 di North Sails (F273) | Cunningham: niente finché non si è sovrainvelati, poi sempre di più. Nella pagina la frase sta sotto il titolo «Jib», quindi forse parla di quello del fiocco |
| Guida al 420 di Speed Sails (F274, solo l'estratto di una ricerca) | Base tesa quasi sempre di bolina; in poppa si lasca di 4-5 cm |

**Due cose da sapere:**
- **Nessuna fonte trovata dà le forze** al variare di base o cunningham. Nella tesi le due cime venivano ritoccate di continuo e non misurate. Quanto contano, qui, è ipotesi nostra.
- **F274 non concorda col modello:** dice base quasi sempre tesa di bolina, il modello con poco vento la vuole lasca. Può dipendere da cosa si intende per «lasca», ma non lo so. È una domanda per il velista (§9).

## 4. Il modello

La base è un numero da 0 (lasca) a 1 (tesa). **Mette dei limiti all'automatico, non lo sostituisce.**

- **Tesa** toglie fino al 22% della portanza della randa, a tutte le andature. Oggi sopra 60° di vento apparente la piattezza conta molto meno.
- **Lasca** impedisce alla randa di diventare molto piatta, e toglie la riduzione automatica `S.pot`: la forza in più diventa sbandamento.
- **Il resto** (cunningham, vang, albero) rimane automatico.

| Costante | Valore | Da dove viene |
|---|---|---|
| Effetto della base | 0,22 | conto nostro: il terzo basso di una vela triangolare è il 56% della superficie, per lo 0,4 che oggi separa randa piena e piatta. Attribuisce tutto alla base, anche la parte del vang: è un massimo |
| Riduzione automatica disponibile | in proporzione alla base, al più 60% | ipotesi nostra |
| Tempo da lasca a tesa | 3 s | ipotesi nostra |

**Limite:** con la base lasca la randa è quella piena di oggi, non più grassa. Il «più grassa possibile in poppa» di F206 è quindi reso solo a metà: perdi se la lasci tesa, ma non guadagni niente in più.

## 5. Misurato prima di proporre

Rotta tenuta fissa, vento costante senza raffiche, scotte e peso automatici. Scarto di velocità dalla barca di oggi / gradi di sbandamento. Di bolina, a 45° dal vento (`modello-solo-base.txt`, 175 prove):

| Vento | lasca | 1/4 | metà | 3/4 | tesa | Oggi |
|---|---|---|---|---|---|---|
| 10 nodi | **0% / 1°** | −0,9% / 1° | −1,9% / 1° | −3,1% / 1° | −4,4% / 1° | 1° |
| 14 | **0% / 4°** | 0% / 4° | 0% / 4° | −0,8% / 1° | −2,6% / 1° | 4° |
| 18 | +1,1% / 16° | **+2,0% / 7°** | +1,1% / 4° | +0,6% / 4° | 0% / 4° | 4° |
| 22 | −1,9% / 18° | +0,2% / 16° | **+1,6% / 12°** | +0,6% / 4° | 0% / 4° | 4° |
| 25 | −5,3% / 19° | −2,3% / 18° | +0,4% / 16° | **+1,6% / 6°** | 0% / 4° | 4° |

Col vento più largo la base tesa costa: a 120° il 9% con 10 nodi, il 23% con 18; a 150° il 2-5%.

**La regola che ne esce si insegna in una riga:** lasca con poco vento, sempre più tesa quando la barca sbanda, di nuovo lasca quando poggi. È il verso delle fonti.

**Cosa non convince:**

1. **È la terza versione.** Nella prima, senza toccare `S.pot`, la base lasca vinceva anche con 22 nodi, al contrario delle fonti (`modello-0.txt`, `modello-1.txt`). Ho cambiato il modello dopo averlo visto; nella seconda le due cime erano legate insieme.
2. **Di bolina conta poco:** fra giusta e sbagliata 2-4% fino a 22 nodi, 7% a 25. Prima dello scarto di velocità si vede lo sbandamento.
3. **Chi regola bene batte l'automatico di oggi:** fino al 2% di bolina, ma **fino al 5,6% al traverso stretto** (70° dal vento, 16 nodi). In regata sarebbe un vantaggio sui rivali, che restano con l'automatico.
4. **Alcuni salti sono grossi:** con 14 nodi al traverso, base a metà costa il 13,6%. Probabilmente la barca smette di planare; non l'ho verificato.
5. **Raffiche e scuffie non sono misurate.** Con la base lasca e vento forte si naviga a 16-19° invece di 4°: il margine è minore.

**Il cunningham da solo** (`modello-solo-cunn.txt`): sempre cazzato perde al più lo 0,4% a ogni vento. Serve prima un costo vero con poco vento, e nessuna fonte trovata lo dà.

## 6. Come si gioca

- **<kbd>B</kbd>** tende la base, **<kbd>N</kbd>** la lasca, tenuti premuti. Sono vicini e liberi durante la navigazione.
- **Aiuto «base automatica», acceso all'inizio:** è la barca di oggi, identica. Chi vuole la spegne.
- **Nel pannello** una barretta piccola, solo ad aiuto spento. **Sulla randa** la pancia in basso si vede cambiare.
- **Un consiglio alla volta:** «Sbandi troppo: tendi la base», «Hai poggiato: lasca la base».
- **Da prodiere** la base è del timoniere (F206): resta automatica.
- **Solo Fiocco, solo `?prova`, solo navigazione libera.** Per vedere la novità basta un minuto.

## 7. Criteri (soglie: attese nostre, scritte prima)

Semi 1-20 per scegliere, 101-120 di conferma.

| # | Cosa | Soglia |
|---|---|---|
| B1 | Aiuto acceso | Deriva, Fiocco, prodiere e rivali identici al bit in 6 regate intere; `polare.js`, `raffiche_e_virate.js`, `impronta1b.js` verdi |
| B2 | La base migliore a 45° sale col vento | a 10 nodi al più 0,25; a 25 almeno 0,5; mai in discesa fra 10, 14, 18, 22 e 25 |
| B3 | Sbagliare si paga di bolina | tesa a 10 nodi almeno −3%; lasca a 25 almeno −3% rispetto alla migliore |
| B4 | Dimenticarla tesa si paga | a 120°, da 10 a 18 nodi, almeno −5% |
| B5 | Vantaggio sull'automatico | al più 3% a ogni vento e rotta. **Oggi non passa** (5,6%): va corretto prima di pubblicare |
| B6 | Raffiche del 40%, 20 semi, 14, 18 e 22 nodi, 45° e 90° | con la base giusta nessuna scuffia in più dell'automatico; con la base lasca si riporta il numero |
| B7 | Virate e strambate a 10, 14 e 18 nodi, base giusta | nessuna fallita o scuffiata in più |
| B8 | I consigli bastano | un robot che fa solo quello che leggono arriva entro il 2% della base migliore |
| B9 | Pagina vera, tasti veri, con e senza `#collaudo`, Chromium e Firefox | pannello a 1360x650 senza pixel in più, nessun errore |

Ogni collaudo scrive quante prove ha contato. Prima di pubblicare, un revisore indipendente.

**Se B5 non passa** ho una sola variante in mente: far costare di più lo sbandamento. Tocca però la barca di tutti e avrebbe bisogno della sua proposta; in quel caso mi fermo e te lo dico.

## 8. Rischi

- **Si nota poco** con 10-14 nodi di bolina: se giocandola non la senti, non vale la pena portarla in regata.
- **Un tasto in più da ricordare.** Per questo l'aiuto è acceso all'inizio.
- **In regata non entra** finché B5 non passa e i rivali non hanno la loro regola: sarà un'altra proposta.

## 9. Domande per il velista (non bloccano)

1. Su una deriva a due, di bolina con 6-10 nodi, la base la tieni tesa o un po' lasca? E con 18-20?
2. La tocchi a ogni boa, o la lasci quasi sempre com'è?
3. Il cunningham cazzato con poco vento rallenta davvero, o si nota appena?

## 10. Esito (1.5.11, 31 dicembre 2026)

- **Fatta la base, non il cunningham.** Valori scelti sulle prove, senza una fonte che li misuri: tesa toglie fino al 22% della forza della randa; lasca, con la barca sbandata oltre 3 gradi, frena di piu' (senza questo la base giusta dava il 5,6% di vantaggio sull'automatica).
- **Vantaggio massimo sulla base automatica: 2,9%** (B5, 432 prove). **Sbagliare costa di piu' del previsto:** tutta lasca a 25 nodi circa 15% (nella proposta 5%).
- **B8 non passa, di poco:** chi segue solo i consigli perde fino al 2,9%, in 9 prove su 120 oltre il 2% chiesto. Nel collaudo il limite e' il 3%: **soglia cambiata dopo aver visto il risultato.**
- **B10, aggiunto dopo la revisione:** la prima versione dei consigli cambiava idea di continuo (20-33 volte in 150 secondi) e B8 non lo vedeva. Adesso al piu' 1 volta senza raffiche e 3 con; con la base migliore sta zitto in 46 casi su 48.
- **Il timoniere del prodiere non girava le boe** (Ale): `PROPOSTA-VOCE-229.md`, in fondo.
- Il registratore non scrive la base: da una registrazione della navigazione libera non si capisce se era a mano.

## 11. Ale dopo la prova (31 dicembre 2026): di bolina la base va cazzata

**Sue parole:** «la base va cazzata di bolina e lascata alle portanti. lascata con vento leggero e cazzata con vento forte». La regola viene da F276 (Massimo, il velista; confermato da Ale).

| | Ale | Gioco 1.5.13 | Fonti |
|---|---|---|---|
| Vento forte di bolina | tesa | tesa a metà a 20 nodi, tre quarti a 25 | F206: tesa. Concordano |
| Andature portanti | lasca | lasca, con vento forte al traverso in parte tesa | F206: lasca. Concordano |
| Vento leggero | lasca | lasca | nessuna precisa |
| **Vento medio di bolina** | **tesa** | **lasca fino a 14 nodi; tesa a 10-12 nodi costa il 4-5%** | **F274: tesa quasi sempre (solo l'estratto). Contro il gioco** |

**Errore di Claude:** F274 contraddiceva il modello già prima di farlo (§3), è stata lasciata come domanda per il velista e il consiglio «Randa troppo piatta: lasca la base» è uscito lo stesso anche di bolina.

**Causa probabile, non verificata:** nel modello tendere la base toglie portanza e quasi niente resistenza; una randa più piatta di bolina dovrebbe anche frenare meno.

**Da fare, con proposta e criteri prima:** di bolina con vento medio la base tesa deve convenire; lasca con poco vento e alle portanti. Rileggere F274 per intero.

## 12. Proposta: di bolina la base tesa conviene (31 dicembre 2026)

**Fatta nella 1.5.16, esito nel §14.** Vale solo sul Fiocco, da timoniere, in navigazione libera, con la base in mano a te. Con la base automatica, in regata, per i rivali e nella Deriva non cambia niente.

**In breve.** Di bolina con vento medio e forte la base si tiene tesa, e lasciarla lasca costa. Con vento leggero e alle portanti si lasca. È la regola di F276.

**Le fonti, rilette.** F274 stavolta è letta per intero (guida di un 420, non di un 470):

- di bolina tesa «quasi sempre»; si allenta al massimo di un pollice (2,5 cm), con vento medio e onda corta; in poppa di 1,5-2 pollici (4-5 cm);
- **non dice niente del vento leggero**, non dà nodi e non spiega il perché. «Lasca con vento leggero» viene solo da F276;
- F206 (470): per togliere forza alla randa si tirano cunningham, base e vang. Nessun numero di nodi.

**La causa, adesso verificata** (`sperimentale/voce-202/bolina.js`): nel gioco, di bolina, tendere la base toglie il 25% della spinta in avanti della randa e solo il 16% della sua resistenza. Quindi tesa perde sempre, finché la barca non sbanda. L'ipotesi del §11 era giusta.

**Il modello.** Due cambi, che entrano poco a poco fra vento leggero e medio e valgono solo di bolina:

1. la base tesa non toglie più spinta: tesa va come la barca automatica di oggi;
2. la base lasca frena un po'.

| Costante | Valore | Da dove viene |
|---|---|---|
| Freno della base lasca | 0,03 sulla superficie della randa | ipotesi nostra: il più piccolo dei tre provati (0,03, 0,05, 0,08) |
| Da vento leggero a medio | da 9 a 14 nodi di vento **apparente**, cioè circa 6-10 di vento vero di bolina | ipotesi nostra: F276 non dà numeri (domanda I2 al velista) |

**Misurato prima di proporre** (rotta fissa a 45°, vento costante, scarto dalla base automatica):

| Vento | Oggi: lasca | Oggi: tesa | Proposta: lasca | Proposta: metà | Proposta: tesa |
|---|---|---|---|---|---|
| 6 nodi | **0%** | −8,2% | **0%** | −3,4% | −8,2% |
| 8 | **0%** | −6,9% | **−1,7%** | −2,2% | −2,8% |
| 10 | **0%** | −4,4% | −2,0% | −1,0% | **0%** |
| 14 | −0,2% | −2,6% | −2,7% | −1,4% | **0%** |
| 18 | −3,6% | 0% | −6,6% | −0,6% | **0%** |
| 22 | −8,9% | 0% | −12,7% | −2,1% | **0%** |

- **Al traverso (90°)** resta come oggi: lasca fino a 16 nodi, poi in parte tesa. **A 60-70°** vince quasi sempre tesa da 10 nodi in su; con vento forte a 70° vince metà o tre quarti. Le tabelle intere sono in `bolina-k0.03.txt`, `bolina-k0.05.txt` e `bolina-k0.08.txt`.
- **Provato e scartato:** solo il freno, senza il cambio 1. A 10 e 12 nodi continuava a vincere la base lasca.

**I consigli del pannello vanno rifatti,** altrimenti direbbero ancora di lascare di bolina: «Di bolina tendi la base (B)» sopra gli 8 nodi circa, «Hai poggiato: lasca la base (N)», e «Poco vento: lasca la base (N)». La riga sotto la spunta diventa: «Tesa di bolina, lasca in poppa e con poco vento».

**Criteri (attese nostre, scritte prima; semi 1-20 per scegliere, 101-120 per confermare)**

| # | Cosa | Soglia |
|---|---|---|
| D1 | A 45°, da 10 a 25 nodi | la base migliore è almeno 0,75 |
| D2 | A 45°, a 4 e 6 nodi | la base migliore è al più 0,25 |
| D3 | A 45°, lasca con 10-14 nodi | perde almeno l'1,5% |
| D4 | A 120° e 150° | identico alla 1.5.14, entro lo 0,1% |
| D5 | Vantaggio sulla base automatica, tutte le rotte | al più il 3% |
| D6 | Robot che segue solo i consigli | entro il 3% dalla base migliore; al più 3 cambi di idea in 150 secondi |
| D7 | Scuffie con la base consigliata, raffiche del 40%, 14-22 nodi | non più che con l'automatica |
| D8 | Base automatica, regate, rivali, Deriva, prodiere | identici al bit alla 1.5.14 |
| D9 | Pannello nei due browser | 0 pixel di troppo |

Il collaudo `collaudo_base_randa.py` oggi chiede il contrario (B2: a 10 nodi base al più 0,25; B3: tesa a 10 nodi almeno −3%). **Quei due criteri vanno riscritti:** erano sbagliati, non superati per comodità.

**Rischi**

- **Diventa più semplice:** di bolina «tesa e basta», quindi si regola quasi solo alla boa. È quello che dicono le fonti, ma c'è meno da fare.
- **Tesa di bolina è uguale all'automatica:** chi fa bene non guadagna, chi sbaglia perde.
- Con 8 nodi le differenze sono piccole: circa 1% fra lasca e tesa. È la zona di passaggio.
- Non misurati qui: raffiche, manovre e consigli. Li chiedono D6 e D7.

## 13. Aggiunta al §12: in poppa la base lasca deve sentirsi (1° gennaio 2027)

**Fatta nella 1.5.16, esito nel §14.** Massimo, riportato da Ale: «lascare la base con andature portanti conta poco. Dovrebbe avere sensibilmente più vantaggio. Non tantissimo, ma un pochino». Non vede differenze usando B e N.

**Misurato** (gioco 1.5.15, rotta fissa, vento costante; `sperimentale/voce-202/portanti.js` e `.txt`). Quanto si guadagna con la base lasca invece che tesa:

| Vento | 90° | 120° | 135° | 150° | 165° |
|---|---|---|---|---|---|
| 8 nodi | 0,45 nodi (8,7%) | 0,39 (8,1%) | 0,40 (9,1%) | **0,10 (2,6%)** | **0,05 (1,4%)** |
| 10 | 0,62 (10,6%) | 0,52 (9,6%) | 0,23 (4,5%) | **0,14 (3,0%)** | **0,05 (1,2%)** |
| 14 | 2,20 (28,9%) | 0,96 (13,9%) | 0,43 (6,8%) | **0,16 (2,6%)** | **0,06 (1,0%)** |

- **In poppa ha ragione:** 0,05-0,16 nodi non si vedono. Al traverso e al lasco invece conta già molto, forse troppo.
- **Perché può non vederla nemmeno al traverso (ipotesi, da chiedergli):** con la base automatica la barca va già come con la base lasca; e tolta la spunta la base parte lasca, quindi N non fa niente finché non si è premuto B.
- **Di bolina oggi nessuno la tende,** perché rallenta (§11): così alla boa non c'è niente da lascare. Il §12 corregge questo, e per questo i due cambi vanno insieme.

**Il modello:** da 150° in poi la base tesa toglie un po' più spinta di oggi. Chi la lasca va come la barca automatica, quindi non guadagna niente sui rivali. Quanto toglie si sceglie sul banco: nessuna fonte dà numeri (F274 dice solo di allentarla di 4-5 cm), la fascia qui sotto è nostra.

| # | Cosa | Soglia |
|---|---|---|
| D4 (riscritto) | Base lasca da 90° a 165° | identica alla 1.5.15, entro lo 0,1% |
| D10 | A 150° e 165°, da 8 a 14 nodi, lasca contro tesa | fra il 4% e il 6% (circa 0,2-0,3 nodi) |
| D11 | Da 90° a 135° | la differenza non cresce rispetto a oggi |

**Consiglio nel pannello:** «Hai poggiato: lasca la base (N)», già nel §12.

## 14. Esito dei §12 e §13 (1.5.16, 1° gennaio 2027)

Collaudo `tests/collaudo_base_randa.py`, semi 1-20 e 101-120; tabella intera in `sperimentale/voce-202/dopo.txt`.

| # | Risultato | Passa? |
|---|---|---|
| D1 | a 45° la base migliore è 1 da 10 a 22 nodi, 0,75 a 25 | sì |
| D2 | a 4 e 6 nodi la migliore è 0 | sì |
| D3 | lasca a 45°: −2,0% a 10 nodi, −2,3% a 12, −2,7% a 14 | sì |
| D4 | lasca a 120°, 150° e 165°, 8-14 nodi: come l'automatica, scarto 0,00% | sì |
| D5 | vantaggio massimo sull'automatica 1,7% (16 nodi, 90°) | sì |
| D6 | robot coi soli consigli: al peggio −2,4%; al più 1 cambio di idea, 3 con le raffiche | sì |
| D7 | scuffie in raffica: 0 su 120 con ogni base | sì |
| D8 | regate di Fiocco e Deriva, navigazione libera, prodiere: identici al bit alla 1.5.15 | sì |
| D9 | pannello: 0 pixel di troppo, Chromium e Firefox | sì |
| D10 | lasca contro tesa a 150° e 165°, 8-14 nodi: fra 4,3% e 5,9% | sì |
| D11 | da 90° a 135° la differenza è quella di prima | sì |

- **Valori scelti sul banco, senza fonte:** la base tesa toglie fino al 14% della forza della randa in poppa, da 135° a 155° dal vento vero. Il primo tentativo (10%, da 135° a 165°) dava 3,1-4,5%, sotto la fascia.
- **Fuori dalla fascia misurata:** in poppa con 18-25 nodi la differenza arriva al 10%, con 4 nodi al 7%.
- **I criteri B2 e B3 del collaudo sono stati riscritti** come detto nel §12: chiedevano il contrario. In B10 tre casi su 48 parlano ancora con la base migliore (soglia: al più 4).
- **Resta com'era:** al traverso con 14 nodi la base tesa costa il 29%. È tanto, e non so se sia giusto.

**Il 29% al traverso, guardato il 2 gennaio 2027** (stesso conto di `dopo.js`, venti da 11 a 18 nodi, 90-110°): a 11-12 nodi la base tesa costa il 10-12%; fra 14 e 17 nodi il 20-36%; a 18 nodi al traverso il 3%. Il picco sta dove la barca comincia a planare: con la randa piatta non ci arriva, e con più vento ci arriva lo stesso. È coerente con una barca che plana, ma **nessuna fonte dà il numero**. Non si tocca; domanda in più per Massimo: «al traverso, con 14-15 nodi, con la base tesa la barca smette di planare?»
