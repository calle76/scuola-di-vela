# Voce 222 §27: legge le curve di velocita di F4 fig. 5-6. Prima: pdftoppm -f 6 -l 6 -r 459 fonti-pdf/sname-jst-2020-05.pdf p (nella cartella da cui si lancia)
import re,sys
f=open('p-06.ppm','rb').read()
i=0;tok=[]
while len(tok)<4:
    while f[i:i+1].isspace(): i+=1
    j=i
    while not f[j:j+1].isspace(): j+=1
    tok.append(f[i:j]); i=j
i+=1; W,H=int(tok[1]),int(tok[2]); 
px=lambda x,y: f[i+3*(y*W+x):i+3*(y*W+x)+3]
S=459/170
# riquadri a 170 dpi: velocita' fig5 x 183.5..691.5, fig6 746..1253.5; y 568 (10) .. 864.5 (0)
# assi precisi: cerco righe scure lunghe
def scuro(p): return max(p)<110
def righe_v(x0,x1,y0,y1): return [x for x in range(x0,x1) if sum(scuro(px(x,y)) for y in range(y0,y1,3))>.8*len(range(y0,y1,3))]
def righe_o(y0,y1,x0,x1): return [y for y in range(y0,y1) if sum(scuro(px(x,y)) for x in range(x0,x1,3))>.8*len(range(x0,x1,3))]
q=lambda v:int(v*S)
def media(l): return sum(l)/len(l)
box={}
for n,a,b in(('5',183.5,691.5),('6',746,1253.5)):
    L=media(righe_v(q(a-5),q(a+5),q(580),q(850)));R=media(righe_v(q(b-5),q(b+5),q(580),q(850)))
    T=media(righe_o(q(563),q(574),q(a+10),q(b-10)));B=media(righe_o(q(858),q(870),q(a+10),q(b-10)))
    box[n]=(L,R,T,B); print(n,box[n])
def col(p):
    r,g,b=p
    if r>150 and g<110 and b<110: return 'rosso'
    if b>140 and r<110 and g<110: return 'blu'
    if g>150 and r<120 and b<120: return 'verde'
out={}
for n,(L,R,T,B) in box.items():
    for x in range(int(L)+6,int(R)-5):
        t=(x-L)/(R-L)*25; d={}
        for y in range(int(T)+6,int(B)-6):
            v=(B-y)/(B-T)*10
            if t>12 and v<3.2: continue
            c=col(px(x,y))
            if c: d.setdefault(c,[]).append(v)
        for c,vs in d.items(): out.setdefault((n,c),[]).append((t,media(vs)))
import json
res={}
for k,P in sorted(out.items()):
    # griglia 0,1 s, media su 0,2
    G=[]
    for j in range(2,249):
        t=j/10; vs=[v for a,v in P if abs(a-t)<=.1]
        G.append((t,media(vs) if vs else None))
    # riempi i buchi
    ok=[g for g in G if g[1] is not None]
    def val(t):
        for a,b in zip(ok,ok[1:]):
            if a[0]<=t<=b[0]: return a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0])
        return ok[0][1] if t<ok[0][0] else ok[-1][1]
    V=[(j/10,val(j/10)) for j in range(2,249)]
    res['fig%s %s'%k]=V
    pre=media([v for t,v in V if t<=5]); fin=media([v for t,v in V if t>=20])
    m=min((v,t) for t,v in V if 6<t<13)
    def torna(s): return next((t for t,v in V if t>m[1] and v>=s),None)
    def torna1(s): # media su 1 s
        for t,v in V:
            if t>m[1]+.5 and media([w for a,w in V if abs(a-t)<=.5])>=s: return t
    f2=lambda x:'-' if x is None else '%.1f'%(x-m[1])
    print('fig%s %-6s'%k,'buchi %.0f%%'%(100*(1-len(ok)/len(G))),'prima %.2f minimo %.2f a %.1f s (%.0f%%) fine %.2f'%(pre,m[0],m[1],100*m[0]/pre,fin),'| dal minimo a 80%% prima: %s, 90%% %s, 90%% (media 1 s) %s, 90%% della fine %s'%(f2(torna(.8*pre)),f2(torna(.9*pre)),f2(torna1(.9*pre)),f2(torna1(.9*fin))),'| dall inizio 5 s a 90%% %s'%( '-' if torna1(.9*pre) is None else '%.1f'%(torna1(.9*pre)-5)))
json.dump(res,open('f4_velocita.json','w'))
for k,V in res.items(): print(k,' '.join('%.1f'%v for t,v in V if abs(t-round(t))<.01))
