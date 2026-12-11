# Voce 175 (docs/PROPOSTA-VOCE-175.md, criteri scritti prima). Non promuove né boccia: misura.
# Per seme una regata lunga del torneo (esperti, 4 barche, 60 s), vento 10 nodi coi semi pari e 12 coi dispari, pagina nuova per regata,
# pilota dei collaudi. A ogni passo: TWA, vento sulla barca / vento medio, volume del vento dei suoni (suoniVal.vento, calcolato
# anche senza audio), spinta (se la pagina ce l'ha, voce 175). Alla fine: arrivi e posizioni (K1).
# Uso: python sperimentale/voce-175/misura_raffica_poppa.py --semi 1-12 [--leggi file...]   RADICE=cartella per una copia del gioco
import asyncio, json, os, pathlib, statistics as st, sys
ROOT = pathlib.Path(os.environ.get("RADICE") or pathlib.Path(__file__).resolve().parents[2])
CORSA = """async (seme) => {
  const sv = __sv, sel = (id, x) => { const e = document.getElementById(id); e.value = x; e.dispatchEvent(new Event('change')); };
  const semina = () => (s => { Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })(seme);
  sv.fast(0); sel('aiLevel', 'esperti'); sel('cdSel', '60'); window.confirm = () => true; sv.lungo = true; sv.opt.coachReg = false;
  semina(); sv.torApri(); document.getElementById('torGo').click(); const nodi = seme % 2 ? 12 : 10; sv.tor.regate.forEach(r => { r.tws = nodi; });
  sv.rot.spento = true; semina(); sv.simTime = 0; sv.openItem(["r", "t"]);
  const R = sv.R, me = R.boats[0], dt = 1 / 60, ha = 'spinta' in sv; const C = [];
  let k = 0;
  while (R.t < 1500 && me.fin === null && !me.dnf){
    sv.pilota(dt); sv.run(dt, 1); sv.suoni.agg(dt, false, false);
    if (R.t > 0 && ++k % 12 === 0 && !sv.S.capsized){ const w = sv.windAt(sv.S.x, sv.S.y), twa = Math.abs(sv.norm180(w.twd - sv.S.h));
      C.push([+R.t.toFixed(2), Math.round(twa), +(w.tws / sv.envTws()).toFixed(4), +sv.suoni.val.vento.toFixed(4), ha ? +sv.spinta.toFixed(3) : null, +sv.S.u.toFixed(3)]); }
  }
  while (R.t < 1500 && R.boats.some(b => b.fin === null && !b.dnf)) sv.run(dt, 1);
  return { nodi, ha, fine: R.boats.map(b => [b.name, b.fin === null ? null : +b.fin.toFixed(4), Math.round(b.S.x * 1000), Math.round(b.S.y * 1000)]), C }; }"""
def scrivi(riga):
    """Su GitHub Playwright rende l'uscita non bloccante e le righe grandi fallivano (BlockingIOError): si scrive a pezzi, riprovando."""
    import time
    sys.stdout.flush(); b = (riga + "\n").encode("utf-8"); fd = sys.stdout.fileno()
    while b:
        try: b = b[os.write(fd, b):]
        except BlockingIOError: time.sleep(0.05)
async def corri(a, z):
    from playwright.async_api import async_playwright
    SEME = (ROOT / "tests" / "esplora.py").read_text().split('SEME = """')[1].split('"""')[0]
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for seme in range(a, z + 1):
            errs = []; ctx = await br.new_context(); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.add_init_script(SEME)
            await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(150)
            r = await pg.evaluate(CORSA, seme); await ctx.close()
            scrivi(json.dumps(dict(seme=seme, errori=errs[-2:], **r), ensure_ascii=False))
        await br.close()
def righe(f):
    """Le righe JSON, rimettendo insieme quelle spezzate a 64 KB nelle uscite di GitHub."""
    out, cur = [], ""
    for x in open(f, encoding="utf-8"):
        x = x.rstrip("\n")
        if x.startswith("{") or x.startswith("##"):
            if cur: out.append(cur)
            cur = x if x.startswith("{") else ""
        else: cur += x
    if cur: out.append(cur)
    return [json.JSONDecoder().raw_decode(x)[0] for x in out]   # raw_decode: ignora quello che segue (la riga del freno)
def leggi(files):
    S = [s for f in files for s in righe(f)]
    print(f"== {len(S)} regate; errori della pagina {sum(bool(s['errori']) for s in S)}")
    for nodi in (10, 12):
        G = [s for s in S if s["nodi"] == nodi]
        if not G: continue
        poppa = [c for s in G for c in s["C"] if c[1] > 140]; bol = [c for s in G for c in s["C"] if c[1] < 70]
        dentro = [c[3] for c in poppa if c[2] >= 1.12]; fuori = [c[3] for c in poppa if c[2] < 1.12]
        print(f"-- {nodi} nodi, {len(G)} regate: poppa {len(poppa)} campioni (dentro {len(dentro)}, fuori {len(fuori)})")
        if dentro and fuori: print(f"   S1 volume del vento in poppa: dentro {st.mean(dentro):.3f}, fuori {st.mean(fuori):.3f}, rapporto {st.mean(dentro) / st.mean(fuori):.2f} (soglia >= 1,6)")
        if bol: print(f"   S2 volume del vento in bolina: massimo {max(c[3] for c in bol):.3f} (soglia <= 0,6), medio {st.mean(c[3] for c in bol):.3f}")
        if G[0]["ha"]:
            for nome, tw in (("poppa", lambda a: a > 140), ("bolina", lambda a: a < 70)):
                pr, quiete, n_ent = [], [], 0
                for s in G:
                    C = s["C"]; ent = []; cambi = []
                    for i in range(1, len(C)):
                        if (C[i][2] >= 1.12) != (C[i - 1][2] >= 1.12): cambi.append(C[i][0])
                        if C[i][2] >= 1.12 and C[i - 1][2] < 1.12: ent.append(C[i][0])
                    n_ent += sum(1 for i in range(1, len(C)) if C[i][2] >= 1.12 and C[i - 1][2] < 1.12 and tw(C[i][1]))
                    for c in C:
                        if not tw(c[1]): continue
                        if any(0 <= c[0] - e <= 5 for e in ent): pr.append(c[4])
                        elif c[2] < 1.12 and all(abs(c[0] - e) > 10 for e in cambi): quiete.append(c[4])
                print(f"   V {nome}: spinta nei primi 5 s di raffica {st.mean(pr) if pr else float('nan'):.3f} ({len(pr)} campioni, {n_ent} entrate in raffica); fuori, lontano dai cambi {st.mean(quiete) if quiete else float('nan'):.3f} ({len(quiete)})")
def confronta(a, b):
    A = {s["seme"]: s["fine"] for s in righe(a)}; B = {s["seme"]: s["fine"] for s in righe(b)}
    comuni = sorted(set(A) & set(B)); diversi = [k for k in comuni if A[k] != B[k]]
    print(f"K1: {len(comuni)} regate confrontate, arrivi e posizioni diversi in {len(diversi)} {diversi[:10]}")
if __name__ == "__main__":
    if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
    elif "--confronta" in sys.argv: i = sys.argv.index("--confronta"); confronta(sys.argv[i + 1], sys.argv[i + 2])
    else:
        a, z = (int(x) for x in sys.argv[sys.argv.index("--semi") + 1].split("-")); asyncio.run(corri(a, z))
