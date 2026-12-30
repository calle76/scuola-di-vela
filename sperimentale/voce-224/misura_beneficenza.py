# Voce 224, criterio R6 (docs/PROPOSTA-STORIE-PEZZO-2.md): la regata di beneficenza corsa davvero col pilota, forte e debole; quante volte la brutta figura e' possibile (ultimo, o un contatto per colpa tua).
# Uso: misura_beneficenza.py --semi A-B      (due regate a seme: forte, debole)      lettore: misura_beneficenza.py --leggi file...
import collections, json, os, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
if "--leggi" in sys.argv:
    R = [json.loads(x) for f in sys.argv[sys.argv.index("--leggi") + 1:] for x in open(f, encoding="utf8") if x.startswith('{"seme"')]
    for forza in ("forte", "debole"):
        L = [r for r in R if r["forza"] == forza]; n = len(L); f = sum(r["brutta"] for r in L)
        print(f"{forza}: {n} regate, brutta figura {f} ({100 * f / max(1, n):.1f} su 100); posti {dict(sorted(collections.Counter(r['p'] for r in L).items()))}, contatto per colpa tua {sum(r['t'] for r in L)}, non arrivato o squalificato {sum(r['fuori'] for r in L)}, durata mediana {sorted(r['sec'] for r in L)[n // 2] if n else 0} s, errori {sum(len(r['errori']) for r in L)}")
    sys.exit(0)
from playwright.sync_api import sync_playwright
a, b = map(int, sys.argv[sys.argv.index("--semi") + 1].split("-"))
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
CORSA = """([seme, forza]) => { __seed(seme * 1013 + 7); setModo('carriera'); MEMORIA.setItem(LIV_KEY, 'deriva'); livello = 'deriva'; __sv.fast(0);
  progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, dvBenvenuto: '2026-12-01' }; tor = null;
  const S = progress.stagione = ivnStagione(); progress.diario.nuo = { sc: 0, es: 'resta', vista: -1 }; const f = S.tappe[0].bat.flat().filter(n => n !== '*'); progress.diario.conti = [{ id: 'be', s: 1, j: 1, av: [0, 1, 2].map(() => f.splice(Math.floor(Math.random() * f.length), 1)[0]) }];
  lisCorri('be'); const sv = __sv, dt = 1 / 60, me = R.boats[0]; if (R.boats.length !== 4 || !R.giri || tor.tp !== 'benS') throw new Error('regata sbagliata');
  if (forza === 'forte') Object.assign(me, { ai: aiParams('esperti'), side: 1, boardT: 0, boardMax: 40, rOff: 1, char: 'normale', startX: toWF(me.S.x, me.S.y)[0] * 0.5, capW: 0 });
  const t0 = R.t; while (me.fin === null && !me.dnf && !me.dsq && R.t < 1800){ sv.pilota(dt); sv.run(dt, 1); } sv.run(dt, 1); const c = lisDi('be');
  return { seme, forza, p: c.r.p, t: c.r.t ? 1 : 0, brutta: 'fig' in c ? 1 : 0, fuori: me.fin === null || me.dsq ? 1 : 0, sec: Math.round(R.t - t0), testo: document.getElementById('rDoneText').textContent }; }"""
male = 0
with sync_playwright() as pw:
    br = getattr(pw, os.environ.get("BROWSER", "chromium")).launch()
    for s in range(a, b + 1):
        for forza in ("forte", "debole"):
            errs = []; ctx = br.new_context(viewport={"width": 1360, "height": 650}); ctx.add_init_script(SEME); pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto((ROOT / "index.html").as_uri() + "?prova#collaudo"); pg.wait_for_timeout(150); r = pg.evaluate(CORSA, [s, forza]); ctx.close(); male += bool(errs); print(json.dumps({**r, "errori": errs[:2]}, ensure_ascii=False), flush=True)
    br.close()
sys.exit(1 if male else 0)
