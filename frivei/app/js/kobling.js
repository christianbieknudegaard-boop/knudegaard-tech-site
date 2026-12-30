// Koblingen til appen på telefonen. Ingen konto: siden viser en kode, telefonen leser den, og så har begge det samme. Tjenesten ligger i kobling/.
import { Fremgang } from './kjerne.js';
const les = () => { try { return JSON.parse(localStorage.getItem('frivei.kobling')); } catch { return null; } };
const LOKAL = location.hostname === 'localhost'; const TJ = LOKAL && param('kobling') !== null ? `http://localhost:${param('kobling') || 4842}` : document.querySelector('meta[name=kobling]')?.content ?? '';
function param(k) { return new URLSearchParams(location.search).get(k); }
const FELT = ['fullfort', 'husk', 'prover', 'turer', 'steg', 'ferdighet', 'spill', 'provebrukt', 'provedato', 'ovingsprover', 'nullstilt'];
const utvalg = d => Object.fromEntries(FELT.map(k => [k, d[k] ?? null]));
const slag = () => { const u = navigator.userAgent; return /Edg/.test(u) ? 'Edge' : /Firefox|FxiOS/.test(u) ? 'Firefox' : /Chrome|CriOS/.test(u) ? 'Chrome' : /Safari/.test(u) ? 'Safari' : 'Nettleser'; };
async function be(metode, vei, kropp, nokkel = Kobling.k?.nokkel) {
  const r = await fetch(TJ + vei, { method: metode, signal: AbortSignal.timeout?.(15000), headers: { ...(nokkel ? { Authorization: 'Bearer ' + nokkel } : {}), ...(kropp ? { 'Content-Type': 'application/json' } : {}) }, body: kropp ? JSON.stringify(kropp) : undefined });
  if (!r.ok) throw Object.assign(new Error(`kobling: ${r.status}`), { status: r.status }); return r.json();
}
/** Husker nettleseren det som lagres? Uten det glemmer den koblingen med en gang. */
export const kanLagre = () => { try { localStorage.setItem('frivei.prov', '1'); localStorage.removeItem('frivei.prov'); return true; } catch { return false; } };
let jobb = 0, sist = null, gang = null;
/** Vises ikke siden, eller er Fri vei i bruk et annet sted? Da står klokker og filmer. */
export const skjult = () => document.hidden || Kobling.dekket;
export const Kobling = {
  k: les(), finnes: !!TJ, etter: () => {},
  /** Innholdet er hentet med kjøpet fra telefonen. */
  alt: false, mislyktes: false,
  /** Én enhet om gangen: dekket når en annen er i bruk. ta: brukeren har valgt «Fortsett her». */
  dekket: false, ta: false, dekk: () => {}, bruk: () => !document.hidden,
  plass(her, tok) { if (tok) this.ta = false; if (this.ta || (!her && !this.bruk())) return; if (this.dekket === !her) return; this.dekket = !her; this.dekk(this.dekket); document.dispatchEvent(new Event('dekket')); },
  get koblet() { return !!this.k?.nokkel; }, get tilgang() { return this.k?.apen ?? (this.k?.tilgang ?? 0) > Date.now(); }, get enheter() { return this.k?.enheter ?? []; },
  sett(k) { this.k = k; try { k ? localStorage.setItem('frivei.kobling', JSON.stringify(k)) : localStorage.removeItem('frivei.kobling'); } catch { /* privat vindu */ } },
  hentIgjen() { this.k = les(); if (!this.koblet) this.plass(true, true); },
  /** Hele innholdet for den som har kjøpt i appen. Alt eller ingenting, så ikke noe av det passer dårlig sammen. */
  async innhold(navn) {
    this.alt = this.mislyktes = false; if (!TJ || !this.koblet || !this.tilgang) return null;
    try { const u = await Promise.all(navn.map(async n => (await this.fil(n)).json())); this.alt = true; return u; } catch (e) { this.mislyktes = e.status !== 402 && e.status !== 401; if (e.status === 401) this.sett(null); if (e.status === 402) this.sett({ ...this.k, apen: false }); return null; }
  },
  async fil(n) { const r = await fetch(`${TJ}/innhold/${n}`, { signal: AbortSignal.timeout?.(15000), headers: { Authorization: 'Bearer ' + this.k.nokkel } }); if (!r.ok) throw Object.assign(new Error(`innhold: ${r.status}`), { status: r.status }); return r; },
  ny: () => be('POST', '/ny', { slag: slag() }, null),
  /** null så lenge telefonen ikke har svart. */
  async sporre(n) { const r = await be('GET', '/ny/' + n.kode, null, n.hemmelig); if (!r.nokkel) return null; this.sett({ nokkel: r.nokkel, grunn: 0, versjon: -1, tilgang: 0, enheter: [] }); sist = null; Fremgang.endre(d => { d.startet = true; }); this.ta = true; await this.synk(); return true; },
  async fra(id) { await be('DELETE', '/enhet' + (id ? '/' + id : '')); if (id) await this.synk(); else { this.sett(null); this.plass(true, true); } },
  /** Sier fra at noe er endret. Mange svar etter hverandre blir én sending. */
  endret() { if (!this.koblet || !TJ) return; jobb ||= setTimeout(() => { jobb = 0; this.synk(); }, 20000); },
  /** Sender det som er gjort her, og henter det de andre har gjort. Feiler det, prøves det igjen neste gang. */
  /** Siden lukkes eller skjules: gi fra deg plassen med en gang, også om resten ikke rekker fram. */
  slipp() { if (TJ && this.koblet && !this.bruk()) fetch(TJ + '/synk', { method: 'POST', keepalive: true, headers: { Authorization: 'Bearer ' + this.k.nokkel, 'Content-Type': 'application/json' }, body: JSON.stringify({ versjon: this.k.versjon, bruk: false }) }).catch(() => {}); },
  fortsett() { this.ta = true; return (gang ?? Promise.resolve()).then(() => this.synk()); },
  synk() { return gang ??= (async () => { try { navigator.locks ? await navigator.locks.request('frivei-synk', () => this.synkNa()) : await this.synkNa(); } catch (e) { if (e.status === 401) { const hadde = this.alt; this.sett(null); this.plass(true, true); this.etter(hadde); } } finally { gang = null; } })(); },
  async synkNa() {
    clearTimeout(jobb); jobb = 0; if (!TJ || !this.koblet) return; Fremgang.klargjor(); this.hentIgjen(); if (!this.koblet) return;      // en annen fane kan ha lagret noe i mellomtiden
    for (let n = 0, send = false; n < 6; n++) {
      const mitt = JSON.stringify(utvalg(Fremgang.d)); const k = this.k, tok = this.ta; const x = await be('POST', '/synk', { grunn: k.grunn, versjon: k.versjon, bruk: this.bruk(), ...(tok ? { ta: true } : {}), ...(send || mitt !== sist ? { d: JSON.parse(mitt) } : {}) }); if (this.k?.nokkel !== k.nokkel) return; this.plass(x.her !== false, tok);
      if (x.send) { send = true; continue; } const apen = x.apen ?? x.tilgang > Date.now(), ble = apen && !this.alt && !this.mislyktes, hadde = this.tilgang || this.alt;
      if (x.likt) { this.sett({ ...k, versjon: x.versjon, tilgang: x.tilgang, apen, enheter: x.enheter }); return this.etter(ble || (hadde && !this.tilgang)); }
      if (JSON.stringify(utvalg(Fremgang.d)) !== mitt) { send = true; continue; }      // du rakk å svare på noe imens. Svaret forkastes, og tjenesten regner fra det vi sendte
      Object.assign(Fremgang.d, x.d); if (!Fremgang.d.provedato) Fremgang.d.dagsmal = null; Fremgang.lagreNa(true); this.sett({ ...k, grunn: x.grunn, versjon: x.versjon, tilgang: x.tilgang, apen, enheter: x.enheter }); sist = JSON.stringify(utvalg(Fremgang.d)); return this.etter(ble || (hadde && !this.tilgang), mitt !== sist);
    }
  },
};
