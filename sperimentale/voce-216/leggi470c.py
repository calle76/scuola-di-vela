import os, json, urllib.parse as U
from playwright.sync_api import sync_playwright
pu=U.urlparse(os.environ["HTTPS_PROXY"])
res={}
with sync_playwright() as p:
    b = p.chromium.launch(proxy={"server":f"http://{pu.hostname}:{pu.port}","username":U.unquote(pu.username or ""),"password":U.unquote(pu.password or "")})
    for d in ["2024worlds","2025worlds","2025juniorworlds"]:
        pg=b.new_page()
        pg.goto(f"https://{d}.470.org/en/default/races/race-resultsall", wait_until="networkidle", timeout=60000)
        pg.wait_for_timeout(2000)
        res[d]=pg.eval_on_selector_all("table", "ts=>ts.map(t=>[...t.rows].map(r=>[...r.cells].map(c=>c.innerText.trim())))")
    b.close()
json.dump(res,open("tabelle.json","w"))
