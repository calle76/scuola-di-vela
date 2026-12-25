# F2.2, criteri F2-F5 (docs/PROPOSTA-FIOCCO-F2.md): la stessa regata dell'allenamento (bastone lungo, raffiche, salti, cali, cono d'ombra; rivali misti) corsa due volte, con la Deriva
# e con la barca a due: stesso seme, stesso vento, stessi rivali. Il giocatore lo guida il pilota dei collaudi; si contano i rivali. Una riga JSON per regata e barca.
# F5: il rivale arrivato primo contro la rotta ottimale partita dal suo taglio della linea, con la tabella della barca in gara; distacco in per cento del tempo della rotta.
# --solo-via: si ferma 30 s dopo il via (solo contatti e scuffie della partenza; gli stessi della regata intera, perche' la simulazione e' la stessa fin li').
# --set NOME=numero,...: cambia le manopole della guida (variabili «let» di js/regate.js) prima della regata; un nome che non c'e' ferma la misura.
# Uso: python sperimentale/fiocco-f2/misura_rivali_fiocco.py --semi 1-30 [--vento 6,8,10,12,14] [--barche deriva,fiocco] [--senza-rotta] [--giri] [--tri] [--sei]
#      python sperimentale/fiocco-f2/misura_rivali_fiocco.py --leggi a.txt ...   --uguali vecchio.txt nuovo.txt (F1: le regate della Deriva sono identiche?)     (RADICE=copia del gioco, BROWSER=firefox)
import asyncio, json, os, pathlib, statistics, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; GIOCO = pathlib.Path(os.environ.get("RADICE", ROOT))
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
CORSA = """([seme, tws, fio, tri, giri, sei, rotta]) => { const sv = __sv, dt = 1 / 60; sv.fast(0); sv.lungo = true; window.confirm = () => true; MANOPOLE
  const semina = s => { Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
  const cd = document.getElementById('cdSel'); cd.value = '60'; cd.dispatchEvent(new Event('change'));
  semina(seme * 1013 + 5); allSel.tri = tri; allSel.giri = giri; allSel.sei = sei; allSel.chi = []; allFio = fio; allen = allNuovo(); Object.assign(allen.regate[0], { tri, giri, tws, wind: (seme % 8) * 45 });
  semina(seme * 7919 + tws); sv.simTime = 0; openItem(["r", "a"]); const R = sv.R, me = R.boats[0], riv = R.boats.slice(1);
  if (!!R.boats[1].S.fiocco !== fio || !!S.fiocco !== fio) throw new Error('barca sbagliata');
  const t0 = performance.now(), st = riv.map(() => ({ sc: 0, pre: 0, cap: false, dove: [] })); let passi = 0, via = null;
  while (R.t < TMAX && R.boats.some(b => b.fin === null && !b.dnf)){ if (me.fin === null && !me.dnf) sv.pilota(dt); sv.run(dt, 1); passi++;
    if (via === null && R.t >= 0) via = riv.map(b => { const [x, y] = toWF(b.S.x, b.S.y); return [+x.toFixed(1), +y.toFixed(1), +(b.S.u * 1.944).toFixed(1)]; });
    riv.forEach((b, i) => { const q = st[i]; if (b.S.capsized && !q.cap){ q.sc++; if (R.t < 0) q.pre++; if (q.dove.length < 200) q.dove.push([+R.t.toFixed(0), b.leg, b.st114, b.virando ? 'virando' : Math.round(Math.abs(norm180(sv.windAt(b.S.x, b.S.y).twd - b.S.h)))]); } q.cap = b.S.capsized; }); }
  const ms = performance.now() - t0, L = R.contLog || [], fr = L.filter(c => c.i > 0), arr = riv.filter(b => b.fin !== null && !b.dsq);
  let primo = null; if (rotta && arr.length){ const b = arr.reduce((a, c) => c.fin < a.fin ? c : a), k = R.boats.indexOf(b), o = rot.barche[k]; rot.dt = undefined; const q = o && o.taglio ? rotCalcola(k) : null;
    if (q) primo = { liv: b.liv, vero: +(b.fin - (b.pen || 0) - o.taglio.t).toFixed(1), ott: +q.tempo.toFixed(1), lati: rotLatiBarca(k).map(x => [+x.vero.toFixed(1), +x.ott.toFixed(1)]) }; }
  return { n: riv.length, arr: arr.length, dnf: riv.filter(b => b.dnf).length, dsq: riv.filter(b => b.dsq).length, sc: st.reduce((a, q) => a + q.sc, 0), scPre: st.reduce((a, q) => a + q.pre, 0), dove: st.flatMap(q => q.dove), scMio: S.capsizes,
    cont: L.length, contPre: L.filter(c => c.t < 0).length, contRiv: fr.length, contRivPre: fr.filter(c => c.t < 0).length, contBoa: L.filter(c => c.t >= 0 && c.dm < 20).length, regole: L.map(c => c.r), pre: L.filter(c => c.t < 0).map(c => [+c.t.toFixed(0), c.i, c.j, c.r, c.s114, c.go.map(g => g < 1e8 ? 1 : 0), [c.i, c.j].map(k => k ? 0 : 1)]),
    taglio: riv.map(b => b.tLinea === undefined ? null : +b.tLinea.toFixed(1)), fuori: riv.filter(b => b.fuori).length, boeMale: riv.reduce((a, b) => a + (b.wrongMarks || 0), 0), via, fin: riv.map(b => b.fin === null ? null : +b.fin.toFixed(1)), mio: me.fin, primo, msPasso: +(ms / passi).toFixed(4) }; }"""
SET = [c.split("=") for c in (arg("--set") or "").split(",") if c]
CORSA = CORSA.replace("MANOPOLE", "".join(f"if (typeof {n} === 'undefined') throw new Error('manopola {n}'); {n} = {float(v)};" for n, v in SET)).replace("TMAX", "30" if "--solo-via" in sys.argv else "2400")
async def corri(a, z):
    from playwright.async_api import async_playwright
    venti = [int(v) for v in arg("--vento", "6,8,10,12,14").split(",")]; barche = arg("--barche", "deriva,fiocco").split(",") if "FIOCCO_UP" in (GIOCO / "js/regate.js").read_text() else ["deriva"]; op = [f in sys.argv for f in ("--tri", "--giri", "--sei")]
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for w in venti:
                for b in barche:
                    q = await br.new_page(viewport={"width": 1360, "height": 650}); errs = []; q.on("pageerror", lambda e: errs.append(str(e))); q.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
                    await q.goto((GIOCO / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(200)
                    r = await q.evaluate(CORSA, [s, w, b == "fiocco", *op, "--senza-rotta" not in sys.argv and "--solo-via" not in sys.argv]); await q.close(); print(json.dumps({"seme": s, "tws": w, "barca": b, **r, "errori": errs[:2]}), flush=True)
        await br.close()
def leggi(righe, dettagli=True):
    X = [json.loads(l) for l in righe if l.startswith("{")]; D = {(x["seme"], x["tws"]): x for x in X if x["barca"] == "deriva"}; F = {(x["seme"], x["tws"]): x for x in X if x["barca"] == "fiocco"}
    K = sorted(set(D) & set(F)); print(f"regate a coppie {len(K)} (Deriva {len(D)}, Fiocco {len(F)}), errori di pagina {sum(bool(x['errori']) for x in X)}")
    som = lambda M, c, ks: sum(M[k][c] for k in ks); dist = lambda x: (x["primo"]["vero"] / x["primo"]["ott"] - 1) * 100 if x.get("primo") else None
    def riga(nome, ks):
        o = []
        for M in (D, F):
            d = [v for v in (dist(M[k]) for k in ks) if v is not None]; o.append((som(M, "arr", ks) / som(M, "n", ks), som(M, "sc", ks), som(M, "scPre", ks), som(M, "cont", ks), som(M, "contPre", ks), som(M, "contRiv", ks), som(M, "contBoa", ks), statistics.median(d) if d else float("nan"), len(d)))
        a, b = o; print(f"{nome}: arrivati {a[0]:.1%} / {b[0]:.1%}; scuffie {a[1]} / {b[1]} (prima del via {a[2]} / {b[2]}); contatti {a[3]} / {b[3]} (prima del via {a[4]} / {b[4]}, solo fra rivali {a[5]} / {b[5]}, vicino alle boe {a[6]} / {b[6]}); primo rivale sopra la rotta {a[7]:.1f}% / {b[7]:.1f}% ({a[8]}, {b[8]})"); return o
    print("sempre Deriva / Fiocco"); a, b = riga("tutte", K)
    for w in sorted({k[1] for k in K}): riga(f"  {w:2} nodi", [k for k in K if k[1] == w])
    es = {"F2": b[0] >= 0.95, "F3": b[1] <= 2 * a[1], "F4": b[3] <= 1.25 * a[3], "F5": abs(b[7] - a[7]) <= 3}
    print(f"F2 arrivati Fiocco {b[0]:.1%} (soglia 95%): {es['F2']}\nF3 scuffie {b[1]} contro {a[1]} (soglia il doppio): {es['F3']}\nF4 contatti {b[3]} contro {a[3]} (soglia +25%): {es['F4']}\nF5 distacco {b[7]:.1f}% contro {a[7]:.1f}% (soglia 3 punti): {es['F5']}")
    if dettagli:
        for n, M in (("Deriva", D), ("Fiocco", F)):
            V = [M[k] for k in K]; tg = [t for x in V for t in x["taglio"] if t is not None]; from collections import Counter
            print(f"{n}: taglio mediano {statistics.median(tg):.1f} s, mai partiti {sum(t is None for x in V for t in x['taglio'])}, fuori linea {sum(x['fuori'] for x in V)}, boe dal lato sbagliato {sum(x['boeMale'] for x in V)}, squalificati {sum(x['dsq'] for x in V)}, scuffie del pilota {sum(x['scMio'] for x in V)}, ms a passo {statistics.median(x['msPasso'] for x in V):.3f}, regole {dict(Counter(r for x in V for r in x['regole']))}, scuffie per stato e lato {dict(Counter((d[2], d[1]) for x in V for d in x['dove']).most_common(8))}, andatura {dict(Counter(d[3] if isinstance(d[3], str) else d[3] // 30 * 30 for x in V for d in x['dove']))}")
    return es
if __name__ == "__main__":
    if "--uguali" in sys.argv:
        i = sys.argv.index("--uguali"); V, N = ({(x["seme"], x["tws"]): {k: v for k, v in x.items() if k != "msPasso"} for x in map(json.loads, (l for l in open(f) if l.startswith("{"))) if x["barca"] == "deriva"} for f in sys.argv[i + 1:i + 3])
        K = sorted(set(V) & set(N)); d = [k for k in K if V[k] != N[k]]; print(f"F1 Deriva, regate in tutti e due i file {len(K)} (solo in uno {len(set(V) ^ set(N))}), diverse {len(d)} {d[:5]}")
    elif "--leggi" in sys.argv: leggi([l for f in sys.argv[sys.argv.index("--leggi") + 1:] for l in open(f)])
    else: asyncio.run(corri(*(int(x) for x in arg("--semi").split("-"))))
