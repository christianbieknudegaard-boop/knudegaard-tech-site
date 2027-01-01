// Øving og hele prøver.
import { L, Fremgang, Innhold, TEMA, temaFor, Tilgang, Garanti, bestatt, proveOppgaver, TID, bland, kort } from './kjerne.js';
import { Opplesing } from './lyd.js';
import { skjult } from './kobling.js';
import { h, T, Tittel, trykk, Knapp, Tekstknapp, Lukk, Pilknapp, Flate, Rad, Kol, Pil, Strek, Ikonrute, ikon, Lytt, Stolpe, Veistolpe, Bildekort, Rutenett, Laererlinje, Resultathode, MediaVis, Temabilde, Toppside, Rulleside, Lenkekort, Nav, Spor, dunk } from './ui.js';
import { Sporsmalside, Kildelinje, Leseknapp, Trinn, To } from './veien.js';
import { apneBetaling, apneGaranti } from './start.js';
import { apneSpill } from './spill.js';
import { apneFremgang } from './fremgang.js';

/** Feil og repetisjon først, så nye spørsmål fra leksjoner du har gjort, så skilt. */
function blanding(n) {
  const p = Fremgang; const lov = q => Tilgang.full || Tilgang.gratis(q); const kjent = Innhold.kapitler.flatMap(k => { const g = k.leksjoner.filter(l => p.gjort(l.id)); return [...g.flatMap(l => l.sporsmal), ...(g.length === k.leksjoner.length ? k.bank : [])]; });     // banken åpnes når kapitlet er ferdig
  const ut = new Set(p.trenger([...Innhold.sporsmal.values()].filter(lov)).slice(0, n)); for (const q of [...p.nyeForst(kjent), ...p.nyeForst(Innhold.skiltsporsmal)]) { if (ut.size >= n) break; if (lov(q)) ut.add(q); } return bland([...ut]);
}
export const ov = (s = blanding(10)) => Nav.opp(x => Ovingsspiller(x, s));
/** Ti spørsmål fra ett tema: det du trenger å øve på, så nye, så resten. */
export function ovTema(t) { const p = Fremgang, hu = p.d.husk; const u = Innhold.temaer[t.nr].filter(q => Tilgang.full || Tilgang.gratis(q)); if (!u.length) return apneBetaling(); ov([...new Set([...p.trenger(u), ...bland(u.filter(q => !(q.id in hu))), ...bland(u)])].slice(0, 10)); }
/** Er du midt i en prøve, fortsetter den. Ellers trekkes en ny. */
export function nyProve() { const g = Fremgang.provegang ?? (Tilgang.full || !Fremgang.d.prover.length ? Fremgang.nyProve() : null); g ? Nav.opp(s => Prove(s, g)) : apneBetaling(); }

export function Ov() {
  const p = Fremgang; const full = Tilgang.full; const lov = q => full || Tilgang.gratis(q); const gang = p.provegang; const feil = p.feilNa.filter(lov); const g = Garanti.na(p.d.prover); const prover = p.d.prover;
  return Toppside(L('Øv'), 's_hoyre_d', { film: 'hoyre' },
    Laererlinje('l_pek', false, Tittel(L('Kort øving'), 'tittel2'), T(L('Ti spørsmål. Vi velger det du trenger mest.'), 'brodd', { d: 1 }), Knapp(L('Øv nå'), () => ov())),
    Rutenett(Bildekort('s_t_trafikklys', L('Hel prøve'), gang ? L('Fortsett på oppgave {} av {}', gang.nr + 1, gang.oppgaver.length) : L('45 oppgaver, 90 minutter, minst 38 riktige'), nyProve, { last: !gang && !full && prover.length > 0, merke: gang ? L('Du er i gang') : !full && !prover.length ? L('Den første er gratis') : null }), Bildekort('s_t_gate_fart50', L('Skilt'), L('Ti tilfeldige skilt'), () => ov(p.nyeForst(Innhold.skiltsporsmal).slice(0, 10)))),
    Bildekort('s_t_kryss_fire', L('Spill'), L('Skilt, vikeplikt og bremsing'), apneSpill),
    feil.length > 0 && Lenkekort(Ikonrute('arrow.uturn.left.circle'), L('Prøv igjen'), feil.length === 1 ? L('Ett spørsmål du har svart feil på') : L('{} spørsmål du har svart feil på', feil.length), () => ov(bland(feil).slice(0, 15))),
    h('div.flate.l18', Tittel(L('Er du klar for prøven?'), 'over'), Garantistatus(), T(g.ovd ? L('Du har bestått 10 prøver, og de 3 siste på rad. Du er godt forberedt.') : L('Bestå 10 prøver i alt, og de 3 siste på rad. Da er du godt forberedt.'), 'litt', { d: 1 }), Strek(), trykk('rad', apneGaranti, { style: { width: '100%' } }, Ikonrute('checkmark.shield'), h('span.kol.fyll', T(L('Garantien på 3 måneder'), 'over', { v: 'halv' }), T(L('Kjøper du 3 måneder og ikke består, kan du få 3 nye'), 'under', { d: 1 })), Pil())),
    Lenkekort(Ikonrute('gauge.with.dots.needle.67percent'), L('Min fremgang'), L('Hva du kan, og hva du bør øve mest på'), apneFremgang),
    Tittel(L('Tema for tema')), h('div.liste', TEMA.map(t => { const alle = Innhold.temaer[t.nr]; const hu = p.d.husk; const kan = alle.filter(q => (hu[q.id]?.[0] ?? 0) >= 1).length;
      return trykk('flate.temarad', () => ovTema(t), null, Temabilde(t), h('span.kol.fyll.g8', h('span.rad', T(L(t.navn), 'over', { v: 'halv', kl: 'fyll' }), T(L('{} av {}', kan, Innhold.iTema[t.nr]), 'note', { d: 1 })), Stolpe(kan / Math.max(1, Innhold.iTema[t.nr])))); })),
    prover.length > 0 && [Tittel(L('Prøvene dine')), prover.length >= 2 && Provegraf(prover.slice(-12)), prover.slice(-8).reverse().map(Proverad), prover.length > 8 && Tekstknapp(L('Se alle prøvene'), () => Nav.inn(() => Rulleside(L('Prøvene dine'), [...Fremgang.d.prover].reverse().map(Proverad))), { v: 'halv' })]);
}
/** «7 av 10 beståtte» og tre ringer for prøvene på rad. */
export function Garantistatus() { const g = Garanti.na(Fremgang.d.prover); const b = Math.min(g.bestatt, 10), n = Math.min(g.paRad, 3);
  return h('div.kol.g14', h('div.kol.g8', Rad(T(L('Beståtte prøver'), 'under', { v: 'halv', kl: 'fyll' }), T(L('{} av {}', b, 10), 'under', { v: 'halv', d: 1 })), Stolpe(b / 10)), h('div.rad', { role: 'img', 'aria-label': L('{} av {} på rad', n, 3), style: { gap: '8px' } }, T(L('De siste på rad'), 'under', { v: 'halv', kl: 'fyll' }), [0, 1, 2].map(i => ikon(i < n ? 'checkmark.circle' : 'circle', 28, i < n ? 'var(--gronn)' : 'var(--strekf)')))); }
/** Søyler for de siste prøvene, med en strek der du består. */
export const Provegraf = (p, ramme = true) => (ramme ? Flate : (...b) => h('div.kol.g10', ...b))(h('div.graf', { role: 'img', 'aria-label': L('De {} siste prøvene. {} er bestått. Den siste hadde {} riktige.', p.length, p.filter(bestatt).length, p.at(-1).riktige) }, p.map(v => h('i' + (bestatt(v) ? '.b' : ''), { style: { height: `${Math.max(6, v.riktige / Math.max(1, v.antall) * 100)}%` } }))), T(L('Hver søyle er en prøve. Streken viser 38 riktige, der du består.'), 'note', { d: 1 }));
function Ovingsspiller(s, a) {
  let nr = 0, rett = 0; const vei = Veistolpe(); const rom = h('div.trinn');
  const tegn = () => { vei.sett(nr / Math.max(1, a.length)); if (nr < a.length) return rom.replaceChildren(...Sporsmalside(a[nr], L('Neste'), ok => { if (ok) rett++; nr++; tegn(); }).childNodes);
    const alt = rett === a.length; rom.replaceChildren(...Trinn(h('div.innhold.smal', { style: { 'min-height': '100%', 'justify-content': 'center' } }, Resultathode(rett, a.length, alt ? L('Alt riktig') : L('{} av {} riktige', rett, a.length), alt ? L('Bra jobbet.') : L('De du bommet på, kommer igjen neste gang.'), rett * 10 >= a.length * 8)), Knapp(L('Ferdig'), () => Nav.lukk())).childNodes); };
  tegn(); return [h('header.leselinje', Lukk(), vei, Leseknapp()), rom];
}

/** Prøven slik den er hos Statens vegvesen: gå fram og tilbake, endre svar, lever til slutt. Alt lagres underveis. Går du ut, stopper klokka. */
function Prove(s, g) {
  let o = proveOppgaver(g), res = null, oversikt = false, forkastet = false; const topp = h('div'), rom = h('div.trinn'), klokke = T('', 'over', { v: 'halv', d: 1 });
  const lagre = () => { if (!res && !forkastet) Fremgang.endre(d => { d.provegang = g; }); }; const vis = () => { const x = Math.floor(g.igjen / 1000); klokke.textContent = `${Math.floor(x / 60)}:${String(x % 60).padStart(2, '0')}`; };
  let sist = performance.now(), lagret = g.igjen; const ur = setInterval(() => { const na = performance.now(); if (!skjult() && !res) g.igjen = Math.max(0, g.igjen - Math.min(na - sist, 1500)); sist = na; if (res || forkastet) return; vis(); if (g.igjen <= 0) ferdig(); else if (lagret - g.igjen > 10000) { lagret = g.igjen; lagre(); } }, 500); s.rydd.push(() => clearInterval(ur));
  function ferdig() { if (res) return; Opplesing.stopp(); document.querySelector('dialog[open]')?.close(); let n = 0; for (const q of o) { const ok = g.svar[q.id] === 0; if (ok) n++; Fremgang.svar(q, ok, q.id in g.svar); } res = { dato: Date.now(), riktige: n, antall: o.length, sekunder: Math.round((TID - g.igjen) / 1000), oppgaver: o.map(q => q.id), valg: o.map(q => g.svar[q.id] ?? -1) }; Fremgang.endre(d => { d.prover.push(res); d.provegang = null; }); dunk(bestatt(res)); tegn(); }
  const ny = () => { if (!Tilgang.full) return apneBetaling(); g = Fremgang.nyProve(); o = proveOppgaver(g); res = null; oversikt = false; lagret = g.igjen; lagre(); tegn(); };
  const lever = () => Spor(Object.keys(g.svar).length < o.length ? L('Du mangler svar på {} oppgaver.', o.length - Object.keys(g.svar).length) : L('Vil du levere?'), null, { t: L('Lever prøven'), h: ferdig }, { t: L('Se over først'), dempet: true });
  const avbryt = () => Spor(L('Vil du ta en pause?'), L('Svarene dine blir lagret, og klokka stopper. På den ekte prøven går klokka hele tiden.'), { t: L('Ta pause og fortsett senere'), h: () => { lagre(); Nav.lukk(); } }, { t: L('Avslutt uten å levere'), fare: true, h: () => { forkastet = true; Fremgang.endre(d => { d.provegang = null; }); Nav.lukk(); } }, { t: L('Fortsett'), dempet: true });
  s.tilbake = () => { if (res) Nav.lukk(); else if (oversikt) { oversikt = false; tegn(); } else avbryt(); };
  function tegn() {
    if (res) { const feil = o.filter(q => g.svar[q.id] !== 0); topp.replaceChildren(h('div', { style: { height: 'env(safe-area-inset-top)' } })); rom.replaceChildren(...Trinn(h('div.innhold.smal.g16', Gjennomgang(res, o, g.svar)), h('div.kol.g10', { style: { width: '100%' } }, feil.length > 0 && Knapp(L('Øv på feilene'), () => ov(feil)), Rad(Knapp(L('Ny prøve'), ny, { dempet: feil.length > 0 }), Knapp(L('Ferdig'), () => Nav.lukk(), { dempet: true })))).childNodes); return; }
    if (oversikt) { topp.replaceChildren(h('header.leselinje', Lukk(() => { oversikt = false; tegn(); }))); rom.replaceChildren(h('div.rull', h('div.innhold.smal.g22', h('div.tall', o.map((q, i) => { const har = q.id in g.svar; const m = g.merket.includes(q.id); return trykk(har ? 'har' : '', () => { g.nr = i; oversikt = false; lagre(); tegn(); }, { 'aria-label': L('Oppgave {}, {}', i + 1, har ? L('besvart') : L('ikke besvart')) + (m ? '. ' + L('Merket: kom tilbake hit') : '') }, String(i + 1), m && ikon('bookmark.fill', 16)); })), Knapp(L('Lever prøven'), lever)))); return; }
    topp.replaceChildren(h('header.leselinje', Lukk(avbryt, L('Avslutt')), h('span.fyll'), Tekstknapp(L('{} av {}', g.nr + 1, o.length), () => { Opplesing.stopp(); oversikt = true; tegn(); }, { s: 'over', v: 'halv', ikon: 'square.grid.3x3' }), h('span.fyll'), klokke, Leseknapp())); vis();
    const q = o[g.nr]; const rk = g.rekke[q.id]; const lyd = [['q', q.tekst], ...rk.map((x, i) => ['s' + i, q.svar[x]])]; const sisteOppg = g.nr + 1 === o.length; const neste = h('div.fyll'); const visNeste = () => { const tom = !(q.id in g.svar); neste.replaceChildren(Knapp(sisteOppg ? L('Lever') : tom ? L('Hopp over') : L('Neste'), () => { Opplesing.stopp(); if (sisteOppg) lever(); else { g.nr++; lagre(); tegn(); } }, { dempet: tom && !sisteOppg })); };
    const kn = rk.map((x, i) => trykk('svar', () => { g.svar[q.id] = x; lagre(); merk(); visNeste(); }, null, ikon('circle', 24), T(q.svar[x], 'brodd', { id: 's' + i, kl: 'fyll', tag: 'span' }))); const merk = () => kn.forEach((b, i) => { const pa = g.svar[q.id] === rk[i]; b.classList.toggle('pa', pa); b.setAttribute('aria-pressed', String(pa)); b.firstChild.replaceWith(ikon(pa ? 'largecircle.fill.circle' : 'circle', 24)); }); merk(); visNeste();
    const m = h('div'); const visMerke = () => { const er = g.merket.includes(q.id); m.replaceChildren(Tekstknapp(er ? L('Merket: kom tilbake hit') : L('Merk og kom tilbake'), () => { g.merket = er ? g.merket.filter(x => x !== q.id) : [...g.merket, q.id]; lagre(); visMerke(); }, { ikon: er ? 'bookmark.fill' : 'bookmark' })); }; visMerke();
    rom.replaceChildren(...Trinn(To(q.media && MediaVis(q.media, false), '', h('div.rad.topp', Tittel(q.tekst, 'tittel2', { id: 'q', kl: 'fyll' }), Lytt(lyd)), kn, m), Rad(g.nr > 0 && Pilknapp(L('Tilbake'), () => { Opplesing.stopp(); g.nr--; lagre(); tegn(); }), neste)).childNodes); s.el.focus({ preventScroll: true });
  }
  lagre(); tegn(); return [topp, rom];
}
/** En prøve du har tatt. Har den svarene med, kan du åpne den og se hva som ble feil. */
function Proverad(v) {
  const o = v.oppgaver?.map(i => Innhold.sporsmal.get(i)); const kan = o?.length && o.every(Boolean) && v.valg?.length === o.length; const b = [ikon(bestatt(v) ? 'checkmark.circle' : 'circle.dotted', 22, bestatt(v) ? 'var(--gronn)' : 'var(--oransje)'), T(L('{} av {}', v.riktige, v.antall), 'over', { v: 'halv', kl: 'fyll' }), T(kort(v.dato), 'note', { d: 1 })]; if (!kan) return h('div.flate.lenke', b);
  const svar = Object.fromEntries(o.map((q, i) => [q.id, v.valg[i] < 0 ? undefined : v.valg[i]])); const feil = o.filter(q => svar[q.id] !== 0);
  return trykk('flate.lenke', () => Nav.inn(() => Rulleside(kort(v.dato), [Gjennomgang(v, o, svar), feil.length > 0 && Knapp(L('Øv på feilene'), () => ov(feil))], { kl: 'smal g16' })), { 'aria-label': `${bestatt(v) ? L('Bestått') : L('Nesten der')}. ${L('{} av {}', v.riktige, v.antall)}. ${kort(v.dato)}` }, b, Pil());
}
/** Resultatet, tema for tema, og det du svarte feil på. */
function Gjennomgang(r, o, svar) {
  const ok = q => svar[q.id] === 0; const feil = o.filter(q => !ok(q)); const b = bestatt(r); const tema = TEMA.map(t => { const a = o.filter(q => temaFor(q) === t.nr); return a.length && [t, a.filter(ok).length, a.length]; }).filter(Boolean).sort((x, y) => x[1] / x[2] - y[1] / y[2]);     // det du trenger mest å øve på, øverst
  return [Resultathode(r.riktige, r.antall, b ? L('Bestått') : L('Nesten der'), b ? L('Du trengte 38 riktige.') : L('Du trenger 38 riktige. Se på feilene under.'), b), Tittel(L('Tema for tema')), tema.map(([t, n, a]) => { const svak = n * 45 < 38 * a; return h('div.kol.g6', Rad(T(L(t.navn), 'under', { v: 'halv', kl: 'fyll' }), T(svak ? L('{} av {}, øv mer', n, a) : L('{} av {}', n, a), 'note', { v: svak && 'halv' })), Stolpe(n / a, svak)); }),
    feil.length > 0 && Tittel(L('Se på disse')), feil.map(q => Flate(q.media && MediaVis(q.media, false), T(q.tekst, 'over', { v: 'halv' }), svar[q.id] !== undefined && T(L('Du svarte: {}', q.svar[svar[q.id]]), 'litt', { d: 1 }), T(L('Riktig: {}', q.svar[0]), 'litt', { v: 'halv', farge: 'var(--gronn)' }), T(q.forklaring, 'litt', { id: q.id }), Kildelinje(q), Lytt([q.id, q.forklaring])))];
}
