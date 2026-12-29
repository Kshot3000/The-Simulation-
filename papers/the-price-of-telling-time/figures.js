/* Figures for "The Price of Telling Time". Uses the canvas helpers exposed by assets/anim.js. */
(function () {
  "use strict";
  const { FIGS, C, dot, line, STILL } = window.FIGURES, TAU = Math.PI * 2;

  FIGS.beacon = {
    label: "Two clocks with the same number of ticks. The silent one only turns its hand. The other sends out a ring at every tick. Bars below show the least energy each needs. The second bar is longer by a factor equal to the number of ticks.",
    height: W => Math.max(300, Math.min(W * .62, 380)),
    init(f) { f.k = 6; f.slider("Number of ticks", 2, 12, 1, 6, v => { f.k = Math.round(v); }, v => String(Math.round(v))); },
    draw(f) {
      const g = f.g, k = f.k, cy = (f.H - 118) / 2 + 12, R = Math.min(44, f.W * .1), t = STILL ? 2.4 : f.t * 1.1, at = Math.floor(t) % k, xs = [f.W * .25, f.W * .72], mx = Math.min(f.W * .26, cy + 4);
      for (let i = 0; i < 4; i++) { const age = t - Math.floor(t) + i, r = R + age * (mx - R) / 3.2; if (r < mx && Math.floor(t) - i >= 0) { g.globalAlpha = Math.max(0, 1 - (r - R) / (mx - R)); g.beginPath(); g.arc(xs[1], cy, r, 0, TAU); g.strokeStyle = C.gold; g.lineWidth = 2.5; g.stroke(); g.globalAlpha = 1; } }
      xs.forEach((x, q) => { dot(g, x, cy, R, C.panel); for (let i = 0; i < k; i++) { const a = i / k * TAU - Math.PI / 2; dot(g, x + Math.cos(a) * R * .82, cy + Math.sin(a) * R * .82, i === at ? 4.5 : 2.5, i === at ? C.gold : C.blue); }
        const a = at / k * TAU - Math.PI / 2; line(g, x, cy, x + Math.cos(a) * R * .62, cy + Math.sin(a) * R * .62, C.ink, 2.5); });
      const L = 2, W = f.W - 90, e = .5 * (1 - 1 / k), full = 5.5, y0 = f.H - 92;
      [["Silent clock", e, C.blue], ["Clock that announces every tick", k * e, C.gold]].forEach(([s, v, c], i) => { const y = y0 + i * 46; f.text(s, L, y, { color: C.ink }); g.fillStyle = c; g.fillRect(L, y + 8, W * v / full, 14); f.text(v.toFixed(2), L + W * v / full + 8, y + 20, { color: C.ink }); });
      f.say("Least energy, in units of h divided by the time between ticks. With " + k + " ticks the second clock needs " + k + " times as much.");
    }
  };

  const curve = u => [Math.pow(u / Math.sinh(u), 2), u / 2 / Math.pow(Math.sinh(u), 2) - (1 / Math.tanh(u) - 1) / 2];
  FIGS.wrong = {
    label: "Least energy per announced tick against the chance that the reader is right. It rises slowly at first and then steeply, reaching one half at certainty.",
    height: W => Math.min(W * .78, 410),
    init(f) { f.p = .9; f.slider("Chance of being right", .05, 1, .005, .9, v => { f.p = +v; }, v => (+v * 100).toFixed(+v > .99 && +v < 1 ? 1 : 0) + "%"); },
    draw(f) {
      const g = f.g, L = 44, R = f.W - 14, T = 32, B = f.H - 46, X = p => L + (R - L) * p, Y = e => B - (B - T) * e / .55;
      f.text("Energy per tick (1 = h / time between ticks)", 0, 14); f.text("chance that the reader is right", (L + R) / 2, B + 40, { align: "center" });
      [0, .1, .2, .3, .4, .5].forEach(e => { line(g, L, Y(e), R, Y(e), C.line, 1); f.text(e.toFixed(1), L - 8, Y(e) + 4, { align: "right" }); });
      [0, .25, .5, .75, 1].forEach(p => f.text(p * 100 + "%", X(p), B + 19, { align: p === 1 ? "right" : "center" }));
      g.beginPath(); g.moveTo(X(1), Y(.5)); for (let u = .01; u < 9; u += .03) { const [p, e] = curve(u); g.lineTo(X(p), Y(e)); } g.lineTo(X(0), Y(0)); g.strokeStyle = C.blue; g.lineWidth = 2.5; g.stroke();
      let a = 1e-4, b = 12; for (let i = 0; i < 60; i++) { const m = (a + b) / 2; curve(m)[0] > f.p ? a = m : b = m; }
      const e = f.p >= 1 ? .5 : curve(a)[1]; line(g, X(f.p), B, X(f.p), Y(e), C.gold, 2); dot(g, X(f.p), Y(e), 7, C.gold);
      f.say(f.p >= 1 ? "To be always right costs the full price, 0.50." : "The least price is " + e.toFixed(2) + ", which is " + Math.round(e * 200) + "% of the full price.");
    }
  };

  FIGS.agree = {
    label: "The variance of the difference between two clocks over time. It climbs steadily and drops each time a flash is sent, never passing the allowed limit. Least power is needed when half of the allowance is drift.",
    height: W => Math.min(W * .7, 370),
    init(f) { f.q = .5; f.slider("Share of the allowance used by drift", .1, .9, .05, .5, v => { f.q = +v; }, v => Math.round(v * 100) + "%"); },
    draw(f) {
      const g = f.g, q = f.q, L = 58, R = f.W - 14, T = 58, B = f.H - 40, span = 4, t0 = STILL ? 0 : f.t * .35, X = t => L + (R - L) * (t - t0) / span, Y = v => B - (B - T) * v / 1.08;
      line(g, L, Y(1), R, Y(1), C.gold, 2); f.text("limit", L - 8, Y(1) + 4, { align: "right" }); line(g, L, Y(0), R, Y(0), C.line, 1); f.text("0", L - 8, Y(0) + 4, { align: "right" });
      f.text("Variance of the difference", 0, 14); f.text("time", (L + R) / 2, B + 26, { align: "center" });
      g.save(); g.beginPath(); g.rect(L, 18, R - L, B - 18); g.clip(); g.beginPath(); const n0 = Math.floor(t0 / q);
      for (let n = n0; n * q < t0 + span; n++) { n === n0 ? g.moveTo(X(n * q), Y(1 - q)) : g.lineTo(X(n * q), Y(1 - q)); g.lineTo(X((n + 1) * q), Y(1)); } g.strokeStyle = C.blue; g.lineWidth = 2.5; g.stroke();
      const r = 3 + 4.5 * Math.sqrt(q / (1 - q)) ** .7; for (let n = n0; n * q < t0 + span; n++) dot(g, X(n * q), 38, Math.min(12, r), C.gold); g.restore();
      const p = 1.376 / Math.sqrt(q * (1 - q)); f.say("Power needed: " + p.toFixed(2) + " in units of ħD/V¹·⁵" + (Math.abs(q - .5) < .01 ? ", the least for this recipe." : ", " + Math.round((p / 2.752 - 1) * 100) + "% more than the least.") + " Larger dots are flashes with more energy.");
    }
  };

  FIGS.fine = {
    label: "The finest possible tick against how long the clock has to run. For a silent clock it stays near the Planck time. For a clock that announces every tick it rises with the cube root of the running time.",
    height: W => Math.min(W * .82, 430),
    init(f) { f.x = 17.64; f.slider("Running time", -20, 17.64, .01, 17.64, v => { f.x = +v; }, v => { v = +v; const T = Math.pow(10, v); return v > 17.6 ? "age of the universe" : T >= 3.156e7 ? sci(T / 3.156e7) + " years" : sci(T) + " s"; }); },
    draw(f) {
      const g = f.g, L = 52, R = f.W - 14, T = 34, B = f.H - 46, X = x => L + (R - L) * (x + 43) / 61, Y = y => B - (B - T) * (y + 44) / 24, told = x => Math.max(-42.87, (Math.log10(2 * Math.PI) - 86.5366 + x) / 3);
      f.text("Finest tick, in seconds", 0, 14); f.text("running time, in seconds", (L + R) / 2, B + 40, { align: "center" });
      [-44, -38, -32, -26, -20].forEach(y => { line(g, L, Y(y), R, Y(y), C.line, 1); pow(f, y, L - 8, Y(y) + 4, "right"); });
      [-40, -20, 0, 17].forEach(x => pow(f, x, X(x), B + 19, "center"));
      line(g, X(-42.87), Y(-42.87), R, Y(-42.87), C.blue, 2.5);
      g.beginPath(); for (let x = -42.87; x <= 18; x += .1) x < -42.8 ? g.moveTo(X(x), Y(told(x))) : g.lineTo(X(x), Y(told(x))); g.strokeStyle = C.gold; g.lineWidth = 2.5; g.stroke();
      f.text("silent", R - 14, Y(-42.87) - 9, { align: "right", color: C.ink }); f.text("announced", X(-12), Y(told(-12)) - 16, { align: "right", color: C.ink });
      const x = f.x, y = told(x); line(g, X(x), B, X(x), Y(y), C.line, 2); dot(g, X(x), Y(-42.87), 6, C.blue); dot(g, X(x), Y(y), 6, C.gold);
      f.say("Announced ticks can be no finer than " + sci(Math.pow(10, y)) + " seconds. Silent ones could be as fine as 1.4 × 10⁻⁴³ seconds.");
    }
  };
  const SUP = "⁰¹²³⁴⁵⁶⁷⁸⁹", up = n => (n < 0 ? "⁻" : "") + String(Math.abs(n)).split("").map(c => SUP[+c]).join("");
  function sci(v) { if (v >= 1 && v < 1000) return String(+v.toPrecision(2)); let e = Math.floor(Math.log10(v)), m = v / Math.pow(10, e); if (m >= 9.95) { m = 1; e++; } return m.toFixed(1) + " × 10" + up(e); }
  function pow(f, n, x, y, align) { f.text("10" + up(n), x, y, { align }); }
})();
