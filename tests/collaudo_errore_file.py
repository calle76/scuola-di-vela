# Collaudo del file dell'errore (1.4.8, voce 119 A, docs/PROPOSTA-VOCE-119.md). Il ciclo vero dei fotogrammi (requestAnimationFrame), nessun __sv:
# l'errore si provoca con una proprietà che lancia un errore quando il gioco la legge (una barca della regata, la barca nella lezione).
#  E1 regata: riquadro rosso col testo e il bottone; il bottone scarica il file; il file ha versione, messaggio, pila (almeno 2 righe), «dove», impostazioni,
#     vento, la barca, una riga BARCA per ogni barca della regata, il campo che lancia l'errore scritto «?», le ultime righe della registrazione.
#  E2 un solo file per lo stesso messaggio, anche dopo 60 fotogrammi di errori uguali.
#  E3 pannello a 1360x650 col riquadro rosso (regata, lezione 1, navigazione libera): nessun pixel di eccesso; accanto, lo stesso col bottone nascosto (com'era prima).
#  E4 lezione: anche fuori dalle regate il file si fa, senza righe BARCA.
#  E5 messaggi diversi: se ne tengono 3, l'ultimo per primo; il gioco li ritrova dopo aver ricaricato la pagina e li scarica da «Regate registrate».
#  E6 pagina come la carica un giocatore (senza #collaudo): E1 ed E5 lì; con #collaudo la stessa cosa (le due pagine si provano tutte e due).
#  E7 un errore nuovo, non provocato: senza errori non nasce nessun file (in 20 s di regata col ciclo vero).
# Uso: .venv-collaudi/bin/python tests/collaudo_errore_file.py   (BROWSER=firefox per l'altro browser)
import asyncio, json, os, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]
import re as _re
VER = _re.search(r'VERSIONE = "([^"]+)"', (ROOT / "js" / "gioco.js").read_text()).group(1)   # 7 dic 2026: la versione si legge dal gioco (prima era scritta «1.4.8» e falliva dalla 1.4.9)
BASE = (ROOT / "index.html").as_uri()
PH = "() => { const p = document.querySelector('.panel'); return p.scrollHeight - p.clientHeight; }"
ROMPI = """([dove, msg]) => { const o = dove === "barca1" ? R.boats[1] : S, k = dove === "barca1" ? "leg" : "u", v = o[k];
  Object.defineProperty(o, k, { get(){ throw new Error(msg); }, set(x){}, configurable: true }); return typeof v; }"""
ok_tutti = []
def ok(nome, cond, det=""):
    ok_tutti.append(bool(cond)); print(("OK   " if cond else "FAIL ") + nome + (" — " + det if det else ""))

async def scarica(pg, sel):
    async with pg.expect_download() as d: await pg.click(sel)
    dl = await d.value; return open(await dl.path(), encoding="utf-8").read(), dl.suggested_filename

async def prova(br, hash_):
    tag = "collaudo" if hash_ else "giocatore"
    pg = await br.new_page(viewport={"width": 1360, "height": 650}, accept_downloads=True)
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto(BASE + hash_); await pg.evaluate("() => localStorage.removeItem('scuolaVelaSim.errori')"); await pg.reload(); await pg.wait_for_timeout(500)
    # E7: 20 s di regata col ciclo vero, nessun errore, nessun file
    await pg.evaluate("() => openItem(['r', 0])"); await pg.wait_for_timeout(500); await pg.keyboard.press("Enter"); await pg.wait_for_timeout(20000)  # Invio: nella pagina del giocatore la regata aspetta sul riquadro iniziale
    n7 = await pg.evaluate("() => JSON.parse(localStorage.getItem('scuolaVelaSim.errori') || '[]').length")
    ok(f"E7 [{tag}] senza errori nessun file", n7 == 0 and await pg.evaluate("() => $('errBox').hidden"), f"file {n7}")
    # E1, E2
    tipo = await pg.evaluate(ROMPI, ["barca1", "errore di prova 119 regata"]); await pg.wait_for_timeout(1500)
    vis = await pg.evaluate("() => ({ box: !$('errBox').hidden, txt: $('errTxt').textContent, bott: $('errGet').getBoundingClientRect().height > 0, nb: R.boats.length, rec: ses.on })")
    ok(f"E1 [{tag}] riquadro col testo e il bottone", vis["box"] and vis["txt"].startswith("Errore interno: Error: errore di prova 119 regata") and vis["bott"], vis["txt"][:80])
    testo, nome = await scarica(pg, "#errGet"); r = testo.split("\n")
    pila = [x for x in r if x.startswith("#   ")]; B = [x for x in r if x.startswith("BARCA ")]
    ok(f"E1 [{tag}] file: nome, versione, messaggio", nome.startswith("errore-") and nome.endswith(".txt") and f"# gioco {VER}" in testo and "X Error: errore di prova 119 regata" in r, nome)
    ok(f"E1 [{tag}] file: pila completa", len(pila) >= 2, f"{len(pila)} righe")
    ok(f"E1 [{tag}] file: dove, impostazioni, vento, barca", any(x.startswith("# dove: regata") and " t=" in x for x in r) and any(x.startswith("# impostazioni: frecce=") for x in r) and any(x.startswith("VENTO {") for x in r) and any(x.startswith("GIOCATORE {") for x in r))
    b1 = json.loads(B[1].split(" ", 3)[3]) if len(B) > 1 else {}
    ok(f"E1 [{tag}] file: una riga per barca, il campo rotto «?», la posizione", len(B) == vis["nb"] and vis["nb"] >= 2 and b1.get("leg") == "?" and isinstance(b1.get("S", {}).get("x"), (int, float)) and tipo == "number", f"{len(B)} righe B su {vis['nb']} barche, leg={b1.get('leg')}")
    ok(f"E1 [{tag}] file: ultime righe della registrazione", "# ultime righe della registrazione in corso:" in r and sum(x.startswith("S ") for x in r) >= 10, f"righe S {sum(x.startswith('S ') for x in r)}, registrazione {vis['rec']}")
    n2 = await pg.evaluate("() => JSON.parse(localStorage.getItem('scuolaVelaSim.errori') || '[]').length")
    ok(f"E2 [{tag}] un solo file per lo stesso messaggio (dopo circa 90 fotogrammi)", n2 == 1, f"file {n2}")
    # E3 pannello in regata
    e3 = [("regata", await pg.evaluate(PH))]
    await pg.evaluate("() => { $('errGet').style.display = 'none'; }"); prima = [("regata", await pg.evaluate(PH))]; await pg.evaluate("() => { $('errGet').style.display = ''; }")
    # E4 lezione 1: errore sulla barca
    await pg.evaluate("() => { R.boats[1] && delete R.boats[1].leg; R.boats[1].leg = 1; showMenu(); openItem(['l', 0]); }"); await pg.wait_for_timeout(1000)
    await pg.evaluate("() => { $('instr') && $('instr').hidden !== undefined; }")
    await pg.keyboard.press("Enter"); await pg.wait_for_timeout(500)
    tipo4 = await pg.evaluate(ROMPI, ["barca", "errore di prova 119 lezione"]); await pg.wait_for_timeout(1500)
    vis4 = await pg.evaluate("() => ({ box: !$('errBox').hidden, txt: $('errTxt').textContent })")
    t4, _ = await scarica(pg, "#errGet"); r4 = t4.split("\n")
    ok(f"E4 [{tag}] lezione: file con la barca «?» e nessuna riga BARCA", vis4["box"] and "X Error: errore di prova 119 lezione" in r4 and any(x.startswith("# dove: lezione 1") for x in r4) and not any(x.startswith("BARCA ") for x in r4) and json.loads(next(x for x in r4 if x.startswith("GIOCATORE "))[10:]).get("u") == "?", vis4["txt"][:60])
    e3.append(("lezione 1", await pg.evaluate(PH))); await pg.evaluate("() => { $('errGet').style.display = 'none'; }"); prima.append(("lezione 1", await pg.evaluate(PH))); await pg.evaluate("() => { $('errGet').style.display = ''; }")
    # navigazione libera (E3) e terzo e quarto messaggio (E5)
    await pg.evaluate("() => { delete S.u; S.u = 0; showMenu(); openItem('free'); }"); await pg.wait_for_timeout(800)
    await pg.evaluate(ROMPI, ["barca", "errore di prova 119 terzo"]); await pg.wait_for_timeout(800)
    e3.append(("navigazione libera", await pg.evaluate(PH))); await pg.evaluate("() => { $('errGet').style.display = 'none'; }"); prima.append(("navigazione libera", await pg.evaluate(PH))); await pg.evaluate("() => { $('errGet').style.display = ''; }")
    await pg.evaluate("() => { delete S.u; S.u = 0; }"); await pg.evaluate(ROMPI, ["barca", "errore di prova 119 quarto"]); await pg.wait_for_timeout(800)
    ok(f"E3 [{tag}] pannello a 1360x650 col riquadro rosso e il bottone: nessun pixel di eccesso", all(v <= 0 for _, v in e3), "; ".join(f"{k} {v}" for k, v in e3) + " | col bottone nascosto: " + "; ".join(f"{k} {v}" for k, v in prima))
    l5 = await pg.evaluate("() => JSON.parse(localStorage.getItem('scuolaVelaSim.errori') || '[]').map(f => f.testo.split('\\n').find(x => x.startsWith('X ')))")
    ok(f"E5 [{tag}] quattro messaggi: tenuti 3, l'ultimo per primo", l5 == ["X Error: errore di prova 119 quarto", "X Error: errore di prova 119 terzo", "X Error: errore di prova 119 lezione"], str(l5))
    await pg.evaluate("() => { delete S.u; S.u = 0; }"); await pg.reload(); await pg.wait_for_timeout(800)
    await pg.click("#regOpen"); dis = await pg.evaluate("() => $('errLast').disabled")
    t5, _ = await scarica(pg, "#errLast")
    ok(f"E5 [{tag}] dopo aver ricaricato: «Scarica l'ultimo errore» dà l'ultimo", not dis and "X Error: errore di prova 119 quarto" in t5.split("\n"))
    await pg.evaluate("() => localStorage.removeItem('scuolaVelaSim.errori')")
    ok(f"E6 [{tag}] nessun errore di pagina", not errs, "; ".join(errs[:3]))
    await pg.close()

async def main():
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for h in ("", "#collaudo"): await prova(br, h)
        await br.close()
    n = len(ok_tutti); print(f"ESITO: {'OK' if all(ok_tutti) and n >= 20 else 'FALLITO'} ({sum(ok_tutti)} su {n})"); sys.exit(0 if all(ok_tutti) and n >= 20 else 1)
asyncio.run(main())
