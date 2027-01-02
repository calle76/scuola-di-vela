# La protesta (voce 223, js/protesta.js, 1.4.89; docs/PROPOSTA-VOCE-223.md §4). Criteri e soglie della proposta, scritti prima del codice.
#  R1 spenta, il gioco e' identico alla versione prima (RIF): firma al cm di 20 regate intere a semi fissi, Deriva e Fiocco, 6 barche; metro: con un altro seme la firma cambia. In Firefox solo riportato
#  R2 scene costruite, 20 piccoli spostamenti ciascuna (fino a 0,3 m e 1 grado): che fatto nasce e di chi e' il torto. Il Caso 88 (chi ha torto si scansa all'ultimo) per il regolamento e' un torto,
#     ma la definizione «stretta» non lo vede: qui si controlla che il gioco taccia, ed e' una lacuna dichiarata, non un accordo col regolamento
#  R3 gli incroci del gioco sono gli stessi dello strumento indipendente (sperimentale/voce-223/conta_incroci.py). R3a: regate col pilota, tracce date a tutti e due; R3b: registrazioni vere (non su GitHub: sono fuori da git)
#  R5 ogni fatto finisce, mai due penalita' per lo stesso: 3 scelte x (torto, ragione) x (punti, giri) x (contatto, incrocio), coi tasti veri, piu' le regate di R3a
#  R6 riquadro in acqua (nome piu' lungo, col debito di giri aperto) e finestra dell'allenamento a 1360x650: 0 pixel di eccesso, pagina senza #collaudo per la finestra
#  R7 difetti trovati dal revisore il 27 dic: contatti con torti diversi entro 10 s, strisciata lunga, coda, scadenza, testi e semaforo uguali chiunque abbia torto, arrivo con la scelta aperta, rivale che gira per motivi suoi
# Uso: python tests/collaudo_protesta.py [R1 R2 R3a R3b R5 R6 R7]   (BROWSER=firefox per Firefox; senza argomenti tutte tranne R3b)
import asyncio, json, math, os, pathlib, subprocess, sys, tempfile
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "sperimentale" / "voce-223"))
import conta_incroci as CI
from multiprocessing import Pool
BR, RIF = os.environ.get("BROWSER", "chromium"), "v1.5.17"   # 2 gen 2027: i rivali del Fiocco virano con poco vento (voce 232), cambia apposta; prima v1.5.6, 31 dic 2026: il freno del Fiocco in virata (acquaLat, 1.5.6) cambia apposta le regate del Fiocco; con acquaLat = 0 la 1.5.12 e' identica alla v1.4.88, 20 su 20. Prima v1.4.88
PARTI = ("R1", "R2", "R3a", "R3b", "R5", "R6", "R7"); SOLO = [a for a in sys.argv[1:] if a in PARTI] or [p for p in PARTI if p != "R3b"]
SEMI = range(7300, 7300 + int(os.environ.get("REGATE", "6")))   # R3a: quante regate (40 nel giro di misura)
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
if "--semi" in sys.argv: SOLO = ["R3a"]; a, z = map(int, sys.argv[sys.argv.index("--semi") + 1].split("-")); SEMI = range(a, z + 1)   # giro «Misura» su GitHub
fail, fatti = [], 0
def chk(ok, testo):
    global fatti; fatti += 1; print(("ok      " if ok else "FALLITO ") + testo, flush=True)
    if not ok: fail.append(testo)
APRI = """([fio, n, giri, seme, prot, guida]) => { const sv = __sv; sv.fast(0); sv.misti = 'principianti'; __seed(seme + 77); rivaleTr(RIVALI_ZONALE[0][0]); rivaleTr(RIVALI_NAZIONALE[0][0]);
  __seed(seme); allApri(fio); document.getElementById('torDlg').close(); allSel.tri = seme % 2 === 0; allSel.giri = giri; allSel.n = String(n); allSel.sei = n >= 6; if ('guida' in allSel) allSel.guida = guida || 'tutte'; if (prot !== null) allSel.prot = prot ? 'si' : 'no';
  allen = allNuovo(); allMostra(); document.getElementById('torDlg').close(); __seed(seme * 7 + 1); openItem(['r', 'a']); if (briefing) hideBrief(); return R.boats.length; }"""
CORRI = """(traccia) => { const sv = __sv, dt = 1 / 60, me = R.boats[0], righe = [], altri = []; let k = 0; const ct = {}; const nomi = b => b.me ? 'Tu' : COLORI_BARCA[R.boats.indexOf(b) - 1];
  while ((traccia ? me.fin === null && !me.dnf : R.boats.some(b => b.fin === null && !b.dnf)) && k++ < 60 * 1500){ if (me.fin === null) sv.pilota(dt); sv.run(dt, 1);
    if (traccia){ const f = protAperta(); if (f && f.fino !== null && f.fino - R.t < 8 && !f.provato){ f.provato = true; const q = ["p", "g", ""][Math.floor(f.t * 10) % 3]; if (q) dispatchEvent(new KeyboardEvent("keydown", { key: q })); } }
    if (traccia && k % 6 === 0) for (const b of R.boats){ if (b.cedeA && !b.cedeA.me) altri.push([R.t, nomi(b)]); const tw = norm180(windOf(b) - b.S.h), c = [b.S.x, b.S.y, b.S.h, b.S.u * KN];
      righe.push(b.me ? `S ${R.t} ${c.join(' ')} 0 ${tw} 10 0 10 0 0 ${b.S.capsized ? 'SC' : 'BS'}` : `B ${R.t} ${nomi(b)} ${c.join(' ')} ${tw} ${b.leg} ${b.fin !== null ? 'arr' : b.dnf ? 'dnf' : b.ocs ? 'ocs' : b.S.capsized ? 'scuf' : '-'}`); }
    for (const q in R.contacts) if (ct[q] !== R.contacts[q]){ ct[q] = R.contacts[q]; const [i, j] = q.split('-'); righe.push(`E ${R.t} contatto_barche ${nomi(R.boats[i])} ${nomi(R.boats[j])}`); } }
  return { altri, righe: righe.join("\\n"), firma: R.boats.map(b => [b.fin, b.pp || 0, !!b.dnf, !!b.dsq, b.gFatti || 0, Math.round(b.S.x * 100), Math.round(b.S.y * 100)].join(',')).join('|'), inv: (R.inv || []).slice(0, 3), pp: me.pp || 0, need: R.need, dsq: !!me.dsq, fin: me.fin,
    boe: R.marks.map(m => [m.x, m.y]), pen: R.penList, log: R.prot ? R.prot.log : null, fatti: R.prot ? R.prot.fatti.map(f => ({ t: f.t, tipo: f.tipo, con: nomi(f.con), torto: f.torto, scelta: f.scelta, regola: f.regola, gpp: f.gu.pp || 0 })) : [] }; }"""
# apertura e corsa in un evaluate solo (28 dic 2026): fra due evaluate la pagina disegna qualche fotogramma e pesca numeri a caso, quanti dipende dal computer
INSIEME = "([a, traccia]) => { (" + APRI + ")(a); return (" + CORRI + ")(traccia); }"
# due barche mosse a mano (niente motore): la giuria e la protesta leggono solo posizioni, prue e velocita'. Coordinate nel vento: x a dritta, y verso il vento; prue rispetto al vento
SCENA = """([Pf, Df, durata, boa, chiave, dopo]) => { const dt = 1 / 60, me = R.boats[0], D = R.boats[1];
  R.boats.forEach((b, i) => { if (i > 1){ b.dnf = true; b.S.x = 5000 + 50 * i; b.S.y = 5000; } });
  R.t = 60; R.phase = 'race'; R.contacts = {}; R.contColpa = {}; R.prec = {}; R.fermi = null; me.leg = D.leg = 1; me.ocs = D.ocs = false; R.sem = null;
  R.marks.forEach(m => { m.x = 9000; m.y = 9000; }); if (boa){ R.marks[0].x = boa[0]; R.marks[0].y = boa[1]; }
  const pos = (f, S) => { S.capsized = false; };
  for (const b of [me, D]){ b.S.capsized = false; b.virando = false; b.sgV = undefined; b.storiaH = []; b.storiaS = []; b.tkP = undefined; b.virP = undefined; }
  if (Df.motivo) new Function("D", "R", Df.motivo)(D, R); else { D.cedeA = null; D.stacca = null; D.gDebt = 0; }
  const passo = (b, F, t) => { let q = F[0]; for (const x of F) if (x[0] <= t) q = x; const g = F.indexOf(q), pr = g ? F[g - 1][1] : q[1], k = Math.min(1, (t - q[0]) / (q[2] || 0.6)); b.S.h = norm360(pr + (q[1] - pr) * (g ? k : 1)); b.S.u = 3; };
  me.S.x = Pf.x; me.S.y = Pf.y; D.S.x = Df.x; D.S.y = Df.y; let premuto = false;
  for (let t = 0; t < durata; t += dt){ R.t += dt; for (const [b, F] of [[me, Pf], [D, Df]]){ passo(b, F.h, t); const h = b.S.h * D2R; b.S.x += Math.sin(h) * b.S.u * dt; b.S.y -= Math.cos(h) * b.S.u * dt; }
    aggiornaVirate(); aggiornaPrecedenze(); contacts(); protAggiorna(); if (chiave && !premuto && protAperta() && protAperta().fino !== null){ premuto = true; dispatchEvent(new KeyboardEvent('keydown', { key: chiave })); } }
  const prima = { pp: me.pp || 0, need: R.need, dsq: !!me.dsq, dpp: D.pp || 0, dg: D.gDebt || 0 };
  if (dopo){ R.done = R.need; me.fin = R.t; protArrivo(); protArrivo(); }
  return { fatti: R.prot.fatti.map(f => [f.tipo, f.torto, f.regola, f.scelta]), coda: R.prot.coda.length, prima, dsq: !!me.dsq, pp: me.pp || 0, dpp: D.pp || 0, dg: D.gDebt || 0, pen: R.penList }; }"""
def barca(h, incrocio, t0, giri=()):
    """prua h (vento da nord), passa per l'incrocio a t0 se va dritta; giri = [(t, prua nuova, secondi)]"""
    r = math.radians(h); return dict(x=incrocio[0] - math.sin(r) * 3 * t0, y=incrocio[1] + math.cos(r) * 3 * t0, h=[[0, h, 0]] + [list(g) for g in giri])
O = (0, -9000)   # lontano dalla linea
MOTIVI = {"sconta i suoi giri": "D.gDebt = 2", "cede a un'altra barca": "D.cedeA = R.boats[2]", "si stacca da un contatto": "D.stacca = { o: R.boats[2], fino: 1e9 }"}
def scene(d, a):
    X = (O[0] + d[0], O[1] + d[1]); P = lambda **k: barca(45 + a, X, 12, k.get("g", ())); D = lambda **k: barca(315, O, k.get("t", 12), k.get("g", ()))
    return {
        "Caso 50, si sarebbero toccate e D poggia di 40 gradi": (P(), D(g=[(9.2, 275, .8)]), 22, None, [["incrocio", True, 10]]),
        "Caso 50, P passa libera davanti e D poggia lo stesso": (P(), D(t=15.5, g=[(12.5, 275, .8)]), 24, None, []),
        "nessuna gira e P passa libera": (P(), D(t=15.5), 24, None, []),
        "Caso 88, P si scansa all'ultimo (lacuna dichiarata: il gioco tace)": (P(g=[(9.2, 95, .8)]), D(), 22, None, []),
        "stesse mure (regola 11), D orza": (barca(315 + a, X, 12), barca(335, O, 12, [(9.5, 295, .8)]), 11.4, None, []),
        "regola 15, D ha appena virato": (P(), dict(barca(315, O, 12), h=[[0, 315, 0]], prima=1), 22, None, None),
        "vicino a una boa (regola 18)": (P(), D(g=[(9.2, 275, .8)]), 22, [O[0] + 8, O[1] + 8], []),
        "contatto, P mure a sinistra": (P(), D(), 14, None, [["contatto", True, 10]]),
        "contatto, il rivale mure a sinistra": (barca(315, O, 12), barca(45 + a, X, 12), 14, None, [["contatto", False, 10]]),
    }
async def pagina(b, base, seme=True):
    ctx = await b.new_context(viewport={"width": 1360, "height": 650}); await ctx.add_init_script(SEME) if seme else None
    pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); await pg.goto(base); await pg.wait_for_timeout(300); return ctx, pg, errs
R7 = """(giri) => { const me = R.boats[0], D = R.boats[1], E = R.boats[2], out = {}, U = [];
  const nuovo = () => { R.prot = protNuovo(); R.boats.forEach(b => { b.pp = 0; b.gDebt = 0; b.fin = null; b.dnf = false; b.dsq = false; b.dsqProt = false; }); R.need = R.done = R.base = 0; R.penList = []; R.t = 100; R.phase = 'race'; };
  const F = (con, torto) => protFatto({ tipo: 'contatto', con, torto, gu: torto ? me : con, why: 'x', regola: 10 }), avanza = s => { for (let k = 0; k < s * 60; k++){ R.t += 1 / 60; protAggiorna(); } }, tasto = k => dispatchEvent(new KeyboardEvent('keydown', { key: k }));
  const st = () => ({ n: R.prot.fatti.length, scelte: R.prot.fatti.map(f => f.scelta), io: giri ? R.need / 2 : me.pp, lei: giri ? D.gDebt / 2 : D.pp, dsq: !!me.dsq });
  nuovo(); F(D, false); avanza(1); tasto('p'); avanza(4); F(D, true); avanza(1); tasto('g'); out.torti_diversi = st();
  nuovo(); F(D, true); avanza(5); F(D, false); avanza(.1); tasto('g'); avanza(.1); const c = R.prot.coda[0]; out.coda_resta = Math.round(c.fino - R.t); tasto('p'); out.torti_diversi2 = st();
  nuovo(); for (let i = 0; i < 5; i++){ F(D, true); avanza(.1); tasto('g'); avanza(8.9); } out.strisciata = st();
  nuovo(); F(D, true); avanza(9.8); out.prima = R.prot.coda.length; avanza(.4); out.scaduta = [R.prot.coda.length, R.prot.fatti[0].scelta, me.fin];
  const T0 = toast; D.S.x = me.S.x + 5; D.S.y = me.S.y; D.S.capsized = me.S.capsized = false; nuovo(); R.semUntil = 1e9; semaforo(); out.semVivo = R.sem !== null; for (const t of [true, false]){ nuovo(); const m = []; toast = x => m.push(x); F(D, t); avanza(.1); semaforo(); out.semSpento = R.sem === null && out.semSpento !== false; U.push(JSON.stringify([m, protRighe(), R.sem])); } toast = T0; out.uguali = U[0] === U[1] && U[0].length > 40; out.testo = U[0].slice(0, 200);
  nuovo(); D.fin = 90; F(D, false); avanza(.1); tasto('p'); out.arrivata = [D.pp, D.gDebt, !!D.dsq];
  return out; }"""
ARRIVO = """(tasto) => { const me = R.boats[0], D = R.boats[1]; let k = 0; while (R.t < 20 && k++ < 15000){ __sv.pilota(1 / 60); __sv.run(1 / 60, 1); } R.prot = protNuovo(); R.need = R.done = 0; me.pp = 0; me.ocs = false;
  protFatto({ tipo: 'contatto', con: D, torto: true, gu: me, why: 'x', regola: 10 }); __sv.run(1 / 60, 60); me.leg = 9; me.fin = R.t; __sv.run(1 / 60, 60); const a = R.phase, d = !!me.dsq; if (tasto) dispatchEvent(new KeyboardEvent('keydown', { key: tasto })); __sv.run(1 / 60, 60); const b = R.phase; __sv.run(1 / 60, 60 * 9);
  return { dopo1s: a, dsq1s: d, dopo2s: b, fine: R.phase, dsq: !!me.dsq, pp: me.pp || 0, pen: R.penList.filter(x => /hai accettato la penalità|non hai fatto niente/.test(x)).length }; }"""
async def scena(b, base, giri, sc, chiave=None, dopo=False):
    ctx, pg, e = await pagina(b, base + "#collaudo"); await pg.evaluate(APRI, [True, 6, giri, 7001, True, "tutte"]); await pg.evaluate("() => { env.twd = 0; setGusts(0); shiftSt = null; shiftDeg = 0; }")
    out = []
    for s in sc: await pg.evaluate("() => { R.prot = protNuovo(); R.boats.forEach(b => { b.pp = 0; b.gDebt = 0; b.fin = null; b.dnf = false; b.dsq = false; b.dsqProt = false; }); R.need = R.done = R.base = 0; R.penList = []; }"); out.append(await pg.evaluate(SCENA, [s[0], s[1], s[2], s[3], chiave, dopo]))
    await ctx.close(); return out, e
async def main():
    base = (ROOT / "index.html").as_uri()
    async with async_playwright() as p:
        b = await getattr(p, BR).launch()
        if "R1" in SOLO:
            d = pathlib.Path(tempfile.mkdtemp(prefix="v1488_")); subprocess.run(f"git -C {ROOT} archive {RIF} index.html js | tar -x -C {d}", shell=True, check=True); ug = 0; er = []; f0 = None; div = 0
            for i in range(20):
                q = []
                for u, pr in (((d / "index.html").as_uri(), None), (base, False)):
                    ctx, pg, e = await pagina(b, u + "#collaudo"); q.append((await pg.evaluate(INSIEME, [[i % 2 == 1, 6, i % 4 > 1, 7100 + i, pr, "tutte"], False]))["firma"]); er += e; await ctx.close()
                ug += q[0] == q[1]; div += f0 is not None and f0 != q[1]; f0 = q[1]
                if q[0] != q[1]: print("   diversa", 7100 + i, flush=True)
            t = f"R1 protesta spenta, regate uguali alla {RIF}: {ug} su 20; metro: firme diverse da quella prima {div} su 19; errori {er[:1]}"
            chk(ug == 20 and div == 19 and not er, t) if BR == "chromium" else (chk(not er and div == 19, "R1 metro ed errori"), print("RIPORTATO (firefox)", t))
        if "R2" in SOLO:
            sp = [((round(.3 * math.cos(k * 2.4), 2), round(.3 * math.sin(k * 2.4), 2)), round(math.sin(k * 1.7), 2)) for k in range(20)]; nomi = list(scene((0, 0), 0))
            for n in nomi:
                L = [scene(*s)[n] for s in sp]; vuole = L[0][4]
                if vuole is None:   # regola 15: D arriva mure a sinistra e vira 3 s prima; poi poggia come nel Caso 50
                    vuole = []; L = [(x[0], dict(x=O[0] + 3 * 3 * math.sin(math.radians(45)) - 3 * 9 * math.sin(math.radians(45)), y=O[1] + 3 * 12 * math.cos(math.radians(45)), h=[[0, 45, 0], [8, 315, 1.2], [9.6, 275, .8]]), 22, None) for x in L]
                r, e = await scena(b, base, False, L); ok = sum([y[:3] for y in x["fatti"]] == vuole for x in r); altri = [x["fatti"] for x in r if [y[:3] for y in x["fatti"]] != vuole][:2]
                chk(ok == 20 and not e, f"R2 {n}: {ok} su 20 {altri or ''} {e[:1] or ''}")
        if "R5" in SOLO:
            S = scene((0, 0), 0); tipi = {"contatto, torto mio": "contatto, P mure a sinistra", "contatto, torto suo": "contatto, il rivale mure a sinistra", "incrocio, torto mio": "Caso 50, si sarebbero toccate e D poggia di 40 gradi"}
            for giri in (False, True):
                for nome, k in tipi.items():
                    for tasto, sc in (("p", "protesta"), ("g", "accetta"), (None, "niente")):
                        s = S[k]; r, e = await scena(b, base, giri, [(s[0], s[1], s[2] + 14, s[3])], tasto, True); x = r[0]; mio = "mio" in nome
                        if nome.startswith("incrocio") and tasto == "p": sc = "niente"   # P non vale su un incrocio: ha gia' protestato lei
                        att = dict(dsq=mio and sc != "accetta", io=1 if sc == "accetta" else 0, lei=1 if (not mio and sc == "protesta") else 0)
                        io = x["prima"]["need"] / 2 if giri else x["pp"]; lei = x["dg"] / 2 if giri else x["dpp"]
                        ok = len(x["fatti"]) == 1 and x["fatti"][0][0] == nome.split(",")[0] and x["fatti"][0][3] == sc and x["coda"] == 0 and x["dsq"] == att["dsq"] and io == att["io"] and lei == att["lei"] and len(x["pen"]) == 1 and not e
                        chk(ok, f"R5 {'giri' if giri else 'punti'}, {nome}, tasto {tasto}: {x['fatti']} squalifica {x['dsq']}, penalita' mie {io:g} sue {lei:g} | {x['pen'][0] if x['pen'] else 'NESSUNA RIGA'} {e[:1] or ''}")
        if "R7" in SOLO:
            for giri in (False, True):
                ctx, pg, e = await pagina(b, base + "#collaudo"); await pg.evaluate(APRI, [True, 6, giri, 7001, True, "tutte"]); r = await pg.evaluate(R7, giri); await ctx.close(); g = "giri" if giri else "punti"
                chk(r["torti_diversi"] == dict(n=2, scelte=["protesta", "accetta"], io=1, lei=1, dsq=False) and r["torti_diversi2"] == dict(n=2, scelte=["accetta", "protesta"], io=1, lei=1, dsq=False), f"R7 {g}, torti diversi entro 10 s, due fatti: {r['torti_diversi']} {r['torti_diversi2']}")
                chk(r["coda_resta"] == 10 and r["strisciata"]["n"] == r["strisciata"]["io"] == 3, f"R7 {g}, chi e' in coda ha i suoi 10 s ({r['coda_resta']}); 5 tocchi in 36 s: {r['strisciata']['n']} fatti")
                chk(r["prima"] == 1 and r["scaduta"] == [0, "niente", None], f"R7 {g}, la scelta scade a 10 s, prima dell'arrivo: {r['prima']} {r['scaduta']}")
                chk(r["uguali"] and r["semVivo"] and r["semSpento"], f"R7 {g}, messaggio e riquadro uguali chiunque abbia torto, semaforo acceso prima ({r['semVivo']}) e spento durante ({r['semSpento']}): {r['testo']}")
                chk(r["arrivata"] == ([0, 0, True] if giri else [1, 0, False]) and not e, f"R7 {g}, rivale gia' arrivata: {r['arrivata']} {e[:1] or ''}")
            for tasto in ("g", None):
                ctx, pg, e = await pagina(b, base + "#collaudo"); await pg.evaluate(APRI, [True, 6, False, 7001, True, "tutte"]); r = await pg.evaluate(ARRIVO, tasto); await ctx.close()
                chk(r["dopo1s"] == "race" and not r["dsq1s"] and r["dopo2s"] == ("done" if tasto else "race") and r["fine"] == "done" and r["dsq"] == (not tasto) and r["pp"] == (1 if tasto else 0) and r["pen"] == 1 and not e, f"R7 arrivo con la scelta aperta, tasto {tasto}: {r} {e[:1] or ''}")
            S = scene((0, 0), 0)["Caso 50, si sarebbero toccate e D poggia di 40 gradi"]
            for nome, js in MOTIVI.items():
                x, e = await scena(b, base, False, [(S[0], dict(S[1], motivo=js), S[2], S[3])]); chk(x[0]["fatti"] == [] and not e, f"R7 il rivale {nome}: nessuna protesta {x[0]['fatti']} {e[:1] or ''}")
        for parte in ("R3a", "R3b"):
            if parte not in SOLO: continue
            veri = strum = comuni = nf = finiti = 0; diff = []; er = []; inv = []
            if parte == "R3a":
                for i in (x - 7300 for x in SEMI):
                    n = 24 if i % 2 else 12; ctx, pg, e = await pagina(b, base + "#collaudo"); r = await pg.evaluate(INSIEME, [[i % 4 > 1, n, i % 3 == 0, 7300 + i, True, "tutte"], True]); er += e; await ctx.close(); inv += r["inv"]
                    g = [(round(x["t"], 1), x["con"]) for x in r["fatti"] if x["tipo"] == "incrocio"]; nf += len(r["fatti"]); finiti += sum(x["scelta"] in ("protesta", "accetta", "niente") for x in r["fatti"])
                    att_dsq = r["fin"] is not None and any(x["torto"] and x["scelta"] != "accetta" for x in r["fatti"])
                    if att_dsq != r["dsq"] and not r["need"]: diff.append((7300 + i, "squalifica", r["dsq"], att_dsq))
                    righe = r["righe"].split("\n"); st = [x for x in CI.conta(righe, r["boe"])[1] if x["P"] == "Tu" and x["tipo"] == "NETTO" and not x["boa"]]
                    if any(vira(righe, x) for x in st): print("      non contati, il rivale vira:", [(x["t"], x["D"]) for x in st if vira(righe, x)]); st = [x for x in st if not vira(righe, x)]
                    ced = [x for x in st if any(n2 == x["D"] and x["t"] <= t <= x["t"] + x["tc"] + 1 for t, n2 in r["altri"])]   # 28 dic, cambiato DOPO aver visto il seme 7303: il rivale cede a un'altra barca, il gioco tace apposta e dalla traccia non si vede
                    if ced: print("      non contati, il rivale cede a un'altra:", [(x["t"], x["D"]) for x in ced]); st = [x for x in st if x not in ced]
                    veri += len(g); strum += len(st); ok = [any(c == x["D"] and 0 <= t - x["t"] < 8 for t, c in g) for x in st]; comuni += sum(ok)
                    print(f"   {parte} seme {7300 + i} {n} barche: fatti {len(r['fatti'])}, incroci del gioco {g}, dello strumento {[(x['t'], x['D']) for x in st]}", flush=True)
                    for x in r["fatti"]: print(f"      fatto {x['t']:.1f} {x['tipo']} {x['con']} torto {'mio' if x['torto'] else 'suo'} regola {x['regola']} scelta {x['scelta']}", flush=True)
                chk(nf > 0 and not diff and not er and not inv and nf == finiti, f"R5 nelle regate: fatti {nf}, finiti {finiti}, squalifiche sbagliate {diff[:3]}, invarianti rotte {inv[:2]}, errori {er[:1]}")
            else:
                ctx, pg, e = await pagina(b, base + "#collaudo"); await pg.evaluate(APRI, [True, 24, False, 7001, True, "tutte"])
                F = [str(f) for f in sorted((ROOT / "registrazioni").glob(os.environ.get("QUALI", "regata-*-intera.txt")))]; uso = 0
                with Pool(3) as pool:   # la lettura dei file e' la parte lenta: tre alla volta
                    for f, dati in pool.imap(leggi_file, F):
                        if dati is None: continue
                        d, ct, st, boe = dati; uso += 1; g = await pg.evaluate(RIPLAY, json.dumps([d, ct, boe]))
                        veri += len(g); strum += len(st); comuni += sum(any(q[1] == x["D"] and 0 <= q[0] - x["t"] < 8 for q in g) for x in st)
                        if g or st: print(f"   {parte} {pathlib.Path(f).name[7:20]}: gioco {[(round(q[0], 1), q[1]) for q in g]}, strumento {[(x['t'], x['D']) for x in st]}", flush=True)
                er += e; await ctx.close(); print("   registrazioni rilette", uso)
            chk(veri == strum == comuni and not er, f"{parte} incroci del gioco {veri}, dello strumento {strum}, comuni {comuni}; errori {er[:1]}")
        if "R6" in SOLO:
            ctx, pg, e = await pagina(b, base, False); peggio = []
            for fio in (False, True):
                for n in ("6", "24"):
                    for pr in ("no", "si"):
                        r = await pg.evaluate("""([f, n, p]) => { allApri(f); allSel.n = n; allSel.sei = true; allSel.prot = p; allSel.giorn = 'terra'; allen = allNuovo(); allMostra(); const d = document.getElementById('torDlg'), r = [d.scrollHeight - d.clientHeight, d.scrollWidth - d.clientWidth, document.documentElement.scrollHeight - innerHeight, [...d.querySelectorAll('button')].filter(x => x.scrollWidth > x.clientWidth + 1).length, !!d.querySelector('[data-all2="prot"]')]; d.close(); return r; }""", [fio, n, pr]); peggio.append(r)
            chk(all(max(r[:4]) <= 0 and r[4] for r in peggio) and not e, f"R6 finestra dell'allenamento, 8 casi, eccessi {[r[:4] for r in peggio]} {e[:1] or ''}"); await ctx.close()
            ctx, pg, e = await pagina(b, base + "#collaudo"); await pg.evaluate(APRI, [True, 24, True, 7001, True, "tutte"])
            r = await pg.evaluate("""() => { const D = R.boats[1]; D.name = 'Giorgio Pellegrini 2'; const out = []; R.need = 2; giroVia(R); R.boats[0].sconta = true; R.rqMotivo = 'contatto con Giorgio Pellegrini 2';
              for (const f of [{ tipo: 'contatto', con: D, altra: null }, { tipo: 'incrocio', con: D, altra: null }, { tipo: 'contatto', con: D, altra: Object.assign({}, D) }]){ R.prot = protNuovo(); protFatto(Object.assign({ torto: true, gu: R.boats[0], why: 'x', regola: 10 }, f)); protAperta().fino = R.t + 9; drawRiquadro(); out.push([...R.rqRect2, W, H, rqDati().righe.length]); }
              return { out, pan: [document.documentElement.scrollHeight - innerHeight, document.documentElement.scrollWidth - innerWidth] }; }""")
            chk(all(x >= 0 and y >= 0 and x + w <= W and y + h <= H * .6 and n >= 7 for x, y, w, h, W, H, n in r["out"]) and max(r["pan"]) <= 0 and not e, f"R6 riquadro in acqua, caso peggiore {[[round(v) for v in q] for q in r['out']]}, pagina {r['pan']} {e[:1] or ''}"); await ctx.close()
        await b.close()
    print(f"controlli {fatti}, falliti {len(fail)}"); print("ESITO:", "OK" if fatti and not fail else "NO"); sys.exit(1 if fail or not fatti else 0)
def vira(righe, x):   # 27 dic, cambiato DOPO aver visto i risultati (2 casi: 17 nov Rossa, seme 7445 Nera): se il rivale vira non si sa se e' per scansarsi; il gioco tace e qui non si conta. Lette dalle righe, non dal gioco. 28 dic, cambiato DOPO il seme 7302: si guarda fino alla decisione (1 s dopo il passaggio previsto) e non per 7 s; li' il rivale virava 2 s dopo
    v = []
    for q in righe:
        if q.startswith("B "):
            t = float(q.split(" ", 2)[1])
            if x["t"] - .3 <= t <= x["t"] + x["tc"] + 1 and q.split(" ", 2)[2].startswith(x["D"] + " "): v.append(float(q.split(" ", 2)[2][len(x["D"]) + 1:].split()[4]))
    return any(a * b < 0 and abs(a) < 90 and abs(b) < 90 for a, b in zip(v, v[1:]))
def leggi_file(f):
    righe = open(f, errors="ignore").read().split("\n"); c = CI.conta(righe)
    if not c: return f, None
    d, cont, lati = CI.leggi(righe)
    return f, (traccia(d), [[t, sorted(x)] for t, x in cont if "Tu" in x], [x for x in c[1] if x["P"] == "Tu" and x["tipo"] == "NETTO" and not x["boa"] and not vira(righe, x)], c[3])
def traccia(d):
    return {n: [[x[0], x[1], x[2], x[3], x[4] / 1.943844, x[5], bool(x[6])] for x in sorted({y[0]: y for y in v}.values())] for n, v in d.items()}
# le registrazioni rilette dentro il gioco: posizioni e prue del file, il vento di ogni barca dalla sua prua e dal suo angolo
RIPLAY = """(testo) => { const [T, cont, boe] = JSON.parse(testo), nomi = ['Tu', ...Object.keys(T).filter(n => n !== 'Tu')], B0 = R.boats, dt = 0.2; if (!window.__b24) window.__b24 = R.boats.slice(); R.boats = window.__b24.slice(0, nomi.length); if (nomi.length > window.__b24.length) return [];
  R.prot = protNuovo(); R.marks = boe.map(b => ({ x: b[0], y: b[1] })); const vento = new Map(), V0 = window.__V0 || (window.__V0 = ventoDa); const w0 = V0([], 0, 0, 0, 0);
  ventoDa = (a, b, c, x, y) => Object.assign({}, w0, { twd: vento.get(x + ',' + y) ?? 0 });
  R.boats.forEach(b => { b.fin = null; b.dnf = false; b.ocs = false; b.virando = false; b.sgV = undefined; b.leg = 1; b.sconta = false; b.S.capsized = false; }); const ix = nomi.map(() => 0); let fine = 0; for (const n of nomi) fine = Math.max(fine, T[n][T[n].length - 1][0]); let ic = 0; const giri = R.giri; R.giri = false;
  for (let k = 0; k * dt < fine; k++){ R.t = k * dt; vento.clear();
    nomi.forEach((n, i) => { const v = T[n], b = R.boats[i]; while (ix[i] < v.length - 1 && v[ix[i]][0] < R.t) ix[i]++; const q = v[ix[i]], p = v[Math.max(0, ix[i] - 1)], f = q[0] > p[0] ? Math.min(1, Math.max(0, (R.t - p[0]) / (q[0] - p[0]))) : 0;
      b.S.x = p[1] + f * (q[1] - p[1]); b.S.y = p[2] + f * (q[2] - p[2]); b.S.h = norm360(p[3] + f * norm180(q[3] - p[3])); b.S.u = p[4] + f * (q[4] - p[4]); b.dnf = !(R.t >= v[0][0] && R.t <= v[v.length - 1][0] && q[6] && Math.abs(q[0] - R.t) < 1.5); vento.set(b.S.x + ',' + b.S.y, norm360(b.S.h + q[5])); });
    while (ic < cont.length && cont[ic][0] <= R.t){ const o = cont[ic][1].find(n => n !== 'Tu'); if (cont[ic][0] >= 0) R.prot.tocchi[nomi.indexOf(o)] = cont[ic][0]; ic++; }
    aggiornaVirate(); if (!R.boats[0].dnf) protIncroci(); }
  const out = R.prot.fatti.map(f => [f.t, nomi[R.boats.indexOf(f.con)]]); ventoDa = V0; R.giri = giri; return out; }"""
if __name__ == "__main__": asyncio.run(main())
