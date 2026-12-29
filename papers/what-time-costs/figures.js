/* Figures for "What Time Costs". Uses the canvas helpers exposed by assets/anim.js. */
(function () {
  "use strict";
  const { FIGS, C, dot, line, STILL } = window.FIGURES, TAU = Math.PI * 2, N = 12;

  // Twelve energy levels with weights between "one level only" and "all equal",
  // tuned so that log2 of (sum of roots) squared equals the chosen entanglement.
  function weights(e) {
    const top = Math.log2(N); if (e <= 0) return [1].concat(Array(N - 1).fill(0));
    if (e >= top) return Array(N).fill(1 / N);
    let a = 0, b = 1 / N;
    for (let i = 0; i < 50; i++) {
      const q = (a + b) / 2, s = Math.sqrt(1 - (N - 1) * q) + (N - 1) * Math.sqrt(q);
      if (2 * Math.log2(s) < e) a = q; else b = q;
    }
    return [1 - (N - 1) * a].concat(Array(N - 1).fill(a));
  }
  function guess(p) {                          // chance of answering "true time + j"
    return Array.from({ length: N }, (_, j) => {
      let x = 0, y = 0; p.forEach((v, k) => { x += Math.sqrt(v) * Math.cos(TAU * k * j / N); y += Math.sqrt(v) * Math.sin(TAU * k * j / N); });
      return (x * x + y * y) / N;
    });
  }

  FIGS.dial = {
    label: "A twelve-hour dial. Blue bars show how likely each hour is to be guessed. With more entanglement they gather at the true time, marked by a gold hand.",
    height: W => Math.min(W * .86, 460),
    init(f) {
      const top = Math.log2(N);
      f.set = e => { f.e = e; f.p = guess(weights(e)); };
      f.sl = f.slider("Entanglement", 0, top, .01, 1.5, v => f.set(v > top - .02 ? top : v), v => v.toFixed(1) + " units");
      f.set(1.5); if (STILL) f.t = 2.2;
    },
    draw(f) {
      const g = f.g, cx = f.W / 2, cy = f.H / 2, R = f.H / 2 - 24, r0 = R * .3, step = Math.floor(f.t / 1.1), u = f.t / 1.1 - step;
      const at = STILL ? 2 : step, turn = STILL ? 2 : step + (u < .2 ? u / .2 - 1 : 0);
      dot(g, cx, cy, R, C.panel);
      for (let h = 0; h < N; h++) {
        const a = h / N * TAU - Math.PI / 2, k = ((h - at) % N + N) % N, r = r0 + (R - r0) * f.p[k];
        g.beginPath(); g.arc(cx, cy, Math.max(r, r0 + 1.5), a - .22, a + .22); g.arc(cx, cy, r0, a + .22, a - .22, true); g.closePath(); g.fillStyle = C.blue; g.fill();
        f.text(String(h || 12), cx + Math.cos(a) * (R + 13), cy + Math.sin(a) * (R + 13) + 5, { align: "center", color: C.ink });
      }
      const a = turn / N * TAU - Math.PI / 2; line(g, cx, cy, cx + Math.cos(a) * R, cy + Math.sin(a) * R, C.gold, 3); dot(g, cx, cy, 6, C.gold);
      const A = N * f.p[0];
      f.say(f.e <= .004 ? "No entanglement: every hour looks the same. A guess is right 1 time in 12, and there is no time in here." :
        "Right " + (f.p[0] * 100).toFixed(0) + "% of the time, " + A.toFixed(1) + " times better than a blind guess. Two to the power of the entanglement: " + Math.pow(2, f.e).toFixed(1) + ".");
    }
  };

  FIGS.events = {
    label: "An eight by eight grid of moments and places. Shading shows how likely each is to be guessed. It gathers on the true event as the spreads in energy and momentum grow.",
    height: W => Math.min(W * .86, 430),
    init(f) {
      const n = 8, top = 3; f.n = n;
      const prof = e => { let a = 0, b = 1 / n; for (let i = 0; i < 50; i++) { const q = (a + b) / 2, s = Math.sqrt(1 - (n - 1) * q) + (n - 1) * Math.sqrt(q); if (2 * Math.log2(s) < e) a = q; else b = q; }
        const p = e <= 0 ? [1, 0, 0, 0, 0, 0, 0, 0] : e >= top ? Array(n).fill(1 / n) : [1 - (n - 1) * a].concat(Array(n - 1).fill(a));
        return p.map((_, j) => { let x = 0, y = 0; p.forEach((v, k) => { x += Math.sqrt(v) * Math.cos(TAU * k * j / n); y += Math.sqrt(v) * Math.sin(TAU * k * j / n); }); return (x * x + y * y) / n; }); };
      f.e = 2.2; f.k = 2.2; const set = () => { f.pt = prof(f.e); f.px = prof(f.k); };
      f.slider("Entanglement through energy", 0, top, .05, f.e, v => { f.e = v; set(); }, v => v.toFixed(1) + " units");
      f.slider("Entanglement through momentum", 0, top, .05, f.k, v => { f.k = v; set(); }, v => v.toFixed(1) + " units");
      set();
    },
    draw(f) {
      const g = f.g, n = f.n, top = 8, S = f.H - top - 26, s = S / n, L = (f.W - S) / 2, step = STILL ? 2 : Math.floor(f.t / 1.2), T = step % n, X = (step * 3 + 1) % n;
      for (let t = 0; t < n; t++) for (let x = 0; x < n; x++) {
        const px = L + x * s, py = top + (n - 1 - t) * s, p = f.pt[(t - T + n) % n] * f.px[(x - X + n) % n];
        g.fillStyle = C.panel; g.fillRect(px + 1, py + 1, s - 2, s - 2); g.globalAlpha = Math.sqrt(p); g.fillStyle = C.blue; g.fillRect(px + 1, py + 1, s - 2, s - 2); g.globalAlpha = 1;
      }
      g.strokeStyle = C.gold; g.lineWidth = 3; g.strokeRect(L + X * s + 1, top + (n - 1 - T) * s + 1, s - 2, s - 2);
      f.text("place", L + S / 2, f.H - 6, { align: "center" }); g.save(); g.translate(L - 10, top + S / 2); g.rotate(-Math.PI / 2); f.text("moment", 0, 0, { align: "center" }); g.restore();
      const m = n * f.pt[0], q = n * f.px[0];
      f.say(m < 1.01 && q < 1.01 ? "No entanglement: one moment, one place. Space and time have ended together." : m < 1.01 ? "Space without time: where can be told, and when cannot." : q < 1.01 ? "Time without space: when can be told, and where cannot." :
        "The right event is guessed " + (m * q).toFixed(1) + " times more often than by chance, out of a possible 64.");
    }
  };

  FIGS.wait = {
    label: "A strip of squares, one per clock reading. Eight of them show new moments and the rest repeat the last one. A bar shows the entanglement needed, which shrinks as waiting grows.",
    height: W => Math.min(W * .62, 330),
    init(f) { f.M = 64; f.sl = f.slider("Clock readings", 3, 9, 1, 6, v => { f.M = Math.pow(2, v); f.t = 0; }, v => String(Math.pow(2, v))); },
    draw(f) {
      const g = f.g, k = 8, M = f.M, bar = 46, H = f.H - bar - 30, now = STILL ? M : Math.floor((f.t * M / 6) % (M * 1.25));
      let c = 1; while (Math.ceil(M / c) * (f.W / c) > H) c++;
      const s = f.W / c, tint = i => i >= k - 1 ? C.panel : i % 2 ? C.gold : C.blue;
      for (let i = 0; i < M; i++) {
        const x = (i % c) * s, y = Math.floor(i / c) * s, m = Math.min(i, k - 1);
        g.globalAlpha = i <= now ? (m < k - 1 ? .4 + .6 * ((m >> 1) + 1) / 4 : 1) : .12; g.fillStyle = i <= now ? tint(i) : C.line; g.fillRect(x + s * .06, y + s * .06, s * .88, s * .88); g.globalAlpha = 1;
        if (i === k - 1 && i <= now) { g.strokeStyle = C.ink; g.lineWidth = 1.5; g.strokeRect(x + s * .06, y + s * .06, s * .88, s * .88); }
      }
      const e = 2 * Math.log2((k - 1) / Math.sqrt(M) + Math.sqrt(1 - (k - 1) / M)), y = f.H - 24;
      f.text("least entanglement: " + e.toFixed(2) + " units", 0, y - 8, { color: C.ink }); f.text("3", f.W, y - 8, { align: "right" });
      g.fillStyle = C.panel; g.fillRect(0, y, f.W, 14); g.fillStyle = C.blue; g.fillRect(0, y, f.W * e / 3, 14);
      f.say(M === 8 ? "Eight readings, eight moments, no waiting. This costs the full 3 units." : "Eight distinct moments, then " + (M - 8) + " readings with nothing new. The same history costs " + e.toFixed(2) + " units instead of 3.");
    }
  };

  FIGS.scatter = {
    label: "Advantage in telling the time against two to the power of the entanglement. Slices of time lie on or just above the diagonal. Leaky universes lie on or below it.",
    height: W => Math.min(W * .9, 470),
    init(f) {
      f.k = STILL ? 1 : 0; f.leak = false;
      f.b1 = f.button("Slices of time", () => { f.leak = false; f.k = 0; }); f.b2 = f.button("Leaky universes", () => { f.leak = true; f.k = 0; });
    },
    live: f => f.k < 1,
    draw(f, dt) {
      if (STILL) f.k = 1; else f.k = Math.min(1, f.k + dt / 3);
      f.b1.setAttribute("aria-pressed", !f.leak); f.b2.setAttribute("aria-pressed", f.leak);
      const g = f.g, L = 34, R = f.W - 14, T = 30, B = f.H - 44, X = v => L + (R - L) * (v - 1) / 5, Y = v => B - (B - T) * (v - 1) / 5;
      f.text("Advantage in telling the time", 0, 14); f.text("two to the power of the entanglement", (L + R) / 2, B + 38, { align: "center" });
      for (let v = 1; v <= 6; v++) { line(g, L, Y(v), R, Y(v), C.line, 1); f.text("" + v, L - 10, Y(v) + 4, { align: "right" }); f.text("" + v, X(v), B + 18, { align: "center" }); }
      line(g, X(1), Y(1), X(6), Y(6), C.ink, 1.5);
      const draw = (P, c, k) => { g.globalAlpha = .75; P.slice(0, Math.round(P.length * k)).forEach(p => dot(g, X(p[0]), Y(p[1]), 3.4, c)); g.globalAlpha = 1; };
      if (STILL) { draw(MOMENTS.slice, C.blue, 1); draw(MOMENTS.leak, C.gold, 1); }
      else draw(f.leak ? MOMENTS.leak : MOMENTS.slice, f.leak ? C.gold : C.blue, f.k);
      f.say(STILL ? "Blue: slices of time, 94.7% within 5% of the line. Gold: leaky universes, 47% within 5%." :
        f.leak ? "Failed: 47% of leaky universes are within 5% of the line. Entanglement is only a ceiling here." : "Passed: 94.7% of slices are within 5% of the line. None fall below it.");
    }
  };
})();
