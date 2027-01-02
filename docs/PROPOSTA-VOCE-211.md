# Voce 211: i rivali passano sopra le boe (proposta, 2 gennaio 2027)

**Via di Ale il 2 gennaio 2027. Provata: tre criteri non passano (§7). Il gioco non è toccato.**

## 1. In breve

- I rivali toccano le boe molto spesso e non pagano niente. A te un tocco costa un giro nelle regate coi giri di penalità, e lì la boa ti respinge.
- **Proposta, in due passi:** prima i rivali imparano a passare più larghi; poi la boa diventa solida anche per loro. La penalità solo dopo, se i tocchi rimasti sono pochi.

## 2. Misurato (gioco 1.5.16, `sperimentale/voce-211/conta_211.py`, 300 regate intere, Chromium)

Tocco = lo scafo arriva al bordo della boa disegnata, fra quelle che contano in quel momento (regola 31). Venti 6, 10 e 14 nodi.

| | Regate | Tocchi a regata | Ogni 100 rivali | Sopra la boa | Giri a vuoto |
|---|---|---|---|---|---|
| Deriva, 6 barche | 120 | 1,4 | 28 | 71 su 171 | 14 |
| Fiocco, 6 barche | 120 | 2,2 | 43 | 119 su 258 | 44 |
| Deriva, 24 barche | 30 | 5,9 | 26 | 77 su 178 | 35 |
| Fiocco, 24 barche | 30 | 10,8 | 47 | 152 su 325 | 51 |

- **Non è la folla:** solo in 130 tocchi su 932 c'è un'altra barca entro 8 m. È la rotta scelta che passa troppo vicina.
- **Due posti fanno quasi tutto:** la boa di bolina (570 su 932) e, con 6 barche, la boa dello spillo alla partenza (172 su 429).
- **Giri a vuoto:** oltre 450 gradi vicino alla boa da girare, senza penalità da scontare. Sono 144 su 2580 rivali. Il limite di 450 gradi è nostro.

## 3. Modello più semplice

Solo rivali, Deriva e Fiocco, in `js/regate.js`. Un passo per volta, ognuno misurato da solo.

- **A, più larghi:** se la rotta di un rivale, nei prossimi 4 secondi, passa a meno di 2,5 m dal centro di una boa che conta, la sposta del minimo che basta, dal lato giusto. Prima del via vale per lo spillo. Non vale se sta evitando un'altra barca.
- **B, boa solida:** chi la tocca viene spinto fuori e perde il 40% della velocità, come già succede a te e come fa la barca della giuria con tutti.
- **C, penalità:** un giro anche a loro. Si decide dopo A e B, con la sua misura.

**Costanti nuove, ipotesi nostre:** 4 s, 2,5 m (0,9 di boa più circa mezza larghezza e un margine).

## 4. Criteri (attese nostre, scritte prima di provare)

Semi nuovi, un gruppo per scegliere e uno per confermare. Deriva e Fiocco, 6 e 24 barche.

| # | Cosa | Soglia |
|---|---|---|
| E1 | Tocchi ogni 100 rivali, con A | almeno −70% in ognuno dei quattro casi |
| E2 | Passaggi sopra la boa, con A e B | 0 con B; con A da sola almeno −80% |
| E3 | Giri a vuoto e boe dal lato sbagliato | non in aumento |
| E4 | Contatti fra rivali | al più +10% |
| E5 | Tempi d'arrivo, mediana | entro l'1% |
| E6 | Rivali partiti oltre 60 s e non arrivati | non in aumento |
| E7 | Fermi contro una boa più di 10 s, con B | 0 |
| E8 | Barca del giocatore e fisica | identiche al bit |

**Controprova:** lo stesso contatore sulla 1.5.16 deve dare i numeri del §2.

## 5. Rischi

- **Chi si allarga alla boa può incrociare altre barche.** È il rischio più grosso, soprattutto con 24 barche.
- **Coi rivali più precisi le regate possono diventare un po' più difficili.** Lo dice E5.
- La penalità (C) con 11 tocchi a regata riempirebbe il campo di barche che girano: per questo viene per ultima.

## 6. Fonti

Regola 31 e 44 del Regolamento di regata (F15), già usate per il giocatore. Nessuna fonte dice a quanti metri si passa da una boa: i numeri sono nostri.

## 7. Esito (2 gennaio 2027): non passa tutta, non accesa

**Ale, 2 gennaio: così non entra, non vuole contatti in più.** Nuova soglia di E4, scritta prima delle prove q, r, s: **nessun contatto in più** rispetto alla 1.5.17, su almeno 480 regate a 6 barche e 60 a 24. Varianti: q spillo non solido; r spillo lasciato com'è oggi; s solo boe del percorso solide, senza passare più larghi.

Quattordici varianti in quattro gruppi (`sperimentale/voce-211/scelta-*.patch`, semi 211401-211420). Scelta la «i» (A e B insieme), corretta dopo la revisione indipendente: è `scelta-p.patch`.

**Diverso dalla proposta:** si guarda 6 s avanti, non 4; allo spillo, se non c'è posto, si vira; alla boa di bolina anche i punti di passaggio sono più larghi (`PASSO_M` e `M_DIR` da 3 a 5 m, `SOPRA_M` da 2 a 4); chi scansa una barca guarda anche la boa, se così non le si avvicina. La boa è solida per i rivali in tutte le regate; per il giocatore, come oggi, solo in quelle coi giri.

Conferma su semi mai guardati (6 barche 211701-211740, 240 regate; 24 barche 211601-211610, 60 regate), prima → dopo:

| # | Deriva 6 | Fiocco 6 | Deriva 24 | Fiocco 24 | Passa |
|---|---|---|---|---|---|
| E1 tocchi ogni 100 rivali | 27,8 → 14,0 (−50%) | 46,2 → 20,2 (−56%) | 29,0 → 11,9 (−59%) | 42,0 → 17,2 (−59%) | **no** |
| E2 sopra la boa | 90 → 0 | 134 → 0 | 98 → 0 | 157 → 0 | sì |
| E3 giri a vuoto | 13 → 12 | 23 → 27 | 26 → 38 | 50 → 35 | **no** in due casi |
| E3 boe dal lato sbagliato | 1 → 1 | 2 → 5 | 7 → 3 | 10 → 4 | **no** in un caso |
| E4 contatti fra rivali | 111 → 132 (+19%) | 68 → 77 (+13%) | 121 → 117 | 86 → 57 (−34%) | **no** a 6 barche |
| E5 tempo mediano | −0,1% | −0,5% | +0,4% | −0,3% | sì |
| E6 partiti oltre 60 s | 3 → 5 | 14 → 21 | 22 → 22 | 51 → 70 | **no** |
| E6 non arrivati | 0 → 0 | 0 → 0 | 2 → 1 | 7 → 4 | sì |
| E7 fermi contro una boa | 0 | 0 | 0 | 0 | sì |

- La «i», prima delle correzioni, su altre 240 regate a 6 barche: tocchi −49% e −63%, contatti 112 → 113 e 68 → 67, oltre 60 s 6 → 12 e 17 → 17.
- **Ritardi:** a 6 barche col Fiocco 10 dei 14 nuovi sono di barche che prima toccavano lo spillo, e passarci attraverso faceva guadagnare tempo. A 24 barche no: 26 su 33 non l'avevano mai toccato, causa non trovata.
- **Resta lo spillo:** −31% e −45% a 6 barche. Alle boe del percorso i tocchi calano di più.
- **Costo di calcolo:** a 24 barche +5% e +3% a passo.
- E8 (identico al bit per il giocatore) e collaudi: giro completo con la patch 53264915646, in corso quando è stata scritta questa riga.

**I contatti si sono sommati? (2 gennaio 2027, giro 53270802730.)** 1.4.84 contro 1.5.17, 6 barche, guida «di oggi», 120 regate per barca, stessi semi: contatti fra rivali Deriva 112 → 112 (regate uguali in tutti i conteggi), Fiocco 60 → 68 (fascia al 95% della differenza: da −12 a +28, non dimostrato). Prima della 1.4.84 non misurato qui.

**Varianti q, r, s: fermate a metà** (guida «di oggi», che si toglie). Parziali, non valgono come scelta: `q` (spillo non solido) contatti fra rivali 105 → 95 in 114 regate di Deriva e 68 → 65 in 113 di Fiocco, fasce a cavallo dello zero; sopra la boa 92 → 28 e 137 → 45. Si rifanno a 24 barche con «guardano tutte».

## 8. Si riparte da qui (via di Ale, 2 gennaio 2027, sera; gioco 1.5.19)

Ale: la correzione dei ritardi in Deriva «aspetta la 211, vai avanti con quella».

- **Cosa è cambiato dal §7:** la guida è una sola («guardano tutte»), quindi i parziali di q, r, s (guida «di oggi») non valgono più. Si giudica a 24 barche; a 6 si controlla che non peggiori.
- **Dentro anche** `sperimentale/voce-214/rientro-a.patch` (chi è oltre la linea torna indietro anche cedendo), **solo in Deriva**: ritardi 76 → 48 su 1500 e contatti 177 → 174, ma tocchi di boe 400 → 502. Nel Fiocco resta fuori (contatti 109 → 113). La patch com'è vale per tutte e due le barche: va ristretta.
- **Dove sono i tocchi oggi** (6 barche, semi 212001-040, 120 regate per barca): prima di tagliare la linea sono tutti allo spillo, 99 su 163 in Deriva e 109 su 243 nel Fiocco; poi la prima boa (34 e 64) e l'arrivo del bastone. Lo spillo è anche il punto dove `scelta-p` rendeva meno (−31% e −45%): conviene cominciare da lì.
- **Primo passo:** rifare p, q, r, s sulla 1.5.19, tutte in un giro, 24 barche Deriva e Fiocco, con `conta_211.py --casi deriva:24:tutte,fiocco:24:tutte` e `-f patch=…`; si legge con `sperimentale/voce-214/due_versioni.py gioco.txt patch.txt`. Controllato il 2 gennaio: p, q, r, s e `rientro-a` si applicano tutte alla 1.5.19, una per volta; insieme non provate.
- **Soglie:** E1-E8 del §4, con E4 del §7: nessun contatto fra rivali in più, su almeno 480 regate a 6 barche e 60 a 24. Semi già guardati: 211401-420, 211601-610, 211701-740, 212001-040, 212101-200; la conferma vuole semi nuovi.
