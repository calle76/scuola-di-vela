// Il cielo: calcolato una volta sola per ogni posizione del sole (diffusione dell'aria piu' nuvole) e poi letto come un'immagine.
import * as THREE from 'three';

export const SOLI = {
  mattina: { nome: 'Mattina', alt: 24, az: 128, espo: 0.62 },
  mezzogiorno: { nome: 'Mezzogiorno', alt: 56, az: 100, espo: 0.5 },
  tramonto: { nome: 'Tramonto', alt: 4.5, az: 150, espo: 0.7 },
};

const VERT_PIENO = 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }';

const FRAG_CALCOLO = `
precision highp float;
varying vec2 vUv;
uniform vec3 uSole;
uniform float uNuvole;
const float RT = 6371e3, RA = 6451e3;
const vec3 BR = vec3(5.5e-6, 13.0e-6, 22.4e-6);
const float BM = 6.0e-6;
vec2 sfera(vec3 o, vec3 d, float r){ float b = dot(o,d), c = dot(o,o) - r*r, h = b*b - c; if(h < 0.0) return vec2(1e9,-1e9); h = sqrt(h); return vec2(-b-h, -b+h); }
vec3 aria(vec3 d, out vec3 trasmessa){
  vec3 o = vec3(0.0, RT + 5.0, 0.0);
  float fine = sfera(o, d, RA).y, ds = fine / 20.0;
  float mu = dot(d, uSole), g = 0.78;
  float pR = 0.0597 * (1.0 + mu*mu);
  float pM = 0.1194 * ((1.0-g*g)*(1.0+mu*mu)) / ((2.0+g*g)*pow(1.0+g*g-2.0*mu*g, 1.5));
  vec3 sR = vec3(0.0), sM = vec3(0.0); float oR = 0.0, oM = 0.0;
  for(int i=0;i<20;i++){
    vec3 p = o + d * (float(i)+0.5) * ds;
    float h = length(p) - RT;
    float dR = exp(-h/8000.0)*ds, dM = exp(-h/1200.0)*ds;
    oR += dR; oM += dM;
    float ls = sfera(p, uSole, RA).y / 6.0, lR = 0.0, lM = 0.0;
    for(int j=0;j<6;j++){ float q = max(length(p + uSole*(float(j)+0.5)*ls) - RT, 0.0); lR += exp(-q/8000.0)*ls; lM += exp(-q/1200.0)*ls; }
    vec3 a = exp(-(BR*(oR+lR) + BM*1.1*(oM+lM)));
    sR += a*dR; sM += a*dM;
  }
  trasmessa = exp(-(BR*oR + BM*1.1*oM));
  vec3 c = 22.0 * (sR*BR*pR + sM*BM*pM);
  /* luce rimbalzata piu' volte: senza, il cielo di un solo rimbalzo e' troppo scuro in basso (ritocco nostro) */
  c += 22.0 * 0.028 * (sR*BR + sM*BM);
  return c + vec3(0.34,0.52,0.74) * (vec3(1.0) - trasmessa) * 0.62 * smoothstep(0.0, 0.5, uSole.y);
}
float h21(vec2 p){ p = fract(p*vec2(123.34, 345.45)); p += dot(p, p+34.345); return fract(p.x*p.y); }
float rum(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*f*(f*(f*6.0-15.0)+10.0); return mix(mix(h21(i),h21(i+vec2(1,0)),f.x), mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x), f.y); }
float fbm(vec2 p){ float s=0.0,a=0.5; mat2 m=mat2(1.6,1.2,-1.2,1.6); for(int i=0;i<7;i++){ s+=a*rum(p); p=m*p+3.1; a*=0.5; } return s; }
float densita(vec2 p){ float forma = fbm(p*0.55 + 11.0); float base = fbm(p*1.7 + 40.0*vec2(0.3,0.7)); return smoothstep(uNuvole, uNuvole+0.17, forma*0.62 + base*0.38); }
void main(){
  float az = (vUv.x - 0.5) * 6.2831853, el = vUv.y*vUv.y*1.5707963;
  vec3 d = vec3(cos(el)*cos(az), sin(el), cos(el)*sin(az));
  vec3 tr; vec3 c = aria(d, tr);
  vec3 trS; vec3 dS = normalize(vec3(uSole.x, max(uSole.y, 0.03), uSole.z)); aria(dS, trS);
  vec3 zenit; vec3 fondo = aria(normalize(vec3(0.2,1.0,0.1)), zenit);
  /* cumuli su uno strato a 1200 m, terra curva: verso l'orizzonte si schiacciano e sfumano nell'aria */
  float dist = sfera(vec3(0.0, RT+5.0, 0.0), d, RT+1200.0).y;
  vec2 p = d.xz * dist / 1050.0;
  float n = densita(p);
  if(n > 0.0){
    vec2 vs = normalize(uSole.xz) * 0.10; float ombra = 0.0;
    for(int i=1;i<=5;i++) ombra += densita(p + vs*float(i));
    float luce = exp(-ombra*0.42) , mu = dot(d, uSole);
    float bordo = pow(max(mu,0.0), 24.0) * (1.0-n) * 2.0;
    vec3 col = 22.0*0.052*trS*(luce*0.95 + 0.18 + bordo) + fondo*0.9 + c*0.25;
    float vis = exp(-dist/26000.0);
    c = mix(c, mix(c, col, vis), n*0.93);
  }
  gl_FragColor = vec4(min(c, vec3(60.0)), 1.0);
}`;

/* da usare in ogni disegno che legge il cielo */
export const LEGGI_CIELO = `
uniform sampler2D uCielo;
vec3 cielo(vec3 d, float lod){
  float el = asin(clamp(d.y, 0.0, 1.0));
  return textureLod(uCielo, vec2(atan(d.z, d.x)*0.15915494 + 0.5, sqrt(el*0.63661977)), lod).rgb;
}`;

/* colore della luce del sole dopo l'aria attraversata: stessi numeri del calcolo qui sopra */
export function luceSole(v) {
  const RT = 6371e3, RA = 6451e3, br = [5.5e-6, 13e-6, 22.4e-6], bm = 6e-6;
  const oy = RT + 5, b = oy * v.y, fine = -b + Math.sqrt(b * b - (oy * oy - RA * RA));
  let R = 0, M = 0; const n = 64, ds = fine / n;
  for (let i = 0; i < n; i++) {
    const s = (i + 0.5) * ds, h = Math.hypot(v.x * s, oy + v.y * s, v.z * s) - RT;
    R += Math.exp(-h / 8000) * ds; M += Math.exp(-h / 1200) * ds;
  }
  return new THREE.Color(...br.map(x => Math.exp(-(x * R + bm * 1.1 * M))));
}

export class Cielo {
  constructor(renderer, q) {
    this.r = renderer;
    this.rt = new THREE.WebGLRenderTarget(q.cielo, q.cielo / 4, {
      type: THREE.HalfFloatType, format: THREE.RGBAFormat, depthBuffer: false, generateMipmaps: true,
      minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter, wrapS: THREE.RepeatWrapping, wrapT: THREE.ClampToEdgeWrapping,
    });
    this.sole = new THREE.Vector3(0, 1, 0);
    this.colore = new THREE.Color(1, 1, 1); this.zenit = new THREE.Color(0, 0, 0);
    this.calcolo = new THREE.ShaderMaterial({ vertexShader: VERT_PIENO, fragmentShader: FRAG_CALCOLO, depthTest: false, depthWrite: false, toneMapped: false,
      uniforms: { uSole: { value: this.sole }, uNuvole: { value: 0.5 } } });
    this.quadro = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.calcolo);
    this.quadro.frustumCulled = false;
    this.scenaCalcolo = new THREE.Scene(); this.scenaCalcolo.add(this.quadro);
    this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    this.u = { uCielo: { value: this.rt.texture }, uSole: { value: this.sole }, uColSole: { value: this.colore }, uDisco: { value: 1 } };
    const mat = new THREE.ShaderMaterial({ side: THREE.DoubleSide, depthWrite: false, depthFunc: THREE.LessEqualDepth, uniforms: this.u,
      vertexShader: 'varying vec3 vD; void main(){ vD = position; vec4 p = projectionMatrix * vec4(mat3(viewMatrix) * position, 1.0); gl_Position = p.xyww; }',
      fragmentShader: `precision highp float; varying vec3 vD; uniform vec3 uSole, uColSole; uniform float uDisco; ${LEGGI_CIELO}
        void main(){ vec3 d = normalize(vD); vec3 c = d.y > -0.004 ? cielo(vec3(d.x, max(d.y, 0.006), d.z), 0.0) : mix(cielo(vec3(d.x,0.0,d.z),2.0), vec3(0.012,0.05,0.075)*uColSole*2.0, smoothstep(0.0,0.12,-d.y));
          float mu = dot(d, uSole); float disco = smoothstep(0.99995, 0.99998, mu);
          c += uDisco * uColSole * (disco * 60.0 + 1.4 * exp((mu-1.0)*2600.0) + 0.16 * exp((mu-1.0)*160.0));
          gl_FragColor = vec4(c, 1.0);
          #include <tonemapping_fragment>
          #include <colorspace_fragment>
        }` });
    this.cupola = new THREE.Mesh(new THREE.SphereGeometry(10, 48, 32), mat);
    this.cupola.frustumCulled = false; this.cupola.renderOrder = 10;
  }
  metti(nome) {
    const s = SOLI[nome], a = s.alt * Math.PI / 180, z = s.az * Math.PI / 180;
    this.sole.set(Math.cos(a) * Math.cos(z), Math.sin(a), Math.cos(a) * Math.sin(z)).normalize();
    this.colore.copy(luceSole(this.sole));
    const prima = this.r.getRenderTarget();
    this.r.setRenderTarget(this.rt); this.r.render(this.scenaCalcolo, this.cam); this.r.setRenderTarget(prima);
    /* luce diffusa per la barca: media del cielo pesata verso l'alto; da sotto il blu dell'acqua e un po' d'orizzonte */
    const W = this.rt.width, H = this.rt.height, px = new Uint16Array(4), h = THREE.DataUtils.fromHalfFloat, alto = new THREE.Color(0, 0, 0), riva = new THREE.Color(0, 0, 0);
    let peso = 0; this.zenit.setRGB(0, 0, 0);
    for (let i = 0; i < 12; i++) for (const el of [0.06, 0.35, 0.7, 1.1]) {
      this.r.readRenderTargetPixels(this.rt, Math.floor((i + 0.5) / 12 * W), Math.floor(Math.sqrt(el / 1.5708) * (H - 1)), 1, 1, px);
      const c = [0, 1, 2].map(k => Math.min(h(px[k]), 3)), p = Math.cos(el) * (0.4 + Math.sin(el)); peso += p;
      alto.r += c[0] * p; alto.g += c[1] * p; alto.b += c[2] * p;
      if (el > 1) { this.zenit.r += c[0] / 12; this.zenit.g += c[1] / 12; this.zenit.b += c[2] / 12; }
      if (el < 0.1) { riva.r += c[0] / 12; riva.g += c[1] / 12; riva.b += c[2] / 12; }
    }
    alto.multiplyScalar(0.8 / peso); const basso = riva.multiplyScalar(0.22).add(new THREE.Color(0.01, 0.04, 0.06));
    return { alto, basso, espo: s.espo };
  }
}
