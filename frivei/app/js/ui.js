// Felles deler: elementer, tekst, knapper, bilder, film og sidene som ligger oppå hverandre.
import { L, Lesing, Fremgang, Sprak, Bilder, Preg, media, finnes, Skiltform, Lengder, dunk } from './kjerne.js';
import { Opplesing, nokkel } from './lyd.js';
import { skjult } from './kobling.js';
import { IKONER } from './ikoner.js';

/** h('div.flate.rad', {onclick}, barn …). Tekst settes alltid som tekst, aldri som HTML. */
export function h(t, a, ...b) {
  const [navn, ...kl] = t.split('.'); const e = document.createElement(navn || 'div'); if (kl.length) e.className = kl.join(' ');
  if (a && (a instanceof Node || typeof a !== 'object' || Array.isArray(a))) { b.unshift(a); a = null; }
  for (const [k, v] of Object.entries(a ?? {})) { if (v === null || v === undefined || v === false) continue; if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else if (k === 'style' && typeof v === 'object') for (const [n, x] of Object.entries(v)) x != null && e.style.setProperty(n, x); else if (k === 'class') e.className += ' ' + v; else e.setAttribute(k, v === true ? '' : v); }
  if (navn === 'button') e.type = 'button';
  e.append(...b.flat(3).filter(x => x !== null && x !== undefined && x !== false)); return e;
}
const NS = 'http://www.w3.org/2000/svg';
export function svg(t, a, ...b) { const e = document.createElementNS(NS, t); for (const [k, v] of Object.entries(a ?? {})) v != null && e.setAttribute(k, v); e.append(...b); return e; }
export function ikon(n, str = 24, farge) {
  const [s, f, w] = IKONER[n] ?? IKONER[n.replace('.fill', '')] ?? IKONER.circle; const e = svg('svg', { viewBox: '0 0 24 24', class: 'ikon', 'aria-hidden': 'true' }); e.style.setProperty('--i', str + 'px'); if (farge) e.style.color = farge;
  if (f) e.append(svg('path', { d: f, fill: 'currentColor' })); if (s) e.append(svg('path', { d: s, fill: 'none', stroke: 'currentColor', 'stroke-width': w || 1.8, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' })); return e;
}
/** Tekst. s = stil (stor, tittel, tittel2, tittel3, over, brodd, litt, under, note, liten), id = delen opplesingen markerer. */
export function T(t, s = 'brodd', o = {}) { return h(`${o.tag ?? 'div'}.t.${s}`, { class: [o.v, o.d && 'dempet', o.midt && 'midt', o.kl].filter(Boolean).join(' '), 'data-les': o.id, style: o.farge ? { color: o.farge } : null, ...o.a }, t); }
export const Tittel = (t, s = 'tittel3', o = {}) => T(t, s, { v: 'fet', tag: s === 'stor' || s === 'tittel' ? 'h1' : 'h2', ...o });

// ---------- Ordet som leses, markeres der det står
let merket = [];
Opplesing.lytt(o => {
  const alle = o.aktiv ? [...(Nav.stakk.at(-1)?.el ?? document).querySelectorAll('[data-les]')].filter(e => e.dataset.les === o.aktiv) : [];
  for (const e of merket) if (!alle.includes(e) && e.firstElementChild?.localName === 'mark') e.textContent = e.textContent;
  for (const e of alle) { const t = e.textContent; if (o.ord && o.ord[0] < t.length) { const [a, n] = o.ord; e.replaceChildren(t.slice(0, a), h('mark', t.slice(a, a + n)), t.slice(a + n)); } else if (e.querySelector('mark')) e.textContent = t; }
  merket = alle;
});
/** Kaller f hver gang opplesingen endrer seg, så lenge elementet er på siden. */
export function folg(e, f) { let inne = false; const av = Opplesing.lytt(o => { if (e.isConnected) { inne = true; f(o); } else if (inne) av(); }); f(Opplesing); return e; }

// ---------- Knapper og flater
export const trykk = (kl, f, a, ...b) => h('button.trykk' + (kl ? '.' + kl : ''), { onclick: f, ...(a ?? {}) }, ...b);
export const Knapp = (t, f, o = {}) => trykk('hoved' + (o.dempet ? '.dempetk' : '') + (o.fare ? '.fare' : ''), f, { disabled: o.av, class: o.kl }, o.ikon && ikon(o.ikon, 20), h('span', t));
export const Tekstknapp = (t, f, o = {}) => trykk('tekstknapp.' + (o.s ?? 'litt'), f, { class: [o.v, o.d && 'dempet'].filter(Boolean).join(' ') }, o.ikon && ikon(o.ikon, 18), h('span', t));
export const Ikonknapp = (i, navn, f, kl = '') => trykk('ikonknapp' + kl, f, { 'aria-label': navn, title: navn }, ikon(i, 24));
export const Lukk = (f = () => Nav.lukk(), navn = L('Lukk')) => Ikonknapp('xmark', navn, f);
export const Pilknapp = (navn, f) => trykk('pilknapp', f, { 'aria-label': navn, title: navn }, ikon('arrow.left', 24));
export const Pille = (t, pa, f) => trykk('pille', f, { 'aria-pressed': String(!!pa) }, t);
export const Flate = (...b) => h('div.flate', ...b);
export const Rad = (...b) => h('div.rad', ...b);
export const Kol = (...b) => h('div.kol', ...b);
export const Strek = () => h('div.strek');
export const Pil = () => ikon('chevron.right', 20, 'var(--dempet)');
export const Ikonrute = n => h('span.ikonrute', ikon(n, 24));
/** Kort du kan trykke på, med overskrift, tekst og pil. */
export const Lenkekort = (foran, t, u, f, bak = Pil()) => trykk('flate.lenke', f, null, foran, h('span.kol.fyll', T(t, 'over', { v: 'halv', tag: 'span' }), u && T(u, 'under', { d: 1, tag: 'span' })), bak);
export const Bokknapp = (t, u, f) => Lenkekort(h('span.rundt', ikon('book', 24)), t, u, f);
export function Lytt(...d) {
  d = d.length === 1 && Array.isArray(d[0]?.[0]) ? d[0] : d; const b = trykk('lytt', () => mine() ? Opplesing.stopp() : Opplesing.les(d)); let var1 = null; const mine = () => Opplesing.aktiv && Opplesing.deler?.length === d.length && Opplesing.deler.every((x, i) => x[0] === d[i][0] && x[1] === d[i][1]);
  return folg(b, () => { const m = !!mine(); if (m === var1) return; var1 = m; b.replaceChildren(ikon(m ? 'stop' : 'speaker.wave.2', 22)); b.setAttribute('aria-label', m ? L('Stopp opplesing') : L('Les opp')); });
}
export const Stolpe = (andel, svak) => h('div.stolpe', { role: 'img', 'aria-label': L('{} prosent ferdig', Math.floor(andel * 100)), class: svak ? 'svak' : '' }, h('i', { style: { width: `${andel > 0 ? Math.max(2, andel * 100) : 0}%` } }));
/** Fremgangen i en leksjon: skolebilen kjører mot målet. */
export function Veistolpe(andel = 0) { const bil = h('img', { src: media('spill/bil_bla.webp'), alt: '' }); const i = h('i'); const e = h('div.vei', { role: 'progressbar', 'aria-valuemin': 0, 'aria-valuemax': 100 }, i, h('b', ikon('checkmark', 14)), bil); e.sett = a => { a = Math.max(0, Math.min(1, a)); e.style.setProperty('--a', a); e.setAttribute('aria-valuenow', Math.round(a * 100)); e.setAttribute('aria-label', L('{} prosent ferdig', Math.floor(a * 100))); }; e.sett(andel); return e; }
export const Bryter = (t, pa, f) => h('label.bryter', h('span.fyll', T(t)), h('input', { type: 'checkbox', role: 'switch', checked: pa, onchange: e => f(e.target.checked) }), h('i'));
export function Glider(v, [a, b], steg, navn, f, vis = x => x) { const e = h('input.glider', { type: 'range', min: a, max: b, step: steg, 'aria-label': navn }); const s = () => { e.style.setProperty('--v', `${(e.value - a) / (e.max - a) * 100}%`); e.setAttribute('aria-valuetext', vis(+e.value)); }; e.value = v; s(); e.sett = x => { e.value = x; s(); }; e.addEventListener('input', () => { s(); f(+e.value); }); return e; }
export const Felt = (navn, v, f, o = {}) => h('label.felt', o.ikon && ikon(o.ikon, 24, 'var(--gronn)'), h('input', { type: o.type ?? 'text', value: v, placeholder: navn, 'aria-label': navn, autocomplete: 'off', inputmode: o.inn, maxlength: 60, oninput: e => f(e.target.value) }));
export function Sok(navn, v, f) { const i = h('input', { type: 'search', placeholder: navn, 'aria-label': navn, value: v, autocomplete: 'off', oninput: () => { x.hidden = !i.value; f(i.value); } }); const x = Ikonknapp('xmark.circle', L('Tøm søket'), () => { i.value = ''; x.hidden = true; f(''); i.focus(); }); x.hidden = !v; return h('div.sok', ikon('magnifyingglass', 24, 'var(--dempet)'), i, x); }

// ---------- Bilder
export const Bilde = (fil, alt = '', kl = '') => h('img' + kl, { src: media(fil), alt, loading: kl === '.skilt' ? 'lazy' : 'eager', decoding: 'async', draggable: 'false' });
export const Foto = (id, alt = '') => Bilde(Bilder.bilde(id), alt);
export const Skilt = (id, navn = '') => Bilde(Bilder.skilt(id), navn, '.skilt');
export const Bildekort = (bilde, t, u, f, o = {}) => trykk('bildekort', f, { 'aria-label': [t, u, o.merke, o.last && L('låst')].filter(Boolean).join('. ') }, h('span.topp', Foto(bilde), o.last && h('span.las', ikon('lock', 16)), o.merke && h('span.merke', o.merke)), h('span.bunn', T(t, 'over', { v: 'halv', tag: 'span' }), u && T(u, 'note', { d: 1, tag: 'span' })));
export const Rutenett = (...k) => h('div.rute' + (k.flat().filter(Boolean).length % 4 === 0 ? '.fire' : ''), ...k);
const film = (fil, a) => { const v = h('video', { playsinline: true, muted: true, preload: 'auto', 'disablepictureinpicture': true, tabindex: -1, ...a }); v.muted = true; v.src = media(fil); return v; };
const spill = v => v.play().catch(() => {});
/** Kaller f(synlig) når elementet kommer inn på eller går ut av skjermen, og når fanen skjules. */
export function sett(e, f, del = .1) { let s = false; const io = new IntersectionObserver(x => { s = x.at(-1).isIntersecting; f(s && !skjult()); }, { threshold: del }); io.observe(e); const n = () => { if (!e.isConnected && !s) return ['visibilitychange', 'dekket'].forEach(x => document.removeEventListener(x, n)); f(s && !skjult()); }; ['visibilitychange', 'dekket'].forEach(x => document.addEventListener(x, n)); return e; }
/** Et bilde som lever: en av filmene våre i løkke, eller en langsom bevegelse i bildet når det ikke finnes film. */
export function Levende(bilde, id) {
  const e = h('div.levende', h('img', { src: media(Bilder.bilde(bilde)), alt: '' })); const fil = id && Bilder.film(id); if (!Lesing.bevegelse) return e; if (!fil || !finnes(fil)) { e.classList.add('naer'); return e; }
  const v = film(fil); e.append(v); v.addEventListener('playing', () => v.classList.add('klar')); v.addEventListener('ended', () => { v.classList.remove('klar'); setTimeout(() => { v.currentTime = 0; if (e.isConnected) spill(v); }, 650); });
  return sett(e, p => p ? spill(v) : v.pause());
}
export const MediaVis = (m, spiller = true, kl = '') => m.type === 'skilt' ? h('div.skiltflate.media' + kl, Skilt(m.id, L('Trafikkskilt'))) : m.type === 'film' ? Film(m.id, spiller) : m.type === 'bilde' ? h('div.media.foto' + kl, Foto(m.id, L('Bilde av trafikksituasjonen'))) : h('div.ikonstor', ikon(m.id, 40));
/** Film av en trafikksituasjon. Uten lyd, og med knapp for å se den en gang til. */
export function Film(id, spiller = true, nar) {
  const e = h('div.media.film', { role: 'img', 'aria-label': L('Bilde av en trafikksituasjon') }, h('img', { src: media(Bilder.still(id)), alt: '' })); if (!spiller || !finnes(Bilder.film(id))) return e;
  const v = film(Bilder.film(id)); let ferdig = false; const igjen = trykk('seigjen', () => { ferdig = false; igjen.hidden = true; v.currentTime = 0; spill(v); }, null, ikon('arrow.counterclockwise', 18), L('Se igjen')); igjen.hidden = true; e.append(v, igjen);
  v.addEventListener('playing', () => v.classList.add('klar')); v.addEventListener('ended', () => { ferdig = true; igjen.hidden = false; }); return sett(e, p => p && !ferdig ? spill(v) : v.pause(), nar);
}
/** Læreren som sier noe. Filmen er uten lyd og følger opplesingen, så munn og stemme passer sammen. */
export function Laererfilm(tekst, id, kap, stille = 'l_pek', kl = '') {
  const e = trykk('laererfilm' + kl, () => snakker() ? Opplesing.stopp() : Opplesing.les([[id, tekst]]), { 'aria-label': L('Læreren sier: {}', tekst) }); let k = null, v = null, sist = null, start = .35; const snakker = () => Opplesing.spiller && Opplesing.nokkel === k && k;
  const slutt = () => { if (v.duration) v.currentTime = Math.max(0, v.duration - .06); };
  nokkel([tekst]).then(n => { k = n; const fil = `laerer/${k}.mp4`; if (!finnes(fil)) { e.replaceWith(stille.startsWith('s_') ? h('div.laererfilm' + kl, Foto(stille)) : Motiv(stille, kap, { hoyde: 230 })); return; }
    start = Lengder[k] ?? .35; v = film(fil); v.poster = media(`laerer/${k}.webp`); e.append(v); v.addEventListener('loadedmetadata', () => { if (!snakker()) slutt(); });
    const lytter = o => { if (!v.isConnected) return; const s = !!snakker(); if (s && s !== sist) { v.currentTime = o.tid + start; v.playbackRate = Lesing.bokfart; spill(v); } else if (!s && o.nokkel === k) v.pause(); else if (!s && sist === null) slutt(); sist = s; };
    lytter.tikk = () => { if (snakker() && v.readyState > 2 && Math.abs(v.currentTime - Opplesing.tid - start) > .16 && !v.seeking) { v.currentTime = Opplesing.tid + start; if (v.paused) spill(v); } };
    const av = Opplesing.lytt(lytter); sett(e, () => { if (!e.isConnected) av(); }); lytter(Opplesing); });
  return e;
}
const BARN = new Set(['p_barn', 'p_guttbriller', 'p_jentestripe', 'p_rullestol']);
/** Et motiv på farget bunn: folk og lærer klippes i livet, kjøretøy står på bakken, steder fyller hele flaten. */
export function Motiv(fig, kap, o = {}) {
  const y = o.hoyde ?? 210; const liten = y < 100; const e = h('div.motiv' + (liten ? '.liten' : ''), { style: { '--tone': Preg.tone(kap), '--h': y + 'px' }, class: o.kl });
  if (fig.startsWith('s_')) e.append(Foto(fig)); else e.append(h('div.figurer', { class: o.ikon ? 'medikon' : '' }, fig.split('+').map(d => d[0] === '@' ? h('div.fs', Skilt(d.slice(1))) : d.startsWith('k_') ? h('div.fk', Foto(d)) : h('div.fp', { style: { '--s': d.startsWith('l_') ? 1.12 : BARN.has(d) ? 1.25 : 1.6 } }, Foto(d)))));
  if (o.ikon) e.append(h('span.motivikon', ikon(o.ikon, 38))); return e;
}
/** Et bilde fra vår egen verden til hvert tema, i samme rekkefølge som TEMA. */
const TEMABILDE = ['s_t_sving', 's_gangfelt_b', 's_t_politi_bak', 's_t_dekk', 's_t_politi_dirigerer', 's_t_skiltrad', 's_vikeplikt_c'];
export const Temabilde = t => Motiv(typeof t === 'string' ? t : TEMABILDE[t.nr], 'start', { hoyde: 68, kl: 'temabilde' });
/** Læreren ved siden av noe hun sier. */
export const Laererlinje = (positur, bra, ...b) => h('div.laererlinje' + (bra ? '.bra' : ''), h('div.kol.fyll', ...b), Foto(positur));
export const Laererrundt = p => h('div.laererrundt' + (p === 'l_forklar' ? '.forklar' : ''), Foto(p));
export function Resultathode(riktige, antall, t, u, bra) { const a = Math.max(.002, Math.min(1, riktige / Math.max(1, antall))); const c = 2 * Math.PI * 47; const f = bra ? 'var(--gronn)' : 'var(--oransje)';
  return Laererlinje(bra ? 'l_begge' : 'l_forklar', bra, h('div.ring', svg('svg', { viewBox: '0 0 104 104', 'aria-hidden': 'true' }, svg('circle', { cx: 52, cy: 52, r: 47, fill: 'none', stroke: 'var(--flate)', 'stroke-width': 10 }), svg('circle', { cx: 52, cy: 52, r: 47, fill: 'none', stroke: f, 'stroke-width': 10, 'stroke-linecap': 'round', 'stroke-dasharray': `${c * a} ${c}`, transform: 'rotate(-90 52 52)' })), h('div', T(String(riktige), 'tittel', { v: 'fet' }), T(L('av {}', antall), 'liten', { d: 1 }))), Tittel(t, 'tittel'), T(u)); }

/** Skiltet som en ekte plate på en stolpe. Dra for å snu det. */
export function Skilt3D(id) {
  const c = h('canvas.skilt3d', { role: 'img', 'aria-label': L('Skiltet i 3D') }); const b = new Image(); b.src = media(Bilder.skilt(id)); const g = c.getContext('2d'); const form = Skiltform[id] ?? { o: [[[-1, -1], [1, -1], [1, 1], [-1, 1]]], s: [] }; let dratt = null, siste = null, fra = null, synlig = true; const t0 = performance.now();
  const gra = l => { const x = Math.max(0, Math.min(255, Math.round(l * 255))); return `rgb(${x},${Math.min(255, Math.round(l * 257))},${Math.min(255, Math.round(l * 260))})`; };
  function tegn() {
    const d = devicePixelRatio || 1; const W = c.clientWidth, H = c.clientHeight; if (!W || !b.naturalWidth) return; if (c.width !== Math.round(W * d)) { c.width = Math.round(W * d); c.height = Math.round(H * d); } g.setTransform(d, 0, 0, d, 0, 0); g.clearRect(0, 0, W, H);
    const v = dratt ?? (Lesing.bevegelse ? -.38 * Math.cos((performance.now() - t0) / 2600 * Math.PI) : -.35); siste = v; const e = H / 2.7, a = b.naturalWidth / b.naturalHeight, w = a > 1 ? 1 : a, hh = a > 1 ? 1 / a : 1, co = Math.cos(v), si = Math.sin(v), cx = W / 2, cy = H * .45, foran = co >= 0; const x = (p, z) => cx + (p * co + z * si) * e;
    const stenger = () => form.s.forEach(q => { const t = cy - q[1] * hh * e, r = Math.min(.06, q[2] * w) * e, mx = x(q[0] * w, -.1); const gr = g.createLinearGradient(mx - r, 0, mx + r, 0); gr.addColorStop(0, gra(.45)); gr.addColorStop(.5, gra(.78)); gr.addColorStop(1, gra(.5)); g.fillStyle = gr; g.fillRect(mx - r, t, 2 * r, H - t); });
    const plate = (z, l) => { g.fillStyle = gra(l); form.o.forEach(p => { g.beginPath(); p.forEach((q, i) => g[i ? 'lineTo' : 'moveTo'](x(q[0] * w, z), cy - q[1] * hh * e)); g.closePath(); g.fill(); }); };
    if (foran) stenger(); for (let i = 0; i <= 6; i++) { const z = .03 * (2 * i / 6 - 1); plate(foran ? z : -z, i === 6 && !foran ? .55 + .15 * Math.abs(co) : .42); }
    if (foran) { g.save(); const ox = cx + .031 * si * e; g.translate(ox, cy); g.scale(Math.max(co, .001), 1); g.filter = `brightness(${.8 + .2 * Math.cos(v + .45)})`; g.imageSmoothingQuality = 'high'; g.drawImage(b, -w * e, -hh * e, 2 * w * e, 2 * hh * e); g.restore(); } else stenger();
  }
  const lokke = () => { if (!c.isConnected) return; if (synlig) tegn(); if (Lesing.bevegelse && dratt === null) requestAnimationFrame(lokke); };
  b.onload = () => requestAnimationFrame(lokke); addEventListener('resize', function r() { c.isConnected ? tegn() : removeEventListener('resize', r); });
  c.addEventListener('pointerdown', e => { fra = [e.clientX, siste ?? 0]; c.setPointerCapture(e.pointerId); }); c.addEventListener('pointermove', e => { if (fra) { dratt = fra[1] + (e.clientX - fra[0]) * .012; tegn(); } }); c.addEventListener('pointerup', () => fra = null); c.addEventListener('pointercancel', () => fra = null); return c;
}

// ---------- Tegnes en side på nytt, skal den som bruker tastatur, bli stående på samme knapp.
const kanFa = e => [...e.querySelectorAll('button,a[href],input,textarea,select,[tabindex="0"]')];
/** Hvor er vi? Nummeret på knappen i hver av boksene rundt den. */
function plassen(e) { const u = []; for (let b = e?.parentElement; b && b !== document.body && b.id !== 'lag' && b.id !== 'skall' && b.id !== 'rot'; b = b.parentElement) u.push([b, kanFa(b).indexOf(e)]); return u; }
function tilbakeTil(p) { const x = p?.find(([b]) => b.isConnected); if (!x) return; const a = kanFa(x[0]); a[Math.min(Math.max(0, x[1]), a.length - 1)]?.focus({ preventScroll: true }); }
let her = null; document.addEventListener('focusin', e => { her = e.target.matches('section.side') ? null : { e: e.target, p: plassen(e.target) }; });
new MutationObserver(() => { if (!her || her.e.isConnected || document.activeElement !== document.body) return; const p = her.p; her = null; tilbakeTil(p); }).observe(document.body, { childList: true, subtree: true });

// ---------- Sider oppå hverandre. Tilbake i nettleseren lukker den øverste.
let versjon = 0; const endre0 = Fremgang.endre; Fremgang.endre = function (f) { versjon++; endre0.call(this, f); }; export const ny = () => versjon++;
const lag = () => document.getElementById('lag');
export const Nav = {
  stakk: [], rot: null, venter: false,
  /** Full side som glir opp nedenfra: leksjoner, prøver, spill. */
  opp(f) { return this.legg(f, 'opp'); },
  /** Side som glir inn fra høyre, med tilbakepil. Tegnes på nytt når noe er endret oppå den. */
  inn(f) { return this.legg(f, 'inn'); },
  legg(f, slag) {
    const s = { slag, el: h('section.side.' + slag, { tabindex: -1 }), tilbake: null, rydd: [], versjon, fokus: document.activeElement, plass: plassen(document.activeElement) }; s.tegn = () => { const y = s.el.querySelector('.rull')?.scrollTop ?? 0; s.versjon = versjon; s.el.replaceChildren(...[f(s)].flat().filter(Boolean)); const r = s.el.querySelector('.rull'); if (r && y) r.scrollTop = y; };
    Opplesing.stopp(); this.stakk.push(s); s.tegn(); lag().append(s.el); if (Lesing.bevegelse) s.el.classList.add('inngang'); this.ro(); s.el.focus({ preventScroll: true }); this.synk(); return s;
  },
  lukk() {
    const s = this.stakk.pop(); if (!s) return; Opplesing.stopp(); s.rydd.forEach(f => f()); const u = this.stakk.at(-1); if (u) { if (u.slag === 'inn' && u.versjon !== versjon) u.tegn(); u.vis?.(); } else this.rot?.oppfrisk(); this.ro();
    if (Lesing.bevegelse) { s.el.inert = true; s.el.classList.remove('inngang'); s.el.classList.add('utgang'); setTimeout(() => s.el.remove(), 240); } else s.el.remove(); her = null; if (s.fokus?.isConnected) s.fokus.focus({ preventScroll: true }); else tilbakeTil(s.plass); this.synk();
  },
  tom() { Opplesing.stopp(); for (const s of this.stakk) { s.rydd.forEach(f => f()); s.el.remove(); } this.stakk = []; this.ro(); this.synk(); },
  ro() { const n = this.stakk.length; document.getElementById('skall').inert = n > 0 && !(n === this.stakk.filter(s => s.slag === 'inn').length && matchMedia('(min-width:900px)').matches); document.getElementById('rot').inert = n > 0; this.stakk.forEach((s, i) => s.el.inert = i < n - 1); },
  get dybde() { return this.stakk.length + (this.rot?.fane ? 1 : 0); },
  synk() { if (this.venter) return; const d = history.state?.d ?? 0; const m = this.dybde; if (m > d) for (let i = d + 1; i <= m; i++) history.pushState({ d: i }, ''); else if (m < d) { this.venter = true; history.go(m - d); } },
};
addEventListener('popstate', () => {
  if (Nav.venter) { Nav.venter = false; return Nav.synk(); } const d = history.state?.d ?? 0; if (d >= Nav.dybde) return Nav.synk();
  const dlg = document.querySelector('dialog[open]'); const s = Nav.stakk.at(-1); if (dlg) dlg.close(); else if (s) (s.tilbake ?? (() => Nav.lukk()))(); else Nav.rot?.velg(0); Nav.synk();
});
addEventListener('keydown', e => { if (e.key !== 'Escape' || document.querySelector('dialog[open]')) return; const s = Nav.stakk.at(-1); if (s) { e.preventDefault(); (s.tilbake ?? (() => Nav.lukk()))(); } });

/** Vanlig side med tittel øverst. */
export const Rulleside = (t, b, o = {}) => h('div.helside', h('header.linje', o.ferdig ? Lukk() : Ikonknapp('arrow.left', L('Tilbake'), () => Nav.lukk()), T(t, 'over', { v: 'halv', tag: 'h1', midt: 1, kl: 'fyll' }), h('span.motvekt')), h('div.rull', h('div.innhold', { class: o.kl ?? '' }, b)));
export const Topp = (t, bilde, film, lav, o = {}) => h('div.toppbilde' + (lav ? '.lav' : ''), Levende(bilde, film), h('div.slor'), T(t, 'stor', { v: 'fet', tag: 'h1' }), o.mer);
/** Side med stort bilde helt opp i toppen. Det første kortet ligger litt inn over bildet. */
export const Toppside = (t, bilde, o, ...b) => [h('div.rull', Topp(t, bilde, o.film, o.lav), h('div.innhold.over-bilde', { class: o.kl ?? '' }, b)), o.tilbake && h('div.tilbakeknapp', Ikonknapp('arrow.left', L('Tilbake'), () => Nav.lukk()))];
/** Fast bunn med knapper under innholdet. */
export const Bunn = (...b) => h('footer.bunnlinje', h('div', ...b));

// ---------- Spørsmål til brukeren
export function Spor(t, tekst, ...k) { const d = h('dialog.spor', { 'aria-label': t, onclick: e => { if (e.target === d) d.close(); }, onclose: () => d.remove() }, h('div.kol.g12', Tittel(t), tekst && T(tekst, 'litt', { d: 1 }), k.filter(Boolean).map(x => Knapp(x.t, () => { d.close(); x.h?.(); }, x)))); document.body.append(d); d.showModal(); return d; }
let toast; export function si(t) { toast?.remove(); toast = h('div.beskjed', { role: 'status' }, t); document.body.append(toast); setTimeout(((x) => () => x.remove())(toast), 4200); }
Opplesing.settFeil(() => si(L('Fikk ikke hentet lyden. Sjekk at du er på nett.')));
export const lenke = (t, u, o = {}) => h('a.tekstknapp.trykk.' + (o.s ?? 'note'), { href: u, target: '_blank', rel: 'noopener', class: o.v ?? 'halv', onclick: () => Opplesing.stopp() }, h('span', t), o.ikon !== false && ikon('arrow.up.right', 15));
export { L, dunk };
