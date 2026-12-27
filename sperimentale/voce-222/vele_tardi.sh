#!/bin/bash
# Voce 222 §27: copia del gioco con la forza delle vele che torna in T secondi dopo il vento in prua, solo Fiocco. Uso: bash vele_tardi.sh cartella J|V T
set -e; R=$(cd "$(dirname "$0")/../.." && pwd); mkdir -p "$1"; cp -r "$R/js" "$R/index.html" "$1/"
python3 - "$1" "$2" "$3" <<'P'
import sys
d,v,T=sys.argv[1:]
def una(f,a,b):
    p=d+"/js/"+f; s=open(p).read(); assert s.count(a)==1,(f,a); open(p,"w").write(s.replace(a,b))
# quando cambia il lato sottovento con la prua al vento riparte il conto
una("motore.js","S.hike = -S.hike; }","S.hike = -S.hike; if (BOAT.velaTorna && A < 90) S.velaT = 0; }")
una("motore.js","    S.latoV = leewardSign; }","    S.latoV = leewardSign; if (S.velaT !== undefined && (S.velaT += dt) > BOAT.velaTorna) S.velaT = undefined; }")
una("fiocco.js","      frenoVir: true,","      velaTorna: %s,\n      frenoVir: true,"%T)
una("fiocco.js","    const J = fioccoNormale(S, C, A, aws, ch, lf); if (!nc) return J;","    const J = fioccoNormale(S, C, A, aws, ch, lf); if (S.velaT !== undefined && !nc){ const g = S.velaT / BOAT.velaTorna, qv = 0.5 * BOAT.rho * FIOCCO.area * aws * aws * ch * 0.1; J.L *= g; J.D = J.D * g + qv * (1 - g); } if (!nc) return J;")
if v=="V":
    una("motore.js","let L = q * cl84, Dg = q * cd84;","let L = q * cl84, Dg = q * cd84; if (C.fiocco && S.velaT !== undefined && !S.collo){ const g = S.velaT / BOAT.velaTorna; L *= g; Dg = Dg * g + q * V84.fg * (1 - g); }")
P
