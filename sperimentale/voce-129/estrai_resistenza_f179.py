# Voce 129: resistenza misurata dello skiff di F179 (fig. 19, pagina 26 del PDF), letta dal disegno vettoriale.
# Uso: pdftocairo -svg -f 26 -l 26 fonti-pdf/onde-88/Day_Cameron_Dai_2019_JST_skiff.pdf p26.svg; python3 estrai_resistenza_f179.py p26.svg
# Uscita in resistenza_f179.txt: velocita' in m/s : resistenza in N.
import re,sys
s=open(sys.argv[1]).read()
# assi (coordinate del disegno): x 1.0 m/s=139.5107, passo 0.5 = 37.2495; y 0 N=551.0715, 50 N=34.0467
fx=lambda x:1+(x-139.510736)/(176.760267-139.510736)*.5
fy=lambda y:(y-551.071464)/(585.118121-551.071464)*50
for nome,col in(("transom",'rgb(100%, 0%, 0%)'),("chine",'rgb(35.699463%, 60.798645%, 83.499146%)')):
    for m in re.finditer(r'<path fill="none" stroke-width="1"[^>]*stroke="([^"]+)"[^>]* d="([^"]+)"',s):
        if m[1]!=col: continue
        n=[float(v) for v in re.findall(r'-?\d+\.\d+|-?\d+',m[2])]
        P=list(zip(n[::2],n[1::2])); K=[P[0]]+P[3::3]
        if len(K)<8: continue
        K=[(fx(x),fy(y)) for x,y in K]
        print(nome,len(K)," ".join(f"{v:.2f}:{r:.1f}" for v,r in K))
        def at(v):
            for (a,b),(c,d) in zip(K,K[1:]):
                if a<=v<=c and c>a: return b+(d-b)*(v-a)/(c-a)
        print("  interpolati:"," ".join(f"{v/10:.1f}:{at(v/10):.0f}" for v in(15,20,25,30,35,40,45,50,55)))
