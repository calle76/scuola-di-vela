import json,math,statistics as st,sys,os
T=os.environ['TMPDIR']
def unw(d):
    o=[d[0]]
    for x in d[1:]:o.append(o[-1]+(x-o[-1]+180)%360-180)
    return o
def bl(v,n):return [sum(v[i:i+n])/n for i in range(0,len(v)-n+1,n)]
def serie(S):
    S=[x for x in S if x];v=[math.hypot(*x) for x in S];d=unw([math.degrees(math.atan2(x[1],x[0])) for x in S]);return v,d
def osc(d,isteresi=3):
    """oscillazioni della direzione (medie di 30 s, tolta la tendenza): inversioni di almeno 2*isteresi gradi. (mezza ampiezza mediana, mezzo periodo mediano s, n)"""
    e=bl(d,30);n=len(e);mx=(n-1)/2;b=sum((i-mx)*x for i,x in enumerate(e))/sum((i-mx)**2 for i in range(n));m=sum(e)/n;e=[x-m-b*(i-mx) for i,x in enumerate(e)]
    piv=[(0,e[0])];up=0
    for i,x in enumerate(e):
        if up==0:
            if abs(x-piv[0][1])>=2*isteresi: up=1 if x>piv[0][1] else -1;c=(i,x)
            continue
        if (x-c[1])*up>0:c=(i,x)
        elif (c[1]-x)*up>=2*isteresi: piv.append(c);up=-up;c=(i,x)
    A=[abs(q[1]-p[1])/2 for p,q in zip(piv[1:],piv[2:])];H=[30*(q[0]-p[0]) for p,q in zip(piv[1:],piv[2:])]
    return (st.median(A),st.median(H),len(A)) if A else (0,0,0)
def mis(v,d):
    m=st.mean(v);a=bl(v,10);b=bl(v,30);e=bl(d,30);f=bl(d,10)
    return dict(kn=m*1.944,sd30=100*st.pstdev(b)/m,raf=max(a)/m,calo=min(a)/m,esc=max(e)-min(e),c60=st.median(abs(f[i+6]-f[i]) for i in range(len(f)-6)),der=abs(st.mean(d[-120:])-st.mean(d[:120])))
def fin(v,d,n=600):return [mis(v[i:i+n],d[i:i+n]) for i in range(0,len(v)-n+1,n)]
f=lambda L,k:st.median(x[k] for x in L)
def riga(nome,W,O=None):print(f"{nome:28s} n{len(W):4d} | nodi {f(W,'kn'):5.1f} | forza30s {f(W,'sd30'):4.1f}% raf {f(W,'raf'):.2f} calo {f(W,'calo'):.2f} | dir escurs {f(W,'esc'):5.1f} 60s {f(W,'c60'):4.1f} deriva {f(W,'der'):4.1f}"+(f" | osc ±{O[0]:.1f}° mezza {O[1]:.0f}s (n{O[2]})" if O else ''))
if __name__=='__main__':
    D=json.load(open(T+'/sisal.json'))
    for k,S in D.items():
        if 'u2' not in k and 'u0' not in k: continue
        v,d=serie(S);riga('Sisal '+k+f' dir{d[0]%360:.0f}',fin(v,d),osc(d))
    L=json.load(open(T+'/lago.json'));A={'1-2.5':[],'2.5-4':[],'4+':[]};OO={k:[] for k in A}
    for k,S in L.items():
        if len([x for x in S if x])<600: continue
        v,d=serie(S);m=st.mean(v)
        c='1-2.5' if 1<=m<2.5 else '2.5-4' if 2.5<=m<4 else '4+' if m>=4 else None
        if c:A[c]+=fin(v,d);OO[c].append(osc(d))
    for c in A:
        if A[c]:riga('Lago m/s '+c,A[c]);print('    osc',[round(st.median(o[j] for o in OO[c] if o[2]),1) for j in(0,1)] if any(o[2] for o in OO[c]) else None)
    C=json.load(open('/home/callle/scuola-di-vela/sperimentale/vento-171/canet.json'))
    for p in('onshore','offshore'):
        W=[]
        for k,S in C.items():
            if k.startswith(p):W+=fin([x[0] for x in S]+[S[-1][0]],unw([x[1] for x in S]+[S[-1][1]]))
        riga('Canet '+p,W)
