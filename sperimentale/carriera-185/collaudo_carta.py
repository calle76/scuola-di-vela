# Collaudo P5 del prototipo di carta (PROPOSTA-CARTA.md): 20 mondi, 10 anni a scelte casuali, metà col mouse e metà coi tasti.
# Uso: python sperimentale/carriera-185/collaudo_carta.py   (BROWSER=firefox per Firefox)
import asyncio, os, pathlib, random, sys
from playwright.async_api import async_playwright

BR = os.environ.get("BROWSER", "chromium")
PAGINA = pathlib.Path(__file__).resolve().parent / "carta.html"
TALENTI = ["bravo", "medio", "scarso"]

async def main():
    async with async_playwright() as p:
        b = await getattr(p, BR).launch()
        pg = await b.new_page(viewport={"width": 1360, "height": 650})
        errori = []
        pg.on("pageerror", lambda e: errori.append(str(e)))
        pg.on("console", lambda m: errori.append(m.text) if m.type == "error" else None)
        await pg.goto(PAGINA.as_uri())
        finite, fermate_tot, fuori, centro_scorre, max_fermate = 0, 0, [], 0, 0
        anni_visti = 0
        sost_viste = 0
        ass_viste = 0
        finali_viste = 0
        for i in range(20):
            rng = random.Random(1000 + i)
            tastiera = i % 2 == 1
            seme = 1 + i * 37
            await pg.select_option("#talento", TALENTI[i % 3])
            await pg.fill("#seme", str(seme))
            if tastiera:
                await pg.focus("#seme"); await pg.keyboard.press("Enter")
            else:
                await pg.click("#via")
            fermate = 0
            while True:
                fermate += 1
                if fermate > 200:
                    errori.append(f"mondo {seme}: bloccato dopo 200 fermate"); break
                m = await pg.evaluate("""() => ({
                    titolo: document.querySelector('#centro h2').textContent,
                    scelte: document.querySelectorAll('#centro .scelta').length,
                    avanti: !!document.getElementById('avanti'),
                    sh: document.documentElement.scrollHeight, sw: document.documentElement.scrollWidth,
                    cs: document.getElementById('centro').scrollHeight, cc: document.getElementById('centro').clientHeight })""")
                if m["sh"] > 650 or m["sw"] > 1360:
                    fuori.append((seme, m["titolo"], m["sw"], m["sh"]))
                if m["cs"] > m["cc"] + 1:
                    centro_scorre += 1
                if m["titolo"].startswith("La tua carriera"):
                    finite += 1; break
                if m["titolo"].startswith("Fine dell"):
                    anni_visti += 1
                if "compagno non c" in m["titolo"]:
                    ass_viste += 1  # 14 dic: fermata del compagno assente
                if "ti chiamano" in m["titolo"]:
                    sost_viste += 1  # 14 dic: fermata della sostituzione a metà stagione
                if "sei in finale" in m["titolo"]:
                    finali_viste += 1
                if m["scelte"]:
                    k = rng.randrange(m["scelte"])
                    if tastiera: await pg.keyboard.press(str(k + 1))
                    else: await pg.locator("#centro .scelta").nth(k).click()
                elif m["avanti"]:
                    if tastiera: await pg.keyboard.press("Enter")
                    else: await pg.click("#avanti")
                else:
                    errori.append(f"mondo {seme}: schermata senza pulsanti «{m['titolo']}»"); break
            fermate_tot += fermate; max_fermate = max(max_fermate, fermate)
            if i % 4 == 0:  # l'interruttore dei numeri
                await pg.keyboard.press("n")
                vis = await pg.evaluate("getComputedStyle(document.getElementById('numeri')).display")
                if vis == "none": errori.append(f"mondo {seme}: il tasto N non mostra i numeri")
                await pg.keyboard.press("n")
            await pg.click("#nuovo")
        await b.close()
    print(f"{BR}: carriere finite {finite}/20, anni visti {anni_visti} (attesi 200), fermate per carriera in media {fermate_tot / 20:.1f} (massimo {max_fermate}); sostituzioni viste {sost_viste}, compagno assente {ass_viste}")
    print(f"schermate «sei in finale»: {finali_viste} (devono essere più di 0)")
    print(f"pagina fuori da 1360x650: {len(fuori)} schermate {fuori[:3]}")
    print(f"schermate in cui il riquadro centrale scorre: {centro_scorre} (informazione)")
    print(f"errori: {len(errori)} {errori[:5]}")
    ok = finite == 20 and anni_visti == 200 and finali_viste > 0 and not fuori and not errori
    print("P5 PASSA" if ok else "P5 NO")
    sys.exit(0 if ok else 1)

asyncio.run(main())
