# Chi vince una tappa lo viene a sapere? (stagione corta, due regate vinte messe a registro)
import asyncio
from playwright.async_api import async_playwright
from comune import pagina
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); vinte = 0; dette = 0
        for s in range(1, 7):
            ctx, pg = await pagina(b)
            r = await pg.evaluate("""s => { __seed(s); setModo('carriera'); progress.brevetto = { data: 'x' }; progress.stagione = ivnStagione(); const T = torNuovo(progress.stagione); tor = progress.torneo = T;
              for (let k = 0; k < 2; k++) torRegistra([500, 510, 520, 530, 540, 550].map(f => ({ fin: f, pp: 0, l: 5 }))); torMostra(''); return { testo: $('torBody').innerText, coppe: JSON.stringify(bac().coppe), posto: stOrdine(progress.stagione, progress.stagione.tappe[0]).indexOf('*') + 1 }; }""", s)
            c = "tappa" in r["coppe"]; vinte += c; dette += "Coppa di tappa" in r["testo"]; print(s, "posto nella tappa", r["posto"], "coppe salvate", r["coppe"], "| la finestra lo dice:", "Coppa di tappa" in r["testo"], "|", [x for x in r["testo"].split("\n") if "bacheca" in x.lower()][:2]); await ctx.close()
        print("coppe di tappa vinte", vinte, "annunciate", dette); await b.close()
asyncio.run(main())
