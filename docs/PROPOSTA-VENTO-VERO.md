# Proposta: salti di vento più lenti nelle regate lunghe (voce 171, 11 dic 2026, fermata 1)

Il gioco non è cambiato.

## I due servizi
- **AROME (Météo-France):** licenza aperta (Licence Ouverte 2.0), griglia 1,3 km, **un valore l'ora** nei dati letti: non vede quello che succede in 10 minuti.
- **PredictWind:** nessun accesso pubblico ai dati; condizioni d'uso non lette (la pagina non si apre da qui).
- **Al loro posto:** C. René, «All wind data from the field measurements at Canet-en-Roussillon», Zenodo 15422609, **CC BY 4.0**: 12 serie da 10 minuti, un valore al secondo (27 feb e 7 mar 2024).

## Il confronto (`sperimentale/vento-171/confronta.py`, 60 regate, un punto fisso a metà bolina; minimo / mediana / massimo)

| | Canet, vento dal mare (6 serie) | gioco 10 nodi | gioco 16 nodi |
|---|---|---|---|
| forza, scarto su 30 s | 7,5 / 8,9 / 11,0% | 9,6% | 8,6% (somiglia) |
| raffica di 10 s sulla media | 1,24 / 1,32 / 1,51 | 1,26 | 1,25 (somiglia) |
| calo di 10 s sulla media | 0,69 / 0,72 / 0,78 | 0,84 | 0,83 (cali meno profondi) |
| direzione, da minimo a massimo | 5,5 / 12,9 / 18,0° | 30,1° | 30,1° (**oltre il doppio**) |
| cambio tipico in 60 s | 1,6 / 3,1 / 4,6° | 16,3° | 16,6° (**cinque volte**) |

Limiti: un posto solo, due giornate, quota dell'anemometro non scritta; 10 minuti sono pochi per vedere le oscillazioni lente; il vento medio di Canet (13-19 nodi) non è quello della prova a 10. Da solo non basta per tarare l'**ampiezza**: le altre fonti danno 10-20° fra un estremo e l'altro, a volte 40°.

## Cosa cambierei
Il **ritmo**. I salti furono accorciati a 2-2,5 minuti per una bolina di 300 m (circa 3,3 minuti), dichiarandolo. Le fonti dicono 3,5-8 minuti. Oggi la bolina lunga è 620 m (circa 5,4 minuti): il motivo non c'è più. Per le sole regate lunghe, mezza oscillazione da 60-75 s a **105-145 s** (periodo 3,5-4,8 minuti): è dentro le fonti e vicino a 0,6-0,9 volte la bolina, dove virare sui salti rende (`archivio/PROPOSTA-SALTI-VENTO.md`). Ampiezza e Scuola invariate.

## Criteri (attese nostre, scritte prima di misurare)
- **W1** cambio tipico in 60 s: da 16° a non oltre 11°.
- **W2** chi vira sugli scarsi guadagna su chi fa due bordi, in media almeno quanto oggi (450 regate).
- **W3** contatti e non arrivati nelle regate intere: non oltre +5%.
- **W4** durata mediana delle regate entro ±5%.

**Rischio:** meno salti per regata, quindi conta di più la fortuna del momento; W2 decide.

**Serve da Ale:** il via.

## Esito della misura (via di Ale alla misura, 11 dic; il gioco non cambia)

Patch `sperimentale/vento-171/lenti.patch`, una sola variante. W1: 16° → 9-10° (40 regate; passa). W2: vantaggio mediano di chi vira sugli scarsi 38,1 → 44,9 s su 300 regate (semi 8001-8300, giro 48802096166), vinte 76 → 74% (passa). W3: contatti 352 → 344, non arrivati 528 → 452 su 450 regate (83001-83450, giro 48802115806; passa). W4: arrivo mediano 604 → 609 s (passa). **Da guardare prima di farla entrare:** contatti alla boa 6 → 16, colpe del pilota 109 → 119.

**Seconda misura** (900 regate, 84001-84900, sulla 1.4.25, giro 48821747755): contatti 654 → 651, alla boa 10 → 18, colpe del pilota 230 → 215, non arrivati 1000 → 869, arrivo mediano 601 → 608 s. **Entrata nella 1.4.26** (via di Ale, 11 dic).
