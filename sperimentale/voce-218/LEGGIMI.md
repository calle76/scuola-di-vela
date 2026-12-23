# Voce 218: modelli semplificati dei quattro agenti (22 dicembre 2026)

Cinematica soltanto, **non il motore del gioco**: indicano, non misurano. Conclusioni in `docs/PROPOSTA-VOCE-218.md` §9.

- `critico_mini.js`: le vere `cede214` e `cedeAvv1b` del gioco su una mini-flotta (scrive un file `critico_gen_…js` accanto a sé).
- `robot_sim2.js`: poppa, 23 barche, guida reattiva contro piani prenotati.
- `gioco_toy2.js`: «regista» unico contro guida singola.
- `vela_d.js`: incroci già in rotta d'urto, con e senza cambio di mure.

## Giri in corso il 23 dicembre 2026 e come si leggono
Scaricare i pezzi (`gh run download ID -p 'misura-gioco-*' -D CARTELLA`), unirli in un file solo, poi:
- Già letto (§9.31): **51330648432**, conferma della Deriva (§9.30, semi 220201-220300, tre varianti): `leggi_conferma.py FILE --var srqvckadle` (le righe (a) e (b) lì valgono per il Fiocco: per la Deriva contano i numeri sopra) e `leggi_218.py --rif srqvck FILE`.
- Già letti: **51309751239**, conferma del Fiocco (§9.29, `leggi_conferma.py`); `vic` = [campioni, rivali entro 30 m dal pilota, entro 10 m, entro 30 m con una mossa negli ultimi 5 s].
- Già letto (§9.27): **51277307164**, rimedio `l`, bocciato. L'ultimo campo di «x» dice da quanti secondi ciascuna barca aveva una mossa (999 = mai).
- Già letto (§9.30): **51313857919**, partenze della Deriva.
- Già letto (§9.28): **51277321007**, Deriva (§9.25): `leggi_218.py --rif srqvck FILE` e `--rif srqvckadl FILE`.
- Già letti, esito in §9.26: **51267934649** (Fiocco 24, 20, 18, 16) e **51269019831** (6 barche, Fiocco e Deriva): `leggi_barche.py FILE1.txt FILE2.txt` (§9.22-§9.23). Il primo ha tutti i pezzi accesi con «sempre avanti» di prima del rimedio.

Lettere delle varianti: s r q strambata, v c k prima del via (`srqvck` = 1.4.67), a «sempre avanti», l niente mosse vicino al giocatore, m copia muta, d «sempre avanti» alla Deriva, t strambata alla Deriva, e pezzi prima del via alla Deriva, n qualunque numero di barche.
Patch: `v1.4.69.patch` (sulla 1.4.68: Deriva accesa, freno 30/25 ms), `v1.4.68.patch` (sulla 1.4.67: «sempre avanti» acceso sul Fiocco, spento sulla Deriva), `v1.4.67.patch` (pubblicata), `g.patch` (prototipo di oggi, sulla 1.4.67). Le altre sono superate.
