# Scene del banco della giuria coi casi ufficiali (voce 139, docs/PROPOSTA-VOCE-139.md). Le legge tests/banco_casi.py; da sole non si lanciano.
# Fonte: F177, World Sailing, The Case Book 2025-2028; i riassunti sono parafrasi nostre. Numeri letti a occhio dai disegni, nella nostra barca (L = 4,2 m),
# dichiarati scena per scena. Sistema del vento: x a destra guardando il vento, y verso il vento; prue in gradi dal vento, negative = mure a dritta
# (bolina ±45, traverso ±90, lasco ±120, poppa ±175). Velocità della nostra barca a 10 nodi: bolina 2,3 m/s, lasco 3,1, poppa 2,3 (come il banco delle precedenze).
# IPOTESI nostre: rotazione 20 gradi/s nelle virate e strambate, 10 nelle orzate e poggiate se il caso non dice altro; accelerazione ACC 1 m/s².
# Varianti: posizioni ±0,25 m, prue ±1°, velocità ±3%, istanti ±0,3 s; i dubbi veri del disegno (J.u) sorteggiati nella fascia dichiarata (variante 0: a metà).
# specchio=False: scene con mure diverse. Specchiando, le mure si scambiano e con loro la precedenza della regola 10: lo specchio non è una simmetria
#   del regolamento (corretto dopo il primo giro del 4 dic, dichiarato: lì le prove specchiate davano la colpa all'altra barca, giustamente). Al suo posto 16 varianti.
# atteso: contatto [barca, barca] e colpa/regole accettate, oppure contatto None (scena fedele senza contatto: vale se non ce ne sono); «uff»: la barca che
#   il caso penalizza anche senza contatto (il gioco giudica solo i contatti: quelle scene escono «NON concorda (solo contatti)»).
# fasi: finestre [da, a] s in cui deve cedere «cede» (None = una qualunque) per una delle regole «r». lacuna: scritta PRIMA di misurare.
import math, random
L, ACC = 4.2, 1.0
def fwd(h): return (math.sin(math.radians(h)), math.cos(math.radians(h)))
def sinistra(h): return (-math.cos(math.radians(h)), math.sin(math.radians(h)))
def sotto(h):  # lato sottovento della prua h: a sinistra con mure a dritta (vento da destra), a destra con mure a sinistra
    s = sinistra(h); return s if h < 0 else (-s[0], -s[1])
def punto(x, y, h, avanti=0.0, sottov=0.0):  # da (x, y) avanti lungo la prua h e verso sottovento, in metri
    f, s = fwd(h), sotto(h); return (x + f[0] * avanti + s[0] * sottov, y + f[1] * avanti + s[1] * sottov)
def B(nome, p, h, u, prog=()): return {"nome": nome, "x": p[0], "y": p[1], "h": h, "u": u, "prog": [list(q) for q in prog]}

class J:
    def __init__(self, seme): self.r = random.Random(seme) if seme is not None else None
    def _(self, a): return self.r.uniform(-a, a) if self.r else 0.0
    def p(self): return self._(0.25)
    def a(self): return self._(1.0)
    def k(self): return 1 + self._(0.03)
    def t(self): return self._(0.3)
    def u(self, a, b): return self.r.uniform(a, b) if self.r else (a + b) / 2

def scuoti(bs, j):  # scostamenti piccoli su ogni barca (non sui dubbi dichiarati, che la scena sorteggia da sé)
    for b in bs:
        b["x"] += j.p(); b["y"] += j.p(); b["h"] += j.a(); b["u"] *= j.k()
        for q in b["prog"]:
            q[0] = max(0.0, q[0] + j.t())
            if q[1] is not None: q[1] += j.a()
            if q[3] is not None: q[3] *= j.k()
    return bs

def costruisci(S, v, specchio):
    j = J(None if v == 0 else hash_id(S["id"]) * 100 + v)
    bs = S["barche"](j); bs = scuoti(bs, j) if v else bs
    if specchio:
        for b in bs:
            b["x"], b["h"] = -b["x"], -b["h"]
            for q in b["prog"]:
                if q[1] is not None: q[1] = -q[1]
    for b, k in zip(bs, "ABCG"): b["k"] = k
    return {"seme": 139000 + v, "dur": S["dur"], "barche": bs, "rif": S.get("rif", "largo")}
def hash_id(s): return sum(ord(c) * 31 ** i for i, c in enumerate(s)) % 100003

SCENE = []
def scena(**kw): SCENE.append(kw)

# ---- regola 10 ----
def _c87(j):  # S mure a dritta di bolina; P3 mure a sinistra le punta addosso ad angolo retto e la prende a metà
    S = B("S", (0, 0), -45, 2.3); P = B("P", punto(0, 0, -45, avanti=8.0, sottov=8.0 + j.u(-0.5, 0.5)), 45, 2.3)
    return [S, P]
scena(id="c87", specchio=False, caso=87, regole="10, 14", dur=12, barche=_c87, atteso={"contatto": ["S", "P"], "colpa": "P", "r": [10]},
      breve="S mure a dritta tiene la rotta; P mure a sinistra non scansa e la urta a metà scafo. Ufficiale: colpa a P (10); S non poteva evitarlo.")
def _c123(j):  # S e P di bolina, tengono rotta e velocità; la prua di S tocca il giardinetto di P a 20 cm dalla poppa
    S = B("S", (0, 0), -45, 2.3); P = B("P", punto(0, 0, -45, avanti=10.4 + j.u(-0.3, 0.3), sottov=10.0), 45, 2.3)
    return [S, P]
scena(id="c123", specchio=False, caso=123, regole="10, 14", dur=12, barche=_c123, atteso={"contatto": ["S", "P"], "colpa": "P", "r": [10]},
      breve="Tutte e due tengono rotta e velocità; S tocca la poppa di P. Ufficiale: colpa a P (10); anche S per la 14, ma solo perché ci sono danni.",
      lacuna="la parte di S (regola 14 con danni) è fuori dal gioco: niente danni (voce 125)")
def _c26(j):  # P (mure a sinistra) orza verso la boa senza vedere S; la prua di S la prende dietro l'albero
    S = B("S", (0, 0), -45, 2.3); P = B("P", punto(0, 0, -45, avanti=9.5, sottov=9.0), 60, 2.0, [(2.0 + j.u(-0.5, 0.5), 35, 5, None)])
    return [S, P]
scena(id="c26", specchio=False, caso=26, regole="10, 14", dur=12, barche=_c26, atteso={"contatto": ["S", "P"], "colpa": "P", "r": [10]},
      breve="P mure a sinistra orza senza guardare; S tiene la rotta e la urta. Ufficiale: colpa a P (10); S anche per la 14, perché ci sono danni.",
      lacuna="la parte di S (14 con danni) è fuori dal gioco (voce 125)")
def _c99(j):  # in poppa: S mure a dritta; P mure a sinistra si ingavona (orza senza controllo) e la prende a metà
    S = B("S", (0, 0), -170, 3.0); P = B("P", (-8.0, -6.0), 160, 3.0, [(1.0, 95, 25 + j.u(-5, 5), None)])
    return [S, P]
scena(id="c99", specchio=False, caso=99, regole="10, 14", dur=10, barche=_c99, atteso={"contatto": ["S", "P"], "colpa": "P", "r": [10]},
      breve="In poppa P (mure a sinistra) perde il controllo e urta S. Ufficiale: colpa a P (10): perdere il controllo non esonera.")
def _c50(j, contatto):  # P cerca di passare davanti a S; S poggia per non urtarla (fedele) o tiene la rotta (col contatto)
    S = B("S", (0, 0), -45, 2.3, [] if contatto else [(1.2 + j.u(-0.2, 0.2), -90, 25, None)])
    P = B("P", punto(0, 0, -45, avanti=10.5, sottov=9.2), 45, 2.3)
    return [S, P]
scena(id="c50", specchio=False, caso=50, regole="10, 14", dur=12, barche=lambda j: _c50(j, False), atteso={"contatto": None, "uff": "P"},
      breve="P passa davanti a S solo forse; S poggia per evitarla, nessun contatto. Ufficiale: colpa a P (10) anche senza contatto.",
      lacuna="solo contatti: senza contatto il gioco non penalizza nessuno (caso 88)")
scena(id="c50c", specchio=False, caso=50, regole="10", dur=12, barche=lambda j: _c50(j, True), atteso={"contatto": ["S", "P"], "colpa": "P", "r": [10]},
      breve="Come il 50, ma S tiene la rotta e c'è il contatto: colpa a P (10).")
def _c88(j, contatto):  # rotta di collisione; a 2/3 di lunghezza S orza forte e poi poggia, P poggia tutto; fedele: passa a 0,6 m dalla poppa
    t1 = 2.2
    S = B("S", (0, 0), -45, 2.3, [(t1, -20, 20, None), (t1 + 1.3, -40, 20, None)])
    P = B("P", punto(0, 0, -45, avanti=10.0, sottov=9.6), 45, 2.3, [(t1, 110 if not contatto else 70 + j.u(-4, 4), 45, None)])
    return [S, P]
scena(id="c88", specchio=False, caso=88, regole="10, 14, 16", dur=10, barche=lambda j: _c88(j, False), atteso={"contatto": None, "uff": "P"},
      breve="S e P in rotta di collisione; all'ultimo S orza e poggia, P poggia tutto e passa a 0,6 m. Ufficiale: P non si è tenuta lontana, colpa a P (10) senza contatto.",
      lacuna="solo contatti (è il caso 88 stesso)")
scena(id="c88c", specchio=False, caso=88, regole="10, 16, 43.1(a)", dur=10, barche=lambda j: _c88(j, True), atteso={"contatto": ["S", "P"], "colpa": "P", "r": [10]},
      breve="Come l'88 ma P poggia meno e tocca la poppa di S. Ufficiale: colpa a P (10); le manovre di S, anche se fossero contro la 16, sono esonerate (43.1(a)).")
# ---- regole 11 e 12 ----
def _c7(j):  # in poppa: L da dietro si sovrappone sottovento a 1,5 lunghezze (1,0 nella scena, e L più veloce fino a 9 s per affiancarsi: con 1,5 le velocità sorteggiate la lasciavano indietro in 4 prove su 16), navigano affiancate, L orza appena (8°) verso la boa; W tiene la rotta
    h = -175; W = B("W", (0, 0), h, 2.3)
    L_ = B("L", punto(0, 0, h, avanti=-1.3 * L, sottov=1.0 * L), h, 2.8, [(9.0, None, 0, 2.3), (12.0 + j.u(-1, 1), h + 8, 10, None)])
    return [W, L_]
scena(id="c7", caso=7, regole="11, 15, 16", dur=50, barche=_c7, atteso={"contatto": ["W", "L"], "colpa": "W", "r": [11]},
      fasi=[{"coppia": ["W", "L"], "da": 8, "a": 11, "cede": "W", "r": [11]}],
      breve="L sottovento da tempo orza appena per andare alla boa, W non si sposta e si toccano. Ufficiale: colpa a W (11); la 15 era finita da un pezzo e l'orzata lasciava spazio.")
def _c14(j):  # dopo la boa, al lasco: L sottovento a 1,2 lunghezze orza piano e sempre (1°/s), W tiene la rotta
    h = -110; W = B("W", (0, 0), h, 3.1); L_ = B("L", punto(0, 0, h, sottov=1.2 * L), h, 3.1, [(2.0, h + 40, j.u(0.8, 1.6), None)])
    return [W, L_]
scena(id="c14", caso=14, regole="11, 16", dur=30, barche=_c14, atteso={"contatto": ["W", "L"], "colpa": "W", "r": [11]},
      breve="L sottovento orza piano e di continuo verso riva, W resta al largo; si toccano. Ufficiale: colpa a W (11): L dava spazio (16) e la sua rotta era sua.")
def _c13(j):  # prima del via: A passa sotto la poppa di B e sbuca sottovento, orza fino alla bolina; B lasca e lenta lungo la linea
    hB = -80; Bb = B("B", (0, 0), hB, 1.4)
    A = B("A", punto(0, 0, hB, avanti=-1.0 * L, sottov=j.u(0.4, 0.75) * L), -110, 2.3, [(1.0, -45, 15, 2.0)])
    return [Bb, A]
scena(id="c13", caso=13, regole="11, 15, 16 (prima del via)", dur=15, barche=_c13, atteso={"contatto": ["B", "A"], "colpa": "B", "r": [11]},
      breve="Prima del via A sbuca sottovento a B e subito orza fino alla bolina; B lenta lungo la linea, il suo boma tocca A. Ufficiale: colpa a B (11); A le ha dato spazio (15 e 16).",
      lacuna="dubbio del disegno: fra l'orzata e il contatto passano circa 4 s, dentro la finestra della 16 del gioco (5,2 s)")
def _c46(j, contatto):  # poppa: W quasi in fil di ruota; L sovrapposta sottovento da dietro orza verso il traguardo fino a sfiorarla; fedele: poi poggia
    h = -178; W = B("W", (0, 0), h, 2.3)
    pr = [(2.0, h + 25, 5, None)] + ([] if contatto else [(6.4, h, 10, None)])
    L_ = B("L", punto(0, 0, h, avanti=-0.5 * L, sottov=1.3 * L), h, 2.3, pr)
    return [W, L_]
scena(id="c46", caso=46, regole="11, 16, 17", dur=20, barche=lambda j: _c46(j, False), atteso={"contatto": None, "uff": "W"},
      breve="L sottovento orza verso il traguardo, W non risponde, L poggia appena prima del contatto. Ufficiale: colpa a W (11) senza contatto.",
      lacuna="solo contatti (caso 88)")
scena(id="c46c", caso=46, regole="11, 16", dur=20, barche=lambda j: _c46(j, True), atteso={"contatto": ["W", "L"], "colpa": "W", "r": [11]},
      breve="Come il 46 ma L tiene l'orzata (25° in 5 s) e si toccano. Lettura nostra del caso: W aveva spazio per tenersi lontana, colpa a W (11).",
      lacuna="il contatto arriva circa 7 s dopo l'inizio dell'orzata, con parte dell'orzata dentro la finestra della 16 del gioco")
def _c24(j, pronta):  # lasco: B da dietro più veloce si sovrappone vicinissima sottovento alla poppa di A, con la prua già un poco convergente
    h = -120; A = B("A", (0, 0), h, 2.6, [(1.3, h + 10, 10, None)] if pronta else [])
    Bb = B("B", punto(0, 0, h, avanti=-1.15 * L, sottov=0.55 * L), h + (9 if pronta else 2.0), 3.4 if pronta else 3.0, [(2.0, None, 0, 2.6)] if not pronta else [])
    return [A, Bb]
scena(id="c24a", caso=24, regole="11, 12, 15, 43.1(b)", dur=12, barche=lambda j: _c24(j, True), atteso={"contatto": ["A", "B"], "colpa": "B", "r": [15]},
      breve="B si sovrappone sottovento da dietro vicinissima; A orza subito ma il contatto arriva lo stesso. Ufficiale: colpa a B (15), A esonerata (43.1(b)).")
scena(id="c24b", caso=24, regole="11", dur=35, barche=lambda j: _c24(j, False), atteso={"contatto": ["A", "B"], "colpa": "A", "r": [11]},
      breve="Come il 24 ma A non si sposta e il contatto arriva molto dopo la sovrapposizione: colpa ad A (11).")
def _c53(j, contatto):  # prima del via: W quasi ferma; L arriva da dietro sottovento; appena sovrapposta L poggia (fedele) e W borda e orza
    h = -60; W = B("W", (0, 0), -50, 0.3, [(2.6, -45, 10, 1.5)])
    L_ = B("L", punto(0, 0, h, avanti=-2.2 * L, sottov=(0.2 if contatto else 0.45) * L), h, 2.3, [] if contatto else [(2.2, h - 25, 20, None)])
    return [W, L_]
scena(id="c53", caso=53, regole="11, 15 (prima del via)", dur=12, barche=lambda j: _c53(j, False), atteso={"contatto": None},
      breve="W ferma davanti, L arriva da dietro sottovento e appena sovrapposta poggia; W borda e orza. Ufficiale: nessuno in colpa.")
scena(id="c53c", caso=53, regole="15", dur=12, barche=lambda j: _c53(j, True), atteso={"contatto": ["W", "L"], "colpa": "L", "r": [15]},
      breve="Come il 53 ma L non poggia e tocca W subito dopo la sovrapposizione. Ufficiale (dalla decisione: «se L non avesse poggiato avrebbe infranto la 15»): colpa a L (15).")
def _c93(j):  # di bolina dopo la virata di W: L da dietro poggia, si sovrappone sottovento e orza subito colpendo W
    W = B("W", (0, 0), -45, 2.3); L_ = B("L", punto(0, 0, -45, avanti=-1.2 * L, sottov=0.6 * L), -62, 2.9, [(1.0 + j.u(-0.2, 0.2), -30, 20, None)])
    return [W, L_]
scena(id="c93", caso=93, regole="11, 15, 16", dur=10, barche=_c93, atteso={"contatto": ["W", "L"], "colpa": "L", "r": [15, 16]},
      breve="L si sovrappone sottovento da dietro e orza subito, W non ha modo di scansarsi. Ufficiale: colpa a L (15 e 16), W esonerata. (Senza la boa e la 18.3, che qui non cambiano l'esito.)")
def _c30(j):  # in poppa mure a dritta: A mezza lunghezza davanti a B; B le copre il vento, A rallenta e straorza (strambata involontaria), subito l'urto
    h = -175; A = B("A", (0, 0), h, 2.3, [(0.0, None, 0, 1.4), (1.5 + j.u(-0.3, 0.3), 168, 30, None)])
    Bb = B("B", punto(0, 0, h, avanti=-1.5 * L), h, 2.3)
    return [A, Bb]
scena(id="c30", specchio=False, caso=30, regole="12, 10, 43.1(a)", dur=8, barche=_c30, atteso={"contatto": ["A", "B"], "colpa": "B", "r": [12]},
      breve="B dietro le copre il vento, A rallenta, stramba senza volerlo e subito si urtano. Ufficiale: colpa a B (12); A infrange la 10 ma è esonerata perché costretta (43.1(a)).",
      lacuna="43.1(a) solo sulla 16 nel gioco (proposta 138 per la 13): il gioco dovrebbe dare colpa ad A per la 10")
def _c51(j):  # prima del via, tre barche affiancate (il caso ne ha quattro): W poggia su MW, MW poggia su ML che tiene la rotta
    h = -70; ML = B("ML", (0, 0), h, 2.0); MW = B("MW", punto(0, 0, h, sottov=-1.05 * L), h, 2.0, [(2.2 + j.u(-0.3, 0.3), h - 18, 10, None)])
    W = B("W", punto(0, 0, h, sottov=-2.1 * L), h, 2.0, [(1.0, h - 20, 10, None)])
    return [W, MW, ML]
# 4 dic (voce 140 C, scritto prima di misurare): atteso cambiato da «nessuna colpa» a «W» (11): il caso squalifica W, che ha costretto MW; MW e ML esonerate
scena(id="c51c", caso=51, regole="11, 43.1(a)", dur=12, barche=_c51, atteso={"contatto": ["MW", "ML"], "colpa": "W", "r": [11]},
      breve="W non si tiene lontana e fa poggiare MW, che finisce su ML. Ufficiale: in colpa solo W (11); MW infrange la 11 ma è esonerata (43.1(a)), ML ha la precedenza. Nel caso vero nessun contatto: qui MW tocca ML.",
      lacuna="43.1(a) solo sulla 16 nel gioco: per il contatto MW-ML il gioco dà sempre la colpa a qualcuno (attesa: nessuna delle due)")
def _c51v(j):  # controllo della 140 C: come c51c, ma W resta lontana e tiene la rotta; MW poggia da sola su ML
    h = -70; ML = B("ML", (0, 0), h, 2.0); MW = B("MW", punto(0, 0, h, sottov=-1.05 * L), h, 2.0, [(2.2 + j.u(-0.3, 0.3), h - 18, 10, None)])
    W = B("W", punto(0, 0, h, sottov=-3.5 * L), h, 2.0)
    return [W, MW, ML]
scena(id="c51v", caso=51, regole="11", dur=12, barche=_c51v, atteso={"contatto": ["MW", "ML"], "colpa": "MW", "r": [11]},
      breve="Controllo (non è un caso ufficiale): W è lontana e tiene la rotta; MW poggia da sola e tocca ML. Colpa a MW (11): nessuno la costringeva.")
# ---- regole 13 e 15 ----
def _c27(j):  # di bolina mure a sinistra: AS una lunghezza avanti e una sottovento a BP, vira; BP molto più veloce la urta subito dopo
    h = 45; BP = B("BP", (0, 0), h, 3.0); AS = B("AS", punto(0, 0, h, avanti=j.u(1.3, 1.7) * L, sottov=1.0 * L), h, 2.3, [(0.5, -45, 20, 1.0)])
    return [AS, BP]
scena(id="c27", specchio=False, caso=27, regole="13, 15", dur=10, barche=_c27, atteso={"contatto": ["AS", "BP"], "colpa": "AS", "r": [13, 15]},
      breve="AS vira davanti a BP, più veloce, che la urta appena AS è di bolina. Ufficiale: colpa ad AS (13 e 15); BP non doveva prevedere una virata vietata.")
def _c6(j):  # P mure a sinistra poggia per passare dietro a S; poco dopo S vira; nessun contatto
    S = B("S", (0, 0), -45, 2.3, [(1.5 + j.u(-0.3, 0.3), 45, 20, None)])
    P = B("P", punto(0, 0, -45, avanti=4.5 * L, sottov=4.0 * L), 45, 2.3, [(0.0, 80, 10, None), (6.0, 45, 10, None)])
    return [S, P]
scena(id="c6", specchio=False, caso=6, regole="16, 13", dur=14, barche=_c6, atteso={"contatto": None},
      fasi=[{"coppia": ["S", "P"], "da": 0.2, "a": 1.0, "cede": "P", "r": [10]}, {"coppia": ["S", "P"], "da": 4.3, "a": 5.4, "cede": "S", "r": [13]}],
      breve="P poggia per passare dietro a S; S vira. Ufficiale: nessuna infrazione; prima cede P (10), da quando S passa la prua al vento cede S (13).")
def _c17(j):  # A vira e resta quasi ferma di bolina sulle nuove mure; la 13 finisce quando è di bolina, anche ferma
    A = B("A", (0, 0), 45, 2.0, [(1.0, -45, 20, 0.2)]); Bb = B("B", (14.0, 6.0), 45, 2.3)
    return [A, Bb]
scena(id="c17", specchio=False, caso=17, regole="13", dur=12, barche=_c17, atteso={"contatto": None},
      fasi=[{"coppia": ["A", "B"], "da": 3.5, "a": 4.8, "cede": "A", "r": [13]}, {"coppia": ["A", "B"], "da": 6.5, "a": 11.5, "cede": None, "r": [10, 15]}],
      breve="A finisce la virata di bolina ma quasi ferma. Ufficiale: la 13 finisce quando la prua è di bolina, anche se la barca non si muove.")
# ---- regole 16 ----
def _c92(j):  # rotta di collisione: P poggia per passarle dietro, S poggia anche lei e continua, sempre di più; urto
    d = j.u(0.5, 2.0)
    S = B("S", (0, 0), -45, 2.3, [(d, -75, 8, None), (d + 3.5, -110, 15, None)])
    P = B("P", punto(0, 0, -45, avanti=11.0, sottov=10.5), 45, 2.3, [(0.0, 90, 10, None)])
    return [S, P]
scena(id="c92", specchio=False, caso=92, regole="16.1, 16.2", dur=12, barche=_c92, atteso={"contatto": ["S", "P"], "colpa": "S", "r": [16]},
      breve="P poggia per passare dietro a S; S poggia anche lei, sempre di più, e la prende. Ufficiale: colpa a S (16.1 e 16.2); P esonerata.",
      lacuna="dubbio del disegno: quanti secondi dopo P comincia a poggiare S (0,5-2 s); se all'inizio della finestra P non si teneva ancora lontana, la 43.1(a) del gioco esonera S")
def _c105(j):  # in poppa, affiancate a mure diverse da tempo; S orza verso P, P non risponde; si toccano
    S = B("S", (0, 0), -178, 2.3, [(2.0, -150, j.u(2.0, 6.0), None)])
    P = B("P", punto(0, 0, -178, sottov=-1.2 * L), 178, 2.3)
    return [S, P]
scena(id="c105", specchio=False, caso=105, regole="10, 15, 16", dur=25, barche=_c105, atteso={"contatto": ["S", "P"], "colpa": "P", "r": [10]},
      breve="In poppa a mure diverse S orza piano verso P, che non risponde. Ufficiale: colpa a P (10): orzando così S le dava spazio, P doveva reagire subito (anche strambando).",
      lacuna="dubbio: velocità dell'orzata 2-6 gradi/s; il gioco dà la 16 a S se nei 5,2 s prima del contatto la prua è girata di 10° o più verso P")
# ---- tre barche in poppa ----
def _c23(j):  # S mure a dritta supera passando fra PW e PL (mure a sinistra); PW converge e la tocca
    S = B("S", (0, 3 * L), -179, 2.7); PW = B("PW", (-1.1 * L, 0), 176, 2.3); PL = B("PL", (1.3 * L, 0), 179.5, 2.3)
    return [S, PW, PL]
scena(id="c23", specchio=False, caso=23, regole="10", dur=30, barche=_c23, atteso={"contatto": ["S", "PW"], "colpa": "PW", "r": [10]},
      breve="In poppa S (mure a dritta) passa fra due barche mure a sinistra che convergono; tocca PW. Ufficiale: colpa a PW e PL (10). (PL che converge al giardinetto rovescio, «by the lee», nel gioco sarebbe mure a dritta: la sua parte è nella scena c23b.)")
def _c23b(j):  # PL converge su S al giardinetto rovescio: per il regolamento è mure a sinistra (boma a dritta), per il gioco la prua dice mure a dritta
    S = B("S", (0, 2 * L), -179, 2.7); PL = B("PL", (1.0 * L, 0), -175, 2.3)
    return [S, PL]
scena(id="c23b", specchio=False, caso=23, regole="10, definizione di mure", dur=25, barche=_c23b, atteso={"contatto": ["S", "PL"], "colpa": "PL", "r": [10]},
      breve="PL in poppa al giardinetto rovescio converge su S e la tocca. Ufficiale: PL è mure a sinistra e cede (10).",
      lacuna="il gioco decide le mure dalla prua rispetto al vento, il regolamento dal lato del boma: per il gioco PL è mure a dritta come S")
# ---- regola 18 alla boa di bolina (parte 2). Origine nella boa, da lasciare a sinistra come nel gioco; la zona è di 3 lunghezze (12,6 m) ----
def _c9(j):  # S mure a dritta sulla lay line passa oltre la boa invece di virare; P mure a sinistra deve tenersi lontana e la urta
    S = B("S", punto(2.0, 2.0, -45, avanti=-14.0), -45, 2.3); P = B("P", punto(2.0, 2.0, -45, avanti=-14.0 + 2.3 * 6.0 + 2.0 + j.u(-0.5, 0.5), sottov=0.0), 45, 2.3)
    P["x"], P["y"] = P["x"] - math.sin(math.radians(45)) * 2.3 * 6.0, P["y"] - math.cos(math.radians(45)) * 2.3 * 6.0
    return [S, P]
scena(id="c9", specchio=False, rif="boa", caso=9, regole="10, 18.1(a)", dur=10, barche=_c9, atteso={"contatto": ["S", "P"], "colpa": "P", "r": [10]},
      breve="Alla boa di bolina S (mure a dritta) potrebbe virare e girarla, ma tira dritto; P (mure a sinistra) deve tenersi lontana. Ufficiale: colpa a P (10); la 18 non vale (mure diverse di bolina) e nessuna regola obbliga a fare la rotta giusta.")
def _c81(j):  # A e B mure a dritta; A entra nella zona libera davanti e sottovento a B, vira per girare la boa e B la urta
    A = B("A", (5.0, -11.0), -45, 2.3, [(2.0 + j.u(-0.3, 0.3), 45, 20, 1.2)])
    Bb = B("B", punto(5.0, -11.0, -45, avanti=-1.4 * L, sottov=-0.7 * L), -45, 2.6)
    return [A, Bb]
scena(id="c81", specchio=False, rif="boa", caso=81, regole="13, 10, 18.2(b)", dur=10, barche=_c81, atteso={"contatto": ["A", "B"], "colpa": "A", "r": [13, 10]},
      fasi=[{"coppia": ["A", "B"], "da": 0.3, "a": 1.5, "cede": "B", "r": [12, 18]}],
      breve="A entra nella zona libera davanti a B e vira per girare la boa; B la urta. Ufficiale: dalla prua al vento lo spazio alla boa finisce, colpa ad A (13 o 10).")
def _c15(j):  # A e B mure a sinistra di bolina, A libera davanti e nella zona; A vira lo stesso e B, che tiene la rotta, la urta
    A = B("A", (-9.0, -6.0), 45, 2.3, [(2.0, -45, 20, 1.2)]); Bb = B("B", punto(-9.0, -6.0, 45, avanti=-1.3 * L, sottov=-0.8 * L), 45, 2.3)
    return [A, Bb]
scena(id="c15", specchio=False, rif="boa", caso=15, regole="12, 13, 18.2(a)(2)", dur=8, barche=_c15, atteso={"contatto": ["A", "B"], "colpa": "A", "r": [13]},
      fasi=[{"coppia": ["A", "B"], "da": 0.3, "a": 1.6, "cede": "B", "r": [12, 18]}, {"coppia": ["A", "B"], "da": 4.6, "a": 5.5, "cede": "A", "r": [13]}],
      breve="A libera davanti nella zona, B dietro tiene la rotta. Ufficiale: finché A è mure a sinistra B cede (12) e le deve lo spazio alla boa; quando A passa la prua al vento la 18 finisce e cede A (13): se B è vicina, A non può virare.")
def _c93b(j):  # come c93 ma alla boa: W vira da mure a sinistra a mure a dritta dentro la zona; L, mure a dritta da dietro, passa fra W e la boa, si sovrappone sottovento e orza subito
    W = B("W", (5.6, -11.0), 45, 2.3, [(0.3, -45, 20, 1.5), (4.8, None, 0, 2.3)])  # a 5,5 s W è in (5.30; -3.28), di bolina mure a dritta, con la boa a sinistra a 2 m
    p = punto(5.30, -3.28, -45, avanti=-0.9 * L, sottov=0.45 * L); f = fwd(-62)  # dove deve essere L a 5,5 s: 0,9 lunghezze dietro e 0,45 sottovento
    L_ = B("L", (p[0] - f[0] * 2.9 * 5.5, p[1] - f[1] * 2.9 * 5.5), -62, 2.9, [(5.5 + j.u(-0.2, 0.2), -30, 20, None)])
    return [W, L_]
scena(id="c93b", specchio=False, rif="boa", caso=93, regole="11, 15, 16, 18.3, 43.1(b)", dur=12, barche=_c93b, atteso={"contatto": ["W", "L"], "colpa": "L", "r": [15, 16]},
      breve="W vira nella zona sulle mure a dritta lasciando spazio fra sé e la boa; L da dietro ci passa, si sovrappone sottovento e orza subito colpendo W. Ufficiale: colpa a L (15 e 16): W le dava lo spazio della 18.3 e L non navigava dentro quello spazio.",
      lacuna="nel gioco, col debito della 18 aperto la colpa è sempre di chi deve lo spazio: non si giudica se l'altra naviga dentro lo spazio (commento della regola 18 in js/regate.js)")
# ---- 139b: boa di poppa (rif «boa2»: origine nella boa sottovento, da lasciare a sinistra; le barche arrivano dall'alto, y > 0) ----
# Senza i disegni del Case Book (non letti): posizioni e prue ricostruite dal testo dei fatti. Ritocchi della geometria solo per far nascere il contatto
# fra le barche e nella fase che il caso descrive, MAI guardando la colpa (dichiarati nella scena).
# Caso 25 (boa di poppa, IW resta bassa dopo la boa e OL orza di 30°): non entra. Tre stesure provate il 4 dic: o nessun contatto (scafi a 0,2-1,6 m) o contatto
# mentre girano ancora la boa, mai nella fase del caso (dopo l'orzata di OL). Nel caso tocca il boma di IW, che nel gioco non c'è: scena non riproducibile con
# i soli scafi. Nella terza stesura avevo già visto i verdetti della seconda (OL 16 in 6 prove su 8, IW 11 in 2): per questo non si ritocca oltre.
def _c75(j):  # S (mure a dritta, interna, poco avanti) e P (mure a sinistra, esterna) in poppa verso la boa di poppa; S entrando nella zona orza di 45° in tre lunghezze, P non fa niente
    S = B("S", (-2.5, 16.0), -175, 2.3, [(1.5 + j.u(-0.3, 0.3), -130, 8, None)])
    P = B("P", (-5.5, 15.5), 175, 2.3)
    return [S, P]
scena(id="c75b", specchio=False, rif="boa2", caso=75, regole="10, 16.1, 18.2(a)(1), 18.4", dur=12, barche=_c75, atteso={"contatto": ["S", "P"], "colpa": "P", "r": [10, 18]},
      breve="Boa di poppa da lasciare a sinistra: S mure a dritta interna, P mure a sinistra esterna; S entrando nella zona orza gradualmente di circa 45° in tre lunghezze, P non reagisce e c'è contatto. Ufficiale: colpa a P (10); S non infrange la 16.1 (P aveva spazio) né la 18.4.")
def _c2(j):  # A e B al lasco mure a sinistra verso una boa da lasciare a sinistra (nel caso a dritta: specchiato); B libera dietro entra per prima nella zona, A libera davanti ma più lontana
    # dalla boa (più sopravento); A poggia verso la boa, finisce dietro-fuori, è più veloce e urta la poppa di B. Le strambate del caso non ci sono (semplificazione dichiarata)
    Bb = B("B", (-9.5, 9.5), 135, 2.6)
    A = B("A", (-9.5 + 0.71 * 1.0 + 0.71 * 11.0, 9.5 - 0.71 * 1.0 + 0.71 * 11.0), 135, 3.1, [(0.5, 200 + j.u(-5, 5), 15, 3.2)])
    return [A, Bb]
scena(id="c2b", specchio=False, rif="boa2", caso=2, regole="12, 14, 15, 18.2(a)(2), 43.1(c)", dur=14, barche=_c2, atteso={"contatto": ["A", "B"], "colpa": "A", "r": [12, 18]},
      breve="Verso la boa B, libera dietro, entra per prima nella zona; A, libera davanti ma più lontana dalla boa, le deve lo spazio. A va verso la boa, finisce dietro, è più veloce e urta la poppa di B. Ufficiale: colpa ad A (12 e 18.2(a)(2)).")
def _c59(j):  # boa di poppa: D in poppa fuori dalla zona, al traverso della boa, gira per girarla; E dietro di lei ma già nella zona resta interna; D la urta (nel caso non c'è contatto: aggiunto)
    D = B("D", (-14.0, 0.0), 180, 2.3, [(0.4 + j.u(-0.2, 0.2), 70, 20, 2.6)])
    E = B("E", (-11.0, 5.7), 180, 2.3, [(2.4, 70, 20, 2.6)])
    return [D, E]
scena(id="c59c", specchio=False, rif="boa2", caso=59, regole="18.2(a)(2)", dur=10, barche=_c59, atteso={"contatto": ["D", "E"], "colpa": "D", "r": [18]},
      breve="Boa di poppa: E, libera dietro a D ma già nella zona quando D ne è ancora fuori; D al traverso della boa gira verso di lei e E si trova sovrapposta all'interno. Ufficiale: D deve lo spazio a E (18.2(a)(2)); il contatto è aggiunto qui: colpa a D (18).")
def _c146(j):  # partenza, mure a dritta verso la barca giuria (rif "cb", poppa a y = -4): W sopravento passa dietro la poppa, L sottovento orza; W orza poco (oltre toccherebbe
    # la barca giuria) e smette; L non poggia (nel caso poggia ed evita il contatto: contatto aggiunto)
    W = B("W", (5.0, -8.5), -60, 2.0, [(2.0, -52, 5, None)])
    # seconda stesura (dichiarata, guardando solo le traiettorie): L più vicina (0,7 lunghezze di lato invece di 1,05) e orza prima e più in fretta, perché il
    # contatto arrivi mentre W è dietro la poppa della barca giuria (alla prima arrivava 8 m più in là)
    Lb = B("L", punto(5.0, -8.5, -60, sottov=0.7 * L), -60, 2.0, [(0.8 + j.u(-0.3, 0.3), -15, 15, None)])
    return [W, Lb]
scena(id="c146c", specchio=False, rif="cb", caso=146, regole="11, 16.1, 43.1(b)", dur=10, barche=_c146, atteso={"contatto": ["W", "L"], "colpa": "L", "r": [16]},
      breve="Partenza: W sopravento passa dietro la barca giuria, L sottovento orza; W non può orzare oltre senza toccare la barca giuria. Ufficiale: L deve dare spazio (16.1), W esonerata (43.1(b)). Nel caso L poggia; qui no, e tocca W.",
      lacuna="la prova dello spazio (140 A) non vede la barca giuria: può credere che W avesse spazio per orzare")
def _c147(j):  # S mure a dritta di bolina; PA mure a sinistra in rotta di collisione: S poggia e la evita (PA in colpa, niente contatto). Poi S orza di nuovo e si trova
    # PB (mure a sinistra, dietro PA) addosso; S non poggia una seconda volta (nel caso sì: contatto aggiunto)
    S = B("S", (10.0, 0.0), -45, 2.3, [(1.0, -95, 25, None), (4.0 + j.u(-0.3, 0.3), -45, 15, None)])
    PA = B("PA", (-2.0, 0.0), 45, 2.3)
    PB = B("PB", (-13.5, -5.0), 45, 2.3)  # seconda stesura (dichiarata, solo traiettorie): alla prima PB passava dietro S prima che orzasse
    return [S, PA, PB]
scena(id="c147c", specchio=False, caso=147, regole="10, 16.1, 43.1(b)", dur=12, barche=_c147, atteso={"contatto": ["S", "PB"], "colpa": "S", "r": [16]},
      breve="Tre barche di bolina: S poggia per evitare PA (mure a sinistra, in colpa), poi orza e si trova in collisione con PB che non può più evitarla. Ufficiale: S deve dare spazio (16.1), PB esonerata (43.1(b)). Nel caso S poggia di nuovo; qui no, e tocca PB.")
# ---- casi giocati (non del Case Book) ----
def _c158(j):  # oss. 158, regata di Ale del 1/12 alle 8:53 (registrazioni/regata-20261201-0853-intera.txt), da -1:56 (t = 0 qui) al contatto a -1:51,6.
    # Vento da 46°. Prue e velocità lette dal file ogni 0,25 s circa (le righe S e B), posizioni del primo istante portate nel sistema del vento con Ale
    # nell'origine; poi le barche seguono quelle prue e velocità (rifatto il 4 dic per la 138: la prima versione faceva virare Ale a 45°/s a velocità piena
    # e spostava la Rossa di 1 m, e la previsione sugli scafi all'inizio dell'orzata non era più quella del file).
    SA = [(0.32, -66, 3.86), (0.85, -66, 3.81), (1.33, -65, 3.81), (1.82, -63, 3.7), (2.03, -55, 3.5), (2.32, -40, 3.14), (2.52, -30, 2.88), (2.83, -14, 2.52),
          (3.02, -6, 2.37), (3.25, 4, 2.11), (3.53, 8, 1.85), (3.82, 9, 1.7), (4.32, 8, 1.44), (4.52, 8, 0.77)]
    SR = [(0.32, 168, 3.03), (0.85, 170, 2.98), (1.33, 171, 2.98), (2.52, 172, 2.88), (2.83, 171, 2.88), (3.02, 167, 2.83), (3.25, 159, 2.88), (3.53, 153, 2.93),
          (3.82, 151, 2.98), (4.02, 150, 2.98), (4.52, 149, 1.9)]
    def prog(h0, tab):
        out, tp, hp = [], 0.0, h0
        for t, h, u in tab: out.append((tp, h, max(abs(h - hp) / max(t - tp, 0.1), 1.0), u)); tp, hp = t, h
        return out
    A = B("A", (0.0, 0.0), -67, 3.86, prog(-67, SA))
    R_ = B("R", (-13.34 + 0.3, 19.28), 167, 3.09, prog(167, SR))
    return [A, R_]
scena(id="c158", specchio=False, caso=158, regole="13, 10, 43.1(a)", dur=6, barche=_c158, atteso={"contatto": ["A", "R"], "colpa": "R", "r": [10]},
      breve="Oss. 158 (regata di Ale, 1/12 8:53): Ale mure a dritta orza e vira perché la Rossa, mure a sinistra in poppa, non si teneva lontana (tenendo la rotta gli scafi passavano a 0,3-0,4 m); contatto con Ale prua al vento. Lettura nostra coi casi 30 e 50: colpa alla Rossa (10).",
      lacuna="43.1(a) solo sulla 16 nel gioco: oggi colpa ad Ale per la 13 (è la voce 138)")

def _c159b(j):  # oss. 159, terzo contatto (voce 100 D): la Viola di bolina mure a dritta, lenta (1,1 nodi); la Rossa dietro con le stesse mure, più veloce
    # (2,3 nodi), quasi nella sua scia: 0,4 m sottovento (dubbio: 0,2-0,6 m), la prua parte 2,5 m dietro la poppa della Viola (dubbio 2-3 m). Numeri dal file della regata.
    V = B("V", (0, 0), -45, 0.57); R_ = B("R", punto(0, 0, -45, avanti=-(4.2 + j.u(2.0, 3.0)), sottov=j.u(0.2, 0.6)), -45, 1.18)
    return [V, R_]
scena(id="c159b", specchio=False, caso=None, regole="12, 15", dur=12, barche=_c159b, atteso={"contatto": ["R", "V"], "colpa": "R", "r": [15]},
      breve="Oss. 159, terzo contatto (regata di Ale, 4/12 19:50): la Rossa, staccata dietro la Viola e più veloce, la tocca da dietro quasi nella scia, appena sovrapposta sottovento. Colpa alla Rossa per la 15, come nel caso 53 (scena c53c).",
      lacuna="voce 100 D (4 dic): la correzione che citava la 12 cambiava anche il caso ufficiale 53 (c53c, da 15 a 12): non entrata, la 15 è giusta")
