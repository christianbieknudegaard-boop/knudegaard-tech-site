// Lager en QR-kode (versjon 4, feilretting M) av en kort lenke. 33 × 33 ruter, svarte er true. Høyst 62 tegn.
const EXP = [], LOG = []; for (let i = 0, x = 1; i < 255; i++) { EXP[i] = x; LOG[x] = i; x <<= 1; if (x & 256) x ^= 285; }
const gang = (a, b) => a && b ? EXP[(LOG[a] + LOG[b]) % 255] : 0;
function rette(d, n) { let g = [1]; for (let i = 0; i < n; i++) { const h = [...g, 0]; g.forEach((v, j) => { h[j + 1] ^= gang(v, EXP[i]); }); g = h; } const r = [...d, ...Array(n).fill(0)]; for (let i = 0; i < d.length; i++) { const f = r[i]; if (f) g.forEach((v, j) => { r[i + j] ^= gang(v, f); }); } return r.slice(d.length); }
const MASKE = [(y, x) => (y + x) % 2, y => y % 2, (y, x) => x % 3, (y, x) => (y + x) % 3, (y, x) => ((y >> 1) + Math.floor(x / 3)) % 2, (y, x) => y * x % 2 + y * x % 3, (y, x) => (y * x % 2 + y * x % 3) % 2, (y, x) => ((y + x) % 2 + y * x % 3) % 2];
export function qr(tekst) {
  const b = [...new TextEncoder().encode(tekst)]; if (b.length > 62) throw new Error('for lang'); const N = 33;
  let s = '0100' + b.length.toString(2).padStart(8, '0') + b.map(x => x.toString(2).padStart(8, '0')).join('') + '0000'; s = s.slice(0, 512); s = s.padEnd(Math.ceil(s.length / 8) * 8, '0'); const d = s.match(/.{8}/g).map(x => parseInt(x, 2)); for (let i = 0; d.length < 64; i++) d.push(i % 2 ? 17 : 236);
  const bl = [d.slice(0, 32), d.slice(32)], re = bl.map(x => rette(x, 18)); const alt = []; for (let i = 0; i < 32; i++) alt.push(bl[0][i], bl[1][i]); for (let i = 0; i < 18; i++) alt.push(re[0][i], re[1][i]); const bits = alt.map(x => x.toString(2).padStart(8, '0')).join('') + '0000000';
  const m = Array.from({ length: N }, () => Array(N).fill(null)); const sett = (y, x, v) => { if (y >= 0 && x >= 0 && y < N && x < N) m[y][x] = !!v; };
  for (const [oy, ox] of [[0, 0], [0, N - 7], [N - 7, 0]]) for (let y = -1; y < 8; y++) for (let x = -1; x < 8; x++) sett(oy + y, ox + x, y >= 0 && x >= 0 && y < 7 && x < 7 && (y % 6 === 0 || x % 6 === 0 || (y > 1 && y < 5 && x > 1 && x < 5)));
  for (let y = -2; y < 3; y++) for (let x = -2; x < 3; x++) sett(26 + y, 26 + x, Math.max(Math.abs(y), Math.abs(x)) !== 1); for (let i = 8; i < N - 8; i++) { sett(6, i, i % 2 === 0); sett(i, 6, i % 2 === 0); }
  const form = (g, k) => { let r = k << 10; for (let i = 14; i > 9; i--) if (r >> i & 1) r ^= 1335 << (i - 10); const f = (k << 10 | r) ^ 21522; for (let i = 0; i < 15; i++) { const v = !!(f >> i & 1); if (i < 6) g[i][8] = v; else if (i < 8) g[i + 1][8] = v; else g[N - 15 + i][8] = v; if (i < 8) g[8][N - 1 - i] = v; else if (i < 9) g[8][7] = v; else g[8][14 - i] = v; } g[N - 8][8] = true; };
  form(m, 0); const fast = m.map(r => r.map(v => v !== null)); let i = 0; for (let x = N - 1, opp = true; x > 0; x -= 2, opp = !opp) { if (x === 6) x--; for (let n = 0; n < N; n++) { const y = opp ? N - 1 - n : n; for (const k of [x, x - 1]) if (!fast[y][k]) m[y][k] = bits[i++] === '1'; } }
  let best = null, lavest = Infinity; MASKE.forEach((f, k) => { const g = m.map((r, y) => r.map((v, x) => fast[y][x] ? v : v !== (f(y, x) === 0))); form(g, k); const p = straff(g); if (p < lavest) { lavest = p; best = g; } }); return best;
}
function straff(g) {
  const N = g.length; let p = 0, sv = 0; for (const a of [g, g[0].map((_, x) => g.map(r => r[x]))]) for (const r of a) { let n = 1; for (let i = 1; i <= N; i++) { if (i < N && r[i] === r[i - 1]) n++; else { if (n > 4) p += n - 2; n = 1; } } const t = r.map(v => v ? 1 : 0).join(''); for (const u of ['10111010000', '00001011101']) for (let i = t.indexOf(u); i >= 0; i = t.indexOf(u, i + 1)) p += 40; }
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { if (g[y][x]) sv++; if (y && x && g[y][x] === g[y - 1][x] && g[y][x] === g[y][x - 1] && g[y][x] === g[y - 1][x - 1]) p += 3; } return p + Math.floor(Math.abs(sv / N / N * 20 - 10)) * 10;
}
