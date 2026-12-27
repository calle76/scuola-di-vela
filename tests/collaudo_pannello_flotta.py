# 1.4.79 (regata di Ale del 25 dicembre 2026, 24 barche): nel pannello il suggerimento lungo finiva sopra «Barra del timone», e il volto del Coach mancava.
#  P1 allenamento della Deriva con 24 e con 6 barche, a 1360x650 e 1920x1080: ogni messaggio (corto, quattro veri letti da js/disegno.js, due di prova da 3 e 5 righe) sta tutto nel suo riquadro
#     e riquadro e testo non coprono nessun altro pezzo del pannello. Causa: il riquadro ha un'altezza minima di due righe e, col pannello pieno, veniva schiacciato fino a quella.
#  P2 «by the lee», i due di poppa e la scuffia da strambata stanno in due righe a 1360x650 (prima fino a quattro)
#  P3 volto del Coach: primo caricamento bloccato; dopo 3 s si riprova e l'immagine c'e'. Controprova: che il primo sia fallito davvero
# Uso: python tests/collaudo_pannello_flotta.py   (BROWSER=firefox; RADICE=copia del gioco)
import asyncio, functools, http.server, os, pathlib, re, sys, threading
from playwright.async_api import async_playwright
GIOCO = pathlib.Path(os.environ.get("RADICE", pathlib.Path(__file__).resolve().parents[1]))
MSG = lambda inizio: next(m for m in re.findall(r'msg = [^;]*?"(' + inizio + r'[^"]*)"', (GIOCO / "js" / "disegno.js").read_text(encoding="utf8"))) if inizio else ""  # le frasi vere del gioco, non copiate qui
TESTI = ["Vela regolata.", MSG("Sei «by the lee»"), MSG("Vela tutta aperta"), MSG("In poppa lasca"), re.search(r'"(Hai scuffiato strambando|Hai scuffiato per una strambata con la vela aperta)([^"]*)"', (GIOCO / "js" / "disegno.js").read_text(encoding="utf8")).group(0).strip('"'),
  "riga di prova " * 10, "parola lunga di prova " * 11]
APRI = """n => { __sv.fast(0); allApri(false); document.getElementById('torDlg').close(); allSel.n = String(n); allen = allNuovo(); openItem(["r", "a"]); __sv.run(1 / 60, 5); return __sv.R.boats.length; }"""
MISURA = """T => { const h = document.getElementById('hint'); h.hidden = false; return T.map(t => { h.textContent = typeof consiglioCorto === "function" ? consiglioCorto(t) : t; /* 1.4.91: in regata il gioco scrive la frase corta */ const r = h.getBoundingClientRect(), altri = [...h.parentElement.children].filter(e => e !== h && e.getBoundingClientRect().height > 0);
  const g = document.createRange(); g.selectNodeContents(h); const q = g.getBoundingClientRect(); return { fuori: Math.round(q.bottom - r.bottom), altri: altri.length, sopra: Math.max(...altri.map(e => { const a = e.getBoundingClientRect(); return Math.round(Math.min(a.bottom, Math.max(r.bottom, q.bottom)) - Math.max(a.top, r.top)); })), righe: Math.round(q.height / parseFloat(getComputedStyle(h).lineHeight)) }; }); }"""
fail, n = [], 0
def chk(ok, t):
    global n; n += 1; print(("ok      " if ok else "FALLITO ") + t, flush=True)
    if not ok: fail.append(t)
class Muto(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
async def main():
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Muto, directory=str(GIOCO))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_port}/index.html#collaudo"
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); errs = []
        for w, h in ((1360, 650), (1920, 1080)):
            for barche in (24, 6):
                pg = await b.new_page(viewport={"width": w, "height": h}); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.goto(base); await pg.evaluate("document.fonts.ready.then(() => 1)")
                k = await pg.evaluate(APRI, barche); await pg.wait_for_timeout(200); r = await pg.evaluate(MISURA, TESTI)
                chk(k == barche, f"{w}x{h}: {k} barche"); chk(r[-1]["righe"] >= 5, f"{w}x{h}, {barche} barche: il testo di prova va davvero su {r[-1]['righe']} righe")
                for t, x in zip(TESTI, r): chk(x["fuori"] <= 0 and x["sopra"] <= 0 and x["altri"] >= 4, f"P1 {w}x{h}, {barche} barche, «{t[:34]}…»: righe {x['righe']}, testo fuori {x['fuori']} px, sopra uno degli altri {x['altri']} pezzi {x['sopra']} px")
                if w == 1360:
                    for x, y in zip(TESTI[1:5], r[1:5]): chk(y["righe"] <= 2, f"P2 {barche} barche: «{x[:24]}…» su {y['righe']} righe")
                await pg.close()
        pg = await b.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e))); blocca = [True]; volte = [0]
        async def via(route):
            volte[0] += 1; await (route.abort() if blocca[0] else route.continue_())
        await pg.route("**/img/coach-serio.jpg", via); await pg.goto(base); volte[0] = 0
        await pg.evaluate("() => { crVolto('serio'); }"); await pg.wait_for_timeout(500); v = await pg.evaluate("() => { const i = crVolto('serio'); return [i.complete, i.naturalWidth]; }")
        chk(v == [True, 0] and volte[0] >= 1, f"P3 controprova: primo caricamento fallito {v}, richieste {volte[0]}")
        blocca[0] = False; await pg.wait_for_timeout(3000); await pg.evaluate("() => { crVolto('serio'); }"); await pg.wait_for_timeout(700); w2 = await pg.evaluate("() => crVolto('serio').naturalWidth")
        chk(w2 > 0, f"P3 dopo 3 s l'immagine c'e': larga {w2}"); await b.close()
    srv.shutdown(); chk(not errs, f"errori di pagina: {errs}"); print(f"controlli {n}, falliti {len(fail)}"); sys.exit(1 if fail else 0)
asyncio.run(main())
