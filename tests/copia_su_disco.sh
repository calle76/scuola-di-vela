#!/usr/bin/env bash
# Copia di sicurezza delle registrazioni (e dei file delle stagioni) su un disco esterno (voce 14 di docs/DA-FARE.md, 17 novembre 2026).
# Dal 1° dicembre 2026 copia anche fonti-pdf/ (fuori da git, solo sul PC), senza le cartelle .claude/, con lo stesso controllo sha256.
# Uso:   bash tests/copia_su_disco.sh                      (disco di Ale: /media/callle/258D-17B9)
#        bash tests/copia_su_disco.sh /percorso/del/disco  (un altro disco, o una cartella per provare)
# Fa una cartella NUOVA con data e ora, non sovrascrive mai niente, poi controlla ogni file con sha256 e dice se sono tutti identici.
set -u
RADICE="$(cd "$(dirname "$0")/.." && pwd)"
DISCO="${1:-/media/callle/258D-17B9}"
if [ ! -d "$DISCO" ]; then echo "Il disco non c'è: $DISCO. Collega l'hard disk esterno e rilancia."; exit 1; fi
if [ ! -w "$DISCO" ]; then echo "Non posso scrivere su $DISCO."; exit 1; fi
if [ ! -d "$RADICE/registrazioni" ]; then echo "Non trovo la cartella registrazioni in $RADICE."; exit 1; fi
DEST="$DISCO/scuola-di-vela-copia-$(date +%Y-%m-%d_%H%M)"
if [ -e "$DEST" ]; then echo "$DEST esiste già: aspetta un minuto e rilancia (non sovrascrivo)."; exit 1; fi
mkdir "$DEST" || exit 1
cp -r --no-preserve=mode,ownership,timestamps "$RADICE/registrazioni" "$DEST/registrazioni" || { echo "COPIA FALLITA"; exit 1; }
mkdir "$DEST/stagioni"
n=0
for f in "$RADICE"/stagione-*.json; do [ -e "$f" ] && cp --no-preserve=mode,ownership,timestamps "$f" "$DEST/stagioni/" && n=$((n+1)); done
# fonti-pdf/ (1° dicembre 2026): PDF delle fonti, fuori da git
np=0
if [ -d "$RADICE/fonti-pdf" ]; then
  ( cd "$RADICE" && find fonti-pdf -type f -not -path "*/.claude/*" ) | while IFS= read -r f; do mkdir -p "$DEST/$(dirname "$f")" && cp --no-preserve=mode,ownership,timestamps "$RADICE/$f" "$DEST/$f" || echo "COPIA FALLITA: $f"; done
  ( cd "$RADICE" && find fonti-pdf -type f -not -path "*/.claude/*" -exec sha256sum -- {} + ) | sort -k2 > "${TMPDIR:-/tmp}/copia_pdf_orig.sha"
  ( cd "$DEST" && find fonti-pdf -type f -exec sha256sum -- {} + ) | sort -k2 > "${TMPDIR:-/tmp}/copia_pdf_dest.sha"
  if ! cmp -s "${TMPDIR:-/tmp}/copia_pdf_orig.sha" "${TMPDIR:-/tmp}/copia_pdf_dest.sha"; then echo "ATTENZIONE: qualche PDF delle fonti non coincide. NON scollegare il disco e dimmelo."; exit 1; fi
  np=$(wc -l < "${TMPDIR:-/tmp}/copia_pdf_dest.sha")
fi
# controllo: lo stesso elenco di somme sha256 prima e dopo
( cd "$RADICE/registrazioni" && sha256sum -- * ) | sort -k2 > "${TMPDIR:-/tmp}/copia_orig.sha"
( cd "$DEST/registrazioni" && sha256sum -- * ) | sort -k2 > "${TMPDIR:-/tmp}/copia_dest.sha"
sync
if cmp -s "${TMPDIR:-/tmp}/copia_orig.sha" "${TMPDIR:-/tmp}/copia_dest.sha"; then
  echo "FATTO: $(wc -l < "${TMPDIR:-/tmp}/copia_dest.sha") registrazioni identiche, $n file di stagione, $np file di fonti-pdf identici, in:"
  echo "  $DEST"
  echo "Puoi scollegare il disco."
else
  echo "ATTENZIONE: qualche file non coincide. NON scollegare il disco e dimmelo."; diff "${TMPDIR:-/tmp}/copia_orig.sha" "${TMPDIR:-/tmp}/copia_dest.sha" | head; exit 1
fi
