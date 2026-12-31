# Voce 203 — L'equipaggio del Fiocco avanti e indietro (proposta, 31 dicembre 2026)

**Fermata 1: niente codice nel gioco.** Solo disegno: la barca va esattamente come prima.

## 1. Oggi

Il prodiere sta sempre nello stesso punto, a tutte le andature: va dentro e fuori (trapezio), mai avanti e indietro. Il timoniere in poppa va avanti di circa 40 cm, con qualunque vento: la regola è della Deriva (F219), non della barca a due.

Il trapezio invece è già giusto e non si tocca. Misurato a regime, vento fermo (`sperimentale/voce-203/oggi.js`): di bolina comincia a 8 nodi ed è pieno a 10; al traverso comincia a 10 ed è pieno a 12; a 135° e in poppa non c'è mai, fino a 18 nodi.

## 2. Cosa dicono le fonti

| Andatura | Massimo (oss. 176) | Fantela, guida del 470 (F206) |
|---|---|---|
| Bolina | prodiere al trapezio, un passo verso prua, vicino all'albero | con poco vento seduti più avanti possibile; poi il trapezio |
| Traverso | al trapezio | non ne parla |
| Poppa, poco vento | non distingue il vento | prodiere più avanti possibile, vicino alle sartie |
| Poppa, più vento | tutti e due più indietro, per planare | il prodiere arretra col vento; tutti e due in fondo solo con vento e onde estremi |

**Le due fonti si completano:** «più indietro in poppa» vale quando c'è vento. Con poco vento è il contrario, si sta avanti. Fantela parla di poppa **con lo spinnaker**, che qui non c'è: usarlo per la nostra barca è un'ipotesi.

## 3. Proposta

Distanze lungo la barca, rispetto a dove stanno oggi:

| Andatura | Prodiere | Timoniere |
|---|---|---|
| Bolina (fino a 60° dal vento) | 30 cm più avanti, alle sartie | come oggi |
| Traverso (90°) | come oggi | come oggi |
| Poppa (da 150°), fino a 6 nodi | 30 cm più avanti, alle sartie | come oggi (40 cm avanti) |
| Poppa, da 14 nodi in su | circa 65 cm più indietro | circa 60 cm più indietro di oggi |

In mezzo si passa gradualmente: a 10 nodi in poppa sono a metà strada. Si spostano in circa un secondo, come già fa il timoniere. Vale anche per i rivali del Fiocco e per la moviola. **La Deriva non cambia.**

**Da una fonte:** la posizione delle sartie (F40, disegno del 470). **Ipotesi nostre:** 6 e 14 nodi, 60°, 150°, i centimetri verso poppa, il secondo. Si usa il vento medio, non le raffiche, se no andrebbero avanti e indietro di continuo.

**Cosa non fa:** la barca non plana meglio se arretrano e non rallenta se stanno nel posto sbagliato. Non ho trovato una misura per una deriva come la nostra: F233 misura il peso avanti e indietro, ma su uno skiff.

## 4. Criteri (soglie nostre, scritte prima)

1. **Posizioni:** a 6, 10 e 14 nodi, a 45°, 90° e 170°, sui due bordi: prodiere e timoniere entro 5 cm dai posti della tabella. Controprova col disegno di oggi, che deve cadere.
2. **Niente salti:** virate, strambate, farfalla e tasto E, 10 per tipo con semi fissi: la testa del prodiere si sposta al massimo 15 cm fra due fotogrammi, e i due non si sovrappongono mai (almeno 45 cm fra le teste).
3. **La barca non cambia:** 6 regate intere (3 Fiocco, 3 Deriva) identiche al bit con e senza.
4. **Deriva:** posizione del velista identica al bit.
5. **Moviola:** al salto nel tempo i due sono subito al posto giusto.
6. Collaudi del velista, della pancia del fiocco e del livello Fiocco verdi, Chromium e Firefox.

## 5. Rischi

- Il prodiere alle sartie può finire coperto dal fiocco o dalla randa: da guardare nei fotogrammi.
- Il passaggio della farfalla parte dal posto del prodiere, che ora cambia: è il punto dove può nascere uno scatto.

## 6. Quanto si gioca prima di vederlo

Meno di un minuto: `?prova`, navigazione libera col Fiocco a 14 nodi, prima di bolina e poi in poppa.

## 7. Esito (31 dicembre 2026, 1.5.9; Ale: «ok si alla fine è solo disegno»)

| Criterio | Misura | Passa |
|---|---|---|
| 1. Posizioni entro 5 cm | 18 casi su 18, il peggiore 0,3 cm; coi posti di prima ne cadono 12 | sì |
| 2. Testa al più 15 cm fra due fotogrammi | virate 10,2; strambate chiamate 5,0; non chiamate 7,8; farfalla 3,3 (10 per tipo) | sì |
| 2. Teste ad almeno 45 cm | la distanza minima è 55 cm, nelle strambate chiamate | sì |
| 3-4. Barche identiche al bit, Deriva anche il velista | 3 regate di Fiocco e 3 di Deriva, fino a 900 s | sì |
| 5. Moviola | 40 salti del cursore, scarto 0 | sì |
| 6. Collaudi vicini | Fiocco, velista: verdi su Chromium e Firefox. Mappa delle manovre: 1118 caselle su 1118 uguali | sì |

- **Regate non tutte finite:** quella cronometrata si è fermata al limite di 900 secondi prima dell'arrivo del pilota. Il confronto al bit vale fino a lì.
- **Primo giro rosso:** in Firefox il collaudo nuovo apriva tre pagine insieme e una non si caricava. Difetto del collaudo, corretto.
- **Foto:** `sperimentale/voce-203/foto.png`, prima e dopo. Nessuna revisione indipendente: è solo disegno.
