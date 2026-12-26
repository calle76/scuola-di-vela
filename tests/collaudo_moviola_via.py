# La moviola (o la rotta ottimale col Coach) lasciata aperta quando si passa ad altro (1.4.20; errore «reading 't'» di Ale, 10 dic 2026,
# registrazioni/errore-20261210-184730.txt; criteri scritti prima del codice). Dalla fine di una regata del torneo, con la moviola aperta:
#   V1 «Torneo» nel pannello e poi «Corri la regata»: la regata nuova parte (il tempo avanza), moviola chiusa, nessun errore nel riquadro,
#      barche dove nascono (entro 15 m dopo 1 s di gioco, e non dove erano nella moviola).
#   V2 il risultato registrato della regata è identico con la moviola aperta (ferma a 30 s dal via) e senza averla mai aperta (stesso seme): le barche
#      ancora in gara finiscono dalle posizioni vere.
#   V3 con la moviola aperta, «Menu» e poi una lezione: la moviola è chiusa e nessun errore.
#   V4 «Ricomincia»/«Cambia vento» (allenamento): come V1.
#   Ognuno con la moviola («m») e con la rotta ottimale («r»). Uso: collaudo_moviola_via.py [semi=4; 24 dic, 1.4.75: era 3, in Firefox nessuna barca ancora in gara]; RADICE=cartella per provare un'altra versione.
import asyncio, os, pathlib, sys
from playwright.async_api import async_playwright
QUI = pathlib.Path(__file__).resolve().parent
BASE = ((pathlib.Path(os.environ["RADICE"]) if os.environ.get("RADICE") else QUI.parent) / "index.html").as_uri()
SEME = (QUI / "collaudo_moviola.py").read_text(encoding="utf-8").split('SEME = """')[1].split('"""')[0]
CORSA = """([seme, come, reg]) => { const sv = __sv, dt = 1 / 60; sv.fast(0); __seed(seme); delete sv.progress.torneo; delete sv.progress.stagione; sv.torApri(); __seed(seme);
  document.getElementById('torGo').click(); const me = R.boats[0];
  while (R.t < 1500 && me.fin === null && !me.dnf){ sv.pilota(dt); sv.run(dt, 1); } racePanel();
  const inGara = R.boats.filter(b => b.fin === null && !b.dnf).length;
  if (come === 'm') rivApri(); if (come === 'r') rotApri();
  if (come){ riv.playing = false; riv.pos = rivPosDi(30); rivApplica(); }
  const f = { arrivato: me.fin !== null, inGara, aperta: riv.on, rotta: rot.on };
  if (reg){ __seed(seme + 70000); document.getElementById('rTor').click(); f.ris = JSON.stringify(tor.ris); } /* nello stesso evaluate e col seme rimesso: i fotogrammi fra due chiamate consumano numeri a caso (11 dic, giro 48717856242) */
  return f; }"""
STATO = """() => ({ t: R ? R.t : null, on: riv.on, barra: !document.getElementById('movBar').hidden, err: !document.getElementById('errBox').hidden, txt: document.getElementById('errTxt').textContent,
  pos: R ? R.boats.map(b => [b.S.x, b.S.y]) : [], mode })"""
async def main():
    br = os.environ.get("BROWSER", "chromium"); n = int(sys.argv[1]) if len(sys.argv) > 1 else 4; ko = []; visti = {k: 0 for k in ("V1", "V2", "V2 in gara", "V3", "V4")}
    def chk(c, m):
        if not c: ko.append(m); print("  NO ", m, flush=True)
    async with async_playwright() as p:
        b = await getattr(p, br).launch()
        async def corsa(seme, come, reg=False):
            pg = await b.new_page(viewport={"width": 1360, "height": 650}); await pg.add_init_script(SEME); pg.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
            await pg.goto(BASE + "#collaudo"); await pg.wait_for_timeout(300)
            f = await pg.evaluate(CORSA, [seme, come, reg])
            chk(f["arrivato"] and f["aperta"] == bool(come) and f["rotta"] == (come == "r"), f"preparazione seme {seme} {come}: {f}"); return pg, f
        async def parte(pg, nome, clic, v):
            vecchie = await pg.evaluate("R.boats.map(b => [b.S.x, b.S.y])")
            nate = await pg.evaluate("c => { document.querySelector(c).click(); __sv.fast(1); return { t: R.t, pos: R.boats.map(b => [b.S.x, b.S.y]) }; }", clic)
            await pg.wait_for_timeout(1200); s = await pg.evaluate(STATO)
            d = max(((a[0] - q[0]) ** 2 + (a[1] - q[1]) ** 2) ** .5 for a, q in zip(nate["pos"], s["pos"]))
            visti[v] += 1; chk(not s["on"] and not s["barra"] and not s["err"] and s["t"] > nate["t"] and d < 15 and s["pos"] != vecchie, f"{v} {nome}: t {nate['t']} -> {s['t']}, spostate {d:.1f} m, {s['on']} {s['barra']} {s['txt']}")
        for seme in [s for s in range(1, n + 2) if s != 3][:n]:   # 26 dic 2026 (1.4.80, voce 219): via il seme 3, li' il pilota con le mani lente e' ancora in poppa quando si chiude la finestra (75 s dopo il primo) e manca il caso da provare
            pg, f0 = await corsa(seme, "", True); base = f0["ris"]; await pg.close()
            for come in ("m", "r"):
                pg, f = await corsa(seme, come, True); r = f; visti["V2"] += 1; visti["V2 in gara"] += f["inGara"] > 0
                chk(r["ris"] == base, f"V2 seme {seme} {come}: {r['ris'][:300]} invece di {base[:300]}")
                await parte(pg, f"seme {seme} {come}", "#torGo", "V1"); await pg.close()
        for come in ("m", "r"):
            pg, f = await corsa(1, come)
            await pg.evaluate("() => { R.torOk = true; /* senza, il menu chiude la moviola passando da torChiudi */ showMenu(); openItem(['l', 0]); __sv.fast(1); }"); await pg.wait_for_timeout(600); s = await pg.evaluate(STATO); visti["V3"] += 1
            chk(not s["on"] and not s["barra"] and not s["err"] and s["mode"] == "lesson", f"V3 {come}: {s}"); await pg.close()
            for clic in ("#rRestart", "#rWind"):
                pg, f = await corsa(2, come); await pg.evaluate("() => { R.torOk = true; }"); await parte(pg, come + " " + clic, clic, "V4"); await pg.close()
        await b.close()
    chk(all(visti.values()), f"qualcosa non misurato: {visti}")
    print(br, "misurati:", visti); print("ESITO:", "OK" if not ko else f"FALLITO ({len(ko)})"); sys.exit(1 if ko else 0)
asyncio.run(main())
