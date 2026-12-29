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
