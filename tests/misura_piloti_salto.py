# Misura della voce 137, tappa 2, passo 2 (docs/PROPOSTA-VENTO-SUL-CAMPO.md §18, criteri C5, C6, C6b scritti prima). Non promuove né boccia: misura.
# Per seme e per velocità del salto c (0 = spento) la stessa regata lunga del torneo (esperti, 4 barche, preparazione 60 s), una volta per pilota, pagina nuova per regata.
# Il pilota guida come quello dei collaudi (la guida dei principianti), cambia solo QUANDO vira di bolina:
#   tempo    vira quando scade il bordo (il pilota dei collaudi com'è);
#   scarsi   vira quando il vento sentito è S_SOGLIA gradi più scarso della sua media degli ultimi 60 s (F168: «quando il vento passa la media»);
#   visti    come scarsi, ma il vento lo legge dalle prue delle barche entro 200 m davanti e sopravento (vento stimato = prua + lato × angolo di bolina,
#            confrontato con la sua media di 60 s, così l'angolo di bolina diverso delle barche si cancella); senza barche viste fa come scarsi;
#   oracolo  come scarsi, ma col vento vero 150 m sopravento sulla sua rotta (C6b: quanto vale al massimo sapere prima).
# §24 (12 dic, idea di Ale: chi sta dietro vira quando il salto arriva a lui, non quando lo vede):
#   attesa   legge le barche davanti come visti, ma quando le vede scarse vira dopo tau = Δd / (0,8 × vento + vmg), il tempo in cui il salto, che scende,
#            incontra lui che risale (Δd: distanza media lungo il vento dalle barche viste); senza barche viste fa come scarsi;
#   attesa20, attesa50  come attesa, col momento della virata spostato a caso fino a ±20% (esperto) o ±50% (principiante) di tau (ipotesi nostre);
#   oracoloA come oracolo (150 m sopravento), ma vira dopo 150 / (0,8 × vento + vmg).
#            Lettura delle barche (corretta dopo la prova su un seme, prima del giro: con la media di tutte le prue insieme il pilota virava 27 volte contro 8,
#            per i salti della stima quando una barca entrava o usciva dalla vista o virava): ogni barca si confronta con la sua prua media sullo stesso bordo
#            (ultimi 60 s), e conta solo se e' su quel bordo da almeno 10 s; il segnale e' la media di questi scarti fra le barche viste.
#   Il caso per l'errore ha un suo generatore, dal seme: i numeri a caso del gioco restano gli stessi.
# Con tutti: dopo una virata almeno 8 s sullo stesso bordo; le virate della guida per la layline e la boa restano. S_SOGLIA 5°: ipotesi nostra (§18).
# Uso: python tests/misura_piloti_salto.py --semi 7001-7010 --varianti 0,0.8,1 [--piloti tempo,scarsi,visti,oracolo]      python tests/misura_piloti_salto.py --leggi uscita.txt [altre]
import asyncio, json, os, pathlib, statistics, sys
ROOT = pathlib.Path(os.environ.get("RADICE") or pathlib.Path(__file__).resolve().parent.parent)
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
VAR = [float(v) for v in arg("--varianti", "0").split(",")]
PIL = arg("--piloti", "tempo,scarsi,attesa,attesa20,attesa50,oracoloA").split(",")
S_SOGLIA = 5

CORSA = """async ([seme, c, pil, soglia]) => {
  const sv = __sv, sel = (id, v) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('change')); };
  const semina = () => (s => { Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })(seme);
  const patch = !!sv.salto; if (patch) sv.salto(c);
  sv.fast(0); sel('aiLevel', 'esperti'); sel('cdSel', '60'); window.confirm = () => true; sv.lungo = true; sv.opt.coachReg = false;
  semina(); sv.torApri(); document.getElementById('torGo').click(); sv.rot.spento = true; semina(); sv.simTime = 0; sv.openItem(["r", "t"]);
  const R = sv.R, me = R.boats[0], dt = 1 / 60; R.tor = false;
  const media = (st, v, t) => { st.push([t, v]); while (st.length && st[0][0] < t - 60) st.shift(); const r = st[0][1]; return r + st.reduce((a, q) => a + norm180(q[1] - r), 0) / st.length; };
  const hP = [], hV = [], hO = [], hB = new Map(); let vir = 0, virVisti = 0, senza = 0, conVisti = 0, pend = null, prog = 0, persi = 0;
  const att = pil.startsWith('attesa'), err = att ? (+pil.slice(6) || 0) / 100 : 0;
  let r2 = (seme * 2654435761 + 12345) >>> 0; const rnd2 = () => (r2 = (r2 * 1664525 + 1013904223) >>> 0) / 4294967296;
  while (R.t < 1500 && me.fin === null && !me.dnf){
    sv.pilota(dt);
    if (pil !== 'tempo' && me.ai){ me.boardMax = 1e9;
      const s = me.S, w = windAt(s.x, s.y), a = norm180(w.twd - s.h), bol = Math.abs(a) < 70 && me.leg >= 1 && R.t > 0 && !s.capsized;
      const scarso = (now, m) => -Math.sign(a) * norm180(now - m);
      const mP = media(hP, w.twd, R.t); let sc = scarso(w.twd, mP);
      const vmg = Math.max(0.5, s.u * Math.abs(Math.cos(a * D2R))), cEst = 0.8 * env.tws;
      const prenota = (sc2, dd) => { if (!pend && bol && sc2 >= soglia){ pend = { t: R.t + dd / (cEst + vmg) * (1 + err * (2 * rnd2() - 1)), side: me.side }; prog++; } };
      if (pil === 'visti' || att){
        const [mx, my] = toWF(s.x, s.y); const v = [], dd = [];
        for (const b of R.boats){ if (b === me || b.fin !== null || b.dnf || b.S.capsized) continue; const [bx, by] = toWF(b.S.x, b.S.y);
          if (by < my && Math.hypot(bx - mx, by - my) < 200 && Math.abs(norm180(windAt(b.S.x, b.S.y).twd - b.S.h)) < 70){ v.push(b.S.h + b.side * b.ai.up); dd.push(my - by); } }
        if (att){ /* §24: scarto di ogni barca dalla sua prua media sullo stesso bordo */
          const sv2 = [], d2 = [];
          for (const b of R.boats){ if (b === me) continue; const h = hB.get(b) || { side: 0, st: [] }; hB.set(b, h);
            if (b.fin !== null || b.dnf || b.S.capsized || h.side !== b.side){ h.side = b.side; h.st = []; h.t0 = R.t; continue; }
            const m = media(h.st, b.S.h, R.t), [bx, by] = toWF(b.S.x, b.S.y);
            if (R.t - h.t0 >= 10 && by < my && Math.hypot(bx - mx, by - my) < 200 && Math.abs(norm180(windAt(b.S.x, b.S.y).twd - b.S.h)) < 70){ sv2.push(norm180(b.S.h - m)); d2.push(my - by); } }
          if (sv2.length){ if (bol) conVisti++; prenota(-Math.sign(a) * sv2.reduce((q, x) => q + x, 0) / sv2.length, d2.reduce((q, x) => q + x, 0) / d2.length); sc = -1e9; }
          else if (bol) senza++;
        }
        else if (v.length){ const r = v[0], est = r + v.reduce((q, x) => q + norm180(x - r), 0) / v.length; sc = scarso(est, media(hV, est, R.t)); if (bol) conVisti++; }
        else { hV.length = 0; if (bol) senza++; }
      }
      if (pil === 'oracolo' || pil === 'oracoloA'){ const up = (env.twd) * D2R, ox = s.x + Math.sin(up) * 150, oy = s.y - Math.cos(up) * 150, wo = windAt(ox, oy).twd, scO = scarso(wo, media(hO, wo, R.t));
        if (pil === 'oracoloA'){ prenota(scO, 150); sc = -1e9; } else sc = scO; }
      if (pend){ if (me.side !== pend.side || !bol){ pend = null; persi++; } else if (R.t >= pend.t && me.boardT > 8){ me.side = -me.side; me.boardT = 0; vir++; pend = null; } }
      else if (bol && me.boardT > 8 && sc >= soglia){ me.side = -me.side; me.boardT = 0; vir++; }
    }
    sv.run(dt, 1);
  }
  return { patch, tws: env.tws, fin: me.fin, dnf: !!me.dnf, vir, conVisti, senza, prog, persi, virate: me.S.tacks || 0 }; }"""

async def corri(a, z):
    from playwright.async_api import async_playwright
    SEME = (pathlib.Path(__file__).resolve().parent / "esplora.py").read_text().split('SEME = """')[1].split('"""')[0]
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for seme in range(a, z + 1):
            for c in VAR:
                for pil in PIL:
                    errs = []; ctx = await br.new_context(); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.add_init_script(SEME)
                    await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(150)
                    r = await pg.evaluate(CORSA, [seme, c, pil, S_SOGLIA]); await ctx.close()
                    print(json.dumps(dict(seme=seme, c=c, pilota=pil, errori=errs[-2:], **r), ensure_ascii=False), flush=True)
                if not r["patch"]: break   # gioco senza la patch: le varianti di c sarebbero tutte uguali
        await br.close()

def leggi(files):
    S = [json.loads(x) for f in files for x in open(f, encoding="utf-8") if x.startswith("{")]
    print(f"== {len(S)} regate, semi {min(s['seme'] for s in S)}-{max(s['seme'] for s in S)}; errori della pagina {sum(1 for s in S if s['errori'])}; pilota non arrivato {sum(1 for s in S if s['fin'] is None)}")
    T = {(s["seme"], s["c"], s["pilota"]): s for s in S}
    def batte(c, x, y):
        n = v = 0; d = []
        for (seme, cc, p), s in T.items():
            if cc != c or p != x or (seme, c, y) not in T: continue
            o = T[(seme, c, y)]
            if s["fin"] is None or o["fin"] is None: continue
            n += 1; v += s["fin"] < o["fin"]; d.append(s["fin"] - o["fin"])
        return v, n, (statistics.median(d) if d else float("nan"))
    for c in sorted(set(s["c"] for s in S)):
        G = [s for s in S if s["c"] == c]
        print(f"-- c = {c}: " + ", ".join(f"{p} arrivo mediano {statistics.median([s['fin'] for s in G if s['pilota'] == p and s['fin']]):.0f} s, virate sue {statistics.mean([s['vir'] for s in G if s['pilota'] == p]):.1f}" for p in PIL if any(s['pilota'] == p and s['fin'] for s in G)))
        for nome, x, y, sog in (("C5 scarsi batte tempo", "scarsi", "tempo", 60), ("C6 visti batte scarsi", "visti", "scarsi", 55), ("C6b oracolo batte scarsi", "oracolo", "scarsi", None),
                                ("C6 attesa batte scarsi (§24)", "attesa", "scarsi", 55), ("attesa20 batte scarsi", "attesa20", "scarsi", None), ("attesa50 batte scarsi", "attesa50", "scarsi", None),
                                ("C6b oracoloA batte scarsi", "oracoloA", "scarsi", None)):
            v, n, d = batte(c, x, y)
            if n: print(f"  {nome}: {v} su {n} ({100 * v / n:.1f}%{'; soglia ' + str(sog) + '%' if sog else ', solo riportato'}), differenza mediana {d:+.1f} s")
        vi = [s for s in G if s["pilota"] in ("visti", "attesa")]
        for p in ("attesa", "attesa20", "attesa50", "oracoloA"):
            A = [s for s in G if s["pilota"] == p and "prog" in s]
            if A: print(f"  {p}: virate prenotate {statistics.mean([s['prog'] for s in A]):.1f} a regata, cadute (virata gia' fatta o fine bolina) {statistics.mean([s['persi'] for s in A]):.1f}, virate fatte {statistics.mean([s['vir'] for s in A]):.1f}")
        if vi: print(f"  visti: di bolina con barche viste {100 * sum(s['conVisti'] for s in vi) / max(1, sum(s['conVisti'] + s['senza'] for s in vi)):.0f}% del tempo")

if __name__ == "__main__":
    if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
    else:
        a, z = (int(x) for x in arg("--semi", "7001-7002").split("-")); asyncio.run(corri(a, z))
