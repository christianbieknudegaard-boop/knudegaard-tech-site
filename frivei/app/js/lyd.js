// Opplesingen: de samme opptakene som i appene, med markering av ordet som leses. Ett klipp hentes om gangen fra lydpakken.
import { Kobling } from './kobling.js';
import { Sprak, L, MEDIA, Lydplan, Lesing, locale } from './kjerne.js';
const ogg = !!document.createElement('audio').canPlayType('audio/ogg; codecs="opus"');      // Safari før 18.4 kan ikke Ogg, men kan CAF. Lyden inni er den samme.
const lager = new Map();       // nøkkel -> { url, ord }
const apne = {};
async function bit(url, a, b) { const r = await fetch(url, { headers: { Range: `bytes=${a}-${b - 1}` } }); if (r.status !== 206) throw new Error(`lyd: ${r.status}`); return r.arrayBuffer(); }
/** Hvor hvert klipp ligger. Oppsett: se verktoy/sky.py */
async function pakke() {
  const n = `lyd_${Sprak.en ? 'en' : 'nb'}${ogg ? '' : '_caf'}`;
  return apne[n] ??= (async () => { const r = await (Kobling.alt ? Kobling.fil(n + '.indeks') : fetch(`data/${n}.indeks`)); if (!r.ok) throw new Error(`lydindeks: ${r.status}`); const v = new DataView(await r.arrayBuffer()); return { v, antall: v.getUint32(4, true), pakker: Lydplan[ogg ? 'ogg' : 'caf'][Sprak.en ? 'en' : 'nb'] }; })().catch(e => { delete apne[n]; throw e; });
}
function finn(p, k) { const m = BigInt('0x' + k); let a = 0, z = p.antall; while (a < z) { const i = (a + z) >> 1; if (p.v.getBigUint64(8 + 24 * i) < m) a = i + 1; else z = i; } return a < p.antall && p.v.getBigUint64(8 + 24 * a) === m ? a : -1; }
async function klipp(k) {
  const n = (Sprak.en ? 'e' : 'n') + k; if (lager.has(n)) return lager.get(n);
  const p = await pakke(); const i = finn(p, k); if (i < 0) return null; const o = 8 + 24 * i; const ant = p.v.getUint16(o + 10, true), pos = p.v.getUint32(o + 12, true), len = p.v.getUint32(o + 16, true);
  const b = await bit(`${MEDIA}/${p.pakker[p.v.getUint16(o + 8, true)]}`, pos, pos + len + 12 * ant); const w = new DataView(b, len); const ord = []; for (let j = 0; j < ant; j++) ord.push([w.getUint32(12 * j, true), w.getUint16(12 * j + 4, true), w.getUint32(12 * j + 6, true), w.getUint16(12 * j + 10, true)]);
  const x = { url: URL.createObjectURL(new Blob([b.slice(0, len)], { type: ogg ? 'audio/ogg' : 'audio/x-caf' })), ord }; lager.set(n, x);
  if (lager.size > 60) { const [g, y] = lager.entries().next().value; URL.revokeObjectURL(y.url); lager.delete(g); }
  return x;
}
export async function nokkel(tekster) { const h = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(tekster.join('\n'))); return Array.from(new Uint8Array(h, 0, 8), x => x.toString(16).padStart(2, '0')).join(''); }

/** Et stille klipp. Det gamle klippet skal ikke høres mens det nye hentes. */
const STILLE = (() => { const n = 24000, b = new Uint8Array(44 + n).fill(128), v = new DataView(b.buffer); [...'RIFF'].forEach((c, i) => b[i] = c.charCodeAt()); v.setUint32(4, 36 + n, true); [...'WAVEfmt '].forEach((c, i) => b[8 + i] = c.charCodeAt()); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, 8000, true); v.setUint32(28, 8000, true); v.setUint16(32, 1, true); v.setUint16(34, 8, true); [...'data'].forEach((c, i) => b[36 + i] = c.charCodeAt()); v.setUint32(40, n, true); return URL.createObjectURL(new Blob([b], { type: 'audio/wav' })); })();
const a = new Audio(); a.preload = 'auto'; let runde = 0, ord = [], ider = [], rest = [], raf = 0, siste = null;
const lyttere = new Set();
export const Opplesing = {
  aktiv: null, ord: null, spiller: false, nokkel: null, deler: null, bok: false, narFerdig: null, laster: false,
  get tid() { return a.currentTime || 0; }, get lengde() { return isFinite(a.duration) ? a.duration : 0; },
  lytt(f) { lyttere.add(f); return () => lyttere.delete(f); },
  si() { for (const f of [...lyttere]) f(this); },
  harOpptak: async k => { try { return finn(await pakke(), k) >= 0; } catch { return false; } },
  /** Hver del har en id. Teksten med samme id på skjermen får markert ordet som leses. */
  async les(d, { bok = false, tittel = '' } = {}) {
    this.stopp(); d = d.filter(x => x[1]); if (!d.length) return; const r = ++runde; this.deler = d; this.bok = bok; if (!bok) this.narFerdig = null; this.aktiv = d[0][0]; this.laster = true; this.si();
    a.muted = false; a.src = STILLE; const lov = a.play().catch(() => {}); void lov;        // knytter lyden til trykket, ellers sier noen nettlesere nei når klippet er hentet
    try {
      const hel = await nokkel(d.map(x => x[1])); if (r !== runde) return;
      if (await this.harOpptak(hel)) { if (r === runde) await this.spill(hel, d.map(x => x[0]), r); }
      else { const b = await Promise.all(d.map(async (x, i) => { const k = i ? await nokkel([d[0][1], x[1]]) : null; return [x[0], k && await this.harOpptak(k) ? k : await nokkel([x[1]])]; }));      // et svar er lest inn sammen med spørsmålet, andre tekster alene
        const har = d.length > 1 && (await Promise.all(b.map(x => this.harOpptak(x[1])))).every(Boolean); if (r !== runde) return; if (har) { rest = b.slice(1); await this.spill(b[0][1], [b[0][0]], r); } else tale(d, r); }
      if (tittel && 'mediaSession' in navigator) medie(tittel);
    } catch (e) { console.error('opplesing', e); if (r === runde) { this.stopp(); feil?.(); } }
  },
  async spill(k, id, r) {
    const c = await klipp(k); if (r !== runde) return; if (!c) return this.stopp(); ord = c.ord; ider = id; this.nokkel = k; a.src = c.url; a.playbackRate = a.defaultPlaybackRate = Lesing.bokfart; a.preservesPitch = true; this.laster = false;
    if (rest.length) klipp(rest[0][1]).catch(() => {}); await a.play().catch(e => { if (e.name !== 'AbortError') { this.spiller = false; this.si(); } });
  },
  pause() { a.pause(); }, fortsett() { if (this.nokkel) a.play().catch(() => {}); },
  ga(t) { if (this.nokkel) { a.currentTime = Math.min(Math.max(0, t), Math.max(0, this.lengde - .1)); merk(); } }, hopp(s) { this.ga(this.tid + s); },
  fart(x) { Lesing.sett({ bokfart: x }); a.playbackRate = a.defaultPlaybackRate = x; this.si(); },
  stopp() { runde++; rest = []; cancelAnimationFrame(raf); speechSynthesis?.cancel(); if (this.nokkel || this.aktiv || this.laster) { this.nokkel = null; a.pause(); this.spiller = false; this.laster = false; this.aktiv = null; this.ord = null; this.deler = null; this.bok = false; this.si(); } },
  settFeil(f) { feil = f; },
};
let feil = null;
function merk() {
  const o = Opplesing; const h = a.currentTime * 1000 + 40; let x = 0, z = ord.length; while (x < z) { const m = (x + z) >> 1; if (ord[m][0] <= h) x = m + 1; else z = m; }
  const w = ord[Math.max(0, x - 1)]; const i = w ? ider[Math.min(w[1], ider.length - 1)] : ider[0]; if (siste !== w || o.aktiv !== i) { siste = w; o.aktiv = i; o.ord = w ? [w[2], w[3]] : null; o.si(); }
}
const tikk = () => { if (!Opplesing.spiller || !Opplesing.nokkel) return; merk(); for (const f of [...lyttere]) f.tikk?.(); raf = requestAnimationFrame(tikk); };
a.addEventListener('play', () => { if (!Opplesing.nokkel) return; Opplesing.spiller = true; Opplesing.si(); cancelAnimationFrame(raf); tikk(); });
a.addEventListener('playing', () => { if (Opplesing.nokkel && !Opplesing.spiller) { Opplesing.spiller = true; Opplesing.si(); cancelAnimationFrame(raf); tikk(); } });
a.addEventListener('pause', () => { if (!Opplesing.nokkel || a.ended) return; Opplesing.spiller = false; Opplesing.si(); });
a.addEventListener('timeupdate', () => { if (Opplesing.nokkel) merk(); });
a.addEventListener('ended', async () => { const o = Opplesing; if (!o.nokkel || !a.ended) return; if (rest.length) { const [id, k] = rest.shift(); await o.spill(k, [id], runde).catch(() => o.stopp()); return; } const g = o.narFerdig; o.stopp(); g?.(); });
/** Stemmen i nettleseren, bare for tekster uten opptak. */
function tale(d, r) {
  const o = Opplesing; o.laster = false; if (!('speechSynthesis' in window)) return o.stopp();
  d.forEach(([id, t], i) => { const u = new SpeechSynthesisUtterance(t); u.lang = locale(); u.rate = Lesing.bokfart; u.onstart = () => { if (r === runde) { o.aktiv = id; o.ord = null; o.si(); } }; u.onboundary = e => { if (r === runde && e.name !== 'sentence') { o.ord = [e.charIndex, e.charLength || (/^\S+/.exec(t.slice(e.charIndex))?.[0].length ?? 0)]; o.si(); } }; u.onend = u.onerror = () => { if (r === runde && i === d.length - 1) { const g = o.narFerdig; o.stopp(); g?.(); } }; speechSynthesis.speak(u); });
}
function medie(tittel) { const m = navigator.mediaSession; m.metadata = new MediaMetadata({ title: tittel, artist: 'Fri vei', artwork: [{ src: 'ikon-512.png', sizes: '512x512', type: 'image/png' }] }); const s = (n, f) => { try { m.setActionHandler(n, f); } catch { /* finnes ikke her */ } }; s('play', () => Opplesing.fortsett()); s('pause', () => Opplesing.pause()); s('seekbackward', () => Opplesing.hopp(-15)); s('seekforward', () => Opplesing.hopp(15)); }
