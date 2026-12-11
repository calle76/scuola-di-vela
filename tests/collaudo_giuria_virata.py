# Giuria, voce 173 (1.4.21, docs/PROPOSTA-GIURIA-INIZIO-VIRATA.md): il tempo di reazione nella «prova dello spazio» si conta dalla virata vera.
# Tre contatti veri delle registrazioni (tests/giuria_virata_scene.json: posizioni dei 14 s prima, senza nomi), rigiudicati con la funzione CASO di rigiudica_registrazioni.py:
#   V1 10 dic 18:47: la Blu orza addosso ad Ale da 272° a 216°: colpa Blu, regola 16 (con la 1.4.20: Ale, 11)
#   V2 29 nov 17:49: la Verde orza addosso alla Rossa: colpa Verde, 16
#   V3 9 dic 14:32: uno scarto di 5-7° all'ultimo non è una virata: colpa Rossa, 10 (come prima)
#   V5 appena caricata la pagina la regola è accesa
#   V4 con V173 spento V1 torna com'era (Ale, 11): la scena mette davvero alla prova la modifica
import asyncio, json, os, pathlib, sys
from playwright.async_api import async_playwright
QUI = pathlib.Path(__file__).resolve().parent
CASO = (QUI / "rigiudica_registrazioni.py").read_text(encoding="utf-8").split('CASO = """')[1].split('"""')[0]
SCENE = json.loads((QUI / "giuria_virata_scene.json").read_text())
async def main():
    ko = []; n = 0; errs = []
    async with async_playwright() as p:
        b = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); pg = await b.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto((QUI.parent / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
        async def prova(nome, s, conf, att):
            nonlocal n; n += 1; r = await pg.evaluate(CASO, [s["S"], s["tw"], conf, 0]); v = [s["ab"[r["g"]]], r["r"]]
            ok = v == att; print(("OK   " if ok else "FALLITO ") + f"{nome} {s['nome']}: {v}, atteso {att}"); ok or ko.append(nome)
        n += 1; acc = await pg.evaluate("V173 === true"); print("OK   V5" if acc else "FALLITO V5 regola spenta al caricamento"); acc or ko.append("V5")
        for k, s in enumerate(SCENE): await prova(f"V{k + 1}", s, 3, s["atteso"])
        await prova("V4 (spento)", SCENE[0], 2, ["Tu", 11]); await b.close()
    print("errori:", errs); ok = not ko and n == 5 and not errs; print("ESITO:", "OK" if ok else "FALLITO"); sys.exit(0 if ok else 1)
asyncio.run(main())
