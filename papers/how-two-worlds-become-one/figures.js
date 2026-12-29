/* Figures for "How Two Worlds Become One". Uses the canvas helpers exposed by assets/anim.js. */
(function () {
  "use strict";
  const { FIGS, C, dot, line, STILL } = window.FIGURES;
  let q = 11; const rnd = () => (q = (q * 16807) % 2147483647) / 2147483647;
  const pts = n => Array.from({ length: n }, () => [rnd(), rnd()]), S = pts(300), A = pts(14), B = pts(14);

  FIGS.merge = {
    label: "A diamond of spacetime with private events of two readers and shared events. Lines join private pairs whose relation is open. They vanish as shared events are added.",
    height: W => Math.min(W, 430),
    init(f) { f.s = 8; f.slider("Shared events", 0, 300, 1, 8, v => { f.s = Math.round(v); }, v => String(Math.round(v))); },
    draw(f) {
      const g = f.g, H = Math.min(f.W, f.H) / 2 - 8, cx = f.W / 2, cy = f.H / 2, XY = p => [cx + (p[0] - p[1]) * H, cy + H - (p[0] + p[1]) * H], s = S.slice(0, f.s);
      g.beginPath(); [[0, 0], [1, 0], [1, 1], [0, 1]].forEach((p, i) => g[i ? "lineTo" : "moveTo"](...XY(p))); g.closePath(); g.strokeStyle = C.line; g.lineWidth = 1.5; g.stroke();
      let open = 0; g.globalAlpha = STILL ? .6 : .5 + .2 * Math.sin(f.t * 2.5);
      A.forEach(a => B.forEach(b => { const sep = [0, 1].map(k => s.some(p => (p[k] - a[k]) * (p[k] - b[k]) < 0)); if (sep[0] && sep[1]) return; open++; line(g, ...XY(a), ...XY(b), C.muted || C.ink, 1.2); }));
      g.globalAlpha = 1; s.forEach(p => dot(g, ...XY(p), f.s > 80 ? 2 : 3.5, C.ink)); A.forEach(p => dot(g, ...XY(p), 6, C.blue)); B.forEach(p => dot(g, ...XY(p), 6, C.gold));
      f.say(open + " of 196 private pairs are still open" + (f.s ? "." : ". With nothing shared, there is no common world."));
    }
  };

  const K = [5, 7, 9, 11], G = [[.0813, .0206, .0047, .00135], [.1046, .0274, .00696, .00188], [.1219, .0336, .00882, .00235]], O = [[.1159, .0542, .0262, .0130], [.1371, .0747, .0437, .0268], [.1268, .0759, .0496, .0321]];
  FIGS.rate = {
    label: "Share of private pairs on which two worlds can differ, against the number of shared events. With known places the line falls as one over the number of shared events in every dimension. The simple reader with order only does worse.",
    height: W => Math.min(W * .8, 400),
    init(f) { f.d = 3; f.slider("Dimensions of space", 1, 3, 1, 3, v => { f.d = Math.round(v); }, v => String(Math.round(v))); },
    draw(f) {
      const g = f.g, L = 50, R = f.W - 16, T = 32, B0 = f.H - 46, X = k => L + (R - L) * (k - 4.5) / 7, Y = v => B0 - (B0 - T) * (Math.log10(v) + 3) / 2.5;
      f.text("Share of pairs", 0, 14); f.text("shared events", (L + R) / 2, B0 + 40, { align: "center" });
      [[.3, "30%"], [.1, "10%"], [.03, "3%"], [.01, "1%"], [.003, "0.3%"], [.001, "0.1%"]].forEach(([v, s]) => { line(g, L, Y(v), R, Y(v), C.line, 1); f.text(s, L - 8, Y(v) + 4, { align: "right" }); });
      K.forEach(k => f.text(String(2 ** k), X(k), B0 + 19, { align: "center" }));
      const path = (r, c, w, a) => { g.globalAlpha = a; for (let j = 0; j < 3; j++) line(g, X(K[j]), Y(r[j]), X(K[j + 1]), Y(r[j + 1]), c, w); g.globalAlpha = 1; };
      G.forEach((r, i) => path(r, C.gold, i + 1 === f.d ? 3 : 1.5, i + 1 === f.d ? 1 : .35)); O.forEach((r, i) => path(r, C.blue, i + 1 === f.d ? 3 : 1.5, i + 1 === f.d ? 1 : .35));
      const a = G[f.d - 1], b = O[f.d - 1]; a.forEach((v, j) => dot(g, X(K[j]), Y(v), 5, C.gold)); b.forEach((v, j) => dot(g, X(K[j]), Y(v), 5, C.blue));
      f.text("order only, simple reader", X(11), Y(.075), { align: "right", color: C.ink }); f.text("places known", X(7.6), Y(.0052), { align: "right", color: C.ink });
      f.say("With 2,048 shared events and " + f.d + " dimension" + (f.d > 1 ? "s" : "") + " of space, at most " + (a[3] * 100).toFixed(2) + "% can differ if places are known. The simple reader is wrong on " + (b[3] * 100).toFixed(1) + "%.");
    }
  };
})();
