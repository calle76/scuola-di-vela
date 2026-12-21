import sys, json
from playwright.sync_api import sync_playwright
out = sys.argv[1]
siti = [("2024worlds","2024470WorldChampionship"),("2025worlds","2025470ClassWorldChampionship"),("2025juniorworlds","2025470JuniorWorldChampionship")]
with sync_playwright() as p:
    import os, urllib.parse as U
    pu=U.urlparse(os.environ["HTTPS_PROXY"])
    b = p.chromium.launch(proxy={"server":f"http://{pu.hostname}:{pu.port}","username":U.unquote(pu.username or ""),"password":U.unquote(pu.password or "")})
    for d,t in siti:
        for pag in ["protestsummary","rule42"]:
            pg = b.new_page()
            reqs=[]
            pg.on("response", lambda r: reqs.append((r.status, r.url, r.headers.get("content-type",""))))
            pg.goto(f"https://{d}.470.org/en/default/toa/race-{pag}?text={t}-en", wait_until="networkidle", timeout=60000)
            pg.wait_for_timeout(3000)
            txt = pg.inner_text("body")
            open(f"{out}/{pag}_{d}.txt","w").write(txt)
            open(f"{out}/{pag}_{d}.req.json","w").write(json.dumps([r for r in reqs if d in r[1] or 'api' in r[1]],indent=0))
            print(d,pag,len(txt))
            pg.close()
    b.close()
