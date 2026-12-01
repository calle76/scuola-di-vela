# Proposta: tre personalità del Coach (voce 141)

*Fermata 1, 1° dicembre 2026 (Opus). Nata dalla regata di Ale delle 8:53: «ho vinto, ok qualche errore, ma il Coach è arrabbiato». Idea di Ale: «tre personalità di coach: uno permissivo, uno più contento dei successi, uno più scontento degli errori»; sulla tabella qui sotto: «bella la prima proposta; poi, se servono, arrivano altre espressioni, magari altri volti: metti idee nella proposta». Collegata alla voce 69 (`PROPOSTA-COACH-ESPRESSIONI.md`). Nessun codice finché non c'è il via.*

## 1. Com'è oggi (`js/rotta.js`, `coaUmore`, `coaBravo`, `crDi`)

- **A fine regata** (moviola, «Rotta ottimale») il Coach dice al massimo 3 frasi con i numeri misurati e mostra un volto. Il volto: **arrabbiato** se c'è una penalità, una partenza anticipata o una scuffia, anche se hai vinto (regola di Ale del 15 nov); **contento** col primo posto, il record o una regata quasi perfetta, ma solo se non c'è niente da arrabbiato (1.3.23); **serio** negli altri casi.
- **Durante la regata** (Deriva) circa 15 commenti, ognuno con il suo volto (`crDi`): per esempio «Contatto con colpa: un punto in più» è sempre arrabbiato.
- **Tre immagini** fatte da Ale: `img/coach-contento.jpg`, `coach-serio.jpg`, `coach-arrabbiato.jpg`.

Il Coach di oggi è, di fatto, quello **Esigente** qui sotto.

## 2. Le tre personalità

L'analisi della regata resta quella di oggi (stesse frasi, stessi numeri, stesse fonti); cambiano **la regola del volto** e **la frase d'apertura**.

| | **Paziente** (permissivo) | **Entusiasta** (contento dei successi) | **Esigente** (scontento degli errori) |
| --- | --- | --- | --- |
| Contento | migliori rispetto alla regata prima (posto o tempo), o arrivi nella metà alta | vinci, sei sul podio, fai il record o guadagni posti nella regata, anche con qualche errore | solo regata quasi perfetta (oggi: «quasi perfetta» o nessuna frase che pesi almeno 10 s) |
| Serio | penalità o scuffia | una penalità ti ha fatto perdere posti | vinci ma hai perso tempo rispetto alla rotta ottimale (frasi che pesano 10 s o più) |
| Arrabbiato | mai | squalifica, o partenza anticipata non rimediata | ogni penalità, scuffia o partenza anticipata (come oggi) |
| Apertura a fine regata | incoraggia: «Ci sei quasi…», un consiglio alla volta | festeggia il risultato, poi il consiglio: «Che vittoria! Però…» | va dritto all'errore più costoso |
| In regata | gli stessi commenti, ma il volto «arrabbiato» diventa «serio» | come oggi, ma dopo un sorpasso o una boa guadagnata un «contento» in più | come oggi |

**Esempio, la regata di Ale delle 8:53** (primo, con una penalità per la 13): Paziente **serio** («Bella regata: un solo contatto da rivedere»), Entusiasta **contento** («Primo! Il contatto prima del via ti è costato un punto: ripassa le precedenze»), Esigente **arrabbiato** (come oggi).

## 3. Chi sceglie il Coach (da decidere con Ale)

- **A. Nelle impostazioni**, per tutti i modi di gioco: semplice, si cambia quando si vuole. Di partenza l'Entusiasta?
- **B. Nella carriera arriva con lo sponsor o col circolo** (`CARRIERA.md`): ogni sponsor ha il suo allenatore; cambiando sponsor cambia Coach. Un tocco di storia, ma il giocatore non sceglie.
- **C. A + B:** in carriera lo porta lo sponsor, nel gioco libero si sceglie nelle impostazioni. Consiglio C.

## 4. Idee per dopo (non fanno parte del primo passo)

- **Espressioni nuove** (voce 69): quando un volto non basta, per esempio *fiero* per l'Entusiasta (podio, sponsor raggiunto), *incoraggiante* per il Paziente (dopo una penalità scontata), *deluso* per l'Esigente (vinci ma male). Il modello è già pronto nella 69: un'immagine nuova più una riga di tabella; se l'immagine manca, il volto cade su «serio».
- **Volti diversi per ogni personalità:** tre allenatori diversi (età, aspetto), ognuno con le sue espressioni; le immagini le fa Ale, stesso formato di oggi, nessun marchio. Nomi da scegliere con Ale (nessun nome di persona vera).
- **Il Coach che cresce con te:** in carriera, dopo un certo numero di regate senza penalità, l'Esigente diventa meno severo («si fida di te»): lega con il curriculum a quattro valori (voce 103 d, correttezza e costanza).
- **Il Coach della squadra rivale** (con la storia, voce 101): un allenatore avversario che commenta i tuoi errori a fine torneo.
- **Riassunto della stagione col tono del Coach:** a fine circuito tre frasi sulla stagione (migliore regata, errore che torna, progresso).
- **Frasi d'apertura variate:** per ogni personalità più frasi equivalenti, scelte a caso col seme della regata, così il Coach non dice sempre la stessa cosa.

## 5. Criteri (soglie scritte ora)

| # | Cosa | Soglia |
| --- | --- | --- |
| N0 | Con l'Esigente scelto, volti e frasi identici a oggi in tutte le regate dei collaudi del Coach (`collaudo_coach`, `collaudo_coach_regata`) | identici |
| P1 | Tabella dei volti: regate costruite con i fatti noti (primo/ultimo, penalità sì/no e se ha fatto perdere posti, scuffia, partenza anticipata rimediata o no, miglioramento sulla regata prima) | volto giusto in tutte, per le tre personalità |
| P2 | Il caso di Ale delle 8:53 | serio, contento, arrabbiato |
| P3 | Scelta salvata (impostazioni o sponsor) e ripresa dopo aver ricaricato la pagina | sì |
| K7 | Pannello e finestre a 1360x650, con la frase d'apertura più lunga | zero pixel in più |
| V | Ale legge le frasi d'apertura e gioca una regata per personalità | «suonano giuste» |

## 6. Rischi e costo

- **Testi nuovi:** solo frasi d'apertura e di tono, niente affermazioni nautiche nuove (i consigli restano quelli con le fonti di oggi).
- **Il Paziente non deve mentire:** se c'è una penalità la dice comunque, con un altro volto e un altro tono.
- **Costo:** basso-medio, soprattutto testi; si può fare con Sonnet. Le idee del §4 sono a parte, una alla volta.

**Da Ale serve:** chi sceglie il Coach (A, B o C), poi il via.
