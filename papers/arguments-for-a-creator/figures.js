/* Figures for "Chance or Creation?". Uses the canvas helpers exposed by assets/anim.js. */
(function () {
  "use strict";
  const { FIGS, C, dot, line, STILL } = window.FIGURES;
  const G = { P: [.5, 1], A: [.1, .5], S: [.01, .1], X: [1e-6, .01] }, Y = ["XAPAP", "APAAP", "XASAA", "AAPAP", "AAAAP", "AASAA", "PPPAS"];
  const first = Object.values(window.ODDS.inputs.evidence).map(e => ["chance", "law", "worlds", "creation"].map(h => e[h])), grade = c => Y.map(s => [0, 1, 2, c].map(i => G[s[i]]));
  const SETS = [["Creator, nothing more", grade(3), 7.9, "0.6% to 53%"], ["Creator who cares", grade(4), 55, "11% to 92%"], ["Hand-set ranges", first, 66, "4% to 99%"]];

  FIGS.odds = {
    label: "Two thousand sets of assumptions, stacked by the probability each one gives to creation. The pile moves from low to high as the assumed creator changes.",
    height: W => Math.min(W * .58, 340),
    init(f) {
      f.reset = i => { f.i = i; f.n = 0; f.acc = 0; f.bins = Array(40).fill(0); f.bs.forEach((b, j) => b.setAttribute("aria-pressed", i === j)); if (STILL) while (f.n < 2000) f.one(); };
      let s = 7; const rnd = STILL ? () => (s = s * 16807 % 2147483647) / 2147483647 : Math.random;
      f.one = () => {
        const p = [0, 0, 0, 0]; SETS[f.i][1].forEach(r => r.forEach(([a, b], k) => { p[k] += Math.log(a) + rnd() * Math.log(b / a); }));
        const m = Math.max(...p), e = p.map(v => Math.exp(v - m)), c = e[3] / (e[0] + e[1] + e[2] + e[3]); f.bins[Math.min(39, Math.floor(c * 40))]++; f.n++;
      };
      f.bs = SETS.map((q, i) => f.button(q[0], () => f.reset(i))); f.reset(0);
    },
    live: f => f.n < 2000,
    draw(f, dt) {
      if (!STILL) { f.acc += dt * 450; while (f.acc > 1 && f.n < 2000) { f.acc--; f.one(); } }
      const g = f.g, L = 14, R = f.W - 14, T = 34, B = f.H - 46, w = (R - L) / 40, q = SETS[f.i], top = Math.max(150, ...f.bins);
      f.bins.forEach((n, i) => { const h = n / top * (B - T); g.fillStyle = C.blue; g.fillRect(L + i * w + 1, B - h, w - 2, h); });
      line(g, L, B, R, B, C.line, 1); const x = L + (R - L) * q[2] / 100; line(g, x, T - 6, x, B, C.gold, 3);
      f.text("middle answer " + (q[2] < 10 ? "8" : q[2]) + "%", x, T - 14, { align: x < 90 ? "left" : "center", color: C.ink, bold: true });
      [0, 25, 50, 75, 100].forEach(v => f.text(v + "%", L + (R - L) * v / 100, B + 18, { align: v ? v > 99 ? "right" : "center" : "left" }));
      f.text("probability of creation", (L + R) / 2, B + 38, { align: "center" });
      f.say(q[0] + ": nine answers in ten fall between " + q[3].replace(" to ", " and ") + ". Every explanation starts equal, and the evidence is the same each time.");
    }
  };

  FIGS.parts = {
    label: "A circuit of logic gates grows over the generations. Removing any one gate from the finished circuit makes it fail.",
    height: W => Math.min(Math.max(W * .62, 300), 400),
    init(f) {
      f.s = STILL ? 2 : 0; f.cut = -1; f.names = ["Either of two signals is on", "Exactly one of two signals is on", "An odd number of three signals is on"];
      f.b = f.button("Next step", () => { f.auto = false; f.cut = -1; f.s = (f.s + 1) % 3; }); f.c = f.button("Remove a part", () => { f.auto = false; f.s = 2; f.cut = (f.cut + 1) % PARTS[2].gates.length; }); f.auto = !STILL;
    },
    draw(f) {
      if (f.auto) { const k = Math.floor(f.t / 2.6) % 6; f.s = Math.min(2, k); f.cut = k > 2 ? (k - 3) * 3 + 1 : -1; }
      const g = f.g, S = PARTS[f.s], ids = S.gates.map(q => q[0]), lev = { 0: 0, 1: 0, 2: 0 };
      S.gates.forEach(([j, a, b]) => { lev[j] = 1 + Math.max(lev[a], lev[b]); });
      const top = Math.max(...ids.map(j => lev[j])), rows = {}, pos = {}; [0, 1, 2].concat(ids).forEach(j => { (rows[lev[j]] = rows[lev[j]] || []).push(j); });
      Object.keys(rows).forEach(l => rows[l].forEach((j, i) => { pos[j] = [28 + (f.W - 56) * l / top, 26 + (f.H - 52) * (i + .5 + (l % 2 ? .12 : -.12)) / rows[l].length]; }));
      const gone = f.cut >= 0 ? ids[f.cut] : -1, last = ids[ids.length - 1], hit = new Set(gone >= 0 ? [gone] : []);
      S.gates.forEach(([j, a, b]) => { if (hit.has(a) || hit.has(b)) hit.add(j); });
      S.gates.forEach(([j, a, b]) => [a, b].forEach(k => { g.globalAlpha = j === gone || k === gone ? .15 : 1; line(g, pos[k][0], pos[k][1], pos[j][0], pos[j][1], hit.has(k) ? C.gold : C.line, 2); g.globalAlpha = 1; }));
      [0, 1, 2].forEach(j => { dot(g, pos[j][0], pos[j][1], 13, C.ink); f.text("ABC"[j], pos[j][0], pos[j][1] + 5, { align: "center", color: C.paper, bold: true }); });
      ids.forEach(j => { const [x, y] = pos[j], r = j === last ? 15 : 11; if (j === gone) { g.setLineDash([4, 4]); g.strokeStyle = C.gold; g.lineWidth = 2; g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke(); g.setLineDash([]); } else dot(g, x, y, r, hit.has(j) ? C.gold : C.blue); });
      f.say(gone >= 0 ? "One part removed (dashed). The parts that relied on it are gold, and the circuit no longer gives the right answer." :
        "Generation " + S.t.toLocaleString("en-US") + ", " + S.gates.length + " parts. It can now tell when: " + f.names[f.s].charAt(0).toLowerCase() + f.names[f.s].slice(1) + ".");
    }
  };
})();
