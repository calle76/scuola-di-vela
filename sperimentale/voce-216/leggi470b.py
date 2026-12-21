import sys, os, urllib.parse as U
from playwright.sync_api import sync_playwright
siti = [("2024worlds","2024470WorldChampionship"),("2025worlds","2025470ClassWorldChampionship"),("2025juniorworlds","2025470JuniorWorldChampionship")]
pu=U.urlparse(os.environ["HTTPS_PROXY"])
with sync_playwright() as p:
    b = p.chromium.launch(proxy={"server":f"http://{pu.hostname}:{pu.port}","username":U.unquote(pu.username or ""),"password":U.unquote(pu.password or "")})
    for d,t in siti:
        pg=b.new_page()
        pg.goto(f"https://{d}.470.org/en/default/races/race-resultsall", wait_until="networkidle", timeout=60000)
        pg.wait_for_timeout(2000)
        open(f"results_{d}.txt","w").write(pg.inner_text("body"))
        pg.goto(f"https://{d}.470.org/en/default/toa/race-protestsummary?text={t}-en", wait_until="networkidle", timeout=60000)
        pg.wait_for_timeout(1500)
        links=pg.eval_on_selector_all("a", "as=>as.filter(a=>/info/i.test(a.innerText)).map(a=>a.href)")
        out=[]
        for l in links:
            q=b.new_page(); 
            try:
                q.goto(l, wait_until="networkidle", timeout=60000); q.wait_for_timeout(1000)
                out.append("#### "+l+"\n"+q.inner_text("body"))
            except Exception as e: out.append("#### "+l+" ERR "+str(e)[:100])
            q.close()
        open(f"info_{d}.txt","w").write("\n".join(out))
        print(d, len(links))
        pg.close()
    b.close()
