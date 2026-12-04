# Voce 139: banco della giuria coi casi ufficiali — uscite delle misure

4 dicembre 2026. Proposta, criteri ed esito: `docs/PROPOSTA-VOCE-139.md`. Strumento: `tests/banco_casi.py` (scene in `tests/banco_casi_scene.py`, lettore `tests/banco_casi_leggi.py`, non-regressione `tests/collaudo_casi.py` con `tests/casi_rif.json`).

| File | Cosa |
| --- | --- |
| `giro1.txt` | primo giro (27 scene), con lo specchio anche nelle scene a mure diverse: è il giro che ha mostrato che lo specchio lì non vale |
| `giro3.txt` | giro finale, 31 scene × 16 prove, Chromium (da qui `tests/casi_rif.json`) |
| `giro3-firefox.txt` | lo stesso in Firefox: esiti e colpe identici |
| `c158.txt` | la scena dell'oss. 158 (regata di Ale), aggiunta dopo il giro finale e **rifatta il 4 dic per la 138** con prue e velocità del file ogni 0,25 s (Rossa 0,3 m più vicina, dichiarato); il riferimento è `giro3` più questa |
| `mut-m01.txt`, `mut-m02.txt`, `mut-m03.txt` | mutanti della voce 115 su una copia del gioco (`RADICE=`), solo sulle scene che li riguardano |

Per rileggere: `python3 tests/banco_casi_leggi.py sperimentale/voce-139/giro3.txt`. Per guardare una scena da vicino: `python tests/banco_casi.py --scene c13 --varianti 1 --senza-specchio --dettaglio --righe`.
