// Prototipo 3D d'altura (voce 220), prima parte: mare, cielo, sagoma, tasto «Misura». Non fa parte del gioco.
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { N_ONDE, creaOnde, fasi, altezza } from './onde.js';
import { Cielo, SOLI } from './cielo.js';
import { Mare } from './mare.js';
import { Bordi } from './bordi.js';
import { creaSagoma } from './sagoma.js';
import { DURATA, GIRI, conta, verdetto } from './misura.js';

const QUALITA = {
  bassa: { scala: 0.75, aa: false, rete: 0.7, reteA: 160, cielo: 2048, trama: 256, aniso: 2, ombra: 1024 },
  media: { scala: 1, aa: false, ritocco: true, rete: 1, reteA: 256, cielo: 4096, trama: 512, aniso: 2, ombra: 1024 },
  alta: { scala: 2, aa: true, rete: 1.6, reteA: 384, cielo: 8192, trama: 512, aniso: 8, ombra: 2048 },
};
const $ = id => document.getElementById(id);
const par = new URLSearchParams(location.search);
const nomeQ = QUALITA[par.get('qualita')] ? par.get('qualita') : 'media', q = QUALITA[nomeQ];
const VENTO = 12, VEL = 4.1, PRUA = 80 * Math.PI / 180, SBANDA = -11 * Math.PI / 180;

function errore(t) { $('avviso').textContent = t; $('avviso').hidden = false; $('carica').hidden = true; }

function avvia() {
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas: $('campo'), antialias: par.has("lisci") ? par.get("lisci") === "1" : q.aa, powerPreference: 'high-performance' }); }
  catch (e) { errore('Questo browser non riesce ad aprire il 3D (WebGL 2). Scrivi a Ale quale PC e quale browser stai usando.'); return; }
  const gl = renderer.getContext(), dbg = gl.getExtension('WEBGL_debug_renderer_info');
  const scheda = gl.getParameter(dbg ? dbg.UNMASKED_RENDERER_WEBGL : gl.RENDERER);
  const aMano = /swiftshader|llvmpipe|softpipe|basic render/i.test(scheda);
  q.cielo = Math.min(q.cielo, renderer.capabilities.maxTextureSize);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
  renderer.info.autoReset = false;

  const scena = new THREE.Scene(), cam = new THREE.PerspectiveCamera(42, 2, 0.4, 30000);
  const mare = creaOnde(VENTO), cielo = new Cielo(renderer, q), acqua = new Mare(mare, cielo, q), barca = creaSagoma();
  barca.rotation.order = 'YZX';
  scena.add(acqua.oggetto, cielo.cupola, barca);
  const sole = new THREE.DirectionalLight(0xffffff, 1);
  sole.castShadow = true; sole.shadow.mapSize.set(q.ombra, q.ombra); sole.shadow.bias = -0.002; sole.shadow.normalBias = 0.09;
  Object.assign(sole.shadow.camera, { left: -13, right: 13, top: 13, bottom: -13, near: 1, far: 90 }); sole.shadow.camera.updateProjectionMatrix();
  const diffusa = new THREE.HemisphereLight(0xffffff, 0xffffff, 1); scena.add(diffusa, sole, sole.target); sole.target.position.set(0, 7, 0);

  let soleOra = 'mattina';
  function mettiSole(n) {
    soleOra = n; const r = cielo.metti(n);
    diffusa.color.copy(r.alto); diffusa.groundColor.copy(r.basso); diffusa.intensity = Math.PI; renderer.toneMappingExposure = r.espo;
    sole.color.copy(cielo.colore); sole.intensity = 7.5; sole.position.copy(cielo.sole).multiplyScalar(45).add(sole.target.position);
    document.querySelectorAll('[data-sole]').forEach(b => b.classList.toggle('su', b.dataset.sole === n));
  }

  const comandi = new OrbitControls(cam, renderer.domElement);
  Object.assign(comandi, { enablePan: false, enableDamping: true, minDistance: 9, maxDistance: 160, maxPolarAngle: 1.62, autoRotate: true, autoRotateSpeed: 0.5 });
  cam.position.set(-21, 5.5, 20); comandi.target.set(0, 5, 0);
  renderer.domElement.addEventListener('pointerdown', () => { if (!misura) gira(false); });
  function gira(s) { comandi.autoRotate = s; $('gira').classList.toggle('su', s); }

  function misuraSchermo() { renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2) * (q.scala < 1 ? q.scala : 1) / (q.scala === 1 ? Math.max(1, window.devicePixelRatio || 1) : 1));
    renderer.setSize(innerWidth, innerHeight); cam.aspect = innerWidth / innerHeight; cam.updateProjectionMatrix(); }
  addEventListener('resize', misuraSchermo); misuraSchermo();

  /* assetto: la barca segue l'acqua sotto di se' con una molla e un freno (ipotesi nostre, la fisica vera e' il passo 2) */
  const F = new Float64Array(N_ONDE), ass = { y: 0, b: 0, r: 0, vy: 0, vb: 0, vr: 0 };
  function bersaglio(ox, oz, t) {
    fasi(mare, ox, oz, t, F);
    const c = Math.cos(PRUA), s = Math.sin(PRUA); let H = 0, P = 0, R = 0, n = 0, pp = 0, rr = 0;
    for (let i = -2; i <= 2; i++) for (let j = -1; j <= 1; j++) {
      const l = i * 2.4, w = j * 1.3, h = altezza(mare, F, c * l - s * w, s * l + c * w);
      H += h; P += h * l; R += h * w; pp += l * l; rr += w * w; n++;
    }
    return [H / n, Math.atan(P / pp), -Math.atan(R / rr) * 0.45];
  }
  function muovi(dt, ox, oz, t) {
    const [H, P, R] = bersaglio(ox, oz, t);
    for (let r = Math.min(dt, 0.1); r > 1e-6; r -= 1 / 120) {
      const d = Math.min(r, 1 / 120), m = (k, v, a, w, z) => { ass[v] += ((a - ass[k]) * w * w - 2 * z * w * ass[v]) * d; ass[k] += ass[v] * d; };
      m('y', 'vy', H, 3.4, 0.6); m('b', 'vb', P * 0.8, 3.2, 0.5); m('r', 'vr', R, 2.0, 0.35);
    }
  }
  function azzera(ox, oz, t) { const [H, P, R] = bersaglio(ox, oz, t); Object.assign(ass, { y: H, b: P * 0.8, r: R, vy: 0, vb: 0, vr: 0 }); }

  const bordi = q.ritocco ? new Bordi() : null;
  function disegna() { renderer.render(scena, cam); if (bordi) bordi.passa(renderer); }
  let misura = null, avvio = 0, prima = null, orologio = 0, ultimo = null;
  const triangoli = { n: 0, c: 0 };
  function quadro(ora) {
    requestAnimationFrame(quadro);
    let dt = prima === null ? 0 : (ora - prima) / 1000; prima = ora;
    if (misura) passoMisura(ora); 
    if (misura && misura.fase === 'gira') orologio = (ora - misura.inizio) / 1000; else orologio += Math.min(dt, 0.1);
    const t = orologio + 40, ox = Math.cos(PRUA) * VEL * t, oz = Math.sin(PRUA) * VEL * t;
    muovi(dt, ox, oz, t); 
    barca.position.y = ass.y; barca.rotation.set(SBANDA + ass.r, -PRUA, ass.b);
    if (misura) telecameraMisura(orologio); else comandi.update(dt);
    const sotto = altezza(mare, F, cam.position.x, cam.position.z) + 0.7;
    if (cam.position.y < sotto) { cam.position.y = sotto; cam.lookAt(0, 5, 0); }
    acqua.aggiorna(t, ox, oz, cam.position, PRUA, VEL); acqua.F.set(F); acqua.inquadra(cam, cam.position.y - sotto + 0.7);
    renderer.info.reset(); disegna();
    triangoli.n = renderer.info.render.triangles; triangoli.c = renderer.info.render.calls;
    if (!avvio) { gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(4)); avvio = performance.now() / 1000; $('carica').hidden = true; document.body.classList.add('pronto'); }
  }

  /* ---- Misura: sempre lo stesso mare, lo stesso sole, lo stesso giro ---- */
  function telecameraMisura(t) {
    const a = t / DURATA * Math.PI * 2 + 2.2, d = 30 + 14 * Math.sin(t / DURATA * Math.PI * 4), y = 7.5 + 5.5 * Math.sin(t / DURATA * Math.PI * 6 - 1.2);
    cam.position.set(Math.cos(a) * d, y, Math.sin(a) * d); cam.lookAt(0, 5, 0);
  }
  function partiGiro(ora) { Object.assign(misura, { fase: 'gira', inizio: ora, tempi: [ora] }); azzera(Math.cos(PRUA) * VEL * 40, Math.sin(PRUA) * VEL * 40, 40); }
  function passoMisura(ora) {
    if (misura.fase === 'prepara') { if (++misura.attesa > 20) partiGiro(ora); return; }
    misura.tempi.push(ora);
    const s = (ora - misura.inizio) / 1000;
    if (s >= DURATA) {
      misura.giri.push(conta(misura.tempi, misura.inizio));
      if (misura.giri.length >= misura.quanti) { finisci(); return; }
      partiGiro(ora);
    }
    const resto = Math.ceil((misura.quanti - misura.giri.length) * DURATA - (ora - misura.inizio) / 1000);
    if (resto !== misura.resto) { misura.resto = resto; $('conto').textContent = `Misura in corso: giro ${misura.giri.length + 1} di ${misura.quanti}, ancora ${resto} s. Non toccare niente (Esc per fermare).`; }
  }
  function inizia() {
    if (misura) return;
    const soloPrima = soleOra; if (soleOra !== 'mattina') mettiSole('mattina');
    misura = { fase: 'prepara', attesa: 0, giri: [], quanti: GIRI, nascosta: document.hidden, sole: soloPrima, larga: innerWidth, alta: innerHeight };
    document.body.classList.add('misura'); $('esito').hidden = true; $('conto').hidden = false; $('conto').textContent = 'Si parte…';
  }
  function chiudi() { const s = misura.sole; misura = null; document.body.classList.remove('misura'); $('conto').hidden = true; cam.position.set(-21, 5.5, 20); if (s !== 'mattina') mettiSole(s); }
  const n1 = x => x.toFixed(1).replace('.', ',');
  function finisci() {
    const g = misura.giri, cambiata = misura.larga !== innerWidth || misura.alta !== innerHeight, v = verdetto(g, avvio, nomeQ, misura.nascosta || cambiata);
    ultimo = { giri: g, avvio, qualita: nomeQ, scheda, esito: v.esito, triangoli: { ...triangoli } };
    $('testo').value = [
      `MISURA MARE 3D (prototipo 220, prima parte) — ${new Date().toLocaleString('it-IT')}`,
      `Esito: ${v.esito}`,
      ...g.map((x, i) => `Giro ${i + 1}: ${x.n} fotogrammi in ${n1(x.durata)} s (${n1(x.n / x.durata)} al secondo); mediana ${n1(x.mediana)} ms, 95% ${n1(x.p95)}, 99% ${n1(x.p99)}, massimo ${n1(x.max)}; oltre 100 ms dopo i primi 5 s: ${x.oltre100}`),
      ...v.v.map(x => `${x[1] ? 'sì' : 'NO'}  ${x[0]}`),
      `Avvio: ${n1(avvio)} s. Qualità: ${nomeQ}. Finestra: ${innerWidth}x${innerHeight}, disegno ${renderer.domElement.width}x${renderer.domElement.height}, schermo ${screen.width}x${screen.height}, ingrandimento ${window.devicePixelRatio}`,
      `Scheda video: ${scheda}${aMano ? ' — ATTENZIONE: il browser disegna SENZA scheda video' : ''}`,
      `Browser: ${navigator.userAgent}`, `Fili del processore: ${navigator.hardwareConcurrency}. Triangoli ${triangoli.n}, chiamate ${triangoli.c}`,
    ].join('\n');
    $('titoloEsito').textContent = v.esito; chiudi(); $('esito').hidden = false;
  }
  document.addEventListener('visibilitychange', () => { if (misura && document.hidden) misura.nascosta = true; });

  /* ---- Tasti e pulsanti ---- */
  document.querySelectorAll('[data-sole]').forEach(b => { b.textContent = SOLI[b.dataset.sole].nome; b.onclick = () => { if (!misura) mettiSole(b.dataset.sole); b.blur(); }; });
  document.querySelectorAll('[data-qualita]').forEach(b => { b.classList.toggle('su', b.dataset.qualita === nomeQ); b.onclick = () => { par.set('qualita', b.dataset.qualita); location.search = par.toString(); }; });
  $('gira').onclick = () => { gira(!comandi.autoRotate); $('gira').blur(); };
  $('misura').onclick = () => { $('misura').blur(); inizia(); };
  $('chiudi').onclick = () => { $('esito').hidden = true; };
  $('copia').onclick = async () => {
    const t = $('testo'); t.focus(); t.select(); let ok = false;
    try { await navigator.clipboard.writeText(t.value); ok = true; } catch (e) { try { ok = document.execCommand('copy'); } catch (e2) { ok = false; } }
    $('copia').textContent = ok ? 'Copiato' : 'Premi Ctrl+C'; setTimeout(() => { $('copia').textContent = 'Copia il testo'; }, 2500);
  };
  addEventListener('keydown', e => {
    if (e.target.tagName === 'TEXTAREA' || e.ctrlKey || e.altKey || e.metaKey) return;
    if (e.key === 'Escape') { if (misura) chiudi(); $('esito').hidden = true; }
    if (misura) return;
    if (e.key === 'g' || e.key === 'G') gira(!comandi.autoRotate);
    if (e.key === 'h' || e.key === 'H') document.body.classList.toggle('pulito');
    const s = Object.keys(SOLI)[+e.key - 1]; if (s) mettiSole(s);
  });
  if (aMano) { $('avviso').textContent = 'Il browser sta disegnando senza la scheda video: il 3D andrà a scatti. Nelle impostazioni del browser cerca «accelerazione hardware».'; $('avviso').hidden = false; }

  /* aggancio per i collaudi */
  window.__altura = { telecameraMisura, muovi, disegna, Opaco: THREE.MeshLambertMaterial, renderer, scena, acqua, cielo, sole, mare, altezza, F, cam, barca, comandi, mettiSole, gira, conta, verdetto, get ultimo() { return ultimo; }, get avvio() { return avvio; }, triangoli, scheda,
    ferma(x, y, z) { comandi.autoRotate = false; comandi.enableDamping = false; cam.position.set(x, y, z); }, unGiro() { inizia(); misura.quanti = 1; } };
  mettiSole(SOLI[par.get('sole')] ? par.get('sole') : 'mattina'); gira(true);
  requestAnimationFrame(quadro);
}
/* un respiro prima del lavoro grosso, cosi' si vede la scritta «Sto preparando il mare» */
requestAnimationFrame(() => setTimeout(avvia, 30));
