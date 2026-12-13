# Revisione indipendente della voce 88, 13 dicembre 2026 (varianti D, D2, D3)

Fatta da un revisore separato (subagente, contesto nuovo), senza toccare il repo. Tre prove col freno, picco 43 °C. Riassunto fedele del suo rapporto.

## Grave
- **G1 Aggancio a una componente.** Con 5 componenti, in poppa la velocità media lungo le onde è la celerità di una componente (7 nodi 180°: 3,42 = onda da 2,0 m; 9 nodi 180°: 3,79; 12 nodi 180°: 5,48; 15 nodi 150° e 180°: 6,02 = onda da 6,1 m, piatta 6,16, quindi −2,4%). Con 25 componenti: 15 nodi 180° 6,31-6,32 (+2,4%, punta +29%); banco con 25 componenti, D2 sì, D3 no, semi 1-10: O2 8 su 9 (resta 10 nodi 135° −0,6%), O4 passa (+33,6% e +29,8%), O1 manca per poco (7 nodi 180° +1,2%), O5, O6 e O7 rossi.
- **G2 Il freno di bolina dipende dalla scomposizione.** Delft a 140°, Fn 0,4: 15 nodi 18,4 N con 5 componenti, 10,0 N con 25, 19,6 N con lo spettro intero; 10 nodi 6,0 / 5,9 / 8,8 N. Il pettine 0,7-1,5 Tp taglia la coda corta (17% dell'energia).
- **G3 Tabella di Delft per 123 kg** (F138), il motore pesa 160 (L/∇^⅓ 6,28 invece di 6,80): freno probabilmente sottostimato.

## Da sistemare
- Codice di D e D2 giusto (angolo, indice della tabella, scala, a², segno, sc88). **D3 sbagliata come criterio**: per uno scafo affusolato (parabolico) la risposta è 3(sin z − z cos z)/z³, a z = π vale 0,30, non 0.
- Delft: l'ILCA sta dentro gli intervalli dei parametri della serie (a memoria del revisore, Keuning-Sonnenberg 1998, da verificare); i limiti veri sono teoria lineare con onde alte quanto l'immersione, scafi senza appendici, conferma in vasca solo con onde di prua, equipaggio pesante, kyy stimato.
- Bautzen: il dato regge in qualità (da 6 a 30 volte meno di SPM a 6-8 nodi), ma mescola le direzioni; la rampa D2 non segue i dati (Bautzen/SPM circa 0,05 a 7 nodi, 0,2 a 9, 0,5 a 11 con Cd 1,3·10⁻³; rampa 0,33 / 0,67 / 1).
- **D3 aggiustata per passare** (arrivata dopo il rosso di O1 a 7 nodi): da ritirare. D2 ha una base ma è una taratura nuova; peggiora O6 a 10 nodi (3,9% → 2,8%). La conferma sui semi 11-20 qui non protegge.
- **O7 non può passare con nessun freno**: piatta 3,696 < 3,7. Con O6 ≥ 8% la VMG massima è 3,40. Proposta: O6 e O7 restano rossi; criteri nuovi dichiarati «dopo i risultati».

## Dettagli
`process.env.ONDE_CORTE` senza controllo `typeof process`; `fr` non più usato; le celle riempite di Delft si usano nel gioco (non solo «in poppa»); documentazione contraddittoria sui blocchi tolti; rampa Fn/0,20 a zero da fermi; niente massa aggiunta; O2 10 nodi 135° −0,6% in ogni variante (ipotesi: resistenza più che quadratica); O5: il pilota parte da 170-175°, può poggiare solo di 5-10°.

## Passo dopo suggerito
Mare con 25-40 componenti JONSWAP e frequenze a caso; D2 da sola; tabella Delft per 160 kg; poi un altro lago per la rampa e un pilota O5 che parta da 150-160°.
