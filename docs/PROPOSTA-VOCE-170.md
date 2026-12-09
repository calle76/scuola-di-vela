# Voce 170 — Controprove per i collaudi che non ne hanno (fermata 1)

*9 dicembre 2026, Opus. Chiesta da Ale dopo la 169 («quando li testerai?»); ordine deciso da Ale: prossima sessione, prima della 168.*

**Perché:** dopo la 169 circa 90 collaudi (quasi tutti brevi) non sono mai stati provati con un errore messo apposta: sappiamo che passano, non che cadrebbero.

**Come:**
1. **Giro su GitHub per `tests/controprove.py`** (nuovo, piccolo): lancia le righe della tabella a gruppi (`--solo`), un lavoro per gruppo e browser, sotto i 20 lavori insieme. Nasce con la sua prova: una riga mutante che deve risultare presa e una neutra che deve restare verde, più una riga sbagliata apposta (mutante che non cambia niente) che deve risultare «non presa».
2. **Una riga mutante e una neutra per collaudo**, scritte prima di lanciarle partendo dai criteri in testa al collaudo, non da come è fatto. Ordine: (a) salvataggi e carriera (ricarica, carriera, carriera_file, carriera_intera, medaglie, libretto, stagione, bacheca, nazionale); (b) punti e regole (giri, penalità, linea, segnali, regola17, 431a, cono, layline, distacchi); (c) lezioni ed esami; (d) disegno, schermate, suoni, menu.
3. Quelli non presi si elencano, uno per uno: rinforzare il collaudo o accettarlo dichiarandolo.

**Criteri (attese nostre):** mutanti presi almeno 90%; neutre rimaste verdi 100%; il gioco (`js/`, `index.html`) non cambia.

**Modello:** Opus per il punto 1 e per i gruppi (a) e (b); Sonnet per (c) e (d).
