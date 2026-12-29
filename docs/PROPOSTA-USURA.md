# Proposta: la barca che si consuma (voce 224)

**Ale, 29 dicembre 2026:** «Ci vorrebbe un contatore che mostra la barca e l'usura.» · «Non devo solo guidare veloce ma anche bene.» · «È raro rompere.» · «Conta come la tengo, come la restituisco o quanti soldi ho speso. Incide su uno dei miei indici?»

**Pezzo 1 costruito nella 1.5.0** (`js/usura.js`, solo `?prova`): il tasto «La tua barca» nel menu. I pezzi dopo aspettano: servono prima i quattro valori nel gioco.

## Seconda stesura (Ale, 29 dicembre, sera)

«Posso restituire la barca bella riparata, basta che ci spendo soldi... io direi: non riparo nulla, allora. Conta come la restituisco. E basta una stagione. Tre non hanno senso.» · «L'usura mi mostra dove sbaglio di più: strambate violente (albero)...»

**Deciso da Ale, 29 dicembre, notte:** niente soldi («complicano le cose»). A fine stagione la barca la sistemano loro, del tutto o in parte. Niente finestra dopo ogni regata («stanca»): si guarda da un tasto del menu. **Durante la stagione puoi chiedere una riparazione, ma costa più Affidabilità** che riportarla segnata: «così non avvengono le rotture». La barca a fine stagione racconta come hai navigato; l'inverno subito dopo ne vedi l'effetto. La prima stesura (tre barche rovinate di fila per restare senza offerte) era sbagliata: la carriera dura 4 stagioni e la barca cambia.

- **Contano solo i tuoi errori,** uno per pezzo: scafo gli urti per colpa tua, albero le strambate violente, vela le scuffie. Fuori gli urti senza colpa, il vento forte e le strambate fatte bene con tanto vento: non sono errori, e il disegno deve dire dove sbagli. Via anche le cime, che non indicavano nessun errore.
- A metà stagione il Coach può partire dal pezzo messo peggio e proporti una prova su quella manovra (idea di Ale: il Coach che vede dove perdi sempre).
- **La scelta, quando un pezzo è rovinato** (dopo): lo fai sistemare e perdi più Affidabilità, oppure corri così e rischi, di rado (F261), che si rompa e ti ritiri. Nessuno ti dice prima quanto pesa.

## I quattro valori: ognuno apre una cosa diversa, ogni inverno

I valori sono in `CARRIERA.md` §5 e **nel gioco non ci sono ancora**. Là i Risultati fanno il 70% di un'offerta e il resto è «da ripensare». Proposta di Claude, decide Ale:

| Valore | Cosa decide l'inverno dopo | Se è alto | Se è basso |
| --- | --- | --- | --- |
| **Risultati** | quante offerte e su quale barca | ti chiamano dalla barca sopra | poche offerte, stessa barca |
| **Correttezza** | quali circoli ti vogliono | anche quelli contro cui hai corso | chi hai urtato non ti cerca |
| **Preparazione** | se si fidano a farti salire | un provino sulla barca sopra anche senza titolo | si sale solo vincendo |
| **Affidabilità** | che barca ti danno | tenuta bene | già consumata; se hai anche mollato, nessuna offerta |

Ogni effetto arriva l'inverno subito dopo, con la causa detta. Il circolo in Deriva ti prende sempre (`CARRIERA.md` §3): non si resta mai a piedi.

## Pezzo 1: il tasto «La tua barca» (1.5.0)

Nel menu di Deriva, sotto «Torneo», solo nella stagione della versione di prova: il disegno coi tre pezzi colorati, una barra ciascuno, quanti errori, e una riga sul pezzo messo peggio. Contano le regate di stagione e la finale. Niente effetti, niente rotture.

Il gioco contava già questi tre errori (sono nel riquadro di fine regata): la regata non è stata toccata.

**Pesi, ipotesi di Claude:** si parte da 10 su 100; ogni regata 1; urto 12, strambata violenta 4, scuffia 12. Segnato da 35, rovinato da 75. Tarati sulle 37 regate intere di Ale (6 novembre - 26 dicembre: 0,22 urti, 0,22 scuffie, 0,89 strambate violente a regata).

**La prima taratura non è passata:** con 15, 5 e 15 una stagione come le sue usciva rovinata il 26% delle volte (soglia nostra: 20). Coi pesi nuovi 11% rovinata, 84% segnata, 5% a posto. Sono le stesse regate su cui i pesi sono stati scelti: la prova vera è la stagione che Ale giocherà.

## Criteri, scritti prima (soglie nostre)

| | Cosa | Soglia |
| --- | --- | --- |
| U1 | la regata non cambia: stessi semi con e senza contatori | 20 su 20 uguali al bit |
| U2 | i colpi contati sono quelli successi, contro un metro diverso | 20 regate su 20; almeno 5 con un urto, 5 con una scuffia, 5 con una strambata violenta, altrimenti non ha misurato |
| U3 | una regata pulita consuma poco | nessun pezzo oltre 12 |
| U4 | l'usura resta dopo aver ricaricato la pagina, e dopo un ritiro | sempre |
| U5 | finestra a 1360x650, Chromium e Firefox | 0 pixel di eccesso, anche con tutti i colpi insieme |
| U6 | versione pubblica | non compare niente |

Se l'usura sembra giusta lo dice Ale giocando 3 o 4 regate: nessun numero lo può dire.

## Dopo, un pezzo per volta

2. L'Affidabilità: la riconsegna, l'inverno dopo, e la riparazione chiesta a metà stagione che costa di più.
3. La rottura in regata, rara, solo per chi corre con un pezzo rovinato.
4. Gli altri tre valori.
5. La prova del Coach sul pezzo più consumato.

**Fuori** (Ale): i soldi, quindi anche il compagno che rinuncia ai suoi.

## Rischi

- Un tasto si può non guardare mai: se succede, ci pensa il Coach a nominarlo.
- Si può finire a guidare con paura. Per questo il pezzo 1 non toglie niente.
- Quanto un urto rovina davvero uno scafo non ha una fonte (voce 125).
- Senza riparazioni un errore della prima tappa resta fino in fondo: per questo la taratura è larga.
