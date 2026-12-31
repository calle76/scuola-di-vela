"""Primo modello fermo della terza barca (voce 129). Vedi PRIMO-MODELLO.md. Uso: python3 modello_velocita.py"""
import math
KN = 0.514444; RHO_A = 1.225; RHO_W = 1025.0; G = 9.81
def interp(x, X, Y):
    if x <= X[0]: return Y[0]
    for i in range(1, len(X)):
        if x <= X[i]: return Y[i-1] + (Y[i]-Y[i-1])*(x-X[i-1])/(X[i]-X[i-1])
    return Y[-1]
# ORC VPP 2026: tab. 5.2 (serie bassa), 5.5 (serie bassa), 5.9: angolo, CL, CD, quadratico
RANDA = ([0,7,9,12,28,60,90,120,150,180],
  [0,.86207,1.05172,1.16379,1.34698,1.35345,1.26724,.93103,.38793,-.11207],
  [.0431,.02586,.02328,.02328,.03259,.11302,.3825,.96888,1.31578,1.34483], .01379)
FIOCCO = ([7,15,20,27,50,60,100,150,180], [0,1,1.375,1.45,1.45,1.25,.4,0,-.1],
  [.05,.032,.031,.037,.25,.35,.73,.95,.9], .016)
GENN = ([28,41,50,60,67,75,100,115,130,150,170,180],
  [.01738,.69825,.92,1.08,1.125,1.13,1.035,.885,.592,.24,.039,0],
  [.15405,.235,.285,.335,.365,.4,.515,.565,.54,.42,.228,.195], .02648)
# F179, specchio a filo (m/s, N), barca di 167,5 kg e 4,55 m
RV = [0,1.0,1.5,2,2.5,3,3.5,4,4.5,5,5.68]; RN = [0,6,14,26,48,81,112,138,166,194,241]
M0, L0 = 167.5, 4.55
B49 = dict(nome='49er', randa=15.0, fiocco=6.2, genn=38.0, h=7.8, eq=150, braccio=3.66)
BFX = dict(nome='49erFX', randa=13.8, fiocco=5.8, genn=25.1, h=7.5, eq=130, braccio=3.66*7.5/7.8)
SCAFO, ALTRO, LUNG, LEVA = 125.0, 15.0, 4.80, 2.8
def scafo(v, m, oltre):
    f = math.sqrt(LUNG/L0); u = v/f
    if u <= RV[-1]: r = interp(u, RV, RN)
    elif oltre == 'retta': r = RN[-1] + (RN[-1]-RN[-2])/(RV[-1]-RV[-2])*(u-RV[-1])
    else: r = RN[-1]*(u/RV[-1])**2
    return r*m/M0
def saldo(b, v, tws, twa, genn, k, oltre):
    """spinta meno freno (N) col migliore scarico delle vele che la barca regge"""
    t = math.radians(twa); ax = tws*math.cos(t)+v; ay = tws*math.sin(t)
    va = math.hypot(ax, ay); a = math.atan2(ay, ax); g = math.degrees(a)
    q = .5*RHO_A*va*va; vele = [(b['randa'],RANDA),(b['fiocco'],FIOCCO)]
    if genn: vele = [(b['randa'],RANDA),(b['genn'],GENN)]  # il fiocco si lascia lasco (F4, F277)
    L = sum(A*interp(g,c[0],c[1]) for A,c in vele); D0 = sum(A*interp(g,c[0],c[2]) for A,c in vele)
    Q = sum(A*c[3]*interp(g,c[0],c[1])**2 for A,c in vele)
    he = 1.1*b['h']; DI = Q + L*L/(math.pi*he*he)
    regge = b['eq']*G*LEVA/b['braccio']; m = SCAFO+ALTRO+b['eq']
    aria = q*(1.1*abs(math.cos(a))+0.3)          # scafo, albero, due persone (ipotesi)
    app = .5*RHO_W*v*v*(0.75*0.008)              # deriva e timone, superficie bagnata (ipotesi)
    best = -1e9
    for i in range(20, 101, 2):
        f = i/100; l = f*L; d = D0+f*f*DI
        S = q*(l*math.cos(a)+d*math.sin(a)); F = q*(l*math.sin(a)-d*math.cos(a))
        if S > regge: continue
        ind = S*S/(.5*RHO_W*max(v,.5)**2*math.pi*1.2**2)
        best = max(best, F-ind)
    return best - aria*math.cos(a) - app - k*scafo(v, m, oltre)
def velocita(b, tws, twa, genn, k, oltre):
    ult = 0; v = 0.6
    while v < 16:                                 # il pareggio più veloce raggiungibile partendo piano
        if saldo(b,v,tws,twa,genn,k,oltre) < 0: break
        ult = v; v += .05
    return ult
def lato(b, tws_kn, poppa, k, oltre):
    r = []
    for twa in (range(100,181,2) if poppa else range(34,66,2)):
        v = velocita(b, tws_kn*KN, twa, poppa, k, oltre)/KN
        r.append((v*abs(math.cos(math.radians(twa))), v, twa))
    return max(r), r[-1]
MIS = [(B49,6.75,0,6.2,3.7),(B49,9.8,0,7.9,4.9),(B49,6.75,1,8.4,5.3),(B49,9.8,1,11.5,8.25),
       (BFX,6.2,0,5.4,3.3),(BFX,10,0,7.0,4.3),(BFX,12.4,0,8.4,5.1),
       (BFX,6.2,1,7.7,5.2),(BFX,10,1,9.85,6.8),(BFX,12.4,1,12.35,9.3)]
RESA = .95
def errore(k, oltre):
    return sum((RESA*lato(b,w,p,k,oltre)[0][0]/u-1)**2 for b,w,p,_,u in MIS[:4])
if __name__ == '__main__':
    for oltre in ('retta', 'quadrato'):
        k = min((errore(x/20, oltre), x/20) for x in range(8, 41))[1]
        print(f'\n== oltre 11 nodi: {oltre}; moltiplicatore regolato sul 49er k={k:.2f}  C5 {"si" if .7<=k<=1.3 else "NO"}')
        eu, ev, c3, c4 = [], [], [], []
        for b,w,p,v,u in MIS:
            (um,vm,twa), fondo = lato(b,w,p,k,oltre); um*=RESA; vm*=RESA
            print(f"{b['nome']:7} vento {w:5} {'poppa ' if p else 'bolina'} angolo {twa:3}  utile {um:5.2f} (vera {u:5.2f}, {100*(um/u-1):+4.0f}%)  barca {vm:5.2f} (vera {v:5.2f}, {100*(vm/v-1):+4.0f}%)" + (f"  poppa piena {fondo[0]*RESA:.2f}" if p else ''))
            if b is BFX: eu.append(abs(um/u-1)); ev.append(abs(vm/v-1))
            if p: c3.append(125<=twa<=150); c4.append(fondo[0]*RESA<um)
        for n,e in (('C1',eu),('C2',ev)):
            print(n, 'PASSA' if sum(e)/6<=.10 and max(e)<=.20 else 'NON PASSA', f'medio {100*sum(e)/6:.1f}% massimo {100*max(e):.1f}% su {len(e)}')
        print('C3', sum(c3), 'su', len(c3), ' C4', sum(c4), 'su', len(c4))
