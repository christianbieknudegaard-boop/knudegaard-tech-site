// Forsiden, kapitlene, leksjonene og planen.
import { L, Lesing, Fremgang, Innhold, Intro, Preg, Tilgang, Garanti, Plan, Bilder, kort, kildeTil, bland, dagstart, sammeDag, plussDager, Arg } from './kjerne.js';
import { Opplesing } from './lyd.js';
import { h, T, Tittel, trykk, Knapp, Tekstknapp, Lukk, Pilknapp, Ikonknapp, Flate, Rad, Kol, Pil, Ikonrute, ikon, Lytt, Stolpe, Veistolpe, Bildekort, Rutenett, Levende, Laererlinje, Laererrundt, Laererfilm, MediaVis, Motiv, Toppside, Rulleside, Bunn, Bokknapp, Nav, Spor, lenke, si, dunk } from './ui.js';
import { Bokside, apneSkilt } from './bok.js';
import { ov, nyProve } from './ov.js';
import { apneSpill } from './spill.js';
import { apneBetaling, apneGaranti, leseside, kontakt } from './start.js';

const hilsen = () => { const n = Lesing.navn.trim(); const t = new Date().getHours(); const g = t >= 5 && t < 10 ? L('God morgen') : t >= 10 && t < 17 ? L('Hei') : t >= 17 && t < 23 ? L('God kveld') : L('Hei, nattugle'); return n ? `${g === L('Hei, nattugle') ? L('Hei') : g}, ${n}` : g; };
/** Forsiden: neste leksjon øverst, så alle kapitlene. */
export function Veien() {
  const n = Fremgang.nesteLeksjon; const igang = n && n.id in Fremgang.d.plasser; const forst = !Fremgang.d.fullfort.length && !igang;
  return h('div.rull',
    h('div.hero', Levende('s_kjoretur', 'kjoretur'), h('div.slor'), h('div.kol', T('Fri vei', 'tittel3', { v: 'halv' }), Tittel(hilsen(), 'stor'))),
    h('div.veiinnhold',
      h('div.neste', n ? h('div.kort', Rad(Kol(T(forst ? L('Start her') : L('Fortsett der du slapp'), 'under', { v: 'halv', d: 1 }), Tittel(n.tittel, 'tittel', { tag: 'h2' }), T(igang ? L('Du er midt i denne leksjonen') : L('{}, {} minutter', n.kap.tittel, n.minutter), 'under', { d: 1 })), Laererrundt(forst ? 'l_begge' : 'l_forklar')), Knapp(forst ? L('Start') : L('Fortsett'), () => Tilgang.apent(n.kap) ? startLeksjon(n) : apneBetaling()))
        : Laererlinje('l_begge', true, T(L('Du har gjort alle leksjonene. Nå er det prøvene som teller.'), 'tittel3', { v: 'halv' }))),
      Plankort(),
      Rutenett(Bildekort('s_t_kryss_begge', L('Kort øving'), L('Ti spørsmål'), () => ov()), Bildekort('s_t_gate_fart50', L('Alle skilt'), L('{} skilt', Innhold.skilt.size), () => apneSkilt()),
        Bildekort('s_t_trafikklys', L('Hel prøve'), Fremgang.provegang ? L('Fortsett der du slapp') : L('Som den ekte'), nyProve), Bildekort('s_t_kryss_fire', L('Spill'), L('Skilt, vikeplikt og bremsing'), apneSpill)),
      Fremgang.d.fullfort.length > 0 && Klarkort(),
      h('div.kol.g10', Tittel(L('Alle kapitlene'), 'tittel2'), h('div.liste.tre', Innhold.kapitler.map(Kapittelrad)))));
}
/** Et rolig svar på «hvor langt er jeg kommet?»: én stolpe og én setning. */
function Klarkort() { const a = Fremgang.klar;
  const t = Garanti.na(Fremgang.d.prover).ovd ? L('Du har bestått 10 prøver, og de 3 siste på rad. Du er godt forberedt.') : a < .08 ? L('Du er i gang. Ta én leksjon om gangen.') : a < .4 ? L('Du er godt i gang.') : a < .75 ? L('Du kan mye allerede. Fortsett å øve.') : L('Du nærmer deg. Prøv en hel prøve under Øv.');
  return Flate(Rad(T(L('Så langt er du kommet'), 'over', { v: 'halv', kl: 'fyll' }), T(`${Math.round(a * 100)} %`, 'over', { v: 'halv', d: 1 })), Stolpe(a), T(t, 'under', { d: 1 })); }
function Kapittelrad(k) {
  const a = Fremgang.andel(k); const apen = Tilgang.apent(k); const gjort = k.leksjoner.filter(l => Fremgang.gjort(l.id)).length; const helt = a >= 1;
  return trykk('radkort', () => Nav.inn(() => Kapittelside(k)), { 'aria-label': L('Kapittel {}. {}, {} prosent ferdig{}', k.nr + 1, k.tittel, Math.floor(a * 100), apen ? '' : L(', låst')) }, Motiv(Preg.figur(k.id), k.id, { hoyde: 76 }),
    h('span.kol.fyll', T(k.tittel, 'over', { v: 'halv' }), T(!gjort ? L('{} leksjoner', k.leksjoner.length) : helt ? L('Ferdig') : L('{} av {} leksjoner', gjort, k.leksjoner.length), 'under', { d: 1 }), gjort > 0 && !helt && Stolpe(a)), helt && ikon('checkmark.circle', 26, 'var(--gronn)'), ikon(apen ? 'chevron.right' : 'lock', 20, 'var(--dempet)'));
}
export function Kapittelside(k) {
  const apen = Tilgang.apent(k); const d = Fremgang.d; const neste = k.leksjoner.find(l => !Fremgang.gjort(l.id));
  return Toppside(k.tittel, Preg.topp(k.id), { film: Preg.film(k.id), lav: true, tilbake: true, kl: 'g12' },
    h('div.flate.l18', T(k.undertittel, 'tittel3'), Stolpe(Fremgang.andel(k)), !apen ? Knapp(L('Få full tilgang'), apneBetaling) : neste && [Kol(T(L('Neste leksjon'), 'under', { v: 'halv', d: 1 }), T(neste.tittel, 'over', { v: 'fet' })), Knapp(neste === k.leksjoner[0] && !(neste.id in d.plasser) ? L('Start') : L('Fortsett'), () => startLeksjon(neste))]),
    k.leksjoner.some(l => l.bok.length) && Bokknapp(L('Boka om dette'), L('Les eller lytt til hele kapittelet'), () => apen ? Nav.opp(s => Bokside(s, k.leksjoner)) : apneBetaling()),
    h('div.liste', k.leksjoner.map(l => trykk('radkort' + (apen && l === neste ? '.valgt' : ''), () => apen ? startLeksjon(l) : apneBetaling(), null, Motiv(Preg.leksjon(l), k.id, { hoyde: 62 }), h('span.kol.fyll', T(l.tittel, 'over', { v: 'halv' }), T(l.id in d.plasser && !Fremgang.gjort(l.id) ? L('Du er i gang') : L('{} minutter', l.minutter), 'note', { d: 1 })), Fremgang.gjort(l.id) && h('span', { role: 'img', 'aria-label': L('Ferdig') }, ikon('checkmark.circle', 26, 'var(--gronn)')), !apen && ikon('lock', 20, 'var(--dempet)')))));
}

// ---------- Én ting om gangen: kort, så «husk», så spørsmål. Feil svar kommer tilbake til slutt.
const plass = l => { const p = Fremgang.d.plasser[l.id]; if (!p) return [0, [], 0]; const ko = p.ko.map(i => Innhold.sporsmal.get(i)); const hel = ko.length && ko.every(Boolean) && p.nr >= 0 && p.nr < ko.length; return [Math.min(p.steg, hel ? l.kort.length + 1 : l.kort.length), hel ? ko : [], hel ? p.nr : 0]; };
export const Trinn = (innhold, ...bunn) => h('div.trinn', h('div.rull', innhold), bunn.length ? Bunn(...bunn) : null);
/** Bilde til venstre og tekst til høyre på store skjermer, under hverandre på telefon. */
export const To = (bilde, kl, ...b) => bilde ? h('div.innhold.to' + kl, h('div.venstre', bilde), h('div.kol.hoyre', ...b)) : h('div.innhold.smal' + kl, h('div.kol.hoyre', ...b));
export const startLeksjon = l => Nav.opp(s => Leksjonsspiller(s, l));
function Leksjonsspiller(s, l) {
  let [steg, ko, nr] = plass(l); let ferdig = false; if (Arg.has('steg')) { steg = Math.min(+Arg.get('steg'), l.kort.length + 1); ko = l.sporsmal; nr = 0; } const vei = Veistolpe(); const topp = h('header.leselinje', Lukk(), vei, Leseknapp(() => tegn())); const rom = h('div.trinn');
  const bakover = () => { Opplesing.stopp(); steg--; tegn(); }; const kanBak = () => !ferdig && steg >= 1 && steg <= l.kort.length;
  s.tilbake = () => kanBak() ? bakover() : Nav.lukk();
  const side = (knapp, annen, f, innhold) => Trinn(innhold, Rad(kanBak() && Pilknapp(L('Forrige kort'), bakover), Knapp(knapp, () => { Opplesing.stopp(); f(); })), annen && Tekstknapp(annen, () => Nav.lukk()));
  function tegn() {
    const antall = l.kort.length + 1; vei.sett(ferdig ? 1 : (steg < antall ? steg : antall + nr) / Math.max(1, antall + Math.max(ko.length, l.sporsmal.length)));
    if (!ferdig) Fremgang.settPlass(steg === 0 && !ko.length ? null : { steg, ko: ko.map(q => q.id), nr }, l); let inn;
    if (ferdig) {
      const n = Fremgang.neste(l); const apen = n && Tilgang.apent(n.kap); const gammel = l;
      inn = side(apen ? L('Neste leksjon') : L('Ferdig'), apen ? L('Ferdig for nå') : null, () => { if (!apen) return Nav.lukk(); l = n; [steg, ko, nr] = plass(n); ferdig = false; tegn(); }, h('div.innhold.smal.kortet', h('div.kol.g18', Motiv('l_begge', l.kap.id, { ikon: 'checkmark', hoyde: 230 }), Tittel(L('Leksjonen er ferdig'), 'stor'),
        h('div.flate.l18', Rad(T(L('Dette kan du nå'), 'under', { v: 'halv', d: 1, kl: 'fyll' }), Lytt(['slutt', gammel.husk])), T(gammel.husk, 'tittel3', { v: 'halv', id: 'slutt' })), n && h('div.flate.l18', Kol(T(L('Neste leksjon'), 'under', { v: 'halv', d: 1 }), T(n.tittel, 'tittel3', { v: 'halv' }), T(apen ? L('{} minutter', n.minutter) : L('Krever full tilgang'), 'note', { d: 1 }))))));
    } else if (steg < l.kort.length) {
      const k = l.kort[steg]; const m = k.media; const d = [['t', k.tittel], ['b', k.tekst]]; const bilde = k.figur && (!m || m.type === 'ikon') ? Motiv(k.figur, l.kap.id, { ikon: m?.id, hoyde: innerWidth >= 900 ? 320 : 210 }) : m && MediaVis(m);
      inn = side(L('Neste'), null, () => { steg++; tegn(); }, To(bilde, '.kortet', h('div.rad.topp', Tittel(k.tittel, 'tittel', { id: 't', kl: 'fyll' }), Lytt(d)), T(k.tekst, 'tittel3', { id: 'b' }))); if (Lesing.lesSelv) Opplesing.les(d);
    } else if (steg === l.kort.length) {
      inn = side(ko.length ? L('Tilbake til spørsmålet') : L('Prøv deg'), null, () => { if (!ko.length) { ko = l.sporsmal; nr = 0; } steg++; tegn(); }, To(Laererfilm(l.husk, 'husk', l.kap.id), '.kortet',
        h('div.flate.l20', Rad(T(L('Husk dette'), 'over', { v: 'halv', d: 1, kl: 'fyll' }), Lytt(['husk', l.husk])), Tittel(l.husk, 'tittel', { id: 'husk' })), l.bok.length > 0 && Bokknapp(L('Vil du vite mer?'), L('Les eller lytt til mer om dette'), () => Nav.opp(x => Bokside(x, [l]))),
        !ko.length && T(L('Nå kommer {} spørsmål. Bommer du, får du en forklaring og et nytt forsøk.', l.sporsmal.length), 'brodd', { d: 1 }))); if (Lesing.lesSelv) Opplesing.les([['husk', l.husk]]);
    } else inn = Sporsmalside(ko[nr], L('Neste'), ok => { if (!ok) ko = [...ko, ko[nr]]; if (nr + 1 < ko.length) nr++; else { ferdig = true; Fremgang.endre(d => { if (!d.fullfort.includes(l.id)) d.fullfort.push(l.id); delete d.plasser[l.id]; }); dunk(true); } tegn(); }, () => { steg = l.kort.length; tegn(); });
    rom.replaceChildren(...inn.childNodes); if (!rom.contains(document.activeElement)) s.el.focus({ preventScroll: true });
  }
  tegn(); return [topp, rom];
}
/** Skrift, farge og opplesing, rett fra det du leser. */
export const Leseknapp = () => Ikonknapp('textformat.size', L('Skrift, farge og opplesing'), () => leseside('opp'));
/** «Kilde: Trafikkreglene § 7, Vikeplikt». Trykk åpner teksten hos Lovdata, Statens vegvesen eller Helsenorge. */
export function Kildelinje(q) { const k = kildeTil(q); return k && (k.url ? lenke(L('Kilde: {}', k.navn), k.url) : T(k.navn, 'note', { d: 1 })); }
/** Ett spørsmål med forklaring etterpå. Brukes i leksjoner og øving. */
export function Sporsmalside(q, knapp, ferdig, tilbake) {
  const svar = bland(q.svar); const rett = q.svar[0]; let valgt = null; const lyd = [['q', q.tekst], ...svar.map((s, i) => ['s' + i, s])]; const etter = h('div.kol.g8', { 'aria-live': 'polite' }); const bunn = h('div'); const media = q.media && MediaVis(q.media, false);
  const knapper = svar.map((s, i) => trykk('svar', () => velg(s), null, ikon('circle', 24), T(s, 'brodd', { id: 's' + i, kl: 'fyll', tag: 'span' })));
  function velg(s) {
    if (valgt !== null) return; valgt = s; const ok = s === rett; Fremgang.svar(q, ok); dunk(ok); knapper.forEach((b, i) => { const r = svar[i] === rett, f = svar[i] === s && !r; b.disabled = true; b.classList.add(r ? 'riktig' : f ? 'feil' : 'ute'); b.setAttribute('aria-label', svar[i] + (r ? L(', riktig svar') : f ? L(', ditt svar, ikke riktig') : '')); b.firstChild.replaceWith(ikon(r ? 'checkmark.circle' : f ? 'arrow.uturn.left.circle' : 'circle', 24)); });
    if (Lesing.lesSelv) Opplesing.les([['f', q.forklaring]]); else Opplesing.stopp(); if (q.media?.type === 'film') media.replaceWith(MediaVis(q.media, true));
    etter.append(h('div.forklaring' + (ok ? '.ok' : ''), Rad(T(ok ? L('Riktig') : L('Ikke helt'), 'over', { v: 'fet', kl: 'fyll' }), Lytt(['f', q.forklaring])), T(q.forklaring, 'brodd', { id: 'f' }), Kildelinje(q)), Tekstknapp(L('Meld feil i spørsmålet'), () => Spor(L('Meld feil'), L('Vi åpner kontaktskjemaet på knudegaard.no. Nummeret på spørsmålet ({}) blir kopiert. Lim det inn i meldingen, og skriv hva som er feil.', q.id), { t: L('Åpne skjemaet'), h: () => { navigator.clipboard?.writeText(L('Fri vei, spørsmål {}', q.id)).catch(() => {}); kontakt(); } }, { t: L('Avbryt'), dempet: true }), { s: 'note', d: 1, ikon: 'flag' }));
    const n = Knapp(knapp, () => { Opplesing.stopp(); ferdig(valgt === rett); }); bunn.replaceChildren(n); n.focus({ preventScroll: true }); setTimeout(() => etter.scrollIntoView({ block: 'end', behavior: Lesing.bevegelse ? 'smooth' : 'auto' }), 120);
  }
  if (tilbake) bunn.append(Tekstknapp(L('Se kortene igjen'), () => { Opplesing.stopp(); tilbake(); }, { v: 'halv', ikon: 'arrow.left' })); if (Lesing.lesSelv) setTimeout(() => Opplesing.les(lyd)); bunn.style.width = '100%'; bunn.style.textAlign = 'center';
  return Trinn(To(media, '', h('div.rad.topp', Tittel(q.tekst, 'tittel2', { id: 'q', kl: 'fyll' }), Lytt(lyd)), knapper, etter), bunn);
}
addEventListener('keydown', e => { if (e.metaKey || e.ctrlKey || e.altKey || /INPUT|TEXTAREA/.test(document.activeElement?.tagName) || document.querySelector('dialog[open]')) return; const s = Nav.stakk.at(-1)?.el; if (s && /^[1-5]$/.test(e.key)) { const b = s.querySelectorAll('.svar')[e.key - 1]; if (b && !b.disabled) { e.preventDefault(); b.click(); } } });

// ---------- Planen
const leksjoner = n => n === 1 ? L('1 leksjon') : L('{} leksjoner', n);
const plantittel = p => p.fase === 'over' ? L('Hvordan gikk det?') : p.fase === 'idag' ? L('Prøven er i dag') : p.dager === 1 ? L('Prøven er i morgen') : L('{} dager til prøven', p.dager);
const planlinje = p => p.fase === 'over' ? L('Trykk her for å velge ny dato.') : p.fase === 'idag' ? L('Du har øvd til dette. Lykke til!') : p.fase === 'klar' ? L('Du er godt forberedt. Øv litt hver dag.') : p.fase === 'prover' ? L('Nå er det hele prøver som hjelper mest.')
  : p.ferdigIdag ? L('Dagens leksjoner er gjort. Bra jobbet.') : p.dager === 1 ? L('Gjenta det du kan fra før. Legg deg tidlig.') : p.perDag > Plan.MYE ? L('Det er kort tid. Se planen.') : L('I dag: {}{}', leksjoner(p.perDag - p.gjortIdag), p.gjortIdag > 0 ? L(' til') : '');
function Plankort() { const p = Plan.na(); return trykk('flate', () => Nav.opp(Planside), null, h('span.rad', Ikonrute('calendar'), h('span.kol.fyll', T(p ? plantittel(p) : L('Når er prøven?'), 'over', { v: 'halv' }), T(p ? planlinje(p) : L('Velg en dato, så lager vi en plan.'), 'under', { d: 1 })), Pil()),
  p?.fase === 'leksjoner' && p.perDag >= 1 && p.perDag <= Plan.MYE && h('span.rad', { role: 'img', 'aria-label': L('{} av {} leksjoner gjort i dag', Math.min(p.gjortIdag, p.perDag), p.perDag), style: { gap: '8px' } }, Array.from({ length: p.perDag }, (_, i) => h('span', { style: { flex: 1, height: '8px', 'border-radius': '4px', background: i < p.gjortIdag ? 'var(--gronn)' : 'var(--strekf)' } })))); }
export const tilDato = ms => { const d = new Date(ms); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };
export const fraDato = s => { const [a, m, d] = s.split('-').map(Number); return a && m && d ? new Date(a, m - 1, d, 12).getTime() : null; };
export const Dato = (navn, v, f, o = {}) => h('label.felt', ikon('calendar', 24, 'var(--gronn)'), h('span.fyll', navn), h('input', { type: 'date', value: tilDato(v), min: o.min && tilDato(o.min), max: o.max && tilDato(o.max), 'aria-label': navn, style: { flex: 'none', width: 'auto' }, onchange: e => { const x = fraDato(e.target.value); if (x) f(x); } }));
export function Planside(s) {
  const d = Fremgang.d; const p = Plan.na(); const t = Intro.plan; let dato = d.provedato ?? plussDager(Date.now(), 42); const knapp = h('div');
  const vis = () => knapp.replaceChildren(...(d.provedato == null || !sammeDag(d.provedato, dato) ? [Knapp(d.provedato == null ? L('Lag planen') : L('Bytt til denne datoen'), () => { if (dagstart(dato) < dagstart()) return si(L('Velg en dato som ikke har vært.')); Fremgang.velgDato(dato); s.tegn(); })] : [])); vis();
  const punkt = (i, a, b) => h('div.rad.topp', Ikonrute(i), Kol(T(a, 'over', { v: 'halv' }), T(b, 'under', { d: 1 }))); const q = p && Plan.proveDager(p.dager);
  return Rulleside(L('Planen din'), [h('div.rad.topp', h('div.kol.fyll.g6', Tittel(t[0], 'tittel2', { id: 'p0' }), T(t[1], 'brodd', { id: 'p1', d: 1 })), Lytt(['p0', t[0]], ['p1', t[1]])), h('div.flate.l18', Dato(L('Prøvedag'), dato, x => { dato = x; vis(); }, { min: Date.now() }), knapp),
    p && p.fase !== 'over' && h('div.flate.l18', T(plantittel(p), 'over', { v: 'fet' }), p.igjen > 0 && p.dager > 1 ? p.perDag > Plan.MYE ? T(L('Du har {} igjen. Det blir mye på kort tid. Kan du velge en senere dato, blir det lettere å lære.', leksjoner(p.igjen))) : [punkt('play.rectangle', L('{} om dagen', leksjoner(p.perDag)), L('Da er du ferdig med alle leksjonene i god tid.')), punkt('checklist', q === 1 ? L('Hele prøver den siste dagen') : L('Hele prøver de siste {} dagene', q), L('Da øver du slik det blir på prøven.'))]
      : p.dager > 1 ? punkt('checklist', L('En hel prøve annenhver dag'), L('Se på det du bommer på etterpå.')) : punkt('bed.double', p.dager === 0 ? L('Pust rolig. Les hvert spørsmål to ganger.') : L('Ta det rolig i dag'), L('Husk gyldig legitimasjon.')), T(L('Mister du en dag, regner vi planen ut på nytt.'), 'note', { d: 1 })),
    p?.fase === 'over' && T(L('Det går bra. Mange trenger mer enn ett forsøk.'), 'over', { v: 'halv' }), d.provedato != null && Knapp(L('Fjern datoen'), () => { Fremgang.velgDato(null); s.tegn(); }, { dempet: true })], { ferdig: true, kl: 'smal g16' });
}
