// Siden der nettleseren kobles til appen på telefonen: koden, og hva som er koblet sammen.
import { L } from './kjerne.js';
import { Kobling, kanLagre } from './kobling.js';
import { qr } from './qr.js';
import { h, svg, T, Tittel, Knapp, Ikonknapp, Flate, Rad, ikon, Lytt, Rulleside, Spor, Strek } from './ui.js';
const SIDE = 'https://knudegaard.no/frivei/koble/#';
function Kode(k) {
  const m = qr(SIDE + k); const d = m.map((r, y) => r.map((v, x) => v ? `M${x + 4} ${y + 4}h1v1h-1z` : '').join('')).join('');
  return h('div.qr', { role: 'img', 'aria-label': L('Kode til appen: {}', [...k].join(' ')) }, svg('svg', { viewBox: `0 0 ${m.length + 8} ${m.length + 8}`, 'shape-rendering': 'crispEdges' }, svg('path', { d, fill: '#000' })), h('b', k.slice(0, 4) + ' ' + k.slice(4)));
}
const navn = s => s === 'Nettleser' ? L('Nettleser') : s;
/** Dekker hele siden når Fri vei er i bruk på en annen enhet. */
let dekke = null;
export function Dekk(pa) {
  if (!pa) { const d = dekke; dekke = null; d?.close(); return; } if (dekke) return; const t = [L('Fri vei er åpen et annet sted'), L('Du kan bruke Fri vei på én enhet om gangen. Det du har gjort, er lagret.')]; let k;
  dekke = h('dialog.dekke', { 'aria-label': t[0], oncancel: e => e.preventDefault(), onclose: e => dekke === e.target ? e.target.showModal() : e.target.remove() }, h('div.kol.midt', h('span.ikonrute', ikon('iphone', 28)), Tittel(t[0], 'tittel', { id: 'd0' }), T(t[1], 'brodd', { id: 'd1', midt: 1 }), Lytt(['d0', t[0]], ['d1', t[1]]),
    k = Knapp(L('Fortsett her'), async () => { k.disabled = true; await Kobling.fortsett(); Kobling.ta = false; if (Kobling.dekket) Kobling.plass(true, true); })));      // uten nett får du fortsette likevel
  document.body.append(dekke); dekke.showModal();
}
export function Koblingsside(s) {
  let nr = 0; const e = h('div.kol', { style: { gap: '16px' } }); s.rydd.push(() => { nr++; });
  const hode = (t, u) => h('div.rad.topp', h('div.kol.fyll.g6', Tittel(t[0], 'tittel2', { id: 'k0' }), T(t[1], 'brodd', { id: 'k1' })), Lytt(...[...t, ...u].map((x, i) => ['k' + i, x])));
  async function ukoblet() {
    const min = ++nr; const t = [L('Koble til mobilen'), L('Da kan du fortsette her der du slapp på mobilen. Har du kjøpt tilgang i appen, gjelder den her også.')], u = [L('Åpne Fri vei på mobilen. Velg Meny, og så «Koble til nettleser».'), L('Les koden med kameraet, eller skriv tegnene under den.'), L('Når de er koblet sammen, ligger det du har gjort også hos oss. Vi lagrer ikke navnet ditt. Når ingenting er koblet lenger, sletter vi det.')];
    const boks = h('div.qrplass', { 'aria-live': 'polite' }, T(L('Henter en kode …'), 'litt', { d: 1, midt: 1 }));
    e.replaceChildren(h('div.flate.l20', { style: { gap: '18px' } }, hode(t, u), [0, 1].map(i => h('div.rad.topp', h('span.tallrund', String(i + 1)), T(u[i], 'brodd', { id: 'k' + (i + 2), kl: 'fyll' }))), boks), T(u[2], 'litt', { d: 1, id: 'k4' }));
    const feil = (x, k) => boks.replaceChildren(T(x, 'brodd', { midt: 1 }), Knapp(k, ukoblet, { dempet: true }));
    if (!kanLagre()) return boks.replaceChildren(T(L('Nettleseren får ikke lagre noe her. Bruk et vanlig vindu, og prøv igjen.'), 'brodd', { midt: 1 }));
    let n; try { n = await Kobling.ny(); } catch (x) { return min === nr && feil(x.status === 429 ? L('Vent litt, og prøv igjen.') : L('Fikk ikke hentet koden. Sjekk nettet, og prøv igjen.'), L('Prøv igjen')); }
    if (min !== nr) return; boks.replaceChildren(Kode(n.kode)); const slutt = Date.now() + 9.5 * 60000;
    while (true) {
      await new Promise(r => setTimeout(r, 2000)); if (min !== nr || !e.isConnected) return; if (Date.now() > slutt) return feil(L('Koden er for gammel.'), L('Vis en ny kode')); if (document.hidden) continue;
      try { if (await Kobling.sporre(n)) { if (min === nr) { Kobling.etter(false, true); koblet(); } return; } } catch (x) { if (x.status === 410) return min === nr && feil(L('Koden er for gammel.'), L('Vis en ny kode')); }      // er nettet borte et øyeblikk, prøver den videre
    }
  }
  function koblet() {
    nr++; const t = [L('Koblet sammen'), L('Det du gjør, kommer med på alle disse. Du kan bruke én om gangen.')]; const liste = [...Kobling.enheter].sort((a, b) => b.denne - a.denne); const dato = x => x.denne ? L('Denne nettleseren') : L('Koblet til');
    const bort = (x, tekst) => Spor(x ? L('Koble fra {}?', navn(x.slag)) : L('Koble fra her?'), tekst, { t: L('Koble fra'), fare: true, h: async () => { try { await Kobling.fra(x?.id); } catch (y) { if (y.status !== 401) return Spor(L('Fikk ikke koblet fra. Sjekk nettet, og prøv igjen.'), null, { t: L('Lukk') }); Kobling.sett(null); } if (!x && Kobling.alt) return location.reload(); Kobling.koblet ? koblet() : ukoblet(); } }, { t: L('Avbryt'), dempet: true });
    e.replaceChildren(h('div.flate.l20', { style: { gap: '16px' } }, hode(t, []), liste.map(x => [Strek(), Rad(h('span.ikonrute', ikon(['iPhone', 'iPad', 'Android'].includes(x.slag) ? 'iphone' : 'globe', 24)), h('div.kol.fyll', T(navn(x.slag), 'over', { v: 'halv' }), T(dato(x), 'under', { d: 1 })), !x.denne && Ikonknapp('trash', L('Koble fra {}', navn(x.slag)), () => bort(x, L('Det som er gjort der, blir liggende der.'))))])),
      ...(Kobling.tilgang ? [] : [Flate(T(L('Kjøper du tilgang i appen på mobilen, åpnes alt her også.')))]), Knapp(L('Koble fra her'), () => bort(null, L('Det du har gjort, blir liggende i nettleseren. Det du har kjøpt i appen, gjelder ikke lenger her.')), { dempet: true }));
  }
  Kobling.koblet ? (koblet(), Kobling.synk().then(() => { if (e.isConnected) Kobling.koblet ? koblet() : ukoblet(); })) : setTimeout(ukoblet);
  return Rulleside(Kobling.koblet ? L('Koblet sammen') : L('Koble til mobilen'), e, { kl: 'smal' });
}
