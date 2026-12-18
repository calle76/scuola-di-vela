import asyncio,os,pathlib,json
from playwright.async_api import async_playwright
src=open('tests/collaudo_velista.py').read(); ns={}
exec(src[src.index('SEME = '):src.index('async def main')],ns)
B=pathlib.Path('index.html').resolve().as_uri(); U="(a)=>{("+ns['APRI']+")([a[0],0]); return ("+ns['IMPRONTA']+")([a[1]]);}"
async def main():
  async with async_playwright() as p:
    b=await getattr(p,os.environ.get('BROWSER','chromium')).launch()
    async def corri(s,a,unico):
      pg=await b.new_page(viewport={"width":480,"height":320}); await pg.add_init_script(ns['SEME']); await pg.goto(B+"#collaudo"); await pg.wait_for_function("window.__sv")
      if unico: z=await pg.evaluate(U,[s,a])
      else: await pg.evaluate(ns['APRI'],[s,0]); z=await pg.evaluate(ns['IMPRONTA'],[a])
      await pg.close(); return z
    for nome,un,x,y in (("separati, acceso/acceso",0,True,True),("unico, acceso/spento",1,True,False),("unico, acceso/acceso",1,True,True)):
      n=20 if un and not y else 10; ug=0; imp=set(); vis=0
      for s in range(1,n+1):
        q=await corri(s,x,un); w=await corri(s,y,un); ug+=q[0]==w[0]; imp.add(q[0]); vis+=q[3]
      print(nome,ug,"su",n,"uguali; regate diverse fra semi",len(imp),"velisti",vis,flush=True)
    await b.close()
asyncio.run(main())
