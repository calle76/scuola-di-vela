# Confronto del freno in onda di prua: Delft (F196) per l'ILCA contro la CFD sull'ILCA 6 (F138, fig. 11b letta a occhio a 2 e 3 m/s).
# Scala di F138: Caw = Raw / (rho g za^2 B^2/L). Spettro JONSWAP con le onde SPM del banco (5 km). Le code di He oltre lambda/L 2 non ci sono: due ipotesi.
from keuning_raw import *
rho, g, L, B, T, V = 1000.0, 9.81, 3.381, 1.105, 0.0856, 0.123
k = L * L / B / B
HE = {2.0: [(0.5, 0.85), (0.75, 0.95), (1.0, 1.2), (1.25, 1.6), (1.5, 1.9), (2.0, 1.15)],
      3.0: [(0.5, 0.15), (0.75, 0.3), (1.0, 0.55), (1.25, 0.4), (1.5, -0.05), (2.0, 0.15)]}
def he(v, wl, coda):
    t = min(1, max(0, v - 2.0)); pts = [(w, a * (1 - t) + b * t) for (w, a), (_, b) in zip(HE[2.0], HE[3.0])]
    if wl <= 2.0: return max(0, interp(pts, wl))
    c2 = pts[-1][1]
    if coda == "zero a 3": return max(0, c2 * (3.0 - wl)) if wl < 3 else 0
    d = rao('kyy=0.25L', 0.35, 180, L / V**(1/3), L / B, B / T, 0.56); return c2 * max(0, interp(d, wl)) / max(1e-9, interp(d, 2.0))
def delft(v, wl, hd=180):
    fn = v / math.sqrt(g * L); f0 = min((0.35, 0.40, 0.45), key=lambda x: abs(x - fn))
    return max(0, interp(rao('kyy=0.25L', f0, hd, L / V**(1/3), L / B, B / T, 0.56), wl)) * k
def mare(kn, F=5000.0):
    U = kn * 0.5144; UA = 0.71 * U**1.23
    return 0.0016 * UA**2 / g * (g*F/UA**2)**0.5, 0.286 * UA / g * (g*F/UA**2)**(1/3)
def media(f, Hs, Tp):
    tot = 0; n = 3000; w1, w2 = 0.3*2*math.pi/Tp, 6*2*math.pi/Tp; dw = (w2-w1)/n
    for i in range(n):
        w = w1 + (i+.5)*dw; tot += 2 * f(2*math.pi*g/w**2 / L) * rho*g*B*B/L * jonswap(w, Hs, Tp) * dw
    return tot
print("onde di prua (180 gradi), forza media in N")
for kn, v in ((8, 2.0), (10, 2.15), (12, 2.25), (15, 2.35), (18, 2.4)):
    Hs, Tp = mare(kn)
    print(f"{kn} nodi (Hs {Hs:.2f} m, lambda_p/L {1.56*Tp**2/L:.2f}, barca {v} m/s): Delft {media(lambda w: delft(v, w), Hs, Tp):.1f}  F138 coda a zero {media(lambda w: he(v, w, 'zero a 3'), Hs, Tp):.1f}  F138 coda come Delft {media(lambda w: he(v, w, 'delft'), Hs, Tp):.1f}  modello 88 (senza 0,55) {1.5*1025*g*Hs**2/8*B*B/L:.1f}")
