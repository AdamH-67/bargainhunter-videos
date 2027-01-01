// Every 3D object on the site is modelled here in code: no downloaded assets, no licences.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

export const C = {
  pool: '#19b8ea', ink: '#0c1a3a', yellow: '#ffd21f', coral: '#ff5a3c',
  green: '#1fb566', chalk: '#f6f8f1', white: '#ffffff', deep: '#0a7fc4',
};

const mat = (color, o = {}) => new THREE.MeshPhysicalMaterial({
  color, roughness: 0.38, clearcoat: 0.6, clearcoatRoughness: 0.25, ...o,
});
const matte = (color, o = {}) => mat(color, { roughness: 0.75, clearcoat: 0, ...o });

function mesh(geo, m, x = 0, y = 0, z = 0) {
  const o = new THREE.Mesh(geo, m);
  o.position.set(x, y, z);
  o.castShadow = o.receiveShadow = true;
  return o;
}
const box = (w, h, d, m, x, y, z, r = 0.03) =>
  mesh(new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2, h / 2, d / 2)), m, x, y, z);
const cyl = (r1, r2, h, m, x, y, z, s = 40) => mesh(new THREE.CylinderGeometry(r1, r2, h, s), m, x, y, z);
const ball = (r, m, x, y, z, s = 32) => mesh(new THREE.SphereGeometry(r, s, s / 2), m, x, y, z);

function canvasTex(w, h, draw) {
  const c = document.createElement('canvas');
  c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8;
  return t;
}

export function setupScene(renderer, scene) {
  renderer.toneMapping = THREE.NeutralToneMapping;
  renderer.toneMappingExposure = 1.22;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const pm = new THREE.PMREMGenerator(renderer);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.03).texture;
  scene.environmentIntensity = 0.95;
  pm.dispose();
  const sun = new THREE.DirectionalLight('#fff6e0', 2.1);
  sun.position.set(-4, 8, 7);
  sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, { left: -6, right: 6, top: 6, bottom: -6, near: 1, far: 26 });
  sun.shadow.bias = -0.0004;
  sun.shadow.normalBias = 0.02;
  sun.shadow.radius = 5;
  scene.add(sun);
}

/* ---------- kit ---------- */

export function ring() {
  const tex = canvasTex(4096, 1720, (g, w, h) => {
    const n = 8;
    for (let i = 0; i < n; i++) {
      g.fillStyle = i % 2 ? C.white : C.yellow;
      g.fillRect((i * w) / n, 0, w / n + 1, h);
    }
    g.fillStyle = C.ink;
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.font = '900 300px "Archivo Variable", Arial, sans-serif';
    const words = ['SWIM', 'PLAY', 'LIFT', 'BOWL', 'STRETCH', 'SMASH', 'SPLASH', 'SPIN'];
    words.forEach((t, i) => {
      g.save();
      g.translate(((i + 0.5) * w) / n, h * 0.75);
      g.rotate(Math.PI);
      const fit = Math.min(1, (w / n - 60) / g.measureText(t).width);
      g.scale(fit, 1);
      g.fillText(t, 0, 0);
      g.restore();
    });
  });
  const g = new THREE.Group();
  g.add(mesh(new THREE.TorusGeometry(1, 0.4, 64, 160), mat('#fff', { map: tex, roughness: 0.28, clearcoat: 1, clearcoatRoughness: 0.12 })));
  const valve = cyl(0.045, 0.06, 0.1, mat(C.white), 0, 0.62, -0.18);
  valve.rotation.x = 1.9;
  g.add(valve);
  return g;
}

export function football() {
  const phi = (1 + Math.sqrt(5)) / 2;
  const v = [];
  for (const a of [-1, 1]) for (const b of [-phi, phi]) v.push([0, a, b], [a, b, 0], [b, 0, a]);
  const pent = v.map((p) => new THREE.Vector3(...p).normalize());
  const hex = [];
  for (let i = 0; i < 12; i++) for (let j = i + 1; j < 12; j++) for (let k = j + 1; k < 12; k++)
    if (pent[i].dot(pent[j]) > 0.44 && pent[j].dot(pent[k]) > 0.44 && pent[i].dot(pent[k]) > 0.44)
      hex.push(pent[i].clone().add(pent[j]).add(pent[k]).normalize());
  const faces = [...pent.map((n) => [n, 2.32744, 1]), ...hex.map((n) => [n, 2.26728, 0])];
  const W = 1024, H = 512;
  const bump = document.createElement('canvas');
  bump.width = W; bump.height = H;
  const bg = bump.getContext('2d'), bi = bg.createImageData(W, H);
  const tex = canvasTex(W, H, (g) => {
    const im = g.createImageData(W, H);
    const ink = [12, 26, 58], white = [250, 251, 246];
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      const th = ((y + 0.5) / H) * Math.PI, ph = ((x + 0.5) / W) * 2 * Math.PI;
      const px = -Math.cos(ph) * Math.sin(th), py = Math.cos(th), pz = Math.sin(ph) * Math.sin(th);
      let a = -9, b = -9, kind = 0;
      for (const [n, d, k] of faces) {
        const s = (px * n.x + py * n.y + pz * n.z) / d;
        if (s > a) { b = a; a = s; kind = k; } else if (s > b) b = s;
      }
      const e = (a - b) * 100, i = (y * W + x) * 4, seam = Math.min(1, e / 0.7);
      for (let c = 0; c < 3; c++) {
        const base = kind ? ink[c] : white[c];
        im.data[i + c] = base * (0.62 + 0.38 * seam);
        bi.data[i + c] = 255 * Math.min(1, e / 1.6);
      }
      im.data[i + 3] = bi.data[i + 3] = 255;
    }
    g.putImageData(im, 0, 0);
  });
  bg.putImageData(bi, 0, 0);
  const g = new THREE.Group();
  g.add(mesh(new THREE.SphereGeometry(1, 96, 64), mat('#fff', { map: tex, bumpMap: new THREE.CanvasTexture(bump), bumpScale: 3 })));
  return g;
}

export function shuttle() {
  const g = new THREE.Group();
  const cork = mesh(new THREE.SphereGeometry(0.42, 40, 20, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), mat('#f4ead2', { roughness: 0.6 }), 0, -0.72, 0);
  g.add(cork, cyl(0.42, 0.42, 0.18, mat(C.coral), 0, -0.63, 0));
  const shape = new THREE.Shape();
  shape.moveTo(-0.05, 0); shape.lineTo(-0.07, 0.55);
  shape.quadraticCurveTo(-0.27, 0.9, -0.24, 1.5); shape.quadraticCurveTo(0, 1.72, 0.2, 1.46);
  shape.quadraticCurveTo(0.24, 0.9, 0.07, 0.55); shape.lineTo(0.05, 0);
  const fg = new THREE.ExtrudeGeometry(shape, { depth: 0.015, bevelEnabled: false, curveSegments: 10 });
  const fm = mat('#fbfcf7', { side: THREE.DoubleSide, roughness: 0.6, clearcoat: 0.1 });
  const N = 16;
  for (let i = 0; i < N; i++) {
    const p = new THREE.Group();
    p.rotation.y = (i / N) * Math.PI * 2;
    const f = mesh(fg, fm, 0, -0.56, 0.34);
    f.rotation.set(0.36, 0.22, 0);
    const quill = cyl(0.016, 0.022, 1.5, mat('#e6e2d2'), 0, 0.16, 0.6, 8);
    quill.rotation.x = 0.36;
    p.add(f, quill);
    g.add(p);
  }
  for (const [y, r] of [[-0.22, 0.47], [0.02, 0.56]]) {
    const t = mesh(new THREE.TorusGeometry(r, 0.02, 10, 60), mat(C.coral), 0, y, 0);
    t.rotation.x = Math.PI / 2;
    g.add(t);
  }
  return g;
}

export function bowl() {
  const g = new THREE.Group();
  const m = mat(C.coral, { roughness: 0.2, clearcoat: 1, clearcoatRoughness: 0.08 });
  const s = ball(1, m, 0, 0, 0, 80);
  s.scale.z = 0.86;
  g.add(s);
  for (const side of [1, -1]) {
    for (const [r, z, c] of [[0.5, 0.746, C.white], [0.3, 0.822, C.white]]) {
      g.add(mesh(new THREE.TorusGeometry(r, 0.022, 12, 80), mat(c), 0, 0, side * z));
    }
    for (let i = 0; i < 14; i++) {
      const a = (i / 14) * Math.PI * 2;
      const d = ball(0.045, mat('#b93a22'), Math.cos(a) * 0.66, Math.sin(a) * 0.66, side * 0.636, 12);
      g.add(d);
    }
    const disc = cyl(0.16, 0.16, 0.03, mat(C.yellow), 0, 0, side * 0.852);
    disc.rotation.x = Math.PI / 2;
    g.add(disc);
  }
  const jack = ball(0.34, mat('#fffef2', { roughness: 0.2, clearcoat: 1 }), 0.98, -0.66, 0.62);
  g.add(jack);
  return g;
}

export function dumbbell() {
  const g = new THREE.Group();
  const steel = new THREE.MeshStandardMaterial({ color: '#dfe6ee', metalness: 1, roughness: 0.22 });
  const h = cyl(0.13, 0.13, 1.5, steel, 0, 0, 0);
  h.rotation.z = Math.PI / 2;
  g.add(h);
  const plate = (r, w, c, x) => {
    const s = new THREE.Shape();
    for (let i = 0; i < 6; i++) { const a = (i / 6) * Math.PI * 2; s[i ? 'lineTo' : 'moveTo'](Math.cos(a) * r, Math.sin(a) * r); }
    const e = new THREE.ExtrudeGeometry(s, { depth: w, bevelEnabled: true, bevelSize: 0.06, bevelThickness: 0.06, bevelSegments: 5 });
    e.center();
    const o = mesh(e, mat(c), x, 0, 0);
    o.rotation.y = Math.PI / 2;
    g.add(o);
  };
  for (const s of [-1, 1]) { plate(0.62, 0.36, C.ink, s * 0.92); plate(0.4, 0.06, C.yellow, s * 1.21); }
  return g;
}

export function kettlebell() {
  const g = new THREE.Group();
  const m = mat(C.yellow, { roughness: 0.3 });
  const b = ball(0.82, m, 0, -0.3, 0, 64);
  b.scale.set(1, 0.95, 0.95);
  g.add(b, cyl(0.52, 0.5, 0.12, m, 0, -1.05, 0));
  const pts = [[-0.44, 0.25], [-0.6, 0.72], [-0.48, 1.12], [-0.18, 1.24], [0.18, 1.24], [0.48, 1.12], [0.6, 0.72], [0.44, 0.25]];
  g.add(mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(([x, y]) => new THREE.Vector3(x, y, 0))), 80, 0.14, 24), m));
  const d = cyl(0.42, 0.42, 0.03, mat(C.white), 0, -0.3, 0.79);
  d.rotation.x = Math.PI / 2;
  g.add(d);
  return g;
}

export function racket() {
  const g = new THREE.Group();
  const frame = mat(C.ink, { roughness: 0.25 });
  const A = 0.66, B = 0.86, cy = 0.7;
  const P = [];
  for (let i = 0; i < 48; i++) { const a = (i / 48) * Math.PI * 2; P.push(new THREE.Vector3(Math.cos(a) * A, cy + Math.sin(a) * B, 0)); }
  g.add(mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P, true), 160, 0.065, 16, true), frame));
  const str = mat('#f4f6ef');
  for (let i = -5; i <= 5; i++) {
    const x = (i / 6) * A, h = B * Math.sqrt(1 - (x / A) ** 2);
    g.add(cyl(0.009, 0.009, h * 2, str, x, cy, 0, 6));
  }
  for (let i = -7; i <= 7; i++) {
    const y = (i / 8) * B, w = A * Math.sqrt(1 - (y / B) ** 2);
    const c = cyl(0.009, 0.009, w * 2, str, 0, cy + y, 0, 6);
    c.rotation.z = Math.PI / 2;
    g.add(c);
  }
  for (const s of [-1, 1]) {
    const c = new THREE.CatmullRomCurve3([new THREE.Vector3(s * 0.42, 0.06, 0), new THREE.Vector3(s * 0.2, -0.28, 0), new THREE.Vector3(s * 0.04, -0.6, 0)]);
    g.add(mesh(new THREE.TubeGeometry(c, 30, 0.05, 12), frame));
  }
  g.add(cyl(0.06, 0.07, 0.35, frame, 0, -0.7, 0), cyl(0.1, 0.11, 0.85, mat(C.coral, { roughness: 0.7 }), 0, -1.25, 0));
  for (let i = 0; i < 6; i++) {
    const t = mesh(new THREE.TorusGeometry(0.105, 0.012, 8, 30), mat('#c43d25'), 0, -0.92 - i * 0.13, 0);
    t.rotation.x = Math.PI / 2 + 0.3;
    g.add(t);
  }
  const b = ball(0.24, mat('#1a2a50', { roughness: 0.6 }), 0.82, -0.5, 0.35);
  g.add(b, ball(0.04, mat(C.yellow), 0.86, -0.38, 0.56));
  return g;
}

export function matRoll() {
  const g = new THREE.Group();
  const s = new THREE.Shape(), out = [], inn = [];
  const T = 0.085;
  for (let i = 0; i <= 260; i++) {
    const a = (i / 260) * Math.PI * 2 * 4.2, r = 0.14 + (a / (Math.PI * 2)) * 0.118;
    out.push([Math.cos(a) * (r + T / 2), Math.sin(a) * (r + T / 2)]);
    inn.push([Math.cos(a) * (r - T / 2), Math.sin(a) * (r - T / 2)]);
  }
  [...out, ...inn.reverse()].forEach(([x, y], i) => s[i ? 'lineTo' : 'moveTo'](x, y));
  const e = new THREE.ExtrudeGeometry(s, { depth: 2, bevelEnabled: false });
  e.center();
  g.add(mesh(e, mat(C.coral, { roughness: 0.7, clearcoat: 0 })));
  for (const z of [-0.55, 0.55]) g.add(mesh(new THREE.TorusGeometry(0.66, 0.035, 12, 70), mat(C.yellow), 0, 0, z));
  return g;
}

export function mug() {
  const g = new THREE.Group();
  const p = [[0, -0.7], [0.56, -0.7], [0.62, -0.62], [0.66, 0.6], [0.63, 0.66], [0.58, 0.6], [0.54, -0.5], [0, -0.52]];
  g.add(mesh(new THREE.LatheGeometry(p.map(([x, y]) => new THREE.Vector2(x, y)), 72), mat(C.coral, { side: THREE.DoubleSide, clearcoat: 1 })));
  g.add(cyl(0.58, 0.58, 0.02, mat('#a8683a', { roughness: 0.15 }), 0, 0.42, 0));
  const h = mesh(new THREE.TorusGeometry(0.34, 0.085, 20, 50, Math.PI * 1.1), mat(C.coral, { clearcoat: 1 }), 0.62, -0.02, 0);
  h.rotation.z = -Math.PI / 2 - 0.15;
  h.scale.x = 1.1;
  g.add(h, cyl(1.05, 0.72, 0.1, mat(C.white, { clearcoat: 1 }), 0, -0.78, 0, 72));
  const bis = cyl(0.3, 0.3, 0.09, mat('#e2a552', { roughness: 0.9, clearcoat: 0 }), -0.62, -0.58, 0.55);
  bis.rotation.set(0.5, 0, 0.5);
  g.add(bis);
  return g;
}

export function castle() {
  const g = new THREE.Group();
  const cols = [C.coral, C.yellow];
  for (let i = 0; i < 7; i++) {
    const t = mesh(new THREE.CapsuleGeometry(0.17, 1.5, 12, 24), mat(cols[i % 2]), -0.9 + i * 0.3, -0.75, 0);
    t.rotation.x = Math.PI / 2;
    g.add(t);
  }
  for (const [x, z] of [[-1, -0.8], [1, -0.8], [-1, 0.8], [1, 0.8]]) {
    for (let k = 0; k < (z < 0 ? 5 : 3); k++) {
      const t = mesh(new THREE.TorusGeometry(0.14, 0.15, 20, 36), mat(k % 2 ? C.white : C.pool), x, -0.62 + k * 0.25, z);
      t.rotation.x = Math.PI / 2;
      g.add(t);
    }
    const top = z < 0 ? 0.64 : 0.14;
    g.add(mesh(new THREE.ConeGeometry(0.34, 0.55, 40), mat(C.coral), x, top + 0.2, z), ball(0.08, mat(C.yellow), x, top + 0.5, z));
  }
  for (let k = 0; k < 4; k++) {
    const b = mesh(new THREE.CapsuleGeometry(0.15, 1.6, 12, 24), mat(k % 2 ? C.yellow : C.green), 0, -0.45 + k * 0.25, -0.82);
    b.rotation.z = Math.PI / 2;
    g.add(b);
    if (k < 2) for (const x of [-1, 1]) {
      const s = mesh(new THREE.CapsuleGeometry(0.13, 1.1, 12, 24), mat(k % 2 ? C.yellow : C.green), x, -0.45 + k * 0.24, 0);
      s.rotation.x = Math.PI / 2;
      g.add(s);
    }
  }
  return g;
}

export function trophy() {
  const g = new THREE.Group();
  const gold = new THREE.MeshPhysicalMaterial({ color: '#ffc61a', metalness: 0.75, roughness: 0.2, clearcoat: 1, side: THREE.DoubleSide });
  const p = [[0, -0.42], [0.1, -0.4], [0.13, -0.2], [0.3, -0.08], [0.56, 0.25], [0.66, 0.7], [0.68, 1.05], [0.72, 1.08], [0.66, 1.1], [0.6, 0.7], [0.5, 0.3], [0, 0]];
  g.add(mesh(new THREE.LatheGeometry(p.map(([x, y]) => new THREE.Vector2(x, y)), 72), gold));
  g.add(cyl(0.1, 0.3, 0.3, gold, 0, -0.55, 0), cyl(0.48, 0.55, 0.42, mat(C.ink), 0, -0.9, 0), box(0.5, 0.2, 0.04, gold, 0, -0.9, 0.53));
  for (const s of [-1, 1]) {
    const c = new THREE.CatmullRomCurve3([[0.64, 0.9], [0.98, 0.86], [1.02, 0.5], [0.76, 0.24], [0.52, 0.22]].map(([x, y]) => new THREE.Vector3(x * s, y, 0)));
    g.add(mesh(new THREE.TubeGeometry(c, 50, 0.06, 14), gold));
  }
  return g;
}

/* ---------- the building, as a stack of rooms ---------- */

const W = 4.2, D = 2.8;
function peg(c, x, z, y = 0.1, s = 1) {
  const g = new THREE.Group();
  const m = mat(c);
  g.add(mesh(new THREE.CapsuleGeometry(0.062, 0.13, 8, 16), m, 0, 0.13, 0), ball(0.066, m, 0, 0.325, 0, 20));
  g.position.set(x, y, z);
  g.scale.setScalar(s);
  return g;
}
function shell(wall, floorMat, h = 0.5) {
  const g = new THREE.Group();
  g.add(box(W, 0.18, D, mat(wall), 0, 0, 0, 0.06));
  const f = mesh(new THREE.PlaneGeometry(W - 0.2, D - 0.2), floorMat, 0, 0.096, 0);
  f.rotation.x = -Math.PI / 2;
  f.castShadow = false;
  g.add(f);
  g.add(box(W, h, 0.1, mat(wall), 0, h / 2, -D / 2 + 0.05, 0.04), box(0.1, h, D, mat(wall), -W / 2 + 0.05, h / 2, 0, 0.04));
  return g;
}
const floorTex = (draw) => canvasTex(1600, 1040, draw);

function poolRoom() {
  const tile = floorTex((g, w, h) => {
    g.fillStyle = '#eef7f8'; g.fillRect(0, 0, w, h);
    g.strokeStyle = '#cfe3e8'; g.lineWidth = 2;
    for (let x = 0; x < w; x += 32) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); }
    for (let y = 0; y < h; y += 32) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
  });
  const g = shell(C.white, matte('#fff', { map: tile }));
  const water = (w, d, x, z, lanes) => {
    const tex = canvasTex(1024, 640, (c, a, b) => {
      c.fillStyle = '#1fc0ee'; c.fillRect(0, 0, a, b);
      c.fillStyle = '#0b4f9e';
      for (let i = 0; i < lanes; i++) c.fillRect(a * 0.06, (b * (i + 0.5)) / lanes - 7, a * 0.88, 14);
      c.strokeStyle = 'rgba(255,255,255,.38)'; c.lineWidth = 5;
      for (let i = 0; i < 70; i++) {
        const px = (i * 197) % a, py = (i * 131) % b;
        c.beginPath(); c.moveTo(px, py); c.quadraticCurveTo(px + 30, py - 14, px + 62, py); c.stroke();
      }
    });
    g.add(box(w + 0.12, 0.05, d + 0.12, mat(C.deep), x, 0.1, z, 0.02));
    const s = box(w, 0.05, d, mat('#fff', { map: tex, roughness: 0.08, clearcoat: 1, clearcoatRoughness: 0.05 }), x, 0.115, z, 0.01);
    // RoundedBox UVs differ per side, so lay a plane on top for a clean surface
    s.material = mat('#1fc0ee');
    const top = mesh(new THREE.PlaneGeometry(w, d), mat('#fff', { map: tex, roughness: 0.08, clearcoat: 1 }), x, 0.143, z);
    top.rotation.x = -Math.PI / 2;
    g.add(s, top);
  };
  water(2.5, 1.9, -0.55, 0.15, 4);
  water(0.85, 1.2, 1.45, 0.3, 0);
  const red = mat(C.coral), wh = mat(C.white), bead = new THREE.SphereGeometry(0.03, 12, 8);
  for (let l = 1; l < 4; l++) for (let i = 0; i < 40; i++)
    g.add(mesh(bead, Math.floor(i / 4) % 2 ? red : wh, -1.77 + i * 0.0626, 0.155, 0.15 - 0.95 + l * 0.475));
  [[C.yellow, -1.2, -0.55], [C.coral, 0.1, -0.1], [C.ink, -0.7, 0.4], [C.white, 0.25, 0.86]].forEach(([c, x, z]) => {
    g.add(ball(0.075, mat(c), x, 0.18, z, 20));
    const arm = mesh(new THREE.CapsuleGeometry(0.024, 0.2, 6, 10), mat('#d99a6c'), x + 0.13, 0.17, z - 0.06);
    arm.rotation.z = Math.PI / 2 - 0.3;
    g.add(arm);
  });
  const fl = mesh(new THREE.TorusGeometry(0.13, 0.05, 16, 36), mat(C.yellow), 1.42, 0.17, 0.5);
  fl.rotation.x = Math.PI / 2;
  g.add(fl, ball(0.06, mat(C.coral), 1.42, 0.2, 0.5, 18), peg(C.coral, 0.93, -0.7), peg(C.yellow, 1.75, -0.65));
  return g;
}

function hallRoom() {
  const tex = floorTex((g, w, h) => {
    g.fillStyle = '#e9a75a'; g.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 26) { g.fillStyle = (y / 26) % 2 ? 'rgba(255,255,255,.07)' : 'rgba(90,40,0,.06)'; g.fillRect(0, y, w, 26); }
    const line = (c, l, f) => { g.strokeStyle = c; g.lineWidth = l; g.beginPath(); f(); g.stroke(); };
    line(C.yellow, 12, () => { g.rect(50, 50, w - 100, h - 100); g.moveTo(w / 2, 50); g.lineTo(w / 2, h - 50); g.moveTo(w / 2 + 130, h / 2); g.arc(w / 2, h / 2, 130, 0, 7); });
    line('#d42e1b', 9, () => { g.moveTo(50, h / 2 - 230); g.arc(50, h / 2, 230, -Math.PI / 2, Math.PI / 2); g.moveTo(w - 50, h / 2 - 230); g.arc(w - 50, h / 2, 230, -Math.PI / 2, Math.PI / 2, true); });
    for (let i = 0; i < 5; i++) {
      const x = 100 + i * 285, cw = 245, y = 150, ch = h - 300;
      line('#fff', 7, () => {
        g.rect(x, y, cw, ch); g.moveTo(x + 20, y); g.lineTo(x + 20, y + ch); g.moveTo(x + cw - 20, y); g.lineTo(x + cw - 20, y + ch);
        g.moveTo(x, h / 2 - 110); g.lineTo(x + cw, h / 2 - 110); g.moveTo(x, h / 2 + 110); g.lineTo(x + cw, h / 2 + 110);
        g.moveTo(x + cw / 2, y); g.lineTo(x + cw / 2, h / 2 - 110); g.moveTo(x + cw / 2, h / 2 + 110); g.lineTo(x + cw / 2, y + ch);
      });
    }
  });
  const g = shell(C.coral, matte('#fff', { map: tex, roughness: 0.35 }));
  for (let i = 0; i < 5; i++) {
    const x = -2 + ((100 + i * 285 + 122) / 1600) * 4;
    const net = box(0.62, 0.13, 0.015, mat(C.white, { transparent: true, opacity: 0.75 }), x, 0.29, 0, 0.005);
    g.add(net, cyl(0.014, 0.014, 0.28, mat(C.ink), x - 0.32, 0.23, 0, 10), cyl(0.014, 0.014, 0.28, mat(C.ink), x + 0.32, 0.23, 0, 10));
    if (i !== 2) g.add(peg([C.pool, C.ink, 0, C.green, C.yellow][i], x - 0.1, -0.55), peg([C.yellow, C.white, 0, C.ink, C.pool][i], x + 0.1, 0.58));
  }
  g.add(peg(C.green, 0.02, 0.75), ball(0.055, mat(C.white), 0.2, 0.15, 0.95, 20));
  return g;
}

function bowlsRoom() {
  const tex = floorTex((g, w, h) => {
    g.fillStyle = '#14904c'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 4; i++) { g.fillStyle = i % 2 ? '#139049' : '#1ca159'; g.fillRect(70, 60 + (i * (h - 120)) / 4, w - 140, (h - 120) / 4); }
    g.strokeStyle = '#fff'; g.lineWidth = 6;
    for (let i = 0; i <= 4; i++) { const y = 60 + (i * (h - 120)) / 4; g.beginPath(); g.moveTo(70, y); g.lineTo(w - 70, y); g.stroke(); }
  });
  const g = shell(C.yellow, matte('#fff', { map: tex, roughness: 0.95 }));
  const cols = [C.coral, C.ink, C.pool, C.yellow];
  for (let l = 0; l < 4; l++) {
    const z = -0.86 + l * 0.573, hx = 0.9 + ((l * 37) % 5) * 0.08;
    g.add(ball(0.045, mat('#fff'), hx, 0.14, z, 18));
    [[-0.22, 0.1], [0.17, -0.13], [-0.1, -0.16], [-0.62, 0.06]].forEach(([dx, dz], k) => {
      const b = ball(0.078, mat(cols[(l + (k % 2)) % 4], { clearcoat: 1, roughness: 0.15 }), hx + dx, 0.165, z + dz, 24);
      b.scale.x = 0.86;
      g.add(b);
    });
    g.add(peg(cols[(l + 2) % 4], -1.65, z));
    const m = box(0.22, 0.02, 0.3, mat(C.ink), -1.4, 0.105, z, 0.005);
    g.add(m);
  }
  return g;
}

function gymRoom() {
  const g = shell(C.pool, matte('#1b2b52', { roughness: 0.9 }));
  const dark = mat('#101d40'), steel = new THREE.MeshStandardMaterial({ color: '#dbe3ec', metalness: 0.9, roughness: 0.3 });
  for (let i = 0; i < 5; i++) {
    const x = -1.55 + i * 0.62, t = new THREE.Group();
    const acc = [C.coral, C.yellow, C.green, C.coral, C.yellow][i];
    t.add(box(0.34, 0.08, 0.72, mat(acc), 0, 0.05, 0, 0.03), box(0.26, 0.02, 0.66, dark, 0, 0.095, 0.02, 0.01));
    for (const s of [-1, 1]) { const u = cyl(0.016, 0.016, 0.42, steel, s * 0.15, 0.27, -0.3, 10); t.add(u); }
    const sc = box(0.34, 0.17, 0.03, dark, 0, 0.5, -0.3, 0.02);
    sc.rotation.x = -0.3;
    t.add(sc, box(0.27, 0.11, 0.012, mat('#7fe3ff', { emissive: '#2fb9e8', emissiveIntensity: 0.4 }), 0, 0.505, -0.276, 0.01));
    t.position.set(x, 0.09, -0.72);
    g.add(t);
    if (i % 2 === 0) g.add(peg([C.white, 0, C.pool, 0, C.coral][i], x, -0.72, 0.19));
  }
  g.add(box(1.5, 0.07, 0.24, steel, 1.02, 0.24, 1.05, 0.02), box(1.5, 0.07, 0.24, steel, 1.02, 0.44, 0.95, 0.02));
  for (const x of [0.3, 1.74]) g.add(box(0.05, 0.42, 0.3, dark, x, 0.28, 1.0, 0.02));
  const cs = [C.coral, C.yellow, C.green, C.pool, C.white, C.coral];
  for (let r = 0; r < 2; r++) for (let i = 0; i < 6; i++) {
    const d = new THREE.Group();
    for (const s of [-1, 1]) { const c = cyl(0.055, 0.055, 0.06, mat(cs[(i + r) % 6]), 0, 0, s * 0.07, 6); c.rotation.x = Math.PI / 2; d.add(c); }
    const b = cyl(0.015, 0.015, 0.12, steel, 0, 0, 0, 10); b.rotation.x = Math.PI / 2; d.add(b);
    d.position.set(0.44 + i * 0.235, 0.33 + r * 0.2, 1.05 - r * 0.1);
    g.add(d);
  }
  const yoga = [C.coral, C.yellow, C.green];
  yoga.forEach((c, i) => g.add(box(0.3, 0.03, 0.72, mat(c, { roughness: 0.8 }), -1.55 + i * 0.5, 0.11, 0.72, 0.01), peg(c === C.coral ? C.white : C.coral, -1.55 + i * 0.5, 0.72, 0.13)));
  const bar = cyl(0.016, 0.016, 1.0, steel, 0.75, 0.52, 0.22, 10);
  bar.rotation.z = Math.PI / 2;
  g.add(bar, peg(C.yellow, 0.75, 0.22, 0.1, 1.15));
  for (const s of [-1, 1]) { const p = cyl(0.17, 0.17, 0.06, mat(C.coral), 0.75 + s * 0.44, 0.52, 0.22); p.rotation.z = Math.PI / 2; g.add(p); }
  return g;
}

function squashRoom() {
  const wood = floorTex((g, w, h) => {
    g.fillStyle = '#f0bd78'; g.fillRect(0, 0, w, h);
    for (let x = 0; x < w; x += 30) { g.fillStyle = (x / 30) % 2 ? 'rgba(255,255,255,.1)' : 'rgba(120,60,0,.06)'; g.fillRect(x, 0, 30, h); }
    g.strokeStyle = '#d42e1b'; g.lineWidth = 11;
    for (let i = 0; i < 2; i++) {
      const x = 20 + i * 800, cw = 760;
      g.beginPath(); g.moveTo(x, h * 0.56); g.lineTo(x + cw, h * 0.56); g.moveTo(x + cw / 2, h * 0.56); g.lineTo(x + cw / 2, h);
      g.rect(x, h * 0.56, 190, 190); g.rect(x + cw - 190, h * 0.56, 190, 190); g.stroke();
    }
  });
  const g = shell(C.green, matte('#fff', { map: wood, roughness: 0.35 }), 0.5);
  const white = mat(C.white), red = mat('#d42e1b');
  for (const x of [-1, 1]) {
    g.add(box(1.92, 0.82, 0.05, white, x, 0.5, -1.25, 0.01), box(1.9, 0.03, 0.06, red, x, 0.8, -1.245, 0.005), box(1.9, 0.03, 0.06, red, x, 0.5, -1.245, 0.005), box(1.9, 0.08, 0.06, red, x, 0.16, -1.245, 0.005));
  }
  for (const x of [-1.95, 0, 1.97]) {
    const s = new THREE.Shape();
    s.moveTo(0, 0); s.lineTo(2.5, 0); s.lineTo(2.5, 0.42); s.lineTo(0, 0.82);
    const e = mesh(new THREE.ExtrudeGeometry(s, { depth: 0.04, bevelEnabled: false }), x > 1 ? mat(C.white, { transparent: true, opacity: 0.35 }) : white, x - 0.02, 0.09, -1.25);
    e.rotation.y = -Math.PI / 2;
    e.castShadow = x < 1;
    g.add(e);
  }
  const glass = box(3.96, 0.42, 0.03, mat('#bfeaff', { transparent: true, opacity: 0.3, roughness: 0.05 }), 0, 0.3, 1.27, 0.01);
  glass.castShadow = false;
  g.add(glass);
  g.add(peg(C.coral, -1.45, 0.15, 0.1, 1.15), peg(C.ink, -0.6, 0.5, 0.1, 1.15), peg(C.pool, 0.6, 0.45, 0.1, 1.15), peg(C.yellow, 1.4, 0.0, 0.1, 1.15));
  g.add(ball(0.04, mat(C.ink), -1, 0.55, -0.6, 16), ball(0.04, mat(C.ink), 1.1, 0.4, -0.5, 16));
  return g;
}

function roof() {
  const g = new THREE.Group();
  const tex = canvasTex(2048, 1365, (c, w, h) => {
    c.fillStyle = C.yellow; c.fillRect(0, 0, w, h);
    c.strokeStyle = C.ink; c.lineWidth = 14; c.strokeRect(70, 70, w - 140, h - 140);
    c.fillStyle = C.ink; c.textAlign = 'center'; c.textBaseline = 'middle';
    c.font = '900 300px "Archivo Variable", Arial, sans-serif';
    [['STOCKS', 0.3], ['BRIDGE', 0.56]].forEach(([t, y]) => {
      c.save(); c.translate(w / 2, h * y);
      c.scale((w - 320) / c.measureText(t).width, 1.15);
      c.fillText(t, 0, 0); c.restore();
    });
    c.font = '700 96px "Archivo Variable", Arial, sans-serif';
    c.fillText('COMMUNITY LEISURE CENTRE', w / 2, h * 0.79);
  });
  g.add(box(W + 0.14, 0.2, D + 0.14, mat(C.yellow), 0, 0.3, 0, 0.07));
  const t = mesh(new THREE.PlaneGeometry(W, D), mat('#fff', { map: tex }), 0, 0.402, 0);
  t.rotation.x = -Math.PI / 2;
  t.castShadow = false;
  g.add(t);
  return g;
}

export const ROOMS = [['roof', roof], ['gym', gymRoom], ['squash', squashRoom], ['hall', hallRoom], ['bowls', bowlsRoom], ['pool', poolRoom]];
export const KIT = { ring, football, shuttle, bowl, dumbbell, kettlebell, racket, mat: matRoll, mug, castle, trophy };
export { THREE };
