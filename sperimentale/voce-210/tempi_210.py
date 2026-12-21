# Voce 210, misura D: tempo di un fotogramma con 6, 8, 10, 12 barche sul PC di Ale. Da lanciare DA SOLA (nessun altro lavoro sul PC).
# simulazione = simulate() di un passo, cronometrato da solo (il pilota resta fuori); disegno e pannello ogni 30 passi, coda del disegno svuotata.
# Senza scheda video il disegno e' molto piu' lento che a schermo: conta solo quanto cresce col numero di barche. «6f bis» = lo stesso codice una seconda volta; «6f+1» = 1 ms aggiunto apposta.
# Uso: python tests/freno.py 64 55 .venv-collaudi/bin/python sperimentale/voce-210/tempi_210.py [--semi 2]      (se il freno fa pause la misura non vale)
import asyncio, collections, pathlib, shutil, statistics as st, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from copia import copia, linea
SEMI = int(sys.argv[sys.argv.index("--semi") + 1]) if "--semi" in sys.argv else 2
arg = lambda n, d: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
NN = [int(x) for x in arg("--barche", "6,8,10,12").split(",")]
CASI = [("6f", 6, 0), ("8p", 8, 0), ("10p", 10, 0), ("12p", 12, 0), ("6f bis", 6, 0), ("6f+1", 6, 1)]
if "--turni" in sys.argv: CASI = [(f"{n}{t}", n, 0) for n in NN for t in ("q" if "--barche" in sys.argv else "pq")]   # p: conti come oggi; q: a turni
# --casi 6f,24q,24g,32g (lettere di misura_210.py), solo Fiocco e solo simulazione: «prima del via» e' l'ultimo minuto prima del via di ciascun gruppo, mentre i gruppi gia' partiti corrono; si arriva a un minuto dopo l'ultimo via
SOLI = arg("--casi", "").split(",") if "--casi" in sys.argv else []
if SOLI: CASI = [(k, k, 0) for k in SOLI] + [(SOLI[0] + " bis", SOLI[0], 0)]
JS = """([seme, fio, extra]) => { const sv = __sv, dt = 1 / 60; sv.fast(0); sv.lungo = true; let s = seme * 1013 + 5;
  Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const cd = document.getElementById('cdSel'); cd.value = '60'; cd.dispatchEvent(new Event('change')); allSel.sei = true; allSel.chi = []; allFio = fio; allen = allNuovo(); Object.assign(allen.regate[0], { tri: false, giri: false, tws: 10, wind: 45 }); openItem(["r", "a"]);
  const R = sv.R, g = document.getElementById("c").getContext("2d"), fine = () => g.getImageData(0, 0, 1, 1), out = { n: R.boats.length, pre: [], reg: [], boa: [], dis: [], pan: [] }, via = [...new Set(R.boats.map(b => b.rit || 0))], TF = FINO || Math.max(...via) + 60, soli = SOLI; let k = 0; sv.draw(dt); fine();
  while (R.t < TF){ sv.pilota(dt); const a = performance.now(); sv.run(dt, 1); if (extra){ const u = performance.now() + extra; while (performance.now() < u); } const ms = performance.now() - a; out[via.some(v => R.t < v && R.t >= v - 60) ? "pre" : "reg"].push(ms); if (R.t > 0 && R.marks && R.boats.filter(b => b.leg === 1 && b.fin === null && Math.hypot(b.S.x - R.marks[0].x, b.S.y - R.marks[0].y) < 40).length >= 5) out.boa.push(ms); /* voce 214: il gruppo alla prima boa, almeno 5 barche entro 40 m */
    if (!soli && ++k % 30 === 0){ fine(); const b = performance.now(); sv.draw(dt); fine(); const c = performance.now(); panel(); document.body.offsetHeight; out.dis.push(c - b); out.pan.push(performance.now() - c); } }
  return out; }""".replace("SOLI", "true" if SOLI else "false").replace("FINO", arg("--fino", "0"))   # voce 214: --fino 600 corre fino a 600 s, per avere il gruppo alla prima boa
async def main():
    from playwright.async_api import async_playwright
    if SOLI: import misura_210 as mis
    D = {(k, False): mis.fai(k) for k in SOLI} if SOLI else {(n, t): copia(n, linea(n, "in proporzione"), 200 if t else 0) for n in NN for t in ((False, True) if "--turni" in sys.argv else (False,))}
    async with async_playwright() as p:
        for nome in arg("--browser", "chromium,firefox").split(","):
            br = await getattr(p, nome).launch(); T = collections.defaultdict(lambda: collections.defaultdict(list)); errs = []
            for s in range(1, SEMI + 1):
                for q, n, extra in (CASI if s % 2 else CASI[::-1]):   # ordine alternato: la temperatura non pesa sempre sugli stessi
                    for fio in ((True,) if SOLI else (False, True)):
                        pg = await br.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.goto((D[n, not SOLI and q.endswith("q")] / "index.html").as_uri() + "#collaudo"); await pg.wait_for_function("window.__sv")
                        r = await pg.evaluate(JS, [s, fio, extra]); await pg.close(); assert r["n"] == (mis.pezzi(n)[0] if SOLI else n)
                        for k in ("pre", "reg", "boa", "dis", "pan"): T[q, "fiocco" if fio else "deriva"][k] += r[k]
            await br.close(); print(f"\n{nome}, errori di pagina {len(errs)} {errs[:2]}")
            for (q, b), t in sorted(T.items(), key=lambda x: (x[0][1], int("".join(a for a in x[0][0].split("+")[0] if a.isdigit())), x[0][0])):
                p95 = lambda v: sorted(v)[int(.95 * len(v))]
                print(f"  {b} {q:7} simulazione: prima del via media {st.mean(t['pre']):.2f} ms, uno su venti {p95(t['pre']):.2f}, massimo {max(t['pre']):.1f}; dopo il via {st.mean(t['reg']):.2f}, {p95(t['reg']):.2f}, {max(t['reg']):.1f} " + (f"| prima boa con 5 barche entro 40 m: media {st.mean(t['boa']):.2f}, uno su venti {p95(t['boa']):.2f}, massimo {max(t['boa']):.1f} ({len(t['boa'])} passi) " if t['boa'] else "| prima boa: nessun passo con 5 barche ") + (f"| disegno {st.median(t['dis']):.1f} | pannello {st.median(t['pan']):.2f}" if t['dis'] else "") + f"  ({len(t['pre'])}+{len(t['reg'])} passi)", flush=True)
    for d in D.values(): shutil.rmtree(d)
asyncio.run(main())
