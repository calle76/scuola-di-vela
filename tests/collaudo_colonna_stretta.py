# La colonna di destra stretta in regata (voce 198, 1.4.91; docs/PROPOSTA-VOCE-198.md, criteri scritti prima del codice).
#  P1 1360x650: 0 px di eccesso e niente tagliato, Deriva e Fiocco, 4-24 barche, tutti i dati attivi, il consiglio piu' lungo del gioco, cognomi lunghi, penalita', io a meta' (10 righe); mare a 1100 px
#  P2 righe della classifica per ogni flotta da 2 a 24 e ogni posto: insieme atteso calcolato qui, mai piu' di 10, nessun doppione
#  P3 le lezioni e le prove restano larghe (390 px); navigazione libera stretta senza eccessi; la rotta ottimale riapre la colonna larga e chiudendola torna stretta
#  P4 regate identiche al cm alla versione prima (RIF), 6 semi; metro: un altro seme e' diverso
#  P6 (Ale, 27 dic: «stringi i consigli») ogni consiglio che puo' uscire in regata sta in due righe a 260 px; ogni frase corta corrisponde a una frase che il gioco scrive davvero
#  P5 dei contatti si dice solo la colpa; a fine regata la spiegazione intera c'e' per ogni contatto del giocatore
# Uso: python tests/collaudo_colonna_stretta.py [P1 P2 P3 P4 P5 P6]   (BROWSER=firefox per Firefox)
import asyncio, os, re, pathlib, subprocess, sys, tempfile
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]; PARTI = ("P1", "P2", "P3", "P4", "P5", "P6"); SOLO = [a for a in sys.argv[1:] if a in PARTI] or list(PARTI)
import collaudo_protesta as C
from guida_vecchia import GUIDA_VECCHIA   # 1.5.18: P3 e P5 corrono le regate di prima (P3: con la guida nuova il pilota arriva fuori tempo e la rotta non si apre; P5: 42 contatti da leggere invece di 4)
BR, RIF = os.environ.get("BROWSER", "chromium"), os.environ.get("RIF", "v1.5.17"); FOTO = os.environ.get("FOTO"); fail, fatti = [], 0
def chk(ok, t):
    global fatti; fatti += 1; print(("ok      " if ok else "FALLITO ") + t, flush=True); ok or fail.append(t)
MIS = """() => { const p = document.querySelector('.panel'), d = document.documentElement, r = p.getBoundingClientRect(); const fuori = [...p.querySelectorAll('*')].filter(e => { const q = e.getBoundingClientRect(); return q.width > 0 && getComputedStyle(e).visibility !== 'hidden' && (q.right > r.right + 0.5 || q.left < r.left - 0.5); }).map(e => e.id || e.tagName + ' ' + e.textContent.slice(0, 20));
  const tagl = [...p.querySelectorAll('#cls li b, #cls li, button, #instr b, .ctl b')].filter(e => e.offsetParent && e.scrollWidth > e.clientWidth + 1).map(e => e.textContent.slice(0, 30));
  const cop = [...p.querySelectorAll('.ctl')].filter(e => e.offsetParent && e.querySelector('input') && (() => { const i = e.querySelector('input').getBoundingClientRect(), b = e.querySelector('b'), g = document.createRange(); g.selectNodeContents(b); return g.getBoundingClientRect().left < i.right; })()).map(e => e.id);
  return { ecc: p.scrollHeight - p.clientHeight, pag: d.scrollHeight - innerHeight, largo: Math.round(r.width), mare: Math.round(document.getElementById('c').getBoundingClientRect().width), W: Math.round(W), fuori, tagl, cop, resti: [...p.querySelectorAll(".ends, .keys")].filter(e => e.offsetParent).length, righe: document.querySelectorAll('#cls li').length }; }"""
PEGGIO = """([n, prot]) => { opt.allInstr = true; setHud(3); const me = R.boats[0], LUN = ['Ferraresi', 'Pellegrini', 'Santacroce', 'Bartolomei', 'Quattrocchi'];
  R.boats.forEach((b, i) => { if (!b.me && b.name.includes(' ')) b.name = 'Giorgio ' + LUN[i % 5] + (i > 5 ? ' 2' : ''); b.pp = i % 3; b.ocs = false; });
  window.__rk = ranking; const altri = R.boats.filter(b => !b.me); altri.splice(Math.min(11, n >> 1), 0, me); ranking = () => altri; distacco = b => b.me ? null : (altri.indexOf(me) - altri.indexOf(b)) * 41;
  const lungo = [...document.querySelectorAll('script')].length; R.lastRule = 'Contatto con ' + altri[0].name + ': tu eri'; contattoCorto(altri[0]); addErrTest: { const e = document.getElementById('stErr'); e.textContent = "Errori: 12 (l'elenco a fine regata)"; }
  updatePanelTest: { racePanel(); } const h = document.getElementById('hint'); h.textContent = consiglioCorto(window.__hint); const t = document.getElementById('vTil'); t.textContent = 'sin. 100%'; }"""
async def fermo(pg): await pg.evaluate("() => { window.requestAnimationFrame = () => 0; }"); await pg.wait_for_timeout(120)
async def main():
    base = (ROOT / "index.html").as_uri() + "#collaudo"
    async with async_playwright() as p:
        b = await getattr(p, BR).launch()
        if "P1" in SOLO:
            ris, pene = [], []
            for fio in (False, True):
                for n in (4, 6, 12, 24):
                    ctx, pg, e = await C.pagina(b, base); await pg.evaluate(C.APRI, [fio, n, n == 12, 7001, False, "oggi"]); await pg.evaluate("() => { for (let k = 0; k < 60 * 200; k++){ __sv.pilota(1 / 60); __sv.run(1 / 60, 1); } }"); await pg.wait_for_timeout(300); await fermo(pg)
                    if FOTO: await pg.screenshot(path=f"{FOTO}/{'f' if fio else 'd'}{n}-vera.png")
                    await pg.evaluate("t => { window.__hint = t; }", HINT); await pg.evaluate(PEGGIO, [n, False]); r = await pg.evaluate(MIS); r["e"] = e[:1]; ris.append((fio, n, r))
                    if n in (6, 24):   # le frasi delle penalita', scritte dalle funzioni vere
                        for k, js in PENE.items():
                            await pg.evaluate("js => { const me = R.boats[0], D = R.boats[1]; R.giri = true; new Function('me', 'D', js)(me, D); racePanel(); }", js); q = await pg.evaluate(MIS); q["e"] = []; q["frase"] = await pg.evaluate("document.getElementById('rCorta').textContent"); pene.append((fio, n, q))
                    if FOTO: await pg.screenshot(path=f"{FOTO}/{'f' if fio else 'd'}{n}-peggio.png")
                    await ctx.close()
            male = [x for x in ris if x[2]["ecc"] > 0 or x[2]["pag"] > 0 or x[2]["fuori"] or x[2]["tagl"] or x[2]["cop"] or x[2]["resti"] or x[2]["largo"] != 260 or x[2]["mare"] != 1100 or x[2]["W"] != 1100 or x[2]["righe"] != min(max(x[1], 6 if x[0] else 0), 10) or x[2]["e"]]
            chk(len(ris) == 8 and not male, f"P1 regata, 8 casi peggiori: colonna 260, mare 1100, righe {[x[2]['righe'] for x in ris]}, eccessi {[x[2]['ecc'] for x in ris]}; male {male[:3]}")
            male = [x for x in pene if x[2]["ecc"] > 0 or x[2]["fuori"] or x[2]["tagl"]]; chk(len(pene) == 16 and not male, f"P1 frasi delle penalita', {len(pene)} casi: {sorted({x[2]['frase'] for x in pene})}, eccesso massimo {max(x[2]['ecc'] for x in pene)}; male {male[:2]}")
        if "P2" in SOLO:
            ctx, pg, e = await C.pagina(b, base); r = await pg.evaluate("() => { const o = []; for (let n = 2; n <= 24; n++) for (let k = 0; k < n; k++) o.push([n, k, clsRighe(n, k)]); return o; }"); await ctx.close()
            male = [x for x in r if x[2] != sorted(set(range(min(3, x[0]))) | set(range(max(0, x[1] - 3), min(x[0], x[1] + 4))))]; chk(len(r) == 299 and not male and max(len(x[2]) for x in r) == 10 and not e, f"P2 classifica, {len(r)} casi: sbagliati {male[:3]}, righe al massimo {max(len(x[2]) for x in r)}")
            ctx, pg, e = await C.pagina(b, base); await pg.evaluate(C.APRI, [False, 12, False, 7001, False, "oggi"]); await pg.evaluate("() => { for (let k = 0; k < 60 * 280; k++){ __sv.pilota(1 / 60); __sv.run(1 / 60, 1); } racePanel(); }"); await fermo(pg)
            r = await pg.evaluate("""() => { racePanel(); const I = [...document.querySelectorAll('#standings li')].map(x => x.textContent); return [...document.querySelectorAll('#cls li')].map(l => { const k = +l.querySelector('i').textContent - 1, d = l.querySelector('span').textContent; return [k, l.querySelector('b').textContent, d, I[k]]; }); }""")
            con = [x for x in r if "avanti" in x[2] or "dietro" in x[2]]; male = [x for x in r if x[2] and ("avanti" in x[2] or "dietro" in x[2] or "pari" in x[2]) and x[2] not in x[3]] + [x for x in r if x[1].split(" ")[0] not in x[3] and not x[1].startswith("Tu")]
            chk(len(con) >= 5 and not male and not e, f"P2 nomi e distacchi uguali alla classifica intera: {len(con)} distacchi, sbagliati {male[:2]} {e[:1]}"); await ctx.close()
        if "P3" in SOLO:
            ctx, pg, e = await C.pagina(b, base)
            r = await pg.evaluate("() => { const o = [], L = () => Math.round(document.querySelector('.panel').getBoundingClientRect().width); openItem(['l', 5]); o.push(L()); openItem(['m', 0]); o.push(L()); openItem(['r', 0]); hideBrief(); o.push(L()); openItem(['l', 0]); o.push(L()); return o; }"); chk(r == [390, 390, 260, 390] and not e, f"P3 larghezze lezione, prova, regata, lezione: {r} {e[:1]}")
            for v in ("free", "freeF"):
                await pg.evaluate("v => { openItem(v); opt.allInstr = true; setHud(3); }", v); await pg.wait_for_timeout(300); r = await pg.evaluate(MIS); chk(r["largo"] == 260 and r["mare"] == r["W"] == 1100 and r["ecc"] <= 0 and not r["fuori"] and not r["tagl"] and not r["cop"], f"P3 navigazione libera {v}: {r}")
            await ctx.close()
            ctx, pg, e = await C.pagina(b, base); await pg.evaluate(GUIDA_VECCHIA); await pg.evaluate(C.APRI, [True, 12, False, 7001, False, "oggi"])
            r = await pg.evaluate("""async () => { const L = () => [Math.round(document.querySelector('.panel').getBoundingClientRect().width), Math.round(document.getElementById('c').getBoundingClientRect().width), Math.round(W)], o = []; o.push(L()); let k = 0; const me = R.boats[0]; while (me.fin === null && !me.dnf && k++ < 60 * 1500){ __sv.pilota(1 / 60); __sv.run(1 / 60, 1); }
              opt.allInstr = true; setHud(3); const t = ms => new Promise(f => setTimeout(f, ms)); await t(300); document.getElementById('finRev').click(); await t(500); const p = document.querySelector('.panel'); o.push(L(), p.scrollHeight - p.clientHeight); document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); await t(300); if (!document.getElementById('finRot').hidden){ document.getElementById('finRot').click(); await t(1500); o.push(L()); document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); await t(400); o.push(L()); } return o; }"""); await ctx.close()
            chk(len(r) == 5 and r[0] == r[1] == r[4] == [260, 1100, 1100] and r[2] <= 0 and r[3] == [390, 970, 970] and not e, f"P3 regata, moviola (eccesso), rotta ottimale, chiusa: {r} {e[:1]}")
            for lar in (800, 1100):
                ctx, pg, e = await C.pagina(b, base); await pg.set_viewport_size({"width": lar, "height": 700}); await pg.evaluate(C.APRI, [True, 12, False, 7001, False, "oggi"]); await pg.wait_for_timeout(200); r = await pg.evaluate("() => { const a = document.getElementById('c').getBoundingClientRect(), q = document.querySelector('.panel').getBoundingClientRect(); return [Math.round(a.width), Math.round(q.width), q.top >= a.bottom - 1, document.querySelector('#standings').offsetParent !== null]; }"); await ctx.close()
                chk(r == ([800, 800, True, True] if lar == 800 else [840, 260, False, False]) and not e, f"P3 finestra larga {lar}: mare, colonna, sotto il mare, classifica intera {r}")
        if "P6" in SOLO:
            # tutti i valori possibili dei testi, letti dal codice: le frasi fra virgolette di hudAggiorna e consiglioFiocco che finiscono col punto, e le tre composte a pezzi
            D = (ROOT / "js/disegno.js").read_text(); D = D[D.index("// suggerimento"):D.index('if (mode === "race") racePanel();')]; F = (ROOT / "js/fiocco.js").read_text(); F = F[F.index("function consiglioFiocco"):F.index("// ---- un passo della barca a due")]
            D = re.sub(r"/\*.*?\*/", "", D, flags=re.S); D = re.sub(r"\s//.*", "", D); lit = [x for x in re.findall(r'"([^"]*)"', D + F) if len(x) >= 12 and re.match(r"[A-Z«]", x)]
            pezzi = ("I filetti sono dritti, ", "La vela è regolata, ", "Sbandi troppo e la vela è già tutta lasca: ", "Sbandi troppo: lasca la scotta", "Raffica in arrivo: sfruttala per accelerare. ", "Se sbandi", "Se poggi", "Rotta da tenere ", "Hai scuffiato: la barca resta", "Stai orzando", "Stai poggiando")
            tutti = [x for x in lit if not x.startswith(pezzi)] + ["I filetti sono dritti, ma cazzando un po' vai più veloce.", "I filetti sono dritti, ma lascando un po' vai più veloce.", "Sbandi troppo e la vela è già tutta lasca: prova a orzare un poco.", "Sbandi troppo e la vela è già tutta lasca: poggia un poco.", "Sbandi troppo: lasca la scotta, oppure orza di poco.", "Sbandi troppo: lasca la scotta e poggia un poco."] + ["Raffica in arrivo: sfruttala per accelerare. " + x for x in lit if x.startswith(("Se sbandi", "Se poggi"))] + [x for x in lit if x.startswith("I filetti sono dritti, ma")]
            ctx, pg, e = await C.pagina(b, base); r = await pg.evaluate("""T => { openItem('freeF'); const h = document.getElementById('hint'); h.hidden = false; window.requestAnimationFrame = () => 0; const alt = () => { const g = document.createRange(); g.selectNodeContents(h); return new Set([...g.getClientRects()].map(q => Math.round(q.top))).size; };
              return { righe: T.map(t => { h.textContent = consiglioCorto(t); return [alt(), h.offsetHeight, h.textContent]; }), orfani: Object.keys(CONS_CORTI).filter(k => !T.includes(k)) }; }""", tutti); await ctx.close()
            V = lambda t: {v for v in ("cazz", "lasc", "orza", "pogg", "raddrizza", "molla", "centr", "non cazzare", "acceler") if v in t.lower()}; V0 = lambda t: V(t) - {"acceler"}
            senso = [(a, c[2]) for a, c in zip(tutti, r["righe"]) if not V0(c[2]) <= V0(a) or ("non cazzare" in a) != ("non cazzare" in c[2]) or not V0(c[2]) and V0(a)]; chk(len(tutti) >= 35 and not senso, f"P6 le frasi corte hanno gli stessi verbi di manovra di quelle intere: diverse {senso[:3]}")
            troppo = [x[2] for x in r["righe"] if x[0] > 2]; chk(len(tutti) >= 35 and not troppo and not r["orfani"] and len({x[1] for x in r["righe"]}) == 1 and not e, f"P6 consigli {len(tutti)}, sopra due righe {troppo}, frasi corte senza originale {r['orfani']}, altezze del riquadro {sorted({x[1] for x in r['righe']})}")
        if "P4" in SOLO:
            d = pathlib.Path(tempfile.mkdtemp(prefix="v198_")); subprocess.run(f"git -C {os.environ.get('GITRIF', ROOT)} archive {RIF} index.html js | tar -x -C {d}", shell=True, check=True); q = []
            # tutto in un evaluate: in Firefox un disegno in mezzo consuma numeri a caso, e il mare piu' largo ne consuma di piu'
            async def firma(u, i):
                ctx, pg, e = await C.pagina(b, u); f = (await pg.evaluate("a => { (" + C.APRI + ")(a); return (" + C.CORRI + ")(false); }", [i % 2 == 1, 6, i % 4 > 1, 7500 + i, None, "tutte"]))["firma"]; await ctx.close(); return f, e
            for i in range(0, 6): q.append(await asyncio.gather(firma((d / "index.html").as_uri() + "#collaudo", i), firma(base, i)))
            ug = sum(x[0][0] == x[1][0] for x in q); div = sum(q[i][1][0] != q[i - 1][1][0] for i in range(1, 6)); t = f"P4 regate uguali alla {RIF}: {ug} su 6; metro {div} su 5; errori {[x[1][1][:1] for x in q if x[1][1]]}"
            chk(ug == 6 and div == 5 and not any(x[1][1] for x in q), t)
        if "P5" in SOLO:
            tot = male = doppi = 0; fr = set(); er = []
            for i in range(6):
                ctx, pg, e = await C.pagina(b, base); await pg.evaluate(GUIDA_VECCHIA); await pg.evaluate(C.APRI, [i % 2 == 1, 24, False, 7600 + i, False, "oggi"])
                r = await pg.evaluate("""() => { const me = R.boats[0], o = [], S = {}; let k = 0; while (me.fin === null && !me.dnf && k++ < 60 * 420){ __sv.pilota(1 / 60); __sv.run(1 / 60, 1); for (const q in R.contColpa) if (/^0-/.test(q) && S[q] !== R.contacts[q]){ S[q] = R.contacts[q]; const T0 = R.t; while (R.esameFino && R.t < T0 + 6 && R.lastRule.includes("la giuria rivede")){ __sv.pilota(1 / 60); __sv.run(1 / 60, 1); } racePanel(); const g = R.contColpa[q].g || R.contColpa[q]; o.push([document.getElementById('rCorta').textContent, !!g.me, g.name, R.penList[R.penList.length - 1] || '', R.lastRule, Object.keys(R.contColpa).filter(z => z !== q && /^0-/.test(z) && R.contacts[z] !== undefined && Math.abs(R.contacts[z] - S[q]) < 7).map(z => { const y = R.contColpa[z].g || R.contColpa[z]; return [!!y.me, y.name]; })]); } } return o; }"""); er += e; await ctx.close()
                for corta, mio, nome, pen, intera, vicini in r:
                    # con due contatti del giocatore entro 7 s il riquadro parla dell'altro: vale la sua colpa, e si conta quante volte
                    dice = lambda mio, nome: "Contatto: colpa " + ("tua" if mio else "di " + (" ".join(nome.split(" ")[-2:]) if nome.endswith(" 2") else nome.split(" ")[-1]))
                    tot += 1; fr.add(corta); att = dice(mio, nome); due = corta != att and corta in [dice(*v) for v in vicini]; doppi += due
                    sb = not ((corta == att or due) and "regola" in pen and len(corta) < 45 < len(pen)); male += sb; sb and print("     P5", i, [corta, att, vicini, pen, intera])
            chk(tot >= 5 and not male and doppi <= 0.1 * tot and not er, f"P5 contatti del giocatore {tot}, sbagliati {male}, due contatti insieme {doppi}: {sorted(fr)[:4]} {er[:1]}")
        await b.close()
    print(f"controlli {fatti}, falliti {len(fail)}"); print("ESITO:", "OK" if fatti and not fail else "NO"); sys.exit(1 if fail or not fatti else 0)
PENE = {"due giri": "R.need = 2; R.done = 0; giriMsg();", "un giro": "R.need = 2; R.done = 1; giriMsg();", "contatto con giri": "R.lastRule = 'Contatto con X: tu eri'; contattoCorto(me);", "contatto fra altre due": "R.lastRule = 'Contatto fra X e Y: tu eri'; contattoCorto(me, 'Contatto fra altre due');"}
HINT = "Boma spinto: la barca va all'indietro e la prua gira verso il boma. Al traverso molla Z, centra la barra e cazza."   # il piu' lungo di js/disegno.js (115)
if __name__ == "__main__": asyncio.run(main())
