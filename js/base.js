// Scuola di vela, base.js — Strumenti comuni a tutto il gioco: $, KN, canvas, clamp, rotte e andature.
// Dalla 1.0.3 il gioco è diviso in file caricati in ordine da index.html (script classici, variabili condivise): vedi docs/archivio/PROPOSTA-DIVISIONE-CODICE.md.
  const $ = id => document.getElementById(id);
  const LAB = location.hash === "#lab" || location.hash === "#collaudo-lab"; // 1.0.4: laboratorio della barca (laboratorio.js); con LAB il gioco non salva niente
  /* 14 dic 2026 (Ale: «mettila separata»): versione di prova, aperta con ?prova nell'indirizzo (o dalla pagina prova/). Stesso codice, salvataggi a parte con
     il prefisso «prova.»: il sito pubblico non vede niente di quello che si fa nella prova. Alla prima apertura la prova copia i salvataggi pubblici (brevetto, lezioni). */
  const PROVA = /[?&]prova(&|=|$)/.test(location.search);
  const PROVA_K = k => PROVA ? "prova." + k : k;
  const MEMORIA = { getItem: k => localStorage.getItem(PROVA_K(k)), setItem: (k, v) => localStorage.setItem(PROVA_K(k), v), removeItem: k => localStorage.removeItem(PROVA_K(k)) };
  if (PROVA && !LAB) try { if (localStorage.getItem("prova.scuolaVelaProva") === null) { for (const k of Object.keys(localStorage)) if (k.startsWith("scuolaVela")) localStorage.setItem("prova." + k, localStorage.getItem(k)); localStorage.setItem("prova.scuolaVelaProva", "1"); } } catch(e){}
  if (PROVA) document.title = "Scuola di vela (prova)";
  const KN = 1.943844;
  const canvas = $("c"), ctx = canvas.getContext("2d");
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const sgn = v => v < 0 ? -1 : 1;
  const deg3 = d => String(Math.round(norm360(d)) % 360).padStart(3, "0") + "°";
  const CARD = ["nord","nord-est","est","sud-est","sud","sud-ovest","ovest","nord-ovest"];
  const cardName = d => CARD[Math.round(norm360(d) / 45) % 8];
  const card = d => ["N","NE","E","SE","S","SO","O","NO"][Math.round(norm360(d) / 45) % 8];
  const ANDATURE = [[40,"Angolo morto"],[55,"Bolina stretta"],[75,"Bolina larga"],[105,"Traverso"],[135,"Lasco"],[165,"Gran lasco"],[181,"Poppa"]];
  const andName = twa => ANDATURE.find(a => twa < a[0])[1];

