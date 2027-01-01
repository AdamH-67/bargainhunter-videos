// The home page's one continuous 3D scene: kit floats, ring swallows the camera, building comes apart.
import { THREE, KIT, ROOMS, setupScene } from './models.js';
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, t) => a + (b - a) * t;
const ss = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };

window.startScene = (signal) => {
  const root = document.documentElement, canvas = document.createElement('canvas');
  canvas.className = 'gl-canvas'; canvas.setAttribute('aria-hidden', 'true');
  const r = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  document.getElementById('main').prepend(canvas);
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(30, 1, 0.1, 60);
  cam.position.z = 12; setupScene(r, scene);
  const H = 2 * 12 * Math.tan(Math.PI / 12);
  let vw = 1, vh = 1, W = H, small = false, tall = false;

  const ring = KIT.ring(); scene.add(ring);
  // name, x, y (fractions of half view), z, size, phone x/y, phone size
  const kit = [
    ['football', -0.66, 0.5, 1, 0.5, -0.62, 0.5, 0.3], ['shuttle', 0.72, 0.55, 0.6, 0.52, 0.68, 0.47, 0.3],
    ['dumbbell', 0.74, -0.34, 1.2, 0.5, 0.66, -0.2, 0.28], ['kettlebell', -0.84, -0.22, 0.4, 0.42, -0.68, -0.2, 0.27],
    ['bowl', -0.3, -0.66, 1.6, 0.34, 0.0, -0.27, 0.19], ['racket', 0.38, 0.74, -0.6, 0.55, 0.04, 0.6, 0.27],
  ].map(([n, x, y, z, s, mx, my, ms], i) => {
    const o = new THREE.Group(); o.add(KIT[n]()); scene.add(o);
    return { o, x, y, z, s, mx, my, ms, i, vx: 0, vy: 0, ox: 0, oy: 0, spin: 0 };
  });
  const tower = new THREE.Group(), trays = ROOMS.map(([, f]) => { const g = f(); tower.add(g); return g; });
  scene.add(tower);

  const main = document.getElementById('main'), stage = main.querySelector('[data-stage]'), say = main.querySelector('[data-say]');
  const arts = [...stage.querySelectorAll('.room')], dots = [...stage.querySelectorAll('.dots li')];
  let top = 0, len = 1, sayTop = 0;
  const size = () => {
    vw = root.clientWidth; vh = innerHeight; small = vw < 800; tall = small || vw / vh < 0.85;
    r.setPixelRatio(Math.min(devicePixelRatio, small ? 2 : 1.75)); r.setSize(vw, vh, false);
    cam.aspect = vw / vh; cam.updateProjectionMatrix(); W = H * cam.aspect;
    top = stage.getBoundingClientRect().top + scrollY; len = stage.offsetHeight - vh; sayTop = say.offsetTop;
  };
  size(); addEventListener('resize', size, { signal });
  const ro = new ResizeObserver(size); ro.observe(main);

  const ptr = { x: 0, y: 0, sx: 0, sy: 0 };
  addEventListener('pointermove', (e) => { ptr.x = (e.clientX / vw) * 2 - 1; ptr.y = 1 - (e.clientY / vh) * 2; }, { signal, passive: true });

  let y = scrollY, active = -2, run = true, prev = performance.now();
  const show = (i) => {
    if (i === active) return; active = i;
    arts.forEach((a, k) => { a.classList.toggle('on', k === i); a.inert = k !== i; });
    dots.forEach((d, k) => d.classList.toggle('on', k === i));
    root.style.setProperty('--flood', `var(--${i < 0 ? 'pool' : arts[i].dataset.flood})`);
  };
  const N = arts.length;
  const frame = (now) => {
    if (!run) return; requestAnimationFrame(frame);
    const dt = Math.min(0.05, (now - prev) / 1000); prev = now;
    const t = now / 1000;
    if (Math.abs(scrollY - y) > vh * 3) y = scrollY;
    y += (scrollY - y) * (1 - Math.exp(-dt * 11));
    if (y > top + len + vh * 1.05) { if (canvas.style.visibility !== 'hidden') canvas.style.visibility = 'hidden'; return; }
    canvas.style.visibility = '';
    ptr.sx += (ptr.x - ptr.sx) * 0.06; ptr.sy += (ptr.y - ptr.sy) * 0.06;

    // 1. hero: ring tilts, kit drifts and gets nudged by the cursor
    const hero = clamp(y / vh), away = ss(0.05, 0.9, hero), enter = ss(top - vh * 1.0, top - vh * 0.05, y);
    const base = small ? 0.5 : tall ? 0.62 : 0.86;
    const park = ss(0.03, small ? 0.4 : 0.7, hero) * (1 - enter);
    ring.visible = enter < 0.995;
    ring.position.set(lerp(0, small ? W * 0.3 : W * 0.33, park), lerp(small ? 0.5 : 0.25, small ? H * 0.34 : 0, park), lerp(0, 11.4, enter ** 2.2));
    if (enter) { ring.position.x *= 1 - enter; ring.position.y *= 1 - enter; }
    ring.scale.setScalar(base * lerp(1, small ? 0.55 : 0.85, park));
    const calm = 1 - enter;
    ring.rotation.set((-0.35 + Math.sin(t * 0.7) * 0.1 - ptr.sy * 0.25) * calm, (0.45 * Math.cos(t * 0.5) + ptr.sx * 0.4 + y / vh * 1.2) * calm, -t * 0.22 - y / vh * 1.6);
    for (const k of kit) {
      k.o.visible = away < 0.99;
      if (!k.o.visible) continue;
      const hx = (tall ? k.mx : k.x) * W / 2, hy = (tall ? k.my : k.y) * H / 2;
      const dx = hx + k.ox - ptr.x * W / 2, dy = hy + k.oy - ptr.y * H / 2, d = Math.hypot(dx, dy);
      if (d < 1.1 && !small) { const f = (1.1 - d) * 26; k.vx += (dx / (d + 0.01)) * f * dt; k.vy += (dy / (d + 0.01)) * f * dt; k.spin += f * dt * 0.35; }
      k.vx += -k.ox * 9 * dt; k.vy += -k.oy * 9 * dt;
      const fr = Math.exp(-dt * 2.4); k.vx *= fr; k.vy *= fr; k.spin *= Math.exp(-dt * 1.2);
      k.ox += k.vx * dt; k.oy += k.vy * dt;
      const a = Math.atan2(hy, hx), out = away * (W + H) * 0.62;
      k.o.position.set(hx + k.ox + Math.cos(a) * out, hy + k.oy + Math.sin(a) * out * 0.8 + Math.sin(t * 0.9 + k.i * 1.7) * 0.09 + away * 1.2, k.z);
      k.o.scale.setScalar(tall ? k.ms * (small ? 1 : 1.35) : k.s);
      k.o.rotation.x = 0.4 + Math.sin(t * 0.5 + k.i) * 0.25 + away * 3; k.o.rotation.z = Math.sin(t * 0.4 + k.i * 2) * 0.3 - (k.i % 2 ? 0.5 : -0.2);
      k.o.rotation.y += dt * (0.25 + k.spin);
    }

    // 2. the building: each room holds still for a beat, then its lid flies off
    const raw = clamp((y - top) / len) * (N - 1), f = raw - Math.floor(raw), q = Math.floor(raw) + ss(0.25, 0.8, f);
    const reveal = ss(top - vh * 0.75, top - vh * 0.02, y);
    tower.visible = reveal > 0.01;
    const s = small ? Math.min(0.62, W / 5.1) : Math.min(1, W / 9.6);
    tower.scale.setScalar(s * lerp(0.25, 1, reveal));
    const opened = ss(0, 1, q);
    tower.position.set(small ? 0 : W * 0.2, small ? H * 0.24 : lerp(0.35, 0.15, opened), 0);
    tower.rotation.set(0.62 - ptr.sy * 0.08, -0.55 + (1 - reveal) * -1.6 + Math.sin(q * 1.3) * 0.16 + ptr.sx * 0.14, 0);
    trays.forEach((g, i) => {
      const d = i - q;
      if (d <= 0) { const u = -d; g.position.set(0, u * u * 6.2 + lerp(1.3, 0, opened) * (i ? 0 : 1), -u * 0.8); g.rotation.z = u * 0.35 * (i % 2 ? 1 : -1); g.visible = u < 1.01; }
      else { g.visible = true; g.rotation.z = 0; g.position.set(0, lerp(1.3 - i * 0.52, -0.25 - d * (small ? 0.62 : 0.85), opened), 0); }
    });
    show(y < top - vh * 0.15 ? -1 : Math.round(q));
    r.render(scene, cam);
  };
  requestAnimationFrame((n) => { frame(n); root.classList.add('gl-ready'); });
  signal.addEventListener('abort', () => { run = false; ro.disconnect(); r.dispose(); r.forceContextLoss(); canvas.remove(); });
};
