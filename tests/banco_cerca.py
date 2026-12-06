# Banco delle precedenze: ricerca guidata dei casi peggiori (voce 121, docs/PROPOSTA-VOCE-121.md, via di Ale 6 dic 2026). Il gioco non cambia.
# Il genoma di una scena è la lista dei numeri u (fra 0 e 1) che il suo sorteggio usa: le funzioni delle famiglie (banco_tappa2.parametri2,
# banco_tappa3.parametri3 e parametri6) non si toccano; al posto di random.Random(seme) ricevono un «dado truccato» che, alla chiamata i,
#   uniform(a, b) -> a + (b - a) * u_i   (la stessa espressione di Python: con u tirati dal vero generatore la scena è identica al byte, criterio S3)
#   random()      -> u_i
#   choice(seq)   -> seq[floor(u_i * n)]  (in registrazione si chiama il vero choice e si scrive u = (k + 0,5) / n: rigiocato dà lo stesso k)
# Spostando gli u la scena resta dentro le fasce di oggi. Algoritmo evolutivo: 40 scene a caso, si tengono le 10 col punteggio più alto, 3 figli
# ciascuna (ogni u più un numero a caso con scarto SCARTO, rimbalzato ai bordi) e 10 scene nuove a caso, per GEN generazioni (400 scene con i valori
# della proposta). Il figlio tiene il seme del padre (stessa famiglia, stessi numeri a caso nel gioco). Tutto col seme fissato: rifatta, la ricerca è uguale.
# Punteggi (--cerca): contatti = contatti dopo DOPO secondi (--dopo, 1 s come il lettore: le barche messe in acqua sovrapposte non contano). Primo giro (6 dic):
#   con 1 s la ricerca ha imparato a mettere le barche quasi attaccate (contatti fra 1 e 2 s); dichiarato dopo averlo visto, per la seconda prova --dopo 3;
#   zigzag = 10 per barca a zig-zag + cambi di idea (cede/non cede) di tutte le barche; boa (F5) = per barca i secondi oltre 60 senza girare (non girata in
#   70 s: 15); giuria = controlli c1, c2, c3 falliti (c4 e c5 chiedono corse in più: con --c45 anche quelli).
# Spareggio (aggiunto il 6 dic dopo la prova di 12 scene, prima di ogni misura, dichiarato): a parità di punti vince la scena con la distanza minima
#   fra le prime due barche più piccola (dMin di misure2): senza, finché nessuna scena ha punti la scelta dei capi è a caso.
# Costanti (ipotesi nostre, dalla proposta, decise prima di misurare): POP 40, TIENI 10, FIGLI 3, NUOVE 10, GEN 10, SCARTO 0,1, GRUPPO 0,15.
# Fuori: la tappa 1 (F1, F2): banco_precedenze.py parte da solo quando lo si importa.
# --differenza (per i mutanti, S2): ogni scena con punti si rifà sul gioco del commit (git archive HEAD, senza la patch applicata al lavoro) e si segna
#   «nuova» se lì i punti sono 0: è il difetto della patch, non uno che c'era già. Nel RIASSUNTO: trovato e la prima scena nuova (numero d'ordine).
# Uso: python tests/banco_cerca.py --semi 1-1 --fam F3c --cerca contatti [--gen 10] [--scarto 0.1] [--caso] [--file cartella]
#   --semi A-B: le ricerche numero A..B (sul giro «Misura» una per pezzo, semi_per_pezzo=1); ogni ricerca ha i suoi semi: 30000 + 1000 * numero + k.
#   --caso: niente ricerca, le stesse 400 scene tirate a caso (il confronto per S1 e S2). Righe «SCENA {json}», alla fine «GRUPPI» e «RIASSUNTO».
import asyncio, json, math, os, pathlib, random, sys
from playwright.async_api import async_playwright
QUI = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(QUI))
import banco_tappa2 as T2, banco_tappa3 as T3
RADICE = pathlib.Path(os.environ.get("RADICE") or QUI.parent)
URL = (RADICE / "index.html").as_uri() + "#collaudo"
arg = lambda n, d=None: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
POP, TIENI, FIGLI, NUOVE = int(arg("--pop", 40)), int(arg("--tieni", 10)), int(arg("--figli", 3)), int(arg("--nuove", 10))
GEN, SCARTO, GRUPPO, DOPO = int(arg("--gen", 10)), float(arg("--scarto", 0.1)), 0.15, float(arg("--dopo", 1.0))
FAM, CERCA, CASO, C45, DIFF = arg("--fam", "F3c"), arg("--cerca", "contatti"), "--caso" in sys.argv, "--c45" in sys.argv, "--differenza" in sys.argv
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
if FAM in T2.FAM: RESTO, MOD, TAPPA = T2.FAM.index(FAM), 6, 2
elif FAM in T3.FAM: RESTO, MOD, TAPPA = T3.FAM.index(FAM), 3, 3
else: sys.exit("famiglia sconosciuta: " + FAM)

class Dado:
    """Il dado truccato. u=None: registra (usa il vero generatore del seme e scrive gli u); u=lista: rigioca, e se la lista finisce continua col
    generatore di riserva (scene con più sorteggi, per esempio un altro ramo)."""
    def __init__(self, seme, u=None, riserva=None):
        self.vero = random.Random(seme) if u is None else None; self.u = [] if u is None else list(u); self.i = 0; self.ris = riserva or random.Random(seme * 7 + 1)
    def _prendi(self):
        if self.i >= len(self.u): self.u.append(self.ris.random())
        x = self.u[self.i]; self.i += 1; return x
    def random(self):
        if self.vero: x = self.vero.random(); self.u.append(x); self.i += 1; return x
        return self._prendi()
    def uniform(self, a, b):
        if self.vero: x = self.vero.random(); self.u.append(x); self.i += 1; return a + (b - a) * x
        return a + (b - a) * self._prendi()
    def choice(self, seq):
        n = len(seq)
        if self.vero: x = self.vero.choice(seq); k = list(seq).index(x); self.u.append((k + 0.5) / n); self.i += 1; return x
        return seq[min(n - 1, int(self._prendi() * n))]

def scena(seme, dado):
    """I parametri della famiglia col dado al posto di random.Random(seme); restituisce (P, genoma usato)."""
    class Finto: Random = staticmethod(lambda s: dado)
    mod = T2 if TAPPA == 2 else T3; vero = mod.random; mod.random = Finto
    try: P = T2.parametri2(seme) if TAPPA == 2 else (T3.parametri6(seme) if FAM == "F6" else T3.parametri3(seme))
    finally: mod.random = vero
    return P, dado.u[:dado.i]

def punteggio(P, ins, out):
    if CERCA == "contatti": return sum(1 for c in ins["cont"] if c["t"] >= DOPO)
    if CERCA == "zigzag": return sum(10 * bool(m.get("zigzag")) + m.get("cambi", 0) for m in out.get("barche", {}).values())
    if CERCA == "boa": return round(sum(15 if m.get("girata") is None else max(0.0, m["girata"] - 60) for m in out.get("barche", {}).values()), 1)
    if CERCA == "giuria": return sum(1 for c in out.get("ctl", []) if c.get("ok") is False)
    sys.exit("punteggio sconosciuto: " + CERCA)

def distanza(a, b):
    if len(a) != len(b): return 1.0
    return sum(abs(x - y) for x, y in zip(a, b)) / max(1, len(a))

async def main():
    a, z = (int(x) for x in arg("--semi", "1-1").split("-")); cart = arg("--file"); tutte_n = []
    async with async_playwright() as pw:
        br = await getattr(pw, os.environ.get("BROWSER", "chromium")).launch(); errs = []
        async def corri(P, solo, sc, url=URL):
            pg = await br.new_page(); pg.on("pageerror", lambda e: errs.append(str(e))); await pg.add_init_script(SEME)
            await pg.goto(url); await pg.wait_for_timeout(150); r = await pg.evaluate(sc, [P, solo]); await pg.close(); return r
        url_base = None
        if DIFF:
            import subprocess, tempfile
            d = tempfile.mkdtemp(prefix="base121-"); subprocess.run(f"git -C '{RADICE}' archive HEAD index.html js fonts img | tar -x -C '{d}'", shell=True, check=True)
            url_base = (pathlib.Path(d) / "index.html").as_uri() + "#collaudo"
        async def valuta(seme, u, gen, padre):
            dado = Dado(seme, u, random.Random(seme * 7919 + gen * 104729 + len(u or []))); P, g = scena(seme, dado)
            if FAM == "F6": ins = await corri(P, None, T3.SCENA6); out = T3.misure6(P, ins)
            else:
                ins = await corri(P, None, T2.SCENA2); out = T2.misure2(P, ins, {})
                if C45 and ins["cont"]:
                    c0 = ins["cont"][0]
                    for nome, Q in [("c4", T2.passo(P))] + ([("c5", T2.specchio(P))] if P["fam"] in ("F3", "G3") or TAPPA == 3 else []):
                        alt = await corri(Q, None, T2.SCENA2)
                        c1 = next((c for c in alt["cont"] if {c["i"], c["j"]} == {c0["i"], c0["j"]} and abs(c["t"] - c0["t"]) <= 1), None)
                        if c1: out["ctl"].append({"c": nome, "ok": c1["g"] == c0["g"] and c1["r"] == c0["r"], "t": c0["t"]})
            if cart: (T3.file_scena6 if FAM == "F6" else T2.file_scena2)(cart, P, ins)
            p = punteggio(P, ins, out); nuova = None
            if DIFF and p > 0:
                ib = await corri(P, None, T3.SCENA6 if FAM == "F6" else T2.SCENA2, url_base); ob = T3.misure6(P, ib) if FAM == "F6" else T2.misure2(P, ib, {})
                nuova = punteggio(P, ib, ob) == 0
            print("SCENA " + json.dumps({"ricerca": rid, "gen": gen, "seme": seme, "padre": padre, "punti": p, "nuova": nuova, "n": len(tutte_n) + 1, "u": [round(x, 6) for x in g],
                                         "par": {k: v for k, v in out.items() if k not in ("barche", "ctl", "cont", "car", "pen")}, "cont": out.get("cont"), "ctl": out.get("ctl"), "b": out.get("barche")},
                                        ensure_ascii=False, separators=(",", ":")), flush=True)
            tutte_n.append(1); return {"seme": seme, "u": g, "punti": p, "gen": gen, "sp": -out.get("dMin", 1e9), "nuova": nuova, "n": len(tutte_n)}
        for rid in range(a, z + 1):
            base = 30000 + 1000 * rid; semi = (s for s in __import__("itertools").chain(range(base, base + 1000), range(10_000_000 + 100_000 * rid, 10_100_000 + 100_000 * rid)) if s % MOD == RESTO)  # 6 dic: 1000 semi non bastavano a 400 scene a caso per famiglia F3c; i primi 1000 restano quelli di prima
            mut = random.Random(rid * 1_000_003 + 17); tutte = []; tutte_n.clear()
            pop = [await valuta(next(semi), None, 0, None) for _ in range(POP)]; tutte += pop
            for gen in range(1, GEN):
                if CASO: nuove = [await valuta(next(semi), None, gen, None) for _ in range(FIGLI * TIENI + NUOVE)]; tutte += nuove; continue
                capi = sorted(pop, key=lambda x: (-x["punti"], -x["sp"]))[:TIENI]; figli = []
                for c in capi:
                    for _ in range(FIGLI):
                        u = [abs(x + mut.gauss(0, SCARTO)) for x in c["u"]]; u = [2 - x if x > 1 else x for x in u]; u = [min(x, 1 - 1e-9) for x in u]
                        figli.append(await valuta(c["seme"], u, gen, c["seme"]))
                figli += [await valuta(next(semi), None, gen, None) for _ in range(NUOVE)]
                pop = capi + figli; tutte += figli
            # gruppi delle scene col punteggio più alto (le 20 migliori, una per gruppo)
            gr = []
            for s in sorted(tutte, key=lambda x: -x["punti"]):
                if s["punti"] <= 0: break
                g = next((g for g in gr if distanza(g[0]["u"], s["u"]) < GRUPPO), None)
                if g: g.append(s)
                elif len(gr) < 20: gr.append([s])
            print("GRUPPI " + json.dumps({"ricerca": rid, "gruppi": [{"seme": g[0]["seme"], "gen": g[0]["gen"], "punti": g[0]["punti"], "n": len(g)} for g in gr]}, separators=(",", ":")), flush=True)
            ult = [s for s in tutte if s["gen"] >= GEN - 3]
            print("RIASSUNTO " + json.dumps({"ricerca": rid, "fam": FAM, "cerca": CERCA, "caso": CASO, "scene": len(tutte), "con_punti": sum(s["punti"] > 0 for s in tutte),
                                             "ultime3": len(ult), "ultime3_con_punti": sum(s["punti"] > 0 for s in ult), "max": max(s["punti"] for s in tutte),
                                             "trovato": any(s["nuova"] for s in tutte), "prima_nuova": next((s["n"] for s in tutte if s["nuova"]), None), "nuove": sum(bool(s["nuova"]) for s in tutte)}, separators=(",", ":")), flush=True)
        await br.close()
    print("errori pagina:", errs[:3]); sys.exit(1 if errs else 0)

if __name__ == "__main__": asyncio.run(main())
