# Idea: Coach più umani, con frasi a pezzi e forse un'AI sul computer di chi gioca (voce 197)

*16 dicembre 2026. Nata da una domanda di Ale in chat: «è possibile inserire una mini AI nel gioco, per la giuria, per un coach più umano, per gli avversari?». **Non è ancora la fermata 1**: è il promemoria di cosa si è detto, da trasformare in proposta vera quando si faranno i quattro Coach (voce 141). Si legge insieme a `PROPOSTA-COACH-PERSONALITA.md` e `CARRIERA.md` §6.*

## 1. Cosa ha deciso Ale

- **Niente a pagamento e niente che dipenda da un servizio esterno** (Ale, 16 dic: «volevo una cosa indipendente e non a pagamento»). Quindi niente modelli su internet con chiave API (Claude, ChatGPT, Gemini e simili).
- La varietà dei Coach c'è già nel piano: quattro Coach (Maestro, Esigente, Ambizioso, Entusiasta), ognuno col suo carattere. Questa voce dice **come** farli parlare in modo meno ripetitivo.

## 2. Cosa si è detto per le tre parti

| Parte | AI sì o no | Perché |
| --- | --- | --- |
| **Coach** | sì, nei due modi qui sotto | è la parte che parla: guadagna di più da frasi varie e legate alla regata |
| **Rivali** | non un modello di linguaggio; semmai un'«AI di gioco» (voti alle scelte, o previsione col motore dei prossimi 20-30 s) | un modello di linguaggio è troppo lento per decidere 10 volte al secondo; la strada c'è già, è la 114 (macchina a stati) |
| **Giuria** | no | deve dare sempre lo stesso verdetto alla stessa scena, controllabile coi collaudi e con `rivedi_regate.py`; un'AI al massimo spiegherebbe a parole un verdetto già deciso |

## 3. Primo modo, consigliato: frasi a pezzi (nessuna AI)

- Ogni Coach ha il **suo vocabolario**: apertura, giudizio, consiglio, chiusura, ognuno in molte varianti scritte una volta e verificate.
- Il gioco calcola i **fatti** come oggi (posto, virate, contatti, metri persi, scarso o buono, rivali veri) e **combina i pezzi** in base ai fatti e al carattere del Coach. Ricorda le ultime frasi dette, per non ripeterle.
- Gratis, leggero, funziona su ogni computer e in Firefox, **non inventa mai niente** (principio 4 di `PROGETTO.md`).
- Le frasi di oggi (`js/rotta.js`, «Coach») restano la base: i numeri e le fonti non cambiano, cambia come vengono detti.

## 4. Secondo modo, solo come prova: un modello piccolo sul computer di chi gioca

- **Modelli aperti e gratuiti** (piccoli fratelli di ChatGPT e Claude), scaricati **una volta** e poi usati **senza internet e senza costi**, dentro il browser (librerie come WebLLM) o col programma Ollama installato sul PC.
- **Ancorato alle fonti, come NotebookLM:** riceve solo i fatti della regata, il carattere del Coach e i 2-3 pezzi della «biblioteca» del gioco che c'entrano (lezioni, glossario, ripassi in `js/contenuti.js`; regole parafrasate in `REGOLE-DI-REGATA.md`). La biblioteca intera, circa 215 KB, è troppo lunga per un modello piccolo: serve prima una ricerca dei pezzi giusti.
- **Controllo del gioco:** se la frase ha un numero o un posto diverso dai fatti, si scarta e si usa la frase del primo modo.
- Potrebbe anche **rispondere a domande** a fine regata o nella moviola («perché ho avuto la penalità alla boa?»), citando la lezione.
- **Limiti noti:** download da 1 a 3 GB; serve una scheda grafica discreta e, nel browser, Chrome (Firefox su Linux oggi lo regge poco o niente: si scontra con la decisione «Firefox browser di riferimento» del 28 ottobre); scalda la scheda grafica (il PC di Ale è già arrivato a 85 °C); italiano più povero dei modelli grandi e qualche invenzione; qualche secondo per frase, quindi solo a fine regata o in moviola, mai durante.
- **Dove:** solo in `sperimentale/`, senza toccare `index.html` né `js/`. Qualità, velocità e calore li misura Ale sul suo PC (nell'ambiente di Claude non c'è una scheda grafica).

## 5. Quando

Con la voce 141 (quattro Coach), dentro la Fase 7. Prima il primo modo; il secondo solo se Ale lo vuole provare. Ognuno con le sue due fermate (`METODO.md`).
