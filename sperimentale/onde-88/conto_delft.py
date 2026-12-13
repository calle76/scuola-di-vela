from keuning_raw import *
rho, g = 1000.0, 9.81
L, B, T, V = 3.381, 1.105, 0.0856, 0.123
LV, LB, BT = L / V**(1/3), L / B, B / T
print(f"ILCA: L/V^1/3 {LV:.2f}  L/B {LB:.2f}  B/T {BT:.1f}  kyy/L {math.sqrt(95.025/123)/L:.2f}")
for Cp in (0.52, 0.56, 0.60):
    for fn in (0.35, 0.40):
        for hd in (140, 120):
            r = rao('kyy=0.25L', fn, hd, LV, LB, BT, Cp)
            print(f"Cp {Cp} Fn {fn} a {hd}: " + " ".join(f"{w:.1f}:{f:.3f}" for w, f in r if abs(w*10 % 5) < 1e-6))
def mare(kn, F=5000.0):
    U = kn * 0.5144; UA = 0.71 * U**1.23
    Hs = 0.0016 * UA**2 / g * (g*F/UA**2)**0.5; Tp = 0.286 * UA / g * (g*F/UA**2)**(1/3)
    return Hs, Tp
print()
for kn, vb in ((10, 4.2), (12, 4.4), (15, 4.6)):
    Hs, Tp = mare(kn); v = vb * 0.5144; fn = v / math.sqrt(g*L)
    fnk = min((0.35, 0.40, 0.45), key=lambda x: abs(x - fn))
    res = []
    for Cp in (0.52, 0.56, 0.60):
      for hd in (140, 120):
        pts = rao('kyy=0.25L', fnk, hd, LV, LB, BT, Cp)
        tot = 0; n = 4000; w1, w2 = 0.3*2*math.pi/Tp, 6*2*math.pi/Tp; dw = (w2-w1)/n
        for i in range(n):
            w = w1 + (i+.5)*dw; lam = 2*math.pi*g/w**2
            tot += 2 * max(0, interp(pts, lam/L)) * rho*g*L * jonswap(w, Hs, Tp) * dw
        res.append((Cp, hd, tot))
    nostro = 1.5 * 1025*g * Hs**2/8 * B**2/L * 0.55
    print(f"{kn} nodi: Hs {Hs:.3f} m Tp {Tp:.2f} s lambda_p/L {1.56*Tp**2/L:.2f}  barca {vb} kn Fn {fn:.2f} (usato {fnk})  Delft: " + ", ".join(f"Cp{c}/a{h} {t:.1f} N" for c, h, t in res) + f"  | modello 88: {nostro:.1f} N")
print()
for kn, vb in ((6, 3.3), (7, 3.6), (8, 3.9), (9, 4.1), (18, 4.7)):
    Hs, Tp = mare(kn); v = vb*0.5144; fn = v/math.sqrt(g*L); fnk = min((0.25, 0.3, 0.35, 0.40, 0.45), key=lambda x: abs(x-fn))
    pts = rao('kyy=0.25L', fnk, 140, LV, LB, BT, 0.56); tot = 0; n = 4000; w1, w2 = 0.3*2*math.pi/Tp, 6*2*math.pi/Tp; dw = (w2-w1)/n
    for i in range(n):
        w = w1+(i+.5)*dw; lam = 2*math.pi*g/w**2; tot += 2*max(0, interp(pts, lam/L))*rho*g*L*jonswap(w, Hs, Tp)*dw
    print(f"{kn} nodi: Hs {Hs:.3f} Tp {Tp:.2f} lp/L {1.56*Tp**2/L:.2f} Fn {fn:.2f}->{fnk}: Delft {tot:.1f} N, modello 88 {1.5*1025*g*Hs**2/8*B**2/L*0.55:.1f} N")
