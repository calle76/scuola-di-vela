# Voce 167 — Il carattere del rivale è della persona

*Proposta (fermata 1), 8 dicembre 2026, Claude (Opus); riscritta lo stesso giorno dopo le indicazioni di Ale. Nessuna riga di `js/` toccata. La parte A aspetta il via; la parte B si scrive per intero dopo le boe della 114.*

## 1. Cosa chiede Ale

- 8 dic: «perché la Ferraresi una volta è aggressiva e l'altra no? potrebbe diventarlo se cerca punti o se cerca di marcarmi, ma se no è una caratteristica di una persona» (`DECISIONI.md`, 8 dic).
- 8 dic, dopo la prima stesura: «l'aggressività non deve aumentare gli scontri ma cercare un testa a testa, un inseguimento, una marcatura, virate che mettono nel cono d'ombra per rallentare. Non penalità, che penalizzerebbero proprio chi cerca di superare l'avversario.» E: «non deve esserci questo comportamento solo verso di me, ma anche tra due avversari. Così come potrei farlo io verso un avversario.»
- Ordine deciso: **A subito, B dopo la 114** (le boe).

## 2. Com'è oggi (letto nel codice, `js/regate.js`)

- **Il carattere conta solo prima del via.** Prudente: parte 1 s più tardi (riga 441). Aggressiva: punta le barche mure a sinistra fra 15 e 40 m (righe 495-507), cioè cerca l'incrocio stretto, proprio quello che Ale non vuole. Normale: niente. Dopo lo sparo i tre guidano uguale.
- **Si sorteggia a ogni torneo:** una sola aggressiva per flotta, solo con gli esperti; le altre prudenti o normali a testa o croce (`sorteggiaAggressiva`, `carattere`, righe 131-132).
- **I tratti invece sono già della persona** (`rivaleTr`, `progress.rivali[nome].tr`; con l'amico `S.gruppo`, dal codice).
- **Il cono d'ombra vale per tutti** (dalla 1.2.25, F75; righe 806 e `gioco.js` 1015): il giocatore può già coprire un rivale, un rivale può coprire un altro rivale. Ma **nessun rivale reagisce quando è coperto** (la guida non legge `b.cop`): oggi chi è coperto resta lì. Il Coach avvisa solo il giocatore («Sei nel cono d'ombra…», `rotta.js` 446).
- **La marcatura** (1.3.50, F115, F116) c'è solo nell'ultima regata, e solo di un rivale verso il giocatore.

## 3. Parte A — subito (una versione, piccola)

**A1. Carattere di base, uno per persona, per sempre.** Nasce coi tratti, nello stesso punto (`rivaleTr`), per tutto il gruppo e bilanciato, e si salva in `progress.rivali[nome].car`:

| Gruppo | Aggressivi | Prudenti | Normali | Aggressivi attesi in flotta |
| --- | --- | --- | --- | --- |
| Zonale (flotta di 3 rivali) | 3 | 3 | 4 | 0,9 |
| Nazionale (flotta di 5 rivali) | 2 | 4 | 4 | 1,0 |

Quote: **ipotesi nostra**, scelte perché la media resti circa quella di oggi (1 per flotta). Conto esatto: zonale 0 aggressivi nel 29% delle flotte, 1 nel 53%, 2 nel 18%, 3 nello 0,8%; nazionale 0 nel 22%, 1 nel 56%, 2 nel 22%. Il torneo libero a 6 barche coi nomi zonali ha media 1,5.

**A2. Via la caccia prima del via.** L'aggressivo smette di puntare le barche mure a sinistra (righe 495-507 spente; `AGGRO_OFF` resta solo se serve a B). Finché non c'è la parte B, in acqua **l'aggressivo guida da normale**; il prudente continua a partire 1 s più tardi. Così la domanda «flotte con due aggressivi o nessuno» in A non pesa: non cambia niente in acqua.

**A3. La scheda «I rivali»** dice il carattere della persona: «aggressiva: cerca il testa a testa con chi ha vicino» lo scrive solo quando c'è B; fino ad allora «aggressiva (in acqua si vedrà più avanti)» sarebbe una promessa vuota, quindi in A la riga resta quella del comportamento vero: prudente «si lancia verso la linea un secondo più tardi», normale e aggressiva «niente di particolare in partenza». Testo da rileggere con Ale.

**A4. Dove resta il sorteggio di oggi:** regate libere (Rossa, Verde, Blu, senza nomi). Allenamento, tornei, stagioni e finale usano il carattere della persona.

**A5. Salvataggi e amico.** Salvataggi vecchi: chi ha `tr` senza `car` lo riceve alla prima lettura, per tutto il gruppo. Un torneo in corso finisce coi caratteri che ha. Con l'amico il carattere esce dal codice coi tratti, uguale nelle due pagine; **`ST_FORMA` sale a 2**, le stagioni di forma 1 in corso tengono il sorteggio di oggi. La 82 (rivali che crescono) non tocca il carattere.

### Criteri di A (soglie dichiarate ora)

| # | Cosa | Soglia | Come |
| --- | --- | --- | --- |
| A-K1 | Stesso nome, stesso carattere | 100% in 30 carriere × 20 tornei (semi 1-30), con più di 1000 confronti contati | pagina |
| A-K2 | Mescolanza del gruppo | esattamente la tabella in 100 gruppi nati (semi 1-100) | pagina |
| A-K3 | Aggressivi per flotta esperti | media fra 0,8 e 1,2 su 1000 tornei a 4 barche e 1000 del nazionale; 6 barche riportato com'è | pagina |
| A-K4 | Contatti prima del via, tornei esperti | **non sopra la 1.4.14** (togliere la caccia deve toglierne, non aggiungerne); calo riportato | giro «Misura», ≥ 450 regate |
| A-K5 | Partenze anticipate e posto medio dei rivali | entro ±10% della 1.4.14 | stesso giro |
| A-K6 | Con l'amico | stessi caratteri e classifiche nelle due pagine; forma 1 identica al bit | pagina |
| A-K7 | Regate libere | identiche al bit (`collaudo_impronta.py`) | locale |
| A-K8 | Scheda dei rivali a 1360×650 | nessun pixel di eccesso, nome più lungo | Chromium e Firefox |

Sempre `polare.js` e `raffiche_e_virate.js`. Soglie su semi 1-500, conferma su 501-1000. Collaudi al bit sulle regate del torneo con la v1.4.14 diventano rossi apposta: elenco scritto prima del giro (lezione della 1.4.11). Da ritoccare: `collaudo_aggressiva.py` (oggi prova la caccia: va riscritto o messo da parte fino a B).

## 4. Parte B — dopo le boe della 114 (qui solo l'impianto; proposta intera allora)

**Idea:** l'aggressività è pressione tattica dentro le regole, non contatto. **Fra tutte le barche**: rivale contro giocatore, rivale contro rivale, e **il giocatore contro un rivale** (che deve accorgersene e reagire).

**B1. Cosa fa l'aggressivo dopo il via**, quando ha un avversario vicino e alla pari (testa a testa):
- **copertura:** vira sulle sue vele, così che l'altro finisca nel suo cono d'ombra (F102, Chieffi: la virata «sulle vele» lo spinge dalla parte sbagliata; F75 per quanto vento toglie);
- **virata sotto la prua** dell'altro, che lo rallenta col proprio vento deviato (F102: da verificare se il nostro cono la rende);
- **risposta alle virate** dell'avversario (marcatura, come oggi nell'ultima regata, ma come stile e non solo verso il giocatore).

Il **prudente** fa l'opposto: si tiene in aria pulita, vira al traverso a distanza (F102, terza virata), lascia stare i duelli. Il **normale** non cerca nessuno.

**B2. Chi è coperto reagisce** (oggi nessuno lo fa): dopo qualche secondo nel cono vira o poggia per avere vento libero, come il Coach dice al giocatore. Il modo dipende dal carattere (l'aggressivo risponde e ingaggia, il prudente si allontana). Così anche la copertura del giocatore funziona come in mare: un rivale coperto soffre, poi si libera.

**B3. Il gradino con una ragione:** un rivale sale di un gradino (prudente → normale → aggressivo) per una regata se **marca** qualcuno (oggi la marcatura, allargata) o se **cerca punti** (nell'ultima regata, vincendola passerebbe primo: stesso conto di `marcaScelta`). Una riga lo dice prima della regata.

**B4. Prezzo vero:** chi copre uno si lega a lui e lascia passare gli altri: l'aggressivo non vince per forza.

**B5. Criteri già fissati ora** (per non sceglierli dopo): contatti e penalità degli aggressivi **non sopra quelli dei normali**; contatti totali non sopra la versione di prima; la copertura deve funzionare davvero (tempo nel cono e secondi persi del coperto, misurati); ogni coperto, rivale o giocatore, ha una via d'uscita che i rivali usano (tempo medio nel cono sotto una soglia da dichiarare). Fonti da rileggere: F102 (sul video, la trascrizione è di Gemini), F115, F116, F75; domanda al velista: quando e quanto si copre in una regata di derive, quando si smette.

**B7. Il Coach consiglia anche a te di marcare e coprire** (Ale, 8 dic: «ora mi avvisa solo che un avversario potrebbe farlo a me»). Tre momenti: (1) prima dell'ultima regata, solo quando il conto della classifica lo conferma (`marcaScelta` rovesciato: l'unico avversario che può ancora passarti), «ti basta arrivare davanti a X: marcala»; (2) in regata, davanti a quell'avversario sulle stesse mure e vicino, una frase breve come quella del cono d'ombra (`rotta.js` 446), che si spegne con gli aiuti (principio 3); (3) a fine regata, nella moviola, «qui potevi coprirla» (con la voce 59). Viene con B e non prima: senza B2 un rivale coperto non si libera, e il consiglio insegnerebbe una copertura troppo facile. Frasi solo da fonti (F102 sul video, F115, F116) e domanda al velista. Criteri: consiglio giusto ogni volta che compare (verificato col conto, 100% su tutti i casi contati e più di 0); quanto spesso compare (soglia da dichiarare); chi lo segue (pilota che marca contro pilota che non marca, stessi semi) guadagna davvero posti, riportato com'è.

**B6. Dove si aggancia:** è uno stato in più della guida a stati della 114 («ingaggio con X»), con isteresi, come «cedo a X». Per questo dopo la 114. Prepara la 82 (la bravura in bolina può pesare su come si copre).

## 5. Costanti nuove

A: le quote della tabella (ipotesi nostra). B: distanza e tempo dell'ingaggio, tempo prima di reagire nel cono, durata del gradino: tutte da dichiarare nella proposta di B.

## 6. Rischi

1. **A toglie la caccia: le partenze degli esperti diventano più facili.** A-K4 e A-K5 lo misurano; se il posto medio dei rivali peggiora oltre il 10% lo riporto, non lo correggo in A.
2. **Salvataggi:** un carattere già visto può cambiare una volta (la Ferraresi aggressiva ieri può nascere prudente). Detto nel `CHANGELOG.md`.
3. **B è guida dei rivali vera**, lavoro grosso: senza la 114 rischia gli stessi zig-zag della 104 (ingaggio che si accende e si spegne). Per questo dopo.

## 7. Lavoro (fermata 2 di A, se c'è il via)

Una versione (1.4.15): `rivaleTr` → anche `car`; tornei, finale, finale con l'amico e allenamento leggono il carattere della persona; caccia prima del via spenta; scheda; `ST_FORMA` 2. Collaudi: A-K1, A-K2, A-K3, A-K6, A-K8 in pagina (uno per volta, col freno); A-K4, A-K5 in un giro «Misura» mirato; `collaudo_nomi_rivali.py`, `collaudo_impronta.py`, i collaudi dell'amico; polare e raffiche. Modello: Opus.

## 8. Esito della parte A (fermata 2, 8 dicembre 2026, 1.4.15)

Via di Ale l'8 dic («vai con la parte A»). Fatto come al §3, con due differenze dichiarate:
- **`ST_FORMA` resta 1** (la proposta diceva 2): il carattere con l'amico esce da un generatore suo (`stRnd(seme, 2)` zonale, `3` nazionale) e non entra nelle classifiche calcolate (`stOrdine` usa solo le doti); i file restano compatibili, e venti, doti e numeri di guida sono identici alla 1.4.14 (A-K6, 800 tornei su 800).
- **Il carattere nasce con un generatore suo** (seme dalle doti del gruppo) e il sorteggio di prima si fa ancora, scartato: così tutti gli altri numeri a caso restano quelli della 1.4.14 (la prima versione consumava Math.random: scartata prima di misurare il resto).
- **La caccia è spenta solo nel torneo** (`R.tor`, rivali con nome); nelle regate libere resta, perché il testo prima della regata la promette («aggressiva in partenza») e `collaudo_aggressiva.py` la misura lì. Si toglie del tutto con la parte B.

| # | Esito |
| --- | --- |
| A-K1 | 2002 confronti, 0 sbagliati (Chromium e Firefox). Controprova col sorteggio di prima: 2015 sbagliati |
| A-K2 | 200 gruppi su 200 con le quote giuste |
| A-K3 | torneo a 4 barche 0,94 (flotte con 0/1/2/3 aggressivi: 267, 538, 187, 8); nazionale 1,07 (213, 523, 247, 17: con 3 c'è il dodicesimo, che viene dallo zonale). Torneo libero a 6 barche non misurato (la pagina di collaudo non lo crea da sola): atteso 1,5 |
| A-K4 | banco F6L, regata lunga, semi 29001-30200 (giri 48034308326 e 48034314191): contatti prima del via esperti 368 → 304 (−17%). Passa |
| A-K5 | partenze anticipate esperti 301 → 270 (−10,3%): soglia ±10%, **fuori di 0,3 punti in meglio**, riportato com'è. Posto medio dei rivali non misurato (il banco non arriva in fondo). Principianti senza soglia: anticipate 287 → 315 (+10%), contatti 402 → 405 |
| A-K6 | 2200 confronti con l'amico, 0 sbagliati; 800 tornei identici alla 1.4.14 per venti e doti |
| A-K7 | `collaudo_impronta.py` contro la 1.4.14: regate libere uguali salvo l'immagine del mare, che cambia anche fra due copie identiche della 1.4.14 in cartelle diverse (difetto dello strumento); diversa la regata del torneo, come atteso |
| A-K8 | `collaudo_nomi_rivali.py` verde (pannello e scheda senza eccesso, testo nuovo) in Chromium; Firefox nel giro |

## 9. Parte B: com'è oggi la copertura (base misurata, 8 dic 2026, 1.4.15)

`sperimentale/voce-167/misura_167b.py` (definizioni in testa al file), lettore `leggi_167b.py`; 450 regate lunghe del torneo col pilota per gruppo, Chromium, 0 errori. Giri 48062557475 (guardia 33001-33150) e 48062574383 (conferma 33151-33300).

| | guardia | conferma |
| --- | --- | --- |
| episodi di copertura (più del 10% di vento tolto per almeno 2 s), a regata | 3,9 | 3,9 |
| durata: mediana; 90% entro; oltre 20 s | 5,7 s; 19,2 s; 166 | 5,7 s; 19,9 s; 173 |
| vento tolto medio nell'episodio | 18% | 18% |
| come finisce: si separano senza virate / il coperto vira / boa / vira chi copre | 74% / 18% / 5% / 2% | 74% / 19% / 4% / 2% |
| occasioni di testa a testa (stesso tratto, di bolina, entro 10 lunghezze; una per coppia ogni 30 s), a regata | 23,3 (fra rivali 11,4) | 22,5 (10,7) |
| secondi nel cono a regata: prudente / normale / aggressiva / pilota | 11,5 / 11,4 / 11,8 / 14,7 | 10,7 / 11,8 / 12,2 / 16,1 |
| colpe nei contatti dopo i 30 s, a barca: prudente / normale / aggressiva | 0,018 / 0,030 / 0,035 | 0,014 / 0,020 / 0,033 |

**Cosa dice:** oggi la copertura c'è ma è casuale: episodi brevi (metà sotto 6 s), quasi sempre finiti perché le barche si separano da sole; chi è coperto vira per liberarsi meno di una volta su cinque, e il carattere non cambia niente (stessi secondi nel cono per tutti). Le occasioni per un testa a testa sono tante (più di 20 a regata). Già oggi gli aggressivi hanno più colpe dei normali dopo il via (0,035 contro 0,030; 0,033 contro 0,020), pur guidando uguale dopo lo sparo: B5 («non sopra i normali») va letto contro questa differenza di partenza. Il posto medio dei rivali conta solo gli arrivati (circa due su tre): non usarlo come metro così.
