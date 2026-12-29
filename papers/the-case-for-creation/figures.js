/* Figures for "The Case for Creation". Uses the canvas helpers exposed by assets/anim.js. */
(function () {
  "use strict";
  const { FIGS, C, dot, line, STILL } = window.FIGURES, TAU = Math.PI * 2, D = window.CREATION;

  FIGS.transit = {
    label: "A moon crosses the Sun, drawn to scale. Buttons switch between Earth's Moon at its nearest and farthest and moons of other planets.",
    height: W => Math.min(W * .62, 380),
    init(f) {
      const s = n => D.moons.find(m => m[0] === n)[2];
      f.list = [["Our Moon, near", 1.084, "Total eclipse. Our Moon at its nearest covers the Sun with 8% to spare, so only the glow around the Sun shows."],
        ["Our Moon, far", .917, "Ring eclipse. At its farthest our Moon is 8% too small, and a ring of sunlight is left."],
        ["Phobos, from Mars", s("Phobos"), ""], ["Pandora, from Saturn", s("Pandora"), ""], ["Callisto, from Jupiter", s("Callisto"), ""], ["Ariel, from Uranus", s("Ariel"), ""]];
      f.pick = 0; f.bs = f.list.map((l, i) => f.button(l[0], () => { f.pick = i; f.t = 0; f.bs.forEach((b, j) => b.setAttribute("aria-pressed", j === i)); }));
      f.bs[0].setAttribute("aria-pressed", true);
    },
    draw(f) {
      const g = f.g, r = f.H * .23, cx = f.W / 2, cy = f.H / 2, [n, s, note] = f.list[f.pick], R = r * s;
      const span = (r + R) * 1.15, u = STILL ? .5 : (f.t % 7) / 7, e = u < .4 ? u / .4 * .5 : u < .6 ? .5 : .5 + (u - .6) / .4 * .5, x = cx + (e - .5) * 2 * span;
      const off = Math.abs(x - cx), cover = off + r <= R, dark = Math.max(0, 1 - off / (r * .35));
      g.fillStyle = "#0d1428"; g.fillRect(0, 0, f.W, f.H); g.save(); g.beginPath(); g.rect(0, 0, f.W, f.H); g.clip();
      if (s >= 1 && dark > 0) { const q = g.createRadialGradient(cx, cy, r * .9, cx, cy, r * 2.1); q.addColorStop(0, "rgba(235,240,255," + .85 * dark + ")"); q.addColorStop(1, "rgba(235,240,255,0)"); dot(g, cx, cy, r * 2.1, q); }
      dot(g, cx, cy, r, "#f3b63f"); dot(g, x, cy, R, "#1a2340"); g.strokeStyle = "#4b5a86"; g.lineWidth = 1.5; g.beginPath(); g.arc(x, cy, R, 0, TAU); g.stroke(); g.restore();
      f.say(note || n + ": " + (s < 1 ? "the moon is " + Math.round(s * 100) + "% as wide as the Sun, so it can never cover it." : s < 1.05 ? "the moon is " + ((s - 1) * 100).toFixed(0) + "% wider than the Sun, the only other close match." : "the moon is " + s.toFixed(1) + " times as wide as the Sun and hides its glow as well."));
    }
  };

  FIGS.moons = {
    label: "Seventy moons placed by how wide each looks compared with the Sun. Earth's Moon, in gold, sits closest to an exact match.",
    height: () => 330,
    init(f) { f.k = STILL ? 1 : 0; f.button("Replay", () => { f.k = 0; }); },
    live: f => f.k < 1,
    draw(f, dt) {
      if (STILL) f.k = 1; else f.k = Math.min(1, f.k + dt / 3);
      const g = f.g, names = ["Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto"], L = 66, R = f.W - 14, T = 34, B = f.H - 46, a = Math.log10(.0005), b = Math.log10(300);
      const X = s => L + (R - L) * (Math.log10(s) - a) / (b - a), Y = p => T + (B - T) * (names.indexOf(p) + .5) / 7;
      g.fillStyle = C.panel; g.fillRect(X(1 / 1.1), T, X(1.1) - X(1 / 1.1), B - T); line(g, X(1), T - 6, X(1), B, C.ink, 1.5);
      f.text("exact match", X(1), T - 14, { align: "center", color: C.ink });
      names.forEach(p => { line(g, L, Y(p), R, Y(p), C.line, 1); f.text(p, L - 10, Y(p) + 4, { align: "right", color: C.ink }); });
      [[.001, "1/1000"], [.03, "1/30"], [1, "1"], [10, "10"], [100, "100"]].forEach(([v, t]) => f.text(t, X(v), B + 18, { align: "center" }));
      f.text(f.W < 480 ? "width compared with the Sun" : "width of the moon in the sky, compared with the Sun", (L + R) / 2, B + 38, { align: "center" });
      D.moons.slice().reverse().forEach((m, i) => {
        const p = Math.max(0, Math.min(1, f.k * 2 - i / D.moons.length)); if (!p) return;
        const our = m[0] === "Moon"; g.globalAlpha = our ? 1 : .7 * p; dot(g, X(m[2]), Y(m[1]) - (1 - p) * 40, our ? 8 : 4.5, our ? C.gold : C.blue); g.globalAlpha = 1;
      });
      f.say("Gold is our Moon, 1.3% from an exact match on average. The next best is Pandora at Saturn, 2.1%.");
    }
  };

  FIGS.dark = {
    label: "Simulated observers drawn at random from many universes, stacked by how much dark energy each one sees. Most see more than we do.",
    height: W => Math.min(W * .62, 360),
    init(f) {
      let s = 0; f.cum = D.dark.map(p => s += p[1]); f.total = s; f.reset = () => { f.n = 0; f.low = 0; f.bins = Array(48).fill(0); f.acc = 0; };
      f.reset(); f.button("Start again", f.reset); if (STILL) for (let i = 1; i <= 2000; i++) f.add((i - .5) / 2000);
    },
    enter(f) { f.reset(); },
    live: f => f.n < 2000,
    draw(f, dt) {
      if (!STILL) { f.acc += dt * 260; while (f.acc > 1 && f.n < 2000) { f.acc--; f.add(Math.random()); } }
      const g = f.g, L = 14, R = f.W - 14, T = 34, B = f.H - 46, X = v => L + (R - L) * (v + 2) / 6, w = (R - L) / 48, top = 185;
      f.bins.forEach((n, i) => { const h = Math.min(1, n / top) * (B - T); g.fillStyle = C.blue; g.fillRect(L + i * w + 1, B - h, w - 2, h); });
      line(g, L, B, R, B, C.line, 1); line(g, X(0), T - 6, X(0), B, C.gold, 3); f.text("us", X(0), T - 12, { align: "center", color: C.ink, bold: true });
      [[-2, "1/100"], [-1, "1/10"], [0, "1"], [1, "10"], [2, "100"], [3, "1,000"]].forEach(([v, t]) => f.text(t, X(v), B + 18, { align: v < -1 ? "left" : "center" }));
      f.text("dark energy seen, compared with ours", (L + R) / 2, B + 38, { align: "center" });
      f.say(f.n ? f.n + " random observers. " + (f.low / f.n * 100).toFixed(1) + "% see as little dark energy as we do, or less. The exact figure is 7.0%." : "Drawing observers.");
    }
  };
  FIGS.dark.init = (i => function (f) {
    f.add = u => {
      const t = u * f.total; let k = f.cum.findIndex(c => c >= t); if (k < 0) k = f.cum.length - 1;
      const v = D.dark[k][0] - .05 + .05 * (t - (k ? f.cum[k - 1] : 0)) / (f.cum[k] - (k ? f.cum[k - 1] : 0));
      const v2 = v + .025; f.n++; if (v2 <= 0) f.low++; f.bins[Math.max(0, Math.min(47, Math.floor((v2 + 2) * 8)))]++;
    }; i(f);
  })(FIGS.dark.init);

  FIGS.balance = {
    label: "A balance between a creator and many worlds that tips as you change five judgements.",
    height: W => Math.min(W * .5, 300),
    init(f) {
      f.v = { start: 0, would: .5, looked: 10, law: .25, against: 3 }; f.tilt = 0;
      f.slider("Starting odds for a creator", -3, 3, .1, 0, v => { f.v.start = v; }, v => { v = +v; return Math.abs(v) < .05 ? "even" : v > 0 ? Math.round(Math.pow(10, v)) + " to 1" : "1 to " + Math.round(Math.pow(10, -v)); });
      f.slider("Chance a creator would want these things", 0, 100, 1, 50, v => { f.v.would = v / 100; }, v => v + "%");
      f.slider("Other coincidences we would have noticed", 1, 100, 1, 10, v => { f.v.looked = v; }, v => v);
      f.slider("Chance an unknown law sets dark energy", 0, 100, 1, 25, v => { f.v.law = v / 100; }, v => v + "%");
      f.slider("Weight of waste and suffering against", 1, 100, 1, 3, v => { f.v.against = v; }, v => v + " times");
    },
    share(v) {
      const qe = 1 - Math.pow(1 - .0252, v.looked), qd = .0698, we = v.would + (1 - v.would) * qe, wd = v.law + (1 - v.law) * (v.would + (1 - v.would) * qd);
      const o = Math.pow(10, v.start) / v.against * (we / qe) * (wd / (v.law + (1 - v.law) * qd)); return o / (1 + o);
    },
    live: f => Math.abs(f.goal - f.tilt) > .001,
    draw(f, dt) {
      const p = FIGS.balance.share(f.v), g = f.g; f.goal = (p - .5) * .62; f.tilt = STILL ? f.goal : f.tilt + (f.goal - f.tilt) * Math.min(1, dt * 5);
      const cx = f.W / 2, py = f.H * .2, arm = Math.min(f.W * .33, 210), hang = f.H * .27, base = f.H - 30;
      line(g, cx, py, cx, base, C.ink, 4); line(g, cx - 46, base, cx + 46, base, C.ink, 4);
      const side = (s, c, name, q) => {
        const x = cx + s * arm * Math.cos(f.tilt), y = py - s * arm * Math.sin(f.tilt), r = arm * .32;
        line(g, x, y, x - r, y + hang, C.line, 1.5); line(g, x, y, x + r, y + hang, C.line, 1.5);
        g.beginPath(); g.arc(x, y + hang, r, 0, Math.PI); g.closePath(); g.fillStyle = c; g.fill();
        f.text(name, x, y + hang + r + 18, { align: "center", color: C.ink, bold: true }); f.text(q >= .9995 ? "over 99.9%" : q < .0005 ? "under 0.1%" : (q * 100).toFixed(q > .99 || q < .01 ? 1 : 0) + "%", x, y + hang - 7, { align: "center", color: C.ink, size: 15 });
        return [x, y];
      };
      const l = side(-1, C.gold, "Creator", p), r = side(1, C.blue, "Many worlds", 1 - p); line(g, l[0], l[1], r[0], r[1], C.ink, 4); dot(g, cx, py, 7, C.ink);
      f.say("With these judgements the balance " + (p > .55 ? "favors a creator." : p < .45 ? "favors many worlds." : "is close to level.") + " The evidence is the same at every setting. Only the judgements change.");
    }
  };
})();
