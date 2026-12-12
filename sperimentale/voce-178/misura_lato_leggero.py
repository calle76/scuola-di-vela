# Voce 178 (12 dic 2026): copia di sperimentale/voce-137/misura_lato.py con una sola differenza, il vento della regata forzato a 6, 7 o 8 nodi
# (6 + seme % 3), scritto in tutte le regate del torneo prima del via; tutto il resto identico (criteri di docs/PROPOSTA-VENTO-SUL-CAMPO.md §20).
# Voce 137, tappa 3 (docs/PROPOSTA-VENTO-SUL-CAMPO.md §20, criteri scritti prima). Non promuove né boccia: misura.
# Per seme la stessa regata lunga del torneo (esperti, 4 barche, preparazione 60 s), pagina nuova per regata, in quattro varianti:
#   spento   lato spento, pilota dei collaudi (riferimento per R1, C8, C3);   acceso   lato acceso, pilota dei collaudi;
#   forte    lato acceso, il pilota di bolina fa i bordi nella metà forte (fra 20 e 120 m dall'asse);   debole   lo stesso nella metà debole (C7).
# Uso: python sperimentale/voce-137/misura_lato.py --semi 7001-7010        --leggi uscita.txt
import asyncio, json, os, pathlib, statistics as st, sys
ROOT = pathlib.Path(os.environ.get("RADICE") or pathlib.Path(__file__).resolve().parents[2])
VAR = ["spento", "acceso", "forte", "debole"]
CORSA = """async ([seme, v]) => {
  const sv = __sv, sel = (id, x) => { const e = document.getElementById(id); e.value = x; e.dispatchEvent(new Event('change')); };
  const semina = () => (s => { Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })(seme);
  const patch = !!sv.lato; if (patch) sv.lato(v !== 'spento');
  sv.fast(0); sel('aiLevel', 'esperti'); sel('cdSel', '60'); window.confirm = () => true; sv.lungo = true; sv.opt.coachReg = false;
  semina(); sv.torApri(); document.getElementById('torGo').click(); const nodi = 6 + seme % 3; sv.tor.regate.forEach(r => { r.tws = nodi; }); /* voce 178: prima di openItem, che fa partire la regata misurata */ sv.rot.spento = true; semina(); sv.simTime = 0; sv.openItem(["r", "t"]);
  const R = sv.R, me = R.boats[0], dt = 1 / 60; R.tor = false; const lato = patch ? sv.latoC : 0;
  let inF = 0, bolT = 0, bolW = 0, tBol = 0, ms = 0, passi = 0;
  const aperti = () => (me.fin === null && !me.dnf) || R.boats.some(b => !b.me && b.fin === null && !b.dnf);
  while (R.t < 1500 && aperti()){
    if (me.fin === null && !me.dnf){ sv.pilota(dt);
      const s = me.S, w = windAt(s.x, s.y), bol = Math.abs(norm180(w.twd - s.h)) < 70 && me.leg >= 1 && R.t > 0 && !s.capsized;
      if (bol){ if (lato) inF += dt * (toWF(s.x, s.y)[0] * lato > 0); bolT += dt; bolW += dt * w.tws / env.tws; tBol += dt; }
      if ((v === 'forte' || v === 'debole') && lato && me.ai){ me.boardMax = 1e9; const l = v === 'forte' ? lato : -lato;
        if (bol && me.boardT > 8){ const h = (env.twd - me.side * me.ai.up) * D2R, x0 = toWF(s.x, s.y)[0], vx = Math.sign(toWF(s.x + Math.sin(h), s.y - Math.cos(h))[0] - x0), x = x0 * l;
          if ((vx * l > 0 && x > 120) || (vx * l < 0 && x < 20)){ me.side = -me.side; me.boardT = 0; } } } }
    const t0 = performance.now(); sv.run(dt, 1); ms += performance.now() - t0; passi++;
  }
  const av = R.boats.filter(b => !b.me);
  return { nodi, giornata: sv.envTws() * 1.943844, patch, lato, fin: me.fin, dnf: !!me.dnf, tBol, ventoBol: bolT ? bolW / bolT : null, inF: bolT ? inF / bolT : null, msPasso: ms / passi,
    riv: av.map(b => ({ up: +b.ai.up.toFixed(2), fin: b.fin, dnf: !!b.dnf, lv: b.latoV || 0 })) }; }"""
async def corri(a, z):
    from playwright.async_api import async_playwright
    SEME = (ROOT / "tests" / "esplora.py").read_text().split('SEME = """')[1].split('"""')[0]
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for seme in range(a, z + 1):
            for v in VAR:
                errs = []; ctx = await br.new_context(); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.add_init_script(SEME)
                await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(150)
                r = await pg.evaluate(CORSA, [seme, v]); await ctx.close()
                print(json.dumps(dict(seme=seme, v=v, errori=errs[-2:], **r), ensure_ascii=False), flush=True)
                if not r["patch"]: break
        await br.close()
def leggi(files):
    S = [json.loads(x) for f in files for x in open(f, encoding="utf-8") if x.startswith("{")]; T = {(s["seme"], s["v"]): s for s in S}
    semi = sorted({s["seme"] for s in S}); print(f"== {len(S)} regate, {len(semi)} semi; errori della pagina {sum(bool(s['errori']) for s in S)}")
    for v in VAR:
        G = [s for s in S if s["v"] == v]
        if not G: continue
        fv = []; d = []
        for s in G:
            arr = [x for x in s["riv"] if x["fin"] is not None]
            if arr: fv.append(min(arr, key=lambda x: x["fin"])["up"] == min(x["up"] for x in s["riv"]))
            fr = [x["fin"] for x in s["riv"] if x["fin"] is not None]
            if fr and s["fin"]: d.append(st.mean(fr) - s["fin"])
        vb = [s["ventoBol"] for s in G if s["ventoBol"]]
        print(f"-- {v}: {len(G)} regate; C8 vince il rivale che stringe di più {100 * sum(fv) / max(1, len(fv)):.1f}%; R1 distacco rivali − pilota {st.mean(d):.1f} s; "
              f"C3 vento in bolina {st.mean(vb):.4f}; C9 ms per passo {st.median(s['msPasso'] for s in G):.3f}; pilota non arrivato {sum(s['fin'] is None for s in G)}; "
              f"rivali col primo bordo dalla parte scelta (NON e' il lato forte: conteggio sbagliato, voce 177) {sum(x['lv'] == 1 for s in G for x in s['riv'])}, via {sum(x['lv'] == -1 for s in G for x in s['riv'])}, nessuno {sum(x['lv'] == 0 for s in G for x in s['riv'])}")
    c = [(T[(k, 'forte')], T[(k, 'debole')]) for k in semi if (k, 'forte') in T and (k, 'debole') in T and T[(k, 'forte')]['fin'] and T[(k, 'debole')]['fin']]
    if c:
        g = [(b["fin"] - a["fin"]) / max(1, (a["tBol"] + b["tBol"]) / 2) * 100 for a, b in c]
        print(f"C7 forte batte debole: {sum(a['fin'] < b['fin'] for a, b in c)} su {len(c)} ({100 * sum(a['fin'] < b['fin'] for a, b in c) / len(c):.1f}%; soglia 60%); "
              f"guadagno mediano {st.median(b['fin'] - a['fin'] for a, b in c):.1f} s = {st.median(g):.1f}% del tempo di bolina (soglia 2-8%)")
if __name__ == "__main__":
    if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
    else:
        a, z = (int(x) for x in sys.argv[sys.argv.index("--semi") + 1].split("-")); asyncio.run(corri(a, z))
