# Controprove dei collaudi («test dei test», docs/PROPOSTA-TEST-DEI-TEST.md, 1 novembre 2026).
# Per ogni riga della tabella CONTROPROVE: copia del gioco (index.html, js/, fonts/) e dei collaudi (tests/, senza output) in
# tests/output/controprove/<ora>/<id>/ (dentro il repository, così i collaudi che leggono versioni vecchie con git funzionano),
# una sostituzione nel codice del gioco della copia (sorgente.copia: il pezzo deve comparire una volta sola), poi il collaudo
# lanciato dalla copia. Il gioco vero non si tocca mai.
#   mutante: un difetto messo apposta; il collaudo DEVE cadere (codice d'uscita diverso da 0) e, se la riga lo dice, deve
#            cadere il controllo indicato (una riga d'uscita con «FALLITO»/«NO»/«ERRORE» che contiene quel testo).
#   neutra:  una modifica che non cambia il comportamento (un commento); il collaudo DEVE restare OK.
# Le sostituzioni sono state scritte prima di lanciarle, partendo da cosa dice la regola o la proposta (non dal collaudo);
# una controprova che non dà l'esito atteso non si toglie: si riporta.
# Uso: .venv-collaudi/bin/python tests/controprove.py                 tutte, una alla volta
#      .venv-collaudi/bin/python tests/controprove.py --parallelo 3   fino a 3 insieme
#      .venv-collaudi/bin/python tests/controprove.py --solo giri     solo le righe il cui id contiene «giri»
#      .venv-collaudi/bin/python tests/controprove.py --elenco        stampa la tabella senza lanciare niente
#      .venv-collaudi/bin/python tests/controprove.py --solo a-,b-   più filtri, separati da virgole (voce 170)
#      .venv-collaudi/bin/python tests/controprove.py --matrice v170a  i collaudi del gruppo in JSON (per il lavoro di GitHub, controprove.yml)
#      .venv-collaudi/bin/python tests/controprove.py --prova     prova dello strumento: un mutante vero, una neutra, un mutante finto (deve risultare non preso)
#      .venv-collaudi/bin/python tests/controprove.py --scadute   non lancia niente: dice quali rotture non trovano piu' il loro pezzo nel gioco (python3 basta)
#      --tieni lascia le copie (di norma si cancellano, salvo quelle con un esito diverso dall'atteso)
# Esce con 1 se una controprova non dà l'esito atteso.
import concurrent.futures, datetime, json, os, pathlib, shutil, subprocess, sys, time
import sorgente

QUI = pathlib.Path(__file__).resolve().parent
ROOT = QUI.parent
PY = str(ROOT / ".venv-collaudi" / "bin" / "python")

NEUTRA_JS = ("  // ---- chi cede (1.0.40", "  // controprova neutra: questo commento non cambia niente\n  // ---- chi cede (1.0.40")
NEUTRA_MOTORE = ("const BOAT = {", "// controprova neutra: questo commento non cambia niente\nconst BOAT = {")
NEUTRA_HTML = ('<aside class="panel">', '<!-- controprova neutra -->\n  <aside class="panel">')

# 16 novembre 2026: i difetti M1-M12 di docs/PER-FABLE.md (codice delle 1.3.x)
M1 = ("o.fin < b.fin).length + b.pp * pen));", "o.fin < b.fin).length + 0 * b.pp * pen));")
M2 = ("sc = p.length >= TOR_N ? p.indexOf(Math.max(...p)) : -1;", "sc = -1;")
M3 = ("if (g.cum < GIRO_GRADI || S.tacks <= g.tk || S.gybesC + S.gybesV <= g.gy) return;", "if (g.cum < GIRO_GRADI || S.tacks <= g.tk) return;")
M4 = ("if (tA !== tB) return { cede: tA < 0 ? A : B, regola: 10 };", "if (tA !== tB) return { cede: tA < 0 ? B : A, regola: 10 };")
M6 = ("spOfferteDa(tutti ? [c.g, Math.min(4, c.g + 1)]", "spOfferteDa(tutti ? [c.g, c.g]")
M7 = ("w = { t0: a.s, t1: b.s, m: b.d - a.d };", "w = { t0: a.s + 10, t1: b.s + 10, m: b.d - a.d };")
M8 = ("/* 1.3.3: il coach solo con la rotta ottimale */ releaseKeys(); finShow();", "/* 1.3.3: il coach solo con la rotta ottimale */ releaseKeys();")
M9 = ("!LESSONS[li].nascosta && !LESSONS[li].livello && bancaEsame(li).length);", "!LESSONS[li].nascosta && !LESSONS[li].livello && li !== 3 && bancaEsame(li).length);")
M10 = ('      <div class="feedback pending" id="lFeedback"></div>', '      <div class="feedback pending" id="lFeedback" style="margin-bottom:30px"></div>')
M11 = ('cl.filter(x => x.id !== "*" && x.id !== "@").slice(0, 5).map(x => x.id);', 'cl.filter(x => x.id !== "*" && x.id !== "@").slice(1, 6).map(x => x.id);')
M12 = ("hullScale: 0.93, ", "hullScale: 0.9765, ")

# id, tipo, comando (relativo a tests/), sostituzioni, testo del controllo che deve cadere (o None), cosa rappresenta
CONTROPROVE = [
    ("polare-mut", "mutante", ["fisica/confronta.js", "polare.js"], [("sailArea: 7.92,", "sailArea: 8.712,")], None,
     "area della vela della 1a +10%"),
    ("polare-neu", "neutra", ["fisica/confronta.js", "polare.js"], [NEUTRA_MOTORE], None, "commento nel motore"),
    ("raffiche-mut", "mutante", ["fisica/confronta.js", "raffiche_e_virate.js"], [("mass: 160,", "mass: 176,")], None,
     "massa della barca +10%"),
    ("raffiche-neu", "neutra", ["fisica/confronta.js", "raffiche_e_virate.js"], [NEUTRA_MOTORE], None, "commento nel motore"),
    ("impronta1b-mut", "mutante", ["fisica/impronta1b.js"], [("hullKq: 400,", "hullKq: 401,")], None,
     "barca dell'1b: acqua contro lo scafo che ruota 400 → 401 (la stessa di --cambia)"),
    ("impronta1b-neu", "neutra", ["fisica/impronta1b.js"], [NEUTRA_MOTORE], None, "commento nel motore"),
    ("regole-mut11", "mutante", ["collaudo_regole.py"], [("return { cede: lat * tA > 0 ? B : A, regola: 11 };", "return { cede: lat * tA > 0 ? A : B, regola: 11 };")], None,
     "regola 11 rovesciata: cede la barca sottovento invece della sopravento"),
    ("regole-mut13", "mutante", ["collaudo_regole.py"], [("if (!!A.virando !== !!B.virando) return { cede: A.virando ? A : B, regola: 13 };", "if (false) return { cede: A.virando ? A : B, regola: 13 };")], None,
     "regola 13 spenta: chi vira non cede più"),
    ("regole-neu", "neutra", ["collaudo_regole.py"], [NEUTRA_JS], None, "commento in regate.js"),
    # 8 dic 2026 (voce 169 B): collaudo_rotta ha un esito automatico; il mutante allarga la tolleranza della rotta da 6° a 60° (a mani ferme si completa)
    ("rotta-mut", "mutante", ["collaudo_rotta.py"], [("Math.abs(norm180(S.h - S.course)) < 6 && I.kn > 2, hold: 8", "Math.abs(norm180(S.h - S.course)) < 60 && I.kn > 2, hold: 8")], "R1",
     "tolleranza della rotta 60° invece di 6°"),
    ("rotta-neu", "neutra", ["collaudo_rotta.py"], [NEUTRA_JS], None, "commento in regate.js"),
    # 8 dic 2026 (voce 169 B): collaudo_fasce ha un esito automatico; il mutante non fa mai finire la prova 5 (la linea d'arrivo non conta)
    ("fasce-mut", "mutante", ["collaudo_fasce.py", "2", "15"], [("if (f >= 0){ reached = true; S.time -= (1 - f) * dt; }", "if (f >= 0 && missionIdx !== 4){ reached = true; S.time -= (1 - f) * dt; }")], "F1",
     "la prova 5 non finisce mai"),
    ("fasce-neu", "neutra", ["collaudo_fasce.py", "2", "15"], [NEUTRA_JS], None, "commento in regate.js"),
    # 8 dic 2026 (voce 169 B): collaudo_pilota_lezioni --veloce esce con 1 se c'è un caso da guardare; il mutante chiede 80 s in rotta invece di 8 (lezione 2)
    ("pillez-mut", "mutante", ["collaudo_pilota_lezioni.py", "--veloce", "--solo", "2"], [("Math.abs(norm180(S.h - S.course)) < 6 && I.kn > 2, hold: 8", "Math.abs(norm180(S.h - S.course)) < 6 && I.kn > 2, hold: 80")], None,
     "«Tenere la rotta» chiede 80 s invece di 8"),
    ("pillez-neu", "neutra", ["collaudo_pilota_lezioni.py", "--veloce", "--solo", "2"], [NEUTRA_JS], None, "commento in regate.js"),
    # 8 dic 2026 (voce 169 B): collaudo_partenze giudica anche ritardi e geometria (P0-P6); il mutante manda i rivali 25 m dietro la linea dopo lo sparo
    ("partenze-mut", "mutante", ["collaudo_partenze.py"], [("fromWF(clamp(bx * 0.6, -LINE_HALF + 8, LINE_HALF - 8), -25)", "fromWF(clamp(bx * 0.6, -LINE_HALF + 8, LINE_HALF - 8), 25)")], "P4",
     "dopo lo sparo i rivali puntano dietro la linea"),
    # 8 dic 2026 (voce 169 B): A1i dell'allenamento decide anche in Firefox; il mutante d4 (vento dell'allenamento mezzo nodo più forte) deve far cadere A1i
    ("allen-mut", "mutante", ["collaudo_allenamento.py", "A1"], [("all: !!tor.all, wind: g.wind, tws: g.tws, gusts: 1,", "all: !!tor.all, wind: g.wind, tws: tor.all ? g.tws + 0.5 : g.tws, gusts: 1,")], "A1i",
     "vento dell'allenamento mezzo nodo più forte del torneo"),
    ("allen-neu", "neutra", ["collaudo_allenamento.py", "A1"], [NEUTRA_JS], None, "commento in regate.js"),
    ("giri-mut", "mutante", ["collaudo_giri.py", "12"], [("G.done = G.giroDir && v !== G.giroDir ? G.base + 1 : G.done + 1;", "G.done = G.need;")], "B1",
     "un giro solo estingue tutto il debito (la 44.2 ne vuole due)"),
    ("giri-neu", "neutra", ["collaudo_giri.py", "12"], [NEUTRA_JS], None, "commento in regate.js"),
    ("boa-mut", "mutante", ["collaudo_boa.py", "12"], [("R.boaTocc[key] = R.t; R.nBoa = (R.nBoa || 0) + 1; giriDebito(1);", "R.boaTocc[key] = R.t; R.nBoa = (R.nBoa || 0) + 1; giriDebito(0);")], None,
     "toccare una boa non dà il giro di penalità (regola 31)"),
    ("boa-neu", "neutra", ["collaudo_boa.py", "12"], [NEUTRA_JS], None, "commento in regate.js"),
    ("regola21-mut", "mutante", ["collaudo_regola21.py", "12"], [("if ((sa !== 0) !== (sb !== 0)) return { cede: sa ? A : B, regola: sa || sb };", "if (false) return { cede: sa ? A : B, regola: sa || sb };")], None,
     "regole 21.1 e 21.2 spente: chi sconta o torna dietro la linea non cede"),
    ("regola21-neu", "neutra", ["collaudo_regola21.py", "12"], [NEUTRA_JS], None, "commento in regate.js"),
    ("giriavv-mut", "mutante", ["collaudo_giri_avversari.py", "120"], [("if (!(b.gDebt > 0) || b.fin !== null || b.dnf || (R.t >= 0 && b.leg < 1) || b.ocs){ if (b.gCum != null)", "if (true || !(b.gDebt > 0) || b.fin !== null || b.dnf || (R.t >= 0 && b.leg < 1) || b.ocs){ if (b.gCum != null)")], None,
     "gli avversari non fanno mai i giri (120 regate, come nel giro)"),
    # 16 novembre 2026 (DA-FARE voce 46, dopo la correzione del G3): provata a mano prima di entrare qui, Chromium, 120 regate: 24 coppie di giri su 24 in versi opposti, G3 cade
    ("giriavv-verso", "mutante", ["collaudo_giri_avversari.py", "120"], [("b.gFatti = (b.gFatti || 0) + 1; b.gCum = 0; b.gTk = 0; b.gGy = 0;", "b.gFatti = (b.gFatti || 0) + 1; b.gCum = 0; b.gTk = 0; b.gGy = 0; b.gV = -b.gV;")], "G3",
     "dopo ogni giro fatto l'avversario cambia verso (44.2: i giri di una penalità nello stesso verso)"),
    ("giriavv-neu", "neutra", ["collaudo_giri_avversari.py", "120"], [NEUTRA_JS], None, "commento in regate.js (120 regate, come nel giro)"),
    # aggiunta dopo il primo lancio (1 novembre 2026, dichiarata in PROPOSTA-TEST-DEI-TEST.md §9): con 12 regate G4 vede 7 casi e ne vuole 15,
    # quindi la neutra a 12 regate cade per il minimo di casi, non per un difetto. 16 novembre 2026: anche 40 non bastano più (dalla 1.3.10 meno contatti con colpa dei rivali); le due righe giriavv usano le 120 regate del giro
    # ("giriavv-neu40", "neutra", ["collaudo_giri_avversari.py", "40"], [NEUTRA_JS], None, "commento in regate.js (40 regate, come nel giro)"),   # 16 novembre 2026: tolta, con 40 regate i casi non bastano più (dal giro si lancia con 120: riga giriavv-neu)
    ("segnali-mut", "mutante", ["collaudo_segnali.py"], [("b.X = R.t >= 0 && R.t < X_MAX && !!R.xSet && R.xSet.some(o => o.ocs && o.fin === null && !o.dnf);", "b.X = R.t >= 0 && R.t < X_MAX && !!R.xSet;")], None,
     "la X resta su anche quando le barche richiamate sono tornate (29.1)"),
    ("segnali-neu", "neutra", ["collaudo_segnali.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("contatto-mut", "mutante", ["collaudo_contatto_vero.py"], [("if (d > LB + 0.2) continue; const mtv = hullOverlap(A.S, B.S); if (!mtv) continue;", "if (d > LB + 0.2) continue; const mtv = hullOverlap(A.S, B.S) || { nx: 0, ny: 1, pen: 0 };")], None,
     "nell'1b il contatto scatta a 4,4 m fra i centri anche senza scafi che si toccano"),
    ("contatto-neu", "neutra", ["collaudo_contatto_vero.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("semaforo-mut", "mutante", ["collaudo_semaforo.py"], [('return c.cede !== me ? "verde" : (c.base || c).cede === me ? "rosso" : "giallo"; }', 'return c.cede !== me ? "rosso" : (c.base || c).cede === me ? "verde" : "giallo"; }')], None,
     "semaforo con i colori scambiati"),
    ("semaforo-neu", "neutra", ["collaudo_semaforo.py"], [NEUTRA_JS], None, "commento in regate.js"),
    # aggiunte dopo il primo lancio (1 novembre 2026), per i collaudi appena diventati chiari; scritte prima di lanciarle
    ("lezioni-mut", "mutante", ["collaudo_lezioni.py"], [("cond: I => I.twa < 40 && I.kn < 1.5, hold: 0.5,", "cond: I => I.twa < 5 && I.kn < 1.5, hold: 0.5,")], "orzare fino all'angolo morto",
     "passo 1.8 che chiede la prua a 5° dal vento invece di 40°"),
    ("lezioni-neu", "neutra", ["collaudo_lezioni.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("giroboa-mut", "mutante", ["collaudo_giro_boa.py"], [('if (k < 0){ S.wrongMarks = (S.wrongMarks || 0) + 1; regAdd("wrongMarks"); }', 'if (false){ S.wrongMarks = (S.wrongMarks || 0) + 1; regAdd("wrongMarks"); }')], "giri sbagliati",
     "la boa girata dal lato sbagliato non viene più contata come errore"),
    ("giroboa-neu", "neutra", ["collaudo_giro_boa.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("strambata-mut", "mutante", ["collaudo_strambata.py", "15", "10"], [("GYBE_KICK * STRAMBATA.spinta", "GYBE_KICK")], None,
     "il colpo del boma della Deriva torna intero, come nella 1.4.85 (15 nodi: non deve scuffiare)"),
    ("strambata-fiocco-mut", "mutante", ["collaudo_virata_fiocco.py"], [("GYBE_KICK * STRAMBATA.spinta", "GYBE_KICK")], None,
     "il colpo del boma torna intero anche nel Fiocco (V3, 16 nodi: non deve scuffiare)"),
    ("strambata-neu", "neutra", ["collaudo_strambata.py", "15", "10"], [NEUTRA_JS], None, "commento in regate.js"),
    ("pannello-mut", "mutante", ["collaudo_pannello.py", "1360", "650"], [('    <section class="card" id="lesson" hidden>', '    <p style="margin:0;height:40px">controprova: una riga in più</p>\n    <section class="card" id="lesson" hidden>')], None,
     "40 px in più in cima al pannello"),
    ("pannello-neu", "neutra", ["collaudo_pannello.py", "1360", "650"], [NEUTRA_HTML], None, "commento nella pagina"),
    # 16 novembre 2026 (docs/PER-FABLE.md §1, docs/MUTAZIONI.md): i 12 difetti M1-M12 sul codice delle 1.3.x; sostituzioni scritte prima di lanciarle.
    # Stesso difetto, più collaudi: una riga per collaudo. Le neutre (f16n-) dicono se il collaudo è verde sul gioco vero.
    ("f16-m1-torneo", "mutante", ["collaudo_torneo.py"], [M1], None, "M1 torPunti: la penalità sul punteggio non si somma"),
    # ("f16-m1-pentesto", "mutante", ["collaudo_penalita_testo.py"], [M1], None, "M1 torPunti: la penalità sul punteggio non si somma"),   # 16 novembre 2026: tolta, questo collaudo non può vedere questo difetto (docs/MUTAZIONI.md, note 1-3)
    ("f16-m2-torneo", "mutante", ["collaudo_torneo.py"], [M2], None, "M2 torSerie: lo scarto non si toglie"),
    ("f16-m3-giri", "mutante", ["collaudo_giri.py"], [M3], None, "M3 giriPenalita: un giro vale anche senza strambata"),
    # ("f16-m3-provagiri", "mutante", ["collaudo_prova_giri.py"], [M3], None, "M3 giriPenalita: un giro vale anche senza strambata"),   # 16 novembre 2026: tolta, questo collaudo non può vedere questo difetto (docs/MUTAZIONI.md, note 1-3)
    ("f16-m4-regole", "mutante", ["collaudo_regole.py"], [M4], None, "M4 chiCede: regola 10 rovesciata (cede chi ha mure a dritta)"),
    ("f16-m4-senzacolpa", "mutante", ["collaudo_contatto_senza_colpa.py"], [M4], None, "M4 chiCede: regola 10 rovesciata"),
    # ("f16-m4-registro", "mutante", ["collaudo_registro.py"], [M4], None, "M4 chiCede: regola 10 rovesciata"),   # 16 novembre 2026: tolta, questo collaudo non può vedere questo difetto (docs/MUTAZIONI.md, note 1-3)
    ("f16-m6-sponsor", "mutante", ["collaudo_sponsor.py"], [M6], None, "M6 spFineStagione: con tutti gli obiettivi non arriva il gradino sopra"),
    ("f16-m7-coach", "mutante", ["collaudo_coach.py"], [M7], None, "M7 coaClou: finestra del clou 10 s più tardi"),
    ("f16-m8-moviola", "mutante", ["collaudo_moviola.py"], [M8], None, "M8 rivChiudi: niente ritorno alla schermata di fine regata"),
    ("f16-m9-esame", "mutante", ["collaudo_esame.py"], [M9], None, "M9 lezioniEsame: la lezione 4 (indice 3) esce dall'esame"),
    ("f16-m9-derlez", "mutante", ["collaudo_deriva_lezioni.py"], [M9], None, "M9 lezioniEsame: la lezione 4 (indice 3) esce dall'esame"),
    ("f16-m10-panlez", "mutante", ["collaudo_pannello_lezioni.py"], [M10], None, "M10 pagina: 30 px di margine in più nel pannello delle lezioni"),
    ("f16-m11-finale", "mutante", ["collaudo_finale.py"], [M11], None, "M11 finale: rivali dal 2° al 6° invece che dal 1° al 5°"),
    ("f16-m12-polare", "mutante", ["fisica/confronta.js", "polare.js"], [M12], None, "M12 motore: resistenza dello scafo +5%"),
    ("f16-m12-impronta", "mutante", ["fisica/impronta1b.js"], [M12], None, "M12 motore: resistenza dello scafo +5%"),
    ("f16n-torneo", "neutra", ["collaudo_torneo.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("f16n-pentesto", "neutra", ["collaudo_penalita_testo.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("f16n-giri", "neutra", ["collaudo_giri.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("f16n-provagiri", "neutra", ["collaudo_prova_giri.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("f16n-senzacolpa", "neutra", ["collaudo_contatto_senza_colpa.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("f16n-registro", "neutra", ["collaudo_registro.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("f16n-superata", "neutra", ["collaudo_deriva_superata.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("f16n-sponsor", "neutra", ["collaudo_sponsor.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("f16n-coach", "neutra", ["collaudo_coach.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("f16n-moviola", "neutra", ["collaudo_moviola.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("f16n-esame", "neutra", ["collaudo_esame.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("f16n-derlez", "neutra", ["collaudo_deriva_lezioni.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("f16n-panlez", "neutra", ["collaudo_pannello_lezioni.py"], [NEUTRA_HTML], None, "commento nella pagina"),
    ("f16n-finale", "neutra", ["collaudo_finale.py"], [NEUTRA_JS], None, "commento in regate.js"),
    # 9 dic 2026 (voce 170, docs/PROPOSTA-VOCE-170.md), gruppo a: salvataggi e carriera. Un mutante e una neutra per collaudo, scritti dai criteri
    # in testa al collaudo (non da come è fatto) prima di lanciarli. Si lanciano a gruppi su GitHub (.github/workflows/controprove.yml, un lavoro per collaudo e browser).
    ("v170a-ricarica-mut", "mutante", ["collaudo_ricarica.py"], [("if (v && v in SUONI_LIV) suoniLiv = v;", "if (false && v in SUONI_LIV) suoniLiv = v;")], None,
     "la scelta «Suoni» non si ricorda dopo F5"),
    ("v170a-ricarica-neu", "neutra", ["collaudo_ricarica.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170a-carriera-mut", "mutante", ["collaudo_carriera.py"], [('m === "carriera" ? ["scuolaVelaCarriera.v1", "scuolaVelaGhostCarriera.v1"]', 'm === "carriera" ? ["scuolaVelaSim.v1", "scuolaVelaGhost.v1"]')], None,
     "K1: carriera e gioco libero nello stesso salvataggio"),
    ("v170a-carriera-neu", "neutra", ["collaudo_carriera.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170a-carriera_file-mut", "mutante", ["collaudo_carriera_file.py"], [('ghosts = f.ghosts && typeof f.ghosts === "object" ? f.ghosts : {};', "ghosts = {};")], None,
     "C1: caricando una carriera i fantasmi del file si perdono"),
    ("v170a-carriera_file-neu", "neutra", ["collaudo_carriera_file.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170a-carriera_intera-mut", "mutante", ["collaudo_carriera_intera.py"], [("{ superato: true, voto: qz.score, n, data: oggi() }", "{ superato: true, voto: qz.score - 1, n, data: oggi() }")], None,
     "I1: l'esame superato si salva con un punto in meno"),
    ("v170a-carriera_intera-neu", "neutra", ["collaudo_carriera_intera.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170a-medaglie-mut", "mutante", ["collaudo_medaglie.py"], [("if (sec <= b[k]) return k + 1;", "if (sec <= b[k]) return Math.min(3, k + 2);")], None,
     "M3d: ogni medaglia scende di un gradino (oro → argento, argento → bronzo)"),
    ("v170a-medaglie-neu", "neutra", ["collaudo_medaglie.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170a-libretto-mut", "mutante", ["collaudo_libretto.py"], [('cono: Math.floor(MERITI[1][2] * VIS.reduce((a, i) => { const s = p.quiz?.["q" + i], q = quizDi(i); return a + (s === undefined ? 0 : s * 5 >= q.length * 4 ? 2', 'cono: Math.floor(MERITI[1][2] * VIS.reduce((a, i) => { const s = p.quiz?.["q" + i], q = quizDi(i); return a + (s === undefined ? 0 : s * 5 >= q.length * 3 ? 2')], None,
     "L1: Conoscenza dà 2 punti dal 60% invece che dall'80%"),
    ("v170a-libretto-neu", "neutra", ["collaudo_libretto.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170a-stagione-mut", "mutante", ["collaudo_stagione.py"], [("if (a.tot !== b.tot) return a.tot - b.tot;", "if (a.tot !== b.tot) return b.tot - a.tot;")], None,
     "Z3: la classifica del circuito mette primo chi ha più punti"),
    ("v170a-stagione-neu", "neutra", ["collaudo_stagione.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170a-bacheca-mut", "mutante", ["collaudo_bacheca.py"], [("mi.l <= BAC_LINEA;", "mi.l < BAC_LINEA;")], None,
     "T1: la partenza perfetta esclude chi passa la linea a 1,0 s esatti"),
    ("v170a-bacheca-neu", "neutra", ["collaudo_bacheca.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v172-premi-mut-fair", "mutante", ["collaudo_premi_perche.py", "--veloce"], [('if (r.slice(1).some(o => (o.c || "").includes("t"))) colpe.push(k);', 'if (r.slice(1).some(o => (o.c || "").includes("zz"))) colpe.push(k);')], None,
     "P1: il Fair play ignora la lettera «colpa tua»"),
    ("v172-premi-mut-giri", "mutante", ["collaudo_premi_perche.py", "--veloce"], [("if (o.pp || o.g || o.dsq) pen.push(k);", "if (o.pp || o.dsq) pen.push(k);")], None,
     "P1: Senza penalità ignora i giri di penalità"),
    ("v170e-marcatura-mut", "mutante", ["collaudo_marcatura.py", "altri"], [('", barca " + COLORI_BARCA[R.marca - 1] + ", potrebbe marcarti', '", barca " + COLORI_BARCA[R.marca] + ", potrebbe marcarti')], None,
     "K9: la frase della marcatura nomina la barca sbagliata (la parte «altri», l'unica nel giro; K1 sta nel banco di 36 minuti, fuori da ogni giro)"),
    ("v170e-marcatura-neu", "neutra", ["collaudo_marcatura.py", "altri"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170f-ritiro_provvisorio-mut", "mutante", ["collaudo_ritiro_provvisorio.py"], [("const si = p.k === tor.ris.length; if (si) torRegistra(p.r, null, p.u); else saveProgress();", "const si = false; if (si) torRegistra(p.r, null, p.u); else saveProgress();")], None,
     "P1: alla riapertura il ritiro provvisorio non viene registrato"),
    ("v170f-ritiro_provvisorio-neu", "neutra", ["collaudo_ritiro_provvisorio.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170f-storico_frase-mut", "mutante", ["collaudo_storico_frase.py"], [("if (c >= STO_SOGLIA && c > v){ m = n; v = c; }", "if (c > STO_SOGLIA && c > v){ m = n; v = c; }")], None,
     "R7: la frase compare con 3 regate con contatto invece di 2"),
    ("v170f-storico_frase-neu", "neutra", ["collaudo_storico_frase.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170f-rotta_leggibile-mut", "mutante", ["collaudo_rotta_leggibile.py", "--semi", "2"], [("const ROT_FILO = 60;", "const ROT_FILO = 90;")], None,
     "L1/L2: i fili della rotta ottimale ogni 90 s invece che a minuto pieno"),
    ("v170f-rotta_leggibile-neu", "neutra", ["collaudo_rotta_leggibile.py", "--semi", "2"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170g-carattere-mut", "mutante", ["collaudo_carattere.py"], [('const MIX_CAR_ZONALE = ["aggressiva", "aggressiva", "aggressiva", "prudente", "prudente", "prudente", "normale", "normale", "normale", "normale"];', 'const MIX_CAR_ZONALE = ["aggressiva", "aggressiva", "aggressiva", "prudente", "prudente", "normale", "normale", "normale", "normale", "normale"];')], None,
     "A-K2: nel gruppo zonale nascono 2 prudenti e 5 normali invece di 3 e 4"),
    ("v170g-carattere-neu", "neutra", ["collaudo_carattere.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170g-momenti-mut", "mutante", ["collaudo_momenti.py", "9001", "9040"], [('nome: riv.boeT.some(b => Math.abs(b - tm) <= DEC_BOA) ? "il giro di boa" : "la " + tipo + " pulita" }', 'nome: riv.boeT.some(b => Math.abs(b - tm) <= DEC_BOA) ? "la " + tipo + " pulita" : "il giro di boa" }')], None,
     "D5: «giro di boa» a rovescio (compare quando la boa NON è girata entro 10 s)"),
    ("v170g-momenti-neu", "neutra", ["collaudo_momenti.py", "9001", "9040"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170g-aiuto_scarso-mut", "mutante", ["collaudo_aiuto_scarso.py"], [('(opt.scarso === "regate" && (!R.tor || R.all))', '(opt.scarso === "regate")')], None,
     "S3: l'aiuto «scarso/buono» compare anche nel torneo con l'opzione «regate»"),
    ("v170g-aiuto_scarso-neu", "neutra", ["collaudo_aiuto_scarso.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170g-registrazione-mut", "mutante", ["collaudo_registrazione.py", "8"], [("const REG_HZ = 10, PEZZO_0 = 120", "const REG_HZ = 5, PEZZO_0 = 120")], None,
     "A: le righe S e B della registrazione sono 5 al secondo invece di 10"),
    ("v170g-registrazione-neu", "neutra", ["collaudo_registrazione.py", "8"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170g-registrazioni_ricche-mut", "mutante", ["collaudo_registrazioni_ricche.py"], [("const REG_DOPO = 60;", "const REG_DOPO = 5;")], None,
     "G4: dopo l'arrivo del giocatore la registrazione si chiude dopo 5 s invece che 60"),
    ("v170g-registrazioni_ricche-neu", "neutra", ["collaudo_registrazioni_ricche.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170e-timone2-mut", "mutante", ["collaudo_timone2.py"], [("const RUD2_SICURA = 35 / 45;", "const RUD2_SICURA = 30 / 45;")], None,
     "2: la sola freccia porta la barra fino a 30° invece di 35°"),
    ("v170e-timone2-neu", "neutra", ["collaudo_timone2.py"], [NEUTRA_MOTORE], None, "commento nel motore"),
    ("v170e-raddrizzata-mut", "mutante", ["collaudo_raddrizzata.py"], [("const RADD2 = { t: 10, tAI: 15, twa: 90 };", "const RADD2 = { t: 6, tAI: 15, twa: 90 };")], None,
     "R1: la barca si raddrizza dopo 6 s invece di 10"),
    ("v170e-raddrizzata-neu", "neutra", ["collaudo_raddrizzata.py"], [NEUTRA_MOTORE], None, "commento nel motore"),
    ("v170e-salti2-mut", "mutante", ["collaudo_salti2.py"], [("const SALTI2 = { amp: [12, 15],", "const SALTI2 = { amp: [5, 8],")], None,
     "2: il vento gira di 5-8° invece di 12-15° (meno di 16° fra minimo e massimo)"),
    ("v170e-salti2-neu", "neutra", ["collaudo_salti2.py"], [NEUTRA_MOTORE], None, "commento nel motore"),
    ("v170e-cambia_vento-mut", "mutante", ["collaudo_cambia_vento.py"], [('$("rWind").hidden = (rc.tor && !rc.all) || !!es || !!rc.tp;', '$("rWind").hidden = !!es || !!rc.tp;')], None,
     "«Cambia vento» compare anche nel torneo"),
    ("v170e-cambia_vento-neu", "neutra", ["collaudo_cambia_vento.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170i-boma2-mut", "mutante", ["collaudo_boma2.py"], [('S.boom = push ? BOMA2.angle : boom;', 'S.boom = push ? BOMA2.angle - 20 : boom;')], None,
     'col boma spinto (Z) il boma sta a 60° invece di 80° (criterio 2)'),
    ("v170i-boma2-neu", "neutra", ["collaudo_boma2.py"], [NEUTRA_MOTORE], None, "commento in motore.js"),
    ("v170i-boma_poppa-mut", "mutante", ["collaudo_boma_poppa.py", "tutto", "101-120"], [('&& A > 180 - ister) ? S.boomSide', '&& A > 180 + ister) ? S.boomSide')], None,
     'isteresi del boma in poppa spenta: cambia lato appena il vento passa da dietro (B2)'),
    ("v170i-boma_poppa-neu", "neutra", ["collaudo_boma_poppa.py", "tutto", "101-120"], [NEUTRA_MOTORE], None, "commento in motore.js"),
    ("v170i-raffiche_al_via-mut", "mutante", ["collaudo_raffiche_al_via.py"], [("if (level && zona && RAFF_CAMPO) return;", "if (level && zona && RAFF_CAMPO){ for (const [d, l] of [[22, -14], [45, 18], [70, -6], [95, 25]]) spawnGust(d, l, true); return; }")], None,
     "al via quattro raffiche tutte sulla barca, com'era nella 1.3.39 (V1)"),
    ("v170i-raffiche_al_via-neu", "neutra", ["collaudo_raffiche_al_via.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170i-scotta_automatica-mut", "mutante", ["collaudo_scotta_automatica.py", "101-120"], [('if (autoSheetAttiva() && allowSheet && (keys.has("ArrowUp")', 'if (false && autoSheetAttiva() && allowSheet && (keys.has("ArrowUp")')], None,
     'i tasti della scotta non spengono più la scotta automatica (A4)'),
    ("v170i-scotta_automatica-neu", "neutra", ["collaudo_scotta_automatica.py", "101-120"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170i-moto_mare-mut", "mutante", ["collaudo_moto_mare.py"], [('const hy = -Math.sin(wv.pitch * D2R) * 5.5;', 'const hy = -Math.sin(0 * wv.pitch * D2R) * 5.5;')], None,
     "la barca disegnata non beccheggia più sull'onda (in poppa il beccheggio deve essere il doppio del rollio)"),
    ("v170i-moto_mare-neu", "neutra", ["collaudo_moto_mare.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170l-moviola_vento-mut", "mutante", ["collaudo_moviola_vento.py", "3"], [('const GS = (rivRaffiche() || {}).gs || gusts;', 'const GS = gusts;')], None,
     "in moviola l'acqua mostra le raffiche della fine della regata invece di quelle dell'istante rivisto (V3)"),
    ("v170l-moviola_vento-neu", "neutra", ["collaudo_moviola_vento.py", "3"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170i-frecce_moviola-mut", "mutante", ["collaudo_frecce_moviola.py", "6"], [('const T = rivT0() + riv.pos; return rotRaffiche(', 'const T = rivT0() + rivDur(); return rotRaffiche(')], None,
     "in moviola il vento delle frecce è quello della fine della regata, non dell'istante rivisto"),
    ("v170i-frecce_moviola-neu", "neutra", ["collaudo_frecce_moviola.py", "6"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170j-aggressiva-mut", "mutante", ["collaudo_aggressiva.py"], [('const AGGRO_OFF = 15;', 'const AGGRO_OFF = 0;')], None,
     "l'aggressiva non smette mai di puntare il giocatore, neanche a ridosso (oggi smette sotto i 15 m)"),
    ("v170l-aggressiva2-mut", "mutante", ["collaudo_aggressiva.py"], [("const AGGRO_OFF = 15;", "const AGGRO_OFF = 0;"), ("const nd = (nuova214 ? cede214 : cedeAvv1b)(b, desired, twd, side, ai), fr =", "const nd = b.char === 'aggressiva' ? desired : (nuova214 ? cede214 : cedeAvv1b)(b, desired, twd, side, ai), fr =")], None,
     "secondo mutante, scritto dopo che il primo (v170j) non era stato preso: l'aggressiva punta fino all'urto e non si scansa"),
    ("v170j-aggressiva-neu", "neutra", ["collaudo_aggressiva.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170j-avversari1b-mut", "mutante", ["collaudo_avversari1b.py"], [('const nd = (nuova214 ? cede214 : cedeAvv1b)(b, desired, twd, side, ai), fr =', 'const nd = desired, fr =')], None,
     'i rivali non si scostano più quando devono cedere (scenari 1-4: nessun contatto)'),
    ("v170j-avversari1b-neu", "neutra", ["collaudo_avversari1b.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170j-avversari_deriva-mut", "mutante", ["collaudo_avversari_deriva.py"], [('const nd = (nuova214 ? cede214 : cedeAvv1b)(b, desired, twd, side, ai), fr =', 'const nd = desired, fr =')], None,
     'i rivali non si scostano più quando devono cedere (casi 81 e 82: nessuna penalità)'),
    ("v170j-avversari_deriva-neu", "neutra", ["collaudo_avversari_deriva.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170k-registratore-mut", "mutante", ["collaudo_registratore.py", "e"], [('sesEv("arrivo", Math.round(rf) + "s")', 'sesEv("arrivo", Math.round(rf + 10) + "s")')], None,
     "nel file l'arrivo è scritto 10 s dopo quello vero (parte e)"),
    ("v170k-registratore-neu", "neutra", ["collaudo_registratore.py", "e"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170k-torneo_versione-mut", "mutante", ["collaudo_torneo_versione.py"], [('tor = progress.torneo || progress.torneoFine || null; torBozza = null;', 'if (progress.torneo && progress.torneo.ver !== VERSIONE){ delete progress.torneo; saveProgress(); } tor = progress.torneo || progress.torneoFine || null; torBozza = null;')], None,
     "il torneo di una versione di prima si perde aprendolo (V1, com'era fino alla 1.3.13)"),
    ("v170k-torneo_versione-neu", "neutra", ["collaudo_torneo_versione.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170k-finale_subito-mut", "mutante", ["collaudo_finale_subito.py"], [('FIN_POSTI = 6;', 'FIN_POSTI = 3;')], None,
     'alla finale vanno i primi 3 invece dei primi 6 (B2)'),
    ("v170k-finale_subito-neu", "neutra", ["collaudo_finale_subito.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170k-rotta_assoluta-mut", "mutante", ["collaudo_rotta_assoluta.py", "--regate", "4", "--dichiarati"], [('rotScheda(ass ? "ass" : "ott");', 'rotScheda("ott");')], None,
     'dopo il calcolo la scheda «Migliore in assoluto» non si apre (K3)'),
    ("v170k-rotta_assoluta-neu", "neutra", ["collaudo_rotta_assoluta.py", "--regate", "4", "--dichiarati"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v174-moviola_via-mut", "mutante", ["collaudo_moviola_via.py"], [('rivChiudi(); /* 1.4.20: con la moviola (o la rotta ottimale)', '/* 1.4.20: con la moviola (o la rotta ottimale)')], None,
     '«Ricomincia» e «Cambia vento» con la moviola aperta non la chiudono (V4)'),
    ("v174-moviola_via-neu", "neutra", ["collaudo_moviola_via.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v174-moviola_via2-mut", "mutante", ["collaudo_moviola_via.py"], [('rivChiudi(); tpProva = false; // 1.4.20: dal menu', 'tpProva = false; // 1.4.20: dal menu')], None,
     'dal menu la moviola resta aperta (V3)'),
    ("v173-finale_subito2-mut", "mutante", ["collaudo_finale_subito.py"], [('${notaFin}${notaAm}${testa}', '${T.fine ? \'<p class="st-p">a<br>b<br>c<br>d<br>e</p>\' : \'\'}${notaFin}${notaAm}${testa}')], None,
     'nella classifica finale cinque righe in più, come nella 1.4.19 (D2, pannello)'),
    ("v175-giuria-mut", "mutante", ["collaudo_giuria_virata.py"], [("if (tot >= G16) break;", "break;"), ("return k0 < 0 || tot < G16 ? null : q[k0];", "return k0 < 0 ? null : q[k0];")], None,
     "anche uno scarto di pochi gradi conta come virata (V3)"),
    ("v175-giuria-spenta", "mutante", ["collaudo_giuria_virata.py"], [("let V173 = true;", "let V173 = false;")], None, "la regola nuova resta spenta per chi gioca (V5)"),
    ("v175-giuria-neu", "neutra", ["collaudo_giuria_virata.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v172-premi-neu", "neutra", ["collaudo_premi_perche.py", "--veloce"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170a-nazionale-mut", "mutante", ["collaudo_nazionale.py"], [('const stNazAperto = () => modo !== "carriera" || diaSi()', "const stNazAperto = () => true || diaSi()")], None,
     "N9: in carriera il nazionale si apre anche senza diritto"),
    ("v170a-nazionale-neu", "neutra", ["collaudo_nazionale.py"], [NEUTRA_JS], None, "commento in regate.js"),
    # 9 dic 2026 (voce 170), gruppo b: punti e regole (giri, segnali, boa e regola 21 hanno già le loro righe più sopra)
    ("v170b-431a-mut", "mutante", ["collaudo_431a.py"], [("let V105A = false, V105B = true,", "let V105A = false, V105B = false,")], None,
     "Q2: giuria della 43.1(a) spenta (come il mutante m03 della voce 115)"),
    # scritta DOPO il giro 48261743319, dichiarato: con la sola V105B spenta l'uscita resta identica (22 su 22), perché dalla 1.3.96 la stessa colpa la dà
    # anche l'esonero della voce 138 (V138): mutante equivalente su queste scene. Questa spegne tutte e due le strade della 43.1(a)
    ("v170b-431a-mut2", "mutante", ["collaudo_431a.py"], [("let V105A = false, V105B = true,", "let V105A = false, V105B = false,"), ("let V138 = true, W138 = 4;", "let V138 = false, W138 = 4;")], None,
     "Q2: le due giurie della 43.1(a) spente (V105B e V138)"),
    ("v170b-431a-neu", "neutra", ["collaudo_431a.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170b-cono-mut", "mutante", ["collaudo_cono.py"], [("return ombraAsse(lungo) * (1 - lato / OMB_LARGA) * o.porta;", "return 0.7 * ombraAsse(lungo) * (1 - lato / OMB_LARGA) * o.porta;")], None,
     "K1: il cono toglie il 30% di vento in meno di quanto dice F75"),
    ("v170b-cono-neu", "neutra", ["collaudo_cono.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170b-distacchi-mut", "mutante", ["collaudo_distacchi.py"], [("return t === null ? null : (pb >= pm ? 1 : -1) * (R.t - t);", "return t === null ? null : (pb >= pm ? 1 : -1) * (R.t - t) * 1.5;")], None,
     "D1: durante la regata il distacco è una volta e mezza quello vero"),
    ("v170b-distacchi-neu", "neutra", ["collaudo_distacchi.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170b-distacchi_testo-mut", "mutante", ["collaudo_distacchi_testo.py"], [('(r > 0 ? r + " s avanti" : r < 0 ? -r + " s dietro"', '(r > 0 ? r + " s dietro" : r < 0 ? -r + " s avanti"')], None,
     "D1: «avanti» e «dietro» scambiati nella classifica"),
    ("v170b-distacchi_testo-neu", "neutra", ["collaudo_distacchi_testo.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170b-layline-mut", "mutante", ["collaudo_layline.py"], [("const layDir = w => { const a = rotLay(w.tws);", "const layDir = w => { const a = rotLay(w.tws) + 1;")], None,
     "P2: layline disegnate un grado più aperte della polare"),
    ("v170b-layline-neu", "neutra", ["collaudo_layline.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170b-linea-mut", "mutante", ["collaudo_linea.py"], [("if (f >= 0){ reached = true; S.time -= (1 - f) * dt; }", "if (f >= 0){ reached = true; }")], None,
     "parte 1: il tempo d'arrivo è quello del passo, non l'istante interpolato del taglio"),
    ("v170b-linea-neu", "neutra", ["collaudo_linea.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170b-regola17-mut", "mutante", ["collaudo_regola17.py"], [("let V98 = true;", "let V98 = false;")], None,
     "criterio 1: il rivale che supera da sottovento torna come fino alla 1.3.77"),
    ("v170b-regola17-neu", "neutra", ["collaudo_regola17.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170b-penalita_testo-mut", "mutante", ["collaudo_penalita_testo.py"], [('b.pen ? " · " + b.pen / 15 + " penalità (+"', 'b.pen ? " · " + b.pen / 10 + " penalità (+"')], None,
     "P1: il numero delle penalità contato a 10 s l'una invece che a 15"),
# 9 dic 2026 (voce 170), gruppo c: lezioni ed esami. Mutanti scritti dai criteri in testa a ogni collaudo, prima di lanciarli (lezioni, esame, deriva_lezioni, pannello_lezioni, pilota_lezioni hanno già le loro righe più sopra)
    ("v170c-quiz-mut", "mutante", ["collaudo_quiz.py"], [("if (!qz.partial){ progress.quiz = progress.quiz || {};", "if (true){ progress.quiz = progress.quiz || {};")], None,
     "il giro parziale («Ripassa solo le sbagliate») sovrascrive il record del ripasso"),
    ("v170c-quiz-neu", "neutra", ["collaudo_quiz.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170c-rivedere-mut", "mutante", ["collaudo_rivedere.py"], [('if (progress.rivedi) delete progress.rivedi["l" + lessonIdx]; saveProgress(); }', "saveProgress(); }")], None,
     "V3: rifatta la lezione fino in fondo, resta «Da rivedere»"),
    ("v170c-rivedere-neu", "neutra", ["collaudo_rivedere.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170c-esame_nuove-mut", "mutante", ["collaudo_esame_nuove.py"], [("QUOTA_NUOVE = 1,", "QUOTA_NUOVE = 2,")], None,
     "G2: due domande per ogni lezione nuova invece di una"),
    ("v170c-esame_nuove-neu", "neutra", ["collaudo_esame_nuove.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170c-carriera_esame-mut", "mutante", ["collaudo_carriera_esame.py"], [("if (car){ progress.exam = ok ?", "if (true){ progress.exam = ok ?")], None,
     "E5: nel gioco libero l'esame salva il voto come in carriera"),
    ("v170c-carriera_esame-neu", "neutra", ["collaudo_carriera_esame.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170c-esercizi_regata-mut", "mutante", ["collaudo_esercizi_regata.py"], [("!!es.taglio && !es.ocs0 && es.taglio.t <= 5 && es.taglio.v > 3.5", "!!es.taglio && !es.ocs0 && es.taglio.t <= 5 && es.taglio.v > 0")], None,
     "E2: l'esercizio C1 («Parti veloce») passa anche tagliando la linea a bassa velocità"),
    # scritta DOPO il giro 48273752469, dichiarato: il mutante 1 non cambiava niente, perché «piano» (sotto 3,5 nodi) boccia l'esercizio anche in fallito; questo spegne tutte e due
    ("v170c-esercizi_regata-mut2", "mutante", ["collaudo_esercizi_regata.py"], [("es.taglio.t <= 5 && es.taglio.v > 3.5", "es.taglio.t <= 5 && es.taglio.v > 0"), ("es.taglio.v <= 3.5 ? \"Hai tagliato", "es.taglio.v <= 0 ? \"Hai tagliato")], None,
     "E2: C1 («Parti veloce») passa anche tagliando la linea piano, in fatto e in fallito"),
    ("v170c-esercizi_regata-neu", "neutra", ["collaudo_esercizi_regata.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170c-lezione_salti-mut", "mutante", ["collaudo_lezione_salti.py"], [("(es.virate || 0) <= SALTO_ES.virate", "(es.virate || 0) <= 99")], None,
     "L1: l'esercizio «Vai verso il salto» non boccia più chi vira a ogni scarso"),
    # scritta DOPO il giro 48273752469, dichiarato: il mutante 1 non cambiava niente, perché la bocciatura di chi vira sugli scarsi sta anche in saltoEsFallito (es.prima);
    # questo spegne tutte e due i punti (conteggio delle virate in fatto e es.prima in fallito)
    ("v170c-lezione_salti-mut2", "mutante", ["collaudo_lezione_salti.py"], [("(es.virate || 0) <= SALTO_ES.virate", "(es.virate || 0) <= 99"), ("&& !es.prima) es.prima = Math.round(dLay);", "&& false) es.prima = Math.round(dLay);"), ("&& !es.prima && (es.virate", "&& (es.virate")], None,
     "L1: né il conteggio delle virate né la virata prima della layline bocciano più l'esercizio"),
    # scritta DOPO il giro 48300730369, dichiarato: anche il mutante 2 era incompleto, la bocciatura sta in tre punti (fatto, es.prima e «Hai virato più di 2 volte» in saltoEsFallito); questo cambia la costante (virate 2 → 99, vale per fatto e fallito) e spegne es.prima
    ("v170c-lezione_salti-mut3", "mutante", ["collaudo_lezione_salti.py"], [("virate: 2, tMax: 300", "virate: 99, tMax: 300"), ("&& !es.prima) es.prima = Math.round(dLay);", "&& false) es.prima = Math.round(dLay);"), ("&& !es.prima && (es.virate", "&& (es.virate")], None,
     "L1: né il limite di virate né la virata prima della layline bocciano più l'esercizio (in nessuno dei tre punti)"),
    ("v170c-lezione_salti-neu", "neutra", ["collaudo_lezione_salti.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170c-stare_fermi-mut", "mutante", ["collaudo_stare_fermi.py"], [("const FERMI_S = 30, FERMI_R = 8, FERMI_KN = 1;", "const FERMI_S = 30, FERMI_R = 80, FERMI_KN = 9;")], None,
     "F2: il cerchio da 80 m e la soglia a 9 nodi: «Stare fermi» si completa senza toccare la scotta"),
    ("v170c-stare_fermi-neu", "neutra", ["collaudo_stare_fermi.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170c-ordine_scuola-mut", "mutante", ["collaudo_ordine_scuola.py"], [("(è una <em>strambata</em>, lezione 5)", "(è una <em>strambata</em>, lezione 6)")], None,
     "O2: il rimando della lezione 1 alla strambata punta alla lezione 6 invece della 5"),
    ("v170c-ordine_scuola-neu", "neutra", ["collaudo_ordine_scuola.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170c-ricomincia-mut", "mutante", ["collaudo_ricomincia.py"], [("Per arrivarci quasi sempre serve anche una strambata: cazza finché il boma è a 45° o meno", "Per arrivarci quasi sempre serve anche una strambata: cazza finché il boma è a 40° o meno")], None,
     "R4: il testo della prova 2 dice 40° invece dei 45° della lezione 6"),
    ("v170c-ricomincia-neu", "neutra", ["collaudo_ricomincia.py"], [NEUTRA_JS], None, "commento in regate.js"),
    # 9 dic 2026 (voce 170), gruppo d: disegno, schermate, suoni, menu
    ("v170d-schermate-mut", "mutante", ["collaudo_schermate.py"], [("  function showStep(i){\n", "  function showStep(i){ nonEsiste_v170d();\n")], None,
     "ogni passo di lezione lancia un errore JavaScript"),
    ("v170d-schermate-neu", "neutra", ["collaudo_schermate.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-riquadro_regata-mut", "mutante", ["collaudo_riquadro_regata.py"], [('.briefOv p{font-family:"Source Serif 4",Georgia,serif;font-size:1.02rem;', '.briefOv p{font-family:"Source Serif 4",Georgia,serif;font-size:1.6rem;')], None,
     "il testo del riquadro delle istruzioni è molto più grande: non sta più nella finestra"),
    ("v170d-riquadro_regata-neu", "neutra", ["collaudo_riquadro_regata.py"], [NEUTRA_HTML], None, "commento nella pagina"),
    ("v170d-riquadro_bandiere-mut", "mutante", ["collaudo_riquadro_bandiere.py"], [('else if (tipo === "P"){ ctx.fillStyle = "#FFFFFF"; ctx.fillRect(cx - w * 0.25', 'else if (tipo === "P"){ ctx.fillStyle = BANDIERA_BLU; ctx.fillRect(cx - w * 0.25')], None,
     "Q1: la bandiera P senza il quadrato bianco (si confonde con la bandiera blu)"),
    ("v170d-riquadro_bandiere-neu", "neutra", ["collaudo_riquadro_bandiere.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-suoni-mut", "mutante", ["collaudo_suoni.py"], [('if (nf.X && !pf.X) suona("tromba");', 'if (false && nf.X && !pf.X) suona("tromba");')], None,
     "S2: la X non ha più il suo suono"),
    ("v170d-suoni-neu", "neutra", ["collaudo_suoni.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-suoni_si_sentono-mut", "mutante", ["collaudo_suoni_si_sentono.py"], [("v = 0.3 + sRand() * 0.3, pan", "v = 0.003 + sRand() * 0.003, pan")], None,
     "G6: il gabbiano parte ma a volume cento volte più basso (non si sente)"),
    ("v170d-suoni_si_sentono-neu", "neutra", ["collaudo_suoni_si_sentono.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-suoni_zoom-mut", "mutante", ["collaudo_suoni_zoom.py"], [("const zoomVol = z => z >= 1 ? 1 :", "const zoomVol = z => z >= 1 ? 0.9 :")], None,
     "V1: da zoom 1 in su il volume è 0,9 invece di 1"),
    ("v170d-suoni_zoom-neu", "neutra", ["collaudo_suoni_zoom.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-menu-mut", "mutante", ["collaudo_menu.py"], [('["La barca", [["l",0],["l",1],["l",2],["m",0]', '["La barca", [["l",1],["l",0],["l",2],["m",0]')], None,
     "M2: le prime due lezioni scambiate nel menu"),
    ("v170d-menu-neu", "neutra", ["collaudo_menu.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-menu_livelli-mut", "mutante", ["collaudo_menu_livelli.py"], [("livello = b.dataset.v; try { MEMORIA.setItem(LIV_KEY, livello); }", "livello = b.dataset.v; try { void livello; }")], None,
     "M4: il livello scelto non si salva, dopo la ricarica si torna alla Scuola"),
    ("v170d-menu_livelli-neu", "neutra", ["collaudo_menu_livelli.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-nomi-mut", "mutante", ["collaudo_nomi.py"], [('<p class="titolo">Attestato del gioco</p>', '<p class="titolo">Brevetto 1a del gioco</p>')], None,
     "N1/N2: sull'attestato compare «Brevetto 1a» al posto di «Attestato del gioco»"),
    ("v170d-nomi-neu", "neutra", ["collaudo_nomi.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-pulsanti-mut", "mutante", ["collaudo_pulsanti.py"], [('if (mode === "lesson" && stepDone && !(st.sem && st.sem.length) && !S.capsized', 'if (mode === "lesson" && stepDone && !S.capsized')], None,
     "a passo completato il suggerimento sparisce anche nei passi con Cazza e Lasca: i pulsanti scorrono (difetto della 0.18.1)"),
    ("v170d-pulsanti-neu", "neutra", ["collaudo_pulsanti.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-vista-mut", "mutante", ["collaudo_vista.py"], [("const bx = clamp(v.cx - dx / d * VIEW_SHIFT * W / 2,", "const bx = clamp(v.cx + dx / d * VIEW_SHIFT * W / 2,")], None,
     "parte 1: con Q la barca si sposta verso l'obiettivo invece che dalla parte opposta (in orizzontale)"),
    ("v170d-vista-neu", "neutra", ["collaudo_vista.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-campo_q-mut", "mutante", ["collaudo_campo_q.py"], [(", ...R.boats.map(b => [b.S.x, b.S.y])].map(([x, y]) => { const [sx, sy] = toScreen(v, x, y);", "].map(([x, y]) => { const [sx, sy] = toScreen(v, x, y);")], None,
     "Q1: con Q in regata l'inquadratura ignora le barche (restano dentro solo linea e boe)"),
    ("v170d-campo_q-neu", "neutra", ["collaudo_campo_q.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-freccia-mut", "mutante", ["collaudo_freccia.py"], [('g.kind === "line" ? "Linea" : g.kind === "finish"', 'g.kind === "line" ? "Partenza" : g.kind === "finish"')], None,
     "F2: la freccia verso la linea di partenza si chiama «Partenza» invece di «Linea»"),
    ("v170d-freccia-neu", "neutra", ["collaudo_freccia.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-segnali_deriva-mut", "mutante", ["collaudo_segnali_deriva.py"], [("b.P = cd >= 180 && t >= -(cd - 60) && t < -60;", "b.P = cd >= 180 && t >= -(cd - 60) && t < -30;")], None,
     "B1: la bandiera P si ammaina a 30 s dal via invece che a un minuto"),
    ("v170d-segnali_deriva-neu", "neutra", ["collaudo_segnali_deriva.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-scuffia_arrivo-mut", "mutante", ["collaudo_scuffia_arrivo.py"], [("(R.boats[0].fin !== null || R.boats[0].dnf));", "(R.boats[0].dnf));")], None,
     "A1: a regata finita il riquadro «Raddrizza» resta anche dopo l'arrivo"),
    ("v170d-scuffia_arrivo-neu", "neutra", ["collaudo_scuffia_arrivo.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-orologio_giri-mut", "mutante", ["collaudo_orologio_giri.py"], [("a0 + o.verso * o.frac * 2 * Math.PI, o.verso < 0)", "a0 - o.verso * o.frac * 2 * Math.PI, o.verso < 0)")], None,
     "O2: l'anello verde dell'orologio dei giri si riempie nel verso sbagliato"),
    ("v170d-orologio_giri-neu", "neutra", ["collaudo_orologio_giri.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-errore_file-mut", "mutante", ["collaudo_errore_file.py"], [("ERR_MAX = 3, ERR_RIGHE = 300", "ERR_MAX = 1, ERR_RIGHE = 300")], None,
     "E5: si tiene un solo file d'errore invece di tre"),
    ("v170d-errore_file-neu", "neutra", ["collaudo_errore_file.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-nomi_rivali-mut", "mutante", ["collaudo_nomi_rivali.py"], [('nomeGet().trim() || "Tu"', 'nomeGet().trim() || "Io"')], None,
     "N2: con il nome vuoto il giocatore si chiama «Io» invece di «Tu»"),
    ("v170d-nomi_rivali-neu", "neutra", ["collaudo_nomi_rivali.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-suggerimento-mut", "mutante", ["collaudo_suggerimento.py"], [('if (I.tt === "lee" && I.sheet > 0.99){ cls = "good"; msg = "Vento da dietro', 'if (I.tt === "lee" && I.sheet > 1.5){ cls = "good"; msg = "Vento da dietro')], None,
     "a scotta tutta lascata e vento da dietro il pannello torna a dire «lasca» o «troppo cazzata»"),
    ("v170d-suggerimento-neu", "neutra", ["collaudo_suggerimento.py"], [NEUTRA_JS], None, "commento in regate.js"),
    ("v170d-laboratorio-mut", "mutante", ["collaudo_laboratorio.py"], [("if (x.v < LAB_LIM[k][0] || x.v > LAB_LIM[k][1]) return p.id", "if (false) return p.id")], None,
     "6: un profilo con un valore fuori dai limiti si carica lo stesso"),
    ("v170d-laboratorio-neu", "neutra", ["collaudo_laboratorio.py"], [NEUTRA_JS], None, "commento in regate.js"),
# 28 dic 2026 (1.4.93, i quattro difetti della fine regata). Mutanti scritti dai criteri F1-F5 in testa al collaudo, prima di lanciarli; quelli su tetto, uscite, rotella e tappe in corso dopo la revisione separata
    ("v93-f1a-mut", "mutante", ["collaudo_fine_regata.py", "F1"], [('.finMezzo{overflow-y:auto;', '.finMezzo{overflow-y:visible;')], 'F1 risultato',
     'la classifica non scorre più da sola: scorre tutto il riquadro, come nella 1.4.92'),
    ("v93-f1b-mut", "mutante", ["collaudo_fine_regata.py", "F1"], [('$("finMezzo").scrollTop = $("finOv").scrollTop = 0; ', '')], 'F1 risultato',
     "alla riapertura la classifica resta dov'era, non torna in cima"),
    ("v93-f1c-mut", "mutante", ["collaudo_fine_regata.py", "F1"], [('PageUp: -0.9, PageDown: 0.9, Home: -1e3, End: 1e3 }', 'PageUp: -0.9, PageDown: 0.9 }')], 'F1 tasti',
     'Inizio e Fine non scorrono più la classifica'),
    ("v93-f1d-mut", "mutante", ["collaudo_fine_regata.py", "F1"], [('.finOv .finMezzo .standings{margin-bottom:2px}', '.finOv .finMezzo .standings{margin-bottom:3px}')], 'F1 dove ci stava tutto',
     'un pixel in più sotto la classifica dove ci stava tutto'),
    ("v93-f1e-mut", "mutante", ["collaudo_fine_regata.py", "F1"], [('if (!m.contains(e.target)) m.scrollTop += e.deltaY;', '')], 'F1 rotella',
     'la rotella sopra il risultato e i pulsanti non scorre niente'),
    ("v93-f1f-mut", "mutante", ["collaudo_fine_regata.py", "F1"], [('@media (max-width:860px),(max-height:480px){ .overlay.finOv{display:block}.finMezzo{overflow:visible} }', '')], 'F1 finestre piccole',
     'nelle finestre piccole scorrono due cose una dentro l\'altra, e la classifica resta senza spazio'),
    ("v93-f2a-mut", "mutante", ["collaudo_fine_regata.py", "F2"], [('penLista(b, i, " (", " pt)")', '" (+" + b.pp + " pt)"')], 'F2 allenamento',
     'nella classifica larga di nuovo il numero delle penalità al posto dei punti'),
    ("v93-f2b-mut", "mutante", ["collaudo_fine_regata.py", "F2"], [('penVera(o.pp, torPosArrivo(ris[k], 0), ris[k].length + 1)', 'penVera(o.pp, torPosArrivo(ris[k], 0), ris[k].length)')], 'F2 torneo',
     '«Premi: perché?» conta una barca in meno'),
    ("v93-f2c-mut", "mutante", ["collaudo_fine_regata.py", "F2"], [('penLista(b, i, "", "p")', '"+" + b.pp + "p"')], 'F2 allenamento',
     'lo stesso nella classifica stretta'),
    ("v93-f2d-mut", "mutante", ["collaudo_fine_regata.py", "F2"], [('Math.min(pp * Math.round(2 * dnf) / 10, dnf - posto)', 'pp * Math.round(2 * dnf) / 10')], 'F2 il totale',
     'scritti i punti pieni anche quando il totale si ferma a quelli di chi non arriva'),
    ("v93-f2e-mut", "mutante", ["collaudo_fine_regata.py", "F2"], [('" (il totale non supera i " + torDnf() + " punti di chi non arriva)"', '""')], 'F2 il totale',
     'il tetto scatta e la frase non lo dice'),
    ("v93-f2f-mut", "mutante", ["collaudo_fine_regata.py", "F2"], [('b.dsq || b.dnf ? "" : a + "+"', 'a + "+"')], 'F2 non arrivato',
     'punti di penalità scritti anche a chi non arriva o è squalificato'),
    ("v93-f2g-mut", "mutante", ["collaudo_fine_regata.py", "F2"], [('pen = me.pp ? penFrase(posto)', 'pen = me.pp ? penFrase()')], 'F2 torneo',
     'schermata finale del torneo: il tetto non si applica'),
    ("v93-f2h-mut", "mutante", ["collaudo_fine_regata.py", "F2"], [('fmtTime(tot) + "." + (me.pp ? penFrase(posto)', 'fmtTime(tot) + "." + (me.pp ? penFrase()')], 'F2 il totale',
     "schermata finale dell'allenamento: il tetto non si applica"),
    ("v93-f2i-mut", "mutante", ["collaudo_fine_regata.py", "F2"], [('penVera(1, undefined, torDnf(T))', 'penVera(1, undefined, T.av.length + 2)')], "F2 finale con l'amico",
     "nella finale con l'amico manca il suo fantasma nel conto delle barche"),
    ("v93-f3a-mut", "mutante", ["collaudo_fine_regata.py", "F3"], [('T.fine.nuovi = [...nb, ...(T.fine.nuovi || [])];', 'T.fine.nuovi = [...(T.fine.nuovi || [])];')], 'F3 stagione corta',
     'le coppe di tappa entrano di nuovo senza dirlo'),
    ("v93-f3b-mut", "mutante", ["collaudo_fine_regata.py", "F3"], [('(bacNuove.length ? " Nuovo in bacheca: " + bacNuove.join("; ") + "." : "")', '""')], 'F3 con un amico, coppa',
     "caricato il file dell'amico, la coppa del circuito non si dice"),
    ("v93-f3c-mut", "mutante", ["collaudo_fine_regata.py", "F3"], [('if (tor.fine){ progress.torneoFine = tor; saveProgress(); }', '')], 'F3 uscita',
     "uscendo da «Menu» dopo l'ultima regata la finestra finale e le coppe si perdono, come nella 1.4.92"),
    ("v93-f3d-mut", "mutante", ["collaudo_fine_regata.py", "F3"], [('delete progress.torneoFine; saveProgress();', '')], 'F3 uscita',
     'la finestra finale già vista torna ogni volta che si apre «Torneo»'),
    ("v93-f3e-mut", "mutante", ["collaudo_fine_regata.py", "F3"], [('if (bacNuove.length || det){ const v = ', 'if (det){ const v = ')], 'F3 ritiro',
     "ritirandosi dall'ultima tappa la coppa del circuito entra senza dirlo"),
    ("v93-f3f-mut", "mutante", ["collaudo_fine_regata.py", "F3"], [('if (!S.codice) S.tappe.forEach(t => { if (stFatta(t) && !t.bac', 'S.tappe.forEach(t => { if (stFatta(t) && !t.bac')], 'F3 con un amico, nessuna',
     'stagione con un amico: la coppa di tappa si annuncia prima del suo file'),
    ("v93-f3g-mut", "mutante", ["collaudo_fine_regata.py", "F3"], [('progress.torneoFine ? "finito: guarda la classifica" /* 1.4.93 */ : ', '')], 'F3 uscita',
     "il menu non dice che c'è una classifica finale da vedere"),
    ("v93-f3h-mut", "mutante", ["collaudo_fine_regata.py", "F3"], [(' if (!inGioco) showMenu(); }', ' }')], 'F3 uscita',
     'chiusa la finestra finale con Esc, il menu dice ancora «guarda la classifica»'),
    ("v93-f2j-mut", "mutante", ["collaudo_fine_regata.py", "F2"], [('i + 1 + finAmicoDavanti(b.fin)', 'i + 1')], 'F2 100 arrivi',
     'in classifica, con l\'amico, il tetto non conta il suo fantasma'),
    # 1.4.94: «Deriva superata» tolta (il mutante M5 e v93-f3i provavano pezzi che non ci sono più)
    ("v94-a-mut", "mutante", ["collaudo_deriva_superata.py"], [('<div class="lib">${rows}</div></div>`;', '<div class="lib">${rows}<p class="manca">Per superarla: fra i primi 3 di una stagione zonale.</p></div></div>`;')], 'S1 stagione zonale vinta',
     'nel libretto torna la riga su come si supera Deriva'),
    ("v94-b-mut", "mutante", ["collaudo_deriva_superata.py"], [('LV === "deriva" && !progress.dvBenvenuto && !benvSkip) openBenvenuto();', 'LV === "deriva" && (!progress.dvBenvenuto || progress.nazionale) && !benvSkip) openBenvenuto();')], 'S4 adesso',
     'col diritto al nazionale si apre di nuovo una finestra da sola sul menu'),
    ("v94-c-mut", "mutante", ["collaudo_deriva_superata.py"], [('la rotta ottimale e i miei commenti.</li></ul>', 'la rotta ottimale e i miei commenti.</li><li>Deriva si supera fra i primi 3.</li></ul>')], 'S2 benvenuto',
     'nel benvenuto torna la riga su come si supera Deriva'),
    ("v94-d-mut", "mutante", ["collaudo_deriva_superata.py"], [('else { if (pos <= 3) progress.nazionale = true;', 'else { if (pos <= 0) progress.nazionale = true;')], 'S3 carriera, vinta',
     'la stagione zonale vinta non dà più il diritto al nazionale'),
    ("v94-e-mut", "mutante", ["collaudo_deriva_superata.py"], [('"Fra i primi 3: diritto al nazionale."', '"Fra i primi 3."')], 'S3 carriera, vinta',
     '«Il circuito», a fine stagione, non dice più il diritto al nazionale'),
    ("v94-f-mut", "mutante", ["collaudo_deriva_superata.py"], [('+ (sf ? 1 : 0) + (p.coachVisto ? 1 : 0) };', '+ (sf ? 1 : 0) };')], 'D6 ',
     'nei punti di Deriva manca quello del momento rivisto col Coach'),
    ("v95-a-mut", "mutante", ["collaudo_inverno.py", "K9"], [('S.corta || diaSi() ? "" : stNaz(S)', 'stNaz(S)')], 'K9 prova in carriera',
     'nella prova la stagione si chiama ancora «circuito nazionale»'),
    ("v95-b-mut", "mutante", ["collaudo_inverno.py", "K9"], [('(diaSi() && r[2]) || r[1]', 'r[1]')], 'K9 prova in carriera',
     'nella prova la storia di due rivali parla ancora dello zonale'),
    ("v95-c-mut", "mutante", ["collaudo_inverno.py", "K9"], [('diaSi() && k === "naz" ? "Coppa del circuito" : ', '')], 'K9 prova in carriera',
     'nella prova la coppa della stagione si chiama ancora «del circuito nazionale»'),
    ("v95-d-mut", "mutante", ["collaudo_sponsor.py"], [(' && (!S.fine || c.esiti.length || finAttesa()) ? S : null', ' ? S : null')], 'S9 «Lo sponsor»',
     'un contratto firmato a stagione finita si giudica su quella già corsa'),
    ("v95-e-mut", "mutante", ["collaudo_sponsor.py"], [('quale && S.fine ? ` (finita la', 'false ? ` (finita la')], 'S9 «Lo sponsor»',
     'finita la prima di due stagioni, «Lo sponsor» dice «questa è la 2ª»'),
    ("v95-f-mut", "mutante", ["collaudo_carriera_esame.py"], [('openAttest(); $("attest").addEventListener("close", () => showMenu(), { once: true });', 'openAttest();')], 'E7 deriva',
     'con Deriva già scelta, chiuso l'"'"'attestato il benvenuto non si apre'),
    ("v95-g-mut", "mutante", ["collaudo_sponsor.py"], [('c.esiti.length || finAttesa()) ? S', 'c.esiti.length) ? S')], 'S9 «Lo sponsor» con la finale',
     'con la finale ancora da correre «Lo sponsor» non dice più com'"'"'è andata la stagione'),
    ("v95-h-mut", "mutante", ["collaudo_sponsor.py"], [('c.esiti.length + (finAttesa() ? 1 : 0)', 'c.esiti.length')], 'S9 «Lo sponsor» con la finale',
     'alla seconda stagione di due, con la finale da correre, dice «finita la 1ª»'),
    ("v95-i-mut", "mutante", ["collaudo_inverno.py", "K9"], [('S.corta || diaSi() ? "" : stNaz(S)', 'S.corta ? "" : stNaz(S)')], 'K9 prova in carriera',
     'nella prova una stagione cominciata prima si chiama ancora «zonale» o «nazionale»'),
    ("v95-j-mut", "mutante", ["collaudo_inverno.py", "K9"], [(': diaSi() ? "" : pos <= 3 ? "Fra i primi 3', ': pos <= 3 ? "Fra i primi 3')], 'K9 prova in carriera',
     'nella prova, finita una stagione cominciata prima, si parla ancora del diritto al nazionale'),
    ("v94-g-mut", "mutante", ["collaudo_deriva_superata.py"], [('" <b>Stagione finita fra i primi 3: diritto al nazionale.</b>"', '""')], 'S3 carriera, vinta',
     'finita la stagione fra i primi 3 il diritto al nazionale si legge solo aprendo «Il circuito»'),
    ("v94-h-mut", "mutante", ["collaudo_deriva_superata.py"], [('S.fine.pos <= 3 && spAttivo() ? " <b>Stagione', 'spAttivo() ? " <b>Stagione')], 'S3 carriera, sempre ultimo',
     'il diritto al nazionale si dice anche a chi finisce oltre il terzo posto'),
    ("v93-f4a-mut", "mutante", ["collaudo_fine_regata.py", "F4"], [('if (S && S.corta) k = ivnLeggera(S, T.st);', '')], 'F4 una regata leggera',
     'stagione corta: di nuovo una regata leggera per tappa'),
    ("v93-f4b-mut", "mutante", ["collaudo_fine_regata.py", "F4"], [('stFatta(S.tappe[2 * c]) ? 0 : ', '')], 'F4 stagioni cominciate',
     'una stagione cominciata con la 1.4.92 può avere una seconda regata leggera nella stessa coppia di tappe'),
    ("v93-f4c-mut", "mutante", ["collaudo_fine_regata.py", "F4"], [('L = S.legg || (S.legg = []);', 'L = [];')], 'F4 riaprendo',
     'la regata leggera non si salva: riaprendo la finestra cambia posto'),
    ("v93-f4d-mut", "mutante", ["collaudo_fine_regata.py", "F4"], [('k = T && T.st === 2 * c ? T.regate.findIndex(g => g.tws <= 8) : -1;', 'k = -1;')], 'F4 tappa in corso',
     "la tappa in corso al momento dell'aggiornamento non conta: nella coppia può uscire una seconda regata leggera"),
    ("v93-f4e-mut", "mutante", ["collaudo_fine_regata.py", "F4"], [(' if (S === progress.stagione) saveProgress(); }', ' }')], 'F4 ricaricando',
     'la regata leggera estratta non si salva subito: ricaricando la pagina cambia posto'),
    ("v93-f4f-mut", "mutante", ["collaudo_fine_regata.py", "F4"], [('LEGGERA && (!S.corta || ivnLeggera(S, j) >= 0) ?', 'LEGGERA ?')], "F4 l'elenco",
     "l'elenco delle tappe scrive «(una regata 6-8)» dappertutto"),
    ("v93-f5a-mut", "mutante", ["collaudo_fine_regata.py", "F5"], [('let k = Math.floor(Math.random() * T.n); const n = 6 + Math.floor(Math.random() * 3);', 'const n = 6 + Math.floor(Math.random() * 3); let k = Math.floor(Math.random() * T.n);')], 'F5 identici',
     'i due numeri a caso della regata leggera pescati in ordine inverso: tornei diversi da prima'),
    ("v93-fine-neu", "neutra", ["collaudo_fine_regata.py"], [NEUTRA_JS], None, "commento in regate.js"),
    # 31 dic 2026 (voce 234): undici collaudi recenti senza una rottura registrata; sostituzioni scritte prima di lanciarle, dalle promesse in testa a ogni collaudo
    ('v234-usura-a', 'mutante', ['collaudo_usura.py'], [('s: reg.capsizes, d: reg.gybesV', 's: 0, d: reg.gybesV')], 'U2',
     "le scuffie non consumano piu' la vela"),
    ('v234-usura-b', 'mutante', ['collaudo_usura.py'], [('(T.finale || T.st !== undefined)', '(T.st !== undefined)')], 'U4',
     "la regata finale non conta piu'"),
    ('v234-usura-neu', 'neutra', ['collaudo_usura.py'], [NEUTRA_JS], None, 'commento in regate.js'),
    ('v234-conti-a', 'mutante', ['collaudo_conti.py'], [('T.st >= ST_N - 2 || T.ris.length !== 1', 'T.st >= ST_N - 1 || T.ris.length !== 1')], 'S3',
     "la sfida puo' arrivare anche alla tappa 3"),
    ('v234-conti-b', 'mutante', ['collaudo_conti.py'], [('Object.assign(c, { ok: e.ok, d: e.d });', 'Object.assign(c, { ok: e.ok ? 0 : 1, d: e.d });')], 'S2',
     'la sfida vinta si scrive come persa e viceversa'),
    ('v234-conti-neu', 'neutra', ['collaudo_conti.py'], [NEUTRA_JS], None, 'commento in regate.js'),
    ('v234-posti-a', 'mutante', ['collaudo_posti.py'], [('g === "gira" && !poche ? "campo"', 'g === "gira" ? "campo"')], 'Q1',
     "all'ultima tappa il campo passa davanti al Fiocco che aspetta"),
    ('v234-posti-b', 'mutante', ['collaudo_posti.py'], [('po.lato = tpLato(po.prove, po.v);', 'po.lato = tpLato(po.prove, -po.v);')], 'Q2',
     'il Maestro indica il lato sbagliato'),
    ('v234-posti-neu', 'neutra', ['collaudo_posti.py'], [NEUTRA_JS], None, 'commento in regate.js'),
    ('v234-storie-a', 'mutante', ['collaudo_storie.py'], [('la.u = tocco ? 0 : T ? 1 : -1;', 'la.u = T ? 1 : -1;')], 'S1',
     "promessa di non toccarlo piu' mantenuta anche se lo tocchi"),
    ('v234-storie-b', 'mutante', ['collaudo_storie.py'], [('if (!j) return "";\n    const tocchi', 'const tocchi')], 'S1',
     "una storia puo' nascere gia' alla prima tappa"),
    ('v234-storie-c', 'mutante', ['collaudo_storie.py'], [('* ST_N + j - c.j <= ST_N;', '* ST_N + j - c.j <= 1;')], 'S1',
     'il circolo offeso si dimentica dopo una tappa invece di quattro'),
    ('v234-storie-neu', 'neutra', ['collaudo_storie.py'], [NEUTRA_JS], None, 'commento in regate.js'),
    ('v234-giornale-a', 'mutante', ['collaudo_giornale.py'], [('const SPO_POSTI = 3;', 'const SPO_POSTI = 11;')], 'G1',
     "la sfida per il posto si chiede anche a chi e' molto piu' avanti"),
    ('v234-giornale-b', 'mutante', ['collaudo_giornale.py'], [('if (x && io && !m.ecc){ m.p[0] = x.id; m.ecc = "pm"; }', 'if (false){ m.p[0] = x.id; m.ecc = "pm"; }')], 'G2',
     "persa la sfida per il posto, l'anno dopo non succede niente"),
    ('v234-giornale-neu', 'neutra', ['collaudo_giornale.py'], [NEUTRA_JS], None, 'commento in regate.js'),
    ('v234-nuovo-a', 'mutante', ['collaudo_nuovo.py'], [('NUO_PERSO = 10,', 'NUO_PERSO = 5,')], 'U3',
     'il nuovo ti perde dopo 5 secondi invece di 10'),
    ('v234-nuovo-b', 'mutante', ['collaudo_nuovo.py'], [('a.fa === "cresceMolo" ? "molo" : "cresce"', 'a.fa === "cresceMolo" ? "cresce" : "molo"')], 'U4',
     'i due esiti del nuovo che impara scambiati'),
    ('v234-nuovo-c', 'mutante', ['collaudo_nuovo.py'], [('const liv = nuoForte() ? "esperti" : "principianti"; Object', 'const liv = "principianti"; Object')], 'U5',
     "il nuovo cresciuto non va piu' forte"),
    ('v234-nuovo-neu', 'neutra', ['collaudo_nuovo.py'], [NEUTRA_JS], None, 'commento in regate.js'),
    ('v234-tappa-a', 'mutante', ['collaudo_tappa.py', 'T3'], [('k === "mig" ? [1, 2, 3, 4, 5].map(c => tpPrimo(t, c))', 'k === "mig" ? [1, 2, 3, 4, 5].map(c => tpClass(t).reverse().find(x => tpCir(t, x.i) === c).i)')], 'T3',
     "ai migliori va l'ultimo di ogni circolo invece del primo"),
    ('v234-tappa-b', 'mutante', ['collaudo_tappa.py'], [('versoG: T.tp === "r2" ? g.verso : undefined', 'versoG: T.tp === "r2" ? -g.verso : undefined')], 'T6',
     'il vento della regata 2 gira dalla parte opposta a quella salvata'),
    ('v234-tappa-neu', 'neutra', ['collaudo_tappa.py'], [NEUTRA_JS], None, 'commento in regate.js'),
    ('v234-prodiere-a', 'mutante', ['collaudo_prodiere.py', 'T1', 'T2', 'T3', 'T6', 'T10', 'T8'], [('if ((M.pronto || scade) && puo', 'if (M.pronto && puo')], 'T10',
     'il timoniere non gira se il prodiere non risponde (com\'era fino alla 1.5.14)'),
    ('v234-prodiere-b', 'mutante', ['collaudo_prodiere.py', 'T1', 'T2', 'T3', 'T6', 'T10', 'T8'], [('if (d !== S.boomSide){ m.libera = true; return; }', 'if (!d){ m.libera = true; return; }')], 'T10',
     'anche la freccia sbagliata vale come «pronto»'),
    ('v234-prodiere-c', 'mutante', ['collaudo_prodiere.py', 'T1', 'T2', 'T3', 'T6', 'T10', 'T8'], [('P.bLato = S.boomSide; if (!S.farfallaOn) ctl.jib = Math.max(ctl.jib, PROD.arriva);', 'P.bLato = S.boomSide; if (!S.farfallaOn) ctl.jib = ctl.jib;')], None,
     "il fiocco passato non arriva piu' lascato"),
    ('v234-prodiere-neu', 'neutra', ['collaudo_prodiere.py', 'T1', 'T2', 'T3', 'T6', 'T10', 'T8'], [NEUTRA_JS], None, 'commento in regate.js'),
    ('v234-base_randa-a', 'mutante', ['collaudo_base_randa.py'], [('return S.baseV > BASE.vento[1] && S.base <', 'return S.baseV > 99 && S.base <')], 'B8',
     'il consiglio di tendere la base di bolina non arriva mai'),
    ('v234-base_randa-d', 'mutante', ['collaudo_base_randa.py', 'B2', 'B3', 'B11'], [('poppa: 0.14,', 'poppa: 0,')], 'B11',
     'in poppa la base tesa non si paga (com\'era fino alla 1.5.15)'),
    ('v234-base_randa-e', 'mutante', ['collaudo_base_randa.py', 'B2', 'B3', 'B11'], [('* (1 - S.baseB);', '* 1;')], 'B2',
     'di bolina la base tesa toglie spinta (com\'era fino alla 1.5.15)'),
    ('v234-base_randa-b', 'mutante', ['collaudo_base_randa.py'], [('(keys.has("b") ? 1 : 0) - (keys.has("n") ? 1 : 0)', '(keys.has("n") ? 1 : 0) - (keys.has("b") ? 1 : 0)')], 'B9',
     'i tasti B e N scambiati'),
    ('v234-base_randa-c', 'mutante', ['collaudo_base_randa.py', 'B9'], [('$("ctlBase").hidden = $("baseTxt").hidden = !on;', '$("ctlBase").hidden = !on;')], 'B9 i due tasti',
     'il difetto della 1.5.11: tasti della base non scritti nel pannello'),
    ('v234-base_randa-neu', 'neutra', ['collaudo_base_randa.py'], [NEUTRA_JS], None, 'commento in regate.js'),
    ('v234-avanti-a', 'mutante', ['collaudo_avanti.py', 'A6'], [('const lib232 = !!R.fiocco &&', 'const lib232 = false &&')], 'A6',
     'il rivale del Fiocco cambia idea mentre prende velocita\' per virare (com\'era fino alla 1.5.16, voce 232)'),
    ('v234-avanti-neu', 'neutra', ['collaudo_avanti.py', 'A6'], [NEUTRA_JS], None, 'commento in regate.js'),
    ('v234-boe_prodiere-a', 'mutante', ['collaudo_boe_prodiere.py'], [('return Math.hypot(dx, dy) < TIM.vicino * (1 + fase) && (', 'return Math.hypot(dx, dy) < 16; return Math.hypot(dx, dy) < TIM.vicino * (1 + fase) && (')], None,
     'il difetto vero della 1.5.10: la boa vale girata appena ci si arriva a 16 m'),
    ('v234-boe_prodiere-neu', 'neutra', ['collaudo_boe_prodiere.py'], [NEUTRA_JS], None, 'commento in regate.js'),
    ('v234-chiamata_strambata-a', 'mutante', ['collaudo_chiamata_strambata.py'], [('S.fiLato = -S.boomSide;', 'S.fiLato = 0;')], 'K7',
     'senza chiamare il fiocco passa lo stesso'),
    ('v234-chiamata_strambata-b', 'mutante', ['collaudo_chiamata_strambata.py'], [('pronti: 1.5,', 'pronti: 0.5,')], 'K1',
     'il prodiere risponde dopo mezzo secondo invece di 1,5'),
    ('v234-chiamata_strambata-c', 'mutante', ['collaudo_chiamata_strambata.py'], [('ritardo: 1,', 'ritardo: 0,')], 'K3',
     "chi non e' stato chiamato passa subito, senza ritardo"),
    ('v234-chiamata_strambata-neu', 'neutra', ['collaudo_chiamata_strambata.py'], [NEUTRA_JS], None, 'commento in regate.js'),
    ('v233-compagno-a', 'mutante', ['collaudo_compagno.py', 'semi=1-4', 'C3', 'C8'], [('C.bene = compPronto(); if (!C.bene)', 'C.bene = true; if (!C.bene)')], 'C8 virata non chiamata',
     'chi non e\' stato avvisato non ritarda'),
    ('v233-compagno-b', 'mutante', ['collaudo_compagno.py', 'semi=1-4', 'C3', 'C8'], [('if (!S.farfallaOn) ctl.jib = Math.max(ctl.jib, PROD.arriva);\n    if (C.t', 'if (!C.call) S.fiLato = -S.boomSide;\n    if (C.t')], 'C8',
     'senza chiamare il fiocco resta dal lato vecchio, com\'era fino alla 1.5.13'),
    ('v233-compagno-c', 'mutante', ['collaudo_compagno.py', 'semi=1-4', 'D1'], [('if (ign && dp * C.p < 0) dp = 0;', '')], 'D1 14 nodi, bravo',
     'non avvisato rientra con la barca, com\'era fino alla 1.5.18'),
    ('v233-compagno-d', 'mutante', ['collaudo_compagno.py', 'semi=1-4', 'C8'], [('pronto: 1, rit', 'pronto: 3, rit')], 'C8 E vale per virata',
     'lo scarso risponde dopo 3 secondi, com\'era fino alla 1.5.18'),
    ('v233-compagno-e', 'mutante', ['collaudo_compagno.py', 'semi=1-4', 'C8'], [('(A < 35 || S.r * sgn(norm180(local.twd - S.h)) > COMPV.gira)', 'A < 35')], 'C8 la chiamata non scade',
     'la chiamata scade a meta\' virata, com\'era fino alla 1.5.18'),
    ('v233-compagno-neu', 'neutra', ['collaudo_compagno.py', 'semi=1-4', 'C3', 'C8'], [NEUTRA_JS], None, 'commento in regate.js'),
]

# 9 dic 2026 (voce 170): la prova dello strumento (--prova). Un mutante che si sa preso, la sua neutra, e un «mutante» che non cambia niente:
# lo strumento deve dire OK, OK e SBAGLIATA (il finto non è preso). Se il terzo risultasse OK, lo strumento conterebbe presi anche i mutanti che non fanno niente.
PROVA_STRUMENTO = [
    ("prova-vero", "mutante", ["collaudo_rotta.py"], [("Math.abs(norm180(S.h - S.course)) < 6 && I.kn > 2, hold: 8", "Math.abs(norm180(S.h - S.course)) < 60 && I.kn > 2, hold: 8")], "R1",
     "tolleranza della rotta 60° invece di 6° (come rotta-mut): deve risultare preso"),
    ("prova-neutra", "neutra", ["collaudo_rotta.py"], [NEUTRA_JS], None, "commento in regate.js: deve restare verde"),
    ("prova-finto", "mutante", ["collaudo_rotta.py"], [NEUTRA_JS], None, "un commento spacciato per mutante: deve risultare NON preso"),
]

SEGNI = ("FALLITO", "NO ", "ERRORE", "NON VALIDO")

def prepara(cartella, sost):
    sorgente.copia(cartella, sost)
    shutil.copytree(QUI, cartella / "tests", ignore=shutil.ignore_patterns("output", "__pycache__"))

def scaduta(sost, testo):
    """il motivo per cui le sostituzioni non si applicano piu' (come in sorgente.copia: ogni pezzo una volta sola, una dopo l'altra), o None"""
    for vecchio, nuovo in sost:
        n = testo.count(vecchio)
        if n != 1: return "«%s» compare %d volte" % (vecchio[:80], n)
        testo = testo.replace(vecchio, nuovo)
    return None

def lancia(riga, base, tieni):
    cid, tipo, cmd, sost, cade, cosa = riga
    cartella = base / cid; t0 = time.time()
    try: prepara(cartella, sost)
    except Exception as e: return (riga, None, 0, ["SCADUTA, copia non riuscita: %s" % e], False)
    script = cartella / "tests" / cmd[0]
    if cmd[0].endswith(".js"): args, cwd = ["node", str(script)] + cmd[1:], script.parent
    else: args, cwd = [PY, str(script)] + cmd[1:], cartella
    # 9 dic 2026: la copia sta in una sottocartella del repository e «git archive» da lì darebbe solo quella cartella (riquadro_bandiere, campo_q, freccia: confronto con una versione vecchia); con GIT_DIR vede tutto
    try: p = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=3600, env=dict(os.environ, GIT_DIR=str(ROOT / ".git"))); codice, uscita = p.returncode, p.stdout + p.stderr
    except subprocess.TimeoutExpired: codice, uscita = None, "oltre un'ora"
    (base / (cid + ".txt")).write_text(uscita, encoding="utf-8")
    righe_cadute = [l for l in uscita.splitlines() if any(s in l for s in SEGNI)]
    if tipo == "neutra": giusto = codice == 0
    else: giusto = codice not in (0, None) and (cade is None or any(cade in l for l in righe_cadute))
    if giusto and not tieni: shutil.rmtree(cartella, ignore_errors=True)
    return (riga, codice, time.time() - t0, righe_cadute[:3], giusto)

def main():
    a = sys.argv[1:]
    solo = a[a.index("--solo") + 1] if "--solo" in a else ""
    par = int(a[a.index("--parallelo") + 1]) if "--parallelo" in a else 1
    filtri = [f for f in solo.split(",") if f] or [""]
    righe = [r for r in (PROVA_STRUMENTO if "--prova" in a else CONTROPROVE) if any(f in r[0] for f in filtri)]
    if "--matrice" in a:   # voce 170: i collaudi di un gruppo, uno per lavoro di GitHub (l'id senza «-mut»/«-neu»), in JSON
        gruppi = a[a.index("--matrice") + 1].split(","); vis = []   # più inizi separati da virgole (per rilanciare solo alcuni collaudi)
        for r in CONTROPROVE:
            if any(r[0].startswith(g) for g in gruppi if g):
                k = r[0].rsplit("-", 1)[0] + "-"
                if k not in vis: vis.append(k)
        print(json.dumps(vis)); return 0 if vis else 1
    if "--scadute" in a:   # 31 dic 2026 (voce 225): senza lanciare niente, le sostituzioni che non trovano piu' il loro pezzo una volta sola; sta fra i controlli di ogni push
        via = [(r[0], e) for r in CONTROPROVE + PROVA_STRUMENTO for e in [scaduta(r[3], sorgente.testo())] if e]
        for k, e in via: print("SCADUTA %s: %s" % (k, e))
        finta = scaduta([("questo pezzo non c'e' nel gioco", "")], sorgente.testo())   # il metro: una scaduta apposta si deve vedere
        print("rotture finte e neutre guardate: %d, scadute: %d; metro: %s" % (len(CONTROPROVE + PROVA_STRUMENTO), len(via), "vede una scaduta apposta" if finta else "NON VEDE"))
        print("ESITO:", "OK" if not via and finta and CONTROPROVE else "FALLITO"); return 0 if not via and finta and CONTROPROVE else 1
    if "--elenco" in a:
        for r in righe: print("%-16s %-8s %-40s %s" % (r[0], r[1], " ".join(r[2]), r[5]))
        return 0
    base = QUI / "output" / "controprove" / (datetime.datetime.now().strftime("%Y%m%d-%H%M%S-") + str(os.getpid())); base.mkdir(parents=True)
    print("controprove: %d, uscite in %s" % (len(righe), base), flush=True)
    esiti = []
    with concurrent.futures.ThreadPoolExecutor(par) as ex:
        for e in ex.map(lambda r: lancia(r, base, "--tieni" in a), righe):
            r, codice, dt, cadute, giusto = e; esiti.append(e)
            print("%s %-16s %-8s uscita %s, %.0f s — %s%s" % ("OK      " if giusto else "SBAGLIATA", r[0], r[1], codice, dt, r[5],
                  "" if r[1] == "neutra" or not cadute else " | caduto: " + str(cadute[0])[:120]), flush=True)
    mut = [e for e in esiti if e[0][1] == "mutante"]; neu = [e for e in esiti if e[0][1] == "neutra"]
    print("RIEPILOGO: mutanti presi %d su %d; neutre rimaste OK %d su %d" % (sum(e[4] for e in mut), len(mut), sum(e[4] for e in neu), len(neu)))
    sbagliate = [e[0][0] for e in esiti if not e[4]]
    if "--prova" in a:   # voce 170: giusto solo se il vero è preso, la neutra resta verde e il finto NON è preso
        attese = {"prova-vero": True, "prova-neutra": True, "prova-finto": False}
        bene = len(esiti) == 3 and all(attese[e[0][0]] == e[4] for e in esiti)
        print("PROVA DELLO STRUMENTO:", "OK (vero preso, neutra verde, finto non preso)" if bene else "FALLITA: " + str([(e[0][0], e[4]) for e in esiti]))
        return 0 if bene else 1
    nonpresi = [e[0][0] for e in mut if not e[4]]
    if nonpresi: print("MUTANTI NON PRESI: %s" % ", ".join(nonpresi))
    if sbagliate: print("da guardare (copie lasciate in %s): %s" % (base, ", ".join(sbagliate)))
    return 1 if sbagliate or not esiti else 0

if __name__ == "__main__":
    sys.exit(main())
