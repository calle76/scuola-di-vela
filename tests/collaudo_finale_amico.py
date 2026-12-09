# Voce 126, parte 2 (docs/PROPOSTA-VOCE-126.md, soglie scritte prima del codice): la finale con l'amico come fantasma.
# Due pagine, A in Chromium e B in Firefox, con lo stesso nazionale col codice finito (risultati scritti dal collaudo, file scambiati) e tutti e due fra i primi 6;
# poi la finale corsa davvero col pilota, a turno: A la regata 1 da primo, file a B, B la 1 col fantasma e la 2 da primo, file ad A, e così via.
#   K2  le due pagine hanno la stessa finale: stessi 4 rivali (i meglio piazzati del nazionale, mai l'amico), doti, caratteri, venti, turni.
#   K4  il fantasma rifà la rotta registrata dall'amico: in ogni istante controllato entro 0,5 m e 2° dalla sua rotta (interpolata), per tutta la regata di chi corre
#       per secondo; misurato davvero (più di 100 istanti per regata).
#   K6  il posto scritto all'arrivo di chi corre per secondo conta il fantasma: uguale a 1 + le barche della regata che vale arrivate prima, fantasma compreso.
#   K8  alla fine le due pagine hanno la stessa classifica della finale (nomi, punti per regata, totali) e la finale è chiusa in tutte e due; prima dell'ultimo
#       file chi aspetta non la chiude.
#   K9  regate in ordine: chi è secondo non può correre prima del file (niente «Corri la regata»); file sbagliati (altro codice, proprio ruolo, rovinato) rifiutati.
#   K7  pannello a 1360x650: la finale con l'amico all'inizio, in attesa del file e finita.
#   K11 (1.3.93) «Con un amico» dalla finestra della finale del gioco libero (e «Indietro» che ci torna); nella stagione anche col Nazionale scelto.
#   K10 «Codice per la finale» (gioco libero, senza nazionale): A crea il codice dal pulsante, B lo scrive; stessa finale nelle due pagine, rivali = i 4 nazionali con più
#       doti nel codice; B non corre prima del file di A, dopo il file sì; A corre la regata 1 e il file porta il nome di A a B.
#   Semi: --semi a,b (default 1,2): una finale intera per seme.
import asyncio, json, pathlib, random, sys, tempfile
from playwright.async_api import async_playwright
QUI = pathlib.Path(__file__).resolve().parent
BASE = (QUI.parent / "index.html").as_uri()
SEMI = [int(x) for x in (sys.argv[sys.argv.index("--semi") + 1] if "--semi" in sys.argv else "1,2").split(",")]
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  window.__seed = v => { s = v; }; })();"""
errori = []
def no(m): errori.append(m); print("  NO  " + m, flush=True)
TMP = pathlib.Path(tempfile.mkdtemp())

async def pagina(bt, nome):
    ctx = await bt.new_context(viewport={"width": 1360, "height": 650}, accept_downloads=True)
    pg = await ctx.new_page(); await pg.add_init_script(SEME)
    pg.on("pageerror", lambda e: no(f"errore pagina {nome}: {e}"))
    pg.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
    await pg.goto(BASE + "#collaudo"); await pg.wait_for_timeout(300)
    await pg.evaluate("() => { __sv.fast(0); localStorage.setItem('scuolaVelaSim.nome', '" + ("Anna" if nome == "A" else "Bruno") + "'); }")
    return pg

PANNELLO = """() => { const d = document.getElementById('torDlg'), q = document.getElementById('torBody'), r = d.getBoundingClientRect();
  const btn = [...q.querySelectorAll('button')].map(b => b.getBoundingClientRect().bottom);
  return { aperto: d.open, dentro: r.top >= 0 && r.bottom <= innerHeight, scorreRiquadro: d.scrollHeight - d.clientHeight, scorreContenuto: q.scrollHeight - q.clientHeight,
           larg: Math.max(d.scrollWidth - d.clientWidth, q.scrollWidth - q.clientWidth), pulsanti: btn.length && btn.every(b => b <= r.bottom && b <= innerHeight) }; }"""
def pannello(o, cosa):
    print(f"  K7 {cosa}: {o}")
    if not o["aperto"] or not o["dentro"] or o["scorreRiquadro"] > 0 or o["scorreContenuto"] > 0 or o["larg"] > 0 or not o["pulsanti"]: no(f"K7 {cosa}: {o}")

def finto(bat, primo):   # risultati di un torneo: chi è in bat[0] (A o B) vince tutte e 4 le regate
    ris = [[dict(fin=(500.0 if i == 0 else round(560 + 10 * i + r, 1)), pp=0) for i in range(len(bat))] for r in range(4)]
    return {"av": [{"nome": n} for n in bat[1:]], "ris": ris}

# la regata col pilota; da secondo, ogni 30 passi il fantasma confrontato con la rotta del file (interpolata come la registra recSample: coordinate del vento, gradi dal vento)
CORRI = """async (tr) => { const sv = __sv, dt = 1 / 60, twd = sv.envTwd;
  document.getElementById("torGo").click();
  const R = sv.R, me = R.boats[0], err = { n: 0, d: 0, a: 0, nulli: 0 };
  const atteso = t => { if (!tr || t < tr[0][0] || t > tr[tr.length - 1][0]) return null; let i = 0; while (i < tr.length - 2 && tr[i + 1][0] < t) i++;
    const a = tr[i], b = tr[i + 1] || a, f = b[0] > a[0] ? Math.min(1, Math.max(0, (t - a[0]) / (b[0] - a[0]))) : 0, [x, y] = sv.fromWF(a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f);
    return { x, y, h: (a[3] + sv.norm180(b[3] - a[3]) * f + twd() + 720) % 360 }; };
  let passi = 0;
  while (R.t < 1500 && R.boats.some(b => b.fin === null && !b.dnf)){ if (me.fin === null && !me.dnf) sv.pilota(dt); sv.run(dt, 1);
    if (tr && ++passi % 30 === 0){ const g = sv.st.fin.ghost(), e = atteso(R.t);
      if (e){ if (!g) err.nulli++; else { err.n++; err.d = Math.max(err.d, Math.hypot(g.x - e.x, g.y - e.y)); err.a = Math.max(err.a, Math.abs(sv.norm180(g.h - e.h))); } } } }
  if (me.fin === null && !me.dnf) return { fallita: "pilota non arrivato" };
  const testo = document.getElementById("rDoneText").textContent;
  document.getElementById("rTor").click();
  return { ok: true, err, testo, fin: me.fin }; }"""

async def main():
    async with async_playwright() as p:
        ch = await p.chromium.launch(); ff = await p.firefox.launch()
        for semeF in SEMI:
            pa = await pagina(ch, "A"); pb = await pagina(ff, "B")
            # un nazionale col codice in cui A e B finiscono fra i primi 6 (si provano codici finché succede; quanti, si scrive)
            prove = 0
            for c in range(50):
                prove += 1; seme = (semeF * 7919 + c * 104729) % (1 << 30)
                for pg, io in ((pa, "A"), (pb, "B")):
                    await pg.evaluate("([seme, io]) => { const sv = __sv; delete sv.progress.torneo; delete sv.progress.finAmicoFile; sv.progress.stagione = sv.st.nuova({ seme, liv: 'principianti', io, circ: 'naz' }); }", [seme, io])
                for j in range(4):
                    for pg in (pa, pb):
                        bat = await pg.evaluate("j => __sv.progress.stagione.tappe[j].bat[0]", j)
                        await pg.evaluate("T => __sv.st.chiudi(T)", finto(bat, True))
                fa = await pa.evaluate("() => __sv.st.file(__sv.progress.stagione)"); fb = await pb.evaluate("() => __sv.st.file(__sv.progress.stagione)")
                await pa.evaluate("t => __sv.st.carica(__sv.progress.stagione, t)", fb); await pb.evaluate("t => __sv.st.carica(__sv.progress.stagione, t)", fa)
                ok = await pa.evaluate("() => { const S = __sv.progress.stagione, cl = __sv.st.classifica(S), p = id => cl.findIndex(x => x.id === id) + 1; return p('*') <= 6 && p('@') <= 6; }")
                if ok: break
            print(f"seme {semeF}: nazionale con tutti e due fra i primi 6 al tentativo {prove}")
            # K2: la finale nelle due pagine
            V = """() => { const T = __sv.st.fin.nuova(); if (!T.amico) return null; return { av: T.av, regate: T.regate, primo: T.amico.primo, liv: T.liv }; }"""
            va = await pa.evaluate(V); vb = await pb.evaluate(V)
            naz = await pa.evaluate("() => __sv.progress.stagione.tappe[0].bat.flat().filter(id => id !== '*' && id !== '@')")
            if not va or va != vb or len(va["av"]) != 4 or any(a["nome"] not in naz for a in va["av"]): no(f"K2 seme {semeF}: finali diverse o sbagliate: {va and [a['nome'] for a in va['av']]} / {vb and [a['nome'] for a in vb['av']]}")
            else: print(f"  K2 stessa finale: rivali {[a['nome'] for a in va['av']]}, turni {va['primo']}")
            for pg in (pa, pb): await pg.evaluate("() => { __sv.torApri(); document.getElementById('finApri').click(); }")
            pannello(await pa.evaluate(PANNELLO), f"seme {semeF} finale con l'amico all'inizio (A)")
            if semeF == SEMI[0]: await pa.screenshot(path=str(QUI / "output" / "finale_amico_inizio.png"))
            # K9: B non può correre la 1 prima del file
            g = await pb.evaluate("() => !!document.getElementById('torGo')")
            if g: no(f"K9 seme {semeF}: B può correre la regata 1 senza il file di A")
            pannello(await pb.evaluate(PANNELLO), f"seme {semeF} finale in attesa del file (B)")
            if semeF == SEMI[0]: await pb.screenshot(path=str(QUI / "output" / "finale_amico_attesa.png"))
            pag = {"A": pa, "B": pb}; altro = {"A": "B", "B": "A"}
            async def manda(da):
                t = await pag[da].evaluate("() => __sv.st.fin.file(__sv.tor)")
                f = TMP / f"finale-{da}.json"; f.write_text(t)
                await pag[altro[da]].evaluate("() => { const d = document.getElementById('torDlg'); if (!d.open) __sv.torApri(); }")
                await pag[altro[da]].set_input_files("#finFileIn", str(f)); await pag[altro[da]].wait_for_timeout(200)
                m = await pag[altro[da]].evaluate("() => (document.querySelector('#torBody .manca') || {}).textContent")
                if not m or not m.startswith("File dell'amico caricato"): no(f"seme {semeF}: file di {da} non caricato: {m}")
                return t
            ordine = [("A", 0), ("B", 0), ("B", 1), ("A", 1), ("A", 2), ("B", 2), ("B", 3), ("A", 3)]
            prima = None
            for n, (chi, k) in enumerate(ordine):
                if prima is not None and prima != chi: await manda(prima)
                pg = pag[chi]; secondo = va["primo"][k] != chi
                tr = None
                if secondo:
                    tr = json.loads((TMP / f"finale-{altro[chi]}.json").read_text())["regate"][k]["tr"]
                await pg.evaluate("s => __seed(s)", 9000 + semeF * 100 + n)
                await pg.evaluate("() => { const d = document.getElementById('torDlg'); if (!d.open) __sv.torApri(); }")
                x = await pg.evaluate(CORRI, tr)
                if "fallita" in x: no(f"seme {semeF} {chi} regata {k + 1}: {x['fallita']}"); continue
                e = x["err"]
                if secondo:
                    print(f"  {chi} regata {k + 1} da secondo: fantasma controllato in {e['n']} istanti, scarto massimo {e['d']:.3f} m e {e['a']:.2f}°, mancante {e['nulli']}; «{x['testo']}»")
                    if e["n"] < 100 or e["d"] > 0.5 or e["a"] > 2 or e["nulli"]: no(f"K4 seme {semeF} regata {k + 1}: {e}")
                    # K6: posto all'arrivo contando il fantasma
                    r = await pg.evaluate("k => __sv.st.fin.risV(__sv.tor)[k]", k)
                    if x["fin"] is not None and r[0]["fin"] is not None:
                        atteso = 1 + sum(1 for o in r[1:] if o["fin"] is not None and not o.get("dsq") and o["fin"] < r[0]["fin"])
                        if f"Arrivato {atteso}°" not in x["testo"]: no(f"K6 seme {semeF} regata {k + 1}: scritto «{x['testo']}», atteso {atteso}°")
                else: print(f"  {chi} regata {k + 1} da primo: «{x['testo']}»")
                prima = chi
            # prima dell'ultimo file B aspetta
            fb_ = await pb.evaluate("() => !!(__sv.tor && __sv.tor.fine)")
            if fb_: no(f"K8 seme {semeF}: B chiude la finale prima dell'ultimo file")
            pannello(await pb.evaluate(PANNELLO), f"seme {semeF} B in attesa dell'ultimo file")
            # K9 file sbagliati (in B, prima dell'ultimo file)
            tA = await pa.evaluate("() => __sv.st.fin.file(__sv.tor)")
            for nome, fz in (("altro codice", lambda t: t.replace('"codice":"', '"codice":"X')), ("proprio ruolo", None), ("rovinato", lambda t: t[:60])):
                t = await pb.evaluate("() => __sv.st.fin.file(__sv.tor)") if fz is None else fz(tA)
                e = await pb.evaluate("t => __sv.st.fin.carica(__sv.tor, t)", t)
                if not e: no(f"K9 seme {semeF}: file «{nome}» accettato")
            await manda("A")
            CL = """() => { const T = __sv.tor, a = T.amico, nomi = [a.io, ...T.av.map(x => x.nome), a.io === 'A' ? 'B' : 'A'], ris = __sv.st.fin.risV(T);
              return { fine: !!T.fine, cl: __sv.torSerie(ris).map(x => [nomi[x.i], x.p, Math.round(x.tot * 10) / 10]) }; }"""
            ca = await pa.evaluate(CL); cb = await pb.evaluate(CL)
            print(f"  K8 classifica A: {ca['cl']}")
            if not ca["fine"] or not cb["fine"] or ca["cl"] != cb["cl"]: no(f"K8 seme {semeF}: finita A {ca['fine']} B {cb['fine']}, classifiche uguali {ca['cl'] == cb['cl']}\n    B: {cb['cl']}")
            else: print(f"  K8 seme {semeF}: stessa classifica nelle due pagine, finale chiusa in tutte e due")
            nf = await pa.evaluate("() => (document.querySelector('#torBody .manca') || {}).textContent || ''")
            if "Ora manda il file" not in nf: no(f"K8 seme {semeF}: ad A finita la finale manca l'invito a mandare il file: «{nf}»")
            pannello(await pa.evaluate(PANNELLO), f"seme {semeF} finale finita (A)")
            if semeF == SEMI[0] or errori and errori[-1].startswith("K7"): await pa.screenshot(path=str(QUI / "output" / f"finale_amico_fine_{semeF}.png"))
            await pa.context.close(); await pb.context.close()
        # K10: la finale dal suo codice
        pa = await pagina(ch, "A"); pb = await pagina(ff, "B")
        # K11 (1.3.93): A ci arriva dalla finestra della finale del gioco libero (pulsante «Con un amico», «Indietro» torna alla finale); B dalla stagione col Nazionale scelto
        await pb.evaluate("() => { delete __sv.progress.stagione; delete __sv.progress.torneo; __sv.torApri(); document.getElementById('stCirc').click(); const n = document.getElementById('stNaz'); if (n && !n.disabled) n.click(); }")
        k11b = await pb.evaluate("() => !!document.getElementById('stAmico')")
        await pb.evaluate("() => document.getElementById('stAmico').click()")
        k11 = await pa.evaluate("""() => { delete __sv.progress.stagione; delete __sv.progress.torneo; __sv.torApri(); const f = document.getElementById('finApri'); if (!f) return { fin: false }; f.click();
          const tit = () => document.getElementById('torTitle').textContent, o = { fin: tit() === 'La finale', btn: !!document.getElementById('finAmico') }; if (!o.btn) return o;
          document.getElementById('finAmico').click(); o.codici = !!document.getElementById('stCreaF'); document.getElementById('stIndietro').click(); o.torna = tit() === 'La finale' && !!document.getElementById('finAmico');
          return o; }""")
        pannello(await pa.evaluate(PANNELLO), "K11 finale libera con «Con un amico» (A)")
        await pa.evaluate("() => document.getElementById('finAmico').click()")
        print(f"  K11 dalla finale: {k11}; «Con un amico» col Nazionale scelto: {k11b}")
        if not (k11.get("fin") and k11.get("btn") and k11.get("codici") and k11.get("torna")) or not k11b: no(f"K11: {k11}, stagione col Nazionale {k11b}")
        await pa.evaluate("() => document.getElementById('stCreaF').click()")
        cod = await pa.evaluate("() => document.querySelector('#torBody .qz-top span').textContent.replace('codice ', '').split(' ')[0]")
        await pb.fill("#stCodIn", cod); await pb.evaluate("() => document.getElementById('stEntra').click()")
        pannello(await pa.evaluate(PANNELLO), f"K10 finale dal codice {cod} (A)")
        await pa.screenshot(path=str(QUI / "output" / "finale_amico_codice.png"))
        g = await pb.evaluate("() => !!document.getElementById('torGo')")
        x = await pa.evaluate(CORRI, None)
        t = await pa.evaluate("() => __sv.st.fin.file(__sv.tor)"); f = TMP / "finale-cod-A.json"; f.write_text(t)
        await pb.set_input_files("#finFileIn", str(f)); await pb.wait_for_timeout(200)
        g2 = await pb.evaluate("() => !!document.getElementById('torGo')")
        VB = """() => { const T = __sv.tor; return { av: T.av, regate: T.regate, primo: T.amico.primo, nome: T.amico.nome, codice: T.amico.codice }; }"""
        va = await pa.evaluate(VB); vb = await pb.evaluate(VB)
        doti = await pa.evaluate("""c => { const L = __sv.st.leggi(c), N = __sv.st.nuova(Object.assign({}, L, { circ: 'naz', io: 'A' })); return Object.entries(N.gruppo).map(([n, g], k) => [n, g.reduce((a, v) => a + 1 - v, 0), k]).sort((a, b) => b[1] - a[1] || a[2] - b[2]).slice(0, 4).map(x => x[0]); }""", cod)
        stessa = va["av"] == vb["av"] and va["regate"] == vb["regate"] and va["primo"] == vb["primo"] and va["codice"] == vb["codice"] == cod
        print(f"  K10 codice {cod}: stessa finale {stessa}, rivali {[a['nome'] for a in va['av']]} (più doti: {doti}), B prima del file {g}, dopo {g2}, nome di A visto da B «{vb['nome']}», regata 1 di A {x.get('testo')}")
        if not stessa or [a["nome"] for a in va["av"]] != doti or g or not g2 or vb["nome"] != "Anna" or not cod.endswith("F"): no("K10 finale dal codice")
        await ch.close(); await ff.close()
    print("\nESITO:", "OK" if not errori else f"FALLITO ({len(errori)})")
    sys.exit(1 if errori else 0)   # 9 dic 2026 (voce 170): prima usciva sempre con 0 e il giro, che decide dal codice d'uscita, lo segnava OK anche FALLITO
asyncio.run(main())
