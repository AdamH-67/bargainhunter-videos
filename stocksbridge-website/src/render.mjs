// Renders the 3D models to transparent WebP stills (used on tiles, sub-pages and as the no-WebGL fallback).
import { build } from 'esbuild';
import { createRequire } from 'module';
import { mkdirSync, writeFileSync, readFileSync } from 'fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const entry = `
import { THREE, KIT, ROOMS, setupScene } from './models.js';
const POSE = { ring:[.5,-.5,.15,2.0], football:[.3,.4,0,1.45], shuttle:[-.5,.3,2.5,1.6], bowl:[.15,-.55,.1,1.6], dumbbell:[.35,-.65,.35,2.0], kettlebell:[.2,-.4,-.15,1.65], racket:[.1,-.45,-.5,2.05], mat:[.35,.75,0,1.55], mug:[.45,-.3,0,1.35], castle:[.45,-.5,0,1.75], trophy:[.15,-.35,0,1.55] };
const r = new THREE.WebGLRenderer({ antialias:true, alpha:true, preserveDrawingBuffer:true });
r.setPixelRatio(2);
window.shot = (name, room) => {
  const s = new THREE.Scene(); setupScene(r, s);
  const o = room ? ROOMS.find(x=>x[0]===name)[1]() : KIT[name]();
  const g = new THREE.Group(); g.add(o);
  const b = new THREE.Box3().setFromObject(o).getCenter(new THREE.Vector3()); o.position.sub(b);
  const [x,y,z,d] = room ? [.72,-.5,0,2.45] : POSE[name]; g.rotation.set(x,y,z); s.add(g);
  const w = room?600:420, h = room?440:420; r.setSize(w,h);
  const c = new THREE.PerspectiveCamera(26, w/h, .1, 50); c.position.z = d/Math.tan(13*Math.PI/180)*(room?.92:1);
  r.render(s,c); return r.domElement.toDataURL('image/webp', .88);
};`;
const out = await build({ stdin: { contents: entry, resolveDir: new URL('.', import.meta.url).pathname }, bundle: true, write: false, minify: true });
const font = readFileSync(new URL('../node_modules/@fontsource-variable/archivo/files/archivo-latin-wdth-normal.woff2', import.meta.url)).toString('base64');
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const p = await b.newPage();
p.on('console', (m) => m.type() === 'error' && console.log(m.text())); p.on('pageerror', (e) => console.log(e));
await p.setContent(`<style>@font-face{font-family:"Archivo Variable";src:url(data:font/woff2;base64,${font});font-weight:100 900;font-stretch:62% 125%}</style><b style="font:900 20px 'Archivo Variable'">x</b>`);
await p.evaluate(() => document.fonts.ready);
await p.addScriptTag({ content: out.outputFiles[0].text });
const dir = new URL('./img/', import.meta.url).pathname; mkdirSync(dir, { recursive: true });
for (const [n, room] of [...['ring','football','shuttle','bowl','dumbbell','kettlebell','racket','mat','mug','castle','trophy'].map(n=>[n,0]), ...['gym','squash','hall','bowls','pool'].map(n=>[n,1])]) {
  const d = await p.evaluate(([a, c]) => window.shot(a, c), [n, room]);
  const buf = Buffer.from(d.split(',')[1], 'base64'); writeFileSync(`${dir}${room ? 'room-' : ''}${n}.webp`, buf); console.log(n, buf.length >> 10, 'KB');
}
await b.close();
