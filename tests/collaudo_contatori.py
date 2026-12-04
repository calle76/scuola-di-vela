# Collaudo dei contatori degli errori dei rivali (1.4.1, voce 114 A passo 2, criterio C1 di docs/PROPOSTA-VOCE-114A.md; 4 dicembre 2026).
# Regate del torneo col pilota fino all'arrivo (4 per seme, come collaudo_rotta_assoluta.py: semi dispari principianti, pari esperti; regate corte di #collaudo,
# --lungo per quelle lunghe). A fine regata confronta, rivale per rivale, i contatori del gioco (b.err) con quello che si conta dal file della regata
# (le righe del registratore, sv.ses.lines):
#   cPre      «contatto_barche … colpa X» prima dello sparo;            cDopo + cBoa  gli stessi dopo lo sparo (il file non ha la distanza dalla boa: la
#   ocs       «avv_ocs X» entro 0,2 s dallo sparo;                                    divisione fra boa e lontano non si controlla, semplificazione dichiarata)
#   zzPre, zz gli episodi Z di tests/leggi_regate.py (prima e dopo lo sparo)
# Nel file le barche si chiamano col colore: si traducono con l'intestazione «# barche:» (corretto dopo il primo giro su GitHub, che dal file contava zero per tutti); nelle regate del collaudo il gioco dice la sigla di ogni barca (b.sigla, quella che usa il registratore), le registrazioni di Ale hanno l'intestazione.
# C1: tutti i contatori uguali e almeno 20 errori in tutto, contati sia dal gioco sia dal file (se no il controllo non ha misurato niente).
# Uso: python tests/collaudo_contatori.py --semi 1-13 [--lungo]      (BROWSER=firefox; RADICE=copia del gioco)
import asyncio, collections, json, os, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import leggi_regate as LR
ROOT = pathlib.Path(os.environ.get("RADICE") or pathlib.Path(__file__).resolve().parent.parent)
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
LUNGO = "--lungo" in sys.argv

CORSA = """([k, seme, lungo]) => {
  const sv = __sv, sel = (id, v) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('change')); };
  const semina = () => (s => { Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; })(seme * 7 + k);
  sv.fast(0); sel('aiLevel', seme % 2 ? 'principianti' : 'esperti'); sel('cdSel', '60'); window.confirm = () => true; if (lungo) sv.lungo = true;
  if (sv.tor){ sv.torApri(); document.getElementById('torRit').click(); }
  semina(); sv.torApri(); document.getElementById('torGo').click();
  const T = sv.tor; T.ris.length = 0; for (let j = 0; j < k; j++) T.ris.push([0, ...T.av.map(() => 0)].map((_, i) => ({ fin: i + 1, pp: 0 })));
  T.regate[k] = { tws: seme % 2 ? 12 : 10, wind: (seme % 8) * 45 };
  semina(); sv.simTime = 0; sv.openItem(['r', 't']);
  const R = sv.R, dt = 1 / 60, righe = []; let L = null, n = 0;
  const raccogli = () => { const X = sv.ses.lines; if (X !== L || X.length < n){ L = X; n = 0; } while (n < X.length) righe.push(X[n++]); };
  while (R.t < 1500 && R.phase !== 'done'){ if (R.boats[0].fin === null) sv.pilota(dt); sv.run(dt, 1); raccogli(); }
  for (let j = 0; j < 30; j++){ sv.run(dt, 1); raccogli(); }
  return { righe, sig: Object.fromEntries(R.boats.filter(b => !b.me).map(b => [b.name, b.sigla || b.name])), err: Object.fromEntries(R.boats.filter(b => !b.me).map(b => [b.name, b.err || null])), ver: !!sv.R.boats.some(b => b.err !== undefined) || R.t > 0 }; }"""

def colori(righe):  # nel file le barche hanno il colore («Rossa = Luca Ravasi (normale)» nell'intestazione), nel gioco il nome del rivale
    h = next((r for r in righe if r.startswith("# barche:")), "")
    return {nome.strip(): col for col, nome in re.findall(r"(\w+) = ([^,(]+?) \(", h)}

def dal_file(righe, nomi, sig=None):
    col = sig or colori(righe); c = {col.get(x, x): dict(cPre=0, dopo=0, ocs=0, zzPre=0, zz=0) for x in nomi}
    for r in righe:
        p = r.split()
        if len(p) < 3 or p[0] != "E": continue
        try: t = float(p[1])
        except ValueError: continue
        if p[2] == "contatto_barche" and "colpa" in p:
            g = p[p.index("colpa") + 1]
            if g in c: c[g]["cPre" if t < 0 else "dopo"] += 1
        elif p[2] == "avv_ocs" and len(p) > 3 and 0 <= t <= 0.2 and p[3] in c: c[p[3]]["ocs"] += 1
    ep, _ = LR.nuove(righe)
    for e in ep:
        if e["s"] == "Z" and e["chi"][0] in c: c[e["chi"][0]]["zzPre" if e["t"] < 0 else "zz"] += 1
    return {x: c[col.get(x, x)] for x in nomi}

async def main():
    from playwright.async_api import async_playwright
    a, z = (int(x) for x in arg("--semi", "1-2").split("-"))
    SEME = (pathlib.Path(__file__).resolve().parent / "esplora.py").read_text().split('SEME = """')[1].split('"""')[0]
    tot = collections.Counter(); ftot = collections.Counter(); diversi = []; errs = []; nreg = 0; senza = 0
    async with async_playwright() as p:
        br = await getattr(p, os.environ.get("BROWSER", "chromium")).launch()
        for seme in range(a, z + 1):
            for k in range(3 if LUNGO else 4):
                ctx = await br.new_context(); pg = await ctx.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.add_init_script(SEME)
                await pg.goto((ROOT / "index.html").as_uri() + "#collaudo"); await pg.wait_for_timeout(150)
                r = await pg.evaluate(CORSA, [k, seme, LUNGO]); await ctx.close(); nreg += 1
                f = dal_file(r["righe"], list(r["err"]), r.get("sig"))
                riga = dict(seme=seme, k=k, righe=len(r["righe"]), barche={})
                for nome, e in r["err"].items():
                    if e is None and not any(f[nome].values()): continue
                    if e is None: e = dict(cPre=0, cDopo=0, cBoa=0, ocs=0, zzPre=0, zz=0)
                    g = dict(cPre=e["cPre"], dopo=e["cDopo"] + e["cBoa"], ocs=e["ocs"], zzPre=e["zzPre"], zz=e["zz"])
                    for x, v in g.items(): tot[x] += v
                    for x, v in f[nome].items(): ftot[x] += v
                    riga["barche"][nome] = dict(gioco=g, file=f[nome])
                    if g != f[nome]: diversi.append((seme, k, nome, g, f[nome]))
                if all(e is None for e in r["err"].values()) and not riga["barche"]: senza += 1
                print(json.dumps(riga, ensure_ascii=False), flush=True)
        await br.close()
    print(f"\n== {nreg} regate; errori della pagina {errs[:2]}; errori contati dal gioco {dict(tot)} ({sum(tot.values())} in tutto); dal file {dict(ftot)} ({sum(ftot.values())}); regate senza nessun errore {senza}")
    print(f"rivali con contatori diversi dal file: {len(diversi)}")
    for d in diversi[:20]: print("  ", d)
    ok = not diversi and sum(tot.values()) >= 20 and sum(ftot.values()) >= 20 and not errs  # il minimo su tutte e due le parti del confronto (METODO.md, 4 dic)
    print("C1:", "OK" if ok else "NO"); sys.exit(0 if ok else 1)

asyncio.run(main())
