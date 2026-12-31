# Voce 168 — Regola 18: il verdetto non si ribalta per una poggiata all'ultimo (fermata 1)

*8 dicembre 2026, sera, Opus. Solo proposta: il codice del gioco non cambia. Nasce dalla regata del velista dell'8 dic alle 18:51 (`OSSERVAZIONI-GIOCANDO.md`, ultima voce).*

## 1. Il caso

Boa di bolina da lasciare a sinistra. Rossa e il velista arrivano mure a sinistra; la Rossa entra per prima nella zona (12,6 m), il velista è a 21 m e sta virando: il gioco apre il debito «il velista deve lo spazio alla Rossa» (`aggiornaZona18`, `js/regate.js`). Il velista finisce la virata fuori dalla zona ed è mure a dritta; da qui le due barche sono di bolina con mure opposte e il debito è sospeso (`debito18` → `mureOpposteBolina`, 18.1(a)(1)). Per 5,6 s la Rossa tiene la rotta; al contatto sta poggiando per girare la boa e passa da 73° a 76° dal vento. Oltre `BOL_MAX` = 75° non è più «di bolina», la sospensione cade, il debito torna a contare e con la 43.1(b) la colpa va al velista. Al decimo di secondo prima sarebbe andata alla Rossa (regola 10).

**Il difetto:** la sospensione della 18.1(a) si decide nell'istante del contatto, su una soglia di prua. Una barca mure a sinistra che poggia all'ultimo per girare la boa si «guadagna» lo spazio contro una mure a dritta.

## 2. Cosa dicono le fonti

- Regolamento 2025-2028 (`fonti-pdf/RRS-2025-2028-World-Sailing.pdf`), 18.1(a): la regola 18 non vale fra barche con mure opposte di bolina. Non dice con un numero quando una barca che gira la boa smette di essere di bolina.
- Lettura comune (non verificata su un caso ufficiale): alla boa di bolina fra mure a sinistra e mure a dritta vale la regola 10, non la 18; per questo i corsi insegnano a non arrivare in zona mure a sinistra (trascrizione in `fonti-pdf/trascrizione-regole-di-regata.md`, §11, sulla 18.3).
- **Da chiedere al velista** (una fonte in più, `DOMANDE-AL-VELISTA.md`): in questa scena, di chi è la colpa? Una barca mure a sinistra che poggia per girare la boa è ancora «di bolina» per la 18.1(a)?
- Da cercare: un caso del Case Book di World Sailing sulla 18.1(a) alla boa di bolina (`CASE-BOOK-MAPPA.md` non ne ha uno mappato).

## 3. Il modello più semplice plausibile

**Isteresi della sospensione.** Se due barche sono state di bolina con mure opposte in un momento qualunque degli ultimi `T181` secondi, la regola 18 resta sospesa fra loro, anche se adesso una delle due ha passato `BOL_MAX`. La sospensione cade solo se lo stato dura più di `T181` (per esempio la Rossa che, girata la boa, va davvero in poppa) o se una delle due cambia mure.

| Costante | Valore | Appoggio |
| --- | --- | --- |
| `T181` | 3 s; varianti 2 e 5 s nello stesso giro | nessuna fonte: è più del tempo della poggiata in boa vista nel caso (0,5 s da 73° a 76°, circa 3 s per arrivare in poppa); ipotesi nostra |
| `BOL_MAX` | 75°, invariato | ipotesi nostra già dichiarata (1.3.49) |

Niente altro cambia: il debito si apre come oggi, la guida dei rivali non cambia (la 18 decide solo colpe e semaforo).

**Alternativa scartata per ora:** cancellare il debito quando chi lo deve passa a mure a dritta fuori dalla zona. È più vicina alla lettera della 18.2, ma cambia molti più verdetti e tocca la 18.3 semplificata del gioco. Si tiene come seconda variante se la prima non passasse C1.

## 4. Criteri (soglie scritte ora; attese nostre)

| # | Cosa | Soglia |
| --- | --- | --- |
| C1 | La scena del velista (18:51, 5:50) rigiudicata con la regola 18 accesa e la boa ricostruita dal file | colpa alla Rossa, regola 10, con tutte e tre le varianti di `T181` |
| C2 | Casi ufficiali (`collaudo_casi.py`) | nessuna scena cambia esito |
| C3 | `collaudo_regola18.py` e gli altri confronti al bit | cambiano solo i contatti alla boa con mure opposte; si contano e se ne leggono 10 a mano: in nessuno la colpa nuova contraddice la regola 10 fra due barche di bolina |
| C4 | Giro «Misura» di 450 regate lunghe (semi mai usati): contatti alla boa con verdetto cambiato | riportato; se oltre il 10% dei contatti alla boa, si guarda prima di decidere |
| C5 | Contatti alla boa per regata | non più di +5% (la guida non cambia: se cambiano, c'è un errore) |

Strumento nuovo per C1: una variante di `tests/rigiudica_registrazioni.py` che rimette la boa (dal file: lato e posizione da dove le barche la girano) e accende la regola 18; vale anche per i prossimi casi alla boa.

## 5. Rischi

(1) Il caso registrato è uno solo: la soglia `T181` non si può tarare su un gruppo e confermare su un altro con scene vere; il banco (voce 102) ha le scene alla boa per farlo. (2) Se il velista dice che la Rossa, poggiando, aveva diritto allo spazio, la proposta cade: la sua risposta è una fonte, si confronta col Case Book. (3) Tutti i confronti al bit con contatti alla boa cambiano.

## 6. Serve da Ale

Il via («via 168»). Utile prima: la risposta del velista alla domanda del §2.

## Esito (11 dic 2026, via di Ale): NON entra, C1 non passa

Codice provato: `sperimentale/voce-168/v168.patch` (memoria di coppia di T181 = 3 s: la 18 resta sospesa se poco prima le due barche erano di bolina su mure opposte).

- **C1 non passa.** La 18 viene sospesa, ma nella scena delle 18:51 la colpa resta alla stessa barca per la **regola 15** (con T181 2, 3 e 5): il velista acquista la precedenza finendo la virata a 346,24 s e il contatto è a 349,84 s, cioè **3,6 s** dopo. La prova dello spazio della Rossa (reazione 1,5 s, 15°/s) dà 0,37-0,64 m, sotto il margine di 1 m del gioco. Nel documento e nelle osservazioni si leggeva «regola 15 rispettata»: **era sbagliato**, il tempo era contato dalla prua al vento.
- **C2 passa:** `collaudo_casi` verde in Chromium e Firefox (giro 48784610304). **C3 non misurato** (inutile dopo C1).
- **C4:** 450 regate lunghe (giro 48784573193): **1 verdetto cambiato** (seme 80116, da 18 a 15; la colpa resta alla stessa barca). **C5 passa:** contatti alla boa 7 e 7, in tutto 380 e 380.
- **Conclusione:** il difetto della 18 c'è, ma è rarissimo (1 su 450 regate) e nel caso vero cambia solo il motivo, non chi ha torto. Il gioco resta com'è.
