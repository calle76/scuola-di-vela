# Voce 216, passo A (docs/PROPOSTA-VOCE-216.md §3): com'è fatto un contatto. Stessa regata della 210/214 (misura_210.py, copia.py), 6 barche, guida vhsoy (caso 6vhsoy).
# Nella copia del gioco un'aggiunta che LEGGE e basta (criterio A1): a ogni contatto nuovo scrive in R.contLog[...].m216
#   vn  velocità d'avvicinamento lungo la normale d'urto (m/s), dagli spostamenti veri dell'ultimo passo (positiva = si avvicinano)
#   vu  la stessa stimata da velocità e prua (senza scarroccio): controllo di coerenza
#   p0, pm  compenetrazione al primo tocco e massima prima di ogni spinta (m); ang  angolo fra le prue (gradi)
#   gira  cambio netto di prua di chi aveva la precedenza nei 3 s prima (gradi; chi gira e torna dà 0); giro  in quale giro di spinta nasce (0 = dal moto);
#   s114, c114  stato della guida dei rivali al contatto (dal gioco); t05, t2  secondi fino al distacco di 0,5 m e di D_STACCO (2 m); "nuovo" se il contatto rinasce prima (voce 122)
# A1: ogni regata gira anche nella copia SENZA l'aggiunta; "a1" = risultati identici (tutto tranne m216 e msPasso).
#   ceDa  da quanti secondi il colpevole cedeva proprio all'altra barca (cedeDa di cedeAvv1b; null se non le cedeva o se cede con cede214)
# Passo B (§7): --var b1,b2,b3 aggiunge per ogni caso le copie con le varianti (0 = senza), stessi semi; righe con "var".
#   b1: prima del via (leg 0, t < 0) il filtro della previsione di cedeAvv1b passa da 2 a R_ATT = 3 lunghezze (ipotesi nostra)
#   b2: in ARRIVO e ATTESA chi cede usa cede214 (guida vhsoy, lettere hsoy) e frena114 si toglie; b3 = b1 + b2; b4 = b2 solo fino a -60 s (poi frena114)
# Uso: misura_216.py --semi 216001-216010 [--casi 6vhsoy] [--barche deriva,fiocco] [--vento 6,10,14] [--senza-a1] [--var b1,b2,b3] [--prep 180]     lettore: leggi_216.py
import asyncio, importlib.util, json, os, pathlib, shutil, sys
QUI = pathlib.Path(__file__).resolve().parent; ROOT = QUI.parents[1]
sp = importlib.util.spec_from_file_location("m210", ROOT / "sperimentale/voce-210/misura_210.py"); m210 = importlib.util.module_from_spec(sp); sp.loader.exec_module(m210)
arg = m210.arg
J = m210.J
def cj(a, b):
    global J
    assert J.count(a) == 1, (a, J.count(a)); J = J.replace(a, b)
cj("return { zz:", "return { em: Math.round(R.tEm216 || 0), nEm: R.nEm216 || 0, epEm: R.epEm216 || 0, giraEm: R.giraEm216 || 0, fermoEm: Math.round(R.fermoEm216 || 0), maxEm: Math.round(10 * (R.maxEm216 || 0)) / 10, zzPre: (R.zzR || []).filter(z => z[0] < 0).length, m216: (R.contLog || []).map(q => q.m216 ? Object.assign({}, q.m216, { s114: q.s114 || null, c114: q.c114 || null }) : null), zz:")

AGGIUNTA = r"""
  /* voce 216, passo A (solo nella copia per le misure): legge e basta, niente proprieta' sugli oggetti del gioco */
  const P216 = new WeakMap(), M216 = {};
  const r3 = v => v === null || v === undefined ? null : Math.round(v * 1000) / 1000;
  function m216passo(){ if (!TOAST_LOG) return; for (const b of R.boats){ const H = (P216.get(b) || {}).h || []; H.push([R.t, b.S.h]); while (H.length && R.t - H[0][0] > 3.05) H.shift(); P216.set(b, { x: b.S.x, y: b.S.y, t: R.t, h: H }); } }
  function m216nasce(key, A, B, mtv, guilty, giro){
    if (!R.contLog || !R.contLog.length) return; const q = R.contLog[R.contLog.length - 1]; const pa = P216.get(A), pb = P216.get(B); let vn = null;
    if (pa && pb && R.t > pa.t && R.t > pb.t){ const ax = (A.S.x - pa.x) / (R.t - pa.t), ay = (A.S.y - pa.y) / (R.t - pa.t), bx = (B.S.x - pb.x) / (R.t - pb.t), by = (B.S.y - pb.y) / (R.t - pb.t); vn = -((ax - bx) * mtv.nx + (ay - by) * mtv.ny); }
    const d = s => [Math.sin(s.h * D2R) * s.u, -Math.cos(s.h * D2R) * s.u], da = d(A.S), db = d(B.S), vu = -((da[0] - db[0]) * mtv.nx + (da[1] - db[1]) * mtv.ny);
    const dang = (a, b) => Math.abs(((a - b) % 360 + 540) % 360 - 180), row = guilty === A ? B : guilty === B ? A : null;
    const altra = guilty === A ? B : A, ceDa = guilty && guilty.cedeA === altra && guilty.cedeDa != null ? R.t - guilty.cedeDa : null;
    let gira = null; if (row){ const H = (P216.get(row) || {}).h; if (H && H.length) gira = dang(row.S.h, H[0][1]); }
    if (M216[key] && M216[key].t2 === null) M216[key].t2 = "nuovo";
    q.m216 = { vn: r3(vn), vu: r3(vu), p0: r3(mtv.pen), pm: r3(mtv.pen), ang: r3(dang(A.S.h, B.S.h)), gira: r3(gira), giro, ceDa: r3(ceDa), t05: null, t2: null, t0: R.t }; M216[key] = q.m216;
  }
  function m216pen(key, p){ const m = M216[key]; if (m && p > m.pm) m.pm = r3(p); }
  function m216gap(key, gap){ const m = M216[key]; if (!m) return; if (gap >= 0.5 && m.t05 === null) m.t05 = r3(R.t - m.t0); if (gap >= D_STACCO){ m.t2 = r3(R.t - m.t0); delete M216[key]; } }
"""
def aggiungi(d):
    f = d / "js" / "regate.js"; s = f.read_text(encoding="utf8")
    def c(a, b):
        nonlocal s
        if s.count(a) != 1: raise SystemExit(f"aggiunta 216: {s.count(a)} volte: {a[:70]}")
        s = s.replace(a, b)
    c("  function contacts(){\n", AGGIUNTA + "  function contacts(){\n")
    c("if (TOAST_LOG) R.giriSpinta = Math.max(R.giriSpinta || 0, g + 1); }", "if (TOAST_LOG) R.giriSpinta = Math.max(R.giriSpinta || 0, g + 1); } m216passo();")
    c("(R.contColpa = R.contColpa || {})[key] = { g: guilty, r: cc.regola, e140c: !!cc.e140c };", "(R.contColpa = R.contColpa || {})[key] = { g: guilty, r: cc.regola, e140c: !!cc.e140c }; m216nasce(key, A, B, mtv, guilty, g);")
    c("const m = hullOverlap(A.S, B.S); if (m){ spinte++;", "const m = hullOverlap(A.S, B.S); if (m){ m216pen(key, m.pen); spinte++;")
    c("if (gap >= D_STACCO) delete R.contacts[key];", "m216gap(key, gap); if (gap >= D_STACCO) delete R.contacts[key];")
    c("if (d > 8) delete R.contacts[key];", "if (d > 8){ m216gap(key, 99); delete R.contacts[key]; }")
    f.write_text(s, encoding="utf8")

CHIAMA = "(R.t >= 0 && b.fin === null && !b.stacca && b.gCum == null ? cede214 : cedeAvv1b)(b, desired, twd, side, ai)"
EM216 = """  function vel216(S){ const h = S.h * D2R; return [Math.sin(h) * S.u + Math.cos(h) * S.vl, -Math.cos(h) * S.u + Math.sin(h) * S.vl]; } /* voce 216: velocita' vera, scarroccio compreso */
  function em216(b, desired, twd, ai, gm){ /* voce 216 E1: frenata d'emergenza fra due rivali (mai col giocatore) che SI AVVICINANO: contatto previsto entro T_EM s a meno di D_EM lunghezze fra i centri -> vela mollata;
     chi cede a quella barca gira una volta di 40 gradi dalla parte che allontana (prua fissata al primo passo, mai nell'angolo morto). Non durante i giri di penalita', non per chi e' arrivato o fuori tempo */
    const prima = b.em216; b.em216 = false;
    if (b.me || b.fin !== null || b.dnf || b.S.capsized || gm !== null || (R.giri && b.gDebt > 0)){ b.emH216 = null; return desired; }
    const s = b.S, L = LB, T_EM = 3, D_EM = 1.2, V_AVV = 0.2, [vx, vy] = vel216(s);
    const dmin = (o, ux, uy) => { const rx = o.S.x - s.x, ry = o.S.y - s.y, [ox, oy] = vel216(o.S), wx = ox - ux, wy = oy - uy, w2 = wx * wx + wy * wy, r = Math.hypot(rx, ry);
      if (-(rx * wx + ry * wy) / Math.max(r, 0.01) < V_AVV) return Infinity;   /* non si avvicinano (o troppo piano): niente emergenza */
      const t = Math.min(T_EM, -(rx * wx + ry * wy) / w2); return Math.hypot(rx + wx * t, ry + wy * t); };
    let p = null;
    for (const o of R.boats){ if (o === b || o.me || o.fin !== null || o.dnf || o.S.capsized) continue;
      if (Math.hypot(o.S.x - s.x, o.S.y - s.y) > 4 * L) continue;
      if (__SOLO__ && !(b.cedeA === o && Math.abs(norm180(Math.atan2(o.S.x - s.x, -(o.S.y - s.y)) / D2R - s.h)) < 100)) continue;   /* e3/e4: frena solo chi cede, e solo se l'altra gli sta davanti */
      const d = dmin(o, vx, vy); if (d < D_EM * L && (!p || d < p.d)) p = { o, d }; }
    if (!p){ b.emH216 = null; return desired; }
    b.em216 = true; R.nEm216 = (R.nEm216 || 0) + 1; if (!prima) R.epEm216 = (R.epEm216 || 0) + 1;
    if (b.emH216 && b.emH216.o === p.o) return b.emH216.h === null ? desired : b.emH216.h;
    let h = null;
    if (!__SOLO__ && b.cedeA === p.o && s.u > 0.3){   /* chi ha la precedenza (o nessuno dei due cede, o barca quasi ferma) molla solo la vela */
      const ok = x => Math.abs(norm180(x - twd)) >= ai.up, prova = x => { const c = x * D2R; return dmin(p.o, Math.sin(c) * s.u, -Math.cos(c) * s.u); };
      const cand = [s.h + 40, s.h - 40].filter(ok); if (cand.length) h = cand.reduce((m, x) => prova(x) > prova(m) ? x : m);
      R.giraEm216 = (R.giraEm216 || 0) + 1; }
    b.emH216 = { o: p.o, h }; return h === null ? desired : h;
  }
"""

def variante(d, v, caso):
    f = d / "js" / "regate.js"; s = f.read_text(encoding="utf8")
    def c(a, b):
        nonlocal s
        if s.count(a) != 1: raise SystemExit(f"variante {v}: {s.count(a)} volte: {a[:70]}")
        s = s.replace(a, b)
    if v in ("b1", "b3"):
        c("(Math.hypot(rx + wx * t, ry + wy * t) > 2 * L && !(o === b.cedeA && t > 0))", "(Math.hypot(rx + wx * t, ry + wy * t) > (b.leg === 0 && R.t < 0 ? 3 : 2) * L && !(o === b.cedeA && t > 0)) /* voce 216 B1: R_ATT = 3 lunghezze prima del via */")
    if v in ("b2", "b3", "b4", "b4f2d", "b4f2d30"):
        if CHIAMA not in s: s = m210.sys.modules["copia"].v214(s, "vhsoy"); prima = True   # 6q: la funzione cede214 entra, ma si usa solo prima del via
        else: prima = False
        fino = "-60" if v in ("b4", "b4f2d", "b4f2d30") else "0"   # b4: cede214 solo fino a -60 s, poi torna frena114 (15 s per rimettersi al posto prima dell'avvicinamento a -45 s; ipotesi nostra)
        c(CHIAMA, (f"(b.leg === 0 && R.t < {fino} && (st === 'arrivo' || st === 'attesa')" if prima else f"((R.t >= 0 || (b.leg === 0 && R.t < {fino} && (st === 'arrivo' || st === 'attesa')))") + " && b.fin === null && !b.stacca && b.gCum == null ? cede214 : cedeAvv1b)(b, desired, twd, side, ai) /* voce 216 B2/B4 */")
        c('fr = V114S && st === "attesa" && R.t < 0', f'fr = R.t >= {fino} && V114S && st === "attesa" && R.t < 0')   # voce 216 B2: frena114 tolto (b4: solo fino a -60 s)
    if v == "b5":
        c("(Math.hypot(rx + wx * t, ry + wy * t) > 2 * L && !(o === b.cedeA && t > 0))", "(Math.hypot(rx + wx * t, ry + wy * t) > (b.leg === 0 && R.t < 0 ? 4 : 2) * L && !(o === b.cedeA && t > 0)) /* voce 216 B5: 4 lunghezze prima del via */")
    if v in ("e1", "e2", "e3", "e4"):
        c("  function stepAI(b, dt){", EM216.replace("__SOLO__", "true" if v in ("e3", "e4") else "false") + "  function stepAI(b, dt){")   # e3 = solo chi cede, l'altra davanti, senza virata; e4 = e3 + aiuto
        c("    muoviTimone(b.ctl, s, desired, ai, dt);", "    desired = em216(b, desired, twd, ai, gm); /* voce 216 E1 */\n    muoviTimone(b.ctl, s, desired, ai, dt);")
        c("    if (A > 158) sheet = Math.min(sheet, 0.42);", "    if (b.em216) sheet = 1; /* voce 216 E1 */\n    if (A > 158) sheet = Math.min(sheet, 0.42);")
        dopo = "for (let i = 0; i < 3; i++){ fioccoRivale(s, b.ctl, b.info); b.info = passoBarca(s, b.ctl, w, dt / 3); }"
        c(dopo, dopo + " if (b.em216){ R.tEm216 = (R.tEm216 || 0) + dt; if (Math.hypot(s.u, s.vl) < 0.3) R.fermoEm216 = (R.fermoEm216 || 0) + dt; b.emT216 = (b.emT216 || 0) + dt; R.maxEm216 = Math.max(R.maxEm216 || 0, b.emT216);" + (" { const k = Math.exp(-dt / 1); if (s.u > 0) s.u *= k; s.vl *= k; } /* voce 216 E2: aiuto del gioco, oltre la fisica (tau 1 s, ipotesi nostra), anche sullo scarroccio */" if v in ("e2", "e4") else "") + " } else b.emT216 = 0;")
    if v in ("f2d", "b4f2d", "b4f2d30"):   # voce 216 F dopo il via (22 dic): la frenata aiutata solo su frena214, cioe' dopo lo sparo; nell'attesa niente (prima del via peggiorava il Fiocco)
        dopo = "for (let i = 0; i < 3; i++){ fioccoRivale(s, b.ctl, b.info); b.info = passoBarca(s, b.ctl, w, dt / 3); }"
        c(dopo, dopo + " if (!b.me && b.fin === null && R.t >= " + ("30" if v == "b4f2d30" else "0") + " && b.frena214 && s.u > UMIN214){ R.tEm216 = (R.tEm216 || 0) + dt; if (Math.hypot(s.u, s.vl) < 0.3) R.fermoEm216 = (R.fermoEm216 || 0) + dt; const k = Math.exp(-dt / 2); s.u *= k; s.vl *= k; } /* voce 216 F dopo il via */")
    if v in ("f4", "f2"):   # voce 216 F (Ale, 22 dic): nessun innesco nuovo; il gioco rende piu' efficace solo la frenata che il rivale fa gia' (chi cede: frena214 dopo il via, ferma114 nell'attesa). tau 4 s (poco) o 2 s, ipotesi nostre
        tau = v[1:]
        dopo = "for (let i = 0; i < 3; i++){ fioccoRivale(s, b.ctl, b.info); b.info = passoBarca(s, b.ctl, w, dt / 3); }"
        c(dopo, dopo + " if (!b.me && b.fin === null && ((b.frena214 && s.u > UMIN214) || (b.ferma114 && !b.poggia114))){ R.tEm216 = (R.tEm216 || 0) + dt; if (Math.hypot(s.u, s.vl) < 0.3) R.fermoEm216 = (R.fermoEm216 || 0) + dt; const k = Math.exp(-dt / " + tau + "); if (s.u > 0) s.u *= k; s.vl *= k; } /* voce 216 F: frenata aiutata */")
    f.write_text(s, encoding="utf8")

async def corri(a, z):
    from playwright.async_api import async_playwright
    venti = [int(v) for v in arg("--vento", "6,10,14").split(",")]; barche = arg("--barche", "deriva,fiocco").split(","); casi = arg("--casi", "6vhsoy").split(",")
    a1 = "--senza-a1" not in sys.argv; D = {}
    VAR = ([] if "--senza-zero" in sys.argv else ["0"]) + [v for v in (arg("--var") or "").split(",") if v]   # --senza-zero: il riferimento c'e' gia' (regate deterministiche)
    casi = [k + ("" if v == "0" else ":" + v) for k in casi for v in VAR]
    for k in casi:
        base, _, v = k.partition(":"); D[k] = m210.fai(base); aggiungi(D[k])
        if v: variante(D[k], v, base)
        if a1: D[k + "-"] = m210.fai(base); (variante(D[k + "-"], v, base) if v else None)
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for s in range(a, z + 1):
            for w in venti:
                for b in barche:
                    for k in casi:
                        U = {}
                        for kk in [k, k + "-"] if a1 else [k]:
                            q = await br.new_page(viewport={"width": 1360, "height": 650}); errs = []; q.on("pageerror", lambda e: errs.append(str(e))); q.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
                            await q.goto((D[kk] / "index.html").as_uri() + "#collaudo"); await q.wait_for_timeout(150)
                            U[kk] = (await q.evaluate(J, [s, w, b == "fiocco", False, False, True, False]), errs); await q.close()
                        r, errs = U[k]; assert r["n"] == m210.pezzi(k.partition(":")[0])[0] - 1
                        uguale = None
                        if a1: x, y = ({i: v for i, v in U[kk][0].items() if i not in ("m216", "msPasso")} for kk in (k, k + "-")); uguale = x == y
                        assert len(r["m216"]) == len(r["cc"]) or not r["cc"], ("m216 e cc", len(r["m216"]), len(r["cc"]))
                        print(json.dumps({"seme": s, "tws": w, "barca": b, "caso": k.partition(":")[0], "var": k.partition(":")[2] or "0", "a1": uguale, **{c: r.get(c) for c in ("em", "nEm", "epEm", "giraEm", "fermoEm", "maxEm", "zz", "zzPre", "taglio", "anticipo", "ferme", "sc", "fin", "mioT", "miaColpa", "boeMale")}, "cc": r["cc"], "m216": [{i: v for i, v in m.items() if i != "t0"} if m else None for m in r["m216"]],
                                          "n": r["n"], "arr": r["arr"], "errori": errs[:2]}), flush=True)
        await br.close()
    for d in D.values(): shutil.rmtree(d)
if __name__ == "__main__":
    asyncio.run(corri(*(int(x) for x in arg("--semi").split("-"))))
