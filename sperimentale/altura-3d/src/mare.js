// Il mare: una rete a cerchi intorno alla telecamera, mossa dalle onde di onde.js, piu' le increspature lette da una piccola immagine che si ripete.
import * as THREE from 'three';
import { N_ONDE, caso, sogliaSchiuma } from './onde.js';
import { LEGGI_CIELO } from './cielo.js';

/* anelli fitti vicino, radi lontano: triangoli piu' bassi di un paio di punti dello schermo costano molto e non si vedono.
   f moltiplica la finezza; nella coordinata y si mette il passo della rete in quel punto */
function raggi(f) {
  const r = [0, 0.3]; let x = 0.3;
  while (x < 14000) { x *= 1 + (x < 3 ? 0.2 : x < 90 ? 0.052 : x < 450 ? 0.085 : 0.25) / f; r.push(x); }
  return r;
}
function rete(f, na) {
  const R = raggi(f), nr = R.length - 1;
  const pos = new Float32Array((nr + 1) * na * 3), idx = new Uint32Array(nr * na * 12); let p = 0;
  for (let i = 0; i <= nr; i++) {
    const r = R[i], passo = Math.max(r - (R[i - 1] || 0), r * 2 * Math.PI / na);
    for (let j = 0; j < na; j++) { const a = (j + (i % 2) * 0.5) / na * Math.PI * 2; pos[p++] = r * Math.cos(a); pos[p++] = passo; pos[p++] = r * Math.sin(a); }
  }
  p = 0;
  /* spicchio dopo spicchio, e due volte il giro intero: cosi' qualunque settore inquadrato e' un pezzo unico dell'elenco */
  for (let jj = 0; jj < 2 * na; jj++) for (let i = 0; i < nr; i++) {
    const j = jj % na;
    const a = i * na + j, b = i * na + (j + 1) % na, c = a + na, d = b + na;
    idx[p++] = a; idx[p++] = b; idx[p++] = c; idx[p++] = b; idx[p++] = d; idx[p++] = c;
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setIndex(new THREE.BufferAttribute(idx, 1)); g.userData = { na, perSpicchio: nr * 6 };
  return g;
}

/* R, G: pendenza delle increspature (media 0, varianza 1 in tutto); B: macchie larghe; A: bolle fini. Tutto si ripete senza bordi. */
function increspature(N) {
  const r = caso(31), tab = new Float32Array(N), sen = new Float32Array(N);
  for (let i = 0; i < N; i++) { tab[i] = Math.cos(i / N * 2 * Math.PI); sen[i] = Math.sin(i / N * 2 * Math.PI); }
  const ch = [0, 1, 2, 3].map(() => new Float32Array(N * N));
  const somma = (n, min, max, fa) => {
    for (let q = 0; q < n; q++) {
      const m = min * Math.pow(max / min, (q + r()) / n), a = (r() + r() + r() - 1.5) * 1.5;
      fa(m, a, Math.floor(r() * N));
    }
  };
  const M = N - 1;
  somma(90, 2, N / 7, (m, a, f) => {
    const kx = Math.round(m * Math.cos(a)), kz = Math.round(m * Math.sin(a)), k = Math.hypot(kx, kz) || 1, ax = kx / k, az = kz / k;
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
      const v = sen[(kx * i + kz * j + f) & M], w = v * (0.72 + 0.28 * Math.abs(v));
      ch[0][j * N + i] += ax * w; ch[1][j * N + i] += az * w;
    }
  });
  const giro = (c, n, min, max, esp) => somma(n, min, max, (m, a, f) => {
    const b = r() * Math.PI * 2, kx = Math.round(m * Math.cos(b)), kz = Math.round(m * Math.sin(b)), g = Math.pow(m, -esp);
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) ch[c][j * N + i] += g * tab[(kx * i + kz * j + f) & M];
  });
  giro(2, 28, 1, 14, 0.9); giro(3, 60, 6, N / 6, 0.5);
  const varia = c => { let s = 0; for (const v of ch[c]) s += v * v; return s / (N * N); };
  const sl = Math.sqrt(varia(0) + varia(1)), sb = Math.sqrt(varia(2)), sa = Math.sqrt(varia(3));
  const d = new Uint8Array(N * N * 4), H = v => Math.round(Math.min(1, Math.max(0, v / 8 + 0.5)) * 255); /* 8 bit: le schede vecchie la leggono al doppio della velocita' */
  for (let i = 0; i < N * N; i++) { d[i * 4] = H(ch[0][i] / sl); d[i * 4 + 1] = H(ch[1][i] / sl); d[i * 4 + 2] = H(ch[2][i] / sb); d[i * 4 + 3] = H(ch[3][i] / sa); }
  const t = new THREE.DataTexture(d, N, N, THREE.RGBAFormat, THREE.UnsignedByteType);
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.needsUpdate = true;
  return t;
}

/* tre letture della stessa immagine: lato in metri, angolo, velocita' (m/s), peso */
/* le onde piu' lunghe si calcolano ai vertici della rete, le altre punto per punto */
const LUNGHE = 6;
const STRATI = [[4.7, 0.25, 0.9, 0.62], [12.9, -0.32, 1.7, 0.6], [34.0, 0.1, 2.9, 0.5]];

export class Mare {
  constructor(mare, cielo, q) {
    this.m = mare; this.F = new Float32Array(N_ONDE); this.v = new THREE.Vector3(); this.d = new THREE.Vector3();
    const o = mare.onde, tex = increspature(q.trama);
    tex.anisotropy = q.aniso;
    /* Cox e Munk: varianza della pendenza del mare = 0,003 + 0,00512 U; alle increspature tocca quello che le onde grandi non danno */
    const tot = 0.003 + 0.00512 * mare.U, grandi = o.reduce((s, w) => s + (w.a * w.k) ** 2 / 2, 0);
    this.varFine = Math.max(tot - grandi, 0.008);
    this.u = {
      uOnda: { value: o.map(w => new THREE.Vector4(w.kx, w.kz, w.a, w.L)) }, uDir: { value: o.map(w => new THREE.Vector2(w.dx, w.dz)) }, uFase: { value: this.F },
      uCentro: { value: new THREE.Vector2() }, uOcchio: { value: new THREE.Vector3() },
      uTrama: { value: tex }, uStrato: { value: STRATI.map(() => new THREE.Vector4()) }, uSpost: { value: STRATI.map(() => new THREE.Vector2()) }, uMacchie: { value: new THREE.Vector4() },
      uVarFine: { value: this.varFine }, uSoglia: { value: sogliaSchiuma(mare, 0.012) }, uBarca: { value: new THREE.Vector4(1, 0, 4, 0) }, uInv: { value: o.map(w => 1 / w.L) }, uAK: { value: o.map(w => w.a * w.k) }, uAK2: { value: o.map(w => (w.a * w.k) ** 2 / 2) },
      uCielo: cielo.u.uCielo, uSole: cielo.u.uSole, uAmb: { value: cielo.zenit }, uColSole: cielo.u.uColSole,
    };
    this.oggetto = new THREE.Mesh(rete(q.rete, q.reteA), new THREE.ShaderMaterial({ uniforms: this.u, side: THREE.DoubleSide, vertexShader: VERT, fragmentShader: FRAG }));
    this.oggetto.frustumCulled = false; this.oggetto.renderOrder = 5;
  }
  /* solo il settore che la telecamera inquadra (con un margine); se guarda quasi a piombo, tutto il giro */
  inquadra(cam, sopra) {
    const { na, perSpicchio } = this.oggetto.geometry.userData, v = this.v, d = this.d;
    cam.updateMatrixWorld(); cam.getWorldDirection(d);
    const az = Math.atan2(d.z, d.x); let mezzo = 0, tutto = false;
    for (const x of [-1, 1]) for (const y of [-1, 0, 1]) {
      v.set(x, y, 0.5).unproject(cam).sub(cam.position).normalize();
      if (v.y < -0.9 || d.y < -0.9) tutto = true;
      let a = Math.atan2(v.z, v.x) - az; a = Math.atan2(Math.sin(a), Math.cos(a)); mezzo = Math.max(mezzo, Math.abs(a));
    }
    mezzo += 0.08 + 0.5 / Math.max(sopra, 0.6);
    if (tutto || mezzo > 2.8) { this.oggetto.geometry.setDrawRange(0, na * perSpicchio); return; }
    const g = 2 * Math.PI, da = Math.floor((((az - mezzo) % g) + g) % g / g * na) - 1, n = Math.ceil(2 * mezzo / g * na) + 3, i = (da + na) % na;
    this.oggetto.geometry.setDrawRange(i * perSpicchio, Math.min(n, na) * perSpicchio);
  }
  /* ox, oz: dove sta la barca nel mondo (l'origine del disegno si muove con lei) */
  aggiorna(t, ox, oz, occhio, prua, vel) {
    this.u.uOcchio.value.copy(occhio); this.u.uCentro.value.set(occhio.x, occhio.z);
    this.u.uBarca.value.set(Math.cos(prua), Math.sin(prua), vel, 0);
    const g = v => v - Math.floor(v);
    STRATI.forEach(([lato, ang, v], i) => {
      const c = Math.cos(ang) / lato, s = Math.sin(ang) / lato;
      this.u.uStrato.value[i].set(c, s, -s, c);
      const x = ox - v * t * Math.cos(ang), z = oz - v * t * Math.sin(ang);
      this.u.uSpost.value[i].set(g(c * x + s * z), g(-s * x + c * z));
    });
    this.u.uMacchie.value.set(g((ox - 5 * t) / 310), g(oz / 310), g((ox - 4 * t) / 97), g(oz / 97));
  }
}

const VERT = `
precision highp float;
uniform vec4 uOnda[${N_ONDE}]; uniform vec2 uDir[${N_ONDE}]; uniform float uFase[${N_ONDE}];
uniform vec2 uCentro; uniform float uAK2[${N_ONDE}]; varying float vPersa;
varying vec2 vP; varying vec3 vW; varying vec4 vL; varying float vM; varying vec3 vOriz;
uniform vec3 uOcchio;
${LEGGI_CIELO}
void main(){
  float jx = 1.0, jz = 1.0, jm = 0.0; vec2 lunga = vec2(0.0);
  vec2 p = uCentro + position.xz; float passo = position.y; vPersa = 0.0;
  vec3 s = vec3(0.0);
  for(int i=0;i<${N_ONDE};i++){
    float w = 1.0 - smoothstep(0.22, 0.5, passo / uOnda[i].w);
    if(w <= 0.0){ if(i < ${LUNGHE}) vPersa += uAK2[i]; continue; }
    float f = dot(uOnda[i].xy, p) + uFase[i], a = uOnda[i].z * w;
    float sf = sin(f), cf = cos(f), ak = a*length(uOnda[i].xy)*cf;
    s.y += a*cf; s.xz -= uDir[i]*a*sf;
    if(i < ${LUNGHE}){ jx -= uDir[i].x*uDir[i].x*ak; jz -= uDir[i].y*uDir[i].y*ak; jm -= uDir[i].x*uDir[i].y*ak; lunga -= uOnda[i].xy*a*sf; vPersa += uAK2[i]*(1.0-w*w); }
  }
  vL = vec4(lunga, jx*jz - jm*jm, s.y);
  /* la terra e' curva: da lontano il mare scende e fa l'orizzonte */
  s.y -= dot(position.xz, position.xz) / 12742000.0;
  vP = p; vW = vec3(p.x+s.x, s.y, p.y+s.z);
  vec3 via = vW - uOcchio; float dist = length(via);
  vM = 1.0 - exp(-pow(dist/9500.0, 1.35));
  vOriz = cielo(normalize(vec3(via.x, 0.012*dist, via.z)), 3.0);
  gl_Position = projectionMatrix * viewMatrix * vec4(vW, 1.0);
}`;

const FRAG = `
precision highp float;
uniform vec4 uOnda[${N_ONDE}]; uniform vec2 uDir[${N_ONDE}]; uniform float uFase[${N_ONDE}];
uniform vec3 uOcchio, uSole, uColSole; uniform sampler2D uTrama; uniform vec4 uStrato[3]; uniform vec2 uSpost[3]; uniform vec4 uMacchie, uBarca;
uniform float uVarFine, uSoglia, uInv[${N_ONDE}], uAK2[${N_ONDE}], uAK[${N_ONDE}];
varying vec2 vP; varying vec3 vW; varying vec4 vL; varying float vM; varying vec3 vOriz; varying float vPersa; uniform vec3 uAmb;
${LEGGI_CIELO}
void main(){
  vec2 gx = dFdx(vP), gy = dFdy(vP);
  float impronta = max(length(gx), length(gy));
  vec3 V = uOcchio - vW; float dist = length(V); V /= dist;

  /* onde grandi, punto per punto; quelle piu' corte di due punti dello schermo diventano ruvidita' */
  vec2 pend = vL.xy; float J = vL.z, h = vL.w, persa = vPersa;
  for(int i=${LUNGHE};i<${N_ONDE};i++){
    float w = clamp(1.6 - 3.2*impronta*uInv[i], 0.0, 1.0);
    persa += uAK2[i]*(1.0-w*w);
    if(w > 0.0){ float f = dot(uOnda[i].xy, vP) + uFase[i]; pend -= uOnda[i].xy * (uOnda[i].z * w * sin(f)); J -= uAK[i] * w * cos(f); }
  }
  vec2 grande = pend / max(J, 0.4);
  /* chiazze di vento: dove l'acqua e' piu' o meno increspata */
  float forza = clamp(1.0 + 0.32*(texture2D(uTrama, vP/310.0 + uMacchie.xy).b*8.0 - 4.0), 0.35, 1.8);
  vec2 fine = vec2(0.0); float bolle = 0.0, trama = 0.0;
  ${STRATI.map((s, i) => `{ vec2 uv = vec2(dot(uStrato[${i}].xy, vP), dot(uStrato[${i}].zw, vP)) + uSpost[${i}];
    vec4 t = texture2D(uTrama, uv)*8.0 - 4.0; vec2 g = t.rg * ${s[3].toFixed(3)}; fine += vec2(${Math.cos(s[1]).toFixed(5)}*g.x - ${Math.sin(s[1]).toFixed(5)}*g.y, ${Math.sin(s[1]).toFixed(5)}*g.x + ${Math.cos(s[1]).toFixed(5)}*g.y);
    ${i < 2 ? 'bolle += t.a*0.5; trama += t.b*0.5;' : ''}
    persa += uVarFine * ${(s[3] ** 2).toFixed(4)} * forza*forza * smoothstep(0.004, 0.16, impronta/${s[0].toFixed(1)}); }`).join('\n  ')}
  float sf = sqrt(uVarFine) * forza;

  /* acqua smossa dalla barca: scia a poppa e baffi lungo lo scafo, nelle coordinate della barca */
  vec2 b = vec2(dot(vW.xz, uBarca.xy), dot(vW.xz, vec2(-uBarca.y, uBarca.x)));
  float scia = 0.0, liscia = 0.0, lato = 99.0;
  if(b.x > -240.0 && b.x < 6.5 && abs(b.y) < 18.0){
  float dietro = -b.x - 5.2, corsa = uBarca.z / 4.0;
  float largo = 1.0 + 0.045*max(dietro,0.0), bordoScia = abs(abs(b.y) - largo*0.85);
  scia = step(0.0, dietro) * exp(-max(dietro,0.0)/26.0) * (smoothstep(largo*1.15, largo*0.4, abs(b.y))*0.55 + 0.6*exp(-bordoScia*bordoScia*5.0));
  float mezza = 1.72 * sqrt(max(0.0, 1.0 - pow(max(0.0, (b.x+0.8)/6.7), 2.0))) * step(b.x, 5.9) * step(-6.0, b.x);
  lato = abs(b.y) - mezza;
  scia += step(-5.9, b.x) * step(b.x, 5.95) * exp(-max(lato,0.0)*(2.6 - 1.2*smoothstep(4.0,-4.0,b.x))) * 0.62;
  scia *= corsa;
  liscia = step(0.0,dietro) * exp(-max(dietro,0.0)/70.0) * smoothstep(largo*1.5, largo*0.6, abs(b.y));
  sf *= 1.0 - 0.45*liscia;
  }

  vec2 pn = grande + fine*sf;
  vec3 N = normalize(vec3(-pn.x, 1.0, -pn.y));
  float cv = dot(N, V);
  if(cv < 0.03){ N = normalize(N + V*(0.03 - cv)*1.05); cv = max(dot(N,V), 0.02); }
  float sig = sqrt(persa);

  /* riflesso del cielo: formula media per un mare ruvido (Bruneton e altri 2010) */
  float F = 0.02 + 0.98 * pow(1.0 - cv, 5.0*exp(-2.69*sig)) / (1.0 + 22.7*pow(sig, 1.5));
  vec3 R = reflect(-V, N); R.y = abs(R.y) + sig*0.55; R = normalize(R);
  vec3 spec = cielo(R, log2(1.0 + (sig*0.9 + 0.012)*${'uTexRad'}));

  /* sole sull'acqua: quante faccette sono girate nel modo giusto (pendenze gaussiane, Cox e Munk) */
  vec3 H = normalize(V + uSole); vec2 sH = -H.xz / max(H.y, 0.05);
  float v2 = 2.0*(persa + 0.0011); vec2 dH = sH - pn;
  float q2 = dot(dH,dH)/v2; vec3 sole = vec3(0.0);
  if(q2 < 11.0){
  float p = exp(-q2) / (3.14159*v2);
  float FH = 0.02 + 0.98*pow(1.0 - max(dot(V,H),0.0), 5.0);
  sole = uColSole * 20.0 * FH * p / (4.0 * max(cv, 0.12) * pow(max(H.y,0.05), 4.0)) * smoothstep(-0.02, 0.06, uSole.y);
  }

  /* luce che esce dall'acqua: blu in profondita', verde nelle creste controluce */
  vec3 amb = uAmb;
  float alto = clamp(h*1.1 + 0.35, 0.0, 1.4);
  float contro = pow(max(dot(-V.xz, normalize(uSole.xz)), 0.0), 2.0) * (1.0 - uSole.y*0.6);
  float inclin = clamp(length(pn)*2.2, 0.0, 1.0);
  vec3 dentro = vec3(0.0045,0.024,0.046) * (amb*1.6 + uColSole*uSole.y*5.0);
  dentro += vec3(0.006,0.062,0.056) * alto * (0.25 + 1.5*contro*inclin) * (uColSole*1.6*(0.35+uSole.y) + amb*0.5);
  vec3 col = mix(dentro, spec, F) + min(sole, vec3(40.0));

  /* schiuma: dove l'onda si stringe, e intorno alla barca */
  float ruga = 0.5 + 0.22*bolle + 0.2*trama;
  float vicina = 1.0 - smoothstep(0.3, 2.5, impronta);
  float cresta = smoothstep(uSoglia + 0.03, uSoglia - 0.05, J + 0.02*trama);
  float qs = clamp(cresta*0.95 + scia, 0.0, 1.0);
  float sch = mix(qs*0.5, smoothstep(1.0 - qs, 1.42 - qs*0.9, ruga + 0.12), vicina) * step(0.01, qs);
  vec3 bianca = (amb*0.9 + uColSole*(0.25 + max(dot(N,uSole),0.0))*4.6) * 0.62;
  col = mix(col, bianca, clamp(sch, 0.0, 0.92));
  col += vec3(0.01,0.09,0.085) * (uColSole*1.4 + amb*0.5) * clamp(scia*0.5 + liscia*0.12, 0.0, 0.5) * (1.0 - sch);

  /* ombra morbida dello scafo sull'acqua */
  if(lato < 6.0) col *= 1.0 - 0.45*exp(-max(lato,0.0)*2.2) * step(-6.0,b.x)*step(b.x,5.95) * (1.0 - sch*0.7);

  /* foschia: lontano il mare prende il colore dell'aria */
  col = mix(col, vOriz, vM);
  gl_FragColor = vec4(col, 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`.replace('uTexRad', '326.0');
