"""Mediana delle velocità della 29er normale dai grafici 40, 42 e 44 di F289 (punti rosa o viola). Uso: python3 -P leggi_29er.py CARTELLA_IMMAGINI"""
import sys, math, statistics as st
from PIL import Image
# file (pdfimages), centro x,y e raggio in pixel, nodi al bordo, previsto dal modello
for nome,f,cx,cy,R,kn,prev,poppa in (('bolina 8-10','im-000.png',171.5,152.5,128,15,6.71,0),('bolina 6-8','im-001.png',172.5,173.5,128,8,5.15,0),('poppa 10-12','im-005.png',170.5,168.5,128,20,10.40,1)):
    I=Image.open(sys.argv[1]+'/'+f).convert('RGB'); r=[]
    for x in range(I.width):
        for y in range(I.height):
            a,g,b=I.getpixel((x,y))
            if a-g>50 and b-g>50:
                if poppa and x>cx+30 and y>cy-30: continue   # punti fuori dal lato di poppa
                r.append(math.hypot(x-cx,y-cy)*kn/R)
    q=st.quantiles(r,n=4); print(f'{nome}: pixel {len(r)}, mediana {q[1]:.2f} nodi, metà centrale {q[0]:.1f}-{q[2]:.1f}; modello {prev} ({100*(prev/q[1]-1):+.0f}%)')
