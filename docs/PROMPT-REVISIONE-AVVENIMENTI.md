# Prompt per la sessione di revisione degli avvenimenti (chiesto da Ale, 29 dicembre 2026)

Da incollare in una sessione nuova, dalla riga sotto in poi.

---

Fai una revisione lunga e critica di **tutti gli avvenimenti della carriera** (voci 224 e 226). Lavora in autonomia tutta la notte, anche per ore, senza farmi domande: domattina voglio un rapporto che dica cosa funziona, cosa non funziona e cosa manca. Non difendere il lavoro già fatto: cerca dove è debole.

**Obiettivo.** Capire se le scelte della carriera, messe tutte insieme, fanno una storia che regge per tre carriere da quattro stagioni: frequenti ma non stancanti, con effetti veri, non ovvie, senza contraddizioni, collegate fra loro e con la barca, i circoli, gli sponsor e i valori del curriculum.

**Da leggere prima**, oltre a `CLAUDE.md`, `docs/STATO.md` e `docs/DA-FARE.md`: `docs/TRAMA.md` (tutto: le mie 13 regole sono al §1), `docs/CARRIERA.md` §2-5, `docs/PROPOSTA-USURA.md`, `js/avvenimenti.js`, `sperimentale/trama/README.md` ed `ESITO.md`, le voci del 29 dicembre in `docs/DECISIONI.md`. Dialoghi e codice solo quando servono.

**Cosa puoi toccare.** Il gioco no: niente modifiche a `index.html` e `js/`. Se trovi un difetto scrivi come riprodurlo e quanto pesa. Puoi creare e cambiare strumenti, prove e appunti in `sperimentale/trama/` e documenti in `docs/`. Le varianti dell'elenco si provano su una copia (`ELENCO=file`). Commit e push su `main` come da `CLAUDE.md`.

**Come lavorare**

1. **Inventario.** Una riga per ogni avvenimento: stato (gioco, decisa, idea), barca, momento, chi c'entra, cosa rischio col sì e col no, quando arriva l'effetto, cosa cambia davvero e cosa è solo una frase. Confronta `TRAMA.md`, `avvenimenti.js`, il gioco e `CARRIERA.md`: elenca ogni punto in cui dicono cose diverse.
2. **Le mie regole.** Controlla ogni avvenimento contro le 13 regole, una per una. Segna violazioni e casi dubbi.
3. **Criteri scritti prima.** Parti da T1-T8 e P1-P6; aggiungi quelli che mancano (varietà, ritmo dentro la stagione, effetti che si annullano, strade senza uscita, scelte che un tipo di giocatore non vede mai). Le soglie si scrivono prima di lanciare e non si cambiano dopo.
4. **Simulazioni.** Migliaia di carriere, prima, seconda e terza, con giocatore scarso, medio e forte e risposte sempre sì, sempre no, a caso, più una che impara dagli esiti. Prova su un gruppo di semi, conferma su un gruppo mai guardato. Di ogni controllo «zero casi» dimostra che sa trovare un errore messo apposta.
5. **Quanto dipende dalle ipotesi.** Quasi tutte le probabilità sono inventate. Cambiale (metà, una volta e mezza) e separa le conclusioni che reggono da quelle che dipendono dai numeri.
6. **Il gioco vero.** Con `?prova`, coi pulsanti veri: più carriere intere, risposte diverse, pagina ricaricata a metà, stagione lasciata, salvataggi della versione prima. Confronta con lo strumento (`confronto.py`) e lancia i collaudi collegati (avvenimenti, nuovo, tappa, inverno, diario, usura). Guarda le finestre con gli occhi, non solo i pixel.
7. **Lettura da giocatore.** Leggi per intero almeno 20 carriere raccontate (`--racconta`), di tipi diversi, e scrivi dove ci si annoia, dove una cosa non si capisce, dove due storie si contraddicono, dove una scelta non lascia traccia. È un tuo giudizio: dillo come tale.
8. **Cosa manca.** I quattro valori non sono nel gioco; l'usura non ha ancora effetti; la riparazione a metà stagione deve costare più Affidabilità; storie per Fiocco e terza barca; giornalisti; parola data da ritarare. Per ognuno: cosa blocca, cosa dipende da cosa, in che ordine conviene farlo. Le idee nuove tue vanno in fondo, separate, al massimo cinque, e rispettano le mie regole.
9. **Revisore indipendente.** Alla fine fai controllare i risultati a un subagente separato, che cerchi errori nei tuoi conti e conclusioni non dimostrate. Correggi e scrivi cosa ha trovato.

**Problemi già noti:** verificali, non fidarti. S8 non passa; P2, P4 e P5 non passano; terza carriera povera di storie; beneficenza senza rischio per i forti; storie 3 e 15 senza effetti; tappa di prova staccata dalla stagione; 24 barche e 6 circoli contro 12 e 3; alcune regate non finiscono; `CARRIERA.md` §2 vecchio.

**Appunti.** Tienili in `sperimentale/trama/APPUNTI-REVISIONE.md` mentre lavori: ora, cosa hai provato, comando, semi, numeri, cosa ne concludi, anche le prove andate male. Commit a ogni fase chiusa, così non si perde niente.

**Il PC.** Collaudi col browser col freno (`tests/freno.py 64 55`), al massimo due insieme, fermarsi sopra 72 °C; le prove lunghe su GitHub. Niente comandi che aspettano un mio permesso; se uno è bloccato, vai avanti col resto e dimmelo.

**Il rapporto di domattina.** Completo in `docs/REVISIONE-AVVENIMENTI.md`, con una tabella: ogni avvenimento, verdetto (tenere, correggere, rifare, togliere), motivo in una riga, prova. In chat al massimo una pagina, in italiano semplice:

1. gli errori tuoi, se ce ne sono;
2. cosa funziona, coi numeri;
3. cosa non funziona, dal più grave;
4. cosa manca, nell'ordine in cui lo faresti;
5. cosa non hai potuto verificare;
6. una sola domanda per me, la più importante.

Distingui sempre misurato, dedotto e opinione. Se qualcosa di già approvato secondo te non va, dillo e spiega perché. Non chiudere il turno finché non hai finito.
