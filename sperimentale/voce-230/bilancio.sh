#!/bin/bash
# Voce 230: chi toglie velocita' nella virata del Fiocco (scafo, pala, deriva), su una copia del gioco. Uso: bash bilancio.sh cartella_nuova
set -e; R=$(cd "$(dirname "$0")/../.." && pwd); mkdir -p "$1"; cp -r "$R/js" "$R/index.html" "$1/"
python3 - "$1" <<'P'
import sys
p=sys.argv[1]+"/js/motore.js"; s=open(p).read()
a="  S.u += (drive - res * heelDrag - RiC) / BOAT.mass * dt;"; assert s.count(a)==1
s=s.replace(a,"  if (globalThis.LOG){ const hf = (BOAT.hullF ? BOAT.hullF(S.u) : 0) * heelDrag; globalThis.LOG.push([S.u, S.r, drive, hf, res * heelDrag - hf, Ri, RiC, latD, awa, dt]); }\n"+a)
open(p,"w").write(s)
P
node "$(dirname "$0")/bilancio.js" "$1"
