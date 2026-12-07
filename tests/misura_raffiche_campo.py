# Voce 165 (docs/PROPOSTA-VOCE-165.md, 7 dic 2026): raffiche su tutto il campo. Non promuove né boccia: stampa una riga JSON per regata e configurazione.
# Regata lunga del torneo col pilota (k 0 bastone, 1 triangolo: semi pari bastone, dispari triangolo), preparazione 3 minuti come le regate di Ale, rivali «medio»,
# pagina nuova per regata, apertura e corsa in un evaluate (memoria «evaluate separati»). Configurazioni: off (__sv.raffCampo(false): come la 1.4.11) o rNN (campo, RAFF_RHO = NN·1e-6).
# Ogni secondo, su ogni barca in regata: vento (windAt, senza cono) diviso il medio; prima del via e dopo (fino al suo arrivo). In raffica = oltre +10% (soglia di Claude, come
# la lettura delle regate di Ale). Episodio = almeno 5 s di fila in raffica. Tre punti fissi sull'asse del campo (linea, metà bolina, boa): tempo in raffica e fattore di raffica
# di 2 minuti (picco della media mobile di 5 s sul medio; letture ogni secondo, non ogni 0,5 s come misura_raffiche_vere.py: si confronta solo off contro campo).
# P4 come tests/misura_percorso_lungo.py (bolina del giocatore, twa 30-60, raffica = +2 nodi). Raffiche in acqua (media, massimo), tempo vero della regata.
# Uso: python tests/misura_raffiche_campo.py --semi 28001-28010 --conf off,r15,r20,r25   (BROWSER=firefox); lettura: --leggi FILE...
import asyncio, json, os, pathlib, statistics as st, sys, time
ROOT = pathlib.Path(__file__).resolve().parent.parent
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
JS = """([seme, conf]) => {
  const sv = __sv, sel = (id, v) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('change')); };
  const semina = () => (s => { Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })(seme);
  if (!sv.raffCampo && conf !== 'off') return { seme, conf, skip: true }; /* gioco senza la voce 165: solo off */
  if (!sv.raffCampo) {} else if (conf === 'off') sv.raffCampo(false); else sv.raffCampo(true, +conf.slice(1) * 1e-6);
  const k = seme % 2;
  sv.fast(0); sel('aiLevel', 'medio'); sel('cdSel', '180'); window.confirm = () => true; sv.lungo = true;
  if (sv.tor){ sv.torApri(); const rit = document.getElementById('torRit'); if (rit) rit.click(); }
  semina(); sv.torApri(); document.getElementById('torGo').click();
  const T = sv.tor; T.ris.length = 0; for (let j = 0; j < k; j++) T.ris.push(T.av.concat([0]).map((x, i) => ({ fin: i + 1, pp: 0 })));
  sv.rot.spento = true; semina(); sv.simTime = 0; const t0 = performance.now(); sv.openItem(["r", "t"]);
  const R = sv.R, S = sv.S, dt = 1 / 60, KN = 1.9438, E = sv.envTws(); R.tor = false;
  const P = [[0, 0], [0, -R.up / 2], [0, -R.up]].map(([x, y]) => fromWF(x, y));
  const A = { pre: [0, 0], post: [0, 0], ep: 0, epMe: 0, nb: 0, nr: 0, g: [], fuori: 0, cnt: 0, P: P.map(() => ({ pre: [0, 0], post: [0, 0], s: [] })) };
  const run = R.boats.map(() => 0), epOn = R.boats.map(() => false); let acc = 0;
  while (R.t < 1500 && R.boats.some(b => b.fin === null && !b.dnf)){
    sv.pilota(dt); sv.run(dt, 1);
    if ((acc += dt) < 1) continue; acc = 0;
    const pre = R.t < 0, c = sv.campo; A.g.push(sv.gusts().length);
    R.boats.forEach((b, i) => { if (b.fin !== null || b.dnf) return;
      const w = sv.windAt(b.S.x, b.S.y), in_ = w.tws / E > 1.10, Q = pre ? A.pre : A.post; Q[0]++; if (in_) Q[1]++;
      if (pre){ run[i] = in_ ? run[i] + 1 : 0; if (run[i] >= 5 && !epOn[i]){ epOn[i] = true; A.ep++; if (!i) A.epMe++; } }
      if (c){ const [x, y] = toWF(b.S.x, b.S.y); A.cnt++; if (x < c.x0 + 230 || x > c.x1 - 230 || y < c.y0 + 230 || y > c.y1 - 230) A.fuori++; } });
    P.forEach(([x, y], j) => { const v = sv.windAt(x, y).tws / E, Q = pre ? A.P[j].pre : A.P[j].post; Q[0]++; if (v > 1.10) Q[1]++; if (!pre) A.P[j].s.push(v); });
    if (!pre && R.boats[0].fin === null && R.boats[0].leg >= 1){ const w = sv.windAt(S.x, S.y), twa = Math.abs(sv.norm180(w.twd - S.h));
      if (twa >= 30 && twa <= 60){ A.nb++; if ((w.tws - E) * KN >= 2) A.nr++; } }
  }
  const fatt = s => { const o = []; for (let a = 0; a + 120 <= s.length; a += 120){ const w = s.slice(a, a + 120), m = w.reduce((p, q) => p + q, 0) / 120; let mx = 0; for (let i = 0; i + 5 <= 120; i++) mx = Math.max(mx, w.slice(i, i + 5).reduce((p, q) => p + q, 0) / 5); o.push(mx / m); } return o; };
  return { seme, conf, tri: !!R.tri, fin: R.boats[0].fin, ms: Math.round(performance.now() - t0), pre: A.pre, post: A.post, ep: A.ep, epMe: A.epMe, nb: A.nb, nr: A.nr,
           gMed: A.g.reduce((p, q) => p + q, 0) / Math.max(1, A.g.length), gMax: Math.max(0, ...A.g), fuori: A.fuori, cnt: A.cnt,
           punti: A.P.map(p => ({ pre: p.pre, post: p.post, f2: fatt(p.s) })) };
}"""
async def corri():
    from playwright.async_api import async_playwright
    a, b = arg("--semi").split("-"); conf = arg("--conf", "off,r20").split(",")
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for seme in range(int(a), int(b) + 1):
            for c in conf:
                ctx = await br.new_context(viewport={"width": 1360, "height": 650}); pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
                await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
                r = await pg.evaluate(JS, [seme, c]); r["err"] = errs[:1]; await ctx.close()
                print("R165 " + json.dumps(r), flush=True)
        await br.close()
def leggi(files):
    D = {}
    for f in files:
        for l in open(f, encoding="utf-8"):
            if l.startswith("R165 "):
                r = json.loads(l[5:])
                if not r.get("skip"): D.setdefault(r["conf"], []).append(r)
    pc = lambda L: 100 * sum(x[1] for x in L) / max(1, sum(x[0] for x in L))
    for c, X in sorted(D.items()):
        pre, post = pc([x["pre"] for x in X]), pc([x["post"] for x in X]); f2 = [v for x in X for v in x["punti"][1]["f2"]]
        print(f"{c}: regate {len(X)} (errori {sum(1 for x in X if x['err'])}), in raffica prima {pre:.1f}% dopo {post:.1f}% (A1 differenza {pre - post:+.1f}); "
              f"A2 regate con un episodio prima del via {100 * sum(1 for x in X if x['ep']) / len(X):.0f}% (giocatore {100 * sum(1 for x in X if x['epMe']) / len(X):.0f}%); "
              f"A4 bolina in raffica {100 * sum(x['nr'] for x in X) / max(1, sum(x['nb'] for x in X)):.1f}%; "
              f"A5 punti linea/metà/boa dopo il via {' / '.join(f'{pc([x['punti'][j]['post'] for x in X]):.1f}' for j in range(3))}, linea prima {pc([x['punti'][0]['pre'] for x in X]):.1f}; "
              f"A6 fattore 2 min (metà bolina) mediana {st.median(f2) if f2 else 0:.3f}; A7 raffiche in acqua media {st.mean(x['gMed'] for x in X):.1f} massimo {max(x['gMax'] for x in X)}, "
              f"tempo per regata mediano {st.median(x['ms'] for x in X) / 1000:.1f} s; arrivo del giocatore mediano {st.median([x['fin'] for x in X if x['fin'] is not None] or [0]):.0f} s; "
              f"barche fuori dal campo {100 * sum(x['fuori'] for x in X) / max(1, sum(x['cnt'] for x in X)):.2f}% dei secondi")
if __name__ == "__main__":
    if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
    else: asyncio.run(corri())
