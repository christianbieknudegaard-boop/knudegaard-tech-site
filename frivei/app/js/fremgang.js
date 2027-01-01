// «Min fremgang»: hva du bør øve mest på, hva du kan, dagene du har øvd, prøvene og kjøringen. Ingen rekke som ryker, og ingen skyld for pauser.
import { L, Fremgang, Innhold, Garanti, Ovedager, locale } from './kjerne.js';
import { h, svg, T, Tittel, trykk, Knapp, Pil, Temabilde, Lytt, Stolpe, Rulleside, Nav } from './ui.js';
import { ov, ovTema, nyProve, Provegraf } from './ov.js';

/** Én setning om hvor langt du er kommet. Står på forsiden og på «Min fremgang». */
export function langtKommet() { const a = Fremgang.klar;
  return Garanti.na(Fremgang.d.prover).ovd ? L('Du har bestått 10 prøver, og de 3 siste på rad. Du er godt forberedt.') : a < .08 ? L('Du er i gang. Ta én leksjon om gangen.') : a < .4 ? L('Du er godt i gang.') : a < .75 ? L('Du kan mye allerede. Fortsett å øve.') : L('Du nærmer deg. Prøv en hel prøve under Øv.'); }
export const apneFremgang = () => Nav.inn(Fremgangside);
/** En flate med overskrift og høyttaler. lest: det som leses etter overskriften. null: bare tall, ingenting å lese opp. */
const Kort = (tittel, lest, ...b) => h('div.flate.l18', { style: { gap: '12px' } }, h('div.rad', { style: { 'min-height': '46px' } }, Tittel(tittel, 'tittel3', { id: 'h' + tittel, kl: 'fyll' }), lest && Lytt(['h' + tittel, tittel], ...lest)), ...b);
const Temarad = x => h('span.rad.fyll.g14', Temabilde(x.tema), h('span.kol.fyll.g6', T(L(x.tema.navn), 'over', { v: 'halv', id: 't' + x.tema.nr, tag: 'span' }), h('span', { 'aria-hidden': 'true', style: { display: 'block' } }, Stolpe(x.rett / Math.max(1, x.svart), x.svak)), T(L('{} av {} riktige', x.rett, x.svart), 'under', { d: 1, tag: 'span' })));
const Tall = (n, t) => h('div', T(String(n), 'tittel2', { v: 'fet', farge: 'var(--gronn)' }), T(t, 'under', { d: 1 }));
/** Speedometeret: nåla går opp til så langt du er kommet. 240 grader, åpen nederst. */
function Speedometer(andel) {
  const a = Math.min(1, Math.max(0, andel)); const pa = (g, l) => { const v = g * Math.PI / 180; return [115 + Math.cos(v) * l, 115 + Math.sin(v) * l]; }; const bue = `M${pa(150, 106)}A106 106 0 1 1 ${pa(390, 106)}`; const o = { d: bue, fill: 'none', 'stroke-width': 14, 'stroke-linecap': 'round', pathLength: 100 };
  return h('div.speed', { role: 'img', 'aria-label': L('{} prosent ferdig', Math.floor(a * 100)), style: { '--a': a } }, svg('svg', { viewBox: '0 0 230 190', 'aria-hidden': 'true' }, svg('path', { ...o, stroke: 'var(--strekf)' }), a > 0 ? svg('path', { ...o, stroke: 'var(--gronn)', class: 'fyllt' }) : '',
    ...Array.from({ length: 11 }, (_, i) => { const [x1, y1] = pa(150 + 24 * i, 89), [x2, y2] = pa(150 + 24 * i, i % 5 ? 82 : 77); return svg('line', { x1, y1, x2, y2, stroke: 'var(--dempet)', 'stroke-opacity': .55, 'stroke-width': 2, 'stroke-linecap': 'round' }); }),
    svg('path', { d: 'M196 115L115 120L99 115L115 110Z', fill: 'var(--oransje)', class: 'nal' }), svg('circle', { cx: 115, cy: 115, r: 10, fill: 'var(--tekst)' })), h('b', `${Math.round(a * 100)} %`));
}
const navnene = l => l.map(x => ['t' + x.tema.nr, L(x.tema.navn)]);
function Uka() {
  const dager = Fremgang.d.dager ?? {}; const u = Ovedager.uke(dager); const d = u.filter(x => x.antall > 0).length, n = u.reduce((s, x) => s + x.antall, 0); const topp = Math.max(20, ...u.map(x => x.antall)); const rolig = L('Det er helt greit å ta pauser.');
  const t = !d ? (!Object.keys(dager).length ? L('Fra nå av ser du her hvilke dager du øver.') : L('Ingen dager ennå. Ta ti spørsmål når det passer deg.')) : n === 1 ? L('Du har øvd én dag og svart på ett spørsmål.') : d === 1 ? L('Du har øvd én dag og svart på {} spørsmål.', n) : L('Du har øvd {} dager og svart på {} spørsmål.', d, n);
  return Kort(L('De siste 7 dagene'), [...(!d ? [['uke', t]] : []), ['rolig', rolig]],
    d > 0 && h('div.uka', { 'aria-hidden': 'true' }, u.map((x, i) => h('div', x.antall > 0 && T(String(x.antall), 'note', { v: 'halv' }), h('i' + (x.antall ? '.b' : ''), { style: x.antall ? { height: `${Math.max(8, 84 * x.antall / topp)}px` } : {} }), T(new Date(x.dag).toLocaleDateString(locale(), { weekday: 'narrow' }), 'note', { v: i === 6 ? 'fet' : 'halv', d: i === 6 ? 0 : 1 })))),
    T(t, 'brodd', { id: 'uke' }), T(rolig, 'under', { id: 'rolig', d: 1 }));
}
function Fremgangside() {
  const p = Fremgang; const d = p.d; const [svake, sterke] = p.svakeOgSterke; const t = langtKommet(), a = p.klar, l = Innhold.alleLeksjoner; const pr = d.prover.slice(-12); const min = p.minutter;
  const o = svake.length ? L('Her bommer du oftest. Trykk på et tema for å øve.') : p.temasvar.length ? L('Du svarer godt på det du har øvd på. Fortsett slik.') : L('Svar på noen flere spørsmål, så ser du hva du bør øve mest på.'); const ingen = L('Du har ikke tatt en hel prøve ennå.');
  return Rulleside(L('Min fremgang'), [
    Kort(L('Så langt er du kommet'), [['langt', t]], Speedometer(a), T(t, 'over', { v: 'halv', id: 'langt', kl: 'midt' }), h('div.tallene', Tall(l.filter(x => p.gjort(x.id)).length, L('av {} leksjoner', l.length)), Tall(Object.values(d.husk).filter(x => x[0] >= 1).length, L('av {} spørsmål sitter', Innhold.antall)))),
    Kort(L('Øv mest på dette'), [['ovmest', o], ...navnene(svake)], T(o, 'brodd', { id: 'ovmest', d: 1 }), svake.map(x => trykk('rad.temaknapp', () => ovTema(x.tema), null, Temarad(x), Pil())), !svake.length && Knapp(L('Øv nå'), () => ov())),
    sterke.length > 0 && Kort(L('Dette kan du godt'), navnene(sterke), sterke.map(Temarad)),
    Uka(),
    Kort(L('Prøvene dine'), pr.length ? null : [['ingen', ingen]], T(!pr.length ? ingen : pr.length === 1 ? L('Du hadde {} av {} riktige på prøven.', pr[0].riktige, pr[0].antall) : L('Det beste er {} riktige. Snittet er {}.', Math.max(...pr.map(x => x.riktige)), Math.round(pr.reduce((s, x) => s + x.riktige, 0) / pr.length)), 'brodd', { id: 'ingen' }), pr.length >= 2 && Provegraf(pr, false), Knapp(L('Hel prøve'), nyProve, { dempet: true })),
    d.turer.length > 0 && Kort(L('Øvelseskjøring'), null, h('div.rad.g14', Temabilde('s_kjoretur'), h('div.kol.fyll.g4', T(d.turer.length === 1 ? L('Du har kjørt {} t og {} min på én tur.', Math.floor(min / 60), min % 60) : L('Du har kjørt {} t og {} min på {} turer.', Math.floor(min / 60), min % 60, d.turer.length)), p.km > 0 && T(L('Til sammen {} km.', p.km)))))]);
}
