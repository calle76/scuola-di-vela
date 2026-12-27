// Lisciare i bordi ritoccando l'immagine finita (FXAA, versione corta): copia lo schermo e sfuma solo dove c'e' un salto netto di luce.
import * as THREE from 'three';
export class Bordi {
  constructor() {
    this.u = { uImg: { value: null }, uPasso: { value: new THREE.Vector2() } };
    const m = new THREE.ShaderMaterial({ uniforms: this.u, depthTest: false, depthWrite: false, toneMapped: false,
      vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }',
      fragmentShader: `precision highp float; varying vec2 vUv; uniform sampler2D uImg; uniform vec2 uPasso;
        float L(vec3 c){ return dot(c, vec3(0.299, 0.587, 0.114)); }
        void main(){
          vec3 c = texture2D(uImg, vUv).rgb; float m = L(c);
          float a = L(texture2D(uImg, vUv + vec2(-0.5,-0.5)*uPasso).rgb), b = L(texture2D(uImg, vUv + vec2(0.5,-0.5)*uPasso).rgb);
          float d = L(texture2D(uImg, vUv + vec2(-0.5,0.5)*uPasso).rgb), e = L(texture2D(uImg, vUv + vec2(0.5,0.5)*uPasso).rgb);
          float lo = min(m, min(min(a,b), min(d,e))), hi = max(m, max(max(a,b), max(d,e)));
          if(hi - lo > max(0.045, hi*0.11)){
            vec2 v = vec2(-((a+b)-(d+e)), (a+d)-(b+e));
            float r = 1.0 / (min(abs(v.x), abs(v.y)) + max((a+b+d+e)*0.03125, 0.0078));
            v = clamp(v*r, -8.0, 8.0) * uPasso;
            vec3 A = 0.5*(texture2D(uImg, vUv - v/6.0).rgb + texture2D(uImg, vUv + v/6.0).rgb);
            vec3 B = A*0.5 + 0.25*(texture2D(uImg, vUv - v*0.5).rgb + texture2D(uImg, vUv + v*0.5).rgb);
            float lb = L(B); c = (lb < lo || lb > hi) ? A : B;
          }
          gl_FragColor = vec4(c, 1.0);
        }` });
    this.q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m); this.q.frustumCulled = false;
    this.s = new THREE.Scene(); this.s.add(this.q); this.c = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  }
  passa(r) {
    const w = r.domElement.width, h = r.domElement.height;
    if (!this.t || this.t.image.width !== w || this.t.image.height !== h) {
      if (this.t) this.t.dispose();
      this.t = new THREE.FramebufferTexture(w, h); this.t.minFilter = this.t.magFilter = THREE.LinearFilter; this.u.uImg.value = this.t; this.u.uPasso.value.set(1 / w, 1 / h);
    }
    r.copyFramebufferToTexture(this.t);
    const a = r.autoClear; r.autoClear = false; r.render(this.s, this.c); r.autoClear = a;
  }
}
