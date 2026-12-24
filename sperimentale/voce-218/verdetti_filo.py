# Voce 218, punto 3: i due verdetti diversi del 23 dicembre (Marrone-Nera, regata 2000; Rosa-Barca13, regata 2016). Rilegge ogni contatto con piccoli spostamenti (vento -2..+2 gradi, seconda barca di
# 0, +-5, +-10 cm per asse, fine della scena anticipata di 0-0,2 s) e conta i verdetti: se cambiano, il caso e' sul filo e la differenza non dice chi sbaglia. Legge e basta. Uso: verdetti_filo.py [FILE T NOME1 NOME2]
import asyncio, collections as C, math, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; src = (ROOT / "tests/rigiudica_registrazioni.py").read_text(encoding="utf8"); N = {"collections": C, "math": math, "re": re, "sys": sys}
exec(src[src.index("KN = 1.943844"):src.index("def geom(")], N)
A = sys.argv[1:]; CASI = [(A[0], float(A[1]), A[2], A[3])] if A else [("20261223-2000", -40.29, "Marrone", "Nera"), ("20261223-2016", .41, "Rosa", "Barca13")]
TUTTI = """([lista, tw, caso]) => { const f = eval(caso); return lista.map(([S, sp]) => { const r = f([S, tw, 3, sp]); return [r.g, r.r]; }); }"""
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); q = await b.new_page(); er = []; q.on("pageerror", lambda e: er.append(str(e))); await q.goto((ROOT / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(300)
        for f, t, a, z in CASI:
            _, _, tr, _ = N["leggi"](str(ROOT / f"registrazioni/regata-{f}-intera.txt")); S, tw = N["scena"](tr, t, a, z, True); assert S, "traiettorie mancanti"; lista, che = [], []
            for sp in (-2, -1, 0, 1, 2):
                for dx in (-.1, -.05, 0, .05, .1):
                    for dy in (-.1, -.05, 0, .05, .1):
                        for tg in (0, 1, 2): lista.append([[r[:5] + [r[5] + dx, r[6] + dy] + r[7:] for r in S[:len(S) - tg]], sp]); che.append((sp, dx, dy, tg))
            V = await q.evaluate(TUTTI, [lista, tw, N["CASO"]]); c = C.Counter((( a, z)[g], r) for g, r in V); base = V[che.index((0, 0, 0, 0))]
            print(f"{f} {a}-{z}: {len(V)} riletture; senza spostamenti {(a, z)[base[0]]} {base[1]}; tutte: " + ", ".join(f"{n} {r}: {k} ({100 * k / len(V):.0f}%)" for (n, r), k in c.most_common()))
            for i, nome in enumerate(("vento", "dx", "dy", "fine")): print("   per", nome, {v: dict(C.Counter(f"{(a, z)[g]} {r}" for (g, r), k in zip(V, che) if k[i] == v)) for v in sorted({k[i] for k in che})})
        await b.close(); print("errori pagina:", er[:2])
asyncio.run(main())
