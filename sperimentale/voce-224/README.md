# Voce 224: riesame della carriera fuori dalla regata

Strumenti di `docs/PROPOSTA-VOCE-224.md` (28 dicembre 2026). **Il gioco si legge soltanto:** il prototipo si aggiunge alla pagina dall'esterno, `index.html` e `js/` non cambiano.

Si lanciano dalla radice del progetto, uno per volta e col freno: `.venv-collaudi/bin/python tests/freno.py 64 55 .venv-collaudi/bin/python sperimentale/voce-224/NOME.py …`

| File | Cosa fa | Esito del 28 dicembre |
| --- | --- | --- |
| `riprova.js` | il prototipo: copia della regata, ritorno, prova senza salvare, guida del computer | — |
| `prova_a.py` | la copia riparte identica? | Deriva 6: 21 su 21 (semi 1-13 e 101-106, più 2 con `#collaudo`); Fiocco 6: 4 su 4 (301-304); Fiocco 24 «guardano tutte»: 3 su 3 (311-313); Deriva 24: 0 su 3, scarto massimo 1,07 m |
| `prova_b.py` | la partenza rifatta: quanto cambia da sola, si vede un miglioramento? | semi 1-30, 29 completi: 1,2 s da sola; 9,7 s con la guida puntuale |
| `prova_c.py` | la regata finita resta intatta? | 11 su 11 (semi 1-10 e 21) |
| `prova_d.py` | un minuto di bolina rifatto: quanto cambia da solo? | semi 201-216, 48 confronti: 0,4 m su 106, massimo 3,8 |
| `prova_24.py` | le prove A, B e C a 24 barche, «guardano tutte», allenamento; pensata per GitHub (`misura.yml`) | Fiocco, semi 701-720 (giro 52360441882): copia entro 2,04 m a 15 s, poi mediana 79 m a 75 s; regata intatta 20 su 20; stessa guida 4,8 s e 2 posti di differenza, guida puntuale meglio 10 e peggio 9. Deriva, seme 501: identica e intatta. **Giro della Deriva (52360448331) fermato a metà, non letto. La prova D (arrivi in regata lunga) non è mai stata corsa fino in fondo** |
| `racconto.py`, `racconto-1.jpg` … `racconto-6.jpg` | le sei immagini del disegno a 24 barche | nomi, frasi e punti d'esempio |
| `finestre.py`, `finestre.txt` | i testi di tutte le finestre, dalla pagina iniziale alla seconda stagione | 17 finestre |
| `coppa.py` | chi va sul podio di una tappa lo viene a sapere? | 6 coppe vinte, 0 annunciate |
| `bozze.py`, `bozza-1.jpg` … `bozza-3.jpg` | le bozze del primo pezzo, e la schermata finale di oggi con 24 barche | — |
| `conta.py`, poi `riassunto.py` e `domande.py` | conteggi sulle regate registrate (`registrazioni/`, fuori da git; i dati estratti restano in `$TMPDIR`) | 169 regate |

**Errori fatti misurando, da non rifare:**
- La prima stesura di `prova_c.py` dava 2 rossi su 10 per colpa sua: corsa e prova stavano in due `evaluate`, e nei secondi in mezzo la pagina pescava numeri a caso. Ora stanno insieme.
- Senza `R.torOk = true`, chiudere la pagina a metà della prova contava come un ritiro nella regata dopo.
- Con 24 barche i rivali fanno i conti a turno, e un conto a metà non si copia: riparte da capo, come in `js/fantasmi.js`.

## La tappa di prova (29 dicembre 2026, `js/tappa.js`)

| File | Cosa fa | Esito |
| --- | --- | --- |
| `misura_sfida.py` | S7: la sfida a inseguimento, pilota con la guida degli esperti | due barche uguali: 8, 6 e 5 vinte su 40 con 5, 12 e 20 m di vantaggio (semi 224001-224040). Rivale più lento, prima delle correzioni della revisione: 5, 7, 12 su 24 con 3, 6, 9 gradi (224001-224024); 9 gradi su semi nuovi 38 su 97 (224101-224200, letta prima della fine). Dopo: 13 e 16 su 24 con 9 e 11 gradi. **Scelti 20 m e 10 gradi: 51 su 100 (224301-224400)** |
| `misura_tappa.py` | S8: quante volte il pilota è primo dei suoi quattro, due regate a 24 barche per intero | **12 su 100, sotto il 15-50% atteso** (pilota principiante, semi 224501-224600, giro GitHub 52481107518); posto mediano nella tappa 15°, fra i primi dieci 23 volte; regata mediana 12,3 minuti; 1 regata su 200 non finita |
| `sorte.py` | con piazzamenti veri, quanto spesso capita ogni esito (solo sorteggi) | chi arriva fra i primi cinque è primo del circolo il 96% delle volte: la sfida rischia di essere la scelta ovvia |
| `misura_nuovo.py` | l'uscita in due (1.4.97): chi scappa lo perde, chi lo aspetta no? E lui, cresciuto, arriva più avanti? | scappando perso **32 su 40**, aspettando ce la fa **39 su 40** (45 m, semi 224901-224940); cresciuto **+4 posti** di mediana su 6 (60 coppie, semi 225101-225160) |

Una tappa navigata per intero (seme 5, ramo della sfida, regate finali comprese): 19° e 13° su 24, sfida persa per 11 s, nessun errore di pagina.
