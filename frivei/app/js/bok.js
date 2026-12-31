// Boka, ordlista og alle skiltene.
import { L, Sprak, Lesing, Innhold, Ekstra, Preg, Bilder, Tilgang, finnes, media, valg } from './kjerne.js';
import { Opplesing } from './lyd.js';
import { h, T, Tittel, trykk, Knapp, Tekstknapp, Ikonknapp, Lukk, Flate, Rad, Kol, Pil, ikon, Lytt, Skilt, Skilt3D, Bilde, Film, Foto, Motiv, Toppside, Bokknapp, Lenkekort, Sok, Pille, Glider, Nav, Spor, folg, sett } from './ui.js';
import { Leseknapp } from './veien.js';
import { apneBetaling } from './start.js';

const har = (s, ord) => s.toLowerCase().includes(ord);
/** Omtrent hvor lenge det tar å høre det, regnet ut fra antall ord. */
const tid = l => { const m = Math.max(1, Math.round(l.flatMap(x => x.bok).reduce((n, b) => n + (b.ord ?? (b.tekst ? b.tekst.split(' ').filter(Boolean).length : 0)), 0) / 145)); return `${m} ${m === 1 ? L('minutt') : L('minutter')}`; };
/** Åpner hele den delen av boka du har tilgang til, så den kan leses og høres sammenhengende. */
function apne(k, l, spill) { if (!Tilgang.apent(k)) return apneBetaling(); const alt = Innhold.kapitler.filter(Tilgang.apent).flatMap(x => x.leksjoner); Nav.opp(s => Bokside(s, alt, (l ?? k.leksjoner.find(x => x.bok.length))?.id, spill)); }

/** Samme utseende som kapitlene under. */
const Oppslag = (bilde, t, u, f) => trykk('radkort', f, null, Motiv(bilde, 'skilt', { hoyde: 76 }), h('span.kol.fyll', T(t, 'over', { v: 'halv' }), T(u, 'under', { d: 1 })), ikon('chevron.right', 20, 'var(--dempet)'));
export function Bokfane() {
  const ks = Innhold.kapitler.filter(k => k.leksjoner.some(l => l.bok.length)); const alle = ks.flatMap(k => k.leksjoner).filter(l => l.bok.length); const slapp = alle.find(l => l.id === valg.les('bokplass', '')); const l = slapp ?? alle[0];
  const treff = h('div.kol.g10'), kort = h('div'), resten = h('div.kol.g22'); treff.hidden = true;
  const sok = v => { const ord = v.trim().toLowerCase(); const pa = ord.length > 1; kort.hidden = resten.hidden = pa; treff.hidden = !pa; if (pa) treff.replaceChildren(...Treff(ord)); };
  kort.append(h('div.kort', T(slapp ? L('Fortsett der du slapp') : L('Hele boka, til å lese eller høre'), 'under', { v: 'halv', d: 1 }), Tittel(l.tittel, 'tittel', { tag: 'h2' }), T(`${l.kap.tittel}, ${tid([l])}`, 'under', { d: 1 }), h('div.rad', { style: { 'margin-top': '10px' } }, Knapp(L('Les'), () => apne(l.kap, l), { dempet: true, ikon: 'book' }), Knapp(L('Lytt'), () => apne(l.kap, l, true), { ikon: 'headphones' }))));
  resten.append(h('div.liste', Oppslag('s_bok_skilt', L('Alle skilt'), L('{} skilt, og hva du skal gjøre', Innhold.skilt.size), () => apneSkilt()), Oppslag('s_bok_ord', L('Ordliste'), L('{} vanskelige ord, forklart enkelt', Ekstra.ordliste.length), () => Nav.inn(Ordliste))),
    h('div.kol.g10', Tittel(L('Innhold'), 'tittel2'), h('div.liste.tre', ks.map((k, i) => { const d = k.leksjoner.filter(x => x.bok.length); const apen = Tilgang.apent(k); return trykk('radkort', () => apne(k), { 'aria-label': L('Kapittel {}. {}, {} deler, {}{}', i + 1, k.tittel, d.length, tid(d), apen ? '' : L(', låst')) }, Motiv(Preg.figur(k.id), k.id, { hoyde: 76 }), h('span.kol.fyll', T(`${i + 1}. ${k.tittel}`, 'over', { v: 'halv' }), T(L('{} deler, {}', d.length, tid(d)), 'under', { d: 1 })), ikon(apen ? 'chevron.right' : 'lock', 20, 'var(--dempet)')); }))));
  return Toppside(L('Boka'), 's_hus', { kl: 'g22' }, kort, Sok(L('Søk i boka'), '', sok), treff, resten);
}
/** Treff i titlene først, så i teksten. Trykk åpner boka på riktig sted. */
function Treff(ord) {
  const alle = Innhold.alleLeksjoner.filter(l => l.bok.length); const t = alle.filter(l => har(l.tittel, ord)); const l = [...t, ...alle.filter(x => !t.includes(x) && x.bok.some(b => har(b.tekst ?? '', ord)))].slice(0, 30); const n = [...Innhold.skilt.values()].filter(s => har(s.navn + ' ' + s.betyr, ord)).length; const o = Ekstra.ordliste.filter(x => har(x.navn, ord)).slice(0, 3);
  const r = [...o.map(Ordrad), n > 0 && Lenkekort(null, L('Skilt'), n === 1 ? L('Ett skilt passer til søket') : L('{} skilt passer til søket', n), () => apneSkilt(ord)), ...l.map(x => Lenkekort(null, x.tittel, x.kap.tittel, () => apne(x.kap, x), ikon(Tilgang.apent(x.kap) ? 'chevron.right' : 'lock', 20, 'var(--dempet)')))].filter(Boolean); return r.length ? r : [T(L('Fant ingenting. Prøv et annet ord.'), 'brodd', { d: 1 })];
}
/** Ord fra prøven med en enkel forklaring. Alt kan høres, og knappen åpner stedet i boka. */
export function Ordliste() { const liste = h('div.liste'); const vis = v => { const s = v.trim().toLowerCase(); const l = Ekstra.ordliste.filter(o => !s || har(o.navn + ' ' + o.betyr, s)); liste.replaceChildren(...(l.length ? l.map(Ordrad) : [T(L('Fant ingenting. Prøv et annet ord.'), 'brodd', { d: 1 })])); }; vis(''); return Toppside(L('Ordliste'), 's_t_utsikt', { lav: true, tilbake: true, kl: 'g12' }, Sok(L('Søk etter ord'), '', vis), liste); }
function Ordrad(o) { const a = `ord-${o.id}-n`, b = `ord-${o.id}-b`; const l = Innhold.leksjon.get(o.leksjon); return h('div.flate', h('div.rad.topp', h('div.kol.fyll.g4', Tittel(o.navn, 'tittel3', { id: a }), T(o.betyr, 'brodd', { id: b })), Lytt([a, o.navn], [b, o.betyr])), l && trykk('tekstknapp.under', () => apne(l.kap, l), { class: 'halv', 'aria-label': `${L('Les mer i boka')}: ${l.tittel}` }, ikon('book', 20), h('span', L('Les mer i boka')))); }

const deler = l => [['bok-t', l.tittel], ...l.bok.flatMap((b, n) => [...(b.type === 'husk' ? [['bok-h', L('Husk dette.')]] : []), ...(b.tekst ? [['bok-' + n, b.tekst]] : [])])];
/** Boka: lengre tekst til leksjonene, med bilder og skilt. Kan leses eller høres. */
export function Bokside(s, leksjoner, fra, spill) {
  const ls = leksjoner.filter(l => l.bok.length); let nr = Math.max(0, ls.findIndex(l => l.id === fra)); const rull = h('div.rull', { tabindex: 0 }); const lyd = h('div'); let forrige = null; const topp = h('span', { style: { display: 'contents' } });
  const neste = () => { if (nr + 1 < ls.length) bytt(nr + 1, true); }; const lytt = () => { const l = ls[nr]; Opplesing.les(deler(l), { bok: true, tittel: l.tittel }); Opplesing.narFerdig = neste; };
  function bytt(n, les) { Opplesing.stopp(); nr = n; tegn(); if (les) lytt(); }
  function tegn() {
    const l = ls[nr]; const k = l.kap; valg.sett('bokplass', l.id); const her = ls.map((x, i) => [x, i]).filter(([x]) => x.kap === k); const b = l.bokbilde ?? 'l_forklar'; forrige = null;
    topp.replaceChildren(...(her.length > 1 ? [Ikonknapp('list.bullet', L('Innhold'), () => Spor(L('Innhold'), null, ...her.map(([x, i]) => ({ t: x.tittel, dempet: i !== nr, h: () => bytt(i, false) }))), '.rund')] : []));
    rull.replaceChildren(h('div', { style: { 'max-width': '672px', margin: '0 auto', padding: '0 16px' } }, b[0] === '@' ? h('div.boktopp', { style: { '--tone': Preg.tone(k.id) } }, b.split('+').map(x => Skilt(x.slice(1)))) : Motiv(b, k.id, { hoyde: innerWidth >= 900 ? 340 : 250 })),
      h('article.boktekst', h('div.kol.g6', T(her.length > 1 ? L('{}, del {} av {}', k.tittel, her.findIndex(x => x[1] === nr) + 1, her.length) : k.tittel, 'under', { v: 'halv', d: 1 }), Tittel(l.tittel, 'stor', { id: 'bok-t' })), l.bok.map(Bokdel), nr + 1 < ls.length && Lenkekort(null, ls[nr + 1].tittel, L('Neste del'), () => bytt(nr + 1, Opplesing.spiller), ikon('arrow.right', 24, 'var(--gronn)')))); rull.scrollTop = 0;
    lyd.replaceChildren(Lydlinje(lytt));
  }
  folg(rull, o => { if (!o.bok || !o.aktiv || o.aktiv === forrige) return; forrige = o.aktiv; const e = rull.querySelector(`[data-les="${o.aktiv}"]`); if (e) rull.scrollTo({ top: o.aktiv === 'bok-t' ? 0 : Math.max(0, e.getBoundingClientRect().top - rull.getBoundingClientRect().top + rull.scrollTop - rull.clientHeight / 3), behavior: Lesing.bevegelse ? 'smooth' : 'auto' }); });
  s.rydd.push(() => { Opplesing.narFerdig = null; }); tegn(); if (spill) setTimeout(lytt); return [h('header.leselinje', { style: { padding: 'calc(env(safe-area-inset-top) + 10px) 16px 10px' } }, Ikonknapp('xmark', L('Lukk'), () => Nav.lukk(), '.rund'), h('span.fyll'), topp, h('span', { style: { background: 'var(--flate)', 'border-radius': '50%' } }, Leseknapp())), rull, lyd];
}
function Bokdel(b, n) {
  if (b.type === 'skilt') { const s = b.skilt.map(x => Innhold.skilt.get(x)).filter(Boolean); const k = s.length === 1 ? 1 : s.length === 2 || s.length === 4 ? 2 : 3; return h('div.skiltflate.bokskilt' + (k === 1 ? '.en' : ''), { style: { 'grid-template-columns': `repeat(${k},minmax(0,1fr))` } }, s.map(x => h('div', Skilt(x.id), T(x.navn, 'note', { v: 'halv', midt: 1 })))); }
  if (b.type === 'bilde') { const id = b.bilde ?? ''; return finnes(Bilder.film(id)) ? Film(id, !Lesing.rolig, .6) : h('div.bokbilde', Bilde(finnes(Bilder.still(id)) ? Bilder.still(id) : Bilder.bilde(id))); }
  if (b.type === 'eksempel') return h('div.eksempel', T(b.tekst, 'brodd', { id: 'bok-' + n })); if (b.type === 'husk') return h('div.huskboks', T(L('Husk dette'), 'over', { v: 'halv' }), T(b.tekst, 'tittel3', { v: 'halv', id: 'bok-' + n }));
  return T(b.tekst ?? '', n ? 'brodd' : 'tittel3', { id: 'bok-' + n, tag: 'p' });
}
/** Spilleren nederst: spill, hopp og fart. */
function Lydlinje(lytt) {
  const klokke = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`; const navn = x => (x === 1 ? '1' : x.toFixed(1).replace('.', Sprak.en ? '.' : ',')) + 'x'; const e = h('div'); let form = '', gl, a, b;
  const hopp = (i, t, s) => trykk('hopp', () => Opplesing.hopp(s), { 'aria-label': t }, ikon(i, 26), '15'); const sted = () => { if (gl) { gl.max = Math.max(1, Opplesing.lengde); if (!gl.matches(':active')) gl.sett(Opplesing.tid); a.textContent = klokke(Opplesing.tid); b.textContent = klokke(Opplesing.lengde); } };
  const f = o => { const igang = !!o.nokkel || (o.laster && o.bok); const ny = [igang, o.spiller, !!o.aktiv, Lesing.bokfart].join(); if (ny !== form) { form = ny; gl = null; const n = o.spiller ? L('Pause') : igang ? L('Fortsett') : o.aktiv ? L('Stopp') : L('Lytt');
      const spill = trykk('spillknapp', () => { if (o.nokkel) o.spiller ? o.pause() : o.fortsett(); else if (o.aktiv) o.stopp(); else lytt(); }, { 'aria-label': n }, ikon(o.spiller ? 'pause' : o.aktiv && !igang ? 'stop' : 'play', 28), !igang && h('span', n)); const fokus = e.contains(document.activeElement) && document.activeElement.className.includes('spillknapp');
      e.className = igang ? 'igang' : ''; e.replaceChildren(...(igang ? [gl = Glider(o.tid, [0, Math.max(1, o.lengde)], .1, L('Hvor i lydboka'), x => o.ga(x), klokke), Rad(a = T('', 'liten', { d: 1 }), h('span.fyll'), b = T('', 'liten', { d: 1 }))] : []), h('div.rad', { style: { gap: '14px' } }, igang && hopp('gobackward.15', L('15 sekunder tilbake'), -15), spill, igang && [hopp('goforward.15', L('15 sekunder fram'), 15), h('span.fyll')],
        trykk('fart', () => Spor(L('Fart'), null, ...[.8, 1, 1.2, 1.5].map(x => ({ t: navn(x), dempet: x !== Lesing.bokfart, h: () => Opplesing.fart(x) }))), { 'aria-label': `${L('Fart')}, ${navn(Lesing.bokfart)}` }, navn(Lesing.bokfart)))); if (fokus) spill.focus(); } sted(); };
  f.tikk = sted; const av = Opplesing.lytt(o => { e.isConnected ? f(o) : av(); }); const av2 = Opplesing.lytt(Object.assign(() => {}, { tikk: () => e.isConnected ? sted() : av2() })); f(Opplesing); return h('div.lydlinje', e);
}

// ---------- Alle skilt
export const apneSkilt = (sok = '') => Nav.inn(() => Skiltside(sok));
function Skiltside(start) {
  let gruppe = null, sok = start; const piller = h('div.piller.rulle'), liste = h('div.kol.g18');
  const vis = () => { const s = sok.trim().toLowerCase(); piller.hidden = !!s; piller.replaceChildren(...[[null, L('Alle')], ...Innhold.grupper.map(g => [g.id, g.tittel])].map(([id, t]) => Pille(t, gruppe === id, () => { gruppe = id; vis(); }))); const r = Innhold.grupper.map(g => [g, !s && gruppe && gruppe !== g.id ? [] : g.skilt.filter(x => !s || har(`${x.navn} ${x.betyr} ${x.nr}`, s))]).filter(x => x[1].length);
    liste.replaceChildren(...(r.length ? r.map(([g, u]) => h('section.kol.g12', h('div.kol.g4', Tittel(g.tittel, 'tittel2'), T(g.tekst, 'litt', { d: 1 })), h('div.skiltrute', u.map(x => trykk('skiltkort', () => Nav.opp(() => Skiltkort(x)), null, h('span.skiltflate', Skilt(x.id)), T(x.navn, 'note', { midt: 1, tag: 'span' })))))) : [T(L('Fant ingen skilt. Prøv et annet ord.'), 'brodd', { d: 1 })])); }; vis();
  return Toppside(L('Skilt'), 's_t_stopp_fri', { lav: true, tilbake: true }, Sok(L('Søk etter skilt'), sok, v => { sok = v; vis(); }), piller, liste);
}
export function Skiltkort(s) {
  const d = [['n', s.navn], ['b', s.betyr], ['g', s.gjor], ['t', s.tips]].filter(x => x[1]);
  return h('div.rull', h('header.leselinje', { style: { 'max-width': '640px' } }, Lukk(), T(L('Skilt {}', s.nr), 'under', { d: 1, kl: 'fyll' })), h('div.innhold.smal', { style: { gap: '14px', 'padding-top': '8px' } }, h('div.skiltflate', Skilt3D(s.id)), h('div.rad.topp', Tittel(s.navn, 'tittel', { id: 'n', kl: 'fyll' }), Lytt(d)), T(s.betyr, 'tittel3', { id: 'b' }), s.gjor && h('div.flate', T(L('Slik gjør du det'), 'over', { v: 'fet' }), T(s.gjor, 'brodd', { id: 'g' })), s.tips && h('div.forklaring', { style: { 'flex-direction': 'row', gap: '12px' } }, ikon('lightbulb', 24, 'var(--oransje)'), T(s.tips, 'brodd', { id: 't', kl: 'fyll' }))));
}
