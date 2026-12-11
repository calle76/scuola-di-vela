# legge in memoria (niente file estratti) le serie del lago: media al secondo di Ux, Uy
import tarfile,lzma,urllib.request,json,sys,time
out={};t0=time.time()
r=urllib.request.urlopen('https://zenodo.org/api/records/21976448/files/ec-langtjern.tar.xz/content',timeout=60)
try:
    with tarfile.open(fileobj=lzma.open(r),mode='r|') as t:
        for m in t:
            if time.time()-t0>500 or len(out)>=250: break
            if not m.isfile(): continue
            L=t.extractfile(m).read().decode('latin1').split('\n')
            k=next((i for i,l in enumerate(L[:6]) if 'Ux' in l),None)
            if not out: print(L[:5])
            if k is None: continue
            h=[x.strip('" \r') for x in L[k].split(',')];a=h.index('Ux');b=h.index('Uy');S=[];acc=[]
            for l in L[k+1:]:
                f=l.split(',')
                if len(f)<=b: continue
                try: acc.append((float(f[a]),float(f[b])))
                except ValueError: continue
                if len(acc)==20:
                    g=[q for q in acc if q[0]==q[0] and q[1]==q[1]];S.append([round(sum(q[0] for q in g)/len(g),3),round(sum(q[1] for q in g)/len(g),3)] if g else None);acc=[]
            out[m.name.split('/')[-1]]=S
except Exception as e: print('fine:',repr(e)[:200])
json.dump(out,open(sys.argv[1],'w'));print(len(out),sum(len(v) for v in out.values()))
