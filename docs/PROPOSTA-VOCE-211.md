# Voce 211: i rivali passano sopra le boe (proposta, 2 gennaio 2027)

**Fermata 1: il gioco non è toccato, aspetta il via di Ale.**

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
