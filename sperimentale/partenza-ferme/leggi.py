# Riassunto dei criteri F1-F6 di PIANO.md. Uso: python leggi.py file.txt [...]  (uscite di tests/banco_f6l.py --lungo)
import json,sys
for f in sys.argv[1:]:
    X=[json.loads(l) for l in open(f) if l[:1]=='{']
    for n in (3,5,0):
        Y=[x for x in X if n in (0,x['nriv'])]; B=sum(x['nriv'] for x in Y); kn=[v for x in Y for v in x['knSparo']]
        print(f"{f[-18:]} {n or 'tutti'}: regate {len(Y)}, errori {sum(bool(x['errori']) for x in Y)}; F1 ferme {100*sum(v<1 for v in kn)/len(kn):.1f}%; F2 contatti pre {sum(len(x['cPre']) for x in Y)}; F3 0-15 s {sum(len(x['cDopo']) for x in Y)}; F4 partite {100*sum(x['partite'] for x in Y)/B:.1f}%; F5 anticipate {100*sum(x['ocs'] for x in Y)/B:.1f}%; F6 zig-zag {sum(x['zz'] for x in Y)} (rotta {sum(len(x['zzR']) for x in Y)})")
