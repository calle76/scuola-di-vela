"""Quante barche si ritirano: conta DNF e RET nei risultati olimpici della vela 2008-2024 (Wikipedia in inglese), classi con deriva.
Uso: mkdir -p $TMPDIR/oly; python3 -I ritiri_olimpici.py (serve en.wikipedia.org)"""
import json,re,urllib.request,urllib.parse,os,collections,time
D=os.environ['TMPDIR']+'/oly/'
def api(**k):
    k.update(format='json',formatversion=2)
    r=urllib.request.Request('https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode(k),headers={'User-Agent':'results-counter/1.0'})
    return json.load(urllib.request.urlopen(r,timeout=25))
T=[]
for y in (2008,2012,2016,2020,2024):
    d=api(action='query',list='allpages',apprefix=f'Sailing at the {y} Summer Olympics',aplimit=100)
    T+=[p['title'] for p in d['query']['allpages'] if '–' in p['title'] and 'Qualif' not in p['title']]
print(len(T))
for i in range(0,len(T),20):
    d=api(action='query',prop='revisions',rvprop='content',rvslots='main',titles='|'.join(T[i:i+20]))
    for p in d['query']['pages']:
        if 'revisions' in p: open(D+re.sub(r'\W+','_',p['title'])+'.txt','w').write(p['title']+'\n'+p['revisions'][0]['slots']['main']['content'])
    time.sleep(.5)

import glob,re,os,collections
S=collections.Counter();per=collections.defaultdict(collections.Counter)
DER={'49er':'doppio','49er_FX':'doppio','49erFX':'doppio','470':'doppio','Men_s_470':'doppio','Women_s_470':'doppio','Finn':'singolo','Laser':'singolo','Laser_Radial':'singolo'}
CL='DNF|RET|DSQ|DNC|DNS|OCS|BFD|UFD|RDG|DPI|DNE|SCP|RAF|STP|DGM|ZFP|RDGa'
for f in sorted(glob.glob(os.environ['TMPDIR']+'/oly/*.txt')):
    s=open(f).read()
    if len(s)<2500: continue
    y,c=re.search(r'the_(\d{4})_Summer_Olympics_(.*)\.txt',f).groups()
    if c not in DER: continue
    s=re.sub(r'\{\{\s*(?:sailcode|Sailcode)\s*\|\s*([A-Za-z]+)[^{}]*\}\}',r'\1',s)
    s=re.sub(r'\{\{\s*small\s*\|([^{}]*)\}\}',r'\1',s,flags=re.I); s=re.sub(r'</?small>','',s)
    s=re.sub(r'\{\{\s*discard\s*\|\s*([^{}|]*)[^{}]*\}\}',r'\1',s,flags=re.I)
    s=re.sub(r'\{\{\s*Fleetrace\s*\|([^{}]*)\}\}',lambda m:'FR '+(re.search(r'place\s*=\s*([^|]*)',m[1]) or [0,'?'])[1].strip(),s,flags=re.I)
    s=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',s)
    s=re.sub(r'\d+(?:\.\d+)?\s*(?:<br\s*/?>)?\s*\(?('+CL+r')\)?(?=\s*\|)',r'\1',s)
    for _ in range(4): s=re.sub(r'\{\{(?!\s*Sail ?ing? ?result|\s*Sail ?result)[^{}]*\}\}','',s,flags=re.I)
    k=collections.Counter()
    for r in re.findall(r'\{\{\s*Sail(?:ing)? ?result\b(?! legend)([^{}]*)\}\}',s,flags=re.I):
        for p in r.split('|'):
            p=p.strip().replace("'''",'')
            q=re.sub(r'^(?:M\d*|MR)\s*=\s*','',p) if re.match(r'^M\w*\s*=',p) else p
            q=re.sub(r'^\w+\s*=\s*FR\s*','',q)
            if re.fullmatch(r'\(?\d+(\.\d+)?\)?|'+CL,q) : k['tot']+=1; k[q if q in CL.split('|') else 'num']+=1
    if not k:
        for q in re.findall(r'fleetrace\d+\s*=\s*FR ([\w.]+)|medalrace\s*=\s*FR ([\w.]+)',s): 
            q=q[0] or q[1]; k['tot']+=1; k[q if q in CL.split('|') else 'num']+=1
    fuori=k['DNC']+k['DNS']; part=k['tot']-fuori; rit=k['DNF']+k['RET']+k['RAF']
    print(y,c.ljust(14),'risultati',k['tot'],'partenze',part,'DNF',k['DNF'],'RET',k['RET']+k['RAF'],'DNC/DNS',fuori,f'{100*rit/max(1,part):.1f}%')
    for z in (y,c,DER[c],'TUTTE'): per[z].update(part=part,rit=rit,dnf=k['DNF'],fuori=fuori)
print()
for z,v in per.items(): print(z.ljust(14),dict(v),f"ritiri {100*v['rit']/max(1,v['part']):.2f}%  solo DNF {100*v['dnf']/max(1,v['part']):.2f}%")
