import zipfile,re,sys,json,math
z=zipfile.ZipFile(sys.argv[1]);ss=[re.sub('<[^>]+>','',x) for x in re.findall(r'<si>(.*?)</si>',z.read('xl/sharedStrings.xml').decode(),re.S)]
names=re.findall(r'<sheet [^>]*name="([^"]+)"',z.read('xl/workbook.xml').decode())
def cell(m): 
    a,b,c=m; return ss[int(c)] if 't="s"' in b else c
pat=re.compile(r'<c r="([A-Z]+)\d+"([^>]*)>(?:<f>.*?</f>)?<v>(.*?)</v>')
out={}
for k,n in enumerate(names,1):
    x=z.read(f'xl/worksheets/sheet{k}.xml').decode()
    it=re.finditer(r'<row .*?</row>',x,re.S)
    if k==1:
        for r in it: print([cell(m) for m in pat.findall(r.group())])
        continue
    h=None;cols={};i=0
    for r in it:
        d={m[0]:(m[1],m[2]) for m in pat.findall(r.group())}
        if h is None:
            h={c:cell((c,)+v) for c,v in d.items()};print(n,list(h.values()));cols={c:[] for c in h};continue
        i+=1
        for c in cols:
            v=d.get(c)
            cols[c].append(None if v is None else (ss[int(v[1])] if 't="s"' in v[0] else float(v[1])))
    print('   righe',i,'primo/ultimo t',cols[list(h)[0]][0],cols[list(h)[0]][-1])
    T=[c for c in h][0]; H=[c for c in h if c!=T]
    G=[(H[j],H[j+1]) for j in range(0,len(H)-1) if h[H[j]].lower().startswith('u') and h[H[j+1]].lower().startswith('v')]
    for u,v in G:
        S=[]
        for j in range(0,i-9,10):
            a=[q for q in cols[u][j:j+10] if isinstance(q,float)];b=[q for q in cols[v][j:j+10] if isinstance(q,float)]
            S.append([round(sum(a)/len(a),3),round(sum(b)/len(b),3)] if a and b else None)
        out[f'{n}|{h[u]}']=S
json.dump(out,open(sys.argv[2],'w'));print(len(out),{k:len(v) for k,v in out.items()})
