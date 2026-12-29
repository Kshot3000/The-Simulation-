/* Figures for "Time Needs a Majority". Uses the canvas helpers exposed by assets/anim.js. */
(function () {
  "use strict";
  const { FIGS, C, dot, line, STILL } = window.FIGURES, TAU = Math.PI * 2;
  const count = n => n >= 10 ? 1024 : n <= 0 ? 1 : Math.pow(1 + Math.pow(2, n - 5), 2);
  const show = v => v < 1.095 ? v.toFixed(2) : v < 20 ? v.toFixed(1) : String(Math.round(v));

  FIGS.share = {
    label: "Ten units of record shared between a group, in gold, and everyone else, in blue. Below, the number of moments the group can tell apart against its share. It stays near one until about half, then climbs steeply.",
    height: W => Math.min(W * 1.02, 500),
    init(f) { f.n = 5; f.shown = 5; f.slider("Units held by the group", 0, 10, 1, 5, v => { f.n = Math.round(v); }, v => Math.round(v) + " of 10"); },
    draw(f, dt) {
      f.shown = STILL ? f.n : f.shown + (f.n - f.shown) * Math.min(1, (dt || 0) * 7);
      const g = f.g, L = 46, R = f.W - 14, gap = (R - L) / 10, r = Math.min(13, gap * .32);
      for (let i = 0; i < 10; i++) { const own = i < f.n, x = L + gap * (i + .5), y = 26 + (STILL ? 0 : Math.sin(f.t * 1.6 + i * .7) * 2.5); dot(g, x, y, r, own ? C.gold : C.blue); }
      const T = 92, B = f.H - 46, X = n => L + gap * n, Y = a => B - (B - T) * Math.log2(a) / 10.4;
      f.text("Moments the group can tell apart", 0, 70); f.text("units held by the group", (L + R) / 2, B + 40, { align: "center" });
      [1, 4, 16, 64, 256, 1024].forEach(v => { line(g, L, Y(v), R, Y(v), C.line, 1); f.text(String(v), L - 8, Y(v) + 4, { align: "right" }); });
      [0, 2, 4, 6, 8, 10].forEach(n => f.text(String(n), X(n), B + 19, { align: "center" }));
      g.beginPath(); for (let n = 0; n <= 9.0001; n += .1) n ? g.lineTo(X(n), Y(count(n))) : g.moveTo(X(n), Y(count(n))); g.lineTo(X(10), Y(1024)); g.strokeStyle = C.blue; g.lineWidth = 2.5; g.stroke();
      GROUPS.forEach(([n, lo, hi]) => { line(g, X(n), Y(lo), X(n), Y(hi), C.ink, 2); [lo, hi].forEach(v => line(g, X(n) - 6, Y(v), X(n) + 6, Y(v), C.ink, 2)); });
      const s = f.shown, a = s > 9 ? Math.pow(2, Math.log2(count(9)) + (s - 9) * (10 - Math.log2(count(9)))) : count(s); line(g, X(s), B, X(s), Y(a), C.gold, 2); dot(g, X(s), Y(a), 7, C.gold);
      f.say(f.n === 0 ? "A group with no records can tell nothing apart." : f.n === 10 ? "With every record, the group can tell all 1024 moments apart." : "With " + f.n + " of 10 units the group can tell apart about " + show(count(f.n)) + (f.n < 4 ? ". That is close to none at all." : f.n < 6 ? ". The turn comes near half." : "."));
    }
  };

  FIGS.leak = {
    label: "The number of moments a record of 20 units can tell apart, against the number of faint copies that have escaped. It halves with each copy, from about a million, until it levels off at 38.",
    height: W => Math.min(W * .9, 440),
    init(f) { f.n = 4; f.shown = 4; f.slider("Faint copies out of reach", 0, 24, 1, 4, v => { f.n = Math.round(v); }, v => String(Math.round(v))); },
    draw(f, dt) {
      f.shown = STILL ? f.n : f.shown + (f.n - f.shown) * Math.min(1, (dt || 0) * 7);
      const g = f.g, L = 66, R = f.W - 14, FL = 38.4, val = n => Math.max(Math.pow(2, 20 - n), FL), cy = 38;
      for (let i = 0; i < f.n; i++) { const u = STILL ? (i + 1) / 25 : (f.t * .12 + i / Math.max(1, f.n)) % 1, a = i * 2.4; g.globalAlpha = 1 - u * .8; dot(g, f.W / 2 + Math.cos(a) * (20 + u * f.W * .42), cy + Math.sin(a) * (8 + u * 26), 3.5, C.gold); } g.globalAlpha = 1;
      dot(g, f.W / 2, cy, 14, C.blue);
      const T = 112, B = f.H - 46, X = n => L + (R - L) * n / 24, Y = a => B - (B - T) * Math.log10(a) / 6.1;
      f.text("Moments that can be told apart", 0, 92); f.text("faint copies out of reach", (L + R) / 2, B + 40, { align: "center" });
      [[1, "1"], [100, "100"], [1e4, "10,000"], [1e6, "1 million"]].forEach(([v, s]) => { line(g, L, Y(v), R, Y(v), C.line, 1); f.text(s, L - 8, Y(v) + 4, { align: "right" }); });
      [0, 4, 8, 12, 16, 20, 24].forEach(n => f.text(String(n), X(n), B + 19, { align: "center" }));
      g.beginPath(); for (let n = 0; n <= 24.001; n += .1) n ? g.lineTo(X(n), Y(val(n))) : g.moveTo(X(n), Y(val(n))); g.strokeStyle = C.blue; g.lineWidth = 2.5; g.stroke();
      const s = f.shown; line(g, X(s), B, X(s), Y(val(s)), C.gold, 2); dot(g, X(s), Y(val(s)), 7, C.gold);
      f.say(f.n === 0 ? "No copy has escaped. The record can tell about a million moments apart." : Math.pow(2, 20 - f.n) > FL ? "With " + f.n + (f.n === 1 ? " copy" : " copies") + " out of reach, at least " + Math.round(val(f.n)).toLocaleString("en-US") + " moments can be told apart." : "The pattern is lost. About 38 is all that is left, for a record of any size.");
    }
  };

  FIGS.talk = {
    label: "Two equal observers. Alone each can tell apart about 4 moments. By talking they reach between 32 and 55. With one joint measurement they reach 252.",
    height: W => Math.min(Math.max(W * .62, 300), 360),
    init(f) { f.k = STILL ? 1 : 0; },
    draw(f, dt) {
      f.k = STILL ? 1 : Math.min(1, f.k + (dt || 0) / 2);
      const g = f.g, rows = [["Alone", TALK.alone], ["Talking", TALK.talk], ["Together", TALK.joint]], h = (f.H - 34) / 3, L = Math.min(110, f.W * .27), R = f.W - 14, X = v => L + (R - L) * Math.log2(v) / 8.3, e = 1 - Math.pow(1 - f.k, 3);
      [1, 4, 16, 64, 256].forEach(v => { line(g, X(v), 4, X(v), f.H - 32, C.line, 1); f.text(String(v), X(v), f.H - 14, { align: "center" }); });
      rows.forEach(([name, v], i) => {
        const y = 8 + h * i, a = 12, x1 = 20, x2 = L - 34, yy = y + h * .36;
        if (i === 2) { g.beginPath(); g.ellipse((x1 + x2) / 2, yy, (x2 - x1) / 2 + a + 5, a + 6, 0, 0, TAU); g.fillStyle = C.panel; g.fill(); g.strokeStyle = C.gold; g.lineWidth = 2; g.stroke(); }
        dot(g, x1 + (i ? 4 : 0), yy, a - 2, C.blue); dot(g, x2 - (i ? 4 : 0), yy, a - 2, C.gold);
        if (i === 1) { const u = STILL ? .5 : (f.t * .6) % 1; dot(g, x1 + 16 + (x2 - x1 - 32) * u, yy, 3, C.ink); }
        f.text(name, 2, y + h * .84, { color: C.ink });
        const lo = Math.pow(v[0], e), hi = Math.pow(v[1], e); g.fillStyle = C.blue; g.fillRect(X(1), y + h * .2, X(lo) - X(1), h * .42);
        if (hi > lo * 1.02) { g.globalAlpha = .3; g.fillRect(X(lo), y + h * .2, X(hi) - X(lo), h * .42); g.globalAlpha = 1; }
      });
      f.say("Moments told apart. The true value lies between the end of the solid bar and the end of the pale one.");
    }
  };
})();
