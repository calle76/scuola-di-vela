"""Secondo modello fermo della terza barca (voce 129). Vedi SECONDO-MODELLO.md. Uso: python3 modello_velocita_2.py"""
import math
from multiprocessing import Pool
from modello_velocita import KN, RHO_A, RHO_W, G, interp, RANDA, FIOCCO, GENN, RV, RN, M0, L0, MIS
BRACCIO49, H49 = 3.66, 7.8
def barca(nome, randa, fiocco, genn, h, larga, lung, scafo, attrezzi, trap, seduti, span, bagnata):
    leva = trap*(larga/2+.95) + seduti*(larga/2+.35)
    return dict(nome=nome, randa=randa, fiocco=fiocco, genn=genn, h=h, larga=larga, lung=lung, m=scafo+attrezzi+trap+seduti,
                regge=G*leva/(BRACCIO49*h/H49), span=span, bagnata=bagnata)
B = {'49er': barca('49er',15.0,6.2,38.0,7.8,2.90,4.80,125,15,150,0,1.2,.75),
     '49erFX': barca('49erFX',13.8,5.8,25.1,7.5,2.90,4.80,125,15,130,0,1.2,.75),
     '29er': barca('29er',8.64,3.76,16.83,6.25,1.77,4.40,90,10,65,65,1.0,.60),
     'RS800': barca('RS800',11.8,4.2,20.9,7.0,2.90,4.70,110,15,140,0,1.1,.65)}
def scafo(b, v):
    f = math.sqrt(b['lung']/L0); u = v/f
    r = interp(u,RV,RN) if u <= RV[-1] else RN[-1]+(RN[-1]-RN[-2])/(RV[-1]-RV[-2])*(u-RV[-1])
    return r*b['m']/M0
def saldo(b, v, tws, t, genn, k):
    ax = tws*math.cos(t)+v; ay = tws*math.sin(t); va2 = ax*ax+ay*ay
    a = math.atan2(ay,ax); g = math.degrees(a); q = .5*RHO_A*va2; ca, sa = math.cos(a), math.sin(a)
    he2 = math.pi*(1.1*b['h'])**2; best = -1e9
    A2, c2 = (b['genn'],GENN) if genn else (b['fiocco'],FIOCCO)
    l2, d2 = interp(g,c2[0],c2[1]), interp(g,c2[0],c2[2])
    for s in ((0,) if genn else (0,4,8,12,16,20)):
        x = max(0,g-s); l1, d1 = interp(x,RANDA[0],RANDA[1]), interp(x,RANDA[0],RANDA[2])
        L = b['randa']*l1+A2*l2; D0 = b['randa']*d1+A2*d2
        DI = b['randa']*RANDA[3]*l1*l1+A2*c2[3]*l2*l2+L*L/he2
        for i in range(20,101,4):
            f = i/100; l = f*L; d = D0+f*f*DI; S = q*(l*ca+d*sa)
            if S > b['regge']: break
            best = max(best, q*(l*sa-d*ca) - S*S/(.5*RHO_W*max(v,.5)**2*math.pi*b['span']**2))
    fronte = .816*.35*b['larga'] + .54 + .02*b['h']; lato_ = .816*.35*b['lung'] + .7 + .02*b['h']
    aria = q*(fronte*abs(ca)+lato_*abs(sa))
    return best - aria*ca - .5*RHO_W*v*v*b['bagnata']*.008 - k*scafo(b,v)
def velocita(b, tws, twa, genn, k):
    t = math.radians(twa); v = .6
    if saldo(b,v,tws,t,genn,k) < 0: return 0
    while v < 16 and saldo(b,v+.1,tws,t,genn,k) >= 0: v += .1
    return v+.05
def lato(a):
    nome, w, poppa, k = a; r = []
    for twa in (range(110,166,3) if poppa else range(34,65,3)):
        v = velocita(B[nome],w*KN,twa,poppa,k)/KN
        r.append((v*abs(math.cos(math.radians(twa))),v,twa))
    return max(r)
TAR = [('49er',w,p,.95,u) for b,w,p,v,u in MIS[:4]] + [('49er',w,p,.95,u) for w,p,u in ((6.5,0,4),(10,0,5),(13.5,0,60/9.5),(6.5,1,6),(10,1,60/7),(13.5,1,60/5.5))]
if __name__ == '__main__':
    with Pool(3) as P:
        K = [x/20 for x in range(8,31)]
        R = P.map(lato, [(n,w,p,k) for k in K for n,w,p,_,_ in TAR], 4); n = len(TAR)
        E = [sum((R[i*n+j][0]*TAR[j][3]/TAR[j][4]-1)**2 for j in range(n)) for i in range(len(K))]
        i = E.index(min(E)); k = K[i]
        print(f'moltiplicatore {k:.2f}  D4 {"PASSA" if .7<k<1.3 else "NON PASSA"}')
        for j,(nome,w,p,r,u) in enumerate(TAR):
            print(f"taratura 49er vento {w:5} {'poppa ' if p else 'bolina'} utile {R[i*n+j][0]*r:5.2f} vera {u:5.2f} {100*(R[i*n+j][0]*r/u-1):+4.0f}%")
        fx = P.map(lato, [('49erFX',w,p,k) for b,w,p,v,u in MIS[4:]])
        for nome,idx in (('utile',0),('barca',1)):
            e = [100*(x[idx]*.95/m[4 if idx==0 else 3]-1) for x,m in zip(fx,MIS[4:])]; ae = [abs(x) for x in e]
            print('D3 49erFX', nome, ' '.join(f'{x:+.0f}%' for x in e), f'medio {sum(ae)/6:.1f} massimo {max(ae):.1f}', 'PASSA' if sum(ae)/6<=10 and max(ae)<=20 else 'NON PASSA')
        t = {}; ang = []
        for nome in ('49er','29er','RS800'):
            s,g = P.map(lato, [(nome,7,0,k),(nome,7,1,k)]); t[nome] = 1/s[0]+1/g[0]; ang.append(g[2])
        for nome,v in (('29er',1.217),('RS800',1.113)):
            x = t[nome]/t['49er']; print(f'D2 {nome}/49er tempo {x:.3f} vero {v} {100*(x/v-1):+.1f}%', 'PASSA' if abs(x/v-1)<=.08 else 'NON PASSA')
        print('D5 angoli', ang, 'PASSA' if all(125<=a<=150 for a in ang) else 'NON PASSA')
        for w,p in ((7,0),(9,0),(11,1)):
            u,v,a = lato(('29er',w,p,k)); print(f"D1 29er vento {w} {'poppa' if p else 'bolina'}: barca {v:.2f} nodi, angolo {a}, utile {u:.2f}")
