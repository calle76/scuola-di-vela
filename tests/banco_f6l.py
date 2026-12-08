# Banco F6L, l'attesa lunga prima del via (voce 114 A, docs/PROPOSTA-VOCE-114A.md §4, passo 1; 4 dicembre 2026). Non promuove né boccia: misura.
# Per ogni seme una regata del torneo (preparazione di 3 minuti, come la regata di Ale dell'oss. 158 e 159) con i rivali guidati dal gioco da -180 s a +15 s;
# la barca del giocatore è portata 5 km lontano, quindi si misurano solo i rivali fra loro. Il seme decide (dichiarato prima di misurare):
#   livello: dispari principianti, pari esperti;  rivali: (seme // 2) % 2 = 0 -> 3 (torneo a 4 barche), 1 -> 5 (a 6 barche: i due in più sono copie dei
#   rivali 1 e 2, stessi tratti, posti di partenza propri; semplificazione dichiarata);  percorso: (seme // 4) % 2, bastone o triangolo (regata 1 o 2 del torneo);
#   vento: (seme % 8) * 45 gradi, 10 o 12 nodi come collaudo_rotta_assoluta.py; raffiche e salti del torneo.
# La proposta diceva «da -150 s»: si parte da -180 s, l'inizio vero della preparazione (scelta fatta prima di misurare, dichiarata).
# Misure per seme (riga JSON): contatti fra rivali prima del via (tempo, regola, colpa), contatti da 0 a +15 s, zig-zag prima del via (definizione di
# tests/leggi_regate.py: tre cambi di «cede a X» in 10 s con la prua girata di almeno 10° fra un cambio e l'altro), partenze anticipate, rivali partiti
# entro +15 s, secondi-barca in poppa (oltre 120° dal vento) sopra 4 nodi prima di -45 s dietro la linea (zona d'attesa), distanza dalla linea e nodi allo sparo.
# 8 dic: anche tScatto (quando ogni rivale scatta verso la linea). Uso: python tests/banco_f6l.py --semi 23001-23010 [--file cartella] [--vatt 2.5]      (BROWSER=firefox; RADICE=copia del gioco)
#      python tests/banco_f6l.py --leggi uscita.txt [altre...]          riassunto per gruppo (livello e numero di rivali)
import asyncio, collections, json, math, os, pathlib, sys
ROOT = pathlib.Path(os.environ.get("RADICE") or pathlib.Path(__file__).resolve().parent.parent)
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
ZZ_T, ZZ_G, POPPA_A, POPPA_KN, T_ATT = 10.0, 10.0, 120.0, 4.0, -45.0
VATT = float(arg("--vatt")) if arg("--vatt") else None   # 114 A passo 3: V_ATT dell'esperto in nodi (solo col gioco che ha __sv.v114a)
LUNGO = "--lungo" in sys.argv   # 7 dic (voce 114, partenza a stati, passo 0): regata lunga come quella di Ale (__sv.lungo), con le raffiche della zona
CAMPO = arg("--campo")          # 7 dic: "on" / "off" = raffiche su tutto il campo della 1.4.12 accese o spente (__sv.raffCampo); assente = come il gioco

CORSA = """([seme, liv, n5, k, vatt, lungo, campo]) => {
  const sv = __sv, sel = (id, v) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('change')); };
  const semina = () => (s => { Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })(seme * 7 + k);
  sv.fast(0); sel('aiLevel', liv); sel('cdSel', '180'); window.confirm = () => true; if (vatt !== null && sv.v114a) sv.v114a(true, vatt); /* 114 A passo 3: V_ATT dell'esperto */
  if (lungo) sv.lungo = true; if (campo !== null){ if (!sv.raffCampo) throw new Error('raffCampo assente'); sv.raffCampo(campo === 'on'); } /* 7 dic, voce 114 passo 0 */
  if (sv.tor){ sv.torApri(); document.getElementById('torRit').click(); }
  semina(); sv.torApri(); document.getElementById('torGo').click();
  const T = sv.tor;
  if (n5) while (T.av.length < 5){ const c = JSON.parse(JSON.stringify(T.av[T.av.length - 3])); c.nome = (c.nome || 'Rivale') + ' bis'; T.av.push(c); }
  T.ris.length = 0; for (let j = 0; j < k; j++) T.ris.push([0, ...T.av.map(() => 0)].map((_, i) => ({ fin: i + 1, pp: 0 })));
  T.regate[k] = { tws: seme % 2 ? 12 : 10, wind: (seme % 8) * 45 };
  semina(); sv.simTime = 0; sv.openItem(['r', 't']);
  const R = sv.R, dt = 1 / 60, me = R.boats[0], av = R.boats.filter(b => !b.me), n1 = a => ((a % 360) + 540) % 360 - 180;
  const t0 = R.t, cd = R.cd; Object.assign(me.S, { x: me.S.x + 5000, y: me.S.y + 5000, u: 0 });
  const rec = av.map(() => []), ocs = new Set();
  for (let n = 0; R.t < 15; n++){
    me.S.u = 0; sv.run(dt, 1);
    for (const b of av) if (b.ocs) ocs.add(av.indexOf(b));
    if (n % 6 === 0) av.forEach((b, i) => { const [wx, wy] = sv.toWF ? sv.toWF(b.S.x, b.S.y) : toWF(b.S.x, b.S.y), w = sv.windAt(b.S.x, b.S.y);
      rec[i].push([+R.t.toFixed(2), +wx.toFixed(2), +wy.toFixed(2), +b.S.h.toFixed(1), +n1(b.S.h - w.twd).toFixed(1), +(b.S.u * 1.944).toFixed(2), b.cedeA ? R.boats.indexOf(b.cedeA) : -1, b.leg]); });
  }
  const cont = (R.contLog || []).map(c => Object.assign({ t: +c.t.toFixed(2), i: c.i, j: c.j, g: c.g, r: c.r }, c.s114 ? { s114: c.s114, c114: c.c114 } : {})); /* 1.4.9 (voce 114): stati nel contatto */
  return { zr: R.zzR || [], t0, cd, rec, cont, ocs: [...ocs], leg: av.map(b => b.leg), idx: av.map(b => R.boats.indexOf(b)), car: av.map(b => b.char || ''), up: av.map(b => +((b.ai && b.ai.up) || 0).toFixed(1)), tri: !!R.tri, liv: R.liv, err: av.map(b => b.err || null) }; }"""

def giro(storia, p, q):  # come tests/leggi_regate.py: quanto la prua si è allontanata, fra p e q, da quella di p
    hs = [h for t, h in storia if p <= t <= q]
    return max(abs((h - hs[0] + 540) % 360 - 180) for h in hs) if hs else 0

def misure(seme, liv, n5, k, r):
    rec, idx = r["rec"], r["idx"]; out = dict(seme=seme, liv=liv, nriv=len(idx), tri=r["tri"], t0=r["t0"])
    nomi = {b: chr(65 + n) for n, b in enumerate(idx)}
    cont = [c for c in r["cont"] if c["i"] in nomi and c["j"] in nomi]
    out["cPre"] = [[c["t"], c["r"], nomi.get(c["g"], "-")] for c in cont if c["t"] < 0]
    out["cDopo"] = [[c["t"], c["r"], nomi.get(c["g"], "-")] for c in cont if c["t"] >= 0]
    zz = 0; zzT = []
    for n, rb in enumerate(rec):
        storia = [(q[0], q[3]) for q in rb if q[0] < 0]; cambi = collections.defaultdict(list); prima = -1
        for q in rb:
            if q[0] >= 0: break
            if q[6] != prima:
                for x in {prima, q[6]} - {-1}: cambi[x].append(q[0])
                prima = q[6]
        for x, tg in cambi.items():
            i = 0
            while i < len(tg) - 2:
                if tg[i + 2] - tg[i] <= ZZ_T and all(giro(storia, p, q) >= ZZ_G for p, q in zip(tg[i:i + 2], tg[i + 1:i + 3])): zz += 1; zzT.append(tg[i]); i += 3
                else: i += 1
    out["zz"] = zz; out["zzT"] = zzT
    out["zzR"] = [round(z[0], 2) for z in r.get("zr", []) if z[1] in nomi and z[0] < 0]  # 1.4.9 (voce 114, tappa 0): zig-zag di rotta prima del via (istanti)
    out["stPre"] = [[c["t"], c["r"], nomi.get(c["g"], "-"), c.get("s114"), c.get("c114")] for c in cont if c["t"] < 0]  # stati delle due barche (i, j) nei contatti prima del via
    out["ocs"] = len(r["ocs"]); out["partite"] = sum(1 for x in r["leg"] if x >= 1)
    out["poppa"] = round(sum(0.1 for rb in rec for q in rb if q[0] < T_ATT and q[2] > 0 and abs(q[4]) > POPPA_A and q[5] > POPPA_KN), 1)
    sparo = [min(rb, key=lambda q: abs(q[0])) for rb in rec]
    out["ySparo"] = [q[2] for q in sparo]; out["knSparo"] = [q[5] for q in sparo]; out["xSparo"] = [q[1] for q in sparo]
    sc = []  # 8 dic (voce 114, Ale: «scattano tutti a -40»): per barca il primo istante fra -70 s e il via in cui passa da sotto a sopra 2,5 nodi (None se non succede)
    for rb in rec:
        z = None
        for q0, q1 in zip(rb, rb[1:]):
            if -70 < q1[0] < 0 and q0[5] < 2.5 <= q1[5]: z = q1[0]; break
        sc.append(z)
    out["tScatto"] = sc
    out["car"] = r["car"]; out["up"] = r["up"]; out["err"] = r.get("err"); out["vatt"] = VATT; out["lungo"] = LUNGO; out["campo"] = CAMPO  # 1.4.1: i contatori del gioco (null prima della 1.4.1)
    return out

async def corri(a, z, cart):
    from playwright.async_api import async_playwright
    SEME = (pathlib.Path(__file__).resolve().parent / "esplora.py").read_text().split('SEME = """')[1].split('"""')[0]
    errs = []
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for seme in range(a, z + 1):
            liv = "principianti" if seme % 2 else "esperti"; n5 = (seme // 2) % 2 == 1; k = (seme // 4) % 2
            ctx = await br.new_context(); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.add_init_script(SEME)
            await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(150)
            r = await pg.evaluate(CORSA, [seme, liv, n5, k, VATT, LUNGO, CAMPO]); await ctx.close()
            m = misure(seme, liv, n5, k, r); m["errori"] = errs[-2:] if errs else []
            print(json.dumps(m, ensure_ascii=False), flush=True)
            if cart:
                pathlib.Path(cart).mkdir(parents=True, exist_ok=True); (pathlib.Path(cart) / f"f6l-{seme}.json").write_text(json.dumps(r))
        await br.close()

def leggi(files):
    S = [json.loads(x) for f in files for x in open(f, encoding="utf-8") if x.startswith("{")]
    print(f"{len(S)} semi ({min(s['seme'] for s in S)}-{max(s['seme'] for s in S)}); errori della pagina: {sum(1 for s in S if s.get('errori'))}")
    for chiave in [("principianti", 3), ("principianti", 5), ("esperti", 3), ("esperti", 5), None]:
        G = [s for s in S if chiave is None or (s["liv"], s["nriv"]) == chiave]
        if not G: continue
        nb = sum(s["nriv"] for s in G); cp = [c for s in G for c in s["cPre"]]
        reg = collections.Counter(c[1] for c in cp)
        print(f"\n== {'tutti' if chiave is None else chiave[0] + ', ' + str(chiave[1]) + ' rivali'}: {len(G)} regate, {nb} barche")
        print(f"  contatti prima del via {len(cp)} ({len(cp) / len(G):.2f} a regata), per regola {dict(sorted(reg.items(), key=lambda x: str(x[0])))}; da 0 a 15 s {sum(len(s['cDopo']) for s in G)}")
        print(f"  zig-zag prima del via {sum(s['zz'] for s in G)} ({sum(s['zz'] for s in G) / len(G):.2f} a regata); prima di -45 s {sum(1 for s in G for t in s['zzT'] if t < T_ATT)}; zig-zag di rotta {sum(len(s.get('zzR', [])) for s in G)} (prima di -45 s {sum(1 for s in G for t in s.get('zzR', []) if t < T_ATT)})")
        print(f"  partenze anticipate {sum(s['ocs'] for s in G)} su {nb} ({100 * sum(s['ocs'] for s in G) / nb:.1f}%); partite entro 15 s {sum(s['partite'] for s in G)} ({100 * sum(s['partite'] for s in G) / nb:.1f}%)")
        print(f"  poppa sopra 4 nodi prima di -45 s: {sum(s['poppa'] for s in G):.0f} secondi-barca ({sum(s['poppa'] for s in G) / nb:.1f} a barca)")
        ys = sorted(y for s in G for y in s["ySparo"]); ks = sorted(v for s in G for v in s["knSparo"])
        sp = sorted(max(v) - min(v) for s in G for v in [[x for x in s.get("tScatto", []) if x is not None]] if len(v) >= 2)
        if sp: print(f"  scatto verso la linea (da -70 s, primo passaggio sopra 2,5 nodi): differenza fra il primo e l'ultimo rivale, mediana {sp[len(sp) // 2]:.1f} s su {len(sp)} regate")
        print(f"  allo sparo: distanza dalla linea mediana {ys[len(ys) // 2]:.1f} m, nodi mediani {ks[len(ks) // 2]:.1f}")

if __name__ == "__main__":
    if "--leggi" in sys.argv: leggi(sys.argv[sys.argv.index("--leggi") + 1:])
    else:
        a, z = (int(x) for x in arg("--semi", "23001-23002").split("-")); asyncio.run(corri(a, z, arg("--file")))
