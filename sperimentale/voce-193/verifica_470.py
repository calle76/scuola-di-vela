"""Voce 193 (15 dic 2026): controllo dei dati del 470 trovati nella ricerca sul fiocco. Solo libreria standard, non tocca il gioco.
  V1: rifà la tabella di Masuyama 2006 (vento 5 m/s, tre equilibri: avanti, di lato, imbardata) dai suoi coefficienti, e la confronta con la sua.
  V2: somma le curve ORC 2023 di randa e fiocco (tabelle 5.1 e 5.4, con resistenza indotta) sulle aree del 470 e confronta con la galleria del vento.
Uso: python3 sperimentale/voce-193/verifica_470.py"""
import math
R = math.radians
def interp(x, X, Y):
    if x <= X[0]: return Y[0]
    for i in range(1, len(X)):
        if x <= X[i]: return Y[i-1] + (Y[i]-Y[i-1])*(x-X[i-1])/(X[i]-X[i-1])
    return Y[-1]
G  = [10,20,30,40,50,60,70,80,90,100]                                    # vento apparente, solo randa + fiocco (oltre 100 c'è lo spinnaker)
CX = [-0.04,0.19,0.405,0.625,0.85,1.055,1.24,1.32,1.32,1.27]
CY = [0,1.25,1.47,1.51,1.49,1.425,1.28,1.05,0.8,0.62]
GC = [20,30,40,50,60,70,80,90,100]; DX = [.035,.03,.015,0,-.02,-.06,-.13,-.21,-.3]   # spostamento del centro velico / radice dell'area
V  = [0,.5,1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6]; D = [0,.4,1.3,2.8,5.3,9.5,18,27.5,37,43.3,48,52.7,56.5]   # resistenza dritta, kgf
S, A, L = 12.7, .974, 4.83
def residui(x, gt, U):
    u, b, d = x; vb = u/math.cos(R(b))
    ua = math.sqrt(U*U + vb*vb + 2*U*vb*math.cos(R(gt+b))); ga = math.degrees(math.atan2(U*math.sin(R(gt+b)), U*math.cos(R(gt+b))+vb)) - b
    q, qa = .5*1025*vb*vb*A, .5*1.2*ua*ua*S
    XH = q*(-1.2e-4*d*d + 2e-5*b*b) - interp(vb, V, D)*9.80665; YH = q*(-6.66e-3*d + 3.98e-2*b + 5.4e-5*b**3); NH = q*L*(4.42e-3*d + 9.2e-4*b + 7e-6*b**3)
    XS = qa*interp(ga, G, CX); YS = -qa*interp(ga, G, CY); NS = YS*(.04 + interp(ga, GC, DX)*math.sqrt(S))
    return [XH+XS, YH+YS, NH+NS], (vb, ga, XS, YS)
def risolvi(gt, U, x=(2.5, 4, 0)):
    x = list(x)
    for _ in range(200):
        f, _e = residui(x, gt, U)
        J = []
        for j in range(3):
            y = x[:]; y[j] += 1e-4; J.append([(a-b)/1e-4 for a, b in zip(residui(y, gt, U)[0], f)])
        M = [[J[j][i] for j in range(3)] + [-f[i]] for i in range(3)]
        for i in range(3):
            p = max(range(i, 3), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
            for k in range(3):
                if k != i: c = M[k][i]/M[i][i]; M[k] = [a-c*b for a, b in zip(M[k], M[i])]
        dx = [M[i][3]/M[i][i] for i in range(3)]; x = [a + .5*b for a, b in zip(x, dx)]
        if max(map(abs, dx)) < 1e-7: break
    return x, residui(x, gt, U)
TAB = {30:(3.98,4.63,.30,20.12),40:(4.93,4.08,.19,25.49),50:(5.66,3.51,.11,30.82),60:(6.23,2.95,.04,36.16),70:(6.63,2.44,-.05,41.67),80:(6.84,1.98,-.16,47.61),
       90:(6.85,1.58,-.28,54.32),100:(6.66,1.23,-.44,62.20),110:(6.33,.91,-.64,71.60),120:(5.91,.63,-.84,82.86),130:(5.46,.37,-.97,96.83)}
print("V1  vento vero | nodi: suoi, rifatti | scarroccio | timone | vento apparente"); err = []
for gt, t in TAB.items():
    x, (f, (vb, ga, XS, YS)) = risolvi(gt, 5.0); kn = vb*1.943844; err.append(abs(kn-t[0]))
    print(f"   {gt:4}  {t[0]:.2f} {kn:.2f} | {t[1]:5.2f} {x[1]:5.2f} | {t[2]:5.2f} {x[2]:5.2f} | {t[3]:6.2f} {ga:6.2f} | residuo {max(map(abs,f)):.1e}")
print(f"   scarto massimo {max(err):.3f} nodi su {len(err)} andature")
mB=[0,7,9,12,28,60,90,120,150,180]; mL=[0,.86207,1.05172,1.16379,1.34698,1.35345,1.26724,.93103,.38793,-.11207]; mD=[.0431,.02586,.02328,.02328,.03259,.11302,.3825,.96888,1.31578,1.34483]
jB=[7,15,20,27,50,60,100,150,180]; jL=[0,1,1.375,1.45,1.45,1.25,.4,0,-.1]; jD=[.05,.032,.031,.037,.25,.35,.73,.95,.9]
SM, SJ = 9.1, 3.6
def somma(g, he=6.5, fiocco=True):
    a = SJ if fiocco else 0; cl = (SM*interp(g,mB,mL)+a*interp(g,jB,jL))/S; cd = (SM*interp(g,mB,mD)+a*interp(g,jB,jD))/S
    cd += cl*cl*((.01379*SM+.016*a)/S + S/(math.pi*he*he)); s, c = math.sin(R(g)), math.cos(R(g)); return cl*s-cd*c, cl*c+cd*s
print("\nV2  apparente | spinta: galleria, somma ORC, sola randa ORC | laterale: galleria, somma, sola randa"); ex, ey = [], []
for g in G[1:]:
    a, b = somma(g), somma(g, fiocco=False); cx, cy = interp(g,G,CX), interp(g,G,CY); ex.append(a[0]-cx); ey.append(a[1]-cy)
    print(f"   {g:4}  {cx:.2f} {a[0]:.2f} {b[0]:.2f} | {cy:.2f} {a[1]:.2f} {b[1]:.2f}")
q = lambda e: math.sqrt(sum(x*x for x in e)/len(e)); print(f"   scarto quadratico medio: spinta {q(ex):.3f}, laterale {q(ey):.3f}")
