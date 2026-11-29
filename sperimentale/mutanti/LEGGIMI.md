# Mutanti: errori finti per controllare i controlli

Ogni patch qui rompe il gioco apposta con un errore piccolo; il controllo indicato deve diventare rosso. Non si applicano mai al gioco: si lanciano su GitHub (`gh workflow run controlli.yml -f patch=sperimentale/mutanti/NOME.patch`, oppure col giro «Misura»). Idea e mutanti futuri: `docs/PROPOSTA-VOCE-115.md`.

| Patch | Errore finto | Deve diventare rosso |
| --- | --- | --- |
| `k3a-massa-170.patch` | massa della barca 170 kg invece di 160 (`js/motore.js`) | `polare`, `impronta1b` (voce 117, K3a) |
| `k3b-commento.patch` | un `//` a metà riga che si mangia il messaggio «Arrivato!» (`js/regate.js`) | `controllo_commenti` (K3b) |
| `k3c-versione.patch` | `VERSIONE` 1.3.86 senza voce nel `CHANGELOG.md` (`js/gioco.js`) | `collaudo_versione` (K3c) |
