# Voce 224, il nuovo che ti segue (js/nuovo.js; docs/PROPOSTA-SCELTE-CARRIERA.md §1 septies): l'uscita in due, navigata dal pilota con la guida degli esperti in due modi:
#   tira = va piu' forte che puo';  aspetta = molla la vela quando l'altro e' a piu' di meta' della distanza a cui si perde
# Soglie [attese nostre, scritte prima di misurare]: chi tira viene perso almeno 60 volte su 100, chi aspetta ce la fa almeno 80 volte su 100. Se no l'uscita non prova niente.
#   nuovo / cresciuto = una regata da sei della stagione, percorso vero, con lui principiante o cresciuto (N1). Soglia: cresciuto almeno 1 posto di mediana piu' avanti, a coppie (la proposta diceva 3 su 24 barche)
# Uso: misura_nuovo.py --semi A-B [--d 45] [--modi tira,aspetta]        lettore: misura_nuovo.py --leggi file...
import json, os, pathlib, statistics as st, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; ARG = sys.argv[1:]
def arg(n, d=None): return ARG[ARG.index(n) + 1] if n in ARG else d
CORSA = """([seme, modo, D]) => { const sv = __sv, dt = 1 / 60; sv.fast(0); NUO_D = D;
  const semina = s => { Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
  semina(seme * 1013 + 1); setModo('carriera'); progress = { done: {}, best: {}, clean: {}, brevetto: { data: '2026-12-01', nome: 'P' } }; tor = null; torBozza = null; progress.stagione = ivnStagione(); progress.diario.nuo.sc = 1; semina(seme * 7919 + 2); nuoCorri();
  const R = sv.R, me = R.boats[0], b = R.boats[1]; Object.assign(me, { ai: aiParams('esperti'), side: 1, boardT: 0, boardMax: 40, rOff: Math.random() * 6, char: 'normale', startX: 0, capW: 0 });
  let dmax = 0, ferma = 0, t = 0; const lascia = () => { ctl.sheet = 1; };
  while (me.fin === null && !me.dnf && R.t < 1500){ sv.pilota(dt); const d = nuoLontano(b); dmax = Math.max(dmax, d); t++; if (modo === 'aspetta' && d > D / 2){ lascia(); ferma++; } sv.run(dt, 1); }
  return { n: R.boats.length, segue: !!b.segue, ok: progress.diario.nuo.u ?? null, t: Math.round(R.t), fin: me.fin, dmax: Math.round(dmax), ferma: ferma / t, tocchi: (b.toccate || '').length, giri: me.gDebt || 0, scuffie: S.capsizes || 0, testo: document.getElementById('rDoneText').textContent }; }"""
FLOTTA = """([seme, modo]) => { const sv = __sv, dt = 1 / 60; sv.fast(0); sv.lungo = true;
  const semina = s => { Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
  semina(seme * 1013 + 1); setModo('carriera'); progress = { done: {}, best: {}, clean: {}, brevetto: { data: '2026-12-01', nome: 'P' } }; tor = null; torBozza = null; const S0 = progress.stagione = ivnStagione(); progress.diario.nuo = modo === 'cresciuto' ? { sc: 1, u: 1, es: 'cresce' } : { sc: 0 }; if (modo === 'cresciuto') progress.rivali[NUO].tr = [0, 0];
  semina(seme * 7919 + 2); tor = progress.torneo = torNuovo(S0); semina(seme * 104729 + 3); openItem(['r', 't']); const R = sv.R, me = R.boats[0], b = R.boats.find(x => x.name === NUO); Object.assign(me, { ai: aiParams('esperti'), side: 1, boardT: 0, boardMax: 40, rOff: Math.random() * 6, char: 'normale', startX: 0, capW: 0 });
  while (R.boats.some(x => x.fin === null && !x.dnf) && R.t < 2400){ sv.pilota(dt); sv.run(dt, 1); if (me.fin !== null && b.fin !== null) break; }
  return { n: R.boats.length, segue: !!b.segue, up: Math.round(R.up || 0), liv: b.ai.up, suo: ranking().indexOf(b) + 1, mio: ranking().indexOf(me) + 1, fin: b.fin, t: Math.round(R.t) }; }"""
def corri(a, z):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for m in arg("--modi", "tira,aspetta").split(","):
                e = []; q = br.new_page(viewport={"width": 1360, "height": 650}); q.set_default_timeout(0); q.on("pageerror", lambda x: e.append(str(x))); q.goto((ROOT / "index.html").as_uri() + "?prova#collaudo"); q.wait_for_timeout(100)
                print(json.dumps({"seme": s, "modo": m, "d": float(arg("--d", "45")), **(q.evaluate(FLOTTA, [s, m]) if m in ("nuovo", "cresciuto") else q.evaluate(CORSA, [s, m, float(arg("--d", "45"))])), "err": e[:2]}), flush=True); q.close()
        br.close()
def leggi(file):
    X = [json.loads(l) for f in file for l in open(f, encoding="utf8") if l.startswith("{")]
    C = {}; [C.setdefault(x["seme"], {}).__setitem__(x["modo"], x) for x in X if "suo" in x]; C = [c for c in C.values() if len(c) == 2]; X = [x for x in X if "suo" not in x]
    if C:
        g = [c["nuovo"]["suo"] - c["cresciuto"]["suo"] for c in C]
        print(f"{len(C)} coppie, flotte da {sorted({c[m]['n'] for c in C for m in c})}: lui da nuovo {st.mean(c['nuovo']['suo'] for c in C):.2f}°, cresciuto {st.mean(c['cresciuto']['suo'] for c in C):.2f}°; posti guadagnati mediana {st.median(g):+g}, media {st.mean(g):+.2f}; meglio {sum(x > 0 for x in g)}, pari {sum(x == 0 for x in g)}, peggio {sum(x < 0 for x in g)}; davanti al pilota {sum(c['nuovo']['suo'] < c['nuovo']['mio'] for c in C)} -> {sum(c['cresciuto']['suo'] < c['cresciuto']['mio'] for c in C)}; non arrivato {sum(c[m]['fin'] is None for c in C for m in c)}; errori {sum(bool(c[m]['err']) for c in C for m in c)}")
    for d, m in sorted({(x["d"], x["modo"]) for x in X}):
        G = [x for x in X if (x["d"], x["modo"]) == (d, m)]; n = len(G); F = [x["t"] for x in G if x["ok"] == 1]
        print(f"{d:g} m, {m}: ti segue fino in fondo {sum(x['ok'] == 1 for x in G)} su {n}, ti perde {sum(x['ok'] == 0 for x in G)}, non finite {sum(x['ok'] is None for x in G)}; durata di chi ce la fa {st.median(F) if F else 0:g} s; distanza massima {st.median(x['dmax'] for x in G):g} m; vela mollata {100 * st.mean(x['ferma'] for x in G):.0f}%; contatti {sum(x['tocchi'] > 0 for x in G)}; errori {sum(bool(x['err']) for x in G)}")
if __name__ == "__main__":
    if "--leggi" in ARG: leggi(ARG[ARG.index("--leggi") + 1:])
    else: corri(*map(int, arg("--semi").split("-")))
