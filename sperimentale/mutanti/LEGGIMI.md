# Mutanti: errori finti per controllare i controlli

Ogni patch qui rompe il gioco apposta con un errore piccolo; il controllo indicato deve diventare rosso. Non si applicano mai al gioco: si lanciano su GitHub (`gh workflow run controlli.yml -f patch=sperimentale/mutanti/NOME.patch`, oppure col giro «Misura»). Idea e mutanti futuri: `docs/PROPOSTA-VOCE-115.md`.

| Patch | Errore finto | Deve diventare rosso |
| --- | --- | --- |
| `k3a-massa-170.patch` | massa della barca 170 kg invece di 160 (`js/motore.js`) | `polare`, `impronta1b` (voce 117, K3a) |
| `k3b-commento.patch` | un `//` a metà riga che si mangia il messaggio «Arrivato!» (`js/regate.js`) | `controllo_commenti` (K3b) |
| `k3c-versione.patch` | `VERSIONE` 1.3.86 senza voce nel `CHANGELOG.md` (`js/gioco.js`) | `collaudo_versione` (K3c) |
| `k3d-nome-proprieta.patch` | `R.mraks` invece di `R.marks` (`js/regate.js`) | `controllo_nomi` parte B (voce 118) |
| `k3e-nome-funzione.patch` | `clmap(` invece di `clamp(` (`js/gioco.js`) | `controllo_nomi` parte A (voce 118) |
| `i1.patch` | scafi non più spinti fuori nei contatti (`js/regate.js`) | `collaudo_invarianti` I1 (voce 116, V3); si prova con una copia del gioco: `RADICE=copia` |
| `i4.patch` | dopo una boa il lato sale di 2 (`js/regate.js`) | `collaudo_invarianti` I4 (V3) |

**Voce 115 (29 nov sera):** dodici mutanti della giuria, dei contatti e dei rivali, tutti in `js/regate.js`, da lanciare col giro dei collaudi (voce 110): `gh workflow run collaudi.yml -f patch=sperimentale/mutanti/NOME.patch -f veloce=true`. Esito e tabella di chi li vede in `docs/PROPOSTA-VOCE-115.md` «Esito».

| Patch | Errore finto |
| --- | --- |
| `m01-colpa-regola-10.patch` | regola 10 rovesciata: cede chi è mure a dritta (giuria, semaforo e rivali) |
| `m02-regola-16-spenta.patch` | regola 16 mai applicata |
| `m03-431a-spenta.patch` | 43.1(a) spenta (`V105B` false) |
| `m04-contatto-senza-fine.patch` | un contatto non finisce mai (né a 8 m né con la separazione della 106) |
| `m05-stacco-10cm.patch` | `D_STACCO` 0,1 m: un contatto nuovo a ogni spinta |
| `m06-rivali-non-cedono.patch` | i rivali credono sempre di avere la precedenza |
| `m07-poggia-dal-lato-sbagliato.patch` | chi cede scansa dalla parte sbagliata |
| `m08-zona-2-lunghezze.patch` | zona della boa di 2 lunghezze invece di 3 |
| `m09-giro-a-180.patch` | il giro di penalità del giocatore vale a 180° |
| `m10-anticipo-non-visto.patch` | allo sparo nessuno risulta oltre la linea |
| `m11-penalita-5-s.patch` | penalità di 5 s invece di 15 (Scuola) |
| `m12-semaforo-verde.patch` | semaforo verde a chi deve cedere |
| `m13-non-cede-finestra-stretta.patch` | voce 121 (S2): un rivale che deve cedere smette per sempre di cedere a quella barca, solo se al momento della decisione la distanza è 6,0-6,1 m e le prue differiscono di 12,0-12,1° (prima 6,0-6,5 m e 12-13°: col caso 24 scene su 1666; poi 12,0-12,5°: 9 su 2000, ancora troppo frequente): difetto raro, da trovare con `tests/banco_cerca.py --differenza` |

**Voce 169 D (8 dic sera):** un mutante per ciascuno dei collaudi lunghi che non ne avevano (`regola18` e `invarianti` li hanno già: m08, i1, i4). Scelti dai criteri scritti in testa ai collaudi, prima di lanciarli; uno per giro mirato (`-f patch=… -f solo=NOME`). Esito in `docs/PROPOSTA-VOCE-169.md`.

| Patch | Errore finto | Deve diventare rosso |
| --- | --- | --- |
| `d1-percorso-lungo-560.patch` | bolina lunga 560 m invece di 620 | `percorso_lungo` P1 |
| `d2-non-partite-dietro.patch` | dopo lo sparo i rivali puntano 25 m dietro la linea | `non_partite` |
| `d3-giro-rivali-a-meta.patch` | il giro di penalità dei rivali vale a 180°, senza virata né strambata | `giri_avversari` G1 |
| `d4-allenamento-vento-diverso.patch` | nell'allenamento il vento è di mezzo nodo più forte che nel torneo | `allenamento` A1 |
| `d5-torneo-dnf-sbagliato.patch` | chi non arriva prende un punto in più | `torneo` C1 |
| `d6-coach-distacco-sbagliato.patch` | il Coach dice il distacco con 3 s in più | `coach_regata` P2 |
| `d7-distacco-80.patch` | il distacco mostrato è l'80% di quello vero | `triangolo` T2b |

**Esito (8 dic sera):** presi 7 su 7 in Chromium, 6 su 7 in Firefox (d4 non visto in Firefox: lì A1 è solo riportato). Dettaglio in `docs/PROPOSTA-VOCE-169.md`, Esito.
