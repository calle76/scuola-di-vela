// Voce 198: bozza della colonna stretta secondo la descrizione di Ale (27 dic 2026). Non e' nel gioco: si inietta nella pagina con foto.py. window.__larga = larghezza in px
(() => {
  const L = window.__larga || 260, st = document.createElement("style");
  st.textContent = `.layout{grid-template-columns:minmax(0,1fr) ${L}px}.panel{padding-left:12px;padding-right:12px}
  .instr{grid-template-columns:1fr 1fr;gap:3px 8px}.instr b{font-size:1.02rem}.instr span{font-size:.74rem}
  .hint{font-size:.88rem;line-height:1.2;padding:4px 8px;min-height:calc(2.4em + 8px)}#rBrief{padding:3px 8px;font-size:.88rem}
  .ctl{display:grid;grid-template-columns:52px 1fr 66px;align-items:center;gap:6px}.ctl label{display:contents}.ctl label span{grid-column:1;grid-row:1}.ctl label b{grid-column:3;grid-row:1;text-align:right;font-size:.82rem;white-space:nowrap}
  .ctl input[type=range]{grid-column:2;grid-row:1;height:18px;min-width:0}.ctl + .ctl{margin-top:2px}.ends,.keys{display:none!important}
  .standings.cor{list-style:none;padding:0;font-size:.94rem}.standings.cor li{display:grid;grid-template-columns:22px 1fr auto;gap:4px;margin:0;padding:1px 4px;border-radius:4px}
  .standings.cor li i{font-style:normal;color:var(--ink-soft);text-align:right}.standings.cor li b{white-space:nowrap}.standings.cor li.me{background:var(--btn)}.standings.cor li.salto{border-top:1px dashed var(--line);margin-top:3px;padding-top:3px;border-radius:0}
  .standings.cor em{font-style:normal;color:var(--warn);font-size:.8rem;font-weight:600}.rule{font-size:.84rem}.panel .row button{padding:3px 7px;font-size:.88rem}.topbar .where{font-size:.88rem}`;
  document.head.append(st);
  const MAX = 11, cogn = n => { const p = n.split(" "); return p.length > 1 ? p.slice(1).join(" ") : n; };
  const corto = n => n.length <= MAX ? n : n.slice(0, MAX - 1).replace(/[aeiou\s]+$/i, "") + ".";
  window.__righe = (rank, me) => { const k = rank.indexOf(me); return rank.map((b, i) => i).filter(i => i < 3 || Math.abs(i - k) <= 3); };
  window.__bozza = () => {
    const me = R.boats[0], rank = [...R.boats].sort((a, b) => (+a.li || 0) - (+b.li || 0)); const ord = [...document.querySelectorAll("#standings li b")].map(x => x.textContent), giusti = ord.map(n => R.boats.find(b => b.name === n)).filter(Boolean);
    const S = document.getElementById("standings"), voci = [...S.children].map(l => ({ t: l.textContent })), I = window.__righe(giusti, me); let pr = -1;
    if (window.__finta){ /* solo per la foto: tu a meta' classifica, con distacchi inventati */ const f = window.__finta; giusti.splice(giusti.indexOf(me), 1); giusti.splice(f, 0, me); voci.forEach((v, i) => { v.t = i === f ? "" : i < f ? (f - i) * 9 + " s avanti" : (i - f) * 7 + " s dietro"; }); I.length = 0; I.push(...window.__righe(giusti, me)); }
    const cg = giusti.map(b => cogn(b.name)); S.classList.add("cor");
    S.innerHTML = I.map(i => { const b = giusti[i], g = (voci[i].t.match(/(\d+ s (avanti|dietro)|alla pari)/) || [""])[0], p = (b.pp || 0); const nome = b.me ? "Tu" : corto((cg.filter(x => x === cg[i]).length > 1 ? b.name[0] + ". " : "") + cg[i]); const s = pr >= 0 && i > pr + 1; pr = i;
      return `<li class="${b.me ? "me" : ""}${s ? " salto" : ""}"><i>${i + 1}</i><b>${nome}${p ? ` <em>+${p}p</em>` : ""}</b><span>${g}</span></li>`; }).join("");
    const T = { ctlTiller: "Timone", ctlSheet: "Randa", ctlJib: "Fiocco" }; for (const q in T){ const e = document.querySelector("#" + q + " label span"); if (e) e.textContent = T[q]; }
    for (const id of ["vSh", "vJib"]){ const e = document.getElementById(id); if (e) e.textContent = e.textContent.replace("boma a ", "").replace("automatico · ", "auto "); }
    { const e = document.getElementById("vTil"); if (e) e.textContent = e.textContent.replace("a sinistra", "sin.").replace("a dritta", "dr.").replace("al centro", "centro"); }
    { const r = document.getElementById("rBrief"), q = document.getElementById("rRow"); if (r && q){ q.append(r); r.textContent = "Istruz."; } }
    { const e = document.getElementById("rRule"), m = e && e.textContent.match(/^Contatto(?: con ([^:]+))?: ?(.*)\(regola (\d+)\)\. Penalità di ([\d,]+) punti/); /* frase corta in acqua, per esteso dopo (Ale, 19 dic) */
      if (m){ const mio = !!m[1], lei = m[1] || m[2].split(" era ")[0].split(" doveva ")[0]; e.textContent = "Contatto: colpa " + (mio ? "tua" : "di " + cogn(lei)); } }
    const w = document.getElementById("where"); if (w) w.textContent = w.textContent.replace(" · regata", "");
    const P = document.querySelector(".panel"); return { righe: I.length, eccesso: P.scrollHeight - P.clientHeight, largo: P.scrollWidth - P.clientWidth, tagliate: [...S.querySelectorAll("li")].filter(l => l.scrollWidth > l.clientWidth).length };
  };
})();
