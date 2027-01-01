const S = window.SITE, $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const DAY = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
const mins = (t) => { const [h, m] = t.split(':').map(Number); return h * 60 + m; };
const clock = (m) => { const h = Math.floor(m / 60), r = m % 60; return `${h % 12 || 12}${r ? '.' + String(r).padStart(2, '0') : ''}${h < 12 ? 'am' : 'pm'}`; };
const money = (n) => '£' + n.toFixed(2);
function ukNow() {
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/London', weekday: 'long', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date()).map((x) => [x.type, x.value]));
  return { day: DAY.indexOf(p.weekday), min: +p.hour * 60 + +p.minute };
}
const isPeak = ({ day, min }) => day === 0 || day === 6 || min >= 930;

/* ---- list of picked sessions ---- */
let picked = [];
try { picked = JSON.parse(localStorage.getItem('sclc-list')) || []; } catch {}
const key = (s) => `${s.day}|${s.start}|${s.name}|${s.room}`;
picked = picked.filter((k) => S.timetable.some((s) => key(s) === k));
const pickedRows = () => S.timetable.filter((s) => picked.includes(key(s)));
const line = (s) => `${DAY[s.day]} ${clock(mins(s.start))}, ${s.name} (${s.room})`;
function paintPicked() {
  try { localStorage.setItem('sclc-list', JSON.stringify(picked)); } catch {}
  const rows = pickedRows();
  $('[data-picked]').hidden = !rows.length;
  $('[data-open-picked]').textContent = `Your list: ${rows.length} ${rows.length === 1 ? 'session' : 'sessions'}`;
  $('[data-list]').innerHTML = rows.map((s) => `<li><span><b>${s.name}</b>${DAY[s.day]} ${clock(mins(s.start))}, ${s.room}</span><button type="button" data-drop="${key(s)}" aria-label="Remove ${s.name}">Remove</button></li>`).join('');
  $('[data-mail]').href = `mailto:${S.email}?subject=${encodeURIComponent('Booking request')}&body=${encodeURIComponent('Hello,\n\nPlease could I book:\n\n' + rows.map(line).join('\n') + '\n\nName:\nPhone:\n\nThank you')}`;
  $$('[data-pick]').forEach((b) => { const on = picked.includes(b.dataset.pick); b.setAttribute('aria-pressed', on); });
  if (!rows.length && $('[data-sheet]').open) $('[data-sheet]').close();
}
const toggle = (k) => { picked = picked.includes(k) ? picked.filter((x) => x !== k) : [...picked, k]; paintPicked(); };

/* ---- per-page widgets ---- */
function week(root) {
  const base = root.dataset.kinds.split(' '), now = ukNow();
  const pool = S.timetable.filter((s) => base.includes(s.kind));
  let day = now.day, kind = '';
  const has = (d) => pool.some((s) => s.day === d && (!kind || s.kind === kind));
  const order = [0, 1, 2, 3, 4, 5, 6].map((i) => (now.day + i) % 7);
  if (!has(day)) day = order.find(has) ?? day;
  const paint = () => {
    $$('[data-day]', root).forEach((b) => { const d = +b.dataset.day; b.setAttribute('aria-pressed', d === day); b.classList.toggle('none', !has(d)); b.classList.toggle('today', d === now.day); });
    $$('[data-kind]', root).forEach((b) => b.setAttribute('aria-pressed', b.dataset.kind === kind));
    const rows = pool.filter((s) => s.day === day && (!kind || s.kind === kind)).sort((a, b) => mins(a.start) - mins(b.start));
    const next = order.slice(1).find(has);
    $('[data-slots]', root).innerHTML = rows.length ? rows.map((s) => {
      const end = s.end ? mins(s.end) : mins(s.start) + 60, live = day === now.day && now.min >= mins(s.start) && now.min < end;
      return `<li class="k-${s.kind}${day === now.day && now.min >= end ? ' gone' : ''}"><time>${clock(mins(s.start))}${s.end ? `<small>to ${clock(end)}</small>` : ''}</time><div><b>${s.name}</b><span>${s.room}${s.note ? ', ' + s.note : ''}</span></div>${live ? '<em>On now</em>' : ''}<button type="button" data-pick="${key(s)}" aria-pressed="${picked.includes(key(s))}" aria-label="Add ${s.name}, ${clock(mins(s.start))} to your list"></button></li>`;
    }).join('') : `<li class="empty"><div><b>Nothing scheduled ${DAY[day]}</b><span>The pools and gym are still open.${next != null ? ` Next up is ${DAY[next]}.` : ''}</span></div></li>`;
  };
  root.addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.day) { day = +b.dataset.day; paint(); }
    if ('kind' in b.dataset) { kind = b.dataset.kind; if (!has(day)) day = order.find(has) ?? day; paint(); }
  });
  paint();
}

export function swimCost(n, t, P = S.swimPrices) {
  // try every sensible number of family tickets (each covers up to 2 adults and 2 juniors)
  let best = { cost: Infinity, f: 0 };
  for (let f = 0; f <= Math.max(n.adult, n.junior); f++) {
    const cost = f * P.family[t] + Math.max(0, n.adult - 2 * f) * P.adult[t] + Math.max(0, n.junior - 2 * f) * P.junior[t] + n.under5 * P.under5[t];
    if (cost < best.cost - 0.001) best = { cost, f };
  }
  return best;
}
function calc(root) {
  const n = { adult: 2, junior: 2, under5: 0 };
  let t = isPeak(ukNow()) ? 0 : 1;
  const paint = () => {
    $$('[data-peak]', root).forEach((b) => b.setAttribute('aria-pressed', +b.dataset.peak === t));
    $('[data-when]', root).textContent = t ? 'Monday to Friday before 3.30pm.' : 'After 3.30pm on weekdays, and all weekend.';
    for (const k in n) {
      $(`[data-n=${k}]`, root).textContent = n[k];
      $(`[data-each=${k}]`, root).textContent = `${money(S.swimPrices[k][t])} each`;
      $(`[data-step=${k}][data-by="-1"]`, root).disabled = !n[k];
    }
    const { cost, f } = swimCost(n, t), full = n.adult * S.swimPrices.adult[t] + n.junior * S.swimPrices.junior[t] + n.under5 * S.swimPrices.under5[t];
    $('[data-total]', root).textContent = money(cost);
    $('[data-how]', root).textContent = f ? `With ${f === 1 ? 'a family ticket' : f + ' family tickets'}. Saves ${money(full - cost)}.` : cost ? 'For everyone, for one session.' : 'Add some swimmers.';
  };
  root.addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.peak) t = +b.dataset.peak;
    if (b.dataset.step) n[b.dataset.step] = Math.min(12, Math.max(0, n[b.dataset.step] + +b.dataset.by));
    paint();
  });
  paint();
}
function hire(form) {
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const d = new FormData(form), sp = d.getAll('space');
    $('[data-err]', form).textContent = sp.length ? '' : 'Pick at least one space or activity first.';
    if (!sp.length) return;
    const body = [`I’d like to hire: ${sp.join(', ')}`, `Name: ${d.get('name')}`, `Phone: ${d.get('phone')}`, d.get('date') && `Date: ${new Date(d.get('date') + 'T12:00').toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' })}`, d.get('people') && `People: ${d.get('people')}`, d.get('notes') && `\n${d.get('notes')}`].filter(Boolean).join('\n');
    location.href = `mailto:${S.groupEmail}?subject=${encodeURIComponent('Hire enquiry: ' + sp.join(', '))}&body=${encodeURIComponent(body)}`;
  });
}
function status(el) {
  const { day, min } = ukNow(), [o, c] = S.hours[day], open = min >= o && min < c, nd = (day + 1) % 7;
  el.classList.toggle('is-open', open);
  el.textContent = open ? `Normally open until ${clock(c)} today` : min < o ? `Normally opens at ${clock(o)} today` : `Normally opens ${clock(S.hours[nd][0])} tomorrow`;
}

/* ---- stretching headline ---- */
function stretch(hero, signal) {
  const ls = $$('.l', hero).map((el) => ({ el, w: 100 })), h1 = $('h1', hero);
  let px = -1, py = -1, last = 0;
  addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse') { px = e.clientX; py = e.clientY; last = performance.now(); } }, { signal, passive: true });
  const words = [ls.slice(0, 6), ls.slice(6)];
  let run = true;
  signal.addEventListener('abort', () => { run = false; });
  const tick = (t) => {
    if (!run) return;
    requestAnimationFrame(tick);
    if (scrollY > innerHeight) return;
    const live = t - last < 2500 && px >= 0, W = h1.clientWidth;
    words.forEach((ws, r) => ws.forEach((l, i) => {
      const x = ((i + 0.5) / 6) * W;
      const near = live ? Math.exp(-(((x - px) / (W * 0.16)) ** 2)) : 0.5 + 0.5 * Math.sin(t / 900 - i * 0.95 + r * 2.4);
      l.w += (66 + near * 59 - l.w) * 0.07;
      l.el.style.fontStretch = l.w.toFixed(1) + '%';
    }));
  };
  requestAnimationFrame(tick);
}

/* ---- home scene ---- */
function say(el, signal) {
  const ws = $$('span', el);
  const f = () => { const r = el.getBoundingClientRect(), p = (innerHeight * 0.85 - r.top) / (r.height * 0.75); ws.forEach((w, i) => w.classList.toggle('on', p * ws.length > i)); };
  addEventListener('scroll', f, { signal, passive: true }); f();
}
function loadScene(cb) {
  if (window.startScene) return cb();
  const s = document.createElement('script'), inline = $('#scene-src');
  if (inline) { s.textContent = inline.textContent; document.body.append(s); return cb(); }
  s.src = 'scene.js'; s.onload = cb; document.body.append(s);
}
function webgl() { try { return !!document.createElement('canvas').getContext('webgl2'); } catch { return false; } }

let ctl;
function boot() {
  ctl?.abort(); ctl = new AbortController();
  const main = $('#main'), { signal } = ctl;
  document.documentElement.style.setProperty('--flood', `var(--${main.dataset.flood})`);
  $$('[data-week]', main).forEach(week); $$('[data-calc]', main).forEach(calc); $$('[data-hire]', main).forEach(hire); $$('[data-open]').forEach(status);
  $$('.links a').forEach((a) => a.getAttribute('href') === main.dataset.page + '.html' ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  const io = new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting && (e.target.classList.add('in'), io.unobserve(e.target))), { rootMargin: '0px 0px -12% 0px' });
  $$('.blob,.tiles li,.story li', main).forEach((e) => io.observe(e));
  signal.addEventListener('abort', () => io.disconnect());
  const hero = $('[data-hero]', main);
  if (hero) {
    say($('[data-say]', main), signal);
    if (!reduced) stretch(hero, signal);
    if (!reduced && webgl()) {
      document.documentElement.classList.add('gl');
      loadScene(() => document.fonts.load('900 100px "Archivo Variable"').finally(() => {
        if (signal.aborted) return;
        try { window.startScene(signal); } catch (e) { console.error(e); document.documentElement.classList.remove('gl'); }
      }));
    }
  } else document.documentElement.classList.remove('gl', 'gl-ready');
  paintPicked();
}

document.addEventListener('click', (e) => {
  const t = e.target.closest('[data-pick],[data-drop],[data-open-picked],[data-menu],[data-close],a'); if (!t) return;
  if (t.dataset.pick) return toggle(t.dataset.pick);
  if (t.dataset.drop) return toggle(t.dataset.drop);
  if ('openPicked' in t.dataset) return $('[data-sheet]').showModal();
  if ('menu' in t.dataset) return $('[data-menu-dialog]').showModal();
  if ('close' in t.dataset) return t.closest('dialog').close();
  const m = t.getAttribute('href')?.match(/^([a-z]+)\.html(?:#(.+))?$/);
  if (m && window.PAGES) { // single-file preview: swap pages in place
    e.preventDefault(); t.closest('dialog')?.close();
    const tmp = document.createElement('template'); tmp.innerHTML = window.PAGES[m[1]];
    $$('img', tmp.content).forEach((i) => { i.src = window.PICS[i.getAttribute('src').slice(4)]; });
    $('#main').replaceWith(tmp.content); scrollTo(0, 0); boot();
    if (m[2]) document.getElementById(m[2])?.scrollIntoView();
  }
});
$$('dialog').forEach((d) => d.addEventListener('click', (e) => { if (e.target === d) d.close(); }));
boot();
