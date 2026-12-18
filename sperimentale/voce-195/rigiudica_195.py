# Voce 195 (docs/PROPOSTA-VOCE-195.md), copia di sperimentale/voce-192/rigiudica_192.py: rigiudica i contatti registrati con V195A 0-3 e V195B spenta e accesa, anche con le due barche scambiate di posto (N1), e la precedenza di base.
# Riusa la lettura e la scena di tests/rigiudica_registrazioni.py (stesse semplificazioni dichiarate la'). Uso: .venv-collaudi/bin/python sperimentale/voce-192/rigiudica_192.py [--file TESTO]
import asyncio, pathlib, sys
RAD = pathlib.Path(__file__).resolve().parents[2]
src = (RAD / "tests" / "rigiudica_registrazioni.py").read_text().replace("asyncio.run(main())", "").replace("pathlib.Path(__file__).resolve().parent.parent", "RAD")
exec(src)
C192 = CASO.replace("([snap, twR, conf, spost])", "([snap, twR, conf, spost, va, vb])").replace("V173 = conf === 3;", "V173 = conf === 3; V195A = va; V195B = vb;").replace(
    "const r = chiCede1516(A, B);", "const bs = chiCede(A, B), r = chiCede1516(A, B);").replace("V173 = true;\n", "V173 = true; V195A = 0; V195B = false;\n").replace(
    "return { g:", "return { b: bs.cede === A ? 0 : 1, br: bs.regola, g:")
assert "V195A = va" in C192 and "bs.regola" in C192 and "V195A = 0; V195B = false" in C192
async def m():
    FILTRO = sys.argv[sys.argv.index("--file") + 1] if "--file" in sys.argv else ""
    visti = {}
    for f in sorted(glob.glob(str(ROOT / "registrazioni" / "regata-*.txt"))):
        if FILTRO and FILTRO not in f: continue
        ini, ver, tr, ev = leggi(f)
        for e in ev:
            k = (ini, round(e[0], 1), tuple(sorted(e[1:3])))
            if k in visti or (e[4] is not None and int(e[4]) not in RIGIUDICABILI): continue
            S, tw = scena(tr, e[0], e[1], e[2], True)
            if S is None: continue
            visti[k] = (pathlib.Path(f).name[7:20], ver, e, S, tw, scena(tr, e[0], e[2], e[1], True)[0])
    c = collections.Counter(); righe = []
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1360, "height": 650}); errs = []; pg.on("pageerror", lambda x: errs.append(str(x)))
        await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
        for nome, ver, e, S, tw, S2 in visti.values():
            t, n1, n2, col, reg = e; N = (n1, n2); out = {}
            for va, vb in ((0, 0), (1, 0), (2, 0), (3, 0), (0, 1)):
                r = await pg.evaluate(C192, [S, tw, 3, 0, va, bool(vb)]); s = await pg.evaluate(C192, [S2, tw, 3, 0, va, bool(vb)])
                out[va, vb] = (N[r["g"]], r["r"]); base, bsw = N[r["b"]], N[1 - s["b"]]
                c[f"A{va}B{vb} rigiudicati"] += 1
                if r["br"] == 11 or s["br"] == 11:
                    c[f"A{va}B{vb} base 11"] += 1; c[f"A{va}B{vb} base 11, diversa scambiando"] += base != bsw
                c[f"A{va}B{vb} verdetto finale diverso scambiando"] += N[r["g"]] != N[1 - s["g"]]
            for k, v in out.items():
                if k != (0, 0) and v != out[0, 0]: c[f"A{k[0]}B{k[1]} verdetto cambiato"] += 1; c[f"A{k[0]}B{k[1]} colpevole cambiato"] += v[0] != out[0, 0][0]
            if len(set(out.values())) > 1: righe.append(f"{nome} v{ver} t={t:7.2f} {n1}-{n2}: registrato {col} {reg} | oggi {out[0,0]} | A1 {out[1,0]} | A2 {out[2,0]} | A3 {out[3,0]} | B {out[0,1]}" + geom(S, tw, n1, n2))
        await b.close()
    print("\n".join(righe)); print(); [print(f"{k}: {c[k]}") for k in sorted(c)]; print("errori pagina:", errs[:3])
asyncio.run(m())
