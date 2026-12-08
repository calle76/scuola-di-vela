# 8 dic 2026 (voce 167 B, docs/PROPOSTA-VOCE-167.md §4; base prima della proposta intera): com'è oggi la copertura nelle regate del torneo. Solo letture, il gioco non si tocca.
# Stessa corsa di sperimentale/voce-114/misura_boe_114.py (tests/collaudo_rotta_assoluta.py: torneo col pilota, semi dispari principianti, pari esperti; --lungo 3 regate per seme).
# Dopo i primi 30 s, campioni ogni 0,1 s:
#   COP  episodio di copertura: una barca (rivale o pilota) con più del 10% di vento tolto (b.cop, come la riga «coperta» del registratore) per almeno 2 s di fila;
#        durata, chi copre (indice, carattere), vento tolto medio e massimo, tratto, come finisce: «vira» (il coperto cambia mure entro 2 s dalla fine), «copre_vira»
#        (cambia mure chi copriva), «boa» (uno dei due cambia tratto), «arrivo», «altro» (si separano senza virate: velocità, poggiata, raffiche)
#   TT   occasioni di testa a testa: coppie sullo stesso tratto, di bolina tutte e due, a meno di 10 lunghezze (MARCA_D), conteggiate una volta per coppia ogni 30 s
#   CAR  per regata, per ogni rivale: carattere, posto d'arrivo, secondi nel cono, contatti in colpa (registro dei contatti del gioco)
# 9 dic (tappe B1 e B2, §4.3, conti decisi prima del giro): per barca INF secondi nel cono causati, VIR virate di bolina dopo i 30 s, ZZ zig-zag di rotta (R.zzR, come
#   misura_boe_114.py), B1 tempo alla prima boa, FIN arrivo; negli episodi «poggia» (fine), vol (chi copre era nello stato «copro» verso il coperto), rv (reazione B1);
#   ING ingressi nello stato «copro» (B2-K6). --v167 a,b accende B1 e B2 nella patch.
# Uso: python misura_167b.py --semi 32001-32010 --lungo   (BROWSER=firefox)
import asyncio, json, os, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]
GIOCO = pathlib.Path(os.environ["RADICE"]).resolve() if os.environ.get("RADICE") else ROOT
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
a, b_ = arg("--semi", "32001-32002").split("-"); SEMI = range(int(a), int(b_) + 1)
LUNGO = "--lungo" in sys.argv
V167 = [int(x) for x in arg("--v167").split(",")] if arg("--v167") else None  # 9 dic: interruttori della patch (B1, B2); il gioco senza patch li ignora
NK = 3 if LUNGO else 4
src = (ROOT / "tests" / "collaudo_rotta_assoluta.py").read_text().split("async def main")[0]
A = {"__file__": str(ROOT / "tests" / "collaudo_rotta_assoluta.py")}; exec(src, A)
VECCHIO = "while (R.t < 1500 && R.phase !== 'done'){ if (R.boats[0].fin === null) sv.pilota(dt); sv.run(dt, 1); }"
assert VECCHIO in A["CORSA"]
NUOVO = r"""
  const n = R.boats.length, L = 4.2, z0 = () => R.boats.map(() => 0), out = { cop: [], tt: 0, ttRiv: 0, sec: z0(), colpe: z0(), inf: z0(), vir: z0(), zz: z0(), b1: R.boats.map(() => null), ing: [] }, ep = R.boats.map(() => null), tt = {}, mp = R.boats.map(() => 0), ig = R.boats.map(() => null);
  let zr0 = 0;
  const viva = b => b.fin === null && !b.dnf;
  const bol = b => Math.abs(norm180(windAt(b.S.x, b.S.y).twd - b.S.h)) < 70;
  const mure = b => sgn(norm180(windAt(b.S.x, b.S.y).twd - b.S.h));
  let ns = 0, cl0 = 0;
  while (R.t < 1500 && R.phase !== 'done'){
    if (R.boats[0].fin === null) sv.pilota(dt); sv.run(dt, 1); ns++;
    const cl = R.contLog || []; for (; cl0 < cl.length; cl0++){ const e = cl[cl0]; if (e.t >= 30) out.colpe[e.g]++; }
    const zr = R.zzR || []; for (; zr0 < zr.length; zr0++) if (zr[zr0][0] >= 30) out.zz[zr[zr0][1]]++;
    if (R.t < 30 || ns % 6) continue;
    for (let i = 0; i < n; i++){ const b = R.boats[i]; if (out.b1[i] === null && b.leg >= 2) out.b1[i] = R.t;
      if (viva(b) && bol(b)){ const m = mure(b); if (mp[i] && m && m !== mp[i]) out.vir[i]++; if (m) mp[i] = m; } else mp[i] = 0;
      const g = b.ing167 || null; if (g && g !== ig[i]) out.ing.push({ i, o: R.boats.indexOf(g.o), t: +R.t.toFixed(1) }); ig[i] = g; }
    for (let i = 0; i < n; i++){ const b = R.boats[i], e = ep[i], k = viva(b) ? (b.cop || 0) : 0;
      if (k > 0.1){ out.sec[i] += 0.1; if (b.copDa) out.inf[R.boats.indexOf(b.copDa)] += 0.1;
        if (!e) ep[i] = { t0: R.t, da: b.copDa ? R.boats.indexOf(b.copDa) : -1, m0: mure(b), mc0: b.copDa ? mure(b.copDa) : 0, leg: b.leg, lc: b.copDa ? b.copDa.leg : -1, s: 0, mx: 0, n: 0, tv: null, tcv: null };
        const q = ep[i]; const cc = b.copDa; if (cc && cc.ing167 && cc.ing167.o === b) q.vol = true; q.s += k; q.mx = Math.max(q.mx, k); q.n++; q.ult = R.t; }
      else if (e && R.t - e.ult > 0.35){ const d = e.ult - e.t0;
        if (d >= 2){ const c = e.da >= 0 ? R.boats[e.da] : null, fine = !viva(b) || (c && !viva(c)) ? 'arrivo' : b.leg !== e.leg || (c && c.leg !== e.lc) ? 'boa' : mure(b) !== e.m0 ? 'vira' : c && mure(c) !== e.mc0 ? 'copre_vira' : b.esce167 && b.esce167.m === 'poggia' && b.esce167.t >= e.t0 ? 'poggia' : 'altro';
          out.cop.push({ i, da: e.da, cd: c ? (c.me ? 'pilota' : c.char) : null, ci: R.boats[i].me ? 'pilota' : R.boats[i].char, t: Math.round(e.t0), d: +d.toFixed(1), med: +(e.s / e.n).toFixed(2), mx: +e.mx.toFixed(2), leg: e.leg, fine, vol: !!e.vol, rv: b.esce167 && b.esce167.t >= e.t0 ? b.esce167.m : null }); }
        ep[i] = null; } }
    if (ns % 60 === 0) for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++){ const p = R.boats[i], q = R.boats[j], k = i + '-' + j;
      const ok = viva(p) && viva(q) && p.leg === q.leg && p.leg >= 1 && bol(p) && bol(q) && Math.hypot(p.S.x - q.S.x, p.S.y - q.S.y) < 10 * L;
      if (ok && (tt[k] === undefined || R.t - tt[k] >= 30)){ tt[k] = R.t; out.tt++; if (i > 0) out.ttRiv++; } }
  }
  window.__m = out;
"""
CORSA = A["CORSA"].replace(VECCHIO, NUOVO).replace("return { fin: R.boats[0].fin };",
  "return { liv: R.liv, fin: R.boats.map(b => b.fin), car: R.boats.map(b => b.me ? 'pilota' : b.char || null), ...window.__m };")
assert "window.__m" in CORSA

async def main():
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); errs = []
        for s in SEMI:
            for k in range(NK):
                pg = await br.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e)))
                await pg.goto((GIOCO / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
                await pg.evaluate("v => { __sv.lungo = v; }", LUNGO)
                if V167: await pg.evaluate("v => { if (__sv.v167) __sv.v167(v[0], v[1]); }", V167)
                r = await pg.evaluate(CORSA, [k, s, 0]); await pg.close()
                fin = r["fin"]; ordine = sorted((f, i) for i, f in enumerate(fin) if f is not None); posto = {i: n + 1 for n, (f, i) in enumerate(ordine)}
                print("REG", s, k, json.dumps({"liv": r["liv"], "tt": r["tt"], "ttRiv": r["ttRiv"], "err": len(errs)}), flush=True)
                for i, c in enumerate(r["car"]): print("CAR", s, k, json.dumps({"i": i, "car": c, "posto": posto.get(i), "sec": round(r["sec"][i], 1), "colpe": r["colpe"][i], "inf": round(r["inf"][i], 1), "vir": r["vir"][i], "zz": r["zz"][i], "b1": r["b1"][i], "fin": r["fin"][i]}), flush=True)
                for e in r["cop"]: print("COP", s, k, json.dumps(e), flush=True)
                for e in r["ing"]: print("ING", s, k, json.dumps(e), flush=True)
        print(json.dumps({"semi": f"{SEMI[0]}-{SEMI[-1]}", "regate": NK * len(SEMI), "lungo": LUNGO, "errori": len(errs), "primi_errori": errs[:3]}), flush=True)
        await br.close()
asyncio.run(main())
