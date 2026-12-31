/* Figures for "Memory That Never Miscorrects". Uses the canvas helpers exposed by assets/anim.js.
   The codes are the real ones from codes.json (via data.js); nothing here is drawn by hand. */
(function () {
  "use strict";
  const { FIGS, C, dot, line, STILL } = window.FIGURES, M = window.MEMDATA;
  const hex = a => a.map(h => parseInt(h, 16));

  function decoder(cols) {
    const t = new Map();
    cols.forEach((c, i) => t.set(c, [i]));
    for (let i = 0; i + 1 < cols.length; i++) t.set(cols[i] ^ cols[i + 1], [i, i + 1]);
    return flips => {
      let s = 0; flips.forEach(i => { s ^= cols[i]; });
      if (!t.has(s)) return { kind: "flagged", fix: [] };
      const fix = t.get(s), wrong = flips.filter(i => !fix.includes(i)).concat(fix.filter(i => !flips.includes(i)));
      return { kind: wrong.length ? "wrong" : "fixed", fix, wrong };
    };
  }
  const CODES = [
    { name: "The usual way: 7 check bits", cols: hex(M.usual) },
    { name: "This paper: 9 check bits", cols: hex(M.ours) }
  ].map(c => Object.assign(c, { dec: decoder(c.cols), n: c.cols.length }));

  function strike(kind, n) {
    const i = Math.floor(Math.random() * n);
    if (kind === 0) return [i];
    if (kind === 1) { const a = Math.min(i, n - 2); return [a, a + 1]; }
    let j; do j = Math.floor(Math.random() * n); while (Math.abs(j - i) < 2); return [Math.min(i, j), Math.max(i, j)];
  }

  FIGS.strike = {
    label: "Two rows of memory cells, one for a usual error-correcting code and one for this paper's code. Radiation flips one or two cells. The usual code often 'repairs' the wrong cells when two cells far apart flip. This paper's code always flags that case instead.",
    height: W => { const ch = Math.min(34, (W - 12) / 41 * 1.6); return 2 * ch + 150; },
    init(f) {
      f.kind = 2; f.phase = 0; f.tally = { apart: 0, wrongUsual: 0, flagOurs: 0 }; f.cycle = [2, 1, 2, 0, 2]; f.ci = 0;
      const go = k => { f.kind = k; f.new(); };
      f.new = () => {
        f.hits = CODES.map(c => strike(f.kind, c.n)); f.res = CODES.map((c, i) => c.dec(f.hits[i])); f.phase = 0; f.counted = false;
        if (STILL) { // a fixed, typical case: two cells apart, which the usual code miscorrects
          for (let k = 0; k < 500; k++) { const h = strike(2, CODES[0].n), r = CODES[0].dec(h); if (r.kind === "wrong") { f.hits[0] = h; f.res[0] = r; break; } }
          f.phase = 3;
        }
      };
      f.button("One cell", () => go(0)); f.button("Two side by side", () => go(1)); f.button("Two far apart", () => go(2));
      f.new();
    },
    draw(f, dt) {
      const g = f.g, L = 6, R = f.W - 6, cw = (R - L) / 41, ch = Math.min(34, cw * 1.6);
      if (!STILL) { f.phase += dt / 1.1; if (f.phase > 3.6) { f.kind = f.cycle[f.ci++ % f.cycle.length]; f.new(); } }
      if (f.phase >= 2 && !f.counted) {
        f.counted = true;
        if (f.kind === 2) { f.tally.apart++; if (f.res[0].kind === "wrong") f.tally.wrongUsual++; if (f.res[1].kind === "flagged") f.tally.flagOurs++; }
      }
      CODES.forEach((c, k) => {
        const y = 30 + k * (ch + 78), hits = f.hits[k], res = f.res[k];
        f.text(c.name + " (" + c.n + " cells)", L, y - 10, { bold: true, color: C.ink, size: 14 });
        for (let i = 0; i < c.n; i++) {
          const x = L + i * cw, hit = hits.includes(i), wrong = f.phase >= 2 && res.kind === "wrong" && res.wrong.includes(i);
          const fixedBack = f.phase >= 2 && res.kind !== "flagged" && res.fix.includes(i) && hit;
          g.fillStyle = wrong ? C.gold : hit && f.phase >= 1 && !fixedBack ? C.gold : C.panel;
          g.fillRect(x + 1, y, cw - 2, ch);
          if (fixedBack) { g.strokeStyle = C.blue; g.lineWidth = 2.5; g.strokeRect(x + 2, y + 1, cw - 4, ch - 2); }
          if (wrong) { line(g, x + 4, y + 4, x + cw - 4, y + ch - 4, C.ink, 2); line(g, x + cw - 4, y + 4, x + 4, y + ch - 4, C.ink, 2); }
        }
        if (f.phase < 1 && !STILL) hits.forEach(i => { const x = L + (i + .5) * cw, yy = y - 30 + 30 * f.phase; line(g, x, yy - 18, x, yy, C.gold, 2); dot(g, x, yy, 3, C.gold); });
        if (f.phase >= 2) {
          const sm = f.W < 520, msg = res.kind === "fixed" ? "Repaired correctly." : res.kind === "flagged" ? (sm ? "Flagged: cannot repair. The system knows." : "Flagged: cannot repair, so the system knows and can reload or stop.") : (sm ? "Wrong cells 'repaired'. " + res.wrong.length + " now wrong, silently." : "Silently 'repaired' the wrong cells. Now " + res.wrong.length + " cells are wrong and nobody knows.");
          f.text(msg, L, y + ch + 22, { color: res.kind === "wrong" ? C.gold : C.ink, size: sm ? 12 : 13, bold: res.kind === "wrong" });
          if (res.kind === "flagged") { g.strokeStyle = C.blue; g.lineWidth = 2; g.setLineDash([5, 4]); g.strokeRect(L - 2, y - 4, c.n * cw + 4, ch + 8); g.setLineDash([]); }
        }
      });
      const t = f.tally;
      f.say(STILL ? "Two cells far apart flip. The usual code miscorrects about " + M.usualShare + "% of such hits; this paper's code flags all of them." :
        t.apart ? "Hits on two cells far apart so far: " + t.apart + ". The usual code silently miscorrected " + t.wrongUsual + ". This paper's code flagged " + t.flagOurs + "." :
          "Watch what each code does with the same kind of hit.");
    }
  };

  /* Check bits needed, by number of data bits */
  const W8 = [8, 16, 32, 64, 128];
  const OURS = [7, 8, 9, 11, 12], PROVEN = [7, 8, 8, 8, 8], PUB = [null, null, 10, 11, null];
  FIGS.bits = {
    label: "Check bits needed against data bits. Gold: best published codes that never miscorrect, 10 check bits for 32 data bits and 11 for 64. Blue: this paper, 7, 8, 9, 11 and 12. Hollow rings mark the fewest check bits proven possible.",
    height: W => Math.min(W * .7, 380),
    init(f) { f.k = STILL ? 1 : 0; },
    live: f => f.k < 1,
    draw(f, dt) {
      f.k = Math.min(1, f.k + dt / 2.5);
      const g = f.g, L = 40, R = f.W - 16, T = 52, B = f.H - 46, X = i => L + (R - L) * (i + .5) / 5, Y = v => B - (B - T) * (v - 6) / 7;
      for (let v = 6; v <= 13; v++) { line(g, L, Y(v), R, Y(v), C.line, 1); f.text(String(v), L - 8, Y(v) + 4, { align: "right" }); }
      W8.forEach((w, i) => f.text(String(w), X(i), B + 20, { align: "center" }));
      f.text("check bits", 0, 14); f.text("data bits in each word", (L + R) / 2, B + 40, { align: "center" });
      W8.forEach((w, i) => {
        const show = f.k * 5 > i;
        if (!show) return;
        g.beginPath(); g.arc(X(i), Y(PROVEN[i]), 9, 0, 7); g.strokeStyle = C.ink; g.lineWidth = 1.5; g.stroke();
        if (PUB[i]) { dot(g, X(i) - 7, Y(PUB[i]), 7, C.gold); }
        dot(g, X(i) + (PUB[i] ? 7 : 0), Y(OURS[i]), 7, C.blue);
      });
      const ly = 36, lx = f.W > 640 ? L + 110 : L;
      dot(g, lx, ly - 4, 5, C.gold); f.text("best published", lx + 9, ly);
      dot(g, lx + 124, ly - 4, 5, C.blue); f.text("this paper", lx + 133, ly);
      if (f.W > 360) { g.beginPath(); g.arc(lx + 230, ly - 4, 6, 0, 7); g.strokeStyle = C.ink; g.lineWidth = 1.5; g.stroke(); f.text(f.W > 460 ? "fewest proven possible" : "proven floor", lx + 241, ly); }
      f.say("For 8 and 16 data bits this paper's codes reach the proven floor. For 32 they need one check bit fewer than the best published code, and one more than the floor proven so far.");
    }
  };

  /* Longest code for each number of check bits */
  const RS = [4, 5, 6, 7, 8, 9, 10, 12];
  const ANY = [5, 7, 12, 20, 30, 46, 67, 142], ANYX = [1, 1, 1, 1, 0, 0, 0, 0];
  const ODD = [4, 6, 10, 15, 23, 37, null, null], ODDX = [1, 1, 1, 1, 0, 0, 0, 0];
  FIGS.growth = {
    label: "The longest code that never miscorrects, against the number of check bits, for columns of any weight (blue) and odd weight only (gold). Filled dots are proven longest; hollow ones are the longest found. Blue is longer from 4 check bits on.",
    height: W => Math.min(W * .72, 400),
    init(f) { f.i = STILL ? 1e9 : 0; },
    live: f => f.i < RS.length + 1,
    draw(f, dt) {
      f.i += dt * 2.2;
      const g = f.g, L = 44, R = f.W - 16, T = 30, B = f.H - 46, X = r => L + (R - L) * (r - 3.5) / 9, Y = n => B - (B - T) * Math.log2(n / 4) / Math.log2(160 / 4);
      [4, 10, 20, 40, 80, 160].forEach(n => { line(g, L, Y(n), R, Y(n), C.line, 1); f.text(String(n), L - 8, Y(n) + 4, { align: "right" }); });
      for (let r = 4; r <= 12; r++) f.text(String(r), X(r), B + 20, { align: "center" });
      f.text("bits in all (data + check), log scale", 0, 14); f.text("check bits", (L + R) / 2, B + 40, { align: "center" });
      const k = Math.min(RS.length, Math.floor(f.i));
      const series = (V, Xs, c, dx) => { for (let i = 0; i < k; i++) { if (V[i] == null) continue; const x = X(RS[i]) + dx, y = Y(V[i]); if (Xs[i]) dot(g, x, y, 6, c); else { g.beginPath(); g.arc(x, y, 5.5, 0, 7); g.strokeStyle = c; g.lineWidth = 2.5; g.stroke(); } } };
      series(ODD, ODDX, C.gold, -4); series(ANY, ANYX, C.blue, 4);
      // what 32 data bits need: n = 32 + r
      g.setLineDash([5, 5]); g.beginPath(); for (let r = 4; r <= 12; r++) g[r === 4 ? "moveTo" : "lineTo"](X(r), Y(32 + r)); g.strokeStyle = C.ink; g.lineWidth = 1.5; g.stroke(); g.setLineDash([]);
      f.text("needed for 32 data bits", X(4.1), Y(36) - 8, { color: C.ink });
      const last = Math.max(0, k - 1);
      f.say(k ? "With " + RS[last] + " check bits: " + (ANYX[last] ? "at most " : "at least ") + ANY[last] + " bits in all with any-weight columns, " + (ODD[last] ? (ODDX[last] ? "at most " : "at least ") + ODD[last] + " with odd-weight columns." : "not searched with odd-weight columns.") : "");
    }
  };
})();
