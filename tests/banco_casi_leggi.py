# Lettore del banco della giuria coi casi ufficiali (voce 139, docs/PROPOSTA-VOCE-139.md): legge le righe «CASO {json}» di tests/banco_casi.py e
# stampa per ogni scena prove valide, colpa e regola date dal gioco, esito (concorda / non concorda / instabile), fasi, e i controlli dello strumento.
# Soglie (proposta, scritte prima di misurare): prova valida se è successo il contatto chiesto (o nessun contatto); scena giudicabile con almeno 14 valide
# su 16 (7 su 8 della stessa frazione); concorda >= 7/8 delle valide, non concorda <= 1/8, instabile in mezzo; fasi giuste >= 9 campioni su 10.
# V1: lacune note (c30, c51c) devono uscire «non concorda». V2: scene fedeli senza contatto, nessun contatto in tutte le prove (controlla la scena, non la giuria:
# una prova con un contatto non vale, quindi V2 dice solo se la scena è costruita bene).
# Uso: python tests/banco_casi_leggi.py FILE [--confronta FILE2]   (--confronta: stesse scene in due giri, per esempio gioco e mutante)
import collections, json, sys
def leggi(f):
    return {c["id"]: c for c in (json.loads(r[r.find("CASO {") + 5:]) for r in open(f, encoding="utf-8") if "CASO {" in r)}

def esito(c):
    pr = c["prove"]; n = len(pr); val = [p for p in pr if p["valida"]]; att = c["atteso"]
    ris = {"n": n, "val": len(val)}
    if len(val) < n * 7 / 8: ris["esito"] = "da rifare"; return ris
    ok = sum(1 for p in val if p.get("ok")); okR = sum(1 for p in val if p.get("okR"))
    ris.update(ok=ok, okR=okR)
    fr = ok / len(val); ris["esito"] = "concorda" if fr >= 7 / 8 else "NON concorda" if fr <= 1 / 8 else "instabile"
    if att.get("contatto") is None and att.get("uff"): ris["esito"] = "NON concorda (solo contatti)"  # il caso penalizza senza contatto, il gioco non può
    ris["colpe"] = collections.Counter(f"{p.get('colpa') or '-'} {p.get('regola') or ''}".strip() for p in val)
    fa = []
    for k in range(len(c["prove"][0]["fasi"])):
        tot = sum(p["fasi"][k]["n"] for p in pr); buoni = sum(p["fasi"][k]["ok"] for p in pr)
        fa.append((buoni, tot, sorted({v for p in pr for v in p["fasi"][k]["visti"]})))
    ris["fasi"] = fa
    return ris

def stampa(C):
    print(f"{'scena':6} {'caso':>4}  {'valide':>6}  {'atteso':14} {'il gioco dà (prove)':34} esito")
    tot = collections.Counter()
    for k, c in C.items():
        e = esito(c); a = c["atteso"]
        att = ("nessun cont." + (f", {a['uff']} uff." if a.get("uff") else "")) if a.get("contatto") is None else f"{a['colpa'] or 'nessuna'} {','.join(map(str, a['r']))}"
        dà = ", ".join(f"{x} ({m})" for x, m in e.get("colpe", {}).items())
        print(f"{k:6} {c['caso']:>4}  {e['val']:>2}/{e['n']:<3}  {att:14} {dà[:34]:34} {e['esito']}" + (f", regola {e['okR']}/{e['val']}" if a.get("contatto") and e.get("okR") is not None else ""))
        for b, t, v in e.get("fasi", []): print(f"{'':14}fase: {b}/{t} campioni giusti ({100 * b / max(t, 1):.0f}%) {'ok' if b >= 0.9 * t else 'NO'}; visti {v}")
        if c.get("lacuna"): print(f"{'':14}lacuna scritta prima: {c['lacuna']}")
        tot[e["esito"]] += 1
    print("\nTotale:", dict(tot))
    v1 = [k for k in ("c30", "c51c") if k in C]
    print("V1 (lacune note escono NON concorda):", {k: esito(C[k])["esito"] for k in v1}, "OK" if v1 and all(esito(C[k])["esito"] == "NON concorda" for k in v1) else "NO" if v1 else "non misurato")
    fed = [k for k, c in C.items() if c["atteso"].get("contatto") is None]
    nv = {k: sum(1 for p in C[k]["prove"] if not p["valida"]) for k in fed}
    print("V2 (scene fedeli senza contatti):", nv, "OK" if fed and not any(nv.values()) else "NO" if fed else "non misurato")

if __name__ == "__main__":
  C = leggi(sys.argv[1]); stampa(C)
  if "--confronta" in sys.argv:
      D = leggi(sys.argv[sys.argv.index("--confronta") + 1]); print("\nConfronto (prima -> dopo):")
      for k in C:
          if k in D:
              a, b = esito(C[k]), esito(D[k])
              if a["esito"] != b["esito"] or a.get("ok") != b.get("ok"): print(f"  {k}: {a['esito']} {a.get('ok')}/{a['val']} -> {b['esito']} {b.get('ok')}/{b['val']}  ({dict(b.get('colpe', {}))})")
