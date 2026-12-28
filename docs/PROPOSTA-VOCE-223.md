# Voce 223 — La protesta

*Fermata 1 (27 dicembre 2026). Nessuna riga del gioco toccata. Nasce da Lucio (oss. 210: «una barca avrebbe potuto protestare incrociandomi, e avrebbe avuto ragione») e da Ale: «non si potrebbe inserire la protesta?». Idea di Ale del 16 ottobre, decisa per il livello 2 il 23 ottobre e mai fatta.*

## 1. Cosa dicono le fonti (parafrasi)

- **F15, 60.1 e 60.2:** ogni barca può protestare un'altra. Deve gridare «Protesto» alla prima occasione ragionevole; la bandiera rossa serve solo sopra i 6 m, quindi non alle nostre barche.
- **F15, 60.5(c):** se la giuria trova l'infrazione, la barca è squalificata; non se ha già scontato la penalità prevista. **44.1:** chi può aver sbagliato si toglie dai guai con due giri, o con la penalità sul punteggio se il bando la prevede (44.3).
- **Case Book, Caso 88:** «tenersi lontano» è più di «non toccarsi»: si può evitare l'urto e avere torto lo stesso.
- **Case Book, Caso 50** (mure a sinistra contro mure a dritta, senza contatto): se chi ha la precedenza non ha cambiato rotta e non c'era un timore ragionevole di urto, protesta respinta; se ha cambiato rotta e c'era un dubbio ragionevole che l'altra passasse, l'altra è squalificata.
- **F228** (tre mondiali 470, `PROPOSTA-VOCE-216.md` §1): 8 udienze fra barche in 58 prove di flotta (0,14 per prova); in 6 su 8 **non c'era stato contatto**. La protesta vera è rara, e riguarda soprattutto incroci come quello di Lucio.

## 2. Quante volte succederebbe (77 regate registrate, dal 5 al 27 dicembre)

Strumento: `sperimentale/voce-223/conta_incroci.py` (legge e basta; `--prova`: 5 scene costruite, tutte giuste). Solo regola 10, dopo il via, lontano dalle boe. **Stretta:** a rotte ferme gli scafi si toccherebbero entro 5,2 s, chi ha la precedenza gira di almeno 10° e l'altra no. **Larga,** aggiunta *dopo* aver visto l'esito della stretta: basta passare a meno di 1 m, o che l'altra giri dopo.

| Incroci senza contatto, in 77 regate | Stretta | Larga |
| --- | --- | --- |
| Il giocatore ha torto (un rivale potrebbe protestare) | **2** | **11** |
| Il giocatore ha ragione (potrebbe protestare lui) | **0** | 2, tutti e due falsi (barche mai sotto i 10 m) |
| Fra rivali, 23 regate a 24 barche | 16 (0,7 a regata) | 151 (6,6 a regata) |

Contatti del giocatore nelle stesse 77 regate: **37** (22 dopo il via, 15 prima); 17 per colpa sua, 20 per colpa di un rivale.

**Cosa vuol dire:**
- **Sugli incroci da soli la protesta non si vedrebbe quasi mai:** una volta ogni 7 regate con la definizione larga, ogni 38 con la stretta. Realistico, ma poco per un pezzo di gioco nuovo.
- **Protestare contro un rivale per un incrocio non servirebbe mai:** o si scansano loro, o c'è l'urto.
- **Aggiungendo i contatti si arriva a circa una volta ogni 2 regate** (37 contatti più 2 incroci, 39 in 77).
- Fra rivali la definizione larga darebbe 6-7 proteste a regata: troppe. Loro restano fuori.

**Limiti:** il file non dice *perché* chi ha la precedenza ha girato; vento e guida dei rivali cambiano da una versione all'altra; regole 11-13, 15, 16 e 18 senza contatto non contate; le regate con 24 barche sono 23.

## 3. Modello proposto (versione A, il più semplice)

Vale solo per i fatti in cui c'è il giocatore: i suoi contatti e gli incroci **stretti** di regola 10. Fra rivali resta l'arbitro automatico di oggi.

1. **Un rivale protesta contro di te.** Compare «Protesto!» col nome della barca. Hai 10 s per **accettare la penalità** (tasto P): la stessa di oggi, giri o punti. Se non premi, continui e **la giuria decide all'arrivo**: torto, squalificato; ragione, niente. Il perché si legge a fine regata.
2. **Tu protesti contro un rivale.** Dopo un contatto hai 10 s per premere P. Se ha torto lui, prende la sua penalità; se hai torto tu, vale il punto 1. **Se non premi, non succede niente a nessuno**, come in acqua.
3. **Quando compare la scelta il gioco non dice chi ha ragione:** è la domanda che insegna. Se il semaforo è acceso, in quel momento si spegne.
4. **La giuria è quella di oggi** (`chiCede1516`) per i contatti; per gli incroci si aggiunge solo il caso stretto di regola 10. Nel dubbio la protesta non parte.
5. **All'inizio solo nell'allenamento**, con un'opzione «Protesta» spenta. Torneo e carriera non cambiano finché non è stata giocata.

**Costanti nuove:** 5,2 s e 10° sono quelle già nel gioco (T15, G16). 10 s per scegliere, 35° dal vento e 20 m dalla boa: **ipotesi nostre**.

**Semplificazioni da dichiarare nel gioco:** i rivali protestano sempre quando il caso è netto; la giuria vede tutto e non serve un testimone; niente bandiera, modulo né udienza.

## 4. Criteri (soglie nostre, scritte prima del codice)

| | Cosa | Soglia |
| --- | --- | --- |
| R1 | Spenta, il gioco è identico alla versione prima | al bit, 20 regate a semi fissi, Deriva e Fiocco |
| R2 | Scene costruite: Caso 50 (le due metà), Caso 88, l'incrocio di Lucio, stesse mure, 13, 15, boa, contatto con torto e con ragione | tutte giuste, con 20 piccoli spostamenti ciascuna |
| R3 | Il gioco trova gli stessi incroci dello strumento | tutti gli stretti, 0 in più, su 40 regate a semi mai guardati; se gli stretti sono meno di 5 si aggiungono regate |
| R4 | Proteste ingiuste: casi estratti da R3 guardati uno per uno | 0 |
| R5 | Ogni protesta finisce: accettata, respinta o squalifica, mai due penalità per lo stesso fatto | 100%, almeno 100 proteste |
| R6 | Pannello a 1360x650, caso peggiore | 0 pixel di eccesso, Chromium e Firefox |

## 5. Rischi

- **La giuria che sbaglia pesa di più:** oggi costa un punto, qui una squalifica. Nelle regate di Lucio la rilettura dà un colpevole diverso in 6 contatti su 46, e non sappiamo se sbaglia il gioco o il rilettore (oss. 212). Prima di portarla fuori dall'allenamento va capito.
- **Un'altra cosa da leggere** mentre si guida: dieci secondi con una scelta, nel momento più affollato.
- **Si può barare tacendo:** chi non protesta lascia impunito il rivale. È così anche in acqua.

## 6. Cosa non si propone

Proteste fra rivali; incroci di regola 11 o alla boa (troppo dubbi senza contatto); rivali che a caso non protestano (nessuna fonte per la probabilità, come nella 216). Il ricordo del rivale nella carriera viene dopo, se piace.

## 7. Da decidere (Ale)

Il via alla versione A: protesta su contatti e incroci del giocatore, prima solo nell'allenamento e spenta.

## 8. Esito: 1.4.89 (27 dicembre 2026, via di Ale)

**Cambiato rispetto alla proposta:** due tasti (P protesto, G accetto) uguali a ogni contatto: con uno solo il gioco avrebbe rivelato chi aveva torto. I contatti fra due rivali con colpa del giocatore restano all'arbitro automatico, per lo stesso motivo.

| # | Esito |
| --- | --- |
| R1 | passa: 20 su 20 al cm (anche in Firefox) |
| R2 | passa: 9 scene, 20 su 20. Il Caso 88 è solo «il gioco tace»: **non** è riconosciuto |
| R3 | **prova debole.** 0 in più, ma gli incroci stretti veri sono 2 (21 e 27 dic, tutti e due trovati): ne volevamo almeno 5. In 240 regate col pilota nessuno. **Definizione cambiata dopo aver visto i risultati:** se il rivale vira non si conta (2 casi: 17 nov, seme 7445); prima il gioco ne taceva 2 che lo strumento contava |
| R4 | 0 ingiuste, ma su 2 casi soli; il revisore ne aveva costruite 3, corrette |
| R5 | passa: 497 contatti in 240 regate (245 prima delle correzioni, 252 dopo), tutti chiusi, nessuna squalifica sbagliata |
| R6 | passa: 0 px, Chromium e Firefox |

**Revisione indipendente:** 7 difetti, corretti tutti tranne uno piccolo (con giri non fatti e giuria insieme, il testo finale cita solo la giuria; l'elenco ha tutte e due). Restano dubbi: il rivale che ha torto si allontana subito, e chi conosce il gioco potrebbe capirlo.

## 9. Il collaudo rosso del 28 dicembre 2026 (gioco non toccato)

Rosso in Chromium nel giro notturno 52261534210: R1, 3 regate su 20 diverse dalla 1.4.88. **Causa nel collaudo:** apertura e corsa in due `evaluate`, coi fotogrammi in mezzo che pescano numeri a caso. Insieme: 20 su 20 (giro 52307928565).
**Con le regate riproducibili è uscito che R3a passava quasi a vuoto** (0 incroci), e due casi in cui gioco e strumento non concordano. Guardati passo per passo, ha ragione il gioco in tutti e due:

| Seme | Che cosa succede | Il collaudo sbagliava perché |
|---|---|---|
| 7302, Rossa | cede al giocatore, gira di 18°, il gioco decide a 104,6 s; vira a 106,6 | scartava ogni rivale che vira entro 7 s; ora fino alla decisione |
| 7303, Gialla | cede a un'altra barca (Bassi): il gioco tace apposta | dalla traccia non si vede; ora si legge a chi cede e il caso si dichiara «non contato» |

**I due esoneri sono cambiati dopo aver visto i risultati.** Conferma su 120 regate mai guardate, semi 7600-7719, Chromium. **Criterio scritto prima:** gli incroci del gioco e quelli dello strumento sono tutti gli stessi; con meno di 5 incroci si scrive «prova debole»; ogni caso diverso si guarda uno per uno.

**Esito (28 dicembre 2026).** Collaudo intero: 47 controlli su 47 in Chromium e Firefox (giro 52312897415). **La conferma sulle 120 regate non passa il criterio** (giro 52312903324): 119 uguali, una no. In più, **prova debole:** un solo incrocio del gioco in 120 regate.

- **Seme 7700, Grigia a 30,4 s:** il gioco conta la svolta del rivale da 28,2 s e trova 10°, che è la soglia; lo strumento parte 0,2-0,4 s dopo e trova 8°. Differenza di campionamento sul bordo, non di regola: il rivale stava davvero cedendo al giocatore, che aveva torto. **Nessuna soglia ritoccata;** resta una differenza nota.
- Altri 2 casi non contati perché il rivale cedeva a un'altra barca (gioco e strumento concordi nel non dare protesta).
- **Registrazioni vere** dei tre giorni con casi (17 nov, 21 e 27 dic, 9 regate): 0, 1 e 1 incroci, tutti comuni. Le altre registrazioni non sono state rilette.
