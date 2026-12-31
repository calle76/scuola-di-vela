"""Diagnosi del primo modello (voce 129): una modifica per volta, moltiplicatore fermo a 0,70. Uso: python3 diagnosi_modello.py NOME"""
import sys, modello_velocita as m
n = sys.argv[1]; vento = 1.0; k = .70; vecchia = m.velocita
if n == 'vento+10%': vento = 1.10
if n == 'vento-10%': vento = .90
if n == 'scafo-30%': k = .49
if n == 'leva2.0': m.LEVA = 2.0
if n == 'fiocco-lasco-no': m.GENN = (m.GENN[0], [x*1.2 for x in m.GENN[1]], m.GENN[2], m.GENN[3])
if n == 'secondo-pareggio':     # il pareggio più veloce, anche se da fermi non ci si arriva
    def velocita(b,*a):
        v = 9.0
        while v > .6 and m.saldo(b,v,*a) < 0: v -= .1
        return v
    m.velocita = velocita
out = []
for b,w,p,v,u in m.MIS:
    (um,vm,twa),_ = m.lato(b, w*vento, p, k, 'retta')
    out.append(f'{100*(um*m.RESA/u-1):+4.0f}/{100*(vm*m.RESA/v-1):+4.0f}')
print(f'{n:17}', ' '.join(out))
