# Voce 226, passo 2: il gioco vero, comandato da un programma con risultati sorteggiati (docs/PROPOSTA-MAPPA-AVVENIMENTI.md).
#   V6 la 1.4.98 e il gioco di adesso, stessi semi: salvataggio e finestre identici, passo per passo, in tutte le stagioni e in tutte le tappe di prova
#   V3 quanto spesso esce ogni seguito nel gioco vero, contro lo strumento (carriere.js con solo = 1): entro 5 punti; con meno di 100 casi si riporta e non si giudica
# Dalla 1.5.0 (30 dicembre): il numero di versione si toglie qualunque sia, e il conto dell'usura (stagione.usu) non si confronta, perche' nella 1.4.98 non c'era
# GIOCO=cartella per provare una copia cambiata (il controllo deve accorgersene).
# Uso: python confronto.py [persone=100] [primo seme=226000]   (tre stagioni e venti tappe di prova a persona; STAG=1 TAPPE=0 FINO=3500 per molti casi del nuovo in poco tempo)
import collections, json, os, pathlib, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]; GIOCO = pathlib.Path(os.environ.get("GIOCO", ROOT)); RIF = "v1.4.98"; N = int(sys.argv[1]) if len(sys.argv) > 1 else 100; S0 = int(sys.argv[2]) if len(sys.argv) > 2 else 226000; STAG = int(os.environ.get("STAG", 3)); TAPPE = int(os.environ.get("TAPPE", 20)); FINO = os.environ.get("FINO", "2300")
SEME = """(() => { let s = 1; Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.__seed = v => { s = v; }; })();"""
# tutto in un colpo solo: fra due evaluate la pagina disegna e consuma numeri a caso. d(): i dadi di chi gioca, separati da quelli del gioco
GIOCA = """([seme, stagioni, tappe]) => { let q = seme * 7919 + 13; const d = () => { q = q + 0x6D2B79F5 | 0; let t = Math.imul(q ^ q >>> 15, 1 | q); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const foto = [], fatti = [], el = i => document.getElementById(i), scatta = n => foto.push(n + '|' + JSON.stringify(progress, (k, v) => k === 'usu' ? undefined : v).replace(/1\\.\\d+\\.\\d+/g, 'V') + '|' + (el('torDlg').open ? el('torBody').innerHTML : ''));
  __seed(seme); setModo('carriera'); MEMORIA.setItem(LIV_KEY, 'deriva'); livello = 'deriva'; __sv.fast(0); progress = { done: {}, best: {}, clean: {}, exam: { superato: true, voto: 17, n: 20 }, brevetto: { data: '2026-12-01', nome: 'P' }, dvBenvenuto: '2026-12-01' }; tor = null; torBozza = null; stBozza = null; saveProgress(); showMenu();
  const forza = d(), toc = [0, 0.05, 0.15][Math.floor(d() * 3)], regata = (n, giri) => { const r = [{ fin: 500 + 100 * d() * (1.2 - forza), pp: 0 }]; for (let i = 1; i < n; i++) r.push({ fin: 500 + 100 * d(), pp: 0, ...(d() < toc ? { c: ['s', 't', 'st'][Math.floor(d() * 3)] } : {}) }); const m = r.reduce((a, x) => a + (/t/.test(x.c || '') ? 1 : 0), 0); if (m) r[0][giri ? 'g' : 'pp'] = m; r.forEach(x => { x.fin = Math.round(x.fin * 10) / 10; }); return r; };
  let nuoK = null;
  for (let y = 0; y < stagioni; y++){ progress.stagione = ivnStagione(); stBozza = null; tor = null; torBozza = null; saveProgress(); __sv.torApri(); scatta('inizio');
    const D = progress.diario.nuo; if (D.sc === undefined){ D.sc = d() < 0.67 ? 1 : 0; if (D.sc) D.u = d() < 0.5 ? 1 : 0; nuoK = D.sc ? (D.u ? 'siOk' : 'siKo') : 'no'; saveProgress(); } __sv.torApri(); scatta('tappa');
    let g = 0; while (!progress.stagione.fine && g++ < 20){ tor = progress.torneo = torNuovo(progress.stagione); while (!tor.fine) torRegistra(regata(tor.av.length + 1, false)); tor = null; } scatta('tappe');
    const m = progress.stagione.mig || progress.stagione.fine.mig; if (m){ __sv.torApri(); scatta('migliori'); if (m.p[0] === '*' && d() < 0.6) m.r = { p: 1 + Math.floor(d() * 6), v: m.a[0], x: 0, ...(d() < 0.3 ? { c: [[m.a[1], 't']] } : {}) }; m.da = 0; saveProgress(); }
    if (finAttesa()){ tor = progress.torneo = torNuovoFinale(); while (!tor.fine) torRegistra(regata(6, tor.ris.length >= 2)); tor = null; }
    torBozza = null; __sv.torApri(); scatta('inverno'); const x = progress.diario.inv[progress.diario.inv.length - 1]; fatti.push('inverno ' + x.st); const si = el('invSi'); if (si){ (d() < 0.5 ? si : el('invNo')).click(); scatta('risposta'); }
    if (nuoK && progress.diario.nuo.es){ fatti.push('nuovo ' + nuoK + ' ' + progress.diario.nuo.es); nuoK = null; } }
  for (let k = 0; k < tappe; k++){ const t = tpNuova(), f = 0.15 + 0.85 * d(), ord = () => Array.from({ length: 24 }, (_, i) => ({ fin: Math.round(1000 * (i ? d() : d() * f)) / 10 + 500, pp: 0 })); t.ris[0] = ord(); t.sf = { r: tpPrimo(t, 1) }; t.f = 'r2'; let c;
    if (t.pr === 'sf' && d() < 0.8){ t.acc = 1; const ok = d() < 0.5 ? 1 : 0; Object.assign(t.sf, { ok, d: ok ? Math.floor(d() * 20) : 0 }); tpVoci(t); c = 'sfida ' + (ok ? 'siOk' : 'siKo'); } else if (t.pr === 'campo' && d() < 0.8){ t.acc = 0; const B = MISSIONS[2].bands, z = Math.floor(d() * 4); t.campo = [z ? B[z - 1] - 1 : 900]; tpDice(t); c = 'campo si'; } else t.acc = 0;
    tpMostra(); scatta('regata 2'); t.ris[1] = ord(); tpFine(t); t.f = 'fine'; tpMostra(); scatta('fine tappa'); if (!c) continue; const p = tpClass(t).findIndex(x => x.i === 0) + 1 <= 10 ? 'a' : 'b';
    if (t.acc) fatti.push([c, t.sa, t.off, t.altro, p, t.sf.d >= 10 ? 1 : 0].join(' ')); else fatti.push(c + ' ' + (t.lato === t.g[1].verso ? 'giusto' : 'sbagliato')); }
  return { foto, fatti }; }"""
with sync_playwright() as pw, tempfile.TemporaryDirectory() as td:
    subprocess.run(f"git -C '{ROOT}' archive {RIF} index.html js img | tar -x -C '{td}'", shell=True, check=True); br = pw.chromium.launch(); P = []; err = []
    for root in (td, GIOCO):
        pg = br.new_context(viewport={"width": 1360, "height": 650}).new_page(); pg.add_init_script(SEME); pg.on("pageerror", lambda e: err.append(str(e))); pg.goto((pathlib.Path(root) / "index.html").as_uri() + "?prova#collaudo"); pg.wait_for_timeout(300); P.append(pg)
    v = [p.evaluate("() => VERSIONE") for p in P]; uguali = passi = 0; fatti = []; diversi = []
    for j in range(N):
        a, b = (p.evaluate(GIOCA, [S0 + j, STAG, TAPPE]) for p in P); fatti += b["fatti"]; passi += len(b["foto"]); n = sum(x == y for x, y in zip(a["foto"], b["foto"])); uguali += n
        if n != len(b["foto"]) or len(a["foto"]) != len(b["foto"]): diversi.append((S0 + j, next((x.split("|")[0] for x, y in zip(a["foto"], b["foto"]) if x != y), "lunghezza")))
    br.close()
print(f"V6 gioco {v[0]} contro {v[1]}: {N} persone, {STAG * N} stagioni, {TAPPE * N} tappe di prova; passi identici {uguali} su {passi}; persone diverse {len(diversi)} {diversi[:5]}; errori di pagina {err[:2]}")
C = collections.Counter(fatti); print("   inverni: " + ", ".join(f"{k} {n}" for k, n in sorted(C.items()) if k.startswith("inverno")))
# lo strumento, solo quello che c'e' nel gioco
JS = """const C = require('./carriere.js'); Object.assign(C.CFG, { solo: 1 }); const q = {}; for (const t of Object.keys(C.TAL)) for (let s = 2001; s <= +process.argv[1]; s++) for (const e of C.persona(s, t, 'caso').log) if (e.tipo === 'prop' && e.chiave && ['nuovo', 'sfida', 'campo'].includes(e.id)){ const k = e.id + ' ' + e.chiave, chiavi = [k, ...(e.caso ? [k + ' ' + e.caso] : [])]; for (const c of chiavi){ const z = q[c] = q[c] || { n: 0 }; z.n++; e.alt.forEach(a => { z[a.t] = (z[a.t] || 0) + 1; }); } } console.log(JSON.stringify(q));"""
T = json.loads(subprocess.run(["node", "-e", JS, FINO], cwd=ROOT / "sperimentale/trama", capture_output=True, text=True, check=True).stdout)
def conta(ini, f): L = [x.split() for x in fatti if x.startswith(ini + " ")]; return sum(f(x) for x in L), len(L)
R = []
for k in ("siOk", "siKo", "no"): R += [(f"nuovo {k}", "e il Molo", lambda x: x[2] == "molo")] + ([(f"nuovo {k}", "nel tuo circolo", lambda x: x[2] == "cresce")] if k == "siOk" else [])
for k in ("siOk", "siKo"): R += [(f"sfida {k}", "lo viene a sapere", lambda x: x[2] != "0"), (f"sfida {k}", "prima della seconda", lambda x: x[2] == "1"), (f"sfida {k}", "barca sopra", lambda x: x[3] == "1"), (f"sfida {k}", "manda un altro", lambda x: x[4] == "1")]
R += [("campo si", "ha indovinato", lambda x: x[2] == "giusto")]; male = giudicate = 0
for ini, t, f in R:
    a, n = conta(ini, f); z = T[ini]; b = sum(m for k, m in z.items() if t in k); pa, pb = 100 * a / max(1, n), 100 * b / z["n"]; giud = min(n, z["n"]) >= 100; ok = abs(pa - pb) <= 5; male += giud and not ok; giudicate += giud
    print(f"V3 {'OK     ' if giud and ok else 'DIVERSO' if giud else 'pochi  '} {ini:11s} {t:22s} gioco {pa:5.1f} ({n}), strumento {pb:5.1f} ({z['n']}), scarto {pa - pb:+.1f}")
# V3b (aggiunta dopo il primo giro): offerta e «manda un altro» dipendono da posto e distacco, e i giocatori dei due programmi non sono gli stessi; qui a parita' di situazione
for k in ("siOk", "siKo"):
    for caso, nome in (("a1", "primi 10, netta"), ("a0", "primi 10"), ("b1", "oltre il 10°, netta"), ("b0", "oltre il 10°")):
        L = [x for x in (y.split() for y in fatti) if x[:2] == ["sfida", k] and x[5] + x[6] == caso]; z = T.get(f"sfida {k} {caso}")
        if not L or not z: continue
        for t, i, sapeva in (("barca sopra", 3, False), ("manda un altro", 4, True)):
            M = [x for x in L if x[2] != "0"] if sapeva else L; n = z["n"] if not sapeva else sum(m for c, m in z.items() if "viene a sapere" in c); a = sum(x[i] == "1" for x in M); b = sum(m for c, m in z.items() if t in c)
            if min(len(M), n) >= 100: print(f"V3b sfida {k} {nome:20s} {t + (' (se lo sa)' if sapeva else ''):28s} gioco {100 * a / len(M):5.1f} ({len(M)}), strumento {100 * b / n:5.1f} ({n}), scarto {100 * a / len(M) - 100 * b / n:+.1f}")
print(f"V3 fuori dai 5 punti: {male} su {giudicate} giudicati" + ("" if giudicate else ": NIENTE DA GIUDICARE, servono più persone")); sys.exit(1 if diversi or err or male or not passi or not giudicate else 0)
