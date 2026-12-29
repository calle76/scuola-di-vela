# Proposta: la barca che si consuma (voce 224)

**Ale, 29 dicembre 2026:** «Ci vorrebbe un contatore che mostra la barca e l'usura.» · «Non devo solo guidare veloce ma anche bene.» · «È raro rompere.» · «Conta come la tengo, come la restituisco o quanti soldi ho speso. Incide su uno dei miei indici?»

Fermata 1: niente codice finché Ale non dà il via. Si prova prima il pezzo 1, da solo.

## Su quale valore incide (proposta di Claude, decide Ale)

I quattro valori sono in `CARRIERA.md` §5: Risultati, Correttezza, Preparazione, Affidabilità. **Nel gioco oggi non c'è nessuno dei quattro:** sono decisi solo sulla carta (cercati in `js/`, nessun riscontro).

La barca va nell'**Affidabilità**, che oggi conta solo le mollate. Parte da 100; sotto 70 niente offerte.

| Cosa | Affidabilità |
| --- | --- |
| molli una barca a metà stagione (c'era già) | −25 |
| riporti la barca rovinata | −15 |
| la riporti più consumata, ma in ordine | 0 |
| la riporti com'era o meglio | +5 |
| un anno senza mollare e senza barca rovinata (c'era già, solo senza mollare) | +10 |

Una barca rovinata non chiude nessuna porta da sola; tre di fila sì (55), e anche una insieme a una mollata (60). Numeri nostri, da provare con lo strumento prima di usarli.

- **Come la tieni** non dà punti durante l'anno: si vede dal disegno, e alla fine da come la riporti.
- **Quanti soldi hai speso** non è un voto. Se spendere meno desse punti, converrebbe non riparare. I soldi sono il mezzo: spesi male, la barca torna rovinata.
- **La Correttezza resta com'è:** conta i contatti con colpa. Un urto per colpa tua pesa quindi due volte, sul valore e sulla barca; uno senza colpa rovina solo la barca.

## Pezzo 1: il disegno dopo ogni regata

**Quando si vede:** alla fine della prima regata di stagione, solo nella versione di prova. Niente soldi, niente rotture, niente effetti sui valori.

Dopo l'arrivo: il disegno della barca con quattro pezzi (vela, albero, cime, scafo) e una riga per ogni colpo («2 strambate dure: albero»). L'usura resta da una regata all'altra per tutta la stagione. La barca comincia già un po' usata.

**Cosa conta il gioco.** Ci sono già: contatti (tutti, anche senza colpa), scuffie, strambate a vela aperta, virate e strambate. Da aggiungere: strambate con più di 12 nodi, minuti con più di 14 nodi. Sono solo contatori: leggono la regata, non la cambiano.

**Costanti, tutte ipotesi di Claude** (quelle della pagina di prova, in centesimi di pezzo):

| Colpo | Scafo | Albero | Vela | Cime |
| --- | --- | --- | --- | --- |
| urto | 17 | 3 | – | 2 |
| scuffia | – | 9 | 10 | 4 |
| strambata dura | – | 4 | 1,5 | 1,5 |
| minuto oltre 14 nodi | – | 0,4 | 1,2 | 0,5 |
| uso normale, a regata | 1 | 1 | 2 | 3, più 0,35 a virata e 0,4 a strambata |

**Un difetto già visto:** nelle undici regate di Ale, solo coi colpi, l'albero prende 155 punti, la vela 99, le cime 71, lo scafo 68. L'albero si consuma troppo in fretta, quasi tutto per le strambate dure: è il primo numero da guardare quando Ale gioca.

## Criteri, scritti prima (soglie nostre)

| | Cosa | Soglia |
| --- | --- | --- |
| U1 | la regata non cambia: stessi semi con e senza contatori | 20 su 20 uguali al bit |
| U2 | i colpi contati sono quelli della registrazione | 20 regate su 20; almeno 5 con un urto e 5 con una scuffia o una strambata dura, altrimenti non ha misurato |
| U3 | una regata pulita consuma poco | nessun pezzo oltre 12 |
| U4 | l'usura resta dopo aver ricaricato la pagina, e dopo un ritiro | sempre |
| U5 | finestra a 1360x650, Chromium e Firefox | 0 pixel di eccesso, anche con tutti i colpi insieme |
| U6 | versione pubblica | non compare niente |

Se l'usura sembra giusta lo dice Ale giocando 3 o 4 regate: nessun numero lo può dire.

## Dopo, un pezzo per volta

2. I soldi e le riparazioni fra una tappa e l'altra.
3. La condizione della barca nelle offerte d'inverno, la riconsegna e l'Affidabilità.
4. La rottura in regata, rara (F261).
5. Il compagno che rinuncia ai suoi soldi per te, e tu per lui.

## Rischi

- Un'altra finestra a fine regata, dove c'è già il Coach: se stanca, il disegno va nella finestra della tappa.
- Si può finire a guidare con paura. Per questo il pezzo 1 non toglie niente.
- Quanto un urto rovina davvero uno scafo non ha una fonte (voce 125).
- Chi paga in Deriva e sul Fiocco, nella realtà, è da chiedere al velista.
