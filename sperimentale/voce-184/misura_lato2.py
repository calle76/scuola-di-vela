# Voce 184 (13 dic 2026, docs/PROPOSTA-VOCE-184.md, criteri scritti prima): i rivali scelgono il lato forte anche nella seconda bolina (lato 4, col cancello).
# Copia di sperimentale/voce-178/misura_lato_leggero.py (stessa preparazione: torneo lungo, esperti, 60 s, vento 6 + seme % 3 nodi, pilota dei collaudi),
# con il tetto della regata a 2100 s (le regate col cancello durano 17-18 minuti) e per ogni rivale la quota del tempo di bolina passata nella metà forte,
# separata per il lato 1 e il lato 4 (L1, L2); contatti e non arrivati (W3), rivale che stringe di più (C8), distacco del pilota (R1), ms per passo (C9),
# e un'impronta della regata (arrivi e posizioni finali) per i confronti al bit (N0 con --spento2, N1 con --nodi 12). Non promuove né boccia: misura.
# Uso: python sperimentale/voce-184/misura_lato2.py --semi 18401-18410 [--spento2] [--nodi 12]      |   --leggi gioco.txt patch.txt
import asyncio, json, os, pathlib, statistics as st, sys
ROOT = pathlib.Path(os.environ.get("RADICE") or pathlib.Path(__file__).resolve().parents[2])
CORSA = """async ([seme, spento2, nodiF]) => {
  const sv = __sv, sel = (id, x) => { const e = document.getElementById(id); e.value = x; e.dispatchEvent(new Event('change')); };
  const semina = () => (s => { Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })(seme);
  const patch = !!sv.lato2; if (patch) sv.lato2(!spento2); if (sv.lato) sv.lato(true);
  sv.fast(0); sel('aiLevel', 'esperti'); sel('cdSel', '60'); window.confirm = () => true; sv.lungo = true; sv.opt.coachReg = false;
  semina(); sv.torApri(); document.getElementById('torGo').click(); const nodi = nodiF || 6 + seme % 3; sv.tor.regate.forEach(r => { r.tws = nodi; }); sv.rot.spento = true; semina(); sv.simTime = 0; sv.openItem(["r", "t"]);
  const R = sv.R, me = R.boats[0], dt = 1 / 60; R.tor = false; const lato = sv.latoC || 0, canc = !!R.canc;
  const av = R.boats.filter(b => !b.me), q = av.map(() => ({ t1: 0, f1: 0, t4: 0, f4: 0 }));
  let ms = 0, passi = 0;
  const aperti = () => (me.fin === null && !me.dnf) || av.some(b => b.fin === null && !b.dnf);
  while (R.t < 2100 && aperti()){
    if (me.fin === null && !me.dnf) sv.pilota(dt);
    if (R.t > 0 && lato) av.forEach((b, i) => { if (b.fin !== null || b.dnf || b.S.capsized) return; const forte = toWF(b.S.x, b.S.y)[0] * lato > 0;
      if (b.leg === 1){ q[i].t1 += dt; q[i].f1 += dt * forte; } else if (canc && b.leg === 4){ q[i].t4 += dt; q[i].f4 += dt * forte; } });
    const t0 = performance.now(); sv.run(dt, 1); ms += performance.now() - t0; passi++;
  }
  const cont = (R.contLog || []).filter(c => c.t >= 0).map(c => ({ t: +c.t.toFixed(2), dm: c.dm == null ? null : +c.dm.toFixed(1) }));
  const impronta = R.boats.map(b => [b.fin === null ? null : +b.fin.toFixed(3), +b.S.x.toFixed(3), +b.S.y.toFixed(3)]);
  return { nodi, patch, spento2: !!spento2, lato, canc, fin: me.fin, dnf: !!me.dnf, msPasso: ms / passi, tFine: +R.t.toFixed(2), cont, impronta,
    riv: av.map((b, i) => ({ up: +b.ai.up.toFixed(2), fin: b.fin, dnf: !!b.dnf, ...q[i] })) }; }"""
async def corri(a, z, spento2, nodi):
    from playwright.async_api import async_playwright
    SEME = (ROOT / "tests" / "esplora.py").read_text().split('SEME = """')[1].split('"""')[0]
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for seme in range(a, z + 1):
            errs = []; ctx = await br.new_context(); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.add_init_script(SEME)
            await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(150)
            r = await pg.evaluate(CORSA, [seme, spento2, nodi]); await ctx.close()
            print(json.dumps(dict(seme=seme, errori=errs[-2:], **r), ensure_ascii=False), flush=True)
        await br.close()
def quota(G, k):
    t = sum(x["t" + k] for s in G for x in s["riv"]); f = sum(x["f" + k] for s in G for x in s["riv"]); return 100 * f / t if t else float("nan"), t
def leggi(files):
    T = {}
    for f in files:
        S = [json.loads(x) for x in open(f, encoding="utf-8") if x.startswith("{")]; T[f] = {s["seme"]: s for s in S}
        G = [s for s in S if s["lato"]]; fv = []; d = []
        for s in S:
            arr = [x for x in s["riv"] if x["fin"] is not None]
            if arr: fv.append(min(arr, key=lambda x: x["fin"])["up"] == min(x["up"] for x in s["riv"]))
            fr = [x["fin"] for x in s["riv"] if x["fin"] is not None]
            if fr and s["fin"]: d.append(st.mean(fr) - s["fin"])
        q1, t1 = quota(G, "1"); q4, t4 = quota(G, "4"); c = [k for s in S for k in s["cont"]]
        print(f"== {f}: {len(S)} regate ({len(G)} col lato, {sum(s['canc'] for s in S)} col cancello); errori della pagina {sum(bool(s['errori']) for s in S)}; patch {S[0]['patch'] if S else '?'}, spento2 {S[0]['spento2'] if S else '?'}")
        print(f"   L1/L2 quota del tempo di bolina dei rivali nella metà forte: lato 1 {q1:.1f}% ({t1:.0f} s), lato 4 {q4:.1f}% ({t4:.0f} s)")
        print(f"   R1 distacco medio rivali − pilota {st.mean(d):.1f} s ({len(d)} regate); C8 vince il rivale che stringe di più {100 * sum(fv) / max(1, len(fv)):.1f}%")
        print(f"   W3 contatti dopo il via {len(c)} (vicino a una boa, entro 13,6 m: {sum(k['dm'] is not None and k['dm'] <= 13.6 for k in c)}); non arrivati: rivali {sum(x['fin'] is None for s in S for x in s['riv'])}, pilota {sum(s['fin'] is None for s in S)}; regate al tetto di 2100 s {sum(s['tFine'] >= 2100 for s in S)}")
        print(f"   C9 ms per passo, mediana {st.median(s['msPasso'] for s in S):.3f}")
    if len(T) == 2:
        (fa, A), (fb, B) = T.items(); com = sorted(set(A) & set(B)); ug = [k for k in com if A[k]["impronta"] == B[k]["impronta"]]
        print(f"== confronto al bit {fa} / {fb}: {len(ug)} regate identiche su {len(com)} in comune")
if __name__ == "__main__":
    if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
    else:
        a, z = (int(x) for x in sys.argv[sys.argv.index("--semi") + 1].split("-"))
        asyncio.run(corri(a, z, "--spento2" in sys.argv, int(sys.argv[sys.argv.index("--nodi") + 1]) if "--nodi" in sys.argv else 0))
