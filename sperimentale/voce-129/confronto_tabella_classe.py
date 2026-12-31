"""Controprova (voce 129): modello col moltiplicatore 0,70 contro la tabella della classe 49er (F287). Senza ritocchi."""
import sys, modello_velocita as m
w,su,giu = map(float, sys.argv[1:4])
r=[]
for p,u in ((0,60/su),(1,60/giu)):
    (um,vm,twa),_ = m.lato(m.B49,w,p,.70,'retta'); um*=m.RESA
    r.append(f"{'poppa ' if p else 'bolina'} utile {um:5.2f} (classe {u:5.2f}, {100*(um/u-1):+4.0f}%) barca {vm*m.RESA:5.2f} angolo {twa}")
print(f'vento {w:4}  '+'   '.join(r))
