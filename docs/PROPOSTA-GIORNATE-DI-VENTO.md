# Proposta: giornate di vento diverse nelle regate lunghe (voce 171, 11 dic 2026, fermata 1)

Idea di Ale: più posti, e da lì un ventaglio che renda le regate diverse. Il gioco non è cambiato.

## Cosa è stato misurato
Tre posti, dati liberi (CC BY 4.0), medie al secondo, finestre di 10 minuti; mediane. Programmi: `sperimentale/vento-171/posti_*.py`.

| Posto | Vento medio, nodi | Forza, scarto su 30 s | Direzione, da un estremo all'altro | Cambio in 60 s | Oscillazione tipica | Mezza oscillazione |
|---|---|---|---|---|---|---|
| Sisal (Messico), dal mare: 7 serie | 23-29 | 5-7% | 6-12° | 2-3° | circa ±4-5° | 180-510 s |
| Sisal, da terra: 6 serie | 8-14 | 9-13% | 9-13° | 4-5° | circa ±4-5° | 90-120 s |
| Canet (Francia), dal mare: 6 serie | 14 | 9% | 13° | 3° | troppo corte | |
| Canet, da terra: 6 serie | 27 | 9% | 14° | 5° | troppo corte | |
| Langtjern (laghetto nel bosco, Norvegia), circa 5 nodi: 52 finestre | 6 | 23% | 69° | 18° | circa ±15° | circa 60 s |
| **Gioco fino alla 1.4.25** | 10-16 | 9-10% | 30° | 16° | ±12-15° | 60-75 s |
| **Gioco 1.4.26** | 10-16 | come prima | come prima | 9-10° | ±12-15° | 105-145 s |

Fonti: Zenodo 14768461 (Sisal, 12 m), 15422609 (Canet), 21976448 (Langtjern, 250 file su tutti). Scartati: FINO1 (25 GB l'anno, file da 1 GB), Galway (un valore ogni 5 minuti), Tvärminne e Bremerhaven (solo medie).

**Limiti.** Il metro conta solo le oscillazioni di almeno 6° da un estremo all'altro: quelle più piccole non le vede. A Sisal il vento dal mare è troppo forte per una deriva e la provenienza dal mare o da terra è dedotta dalla direzione e dalla convenzione scritta nella scheda, non letta lì. Il laghetto è un caso estremo: riva, bosco, poco vento. Nessun posto ha vento da terra fra 15 e 20 nodi su acqua riparata, dove i libri mettono i salti più grandi. Secondo le riviste di vela i salti oscillanti sono più probabili da terra e quelli che non tornano più probabili dal mare (Windcheck, letta solo nel riassunto della ricerca).

## Cosa dicono
1. I salti del gioco sono **più grandi** di quelli misurati sopra gli 8 nodi: due o tre volte. Più lenti li abbiamo già fatti.
2. Col vento dal mare la direzione è quasi ferma; da terra oscilla più in fretta; col vento leggero balla tantissimo.

## Cosa farei
Ogni regata lunga di Deriva pesca una giornata, scritta nel testo della regata e uguale per tutti:

| Giornata | Quanto spesso | Ampiezza | Mezza oscillazione | Raffiche | Da dove |
|---|---|---|---|---|---|
| Dal mare | 30% | ±4-7° | 150-250 s | più deboli (×0,7) | misure |
| Da terra | 30% | ±7-12° | 90-130 s | più forti (×1,2) | ritmo misurato; ampiezza nostra, fra misure e libri |
| Come oggi | 15% | ±12-15° | 105-145 s | come oggi | libri |
| Che gira | 25% | come oggi | come oggi | come oggi | com'è oggi (una su tre) |

Nelle regate con vento fino a 8 nodi, «dal mare» diventa **«vento leggero»**: ±10-15°, mezza oscillazione 60-100 s, cali più lunghi. Percentuali, ampiezze da terra e moltiplicatori sono **ipotesi nostre**. La Scuola resta com'è.

## Criteri (attese nostre, scritte prima di misurare)
- **G1** per ogni giornata, cambio mediano in 60 s: dal mare ≤ 5°, da terra ≤ 11°, leggero fra 10 e 18°.
- **G2** chi vira sugli scarsi guadagna su chi fa due bordi in tutte le giornate tranne «dal mare», dove basta che non perda (mediana ≥ 0 s; 300 regate per giornata).
- **G3** regate intere (900): contatti e non arrivati non oltre +5%; contatti alla boa non oltre quelli di oggi +30%.
- **G4** durata mediana entro ±5%.
- **G5** le giornate si riconoscono dai numeri: il cambio in 60 s «da terra» almeno 1,5 volte quello «dal mare».

**Rischi:** con salti piccoli la lezione sugli scarsi conta meno; i record di regate con giornate diverse si confrontano meno bene.

**Serve da Ale:** il via.

## Esito della misura (via di Ale alla misura, 11 dic; il gioco non cambia)
Patch `sperimentale/vento-171/giornate.patch`; per le giornate una alla volta `g_*.patch` («leggero» a 8 nodi).
- **G1** (40 regate per giornata, cambio mediano in 60 s): dal mare 3,7° (≤ 5), da terra 9,0° (≤ 11), leggero 14,6° (10-18): passa. Per confronto: «oggi» 13,3°, «gira» 4,1°, gioco 1.4.26 mescolato 10,2°.
- **G5** da terra / dal mare = 2,4 (≥ 1,5): passa.
- **G2** (300 regate per giornata, chi vira sugli scarsi contro chi vira a tempo): dal mare −24,6 s, vince 243 su 300; da terra −46,9 s, 278; oggi −54,8 s, 288; leggero −62,4 s, 294: passa. «Gira» +19,8 s, vince 101 su 300: non passa, ma è il salto persistente com'è già nel gioco (lì virare sugli scarsi non è la tattica giusta).
- **G3** (900 regate, 85001-85900): contatti 674 → 661, non arrivati 887 → 906 (+2,1%), alla boa 30 → 17: passa.
- **G4** arrivo mediano 610 → 614 s (+0,8%): passa.
Nota: il vento leggero non esce nel torneo (vento 10 o 12 nodi).

**Entrata nella 1.4.27** (via di Ale, 11 dic): giornata detta nel testo prima della regata; vento da terra lasciato a ±7-12°.
