/* Figures for "An Observer's Time". Uses the canvas helpers exposed by assets/anim.js. */
(function () {
  "use strict";
  const { FIGS, C, dot, line, STILL } = window.FIGURES, TAU = Math.PI * 2;

  FIGS.world = {
    label: "A dial of twenty-four moments. A gold hand marks the true one. Blue bars show how likely each answer is for the chosen observer. With more entanglement the bars gather at the hand.",
    height: W => Math.min(W * .86, 450),
    init(f) { f.i = 3; f.slider("Observer's entanglement", 0, 6, 1, 3, v => { f.i = Math.round(v); }, v => { const n = Math.round(v); return n + (n === 1 ? " unit" : " units"); }); },
    draw(f) {
      const g = f.g, M = 24, cx = f.W / 2, cy = f.H / 2, R = f.H / 2 - 14, r0 = R * .3, at = STILL ? 3 : Math.floor(f.t / 1.2) % M, p = GUESS[f.i][at];
      dot(g, cx, cy, R, C.panel);
      p.forEach((v, h) => { const a = h / M * TAU - Math.PI / 2, r = r0 + (R - r0) * Math.min(1, v); g.beginPath(); g.arc(cx, cy, Math.max(r, r0 + 1.5), a - .11, a + .11); g.arc(cx, cy, r0, a + .11, a - .11, true); g.closePath(); g.fillStyle = C.blue; g.fill(); });
      const a = at / M * TAU - Math.PI / 2; line(g, cx, cy, cx + Math.cos(a) * R, cy + Math.sin(a) * R, C.gold, 3); dot(g, cx, cy, 6, C.gold);
      const A = GUESS[f.i].reduce((s, r, k) => s + r[k], 0);
      f.say(f.i === 0 ? "No entanglement: every moment looks the same. For this observer there is no time." : "This observer can tell apart about " + A.toFixed(A < 10 ? 1 : 0) + " of the 24 moments. The universe is the same for all of them.");
    }
  };

  FIGS.rules = {
    label: "Moments told apart against the size of the observer's record, in a universe of ten units. Under rule one the count rises with the observer and stops at the size of the universe. Under rule two everything together always tells at least the size of the universe, while the observer's own record tells almost nothing until it is larger than the universe.",
    height: W => Math.min(W * .95, 470),
    init(f) { f.n = f.s = 5; f.slider("Observer's record", 0, 20, 1, 5, v => { f.n = Math.round(v); }, v => Math.round(v) + (Math.round(v) === 1 ? " unit" : " units")); },
    draw(f, dt) {
      f.s = STILL ? f.n : f.s + (f.n - f.s) * Math.min(1, (dt || 0) * 7);
      const g = f.g, U = 10, L = 44, R = f.W - 14, T = 74, B = f.H - 46, X = n => L + (R - L) * n / 20, Y = e => B - (B - T) * e / 31,
        h = k => { const a = Math.min(10, Math.abs(k)), i = Math.min(9, Math.floor(a)); return SHARE[i] + (SHARE[i + 1] - SHARE[i]) * (a - i); },
        C1 = n => Math.min(n, U) + Math.log2(h(n - U)), C2 = n => n + U, C3 = n => n === 0 ? 0 : 2 * Math.log2(1 + Math.pow(2, (n - U) / 2)),
        sets = [[C1, C.blue, "Rule 1, all copies"], [C2, C.gold, "Rule 2, everything together"], [C3, C.ink, "Rule 2, own record only"]];
      f.text("Moments told apart, in powers of two", 0, 14);
      sets.forEach(([, c, s], i) => { const x = f.W > 560 ? [0, 170, 390][i] : 0, y = f.W > 560 ? 38 : 32 + i * 15; dot(g, x + 5, y - 4, 4, c); f.text(s, x + 15, y, { color: C.ink }); });
      [0, 10, 20, 30].forEach(e => { line(g, L, Y(e), R, Y(e), C.line, 1); f.text(String(e), L - 8, Y(e) + 4, { align: "right" }); });
      [0, 5, 10, 15, 20].forEach(n => f.text(String(n), X(n), B + 19, { align: "center" })); f.text("size of the observer's record, in units", (L + R) / 2, B + 40, { align: "center" });
      g.setLineDash([4, 5]); line(g, X(U), T, X(U), B, C.line, 2); g.setLineDash([]);
      sets.forEach(([F, c]) => { g.beginPath(); for (let n = 0; n <= 20.001; n += .1) n ? g.lineTo(X(n), Y(F(n))) : g.moveTo(X(n), Y(F(n))); g.strokeStyle = c; g.lineWidth = 2.5; g.stroke(); dot(g, X(f.s), Y(F(f.s)), 6, c); });
      const v = Math.pow(2, C3(f.n)); f.say("The universe has 10 units (dashed line). Under rule 2 this observer's own record tells apart " + (v < 1.05 ? "almost nothing." : "about " + (v < 20 ? v.toFixed(1) : Math.round(v)) + (v < 1.95 ? ", close to nothing." : " moments.")));
    }
  };

  FIGS.grow = {
    label: "Moments told apart against the length of history, for four observers. Each curve rises with the history and then levels off at the observer's own limit.",
    height: W => Math.min(W * .78, 420),
    init(f) { f.k = STILL ? 1 : 0; },
    live: f => f.k < 1,
    draw(f, dt) {
      f.k = STILL ? 1 : Math.min(1, f.k + dt / 3);
      const g = f.g, L = 40, R = f.W - 14, T = 30, B = f.H - 46, X = m => L + (R - L) * (Math.log2(m) - 1) / 9, Y = a => B - (B - T) * (Math.log2(a) - 0) / 6.4;
      f.text("Moments the observer can tell apart", 0, 14); f.text("moments in the history", (L + R) / 2, B + 40, { align: "center" });
      [1, 2, 4, 8, 16, 32, 64].forEach(v => { line(g, L, Y(v), R, Y(v), C.line, 1); f.text(String(v), L - 8, Y(v) + 4, { align: "right" }); });
      [2, 8, 32, 128, 512].forEach(m => f.text(String(m), X(m), B + 19, { align: "center" }));
      const end = 1 + 9 * f.k;
      GROW.forEach(([d, P], i) => { const c = i % 2 ? C.gold : C.blue; g.beginPath(); let last = P[0];
        P.forEach(([m, a], j) => { if (Math.log2(m) <= end + 1e-9) { j ? g.lineTo(X(m), Y(a)) : g.moveTo(X(m), Y(a)); last = [m, a]; } }); g.strokeStyle = c; g.lineWidth = 2.5; g.stroke();
        P.forEach(([m, a]) => { if (Math.log2(m) <= end + 1e-9) dot(g, X(m), Y(a), 3.5, c); });
        if (f.k >= 1) f.text(Math.log2(d) + " units", R, Y(d) - 8, { align: "right", color: C.ink }); });
      f.say("Each observer levels off at two to the power of its own entanglement, however long the history gets.");
    }
  };
})();
