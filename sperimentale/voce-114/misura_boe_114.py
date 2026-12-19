# 8 dic 2026 (voce 114, prima della proposta delle boe; Ale: «misura su GitHub, nelle regate intere, contatti e stranezze vicino alle boe per regata, confrontati con quelli prima del via»).
# Misura sola, nessuna patch: il gioco non si tocca. Stessa corsa di misura_114.py (tests/collaudo_rotta_assoluta.py: le regate del torneo col pilota automatico,
# semi dispari principianti, pari esperti; --lungo = le regate lunghe del torneo vero, 3 per seme). Ogni stranezza è etichettata con la zona in cui avviene:
#   pre    prima dello sparo
#   via    primi 30 s dopo lo sparo
#   boa    dopo i primi 30 s, a meno di 40 m dalla boa verso cui va la barca o da quella appena girata (40 m come lontano98 in js/regate.js)
#   linea  dopo i primi 30 s, a meno di 40 m dall'asse della linea (fra i due estremi allungati di 40 m), lontano dalle boe
#   libera tutto il resto
# Stranezze contate (scelte da Claude prima di misurare):
#   CONT  contatto (registro del gioco R.contLog); zona: «boa» se una delle due barche è in zona boa, se no la zona della prima
#   ZZ    zig-zag di rotta dei rivali (R.zzR del gioco: tre accostate alterne di almeno 10° in 10 s con un'altra barca entro 30 m)
#   COP   coppia incollata: due rivali a meno di 12,6 m con le prue a meno di 20° per 10 s di fila (anche prima del via; zona al 10° secondo)
#   FER   rivale sotto 0,5 m/s per almeno 5 s di fila mentre cede a qualcuno (prima del via può essere attesa voluta: si riporta a parte)
#   PIA   rivale sotto 0,2 m/s per 15 s di fila (dopo lo sparo)
#   GIRO  per ogni rivale e ogni boa: secondi dall'entrata nei 40 m al giro (cambio di tratto); «lento» oltre 60 s
# 8 dic, passo 0 della proposta delle boe (docs/PROPOSTA-VOCE-114-BOE.md), solo letture: TZ secondi passati dai rivali in ogni zona; per ogni zig-zag in zona boa
#   (riga ZZB) i 10 s prima, campionati 10 volte al secondo: tog = quante volte cambia il «cede» (acceso, spento o verso un'altra barca), on = parte del tempo acceso,
#   stessa = a un certo momento cedeva a una barca diretta alla stessa boa (stesso tratto), lati = cambi del bordo voluto (b.side); classe scritta PRIMA di misurare:
#   C1 tog >= 2 e stessa (il «cedo / non cedo» con una barca diretta alla stessa boa: la causa della proposta), C2 tog >= 2 con barche d'altro tratto,
#   C3 «cede» acceso per almeno metà del tempo senza cambi, C4 il resto (guida di base: bordi, giro). Più la traccia di tutte le barche, 2 volte al secondo, dei 12 s prima.
# 8 dic, cessioni reciproche (Ale: «fai prima il passo più breve»): riga REC per ogni episodio in cui due barche (pilota compreso) cedono ciascuna all'altra,
#   campionato 10 volte al secondo: inizio, durata, zona, tratti, memoria della 1.4.11 (cm) e della 1.4.10 (hp114) di ciascuna, cosa dicono le regole di base
#   (sv.chiCede) dai due lati, virate e mure. Solo letture.
# Uso: python misura_boe_114.py --semi 32001-32010 --lungo   (BROWSER=firefox); una riga REG per regata con i conti per zona, poi le righe di dettaglio.
import asyncio, json, os, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]
GIOCO = pathlib.Path(os.environ["RADICE"]).resolve() if os.environ.get("RADICE") else ROOT
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
a, b_ = arg("--semi", "32001-32002").split("-"); SEMI = range(int(a), int(b_) + 1)
LUNGO = "--lungo" in sys.argv
NK = 3 if LUNGO else 4
src = (ROOT / "tests" / "collaudo_rotta_assoluta.py").read_text().split("async def main")[0]
A = {"__file__": str(ROOT / "tests" / "collaudo_rotta_assoluta.py")}; exec(src, A)
VECCHIO = "while (R.t < 1500 && R.phase !== 'done'){ if (R.boats[0].fin === null) sv.pilota(dt); sv.run(dt, 1); }"
assert VECCHIO in A["CORSA"]
NUOVO = r"""
  const M = R.marks, P = R.pin, C = R.cb, out = { cont: [], zz: [], cop: [], fer: [], pia: [], giro: [] };
  const dist = (b, k) => k >= 0 && k < M.length ? Math.hypot(M[k].x - b.S.x, M[k].y - b.S.y) : 1e9;
  const lx = C.x - P.x, ly = C.y - P.y, ll = Math.hypot(lx, ly);
  const zona = b => { if (R.t < 0) return 'pre'; if (R.t < 30) return 'via';
    if (Math.min(dist(b, b.leg - 1), dist(b, b.leg - 2)) < 40) return 'boa';
    const px = b.S.x - P.x, py = b.S.y - P.y, lungo = (px * lx + py * ly) / ll, perp = Math.abs(px * ly - py * lx) / ll;
    return perp < 40 && lungo > -40 && lungo < ll + 40 ? 'linea' : 'libera'; };
  const viva = b => b.fin === null && !b.dnf;
  const n = R.boats.length, cp = {}, fz = R.boats.map(() => ({ s: 0, z: '' })), lenti = R.boats.map(() => 0), pi = new Set(), gz = R.boats.map(() => ({ leg: -1, t0: null, dm: 0 }));
  let cl0 = 0, zr0 = 0, acc = 0, ns = 0; const tz = {}, rg = R.boats.map(() => []), fr = []; out.zzb = []; out.rec = []; const rc = {};
  while (R.t < 1500 && R.phase !== 'done'){
    if (R.boats[0].fin === null) sv.pilota(dt); sv.run(dt, 1); acc += dt; ns++;
    for (let i = 1; i < n; i++){ const b = R.boats[i]; if (!viva(b)) continue; const z = zona(b); tz[z] = (tz[z] || 0) + dt;
      if (ns % 6 === 0){ rg[i].push([R.t, b.cedeA ? R.boats.indexOf(b.cedeA) : -1, b.cedeA ? b.cedeA.leg : null, b.side]); while (rg[i].length && rg[i][0][0] < R.t - 12) rg[i].shift(); } }
    if (ns % 6 === 0) for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++){ const a = R.boats[i], c = R.boats[j], k = i + '-' + j, mu = viva(a) && viva(c) && a.cedeA === c && c.cedeA === a;
      if (mu && !rc[k]){ const ba = sv.chiCede(a, c), bc = sv.chiCede(c, a); rc[k] = { t: +R.t.toFixed(1), i, j, za: zona(a), zc: zona(c), leg: [a.leg, c.leg], cm: [!!a.cm, !!c.cm], cmSu: [a.cm ? R.boats.indexOf(a.cm.o) : -1, c.cm ? R.boats.indexOf(c.cm.o) : -1], hp: [!!a.hp114, !!c.hp114],
        base: [ba.cede === a ? i : j, bc.cede === c ? j : i], reg: [ba.regola, bc.regola], mure: [tackOf(a), tackOf(c)], vir: [a.virando ? 1 : 0, c.virando ? 1 : 0], d: +Math.hypot(a.S.x - c.S.x, a.S.y - c.S.y).toFixed(1), dur: 0 }; out.rec.push(rc[k]); }
      if (mu) rc[k].dur = +(R.t - rc[k].t).toFixed(1); else delete rc[k]; }
    if (ns % 30 === 0){ fr.push({ t: +R.t.toFixed(1), b: R.boats.map(b => [+b.S.x.toFixed(1), +b.S.y.toFixed(1), Math.round(b.S.h), +b.S.u.toFixed(2), b.leg, b.cedeA ? R.boats.indexOf(b.cedeA) : -1, viva(b) ? 1 : 0]) }); while (fr.length && fr[0].t < R.t - 12) fr.shift(); }
    const cl = R.contLog || [];
    for (; cl0 < cl.length; cl0++){ const e = cl[cl0], bi = R.boats[e.i], bj = R.boats[e.j], zi = zona(bi), zj = zona(bj);
      out.cont.push({ t: +e.t.toFixed(1), z: zi === 'boa' || zj === 'boa' ? 'boa' : zi, riv: e.i !== 0 && e.j !== 0, r: e.r, leg: [bi.leg, bj.leg], dm: Math.round(Math.min(dist(bi, bi.leg - 1), dist(bi, bi.leg - 2), dist(bj, bj.leg - 1), dist(bj, bj.leg - 2))) }); }
    const zr = R.zzR || [];
    for (; zr0 < zr.length; zr0++){ const b = R.boats[zr[zr0][1]]; const z = zona(b); out.zz.push({ t: zr[zr0][0], z, leg: b.leg });
      if (z === 'boa'){ const i = zr[zr0][1], W = rg[i].filter(q => q[0] >= R.t - 10); let tog = 0, lati = 0; for (let q = 1; q < W.length; q++){ if (W[q][1] !== W[q - 1][1]) tog++; if (W[q][3] !== W[q - 1][3]) lati++; }
        const on = W.length ? W.filter(q => q[1] >= 0).length / W.length : 0, stessa = W.some(q => q[1] >= 0 && q[2] === b.leg);
        out.zzb.push({ t: zr[zr0][0], i, leg: b.leg, st: b.st114 || null, tog, on: +on.toFixed(2), stessa, lati, cl: tog >= 2 && stessa ? 'C1' : tog >= 2 ? 'C2' : on >= 0.5 ? 'C3' : 'C4', dm: Math.round(Math.min(dist(b, b.leg - 1), dist(b, b.leg - 2))), tr: fr.slice() }); } }
    for (let i = 1; i < n; i++){ const b = R.boats[i], g = gz[i];
      if (!viva(b) || R.t < 0) continue;
      if (b.leg !== g.leg){ if (g.t0 !== null && b.leg === g.leg + 1) out.giro.push({ b: i, boa: g.leg, s: +(R.t - g.t0).toFixed(1) }); g.leg = b.leg; g.t0 = null; }
      if (g.t0 === null && b.leg >= 1 && b.leg <= M.length && dist(b, b.leg - 1) < 40) g.t0 = R.t; }
    if (acc >= 1 - 1e-9){ acc = 0;
      for (let i = 1; i < n; i++) for (let j = i + 1; j < n; j++){ const a = R.boats[i], c = R.boats[j], kk = i + '-' + j;
        const ok = viva(a) && viva(c) && Math.hypot(a.S.x - c.S.x, a.S.y - c.S.y) < 12.6 && Math.abs(norm180(a.S.h - c.S.h)) < 20;
        cp[kk] = ok ? (cp[kk] || 0) + 1 : 0; if (cp[kk] === 10){ const za = zona(a), zc = zona(c); out.cop.push({ t: Math.round(R.t), z: za === 'boa' || zc === 'boa' ? 'boa' : za }); } }
      for (let i = 1; i < n; i++){ const b = R.boats[i], f = fz[i];
        if (viva(b) && b.cedeA && b.S.u < 0.5){ if (!f.s){ f.z = zona(b); f.t = Math.round(R.t); } f.s++; } else { if (f.s >= 5) out.fer.push({ t: f.t, s: f.s, z: f.z }); f.s = 0; }
        if (R.t > 0 && viva(b)){ lenti[i] = b.S.u < 0.2 ? lenti[i] + 1 : 0; if (lenti[i] === 15 && !pi.has(i)){ pi.add(i); out.pia.push({ t: Math.round(R.t), z: zona(b), leg: b.leg }); } } } }
  }
  out.tz = tz; out.mk = M.map(m => [+m.x.toFixed(1), +m.y.toFixed(1)]); window.__mb = out;
"""
CORSA = A["CORSA"].replace(VECCHIO, NUOVO).replace("return { fin: R.boats[0].fin };",
  "return { finP: R.boats[0].fin, liv: R.liv, fin: R.boats.slice(1).map(b => b.fin), nb: R.marks.length, ...window.__mb };")
assert "window.__mb" in CORSA and "...window.__mb" in CORSA
ZONE = ["pre", "via", "boa", "linea", "libera"]

async def main():
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch(); errs = []
        for s in SEMI:
            for k in range(NK):
                pg = await br.new_page(viewport={"width": 1360, "height": 650}); pg.on("pageerror", lambda e: errs.append(str(e)))
                await pg.goto((GIOCO / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(300)
                await pg.evaluate("v => { __sv.lungo = v; }", LUNGO)
                r = await pg.evaluate(CORSA, [k, s, 0]); await pg.close()
                conta = {c: {z: 0 for z in ZONE} for c in ("cont", "contRiv", "zz", "cop", "fer", "pia")}
                for c in r["cont"]:
                    conta["cont"][c["z"]] += 1
                    if c["riv"]: conta["contRiv"][c["z"]] += 1
                for c in ("zz", "cop", "fer", "pia"):
                    for e in r[c]: conta[c][e["z"]] += 1
                lenti = sum(g["s"] > 60 for g in r["giro"])
                print("REG", s, k, json.dumps({"liv": r["liv"], "boe": r["nb"], "conta": conta, "giri": len(r["giro"]), "giriLenti": lenti, "nonArr": sum(f is None for f in r["fin"]), "arrivi": [round(f, 1) for f in r["fin"] if f is not None], "err": len(errs)}), flush=True)
                for c in r["cont"]: print("CONT", s, k, json.dumps(c), flush=True)
                for c in ("zz", "cop", "fer", "pia"):
                    for e in r[c]: print(c.upper(), s, k, json.dumps(e), flush=True)
                print("GIRO", s, k, json.dumps(r["giro"]), flush=True)
                print("TZ", s, k, json.dumps({z: round(v, 1) for z, v in r["tz"].items()}), flush=True)
                for e in r["rec"]: print("REC", s, k, json.dumps(e), flush=True)
                for e in r["zzb"]: print("ZZB", s, k, json.dumps({**e, "mk": r["mk"], "nomi": None}), flush=True)
        print(json.dumps({"semi": f"{SEMI[0]}-{SEMI[-1]}", "regate": NK * len(SEMI), "lungo": LUNGO, "errori": len(errs), "primi_errori": errs[:3]}), flush=True)
        await br.close()
asyncio.run(main())
