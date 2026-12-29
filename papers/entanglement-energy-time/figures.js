/* Figures for "Entanglement, Energy and Time". Uses the canvas helpers exposed by assets/anim.js. */
(function () {
  "use strict";
  const { FIGS, C, dot, line, STILL } = window.FIGURES, Q = Math.PI / 2;
  const units = x => { const d = (Math.PI - 2) / (4 * x); return Math.log2(1 + 2 * Math.sqrt(d * (1 - d))); };

  FIGS.rest = {
    label: "A half circle joining two distinct moments. A gold dot leaves one end, rests at the top, then moves on to the other. A bar shows the entanglement needed, which shrinks as energy and time grow.",
    height: W => Math.min(W * .74, 390),
    init(f) { f.x = 10; f.slider("Energy spread × time", Math.log(Q), Math.log(300), .01, Math.log(10), v => { f.x = Math.exp(v); f.t = 0; }, v => { const x = Math.exp(v); return x.toFixed(x < 10 ? 1 : 0) + " ħ"; }); },
    draw(f) {
      const g = f.g, base = f.H - 104, R = Math.min(f.W * .36, base - 34), cx = f.W / 2, x = f.x, span = 7, hold = 1.2;
      const s = STILL ? x * .5 : Math.min(1, (f.t % (span + hold)) / span) * x;                 // turning time used so far
      const a = s < Q / 2 ? s : s > x - Q / 2 ? s - (x - Q) : Q / 2;                             // angle from the first moment
      g.beginPath(); g.arc(cx, base, R, Math.PI, 2 * Math.PI); g.strokeStyle = C.line; g.lineWidth = 3; g.stroke();
      const P = u => [cx - R * Math.cos(2 * u), base - R * Math.sin(2 * u)], share = 1 - Q / x;
      dot(g, ...P(Q / 2), 7 + 16 * share * Math.max(0, Math.min(1, (s - Q / 2) / Math.max(1e-6, x - Q))), C.panel);
      dot(g, ...P(0), 8, C.blue); dot(g, ...P(Q), 8, C.blue); dot(g, ...P(a), 7, C.gold);
      f.text("first moment", cx - R, base + 26, { align: "center", color: C.ink }); f.text("second moment", cx + R, base + 26, { align: "center", color: C.ink });
      f.text("half way", cx, base - R + 42, { align: "center" });
      const e = units(x), y = f.H - 22;
      f.text("least entanglement: " + e.toFixed(2) + " units", 0, y - 8, { color: C.ink }); f.text("1", f.W, y - 8, { align: "right" });
      g.fillStyle = C.panel; g.fillRect(0, y, f.W, 14); g.fillStyle = C.blue; g.fillRect(0, y, f.W * e, 14);
      f.say(share < .01 ? "The least energy and time that allow two distinct moments. No time to rest, so entanglement is at its dearest." :
        "It rests half way for " + (share * 100).toFixed(share > .99 ? 1 : 0) + "% of the time. Two distinct moments then need " + e.toFixed(2) + " units.");
    }
  };

  FIGS.many = {
    label: "A resting state in the middle with moments around it. A gold dot visits each in turn. A bar compares the proven least price with the price of this history.",
    height: W => Math.min(W * .86, 430),
    init(f) { f.k = 5; f.slider("Distinct moments", 2, 12, 1, 5, v => { f.k = v; f.t = 0; }, v => String(v)); },
    draw(f) {
      const g = f.g, k = f.k, cy = (f.H - 62) / 2, cx = f.W / 2, R = Math.min(cy - 16, f.W * .4), lo = COST.floor[k - 2], hi = COST.star[k - 2];
      const at = i => { const a = -Math.PI / 2 + i * 2 * Math.PI / k; return [cx + R * Math.cos(a), cy + R * Math.sin(a)]; };
      const move = .7, rest = 1.1, per = 2 * move + rest, legs = 2 * move + (k - 2) * per + rest, t = STILL ? move + rest * .5 : f.t % (legs + 1);
      let i = 0, u = 1;                                                  // u = 1 at a moment, 0 at rest in the middle
      if (t < move) u = 1 - t / move;
      else { const v = t - move, j = Math.min(k - 2, Math.floor(v / per)), w = v - j * per; i = j + 1; u = w < rest ? 0 : w < rest + move ? (w - rest) / move : i === k - 1 ? 1 : 1 - (w - rest - move) / move; }
      for (let j = 0; j < k; j++) line(g, cx, cy, ...at(j), C.line, 2);
      dot(g, cx, cy, 20, C.panel); for (let j = 0; j < k; j++) dot(g, ...at(j), 8, C.blue);
      const p = at(i); dot(g, cx + (p[0] - cx) * u, cy + (p[1] - cy) * u, 7, C.gold);
      const y = f.H - 22, m = COST.star[10], fmt = v => v < 10 ? v.toFixed(1) : v.toFixed(0);
      f.text("price: entanglement squared × energy spread × time", 0, y - 8, { color: C.ink });
      g.fillStyle = C.panel; g.fillRect(0, y, f.W, 14); g.globalAlpha = .4; g.fillStyle = C.blue; g.fillRect(0, y, f.W * hi / m, 14); g.globalAlpha = 1; g.fillRect(0, y, f.W * lo / m, 14);
      f.say(k === 2 ? "Two moments: price 1.1, exactly." : k + " moments: no history costs less than " + fmt(lo) + ", and this one costs " + fmt(hi) + ". Two moments cost 1.1.");
    }
  };

  FIGS.drive = {
    label: "Two curves against time. The upper one shows the system moving from the first moment to the second, slowly in the middle and fast at the ends. The lower one shows the energy spread in use, high at the ends and low in the middle.",
    height: W => Math.min(W * .84, 430),
    init(f) {
      const n = 400, h = Q / 2, solve = c => { const t = [0], v = []; for (let i = 0; i <= n; i++) v.push(Math.sqrt(Math.sin(-h + 2 * h * i / n) ** 2 + c));
        let I = 0; for (let i = 1; i <= n; i++) { const m = Math.sqrt(Math.sin(-h + 2 * h * (i - .5) / n) ** 2 + c); t.push(t[i - 1] + 2 * h / n / m); I += m * 2 * h / n; } return { t, v, T: t[n], y: Math.sqrt(t[n] * I) }; };
      f.set = y => { let a = -15, b = 9; for (let i = 0; i < 50; i++) { const m = (a + b) / 2; if (solve(Math.exp(m)).y > y) a = m; else b = m; }
        const s = solve(Math.exp(a)); let e = 0; for (let i = 1; i <= n; i++) e += (s.t[i] - s.t[i - 1]) * Math.sin(-h + 2 * h * (i - .5) / n) ** 2; e /= s.T;
        f.s = s; f.y = y; f.e = Math.log2(1 + 2 * Math.sqrt(e * (1 - e))); f.rms = y / s.T; f.t = 0; };
      f.slider("Energy spread × time", 1.6, 2.7, .02, 2.4, f.set, v => v.toFixed(2) + " ħ"); f.set(2.4);
    },
    draw(f) {
      const g = f.g, L = 8, R = f.W - 8, s = f.s, n = s.t.length - 1, mid = f.H * .52, T1 = 26, B1 = mid - 14, T2 = mid + 30, B2 = f.H - 26, X = t => L + (R - L) * t / s.T, now = STILL ? s.T * .8 : Math.min(s.T, (f.t % 7) / 6 * s.T);
      const Y1 = i => B1 - (B1 - T1) * i / n, Y2 = i => B2 - (B2 - T2) * Math.min(1, s.v[i] / Math.max(...s.v));
      f.text("second moment", L, T1 - 8, { color: C.ink }); f.text("first moment", R, B1 - 6, { align: "right", color: C.ink });
      [T1, (T1 + B1) / 2, B1].forEach(y => line(g, L, y, R, y, C.line, 1)); f.text("half way", L, (T1 + B1) / 2 - 6);
      const path = (Y, c) => { g.beginPath(); for (let i = 0; i <= n; i++) i ? g.lineTo(X(s.t[i]), Y(i)) : g.moveTo(X(s.t[i]), Y(i)); g.strokeStyle = c; g.lineWidth = 2.5; g.stroke(); };
      g.beginPath(); g.moveTo(L, B2); for (let i = 0; i <= n; i++) g.lineTo(X(s.t[i]), Y2(i)); g.lineTo(R, B2); g.closePath(); g.fillStyle = C.panel; g.fill();
      path(Y1, C.blue); path(Y2, C.blue); line(g, L, B2, R, B2, C.line, 1);
      f.text("energy spread in use", L, T2 - 12, { color: C.ink }); f.text("time →", R, B2 + 18, { align: "right" });
      let k = 0; while (k < n && s.t[k + 1] < now) k++; const u = Math.min(1, (now - s.t[k]) / Math.max(1e-9, s.t[Math.min(n, k + 1)] - s.t[k])), at = Y => Y(k) + (Y(Math.min(n, k + 1)) - Y(k)) * u;
      line(g, X(now), T1, X(now), B2, C.line, 1); dot(g, X(now), at(Y1), 6.5, C.gold); dot(g, X(now), at(Y2), 6.5, C.gold);
      f.say(f.y < 1.65 ? "Barely enough energy and time. The system must move steadily, and entanglement is dear: " + f.e.toFixed(2) + " units." : "Slow in the middle, fast at the ends. This history needs " + f.e.toFixed(2) + " units of entanglement, the least possible.");
    }
  };

  FIGS.spike = {
    label: "Two sharp peaks during one turn of the clock. Bars below show entanglement and average energy falling as the peaks sharpen, while the spread in energy grows.",
    height: W => Math.min(W * .86, 430),
    init(f) { f.i = 2; f.slider("Sharpness of the visits", 0, SPIKE.length - 1, 1, 2, v => { f.i = Math.round(v); }, v => String(Math.round(v) + 1)); },
    draw(f) {
      const g = f.g, S = SPIKE[f.i], q = Math.pow(4, -S[0]), r = 1 - q, L = 8, R = f.W - 8, T = 30, B = f.H - 142, n = 600;
      const F = (u, sg) => { const x = 1 - sg * r * Math.cos(u), y = sg * r * Math.sin(u); return [Math.log(Math.hypot(x, y)) / Math.log(q), Math.atan2(y, x) / Math.log(q)]; };
      const at = u => { const a = F(u, 1), b = F(u, -1); return Math.hypot(a[0] - b[0], a[1] - b[1]); }, top = at(0);
      const Y = u => B - (B - T) * at(u) / top, X = u => L + (R - L) * u / (2 * Math.PI) , sh = Math.PI / 2;
      const us = []; for (let i = 0; i <= n; i++) us.push(2 * Math.PI * i / n); us.push(sh, 3 * sh); us.sort((a, b) => a - b);
      g.beginPath(); g.moveTo(L, B); us.forEach(u => g.lineTo(X(u), Y(u - sh))); g.lineTo(R, B); g.closePath(); g.fillStyle = C.panel; g.fill();
      g.beginPath(); us.forEach((u, i) => i ? g.lineTo(X(u), Y(u - sh)) : g.moveTo(X(u), Y(u - sh))); g.strokeStyle = C.blue; g.lineWidth = 2.5; g.stroke(); line(g, L, B, R, B, C.line, 1);
      f.text("first moment", X(sh), 16, { align: "center", color: C.ink }); f.text("second moment", X(3 * sh), 16, { align: "center", color: C.ink }); f.text("one turn of the clock →", R, B + 18, { align: "right" });
      const now = STILL ? sh * .5 : (f.t / 7 % 1) * 2 * Math.PI; dot(g, X(now), Y(now - sh), 6.5, C.gold);
      const a = SPIKE[0], z = SPIKE[SPIKE.length - 1], w = Math.min(150, f.W * .42);
      [["entanglement", S[1] / a[1], S[1].toFixed(2)], ["average energy × time", S[2] / a[2], S[2].toFixed(2)], ["energy spread × time", S[3] / z[3], S[3].toFixed(0)]].forEach((b, i) => {
        const y = B + 40 + i * 32, m = f.W - w - 50; f.text(b[0], 0, y + 11, { color: C.ink }); g.fillStyle = C.panel; g.fillRect(w, y, m, 14); g.fillStyle = C.blue; g.fillRect(w, y, m * b[1], 14); f.text(b[2], f.W, y + 11, { align: "right", color: C.ink }); });
      f.say(S[2] < 1.57 ? "Average energy × time is " + S[2].toFixed(2) + " ħ. With a fixed energy operator, 1.57 ħ would be the least possible." : "");
    }
  };

  FIGS.lab = {
    label: "Two bars. The upper one shows how well two moments can be told apart, the lower one the most a steady clock could manage with the same entanglement. Noise lengthens the lower bar until it overtakes.",
    height: () => 150,
    init(f) {
      f.v = .995; f.q = .129;
      f.slider("Purity of the state", .95, 1, .001, .995, v => { f.v = v; }, v => (v * 100).toFixed(1) + "%");
      f.slider("Dial q", .02, .25, .001, .129, v => { f.q = v; }, v => v.toFixed(3));
    },
    draw(f) {
      const g = f.g, v = f.v, q = f.q, e = (1 - v) / 3, A = 1 + 4 * v * Math.sqrt(q * (.5 - q)), s = Math.sqrt(v * (1 - q) + e) + Math.sqrt(v * q + e) + Math.sqrt(e), S = s * s, X = u => f.W * Math.max(0, u - 1) / 1.2;
      [["telling the moments apart: " + A.toFixed(3), A, C.blue], ["most a steady clock could do: " + S.toFixed(3), S, C.gold]].forEach((b, i) => {
        const y = 26 + i * 62; f.text(b[0], 0, y - 8, { color: C.ink }); g.fillStyle = C.panel; g.fillRect(0, y, f.W, 22); g.fillStyle = b[2]; g.fillRect(0, y, Math.min(f.W, X(b[1])), 22); });
      line(g, X(A), 18, X(A), 120, C.ink, 1.5);
      f.text("1", 0, 140); f.text("2", X(2), 140, { align: "center" });
      f.say(A > S + .0005 ? "Signal " + (A - S).toFixed(3) + ". No steady clock can do this, so the clock is seen to wait." : "No signal. Noise has hidden the waiting.");
    }
  };

  FIGS.price = {
    label: "Least entanglement against energy spread times time. The curve falls steadily. Dots from a numerical search lie on or just above it, and nothing lies below.",
    height: W => Math.min(W * .74, 400),
    init(f) { f.k = STILL ? 1 : 0; },
    live: f => f.k < 1,
    draw(f, dt) {
      f.k = STILL ? 1 : Math.min(1, f.k + dt / 2.5);
      const g = f.g, L = 40, R = f.W - 14, T = 30, B = f.H - 46, l0 = Math.log(Q), l1 = Math.log(60);
      const X = x => L + (R - L) * (Math.log(x) - l0) / (l1 - l0), Y = e => B - (B - T) * e;
      f.text("Entanglement, in units", 0, 14); f.text("energy spread × time, in units of ħ", (L + R) / 2, B + 40, { align: "center" });
      const end = l0 + (l1 - l0) * f.k, pts = []; for (let i = 0; i <= 120; i++) { const v = Math.exp(l0 + (end - l0) * i / 120); pts.push([X(v), Y(units(v))]); }
      g.beginPath(); g.moveTo(X(Q), B); pts.forEach(p => g.lineTo(...p)); g.lineTo(pts[120][0], B); g.closePath(); g.fillStyle = C.panel; g.fill();
      [0, .25, .5, .75, 1].forEach(e => { line(g, L, Y(e), R, Y(e), C.line, 1); f.text(String(e), L - 8, Y(e) + 4, { align: "right" }); });
      [2, 5, 10, 20, 40].forEach(x => f.text(String(x), X(x), B + 19, { align: "center" }));
      g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.strokeStyle = C.ink; g.lineWidth = 2; g.stroke();
      g.globalAlpha = .8; PRICE.forEach(p => { if (Math.log(p[0]) <= end) dot(g, X(p[0]), Y(p[1]), 4.5, C.blue); }); g.globalAlpha = 1;
      f.text("ruled out", X(4), Y(.2), { align: "center", color: C.ink });
      f.say("No history found lies below the line. The dots at 3 sit slightly high because the search stopped short.");
    }
  };
})();
