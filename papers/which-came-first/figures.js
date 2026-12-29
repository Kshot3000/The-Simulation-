/* Figures for "Which Came First?". Uses the canvas helpers exposed by assets/anim.js. */
(function () {
  "use strict";
  const { FIGS, C, dot, line, STILL } = window.FIGURES, O = window.ORDER;
  const SUP = "⁰¹²³⁴⁵⁶⁷⁸⁹", up = n => (n < 0 ? "⁻" : "") + String(Math.abs(n)).split("").map(c => SUP[+c]).join("");

  FIGS.order = {
    label: "A histogram of readings of the gap between two events. It is centered on the true gap. Readings below zero name the wrong order and are drawn in gold. With more energy the histogram narrows and fewer readings are wrong.",
    height: W => Math.min(W * .72, 360),
    init(f) { f.x = 3; f.n = new Array(60).fill(0); f.tot = 0; f.bad = 0; f.slider("Energy, in units of ħ/τ", 1, 12, 1, 3, v => { f.x = Math.round(v); f.n.fill(0); f.tot = f.bad = 0; }, v => String(Math.round(v))); },
    draw(f) {
      const g = f.g, p = O.pat[f.x - 1], L = 8, R = f.W - 8, B = f.H - 44, T = 34, X = d => L + (R - L) * (d + 3) / 8, pick = () => { let i; do i = Math.floor(Math.random() * 161); while (Math.random() > p[i]); return 1 + (i - 80) / 20 + (Math.random() - .5) / 20; };
      for (let k = 0; k < (STILL ? 4000 : f.tot < 6000 ? 12 : 0); k++) { if (STILL && f.tot >= 4000) break; const d = pick(); f.tot++; if (d < 0) f.bad++; const b = Math.floor((d + 3) / 8 * 60); if (b >= 0 && b < 60) f.n[b]++; f.last = d; }
      const m = Math.max(8, ...f.n), w = (R - L) / 60;
      f.n.forEach((v, i) => { const d = -3 + (i + .5) * 8 / 60; g.fillStyle = d < 0 ? C.gold : C.blue; const h = (B - T) * v / m; g.fillRect(L + i * w + .5, B - h, w - 1, h); });
      line(g, L, B, R, B, C.line, 1.5); line(g, X(0), T - 8, X(0), B + 6, C.ink, 1.5); if (!STILL && f.tot < 6000) dot(g, X(f.last), T - 12, 4, f.last < 0 ? C.gold : C.blue);
      f.text("B seems first", X(0) - 8, 14, { align: "right" }); f.text("A seems first", X(0) + 8, 14); 
      [[-2, "−2τ"], [0, "0"], [1, "true gap τ"], [3, "3τ"]].forEach(([d, s]) => f.text(s, X(d), B + 20, { align: "center" }));
      f.say("Wrong order in " + (f.tot ? (100 * f.bad / f.tot).toFixed(f.bad / f.tot < .01 ? 2 : 1) : "0") + "% of " + f.tot.toLocaleString("en-US") + " readings.");
    }
  };

  FIGS.law = {
    label: "Chance of naming the wrong order against energy, on a scale of powers of ten. Two lines, the least possible and the reached, fall at the same rate. The dashed line for telling time runs just above.",
    height: W => Math.min(W * .8, 420),
    init(f) { f.x = 10; f.slider("Energy, in units of ħ/τ", 1, 20, 1, 10, v => { f.x = Math.round(v); }, v => String(Math.round(v))); },
    draw(f) {
      const g = f.g, L = 46, R = f.W - 14, T = 34, B = f.H - 46, X = x => L + (R - L) * x / 20, Y = e => B - (B - T) * (e + 10) / 10;
      f.text("Chance of the wrong order", 0, 14); f.text("energy, in units of ħ/τ", (L + R) / 2, B + 40, { align: "center" });
      [0, -2, -4, -6, -8, -10].forEach(e => { line(g, L, Y(e), R, Y(e), C.line, 1); f.text(e ? "10" + up(e) : "1", L - 8, Y(e) + 4, { align: "right" }); });
      [0, 5, 10, 15, 20].forEach(x => f.text(String(x), X(x), B + 19, { align: x === 20 ? "right" : "center" }));
      const path = (k, c, add, dash) => { g.beginPath(); O.cur.forEach((r, i) => g[i ? "lineTo" : "moveTo"](X(r[0]), Y(r[k] + add))); g.setLineDash(dash || []); g.strokeStyle = c; g.lineWidth = 2.5; g.stroke(); g.setLineDash([]); };
      path(2, C.ink, Math.log10(2), [5, 5]); path(2, C.gold, 0); path(1, C.blue, 0);
      f.text("telling time", X(13.2), Y(O.cur[12][2]) - 18, { color: C.ink }); if (f.W > 500) f.text("reached", X(14.2), Y(O.cur[13][2]) + 20, { align: "right", color: C.ink }); f.text("least possible", X(9), Y(O.cur[9][1]) + 16, { align: "right", color: C.ink });
      const r = O.cur[f.x - 1]; line(g, X(f.x), B, X(f.x), Y(r[2]), C.line, 2); dot(g, X(f.x), Y(r[1]), 6, C.blue); dot(g, X(f.x), Y(r[2]), 6, C.gold);
      const s = e => { const v = Math.pow(10, -e); return v < 1000 ? "1 in " + (v < 10 ? v.toFixed(1) : Math.round(v)) : "1 in " + Number(v.toPrecision(2)).toLocaleString("en-US"); };
      f.say("With this energy the best chance of error lies between " + s(r[1]) + " and " + s(r[2]) + ".");
    }
  };
})();
