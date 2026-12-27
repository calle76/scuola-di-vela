// Sagoma semplice al posto della barca (la barca vera viene dopo). Pesa gia' quanto il tetto deciso: circa 60.000 triangoli e 40 chiamate di disegno.
import * as THREE from 'three';

const LUNGA = 11.92, LARGA = 3.77;
/* pezzo di superficie (u, v da 0 a 1) diviso in gruppi: ogni gruppo e' una chiamata di disegno */
function superficie(fn, nu, nv, gruppi) {
  const pos = [], idx = [];
  for (let i = 0; i <= nu; i++) for (let j = 0; j <= nv; j++) pos.push(...fn(i / nu, j / nv));
  for (let i = 0; i < nu; i++) for (let j = 0; j < nv; j++) { const a = i * (nv + 1) + j, b = a + nv + 1; idx.push(a, b, a + 1, b, b + 1, a + 1); }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
  for (let k = 0; k < gruppi; k++) { const riga = nv * 6, a = Math.floor(k * nu / gruppi) * riga, b = Math.floor((k + 1) * nu / gruppi) * riga; g.addGroup(a, b - a, 0); }
  g.userData = { fn, nu, nv };
  return g;
}
/* u: 0 poppa, 1 prua */
const bordo = u => 1.02 + 0.42 * Math.pow(u, 2.2) + 0.05 * (1 - u);
const mezza = u => LARGA / 2 * Math.pow(Math.max(0, 1 - Math.pow(Math.max(0, (u - 0.40) / 0.6), 2.1)), 0.86) * (1 - 0.26 * Math.pow(Math.max(0, (0.40 - u) / 0.40), 2));
const fondo = u => -0.52 * Math.pow(Math.max(0, Math.sin(Math.PI * Math.min(1, 0.06 + u * 0.95))), 0.8) + 0.12 * Math.pow(1 - u, 4) + 0.35 * Math.pow(u, 14);
const xDi = (u, y) => -LUNGA / 2 + u * LUNGA - 0.42 * (1 - Math.min(1, Math.max(0, (y + 0.5) / 1.9))) * Math.pow(u, 6);

export function creaSagoma() {
  const g = new THREE.Group();
  /* opaco dove la superficie e' opaca, lucido semplice per scafo e albero: su schede vecchie costa meno della meta' */
  const O = c => new THREE.MeshLambertMaterial({ color: c, side: THREE.DoubleSide }), L = (c, s, n) => new THREE.MeshPhongMaterial({ color: c, specular: s, shininess: n, side: THREE.DoubleSide });
  const bianco = L(0xe9eef0, 0x333333, 70), coperta = O(0xcfc9ba), vela = O(0xf1efe8), alluminio = L(0xa9aeb2, 0x666666, 40), piombo = O(0x24303a);
  const metti = (geo, mat, sottile = false) => {
    const m = new THREE.Mesh(geo, geo.groups.length ? [mat] : mat), d = geo.userData; m.receiveShadow = !sottile; g.add(m);
    if (!d.fn || d.nu < 60) { m.castShadow = !sottile; return; }
    /* le superfici grandi fanno ombra con una copia quattro volte meno fine per lato, che nel disegno normale non si vede (zero triangoli) */
    const s = superficie(d.fn, Math.round(d.nu / 4), Math.round(d.nv / 4), 0), o = new THREE.Mesh(s, mat); o.castShadow = true; s.setDrawRange(0, 0);
    o.onBeforeShadow = () => s.setDrawRange(0, Infinity); o.onAfterShadow = () => s.setDrawRange(0, 0); g.add(o);
  };
  metti(superficie((u, v) => {
    const a = (v - 0.5) * Math.PI, s = Math.sin(a), c = Math.cos(a), b = bordo(u), f = fondo(u);
    const z = mezza(u) * Math.sign(s) * Math.pow(Math.abs(s), 0.62), y = b - (b - f) * Math.pow(Math.max(c, 0), 0.72);
    return [xDi(u, y), y, z];
  }, 200, 90, 16), bianco);
  metti(superficie((u, v) => { const z = mezza(u) * (v * 2 - 1); return [xDi(u, bordo(u)), bordo(u) + 0.07 * (1 - (v * 2 - 1) ** 2), z]; }, 60, 20, 4), coperta);
  metti(superficie((u, v) => { const z = mezza(0) * (v * 2 - 1), k = Math.pow(Math.max(0, 1 - Math.pow(Math.abs(v * 2 - 1), 1 / 0.62 * 1.4)), 0.6); const y = bordo(0) - (bordo(0) - fondo(0)) * k * u; return [xDi(0, y), y, z]; }, 4, 30, 1), bianco);
  /* tuga bassa */
  metti(superficie((u, v) => {
    const a = v * Math.PI, x = -1.6 + 4.6 * u, l = 1.05 * (1 - 0.35 * u) , h = 0.42 * Math.pow(Math.sin(Math.PI * Math.min(1, 0.12 + u * 0.88)), 0.5);
    return [x, 1.12 + 0.1 * u + h * Math.pow(Math.sin(a), 0.5), l * Math.cos(a)];
  }, 30, 24, 2), bianco);
  /* deriva col bulbo e timone */
  const ala = (x0, corda, y0, y1, sp) => superficie((u, v) => { const a = v * Math.PI * 2, t = 1 - 0.25 * u; return [x0 - 0.2 * u + corda * t * Math.cos(a) / 2, y0 + (y1 - y0) * u, sp * t * Math.sin(a) * (0.6 + 0.4 * Math.cos(a))]; }, 10, 24, 1);
  metti(ala(0.5, 1.7, -0.35, -2.2, 0.11), piombo); metti(ala(-4.9, 0.55, -0.1, -1.7, 0.05), piombo);
  const bulbo = new THREE.SphereGeometry(1, 24, 12); bulbo.scale(1.15, 0.2, 0.24); bulbo.translate(0.3, -2.2, 0); metti(bulbo, piombo);
  /* albero, boma, vele aperte sottovento (sinistra, -z) */
  const cil = (a, b, r1, r2) => { const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), l = A.distanceTo(B), c = new THREE.CylinderGeometry(r2, r1, l, 12); c.translate(0, l / 2, 0); c.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.clone().sub(A).normalize())); c.translate(...a); return c; };
  const XA = 1.05, CIMA = 17.4, BY = 2.55;
  metti(cil([XA, 1.1, 0], [XA - 0.25, CIMA, 0], 0.095, 0.06), alluminio);
  const ang = 0.72, dir = [-Math.cos(ang), -Math.sin(ang)];
  metti(cil([XA - 0.1, BY, 0], [XA + 5.05 * dir[0], BY + 0.08, 5.05 * dir[1]], 0.07, 0.06), alluminio);
  metti(superficie((u, v) => {
    const y = BY + 0.12 + 14.5 * u, corda = 4.95 * (1 - u) * (1 + 0.75 * u) * 0.985 + 0.16, tw = ang + 0.24 * u, p = 0.115 * corda * Math.sin(Math.PI * Math.pow(v, 0.8));
    return [XA - 0.09 - 0.22 * u - v * corda * Math.cos(tw) + p * Math.sin(tw), y, -v * corda * Math.sin(tw) - p * Math.cos(tw)];
  }, 100, 60, 7), vela);
  const prua = [5.55, 1.55], testa = [XA - 0.1, 15.9];
  metti(superficie((u, v) => {
    const fx = prua[0] + (testa[0] - prua[0]) * u, fy = prua[1] + (testa[1] - prua[1]) * u, corda = 5.9 * (1 - u) + 0.05, tw = 0.40 + 0.34 * u, p = 0.14 * corda * Math.sin(Math.PI * Math.pow(v, 0.75));
    return [fx - v * corda * Math.cos(tw) + p * Math.sin(tw), fy + 0.10 * v * corda * 0.6, -v * corda * Math.sin(tw) - p * Math.cos(tw)];
  }, 90, 50, 6), vela);
  for (const s of [-1, 1]) metti(cil([XA - 0.25, 1.2, s * 1.62], [XA - 0.22, 15.8, 0], 0.012, 0.012), alluminio, true);
  metti(cil([5.75, 1.45, 0], [XA - 0.22, 16.1, 0], 0.012, 0.012), alluminio, true); metti(cil([-5.9, 1.1, 0], [XA - 0.25, CIMA, 0], 0.01, 0.01), alluminio, true);
  return g;
}
