import { build } from 'esbuild';
import { mkdirSync, writeFileSync, readFileSync, cpSync, rmSync, readdirSync } from 'fs';
import { site, pages, rooms, tiles, timetable, swimPrices } from './content.mjs';
const src = new URL('.', import.meta.url).pathname, dist = new URL('../dist/', import.meta.url).pathname;
const url = (h) => { const [p, a] = h.split('#'); return `${p}.html${a ? '#' + a : ''}`; };
const img = (n, cls = '') => `<img src="img/${n}.webp" alt="" class="${cls}" loading="lazy" width="${n.startsWith('room-') ? 1200 : 840}" height="${n.startsWith('room-') ? 880 : 840}">`;
const arrow = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 5l7 7-7 7"/></svg>';
const btn = (t, h, c = '') => `<a class="btn ${c}" href="${h}">${t}${arrow}</a>`;
const call = (c = '') => `<a class="btn ${c}" href="tel:${site.tel}">Ring ${site.phone}</a>`;
const DAYS = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];

const sessions = (kinds, filters) => `<div class="week" data-week data-kinds="${kinds.join(' ')}">
  <div class="days" role="group" aria-label="Day">${[1, 2, 3, 4, 5, 6, 0].map((d) => `<button type="button" data-day="${d}" aria-pressed="false">${DAYS[d]}</button>`).join('')}</div>
  ${filters ? `<div class="filters" role="group" aria-label="Type">${[['', 'Everything'], ['class', 'Classes'], ['water', 'In the water'], ['sport', 'Sport'], ['kids', 'Kids & teens'], ['club', 'Clubs']].map(([k, l]) => `<button type="button" data-kind="${k}" aria-pressed="${!k}">${l}</button>`).join('')}</div>` : ''}
  <ul class="slots" data-slots aria-live="polite"></ul>
  <p class="note">${site.timetableNote}</p></div>`;

const calculator = () => `<section class="band calc" data-calc><div class="wrap calc-grid">
  <div><h2>What’ll it cost?</h2><p class="calc-copy">Pay-as-you-go swims, priced from ${swimPrices.from}. We’ll pick the family ticket when it’s cheaper.</p>
  <div class="toggle" role="group" aria-label="When"><button type="button" data-peak="0" aria-pressed="false">Peak</button><button type="button" data-peak="1" aria-pressed="true">Off-peak</button></div>
  <p class="note" data-when></p></div>
  <div class="steppers">${[['adult', 'Adults'], ['junior', 'Juniors'], ['under5', 'Under 5s']].map(([k, l]) => `<div class="stepper"><span><b>${l}</b><small data-each="${k}"></small></span><button type="button" data-step="${k}" data-by="-1" aria-label="Fewer ${l}">−</button><output data-n="${k}">0</output><button type="button" data-step="${k}" data-by="1" aria-label="More ${l}">+</button></div>`).join('')}</div>
  <div class="total"><output data-total aria-live="polite">£0</output><p data-how></p>${call('ink')}</div>
</div></section>`;

const hire = () => `<section class="band chalk"><div class="wrap narrow"><h2>Start an enquiry</h2>
<form class="form" data-hire><fieldset><legend>What do you need?</legend><div class="chips">${['Sports hall', 'Bowls hall', 'Main pool', 'Small pool', 'Meeting room', 'Pool party', 'Sports party', 'Bouncy castle', 'Double Trouble'].map((x) => `<label><input type="checkbox" name="space" value="${x}"><span>${x}</span></label>`).join('')}</div></fieldset>
<div class="row"><label>Your name<input name="name" autocomplete="name" required></label><label>Phone<input name="phone" type="tel" autocomplete="tel" required></label></div>
<div class="row"><label>Date<input name="date" type="date"></label><label>How many people?<input name="people" type="number" min="1" inputmode="numeric"></label></div>
<label>Anything else?<textarea name="notes" rows="3"></textarea></label>
<p class="err" role="alert" data-err></p><button class="btn ink" type="submit">Write my email${arrow}</button>
<p class="note">This opens your email app with everything filled in, addressed to ${site.groupEmail}. Nothing is sent until you press send.</p></form></div></section>`;

const hoursTable = () => `<dl class="hours">${site.hoursText.map(([a, b]) => `<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl>`;

const block = (b, i) => {
  const id = b.id ? ` id="${b.id}"` : '', link = b.link ? btn(b.link[0], url(b.link[1]), 'ink') : '';
  if (b.t === 'calculator') return calculator();
  if (b.t === 'hire') return hire();
  if (b.t === 'sessions') return `<section class="band ink"${id}><div class="wrap"><h2>${b.h}</h2>${sessions(b.kinds)}</div></section>`;
  if (b.t === 'list') { const L = b.ordered ? 'ol' : 'ul'; return `<section class="band chalk"${id}><div class="wrap side"><h2>${b.h}</h2><${L} class="rows">${b.items.map(([a, c]) => `<li><h3>${a}</h3><p>${c}</p></li>`).join('')}</${L}></div></section>`; }
  if (b.t === 'split') return `<section class="band chalk"${id}><div class="wrap split${i % 2 ? ' flip' : ''}"><div class="blob b${i % 4}">${img(b.img)}</div><div class="prose"><h2>${b.h}</h2>${b.body}${link}</div></div></section>`;
  if (b.t === 'table') return `<section class="band chalk"${id}><div class="wrap side"><h2>${b.h}</h2><div><table><tbody>${b.rows.map(([a, c]) => `<tr><th scope="row">${a}</th><td>${c}</td></tr>`).join('')}</tbody></table><p class="note">${b.note}</p></div></div></section>`;
  if (b.t === 'hours') return `<section class="band chalk"${id}><div class="wrap side"><h2>Opening times</h2><div><p class="status" data-open></p>${hoursTable()}<p class="note">Pool, gym and reception. Bank holidays and Christmas differ.</p>
    <address>${site.address.join('<br>')}</address><div class="btns">${btn('Get directions', site.map, 'ink')}${call('line')}</div><p><a href="mailto:${site.email}">${site.email}</a><br><a href="${site.facebook}" rel="noopener">Facebook</a></p></div></div></section>`;
  return `<section class="band chalk"${id}><div class="wrap side"><h2>${b.h}</h2><div class="prose">${b.body}${link}</div></div></section>`;
};

const sub = (k, p) => `<main id="main" data-page="${k}" data-flood="${p.flood}"><header class="sub ${p.flood}"><div class="wrap"><h1>${p.title}</h1><p class="lead">${p.lead}</p></div>${img(p.img, 'sub-obj' + (p.img.startsWith('room-') ? ' wide' : '')).replace('loading="lazy"', 'fetchpriority="high"')}</header>${p.blocks.map(block).join('')}</main>`;

const letters = (w) => `<span class="word">${[...w].map((c) => `<span class="l">${c}</span>`).join('')}</span>`;
const home = () => `<main id="main" data-page="index" data-flood="pool">
<section class="hero" data-hero><h1 aria-label="Stocksbridge Community Leisure Centre"><span aria-hidden="true">${letters('STOCKS')}${letters('BRIDGE')}</span></h1>
  ${img('ring', 'hero-still').replace('loading="lazy"', '')}
  <div class="hero-foot"><p>Two pools, a gym, courts, bowls and a decent brew. Run by the people of Stocksbridge.</p><div class="btns">${btn('See what’s on today', '#whats-on', 'ink')}<span class="status" data-open></span></div></div></section>
<section class="say" data-say><p>${'In 2013 they were going to close it. So the town took it on, mended it and opened the doors again. Come and use it.'.split(' ').map((w) => `<span>${w}</span>`).join(' ')}</p></section>
<section class="stage" data-stage aria-label="Inside the building"><div class="pin">${rooms.map((r, i) => `<article class="room" data-room="${i}" data-flood="${r.flood}">${i ? img('room-' + r.id, 'room-still') : ''}<div><h2>${r.title}</h2><p>${r.text}</p>${r.facts ? `<dl>${r.facts.map(([a, b]) => `<div><dt>${b}</dt><dd>${a}</dd></div>`).join('')}</dl>` : ''}${r.link ? btn(r.id === 'pool' ? 'Go swimming' : 'Take a look', url(r.link), 'ink') : ''}</div></article>`).join('')}
  <ol class="dots" aria-hidden="true">${rooms.map(() => '<li></li>').join('')}</ol></div></section>
<section class="band chalk pick"><div class="wrap"><h2 class="huge">Have a go at something</h2><ul class="tiles">${tiles.map((t) => `<li><a href="${url(t.href)}" class="${t.colour}"><span class="shape">${img(t.img)}</span><b>${t.name}</b></a></li>`).join('')}</ul></div></section>
<section class="band ink" id="whats-on"><div class="wrap"><h2 class="huge">What’s on</h2><p class="lead">Tap the plus to build a list, then ring once and book the lot.</p>${sessions(['class', 'water', 'sport', 'kids', 'club'], true)}</div></section>
${calculator()}
<section class="band coral story"><div class="wrap"><h2 class="huge">The town said no</h2><div class="story-grid"><p class="lead">Protests, publicity stunts and a winter swim down the River Don. Then 2,000 hours of volunteer graft to get it open.</p><ol><li><b>2013</b><span>Closure announced. 4SLC forms to stop it.</span></li><li><b>2014</b><span>The halls, courts and gym reopen.</span></li><li><b>2016</b><span>The main pool is back.</span></li><li><b>Now</b><span>Still run by the community, seven days a week.</span></li></ol></div>${btn('Read our story', 'about.html', 'ink')}</div></section>
<section class="band chalk join"><div class="wrap split"><div class="blob b2">${img('kettlebell')}</div><div class="prose"><h2>Here every week? Join.</h2><p>Gym, swim or both, for adults, seniors, juniors and families. Gym & Swim members get 20% off courts.</p>${btn('Compare memberships', 'membership.html', 'ink')}</div></div></section>
</main>`;

const keys = Object.keys(pages);
const shell = (main, title, desc, k) => `<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${title}</title><meta name="description" content="${desc}"><meta name="robots" content="noindex">
<meta name="theme-color" content="#19b8ea"><link rel="icon" href="img/ring.webp">
<link rel="preload" href="archivo.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="style.css">
<script type="application/ld+json">${JSON.stringify({ '@context': 'https://schema.org', '@type': 'SportsActivityLocation', name: site.name, telephone: site.tel, email: site.email, address: { '@type': 'PostalAddress', streetAddress: 'Moorland Drive', addressLocality: 'Stocksbridge', addressRegion: 'Sheffield', postalCode: 'S36 1EG', addressCountry: 'GB' }, openingHours: ['Mo-Fr 06:30-21:00', 'Sa 07:00-18:00', 'Su 08:00-13:00'] })}</script>
</head><body>
<a class="skip" href="#main">Skip to content</a>
<nav class="top" aria-label="Main"><a class="mark" href="index.html"><b>Stocksbridge</b><span>Leisure Centre</span></a>
<div class="links">${['swim', 'gym', 'classes', 'sports', 'kids', 'visit'].map((x) => `<a href="${x}.html"${x === k ? ' aria-current="page"' : ''}>${pages[x].nav}</a>`).join('')}</div>
<button type="button" class="menu-btn" data-menu aria-haspopup="dialog">Menu</button></nav>
<dialog class="menu" data-menu-dialog aria-label="Menu"><button type="button" class="menu-btn" data-close>Close</button><ul>${['index', ...keys].map((x) => `<li><a href="${x}.html">${x === 'index' ? 'Home' : pages[x].nav}</a></li>`).join('')}</ul></dialog>
${main}
<footer class="foot"><div class="wrap"><p class="foot-big" aria-hidden="true">Come on in</p><div class="foot-grid"><div><h2>Find us</h2><address>${site.address.join('<br>')}</address><a href="${site.map}" rel="noopener">Directions</a></div><div><h2>Open</h2>${hoursTable()}</div><div><h2>Talk to us</h2><p><a href="tel:${site.tel}">${site.phone}</a><br><a href="mailto:${site.email}">${site.email}</a><br><a href="${site.facebook}" rel="noopener">Facebook</a></p></div><div><h2>Explore</h2><p>${['clubs', 'hire', 'membership', 'about'].map((x) => `<a href="${x}.html">${pages[x].nav}</a>`).join('<br>')}</p></div></div>
<p class="small">4SLC for Stocksbridge Leisure Centre Trust. Registered charity ${site.charity}.</p><p class="small concept">Design concept. This is not the centre’s official website, which is at stocksbridgeclc.co.uk.</p></div></footer>
<div class="picked" data-picked hidden><button type="button" data-open-picked></button></div>
<dialog class="sheet" data-sheet aria-labelledby="sheet-h"><h2 id="sheet-h">Your list</h2><ul data-list></ul><p>Ring reception and read these out. Places can be booked up to a week ahead.</p><div class="btns">${call('ink')}<a class="btn line" data-mail href="#">Email it instead</a></div><button type="button" class="textbtn" data-close>Back to the site</button></dialog>
<script>window.SITE=${JSON.stringify({ hours: site.hours, email: site.email, groupEmail: site.groupEmail, timetable, swimPrices })}</script>
<script src="site.js" defer></script></body></html>`;

rmSync(dist, { recursive: true, force: true }); mkdirSync(dist + 'img', { recursive: true });
const font = readFileSync(src + '../node_modules/@fontsource-variable/archivo/files/archivo-latin-wdth-normal.woff2');
writeFileSync(dist + 'archivo.woff2', font);
cpSync(src + 'img', dist + 'img', { recursive: true });
const css = (await build({ entryPoints: [src + 'style.css'], minify: true, write: false, bundle: true, external: ['*.woff2'] })).outputFiles[0].text;
writeFileSync(dist + 'style.css', css);
await build({ entryPoints: [src + 'site.js'], bundle: true, minify: true, outfile: dist + 'site.js', target: 'es2020' });
await build({ entryPoints: [src + 'scene.js'], bundle: true, minify: true, outfile: dist + 'scene.js', target: 'es2020', format: 'iife' });
const mains = { index: home(), ...Object.fromEntries(keys.map((k) => [k, sub(k, pages[k])])) };
for (const [k, m] of Object.entries(mains)) writeFileSync(`${dist}${k}.html`, shell(m, k === 'index' ? `${site.name} | Swim, gym, sport and classes` : `${pages[k].seo} | ${site.short}`, k === 'index' ? 'Two pools, a gym, squash, badminton, football, bowls, classes and a café. Run by the community on Moorland Drive, S36 1EG.' : pages[k].lead, k));

// One self-contained file with every page inside it, for emailing or showing on a laptop with no internet.
const pics = Object.fromEntries(readdirSync(src + 'img').map((f) => [f, `data:image/webp;base64,${readFileSync(src + 'img/' + f).toString('base64')}`]));
const js = (f) => readFileSync(dist + f, 'utf8').replace(/<\/script/g, '<\\/script');
const one = shell(mains.index, `${site.name} concept`, '', 'index')
  .replace(/<link rel="preload"[^>]+>/, '').replace('<link rel="icon" href="img/ring.webp">', '')
  .replace('<link rel="stylesheet" href="style.css">', () => `<style>${css.replace(/url\("?archivo\.woff2"?\)/, `url(data:font/woff2;base64,${font.toString('base64')})`)}</style>`)
  .replace('<script src="site.js" defer></script>', () => `<script>window.PAGES=${JSON.stringify(mains).replace(/<\//g, '<\\/')};window.PICS=${JSON.stringify(pics)};document.querySelectorAll('img[src^="img/"]').forEach(i=>i.src=PICS[i.getAttribute('src').slice(4)]);</script><script type="text/plain" id="scene-src">${js('scene.js')}</script><script>${js('site.js')}</script>`);
mkdirSync(src + '../preview', { recursive: true });
writeFileSync(src + '../preview/stocksbridge-preview.html', one);
console.log('built', Object.keys(mains).length, 'pages; preview', (one.length / 1e6).toFixed(2), 'MB');
