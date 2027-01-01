// Regler, innhold og lagring. Samme regning som i appene (Kjerne.kt og Fremgang.kt). Ingen skjerm her.
import { Kobling } from './kobling.js';
export const DAG = 86400000;
const lagret = (k, s) => { try { const v = localStorage.getItem('frivei.' + k); return v === null ? s : JSON.parse(v); } catch { return s; } };
const lagre = (k, v) => { try { localStorage.setItem('frivei.' + k, JSON.stringify(v)); } catch { valg.feiler = true; /* privat vindu eller fullt: da huskes det bare til siden lukkes */ } };
export const valg = { les: lagret, sett: lagre, feiler: false };
export const Arg = new URLSearchParams(location.search);
export const bland = a => { const b = [...a]; for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
export const tilf = n => Math.floor(Math.random() * n);

// ---------- Språk. Norsk er alltid nøkkelen, så det du har gjort, gjelder på begge språk.
export const Sprak = { en: false, ord: {} };
/** Tekst på riktig språk. {} i teksten byttes med verdiene. */
export function L(n, ...v) { let m = Sprak.en ? (Sprak.ord[n] ?? n) : n; for (const x of v) m = m.replace('{}', () => String(x)); return m; }
export const locale = () => Sprak.en ? 'en-GB' : 'nb-NO';
export const kort = ms => new Date(ms).toLocaleDateString(locale(), { day: 'numeric', month: 'short', year: 'numeric' });
export const en1 = x => x.toLocaleString(locale(), { minimumFractionDigits: 1, maximumFractionDigits: 1 });

// ---------- Filer. Bilder, film og lyd ligger i skyen, under navn regnet ut fra innholdet (verktoy/sky.py). På maskinen her brukes «sky.py tjener».
const LOKAL = location.hostname === 'localhost';
export const MEDIA = LOKAL && Arg.has('lokal') ? 'http://localhost:4841' : document.querySelector('meta[name=media]').content;
const DATA = 'data';
const hentJson = async f => { const r = await fetch(`${DATA}/${f}`); if (!r.ok) throw new Error(`${f}: ${r.status}`); return r.json(); };
let filer = {};
export const finnes = f => f in filer;
const v = document.createElement('video');
const hevc = !!v.canPlayType('video/mp4; codecs="hvc1.1.6.L93.B0"');       // små filer der nettleseren kan dem, vanlig H.264 ellers
export const media = f => `${MEDIA}/${filer[f.endsWith('.mp4') && !hevc ? 'h264/' + f : f] ?? 'mangler/' + f}`;
export const Lydplan = {};       // pakkene med lyd, for hvert språk og format
export const Bilder = {
  /** «l_» er læreren, «p_» folk, «k_» kjøretøy og «s_» steder. */
  bilde: id => `bilder/${id.startsWith('l_') ? 'laerer_' + id.slice(2) : id}.webp`,
  skilt: id => `skilt/${id}.png`,
  fil(id, t) { const e = `filmer/${id}_en.${t}`; return Sprak.en && finnes(e) ? e : `filmer/${id}.${t}`; },
  still: id => Bilder.fil(id, 'webp'), film: id => Bilder.fil(id, 'mp4'),
};

// ---------- Innhold
export let Innhold, Ekstra, Intro, Kilder, Skiltform, Lengder, Former;
const temaAv = { plass: 0, fart: 0, forbi: 0, sikt: 0, landevei: 0, andre: 1, forer: 1, miljo: 1, ansvar: 2, hjelp: 2, start: 2, bil: 3, grunn: 4, parker: 4, skilt: 5, linjer: 5, skiltq: 5, vike: 6 };
export const TEMA = [['Fart og plassering', 10], ['Fører og andre trafikanter', 7], ['Førers og eiers ansvar', 6], ['Kjøretøyet', 6], ['Lover og regler', 4], ['Skilt og oppmerking', 6], ['Vikeplikt', 6]].map(([navn, iProve], nr) => ({ navn, iProve, nr }));
export const temaFor = q => temaAv[q.kap];
export async function lastInnhold() {
  const s = Sprak.en ? '_en' : '';
  const hadde = Kobling.alt, full = await Kobling.innhold([`kurs${s}.json`, 'filer.json', 'kilder.json']); if (hadde && Kobling.mislyktes) throw new Error('innhold');      // kjøpt i appen, og koblet til telefonen
  const [kurs, skilt, ekstra, intro, ui, uia, uin, liste, kilder, form] = await Promise.all([full ? full[0] : hentJson(`kurs${s}.json`), hentJson(`skilt${s}.json`), hentJson(`ekstra${s}.json`), hentJson(`intro${s}.json`),
    Sprak.en ? hentJson('ui_en.json') : {}, Sprak.en ? hentJson('ui_en_android.json') : {}, Sprak.en ? hentJson('ui_en_nett.json') : {}, full ? full[1] : hentJson('filer.json'), full ? full[2] : hentJson('kilder.json'), Skiltform ? null : hentJson('skiltform.json')]);
  Sprak.ord = { ...ui, ...uia, ...uin };
  if (liste) { filer = liste.filer; Object.assign(Lydplan, liste.lyd); Lengder = liste.laererstart; Former = liste.former; }
  if (kilder) Kilder = kilder; if (form) Skiltform = form;
  const q = x => { x.kap = x.id.split('-')[0]; return x; };
  const kapitler = kurs.kapitler; kapitler.forEach((k, nr) => { k.nr = nr; k.bank ??= []; k.bank.forEach(q); k.leksjoner.forEach(l => { l.kap = k; l.sporsmal.forEach(q); l.minutter ??= Math.max(2, Math.floor((l.kort.length * 12 + l.sporsmal.length * 20 + 59) / 60)); }); });
  const grupper = skilt.grupper; const alleSkilt = new Map(grupper.flatMap(g => g.skilt).map(x => [x.id, x]));
  const skiltsporsmal = grupper.filter(g => g.ov).flatMap(g => {
    const u = [...new Map(g.skilt.slice().reverse().map(x => [x.betyr, x])).values()]; u.sort((a, b) => g.skilt.indexOf(a) - g.skilt.indexOf(b)); if (u.length <= 3) return [];
    return u.map((x, i) => { const feil = []; let steg = 1; while (feil.length < 2 && steg < u.length) { const k = u[(i + steg * (feil.length ? 2 : 1)) % u.length]; if (k.navn !== x.navn && !feil.includes(k.navn)) feil.push(k.navn); steg++; }
      return { id: 'skiltq-' + x.id, kap: 'skiltq', tekst: L('Hva heter dette skiltet?'), media: { type: 'skilt', id: x.id }, svar: [x.navn, ...feil], forklaring: x.tips ? `${x.betyr} ${x.tips}` : x.betyr }; });
  });
  const alleLeksjoner = kapitler.flatMap(k => k.leksjoner); const alle = [...alleLeksjoner.flatMap(l => l.sporsmal), ...kapitler.flatMap(k => k.bank), ...skiltsporsmal];
  const temaer = TEMA.map(() => []); [...alle].sort((a, b) => a.id < b.id ? -1 : 1).forEach(x => { const t = temaFor(x); if (t !== undefined) temaer[t].push(x); });
  const iTema = TEMA.map((_, t) => kurs.antall ? Object.entries(kurs.antall).reduce((s, [k, n]) => s + (temaAv[k] === t ? n : 0), t === temaAv.skiltq ? skiltsporsmal.length : 0) : temaer[t].length);      // den åpne utgaven har bare noen av spørsmålene, men viser hvor mange det er i alt
  const antall = kurs.antall ? Object.values(kurs.antall).reduce((a, b) => a + b, 0) + skiltsporsmal.length : alle.length;      // alle spørsmålene i hele utgaven, som i appene
  Innhold = { gratis: !!kurs.gratis, antall, fastProve: kurs.prove ? new Set(kurs.prove) : null, iTema, kapitler, grupper, skilt: alleSkilt, skiltsporsmal, alleLeksjoner, sporsmal: new Map(alle.map(x => [x.id, x])), temaer, leksjon: new Map(alleLeksjoner.map(l => [l.id, l])) };
  ekstra.steg.forEach(x => x.n = x.nokkel ?? x.tittel); ekstra.ferdigheter.forEach(x => x.n = x.nokkel ?? x.navn);
  Ekstra = ekstra; Intro = intro;
}
export const kildeTil = q => { const k = Kilder.kilder[Kilder.sporsmal[q.id]]; return k ? { navn: Sprak.en ? k.en : k.nb, url: k.url } : null; };

/** Tommelfingerreglene fra pensum. */
export const Regn = { reaksjon: (k, s = 1) => k / 10 * 3 * s, brems: (k, grep = 1) => k / 10 * k / 10 / 2 / grep, edru: p => p / 0.15 };

// ---------- Dager
export const dagstart = (t = Date.now()) => { const d = new Date(t); d.setHours(0, 0, 0, 0); return d.getTime(); };
export const plussDager = (t, n) => { const d = new Date(t); d.setDate(d.getDate() + n); return d.getTime(); };
export const plussMnd = (t, n) => { const d = new Date(t); const dag = d.getDate(); d.setDate(1); d.setMonth(d.getMonth() + n); d.setDate(Math.min(dag, new Date(d.getFullYear(), d.getMonth() + 1, 0).getDate())); return d.getTime(); };
export const sammeDag = (a, b) => dagstart(a) === dagstart(b);
export const uuid = () => crypto.randomUUID?.() ?? Array.from(crypto.getRandomValues(new Uint8Array(16)), x => x.toString(16).padStart(2, '0')).join('');

/** Hvilke dager du har øvd: «2027-01-01» og så mange spørsmål du svarte på. Bare de siste 60 dagene. */
export const Ovedager = {
  navn(t = Date.now()) { const d = new Date(t); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; },
  medEtt(g) { const n = this.navn(); const u = { ...g, [n]: (g?.[n] ?? 0) + 1 }; return Object.fromEntries(Object.entries(u).sort(([a], [b]) => a < b ? -1 : 1).slice(-60)); },
  /** De siste sju dagene, den eldste først. Den siste er i dag. */
  uke(g) { return [6, 5, 4, 3, 2, 1, 0].map(n => { const t = plussDager(dagstart(), -n); return { dag: t, antall: g?.[this.navn(t)] ?? 0 }; }); },
};
// ---------- Fremgang. Samme form som i Android-appen, så den kan flyttes mellom dem senere.
const TOM = () => ({ fullfort: [], husk: {}, prover: [], turer: [], steg: [], ferdighet: {}, startet: false, spill: {}, provebrukt: [], provedato: null, dagsmal: null, ovingsprover: [], paagaar: null, plasser: {}, provegang: null, dager: {}, nullstilt: null });
export const TID = 90 * 60000;
export const bestatt = p => p.riktige * 45 >= 38 * p.antall;
let jobb = 0, venter = false;      // venter: noe er endret, men ikke lagret ennå
export const Fremgang = {
  d: { ...TOM(), ...lagret('fremgang', {}) },
  endre(f) { f(this.d); venter = true; Kobling.endret(); clearTimeout(jobb); jobb = setTimeout(() => this.lagreNa(), 200); },
  lagreNa(tving = false) { clearTimeout(jobb); if (venter || tving) lagre('fremgang', this.d); venter = false; },      // en fane som har ligget i bakgrunnen, skal ikke skrive over det en annen fane har gjort
  klargjor() { venter ? this.lagreNa() : this.hentIgjen(); },
  hentIgjen() { this.d = { ...TOM(), ...lagret('fremgang', {}) }; },
  slett() { this.d = { ...TOM(), startet: true, nullstilt: Math.max(Date.now(), (this.d.nullstilt ?? 0) + 1) }; this.lagreNa(true); Kobling.endret(); },
  gjort: id => Fremgang.d.fullfort.includes(id),
  /** besvart er false for oppgaver du hoppet over på en prøve. De kommer igjen senere, men telles ikke som øving. */
  svar(q, riktig, besvart = true) { const g = this.d.husk[q.id] ?? [0, 0, 0, 0]; const b = riktig ? Math.min(g[0] + 1, 5) : 0; const h = [b, Date.now() + (riktig ? [0, 1, 3, 7, 16, 35][b] * DAG : 60000), g[2] + (riktig ? 1 : 0), g[3] + (riktig ? 0 : 1)]; this.endre(d => { d.husk[q.id] = h; if (besvart) d.dager = Ovedager.medEtt(d.dager); }); },
  /** Temaene du har svart på minst fem spørsmål i: hvor mange du har svart på, og hvor mange av dem som ble riktige sist. */
  get temasvar() { return TEMA.map(t => { const a = Innhold.temaer[t.nr].map(q => this.d.husk[q.id]).filter(Boolean); const rett = a.filter(x => x[0] >= 1).length; return { tema: t, rett, svart: a.length, svak: rett * 100 < a.length * 85 }; }).filter(x => x.svart >= 5); },
  /** De to svakeste og de to sterkeste temaene, hver for seg i fast rekkefølge. */
  get svakeOgSterke() { const c = (a, b) => a.rett * b.svart - b.rett * a.svart; const to = (l, f) => [...l].sort(f).slice(0, 2).sort((a, b) => a.tema.nr - b.tema.nr); const a = this.temasvar; return [to(a.filter(x => x.svak), c), to(a.filter(x => !x.svak), (x, y) => c(y, x))]; },
  andel: k => k.leksjoner.length ? k.leksjoner.filter(l => Fremgang.gjort(l.id)).length / k.leksjoner.length : 0,
  get nesteLeksjon() { return Innhold.alleLeksjoner.find(l => !this.gjort(l.id)); },
  neste(l) { const a = Innhold.alleLeksjoner; const i = a.indexOf(l); return a.slice(i + 1).find(x => !this.gjort(x.id)) ?? a.find(x => !this.gjort(x.id) && x !== l); },
  trenger(u) { const na = Date.now(); const h = this.d.husk; return u.filter(q => (h[q.id]?.[1] ?? Infinity) <= na).sort((a, b) => h[a.id][0] - h[b.id][0]); },
  get feilNa() { return Object.entries(this.d.husk).filter(([, h]) => h[0] === 0 && h[3] > 0).map(([k]) => Innhold.sporsmal.get(k)).filter(Boolean); },
  settPlass(p, l) { if (JSON.stringify(this.d.plasser[l.id] ?? null) !== JSON.stringify(p)) this.endre(d => { if (p) d.plasser[l.id] = p; else delete d.plasser[l.id]; }); },
  /** Prøven du er midt i, hvis den fortsatt kan brukes. */
  get provegang() { const g = this.d.provegang; if (!g) return null; const q = proveOppgaver(g); return q ? g : null; },
  get klar() { const a = Innhold.alleLeksjoner; const lek = a.filter(l => this.gjort(l.id)).length / Math.max(1, a.length); const kan = Object.values(this.d.husk).filter(h => h[0] >= 1).length / Math.max(1, Innhold.antall); const p = this.d.prover;
    return Math.min(1, .4 * lek + .4 * Math.min(1, kan) + .1 * Math.min(3, paRad(p)) / 3 + .1 * Math.min(Garanti.KRAV, p.filter(bestatt).length) / Garanti.KRAV); },
  get km() { return this.d.turer.reduce((s, t) => s + (t.km ?? 0), 0); }, get minutter() { return this.d.turer.reduce((s, t) => s + t.minutter, 0); },
  nyeForst(a) { return [...bland(a.filter(q => !(q.id in this.d.husk))), ...bland(a.filter(q => q.id in this.d.husk))]; },
  /** En ny prøve med 45 oppgaver, fordelt på temaene. Spørsmål som ikke har vært på en prøve, tas først. */
  nyProve() {
    const sist = new Map(this.d.provebrukt.map((x, i) => [x, i])); const trekk = (a, n) => [...bland(a.filter(q => !sist.has(q.id))), ...a.filter(q => sist.has(q.id)).sort((x, y) => sist.get(x.id) - sist.get(y.id))].slice(0, n);
    const p = bland(TEMA.flatMap(t => { const f = Innhold.fastProve; const a = Innhold.temaer[t.nr].filter(q => !f || q.kap === 'skiltq' || f.has(q.id)); return t.nr !== 5 ? trekk(a, t.iProve) : [...trekk(a.filter(q => q.kap === 'skiltq'), 3), ...trekk(a.filter(q => q.kap !== 'skiltq'), t.iProve - 3)]; }));
    const i = new Set(p.map(q => q.id)); this.endre(d => { d.provebrukt = [...d.provebrukt.filter(x => !i.has(x)), ...i]; });
    return { oppgaver: p.map(q => q.id), rekke: Object.fromEntries(p.map(q => [q.id, bland(q.svar.map((_, n) => n))])), svar: {}, merket: [], nr: 0, igjen: TID };
  },
  nyDag(tving = false) {
    const d = this.d; if (d.provedato == null) { if (d.dagsmal) this.endre(x => { x.dagsmal = null; }); return; }
    if (!tving && d.dagsmal && sammeDag(d.dagsmal[0], Date.now())) return;
    const igjen = Innhold.alleLeksjoner.filter(l => !this.gjort(l.id)).length; this.endre(x => { x.dagsmal = [Date.now(), x.fullfort.length, Plan.perDag(igjen, Plan.dagerTil(x.provedato))]; });
  },
  velgDato(n) { this.endre(d => { d.provedato = n; }); this.nyDag(true); },
};
export const proveOppgaver = g => { const q = g.oppgaver.map(i => Innhold.sporsmal.get(i)); return q.length && g.nr < q.length && q.every(x => x && [...(g.rekke[x.id] ?? [])].sort().join() === x.svar.map((_, n) => n).join()) ? q : null; };
const paRad = p => { let n = 0; for (let i = p.length - 1; i >= 0 && bestatt(p[i]); i--) n++; return n; };

/** Planen fram mot prøvedagen. */
export const Plan = {
  MYE: 8, dagerTil: (d, fra = Date.now()) => Math.round((dagstart(d) - dagstart(fra)) / DAG),
  proveDager: d => d <= 1 ? 0 : Math.min(7, Math.max(1, Math.floor(d / 5))), perDag: (igjen, dager) => igjen === 0 ? 0 : Math.ceil(igjen / Math.max(1, dager - Plan.proveDager(dager))),
  na() {
    const d = Fremgang.d; if (d.provedato == null) return null; const dager = Plan.dagerTil(d.provedato); const igjen = Innhold.alleLeksjoner.filter(l => !Fremgang.gjort(l.id)).length;
    const m = d.dagsmal && sammeDag(d.dagsmal[0], Date.now()) ? d.dagsmal : null; const gjortIdag = m ? Math.max(0, d.fullfort.length - m[1]) : 0; const perDag = m?.[2] ?? Plan.perDag(igjen, dager);
    const fase = dager < 0 ? 'over' : dager === 0 ? 'idag' : igjen > 0 || (perDag > 0 && gjortIdag > 0) ? 'leksjoner' : Garanti.na(d.prover).ovd ? 'klar' : 'prover';
    return { fase, dager, igjen, perDag, gjortIdag, ferdigIdag: gjortIdag >= perDag };
  },
};
/** Hvor mange prøver du har bestått, i alt og på rad. Garantien selv gis bare i appene til betalingen på nett er bestemt. */
export const Garanti = { KRAV: 10, REKKE: 3, na: p => { const s = [...p].sort((a, b) => a.dato - b.dato); const b = s.filter(bestatt).length; const r = paRad(s); return { bestatt: b, paRad: r, ovd: b >= 10 && r >= 3 }; } };

/** Tilgang. De to første kapitlene er gratis, som i appene. Resten åpnes når siden er koblet til en telefon der appen er kjøpt. Betaling på nett er ikke satt opp ennå. På maskinen her er alt åpent. `?gratis` viser gratisdelen. Utgaven som legges ut («nett.py ut»), har ikke det låste innholdet i filene. */
export const Tilgang = { GRATIS: 2, get full() { return !Innhold.gratis && (Kobling.alt ? Kobling.tilgang : LOKAL && !Arg.has('gratis')); }, apent: k => Tilgang.full || k.nr < Tilgang.GRATIS, gratis: q => q.kap === 'skiltq' || Innhold.kapitler.slice(0, Tilgang.GRATIS).some(k => k.id === q.kap) };

// ---------- Hvordan du liker å lese
export const Lesing = {
  skrift: 'vanlig', bunn: 'hvit', storrelse: 0, luft: false, lesSelv: false, rolig: false, bokfart: 1, navn: '', ...lagret('lesing', {}),
  get bevegelse() { return !this.rolig && !matchMedia('(prefers-reduced-motion: reduce)').matches; },
  sett(x) { Object.assign(this, x); const { skrift, bunn, storrelse, luft, lesSelv, rolig, bokfart, navn } = this; lagre('lesing', { skrift, bunn, storrelse, luft, lesSelv, rolig, bokfart, navn }); this.bruk(); },
  bruk() { const e = document.documentElement; e.dataset.skrift = this.skrift; e.dataset.bunn = this.bunn; e.dataset.storrelse = this.storrelse; e.dataset.luft = this.luft ? 1 : 0; e.dataset.rolig = this.bevegelse ? 0 : 1; document.querySelector('meta[name=theme-color]')?.setAttribute('content', getComputedStyle(e).getPropertyValue('--bak').trim()); },
};
export const dunk = bra => { if (!Lesing.rolig) navigator.vibrate?.(bra ? 28 : [24, 70, 34]); };

// ---------- Kapitlenes preg
const TONE = { start: 'F2B872', grunn: '9CC3B5', skilt: 'E9C46A', linjer: 'A9BCCB', vike: 'E79B7C', plass: '9DC1D9', fart: 'F0A868', forbi: 'B9B2D9', parker: '93B7D6', sikt: '8FA3C4', landevei: 'A8C686', andre: 'F0C27B', forer: 'D9A5A0', bil: 'A3BDB5', ansvar: 'B7A9C9', hjelp: 'E88F83', miljo: 'A5CB9A', oppkjoring: 'F2B872' };
const MOTIV = { start: 's_forkjorsvei_a', grunn: 's_gangfelt_c', skilt: 's_rundkjoring_b', linjer: 's_fletting_d', vike: 's_vikeplikt_b', plass: 's_feltskifte_d', fart: 's_avstand_e', forbi: 's_forbikjoring_e', parker: 's_parkering_d', sikt: 's_moterlys_e', landevei: 's_motorvei_d', andre: 's_sykkelforbi_e', forer: 's_forerplass', bil: 's_bilseter', ansvar: 's_hinder_e', hjelp: 's_utrykning_e', miljo: 's_sykkel_b', oppkjoring: 's_hoyre_b' };
export const Preg = {
  tone: k => '#' + (TONE[k] ?? 'A9BCCB'), figur: k => MOTIV[k] ?? 's_t_skolebil',
  film(k) { if (k === 'forer') return 'kjoretur'; const d = Preg.figur(k).split('_'); return d.length === 3 && finnes(Bilder.film(d[1])) ? d[1] : null; },
  topp(k) { const m = Preg.figur(k); const u = m.slice(0, -1); return u.endsWith('_') && finnes(Bilder.bilde(u + 'd')) ? u + 'd' : m; },
  leksjon: l => l.minibilde ?? l.bilde ?? Preg.figur(l.kap.id),
};
