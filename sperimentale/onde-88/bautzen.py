# Onde misurate nel bacino di Bautzen (Germania, 5,33 km2), aprile-dicembre 2018: Guseva et al. 2021 (F198), dati CC-BY su Zenodo 10.5281/zenodo.5159088
# (file in fonti-pdf/onde-88/bautzen/, fuori da git). Il vento a 10 m non e' nei dati: lo ricavo dal flusso P10 = rho_a Cd U10^3 con tre Cd (IPOTESI, l'articolo
# lo misura ma non ne da' il valore). Tutte le direzioni del vento insieme (l'articolo usa solo 195-355 gradi): fetch diversi mescolati, quindi fasce larghe.
import scipy.io as sio, numpy as np, sys
d = sys.argv[1] if len(sys.argv) > 1 else 'fonti-pdf/onde-88/bautzen'
f = sio.loadmat(d + '/Bautzen_Reservoir_energy_flux.mat', squeeze_me=True, struct_as_record=False)['energy_flux']
o = sio.loadmat(d + '/Bautzen_Reservoir_other.mat', squeeze_me=True, struct_as_record=False)['other']
P, H = f.P10.astype(float), o.sign_wh_platf.astype(float)
for cd in (1.0e-3, 1.3e-3, 1.8e-3):
    kn = (P / (1.2 * cd)) ** (1 / 3) / 0.5144; print(f"Cd {cd}: Hs alla piattaforma, mediana (25-75%)")
    for a, b in ((2, 4), (4, 6), (6, 8), (8, 10), (10, 12), (12, 15), (15, 20)):
        s = (kn >= a) & (kn < b) & np.isfinite(H)
        if s.sum() > 5: q = np.percentile(H[s], [25, 50, 75]); print(f"  {a}-{b} nodi: n {s.sum():4d}  Hs {q[1]*100:5.1f} cm ({q[0]*100:.1f}-{q[2]*100:.1f})")
