# Versione di prova separata dal sito pubblico (1.4.39, Ale 14 dic 2026: «Mettila separata»). Con ?prova nell'indirizzo il gioco salva col prefisso «prova.».
#   P1 la pagina prova/index.html porta a index.html?prova; menu «· prova», titolo «(prova)»; senza ?prova il menu non lo dice
#   P2 alla prima apertura la prova copia i salvataggi pubblici (nome e progressi messi prima dalla pagina pubblica: almeno 2 chiavi copiate)
#   P3 separazione: il nome cambiato nella prova non cambia quello pubblico e viceversa; nessuna seconda copia dopo la prima
#   P4 0 errori della pagina, in tutte e due le pagine
# Uso: python tests/collaudo_prova.py   (BROWSER=firefox per Firefox; GIOCO_DIR=cartella per provare una copia del gioco)
import os, pathlib, sys
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(os.environ.get("GIOCO_DIR", pathlib.Path(__file__).resolve().parents[1]))
BR = os.environ.get("BROWSER", "chromium")
PUB = (ROOT / "index.html").as_uri() + "#collaudo"
PRO = (ROOT / "prova" / "index.html").as_uri() + "#collaudo"
bad = []
def chk(ok, m):
    print(("OK   " if ok else "FALLITO ") + m, flush=True)
    if not ok: bad.append(m)
with sync_playwright() as p:
    b = getattr(p, BR).launch(); ctx = b.new_context(viewport={"width": 1360, "height": 650}); err = []
    pg = ctx.new_page(); pg.on("pageerror", lambda e: err.append(str(e)))
    pg.goto(PUB); pg.wait_for_timeout(800)
    pg.evaluate("() => { localStorage.setItem('scuolaVelaSim.nome', 'Pubblico'); localStorage.setItem('scuolaVelaSim.v1', JSON.stringify({ done: { m0: 1 }, best: {}, clean: {} })); }")
    pg.reload(); pg.wait_for_timeout(800)
    h1 = pg.inner_text("h1")
    chk("prova" not in h1, "P1 pubblico senza «prova» nel menu: " + h1)
    pg2 = ctx.new_page(); pg2.on("pageerror", lambda e: err.append(str(e)))
    pg2.goto(PRO); pg2.wait_for_timeout(1500)
    chk("index.html?prova" in pg2.url, "P1 prova/ porta a ?prova: " + pg2.url)
    h1 = pg2.inner_text("h1")
    chk(h1.endswith("· prova"), "P1 menu della prova: " + h1)
    chk(pg2.title() == "Scuola di vela (prova)", "P1 titolo della scheda: " + pg2.title())
    ks = pg2.evaluate("() => Object.keys(localStorage).filter(k => k.startsWith('prova.scuolaVela') && k !== 'prova.scuolaVelaProva')")
    chk(len(ks) >= 2 and "prova.scuolaVelaSim.v1" in ks, "P2 salvataggi pubblici copiati nella prova: " + str(sorted(ks)))
    chk(pg2.evaluate("() => nomeGet()") == "Pubblico", "P2 la prova parte col nome pubblico")
    pg2.evaluate("() => nomeSet('Prova')")
    pg.reload(); pg.wait_for_timeout(800)
    chk(pg.evaluate("() => nomeGet()") == "Pubblico", "P3 il nome pubblico non cambia dalla prova")
    pg.evaluate("() => nomeSet('Pubblico2')")
    pg2.reload(); pg2.wait_for_timeout(800)
    chk(pg2.evaluate("() => nomeGet()") == "Prova", "P3 il nome della prova non cambia dal pubblico, niente seconda copia")
    chk(pg.evaluate("() => localStorage.getItem('scuolaVelaSim.nome')") == "Pubblico2", "P3 chiavi pubbliche senza prefisso")
    chk(not err, "P4 errori della pagina: " + str(err))
    b.close()
print("ESITO: " + ("OK" if not bad else "FALLITO (" + str(len(bad)) + ")"))
sys.exit(1 if bad else 0)
