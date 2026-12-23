# Voce 218, §9.5 (idea di Ale) e §9.3: si corre la regata; a ogni contatto fra rivali dopo 30 s dal via si torna ANTICIPO s prima (stato intero salvato, motore vero) e si cambia
# la mossa di UNA barca sola (prua fissa per TIENI s, o frenata). Risolto = quel contatto sparisce e nella finestra (fino a DOPO s dopo il contatto) non c'e' nessuna coppia nuova.
# Controllo: senza mossa la finestra rifatta deve dare lo stesso contatto allo stesso istante («replica»). La regata poi prosegue da dov'era.
# Uso: indietro.py --semi A-B [--vento 6,10,14] [--var sr] [--patch p.patch] [--max 12]     lettura: indietro.py --leggi file...
import asyncio, collections as C, json, os, re, shutil, sys
A = sys.argv[1:]
def arg(n, d=None): return A[A.index(n) + 1] if n in A else d
if __name__ == "__main__" and "--leggi" in A:
    X = [json.loads(l) for f in A[A.index("--leggi") + 1:] for l in open(f, encoding="utf8") if l.startswith("{")]; Y = [c for x in X for c in x["contatti"]]
    print(f"regate {len(X)}, contatti provati {len(Y)}, errori {sum(bool(x['errori']) for x in X)}, replica identica {sum(c['replica'] for c in Y)} su {len(Y)}")
    Y = [c for c in Y if c["replica"]]
    for nome, f in (("tutti", lambda c: True), ("boa (40 m)", lambda c: c["dm"] <= 40), ("altrove", lambda c: c["dm"] > 40)):
        Z = [c for c in Y if f(c)]
        if not Z: continue
        print(f"{nome}: {len(Z)}")
        for ant in sorted({p[0] for c in Z for p in c["prove"]}):
            for chi in ("colpevole", "altra", "una delle due"):
                ok = [min((abs(p[3]) for p in c["prove"] if p[0] == ant and p[5] and (chi == "una delle due" or p[1] == chi)), default=None) for c in Z]; n = sum(o is not None for o in ok)
                print(f"   {ant:4.0f} s prima, {chi:14}: risolti {n} su {len(Z)} ({100 * n / len(Z):.0f}%)")
        P = [p for c in Z for p in c["prove"]]; print("   per mossa, risolti %:", {str(k): round(100 * sum(p[5] for p in P if (p[1], p[2]) == k) / sum((p[1], p[2]) == k for p in P)) for k in sorted({(p[1], p[2]) for p in P}, key=str)})
        print(f"   prove che creano coppie nuove: {100 * sum(p[4] > 0 for p in P) / len(P):.0f}%")
    m = sorted(x["msSalva"] for x in X); r = sorted(x["msPasso"] for x in X); print(f"salvare lo stato: mediana {m[len(m) // 2]:.1f} ms; un passo {r[len(r) // 2]:.2f} ms"); sys.exit()
import misura_218 as Q
from playwright.async_api import async_playwright
def nomi(d):
    N = set()
    for f in (d / "js").glob("*.js"):
        if "suoni" in f.name: continue
        for l in f.read_text(encoding="utf8").splitlines():
            m = re.match(r"  (let|const|var) (.*)", l)
            if m: N |= set(re.findall(r"(?:^|, |; let |; const )([A-Za-z_$][\w$]*)(?= = |,|;)", m[2]))
    return sorted(N)
JS = r"""([seme, tws, nomi, MAX, FINE]) => { const sv = __sv, dt = 1 / 60; sv.fast(0); sv.lungo = true; window.confirm = () => true; window.__rs = 0;
  Math.random = () => { window.__rs = window.__rs + 0x6D2B79F5 | 0; const s = window.__rs; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const cd = document.getElementById('cdSel'); cd.value = '180'; cd.dispatchEvent(new Event('change'));
  window.__rs = seme * 1013 + 5; allSel.tri = false; allSel.giri = false; allSel.sei = true; allSel.n = '24'; allSel.guida = 'tutte'; allSel.chi = []; allFio = true; allen = allNuovo(); Object.assign(allen.regate[0], { v214: true, tri: false, giri: false, tws, wind: (seme % 8) * 45 });
  window.__rs = seme * 7919 + tws; sv.simTime = 0; openItem(["r", "a"]); const R0 = R, me = R.boats[0];
  const leggi = n => { try { return (0, eval)(n); } catch { return leggi; } }, val = nomi.filter(n => { const v = leggi(n); return v !== leggi && typeof v !== 'function'; });
  const get = (0, eval)('(() => [' + val.join(',') + '])'), lets = val.filter(n => { try { (0, eval)(n + ' = ' + n); return true; } catch { return false; } }), li = lets.map(n => val.indexOf(n)), set = (0, eval)('(v => { ' + lets.map((n, i) => n + ' = v[' + i + '];').join('') + ' })');
  const salta = o => o instanceof Node || o instanceof Window || (typeof o.getContext === 'function') || Object.prototype.toString.call(o).match(/Canvas|Audio|Storage|Location|Navigator|Generator|Promise|Observer|Path2D|Image|Screen/);
  const fissi = new Set();   /* tabelle grandi mai cambiate: riconosciute dal nome */
  val.forEach((n, i) => { if (/^(ROT_|LEZ|SUONI|RIVALI|CAMPANE|FR_TAB|QUIZ|GLOSS)/.test(n)) fissi.add(get()[i]); });
  const foto = () => { const V = get(), M = new Map(), pila = V.filter(v => v && typeof v === 'object');
    while (pila.length){ const o = pila.pop(); if (M.has(o) || fissi.has(o) || salta(o)) continue; let c, figli;
      if (Array.isArray(o)){ c = o.slice(); figli = c; } else if (o instanceof Map){ c = [...o]; figli = c.flat(); } else if (o instanceof Set){ c = [...o]; figli = c; } else if (ArrayBuffer.isView(o)){ c = o.slice ? o.slice() : null; figli = []; } else { c = Object.assign({}, o); figli = Object.values(c); }
      M.set(o, c); for (const f of figli) if (f && typeof f === 'object' && !M.has(f)) pila.push(f); }
    return { V, M, rs: window.__rs, t: R.t }; };
  const torna = F => { for (const [o, c] of F.M){ if (Array.isArray(o)){ o.length = c.length; for (let i = 0; i < c.length; i++) o[i] = c[i]; } else if (o instanceof Map){ o.clear(); for (const [a, b] of c) o.set(a, b); } else if (o instanceof Set){ o.clear(); for (const a of c) o.add(a); } else if (ArrayBuffer.isView(o)){ if (c) o.set(c); }
      else { for (const k of Object.keys(o)) if (!(k in c)) delete o[k]; Object.assign(o, c); } } set(li.map(i => F.V[i])); window.__rs = F.rs; };
  const passo = () => { if (me.fin === null && !me.dnf) sv.pilota(dt); sv.run(dt, 1); };
  const riv = q => q.i > 0 && q.j > 0, ch = q => q.i + '-' + q.j;
  const FOTO = [], out = [], ANT = [15, 10, 6], TIENI = 5, DOPO = 8; let passi = 0, visti = 0, msS = 0, nS = 0, msP = 0;
  while (R.t < FINE && out.length < MAX && R.boats.some(b => b.fin === null && !b.dnf)){
    if (R.t > 10 && passi % 60 === 0){ const t0 = performance.now(); FOTO.push(foto()); msS += performance.now() - t0; nS++; if (FOTO.length > 17) FOTO.shift(); }
    const t1 = performance.now(); passo(); msP += performance.now() - t1; passi++;
    const L = R.contLog || [];
    while (visti < L.length){ const q = L[visti++]; if (!riv(q) || q.t < 30 || out.length >= MAX || !FOTO.length) continue;
      const qui = foto(), k0 = ch(q), tC = q.t, prove = []; let replica = null;
      const corri = (F, mossa) => { torna(F); const n0 = (R.contLog || []).length; if (mossa) mossa(); while (R.t < tC + DOPO) passo(); return (R.contLog || []).slice(n0).filter(riv).map(c => [ch(c), c.t]); };
      for (const an of ANT){ const F = FOTO.reduce((m, f) => Math.abs(tC - f.t - an) < Math.abs(tC - m.t - an) ? f : m); if (Math.abs(tC - F.t - an) > 1.1) continue;
        const base = corri(F, null), ident = base.some(c => c[0] === k0 && Math.abs(c[1] - tC) < 1e-6); if (replica === null || !ident) replica = ident; if (!ident) break; const B0 = new Set(base.map(c => c[0]));
        for (const [chi, i] of [['colpevole', q.g], ['altra', q.g === q.i ? q.j : q.i]]) for (const m of [-40, -20, 20, 40, 'frena']){
          const r = corri(F, () => { const b = R.boats[i]; b.f218 = { h: norm360(b.S.h + (m === 'frena' ? 0 : m)), fr: m === 'frena', fino: R.t + TIENI }; }), nuove = r.filter(c => !B0.has(c[0])).length;
          prove.push([an, chi, m, m === 'frena' ? 0 : m, nuove, !r.some(c => c[0] === k0) && nuove === 0]); } }
      torna(qui); out.push({ t: +tC.toFixed(1), i: q.i, j: q.j, r: q.r, leg: Math.max(R.boats[q.i].leg, R.boats[q.j].leg), dm: Math.round(Math.min(999, q.dm)), replica, prove }); } }
  const Fz = foto(); return { fino: +R.t.toFixed(0), oggetti: Fz.M.size, contatti: out, tot: (R.contLog || []).filter(riv).length, msSalva: msS / nS, msPasso: msP / passi, nomi: val.length }; }"""
async def main():
    a, z = map(int, arg("--semi").split("-")); d = Q.copia(arg("--var", "sr")); f = d / "js/regate.js"; s = f.read_text(encoding="utf8")
    k = "    if (R.fiocco && hold && pre && R.t < 0"; assert s.count(k) == 1
    f.write_text(s.replace(k, "    if (b.f218 && R.t < b.f218.fino){ desired = b.f218.h; b.frena214 = b.f218.fr; b.nd214 = desired; } /* prova 218: mossa imposta */\n" + k), encoding="utf8"); N = nomi(d)
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for w in map(int, arg("--vento", "6,10,14").split(",")):
                errs = []; q = await br.new_page(viewport={"width": 1360, "height": 650}); q.on("pageerror", lambda e: errs.append(str(e)))
                await q.goto((d / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(150)
                r = await q.evaluate(JS, [s, w, N, int(arg("--max", "12")), float(arg("--fine", "3600"))]); await q.close(); print(json.dumps({"seme": s, "tws": w, **r, "errori": errs[:2]}), flush=True)
        await br.close()
    shutil.rmtree(d)
if __name__ == "__main__": asyncio.run(main())
