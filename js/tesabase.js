// Scuola di vela, tesabase.js — La base della randa sul Fiocco (voce 202, dalla 1.5.11; solo nella prova, in navigazione libera, da timoniere): B la tende, N la lasca.
// docs/PROPOSTA-VOCE-202.md. S.base: da 0 (lasca) a 1 (tesa); undefined = automatica, la barca di sempre (regate, rivali, Deriva, prodiere). La usano js/motore.js (TESA.toglie) e js/fiocco.js (riduci, forzeFiocco).

  // ======================================================================
  // LA BASE DELLA RANDA
  // ======================================================================
  /* tempo: secondi da lasca a tesa; sbanda: gradi di sbandamento (media su `media` secondi) sopra cui conviene tendere; avanza: quanta riduzione delle vele permessa dalla base resta inutilizzata prima di dire di lascare; calma: secondi di fila in cui la base non serve, prima di dirlo (se no lo direbbe dopo ogni raffica). Scelti sulle prove. Ipotesi nostre. TESA (quanto toglie) sta in js/motore.js */
  const BASE = { tempo: 3, media: 2, sbanda: 10.5, avanza: 0.15, calma: 12 };
  let baseAuto = true; /* «base automatica»: accesa all'inizio */
  const baseSi = () => mode === "free" && !!S && !!S.fiocco && !S.prod; /* dove si puo' scegliere */
  const baseOn = () => baseSi() && S.base !== undefined;
  function baseParti(){ S.base = baseSi() && !baseAuto ? 0 : undefined; S.baseH = 0; S.baseP = 1; S.baseC = 0; }
  function baseCambia(auto){ baseAuto = auto; if (baseSi()) baseParti(); }

  function basePasso(dt){ if (!baseOn()) return;
    const d = S.capsized ? 0 : (keys.has("b") ? 1 : 0) - (keys.has("n") ? 1 : 0); S.base = clamp(S.base + d * dt / BASE.tempo, 0, 1);
    S.baseH += ((S.capsized ? 0 : S.heel) - S.baseH) * Math.min(1, dt / BASE.media); S.baseP += ((S.pot === undefined ? 1 : S.pot) - S.baseP) * Math.min(1, dt / BASE.media); S.baseC = !S.capsized && baseTroppa() ? S.baseC + dt : 0; }

  const baseTroppa = () => S.baseH < 6 && S.base > 0.03 && (S.baseP - (1 - 0.6 * S.base) > BASE.avanza || S.baseP > 0.99 && S.flat > tesaMin(S) + 0.04) && Math.abs(info.awa) > luffBarca(S) + BOAT.luffW;
  /* il consiglio, o null. Tendi: la barca sbanda. Lasca: la base tesa non serve, perche' le vele potrebbero ridursi molto piu' di quanto fanno (S.pot), o non si riducono affatto e la randa non e' al minimo che la base permette.
     Lo sbandamento da solo non basta: con la base giusta la barca sta a 4 gradi come con troppa, e il consiglio cambiava idea di continuo (revisione; tests/collaudo_base_randa.py, B8 e B10) */
  function baseConsiglio(){ if (!baseOn() || S.capsized) return null;
    if (S.baseH > BASE.sbanda && S.base < 0.99) return ["bad", "La barca sbanda: tendi la base della randa (B)."];
    if (S.baseC > BASE.calma) return ["", "Randa troppo piatta: lasca la base (N)."];
    return null; }

  function basePannello(){ const si = baseSi(), on = baseOn(); $("freeBase").hidden = !si; $("ctlBase").hidden = $("baseTxt").hidden = !on; $("baseAuto").checked = baseAuto; if (!on) return;
    const p = Math.round(S.base * 100); $("vBase").textContent = p < 3 ? "lasca" : p > 97 ? "tesa" : p + "%"; $("base").value = p; }
