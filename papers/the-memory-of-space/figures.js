/* Figures for "The Memory of Space". Uses the canvas helpers exposed by assets/anim.js. */
(function () {
  "use strict";
  const { FIGS, C, dot, line, STILL } = window.FIGURES;
  const SUP = "⁰¹²³⁴⁵⁶⁷⁸⁹", up = n => String(n).split("").map(c => SUP[+c]).join("");
  let s = 7; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const P = Array.from({ length: 200 }, () => [rnd(), rnd()]), G = [.47, .52];

  FIGS.cell = {
    label: "A square of spacetime with scattered events and their light lines. A gold cell around one event shrinks as more events are added.",
    height: W => Math.min(W, 420),
    init(f) { f.k = 12; f.s0 = 0; f.slider("Number of other events", 1, 200, 1, 12, v => { f.k = Math.round(v); f.s0 = f.t || 0; }, v => String(Math.round(v))); },
    draw(f) {
      const g = f.g, S = Math.min(f.W, f.H) - 6, x0 = (f.W - S) / 2, X = x => x0 + x * S, Y = t => S + 3 - t * S, n = f.k;
      g.save(); g.beginPath(); g.rect(x0, 3, S, S); g.clip();
      let u0 = -1, u1 = 3, v0 = -2, v1 = 2; const U = G[1] + G[0], V = G[1] - G[0];
      g.globalAlpha = n > 60 ? .35 : .7;
      for (let i = 0; i < n; i++) { const [x, t] = P[i], u = t + x, v = t - x; line(g, X(x - 1), Y(t - 1), X(x + 1), Y(t + 1), C.line, 1); line(g, X(x - 1), Y(t + 1), X(x + 1), Y(t - 1), C.line, 1); if (u < U) u0 = Math.max(u0, u); else u1 = Math.min(u1, u); if (v < V) v0 = Math.max(v0, v); else v1 = Math.min(v1, v); }
      g.globalAlpha = 1; let a = 0; const M = 160; for (let i = 0; i < M; i++) for (let j = 0; j < M; j++) { const x = (i + .5) / M, t = (j + .5) / M, u = t + x, v = t - x; if (u > u0 && u < u1 && v > v0 && v < v1) a++; }
      a /= M * M; if (a < .01) a = (u1 - u0) * (v1 - v0) / 2;
      g.beginPath(); [[u0, v0], [u1, v0], [u1, v1], [u0, v1]].forEach(([u, v], i) => g[i ? "lineTo" : "moveTo"](X((u - v) / 2), Y((u + v) / 2))); g.closePath(); g.globalAlpha = STILL ? .5 : .42 + .16 * Math.sin(f.t * 3); g.fillStyle = C.gold; g.fill(); g.globalAlpha = 1; g.strokeStyle = C.gold; g.lineWidth = 2; g.stroke();
      for (let i = 0; i < n; i++) dot(g, X(P[i][0]), Y(P[i][1]), n > 60 ? 2.5 : 4, C.blue); dot(g, X(G[0]), Y(G[1]), n > 60 ? 3 : 6, C.gold);
      g.restore(); g.strokeStyle = C.line; g.lineWidth = 1.5; g.strokeRect(x0, 3, S, S);
      f.say("The cell holds " + (a > .1 ? Math.round(a * 100) + "%" : "1 part in " + Math.round(1 / a).toLocaleString("en-US")) + " of the square. Saying which cell it is takes about " + (-Math.log2(a)).toFixed(1) + " bits.");
    }
  };

  const K = [6, 8, 10, 12], B3 = [[11.25, 15.20, 19.18, 23.23], [13.58, 19.17, 25.84, 31.37], [14.27, 22.21, 30.60, 38.46]];
  FIGS.slopes = {
    label: "Bits needed to place a new event against the number of events already there, for one, two and three dimensions of space. All three lines are straight, and steeper with more dimensions.",
    height: W => Math.min(W * .8, 400),
    init(f) { f.d = 3; f.slider("Dimensions of space", 1, 3, 1, 3, v => { f.d = Math.round(v); }, v => String(Math.round(v))); },
    draw(f) {
      const g = f.g, L = 34, R = f.W - 34, T = 32, B = f.H - 46, X = k => L + (R - L) * (k - 5.6) / 6.8, Y = b => B - (B - T) * b / 42;
      f.text("Bits to place one event", 0, 14); f.text("events already there", (L + R) / 2, B + 40, { align: "center" });
      [0, 10, 20, 30, 40].forEach(b => { line(g, L, Y(b), R, Y(b), C.line, 1); f.text(String(b), L - 8, Y(b) + 4, { align: "right" }); });
      K.forEach(k => f.text(String(2 ** k), X(k), B + 19, { align: "center" }));
      B3.forEach((r, i) => { const on = i + 1 === f.d, c = on ? C.gold : C.blue; for (let j = 0; j < 3; j++) line(g, X(K[j]), Y(r[j]), X(K[j + 1]), Y(r[j + 1]), c, on ? 3 : 2); r.forEach((b, j) => dot(g, X(K[j]), Y(b), on ? 6 : 4, c)); f.text("d = " + (i + 1), X(12) + 10, Y(r[3]) + 4, { color: C.ink }); });
      f.say(f.d + " dimension" + (f.d > 1 ? "s" : "") + " of space: each doubling of the events adds " + ["2.00", "3.00", "4.05"][f.d - 1] + " bits. The proof says " + (f.d + 1) + ", one for time and " + f.d + " for space.");
    }
  };

  FIGS.bars = {
    label: "Bars for the memory each event needs in worlds with zero to three dimensions of space. The bar for time alone is empty. The others grow in equal steps.",
    height: () => 232,
    init(f) { f.e = 6; f.slider("Number of events", 1, 244, 1, 6, v => { f.e = Math.round(v); }, v => "10" + up(Math.round(v))); },
    draw(f) {
      const g = f.g, b = f.e * Math.log2(10), W = f.W - 74, full = 3 * b;
      ["Time only", "Time and 1 dimension of space", "Time and 2 dimensions of space", "Time and 3 dimensions of space"].forEach((s, d) => { const y = 20 + d * 56; f.text(s, 2, y, { color: C.ink }); for (let i = 0; i < d; i++) { g.fillStyle = i % 2 ? C.gold : C.blue; g.fillRect(2 + W * i * b / full, y + 9, W * b / full - 2, 16); } f.text(d ? Math.round(d * b).toLocaleString("en-US") + " bits" : "0 bits", 8 + W * d * b / full, y + 22, { color: C.ink }); });
      f.say("With 10" + up(f.e) + " events, each dimension of space costs every event " + Math.round(b) + " bits.");
    }
  };
})();
