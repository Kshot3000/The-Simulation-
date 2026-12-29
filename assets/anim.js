/* Figures for "The Inner Simulation". No libraries. Each <div data-fig="name">
   becomes a canvas with controls. Figures run only while on screen, and hold
   still for readers who ask for reduced motion or who print the page. */
(function () {
  "use strict";
  const STILL = /[?&]still/.test(location.search) ||
    (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches);
  const TAU = Math.PI * 2;
  const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
  const lerp = (a, b, t) => a + (b - a) * t;
  const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
  const all = [];
  let C = {};
  function readColors() {
    const s = getComputedStyle(document.documentElement);
    for (const k of ["paper", "panel", "ink", "muted", "line", "blue", "gold"])
      C[k] = s.getPropertyValue("--" + k).trim();
  }
  function rgb(h) { h = h.replace("#", ""); return [0, 2, 4].map(i => parseInt(h.substr(i, 2), 16)); }
  function mix(a, b, t) { a = rgb(a); b = rgb(b); return "rgb(" + a.map((v, i) => Math.round(lerp(v, b[i], t))).join(",") + ")"; }
  function el(tag, props, kids) {
    const e = Object.assign(document.createElement(tag), props || {});
    (kids || []).forEach(k => e.append(k)); return e;
  }

  const FIGS = {};
  function mount(host) {
    const def = FIGS[host.dataset.fig]; if (!def) return;
    host.textContent = "";
    const cv = el("canvas"); cv.setAttribute("role", "img"); cv.setAttribute("aria-label", def.label);
    const bar = el("div", { className: "controls" });
    const out = el("p", { className: "readout" }); out.setAttribute("aria-live", "off");
    host.append(cv, out, bar);
    const f = { host, cv, g: cv.getContext("2d"), bar, out, s: {}, W: 0, H: 0, t: 0, seen: false, on: false, dirty: true,
      say(x) {  if (x !== this._m) { this._m = x; out.textContent = x; } },
      slider(label, min, max, step, val, fn, fmt) {
        const inp = el("input", { type: "range", min, max, step, value: val });
        const v = el("output"); const show = () => v.textContent = fmt ? fmt(+inp.value) : inp.value;
        inp.addEventListener("input", () => { show(); fn(+inp.value, true); f.dirty = true; kick(); });
        show(); bar.append(el("label", {}, [el("span", { textContent: label }), inp, v]));
        return { set(x) { inp.value = x; show(); fn(+inp.value, false); f.dirty = true; }, get: () => +inp.value };
      },
      button(text, fn) {
        const b = el("button", { type: "button", textContent: text });
        b.addEventListener("click", () => { fn(b); f.dirty = true; kick(); }); bar.append(b); return b;
      },
      text(s, x, y, o) {
        o = o || {}; const g = this.g;
        g.font = (o.bold ? "700 " : "400 ") + (o.size || 13) + "px 'Instrument Sans', sans-serif";
        g.fillStyle = o.color || C.muted; g.textAlign = o.align || "left"; g.textBaseline = o.base || "alphabetic";
        g.fillText(s, x, y);
      } };
    f.def = def; def.init(f); all.push(f); size(f);
    if (window.IntersectionObserver) new IntersectionObserver(es => es.forEach(e => {
      f.on = e.isIntersecting;
      if (f.on && !f.seen) { f.seen = true; if (def.enter && !STILL) def.enter(f); }
      f.dirty = true; kick();
    }), { rootMargin: "0px" }).observe(cv); else f.on = f.seen = true;
  }
  function size(f) {
    const W = f.host.clientWidth; if (!W) return;
    const H = Math.round(f.def.height(W)), d = Math.min(3, window.devicePixelRatio || 1);
    f.W = W; f.H = H; f.cv.width = W * d; f.cv.height = H * d; f.cv.style.height = H + "px";
    f.g.setTransform(d, 0, 0, d, 0, 0); f.dirty = true;
  }
  let running = false, last = 0;
  function kick() { if (!running) { running = true; last = performance.now(); requestAnimationFrame(loop); } }
  function loop(now) {
    const dt = Math.min(.05, (now - last) / 1000); last = now; let live = false;
    for (const f of all) {
      if (!f.on) continue;
      const moving = !STILL && f.def.live !== false && (typeof f.def.live !== "function" || f.def.live(f));
      if (moving) { f.t += dt; live = true; }
      if (moving || f.dirty) { f.dirty = false; f.g.clearRect(0, 0, f.W, f.H); f.def.draw(f, moving ? dt : 0); }
    }
    if (live || all.some(f => f.on && f.dirty)) requestAnimationFrame(loop); else running = false;
  }
  function drawAll() { for (const f of all) { f.g.clearRect(0, 0, f.W, f.H); f.def.draw(f, 0); } }

  function dot(g, x, y, r, c) { g.beginPath(); g.arc(x, y, r, 0, TAU); g.fillStyle = c; g.fill(); }
  function line(g, x1, y1, x2, y2, c, w) { g.beginPath(); g.moveTo(x1, y1); g.lineTo(x2, y2); g.strokeStyle = c; g.lineWidth = w || 1; g.stroke(); }

  /* 1. Space from entanglement (computed data) */
  FIGS.emerge = {
    label: "One hundred quantum parts, first placed at random around a circle, then moved to the positions implied by their entanglement. A flat square sheet appears.",
    height: W => Math.min(W * .92, 560),
    init(f) {
      f.k = 0; f.go = null;
      f.sl = f.slider("Entanglement used", 0, 100, 1, STILL ? 100 : 0, (v, user) => { f.k = v / 100; if (user) f.go = null; }, v => v + "%");
      f.k = f.sl.get() / 100;
      f.button("Replay", () => { f.go = 0; });
    },
    enter(f) { f.go = -.6; },
    live: f => f.go !== null,
    draw(f, dt) {
      if (f.go !== null) { f.go += dt; const p = clamp(f.go / 4.5, 0, 1); f.sl.set(Math.round(ease(p) * 100)); f.k = ease(p); if (p >= 1) f.go = null; }
      const g = f.g, D = window.SHEET, n = D.emerged.length, R = Math.min(f.W, f.H) / 2 - 14, cx = f.W / 2, cy = f.H / 2;
      const P = D.emerged.map((q, i) => {
        const a = i / n * TAU, k = f.k;
        return [cx + R * lerp(Math.cos(a), q[0] * .98, k), cy + R * lerp(Math.sin(a), q[1] * .98, k)];
      });
      g.globalAlpha = lerp(.35, .8, f.k);
      for (const [i, j] of D.links) line(g, P[i][0], P[i][1], P[j][0], P[j][1], C.line, 1.2);
      g.globalAlpha = 1;
      P.forEach((p, i) => dot(g, p[0], p[1], clamp(f.W / 95, 4, 7), mix(C.blue, C.gold, D.hue[i])));
      f.say(f.k < .05 ? "No positions exist here. The circle is only a way to list the parts." :
        f.k > .97 ? "A two-dimensional sheet. No positions were supplied, only how strongly parts are entangled." : "Moving each part to where its entanglement says it belongs.");
    }
  };

  /* 2. Tearing space (computed data) */
  FIGS.tear = {
    label: "A sheet of space recovered from entanglement separates into two pieces as the entanglement across its middle is reduced.",
    height: W => Math.min(W * .72, 440),
    init(f) {
      f.k = 0; f.go = null; const n = window.SHEET.tear.length - 1;
      f.sl = f.slider("Weaken the middle", 0, 100, 1, STILL ? 70 : 0, (v, u) => { f.k = v / 100 * n; if (u) f.go = null; }, v => v + "%");
      f.k = f.sl.get() / 100 * n;
      f.button("Replay", () => f.go = 0);
    },
    enter(f) { f.go = -.8; }, live: f => f.go !== null,
    draw(f, dt) {
      if (f.go !== null) { f.go += dt; const p = clamp(f.go / 6, 0, 1); f.sl.set(Math.round(ease(p) * 100)); if (p >= 1) f.go = null; }
      const T = window.SHEET.tear, i = Math.min(T.length - 2, Math.floor(f.k)), u = f.k - i, g = f.g;
      if (!f.ext) { let a = 0, b = 0; T.forEach(q => q.x.forEach(p => { a = Math.max(a, Math.abs(p[0])); b = Math.max(b, Math.abs(p[1])); })); f.ext = [a, b]; }
      const s = Math.min((f.W / 2 - 14) / f.ext[0], (f.H / 2 - 14) / f.ext[1]);
      const P = T[i].x.map((p, j) => [f.W / 2 + s * lerp(p[0], T[i + 1].x[j][0], u), f.H / 2 + s * lerp(p[1], T[i + 1].x[j][1], u)]);
      const t = lerp(T[i].t, T[i + 1].t, u), mi = Math.exp(lerp(Math.log(T[i].mi), Math.log(T[i + 1].mi), u));
      for (const [a, b] of window.SHEET.gridLinks) {
        const cross = (a < 50) !== (b < 50); g.globalAlpha = cross ? clamp(t, .04, .8) : .8;
        line(g, P[a][0], P[a][1], P[b][0], P[b][1], cross ? C.ink : C.line, 1.2);
      }
      g.globalAlpha = 1; P.forEach((p, j) => dot(g, p[0], p[1], clamp(f.W / 130, 3, 5.5), j < 50 ? C.blue : C.gold));
      const pc = mi / T[0].mi * 100;
      f.say("Shared information between the halves: " + (pc >= 10 ? pc.toFixed(0) : pc >= 1 ? pc.toFixed(1) : pc.toFixed(2)) + "% of the original.");
    }
  };

  /* 3. Many observers, one source (computed data) */
  FIGS.observers = {
    label: "Six observers' private maps of the same source look different, then match once each is turned, flipped and resized.",
    height: W => W < 450 ? W * 1.36 : W * .62,
    init(f) {
      f.k = STILL ? 1 : 0; f.to = f.k;
      f.b = f.button(f.k ? "Show private views" : "Line them up", b => { f.to = f.to ? 0 : 1; b.textContent = f.to ? "Show private views" : "Line them up"; if (STILL) f.k = f.to; });
      const S = window.SHEET;
      f.o = S.observers.map(o => {
        const Q = o.k.map(i => S.emerged[i]), n = Q.length, m = [0, 0], q = [0, 0];
        o.x.forEach((p, i) => { m[0] += p[0] / n; m[1] += p[1] / n; q[0] += Q[i][0] / n; q[1] += Q[i][1] / n; });
        const fit = fl => { let a = 0, b = 0, d = 0;
          o.x.forEach((p, i) => { const x = (p[0] - m[0]) * fl, y = p[1] - m[1], u = Q[i][0] - q[0], v = Q[i][1] - q[1]; a += x * u + y * v; b += x * v - y * u; d += x * x + y * y; });
          return { fl, th: Math.atan2(b, a), s: Math.hypot(a, b) / d, r: Math.hypot(a, b) }; };
        const A = fit(1), B = fit(-1); return { o, m, q, f: A.r > B.r ? A : B };
      });
    },
    live: f => Math.abs(f.k - f.to) > .001,
    draw(f, dt) {
      if (dt) f.k = f.to > f.k ? Math.min(f.to, f.k + dt / 1.6) : Math.max(f.to, f.k - dt / 1.6);
      const g = f.g, cols = f.W < 450 ? 2 : 3, rows = 6 / cols, cw = f.W / cols, ch = f.H / rows, k = ease(f.k);
      f.o.forEach((z, n) => {
        const cx = (n % cols + .5) * cw, top = Math.floor(n / cols) * ch, R = Math.min(cw, ch - 26) / 2 - 8, cy = top + 24 + (ch - 26) / 2;
        f.text("Observer " + (n + 1), cx, top + 15, { align: "center" });
        const th = z.f.th * k, s = lerp(1, z.f.s, k), fl = lerp(1, z.f.fl, k);
        z.o.x.forEach((p, i) => {
          const x = (p[0] - z.m[0]) * fl, y = p[1] - z.m[1];
          const X = (x * Math.cos(th) - y * Math.sin(th)) * s + z.q[0] * k, Y = (x * Math.sin(th) + y * Math.cos(th)) * s + z.q[1] * k;
          dot(g, cx + X * R, cy + Y * R, clamp(R / 26, 2.4, 4.5), mix(C.blue, C.gold, window.SHEET.hue[z.o.k[i]]));
        });
      });
      f.say(f.k < .5 ? "Six private views. Each observer sees 70 of the 100 parts through its own distortion." : "Turned, flipped and resized, the views agree. What survives is the pattern of relations.");
    }
  };

  /* 4. Bell test */
  FIGS.bell = {
    label: "Pairs fly to two detectors. A plot compares the agreement quantum theory predicts with the most that shared instructions of this type give.",
    height: W => W < 560 ? 430 : 440,
    init(f) {
      f.a = 45; f.reset = () => { f.n = 0; f.q = 0; f.l = 0; f.p = []; f.em = 0; };
      f.reset();
      f.slider("Angle between detectors", 0, 180, 1, 45, v => { f.a = v; f.reset(); if (STILL) f.fill(); }, v => v + "°");
      f.fill = () => { for (let i = 0; i < 3000; i++) f.sample(); };
      f.sample = () => {
        const th = f.a * Math.PI / 180; const same = Math.random() < (1 - Math.cos(th)) / 2;
        const A = Math.random() < .5 ? 1 : -1, B = same ? A : -A; f.q += A * B;
        const lam = Math.random() * TAU; f.l += Math.sign(Math.cos(lam)) * -Math.sign(Math.cos(lam - th)); f.n++;
        return [A, B];
      };
      if (STILL) f.fill();
    },
    draw(f, dt) {
      const g = f.g, W = f.W, y = 58, x0 = 34, x1 = W - 34, mid = W / 2;
      if (dt) {
        for (let i = 0; i < 12 && f.n < 60000; i++) f.sample();
        f.em -= dt; if (f.em <= 0) { f.em = .55; const r = f.sample(); f.p.push({ t: 0, r }); }
        f.p.forEach(p => p.t += dt / 1.1); f.p = f.p.filter(p => p.t < 1.5);
      }
      line(g, x0, y, x1, y, C.line, 1); dot(g, mid, y, 5, C.ink); f.text("source of pairs", mid, y + 24, { align: "center" });
      const det = (x, ang) => { g.save(); g.translate(x, y); g.rotate(ang); g.strokeStyle = C.ink; g.lineWidth = 2.5; g.beginPath(); g.moveTo(0, -24); g.lineTo(0, 24); g.stroke(); g.restore(); };
      det(x0, 0); det(x1, f.a * Math.PI / 180);
      for (const p of f.p) {
        const u = Math.min(1, p.t), fade = p.t > 1 ? 1 - (p.t - 1) * 2 : 1; g.globalAlpha = clamp(fade, 0, 1);
        if (p.t < 1) { dot(g, lerp(mid, x0, u), y, 5, C.blue); dot(g, lerp(mid, x1, u), y, 5, C.blue); }
        else { f.text(p.r[0] > 0 ? "up" : "down", x0 - 20, 20, { bold: 1, color: C.ink }); f.text(p.r[1] > 0 ? "up" : "down", x1 + 20, 20, { bold: 1, color: C.ink, align: "right" }); }
        g.globalAlpha = 1;
      }
      const L = 44, Rr = W - 12, T = 132, B = f.H - 42, X = a => lerp(L, Rr, a / 180), Y = c => lerp(B, T, (c + 1) / 2);
      f.text("Correlation of the two results", L, T - 14);
      [-1, 0, 1].forEach(v => { line(g, L, Y(v), Rr, Y(v), C.line, 1); f.text(v > 0 ? "+1" : v < 0 ? "−1" : "0", L - 8, Y(v) + 4, { align: "right" }); });
      [0, 90, 180].forEach(v => f.text(v + "°", X(v), B + 18, { align: v === 0 ? "left" : v === 180 ? "right" : "center" }));
      f.text("angle between detectors", X(90), B + 35, { align: "center" });
      line(g, X(0), Y(-1), X(180), Y(1), C.gold, 2);
      g.beginPath(); for (let a = 0; a <= 180; a += 2) g.lineTo(X(a), Y(-Math.cos(a * Math.PI / 180))); g.strokeStyle = C.blue; g.lineWidth = 2; g.stroke();
      line(g, X(f.a), T, X(f.a), B, C.muted, 1);
      if (f.n > 30) { const r = (v, c) => { dot(g, X(f.a), Y(v / f.n), 7, C.paper); dot(g, X(f.a), Y(v / f.n), 5, c); }; r(f.l, C.gold); r(f.q, C.blue); }
      const kx = W < 480 ? X(98) : X(112);
      dot(g, kx, Y(-.52), 5, C.blue); f.text("quantum", kx + 11, Y(-.52) + 4, { color: C.ink });
      dot(g, kx, Y(-.72), 5, C.gold); f.text("preset answers", kx + 11, Y(-.72) + 4, { color: C.ink });
      f.say(f.n > 200 ? "Simulated pairs so far: " + (f.n >= 60000 ? "60,000" : f.n.toLocaleString("en-US")) + ". Quantum " + (f.q / f.n).toFixed(2).replace("-", "−") + ", preset answers " + (f.l / f.n).toFixed(2).replace("-", "−") + "." : "Simulating pairs…");
    }
  };

  /* 5. Blind spot */
  FIGS.blind = {
    label: "A cross on the left and a dot on the right over stripes, for finding your blind spot.",
    height: W => Math.min(W * .5, 260), live: false,
    init(f) { f.sw = false; f.button("Test the other eye", b => { f.sw = !f.sw; }); },
    draw(f) {
      const g = f.g, W = f.W, H = f.H; g.globalAlpha = .55;
      for (let y = 8; y < H; y += 16) line(g, 0, y, W, y, C.line, 4); g.globalAlpha = 1;
      const gap = Math.min(W - 60, 460), a = W / 2 - gap / 2, b = W / 2 + gap / 2, cx = f.sw ? b : a, dx = f.sw ? a : b, y = H / 2;
      dot(g, cx, y, 18, C.paper); line(g, cx - 10, y, cx + 10, y, C.ink, 3); line(g, cx, y - 10, cx, y + 10, C.ink, 3);
      dot(g, dx, y, 11, C.gold);
      f.say(f.sw ? "Close your right eye. Stare at the cross. Move the screen slowly closer or farther until the dot vanishes." : "Close your left eye. Stare at the cross. Move the screen slowly closer or farther until the dot vanishes.");
    }
  };

  // One disc in two colors, with no seam when the colors are equal.
  function halves(g, x, y, R, a, b) {
    dot(g, x, y, R, a); if (a === b) return;
    g.beginPath(); g.arc(x, y, R, -Math.PI / 2, Math.PI / 2); g.closePath(); g.fillStyle = b; g.fill();
  }

  /* Two surfaces, one color (computed from measured surfaces) */
  FIGS.twins = {
    label: "Six pairs of different surfaces. In daylight each pair is one color. As the light changes to a lamp, a seam appears in every disc.",
    height: W => Math.min(W * .92, 520),
    init(f) {
      f.k = 0; f.go = null; f.sel = 0;
      f.sl = f.slider("Daylight to lamp", 0, 100, 1, STILL ? 100 : 0, (v, u) => { f.k = v / 10; if (u) f.go = null; }, v => v + "%");
      f.k = f.sl.get() / 10; f.button("Next pair", () => { f.sel = (f.sel + 1) % 6; }); f.button("Replay", () => { f.go = 0; });
    },
    enter(f) { f.go = -1.2; }, live: f => f.go !== null,
    draw(f, dt) {
      if (f.go !== null) { f.go += dt; const p = clamp(f.go / 5, 0, 1); f.sl.set(Math.round(ease(p) * 100)); if (p >= 1) f.go = null; }
      const D = window.PRIVATE.twins, g = f.g, i = Math.min(9, Math.floor(f.k)), u = f.k - i, cw = f.W / 6, R = Math.min(cw / 2 - 5, 46), y = R + 8;
      D.forEach((d, n) => {
        const x = (n + .5) * cw, c = j => mix(d.s[i][j], d.s[i + 1][j], u);
        halves(g, x, y, R, c(0), c(1));
        if (n === f.sel) { g.beginPath(); g.arc(x, y, R + 4, 0, TAU); g.strokeStyle = C.ink; g.lineWidth = 2; g.stroke(); }
      });
      const L = 40, Rr = f.W - 12, T = 2 * R + 48, B = f.H - 38, d = D[f.sel], X = j => lerp(L, Rr, j / 64), Y = v => lerp(B, T, v);
      f.text("Light reflected by the circled pair", L, T - 12);
      [0, .5, 1].forEach(v => { line(g, L, Y(v), Rr, Y(v), C.line, 1); f.text(v * 100 + "%", L - 6, Y(v) + 4, { align: "right", size: 12 }); });
      [[2, "400 nm"], [32, "550"], [62, "700"]].forEach(([j, t]) => f.text(t, X(j), B + 17, { align: "center" }));
      f.text("wavelength of light", (L + Rr) / 2, B + 34, { align: "center" });
      [["a", C.blue], ["b", C.gold]].forEach(([k, c]) => { g.beginPath(); d[k].forEach((v, j) => g.lineTo(X(j), Y(v))); g.strokeStyle = c; g.lineWidth = 2.5; g.stroke(); });
      const e = lerp(d.s[i][2], d.s[i + 1][2], u);
      f.say(e < .05 ? "Two different surfaces, one experience. The eye has no way to tell." : "Color difference in the circled pair: " + e.toFixed(1) + ". About 1 is just noticeable.");
    }
  };

  /* One screen, six people (computed) */
  FIGS.people = {
    label: "Four surfaces seen by six people. Each disc is half real surface, half screen match made by person 1. For the others the halves differ.",
    height: W => Math.min(W * .8, 460), live: false,
    init(f) {
      f.kind = "narrow";
      f.button("Try an ordinary screen", b => { f.kind = f.kind === "narrow" ? "ordinary" : "narrow"; b.textContent = f.kind === "narrow" ? "Try an ordinary screen" : "Back to the narrow-band screen"; });
    },
    draw(f) {
      const D = window.PRIVATE.people[f.kind], g = f.g, cw = f.W / 6, ch = (f.H - 24) / 4, R = Math.min(cw / 2 - 5, (ch - 24) / 2);
      for (let p = 0; p < 6; p++) f.text((f.W < 480 ? "" : "Person ") + (p + 1), (p + .5) * cw, 15, { align: "center", color: C.ink, bold: 1 });
      let n = 0;
      D.forEach((row, r) => row.forEach((q, p) => {
        const x = (p + .5) * cw, y = 24 + r * ch + R + 2;
        halves(g, x, y, R, q[0], q[1]);
        f.text(q[2].toFixed(1), x, y + R + 15, { align: "center", color: q[2] > 1 ? C.ink : C.muted, bold: q[2] > 1 }); if (p && q[2] > 1) n++;
      }));
      f.say((f.kind === "narrow" ? "Narrow-band screen. " : "Ordinary screen. ") + "The match is noticeably off (above 1) in " + n + " of the other people's 20 views.");
    }
  };

  /* 6. River model of a black hole */
  FIGS.river = {
    label: "Space drawn as a river flowing into a black hole, faster than light inside the horizon.",
    height: W => Math.min(W * .86, 500),
    init(f) {
      f.r = 1; f.pts = [];
      f.slider("Flash of light starts at", .3, 3, .05, 1, v => { f.r = v; f.x = v; f.w = 0; }, v => v.toFixed(2) + " × horizon");
      f.x = 1; f.w = 0; for (let i = 0; i < 240; i++) f.pts.push({ a: Math.random() * TAU, r: .1 + Math.random() * 4.6 });
    },
    draw(f, dt) {
      const g = f.g, cx = f.W / 2, cy = f.H / 2, U = Math.min(f.W, f.H) / 2 / 3.2, v = r => Math.sqrt(1 / r);
      dot(g, cx, cy, U, C.panel); g.beginPath(); g.arc(cx, cy, U, 0, TAU); g.strokeStyle = C.ink; g.lineWidth = 1.5; g.stroke();
      for (const p of f.pts) {
        if (dt) { p.r -= v(p.r) * dt * .55; if (p.r < .1) { p.r = 4 + Math.random() * .7; p.a = Math.random() * TAU; } }
        const l = .16 * v(p.r), c = Math.cos(p.a), s = Math.sin(p.a), r2 = p.r + l;
        g.globalAlpha = .75; line(g, cx + c * p.r * U, cy + s * p.r * U, cx + c * r2 * U, cy + s * r2 * U, C.blue, 1.6); g.globalAlpha = 1;
      }
      const net = 1 - v(f.r);
      if (dt) { f.x += (1 - v(Math.max(f.x, .08))) * dt * .55; f.w += dt; if (f.x > 3.3 || f.x < .12 || f.w > 5) { f.x = f.r; f.w = 0; } }
      const A = -.6; [0, 1, 2, 3, 4, 5, 6, 7].forEach(i => { const a = A + i * TAU / 8; dot(g, cx + Math.cos(a) * f.x * U, cy + Math.sin(a) * f.x * U, 6, C.paper); dot(g, cx + Math.cos(a) * f.x * U, cy + Math.sin(a) * f.x * U, 4.5, C.gold); });
      f.text("horizon", cx, cy - U - 8, { align: "center", color: C.ink });
      const s = v(f.r).toFixed(2);
      f.say("At the start point, space falls at " + s + " times light speed. Light aimed outward " + (Math.abs(net) < .005 ? "hovers in place." : net > 0 ? "escapes." : "is carried inward."));
    }
  };

  /* 6b. Hovering and falling near a black hole */
  FIGS.fall = {
    label: "Two clocks show how fast the outside universe appears to run for a hovering and a falling observer. Near the horizon the first races and the second slows.",
    height: W => W < 450 ? 300 : 380,
    init(f) {
      const R = q => q <= 65 ? 1 + 3 * Math.pow(10, -q / 65 * 4.4771) : Math.max(.02, 1 - (q - 64) / 36);
      f.map = R; f.r = 4; f.go = null; f.a = 0; f.b = 0;
      f.sl = f.slider("Distance", 0, 100, 1, STILL ? 44 : 0, (q, u) => { f.r = R(q); if (u) f.go = null; }, q => { const r = R(q); return r.toFixed(r > 1 && r < 1.1 ? 4 : 2) + " × horizon"; });
      f.r = R(f.sl.get()); f.button("Replay", () => { f.go = 0; });
      if (STILL) { f.a = .62; f.b = .06; }
    },
    enter(f) { f.go = -1; },
    draw(f, dt) {
      if (f.go !== null) { f.go += dt; const p = clamp(f.go / 11, 0, 1); f.sl.set(Math.round(p * 100)); if (p >= 1) f.go = null; }
      const g = f.g, r = f.r, inside = r <= 1, hv = inside ? 0 : 1 / Math.sqrt(1 - 1 / r), fl = 1 / (1 + Math.sqrt(1 / r));
      f.a += dt * .2 * Math.min(hv, 8); f.b += dt * .2 * fl;
      const R = Math.min(f.W / 4 - 22, (f.H - 130) / 2), y = 34 + R;
      [[f.W * .26, f.a, hv, "Hovering", C.blue], [f.W * .74, f.b, fl, "Falling", C.gold]].forEach(([x, t, v, n, c]) => {
        const off = v === 0; g.globalAlpha = off ? .3 : 1;
        f.text(n, x, 18, { align: "center", color: C.ink, bold: 1, size: 14 });
        g.beginPath(); g.arc(x, y, R, 0, TAU); g.strokeStyle = C.ink; g.lineWidth = 2; g.stroke();
        if (!off) {
          const a = t * TAU, sweep = v > 3 ? clamp((v - 3) / 12, 0, 1) * TAU * .9 : 0;
          if (sweep) { g.globalAlpha = .28; g.beginPath(); g.moveTo(x, y); g.arc(x, y, R * .8, a - Math.PI / 2 - sweep, a - Math.PI / 2); g.closePath(); g.fillStyle = c; g.fill(); g.globalAlpha = 1; }
          line(g, x, y, x + Math.sin(a) * R * .8, y - Math.cos(a) * R * .8, c, 4); dot(g, x, y, 4.5, C.ink);
        }
        g.globalAlpha = 1;
        f.text(off ? "impossible here" : "outside runs " + (v >= 10 ? v.toFixed(0) : v.toFixed(2)) + "×", x, y + R + 23, { align: "center", color: C.ink, size: 14 });
      });
      const ty = f.H - 36, L = 16, Rr = f.W - 16, X = q => lerp(L, Rr, q / 4), hx = X(1);
      g.fillStyle = C.panel; g.fillRect(L, ty - 11, hx - L, 22); line(g, L, ty, Rr, ty, C.line, 2); line(g, hx, ty - 13, hx, ty + 13, C.ink, 2);
      f.text("center", L, ty + 29); f.text("horizon", hx, ty + 29, { align: "center" }); f.text("far away", Rr, ty + 29, { align: "right" });
      const px = X(Math.min(4, r)); dot(g, px, ty, 8, C.paper); dot(g, px, ty, 6, C.gold); if (!inside) { g.beginPath(); g.arc(px, ty, 9, 0, TAU); g.strokeStyle = C.blue; g.lineWidth = 2.5; g.stroke(); }
      f.say(inside ? "Past the horizon nothing can hover. The falling observer sees the outside slow toward a stop." : "Same distance, opposite views of the same universe outside.");
    }
  };

  /* Time from entanglement (exact, two-level Page-Wootters) */
  FIGS.flow = {
    label: "A dot circles inside a disc. As entanglement is reduced its circle shrinks to a point and it stops moving.",
    height: W => Math.min(W * .8, 400),
    init(f) {
      f.p = .5; const H = p => p <= 0 ? 0 : -(p * Math.log2(p) + (1 - p) * Math.log2(1 - p));
      f.slider("Clock and system entanglement", 0, 100, 1, 100, v => { let a = 0, b = .5; for (let i = 0; i < 40; i++) { const m = (a + b) / 2; if (H(m) < v / 100) a = m; else b = m; } f.p = v ? (a + b) / 2 : 0; }, v => v + "%");
      if (STILL) f.t = 1.1;
    },
    draw(f) {
      const g = f.g, cx = f.W / 2, cy = f.H / 2, R = f.H / 2 - 12, rr = 2 * Math.sqrt(f.p * (1 - f.p)) * (R - 14), a = f.t * 1.3;
      dot(g, cx, cy, R, C.panel); g.beginPath(); g.arc(cx, cy, R, 0, TAU); g.strokeStyle = C.line; g.lineWidth = 1.5; g.stroke();
      if (rr > 1) { g.beginPath(); g.arc(cx, cy, rr, 0, TAU); g.strokeStyle = C.blue; g.lineWidth = 2; g.stroke(); }
      dot(g, cx + Math.cos(a) * rr, cy + Math.sin(a) * rr, 9, C.gold);
      const v = 2 * f.p * (1 - f.p);
      f.say(f.p === 0 ? "No entanglement. The clock's readings advance and nothing changes. There is no time in here." : "Average change seen from inside: " + v.toFixed(2) + ". Entanglement measure 1 − Tr ρ²: " + v.toFixed(2) + ". They are always equal.");
    }
  };

  /* Same slowdown, different endings (computed) */
  FIGS.ends = {
    label: "Distance from the center against the traveler's own time. One path hits the center and stops. The other approaches it forever.",
    height: W => Math.min(W * .85, 400),
    init(f) {
      f.k = STILL ? 6 : 0; f.A = []; f.B = []; let r = 2; const h = .005;
      for (let t = 0; t <= 6.0001; t += h) { const u = Math.pow(2, 1.5) - 1.5 * t; if (u > 0) f.A.push([t, Math.pow(u, 2 / 3)]); f.B.push([t, r]); r -= h * r / Math.sqrt(r * r * r + .04); }
      f.A.push([Math.pow(2, 1.5) / 1.5, 0]); f.button("Replay", () => { f.k = 0; });
    },
    live: f => f.k < 6,
    draw(f, dt) {
      f.k = Math.min(6, f.k + dt * .9);
      const g = f.g, L = 40, R = f.W - 12, T = 28, B = f.H - 40, X = t => lerp(L, R, t / 6), Y = r => lerp(B, T, r / 2);
      f.text("Distance from the center", L, 14); f.text("the traveler's own time", (L + R) / 2, B + 34, { align: "center" });
      [0, 1, 2].forEach(v => { line(g, L, Y(v), R, Y(v), C.line, 1); f.text("" + v, L - 8, Y(v) + 4, { align: "right" }); });
      [0, 2, 4, 6].forEach(v => f.text("" + v, X(v), B + 17, { align: v === 6 ? "right" : "center" }));
      f.text("horizon (both within 5% of here)", R, Y(1) - 7, { align: "right" });
      [[f.B, C.blue], [f.A, C.gold]].forEach(([P, c]) => {
        g.beginPath(); let q = P[0]; for (const p of P) { if (p[0] > f.k) break; g.lineTo(X(p[0]), Y(p[1])); q = p; }
        g.strokeStyle = c; g.lineWidth = 2; g.stroke(); dot(g, X(q[0]), Y(q[1]), 7, C.paper); dot(g, X(q[0]), Y(q[1]), 5, c);
      });
      if (f.k > 2) { dot(g, X(2.5), Y(1.72), 5, C.gold); f.text("simple: time ends at 1.89", X(2.5) + 11, Y(1.72) + 4, { color: C.ink }); dot(g, X(2.5), Y(1.5), 5, C.blue); f.text("regular: never arrives", X(2.5) + 11, Y(1.5) + 4, { color: C.ink }); }
      f.say(f.k < 1.89 ? "Both travelers are falling." : "One traveler's time has ended. The other's goes on, getting closer without arriving.");
    }
  };

  /* Space dissolving (computed) */
  FIGS.excite = {
    label: "The sheet recovered from entanglement collapses into a shapeless cloud as particles are excited.",
    height: W => Math.min(W * .86, 480),
    init(f) {
      f.k = 0; f.go = null; const n = window.TESTS.excite.length - 1;
      f.sl = f.slider("Excite the system", 0, 100, 1, STILL ? 40 : 0, (v, u) => { f.k = v / 100 * n; if (u) f.go = null; }, v => v + "%");
      f.k = f.sl.get() / 100 * n; f.button("Replay", () => { f.go = 0; });
    },
    enter(f) { f.go = -.8; }, live: f => f.go !== null,
    draw(f, dt) {
      if (f.go !== null) { f.go += dt; const p = clamp(f.go / 7, 0, 1); f.sl.set(Math.round(p * 100)); if (p >= 1) f.go = null; }
      const T = window.TESTS.excite, i = Math.min(T.length - 2, Math.floor(f.k)), u = ease(f.k - i), g = f.g, R = Math.min(f.W, f.H) / 2 - 12;
      const P = T[i].x.map((p, j) => [f.W / 2 + R * lerp(p[0], T[i + 1].x[j][0], u), f.H / 2 + R * lerp(p[1], T[i + 1].x[j][1], u)]);
      g.globalAlpha = .7; for (const [a, b] of window.SHEET.gridLinks) line(g, P[a][0], P[a][1], P[b][0], P[b][1], C.line, 1); g.globalAlpha = 1;
      P.forEach((p, j) => dot(g, p[0], p[1], clamp(f.W / 105, 3.5, 6), mix(C.blue, C.gold, Math.floor(j / 10) / 9)));
      const q = T[u > .5 ? i + 1 : i];
      f.say(q.k + " of 50 particles excited. Match to the original space in this run: " + q.r.toFixed(2) + ".");
    }
  };

  /* Agreement against accuracy (computed) */
  FIGS.bias = {
    label: "As shared bias rises from 0 to 100 percent, agreement between observers rises from 0.11 to 1 while accuracy falls from 0.98 to 0.11.",
    height: W => Math.min(W * .85, 400),
    init(f) { f.b = 0; f.go = null; f.sl = f.slider("Shared bias", 0, 100, 1, STILL ? 90 : 0, (v, u) => { f.b = v / 100; if (u) f.go = null; }, v => v + "%"); f.b = f.sl.get() / 100; f.button("Replay", () => { f.go = 0; }); },
    enter(f) { f.go = -.5; }, live: f => f.go !== null,
    draw(f, dt) {
      if (f.go !== null) { f.go += dt; const p = clamp(f.go / 4, 0, 1); f.sl.set(Math.round(p * 90)); if (p >= 1) f.go = null; }
      const D = window.TESTS.bias, g = f.g, L = 40, R = f.W - 14, T = 20, B = f.H - 40, X = b => lerp(L, R, b), Y = v => lerp(B, T, v);
      const at = k => { const i = Math.min(9, Math.floor(f.b * 10)); return lerp(D[i][k], D[i + 1][k], f.b * 10 - i); };
      [0, .5, 1].forEach(v => { line(g, L, Y(v), R, Y(v), C.line, 1); f.text("" + v, L - 8, Y(v) + 4, { align: "right" }); });
      [0, 50, 100].forEach(v => f.text(v + "%", X(v / 100), B + 17, { align: v === 100 ? "right" : v ? "center" : "left" })); f.text("bias shared by all observers", (L + R) / 2, B + 34, { align: "center" });
      line(g, X(f.b), T, X(f.b), B, C.muted, 1);
      [[1, C.gold], [2, C.blue]].forEach(([k, c]) => { g.beginPath(); D.forEach(q => g.lineTo(X(q[0]), Y(q[k]))); g.strokeStyle = c; g.lineWidth = 2; g.stroke(); dot(g, X(f.b), Y(at(k)), 7, C.paper); dot(g, X(f.b), Y(at(k)), 5, c); });
      f.text("accuracy", X(.17), Y(.82), { color: C.ink }); f.text("agreement", X(.6), Y(.55), { color: C.ink, align: "right" });
      f.say("Observers match each other " + at(1).toFixed(2) + " and match their own sources " + at(2).toFixed(2) + ".");
    }
  };

  /* Boost: motion trades time for space (exact) */
  FIGS.boost = {
    label: "Events on a map of space and time. As the observer's speed changes, the events slide along curves. The time and distance between two of them change and the interval stays the same.",
    height: W => Math.min(W * .9, 470),
    init(f) {
      f.v = STILL ? -.4 : 0; f.auto = !STILL;
      f.sl = f.slider("Observer's speed", -80, 80, 1, f.v * 100, (q, u) => { f.v = q / 100; if (u) f.auto = false; }, q => Math.abs(q) + "% of light speed" + (q < 0 ? ", left" : q > 0 ? ", right" : ""));
      f.button("Let it run", () => { f.auto = true; f.t = Math.asin(f.v / .8) / .7; });
      f.E = []; for (let i = -2; i <= 2; i++) for (let j = -2; j <= 2; j++) f.E.push([i * .9, j * .9]);
      f.A = [-.45, -1.3]; f.B = [.75, .9];
    },
    live: f => f.auto,
    draw(f, dt) {
      if (dt) f.sl.set(Math.round(80 * Math.sin(f.t * .7)));
      const g = f.g, cx = f.W / 2, cy = f.H / 2, U = f.H / 2 / 3.1, v = f.v, k = 1 / Math.sqrt(1 - v * v);
      const M = p => [k * (p[0] - v * p[1]), k * (p[1] - v * p[0])], S = q => [cx + q[0] * U, cy - q[1] * U];
      g.save(); g.beginPath(); g.rect(0, 0, f.W, f.H); g.clip();
      const seg = (p, q, c, w) => { const a = S(M(p)), b = S(M(q)); line(g, a[0], a[1], b[0], b[1], c, w); };
      for (let i = -2; i <= 2; i++) { seg([i * .9, -1.8], [i * .9, 1.8], C.line, 1.2); seg([-1.8, i * .9], [1.8, i * .9], C.line, 1.2); }
      g.setLineDash([5, 5]); line(g, cx - 3.1 * U, cy + 3.1 * U, cx + 3.1 * U, cy - 3.1 * U, C.muted, 1.2); line(g, cx - 3.1 * U, cy - 3.1 * U, cx + 3.1 * U, cy + 3.1 * U, C.muted, 1.2); g.setLineDash([]);
      f.E.forEach(p => { const q = S(M(p)); dot(g, q[0], q[1], 4, C.blue); });
      const a = M(f.A), b = M(f.B), p = S(a), q = S(b);
      line(g, p[0], p[1], q[0], p[1], C.ink, 2); line(g, q[0], p[1], q[0], q[1], C.ink, 2); line(g, p[0], p[1], q[0], q[1], C.gold, 3);
      dot(g, p[0], p[1], 7, C.gold); dot(g, q[0], q[1], 7, C.gold); g.restore();
      f.text("time \u2191", 12, 20, { color: C.ink, bold: 1 }); f.text("space \u2192", f.W - 12, f.H - 12, { color: C.ink, bold: 1, align: "right" });
      const X = Math.abs(b[0] - a[0]), T = b[1] - a[1];
      f.say("Between the gold events: time " + T.toFixed(2) + ", distance " + X.toFixed(2) + ". Interval, the same for everyone: " + Math.sqrt(T * T - X * X).toFixed(2) + ".");
    }
  };

  /* Heating spacetime (computed data) */
  FIGS.heat = {
    label: "A square grid of events in space and time, recovered from quantum correlations, shrinks and warps as the field is heated. A chart shows the space reading fading before the time reading.",
    height: W => W < 450 ? 470 : 540,
    init(f) {
      const n = window.FOURTH.frames.length - 1; f.k = 0; f.go = null; f.n = n;
      const T = q => { const u = q / 100 * n, i = Math.min(n - 1, Math.floor(u)); return lerp(window.FOURTH.frames[i].T, window.FOURTH.frames[i + 1].T, u - i); };
      f.T = T; f.sl = f.slider("Temperature", 0, 100, 1, STILL ? 50 : 0, (q, u) => { f.k = q; if (u) f.go = null; }, q => T(q).toFixed(2)); f.k = f.sl.get();
      f.button("Replay", () => { f.go = 0; });
    },
    enter(f) { f.go = -1; }, live: f => f.go !== null,
    draw(f, dt) {
      if (f.go !== null) { f.go += dt; const p = clamp(f.go / 8, 0, 1); f.k = Math.round(p * 100); f.sl.set(f.k); if (p >= 1) f.go = null; }
      const D = window.FOURTH, g = f.g, u = f.k / 100 * f.n, i = Math.min(f.n - 1, Math.floor(u)), w = u - i, T = f.T(f.k);
      const mh = f.H - 190, s = Math.min(f.W - 40, mh - 20) / 18, cx = f.W / 2, cy = mh / 2 + 4;
      const P = D.frames[i].x.map((p, j) => { const q = D.frames[i + 1].x[j]; return [cx + s * lerp(p[0], q[0], w), cy - s * lerp(p[1], q[1], w)]; });
      for (let t = 0; t < 9; t++) for (let x = 0; x < 9; x++) {
        const a = P[t * 9 + x]; if (x < 8) { const b = P[t * 9 + x + 1]; line(g, a[0], a[1], b[0], b[1], C.line, 1.2); }
        if (t < 8) { const b = P[t * 9 + 9 + x]; line(g, a[0], a[1], b[0], b[1], C.line, 1.2); }
      }
      P.forEach((p, j) => dot(g, p[0], p[1], clamp(f.W / 130, 3, 5), mix(C.blue, C.gold, Math.floor(j / 9) / 8)));
      f.text("time \u2191", 4, 16, { color: C.ink, bold: 1 }); f.text("space \u2192", f.W - 4, mh, { color: C.ink, bold: 1, align: "right" });
      const L = 40, R = f.W - 12, Y0 = f.H - 40, Y1 = mh + 34, R1 = D.rows.slice(1), lo = Math.log(.1), hi = Math.log(5);
      const X = t => lerp(L, R, clamp((Math.log(Math.max(t, .1)) - lo) / (hi - lo), 0, 1)), Y = v => lerp(Y0, Y1, v);
      [0, .5, 1].forEach(v => { line(g, L, Y(v), R, Y(v), C.line, 1); f.text("" + v, L - 8, Y(v) + 4, { align: "right" }); });
      [.1, .5, 1, 5].forEach(t => f.text("" + t, X(t), Y0 + 17, { align: t === .1 ? "left" : t === 5 ? "right" : "center" })); f.text("temperature", (L + R) / 2, Y0 + 34, { align: "center" });
      g.setLineDash([5, 5]); line(g, X(D.T0), Y1 - 8, X(D.T0), Y0, C.ink, 1.5); g.setLineDash([]); f.text("no entanglement past here", X(D.T0) + 4, Y1 - 12, { align: f.W < 560 ? "center" : "left" });
      const at = k => { const r = D.rows; let j = 0; while (j < r.length - 2 && r[j + 1][0] < T) j++; return lerp(r[j][k], r[j + 1][k], clamp((T - r[j][0]) / (r[j + 1][0] - r[j][0]), 0, 1)); };
      [[1, C.blue], [2, C.gold]].forEach(([k, c]) => { g.beginPath(); g.moveTo(X(.1), Y((R1.find(q => q[0] > .09) || R1[0])[k])); R1.forEach(q => { if (q[0] >= .1) g.lineTo(X(q[0]), Y(q[k])); }); g.strokeStyle = c; g.lineWidth = 2.5; g.stroke(); dot(g, X(T), Y(at(k)), 7, C.paper); dot(g, X(T), Y(at(k)), 5, c); });
      dot(g, L + 14, Y(.3), 5, C.blue); f.text("space", L + 25, Y(.3) + 4, { color: C.ink }); dot(g, L + 14, Y(.12), 5, C.gold); f.text("time", L + 25, Y(.12) + 4, { color: C.ink });
      f.say("Space can be read with a score of " + at(1).toFixed(2) + " and time with " + at(2).toFixed(2) + ". 1 is perfect." + (T > D.T0 ? " No entanglement is left between the parts." : ""));
    }
  };

  /* Inside a black hole: entanglement freezes, contact ends (computed) */
  FIGS.frozen = {
    label: "On the way to the center of a black hole, entanglement levels off at 63 and 23 percent of its peak while the distance a signal can still travel falls to zero.",
    height: W => W < 560 ? W * 1.45 : Math.min(W * .56, 400),
    init(f) {
      f.k = 0; f.go = null; const D = window.HOLE;
      f.at = (A, q) => { const x = D.r.map(r => -Math.log10(r)); if (q <= x[0]) return A[0]; for (let i = 1; i < x.length; i++) if (q <= x[i]) return lerp(A[i - 1], A[i], (q - x[i - 1]) / (x[i] - x[i - 1])); return A[A.length - 1]; };
      f.reach = q => 2 * Math.asin(Math.sqrt(Math.min(1, Math.pow(10, -q))));
      const name = q => { const n = Math.round(Math.pow(10, q)); return q < .005 ? "at the horizon" : n < 10 ? Math.pow(10, -q).toFixed(2) + " × horizon" : "horizon ÷ " + (q < 6 ? (+n.toPrecision(2)).toLocaleString("en-US") : Math.pow(10, q - 3 * Math.floor(q / 3)).toFixed(0) + " " + ["", "", "million", "billion", "trillion"][Math.floor(q / 3)]); };
      f.sl = f.slider("Fall toward the center", 0, 120, 1, STILL ? 12 : 0, (v, u) => { f.k = v / 10; if (u) f.go = null; }, v => name(v / 10));
      f.k = f.sl.get() / 10; f.button("Replay", () => { f.go = 0; });
    },
    enter(f) { f.go = -.8; }, live: f => f.go !== null,
    draw(f, dt) {
      if (f.go !== null) { f.go += dt; const p = clamp(f.go / 8, 0, 1); f.sl.set(Math.round(p * 120)); if (p >= 1) f.go = null; }
      const D = window.HOLE, g = f.g, tall = f.W < 560, a = f.reach(f.k), link = f.at(D.sphere, f.k), n = 24;
      const cw = tall ? f.W : f.W * .42, chH = tall ? f.H * .5 : f.H, R = Math.min(cw / 2 - 16, chH / 2 - 44), cx = cw / 2, cy = 34 + R;
      f.text("A ring around the shrinking sphere", cx, 16, { align: "center", color: C.ink, bold: 1 });
      g.beginPath(); g.moveTo(cx, cy); g.arc(cx, cy, R, -Math.PI / 2 - a, -Math.PI / 2 + a); g.closePath(); g.fillStyle = C.panel; g.fill();
      const P = [...Array(n)].map((_, i) => { const t = i / n * TAU - Math.PI / 2; return [cx + R * Math.cos(t), cy + R * Math.sin(t)]; });
      P.forEach((p, i) => { const q = P[(i + 1) % n]; line(g, p[0], p[1], q[0], q[1], C.gold, .8 + 5 * link); });
      P.forEach((p, i) => { const d = Math.min(i, n - i) / n * TAU, on = d <= a + 1e-6; dot(g, p[0], p[1], i ? 6 : 9, C.paper); dot(g, p[0], p[1], i ? 4.5 : 7, on ? C.ink : C.line); });
      f.text("gold: entanglement", cx, cy + R + 24, { align: "center" }); f.text("wedge: all the top dot can still reach", cx, cy + R + 41, { align: "center" });
      const L = (tall ? 0 : cw + 18) + 42, Rr = f.W - 14, T = (tall ? chH + 34 : 34), B = f.H - 42, X = q => lerp(L, Rr, q / 12), Y = v => lerp(B, T, v);
      f.text("Share of largest value", L - 34, T - 18, { color: C.ink, bold: 1 });
      [0, .5, 1].forEach(v => { line(g, L, Y(v), Rr, Y(v), C.line, 1); f.text(v * 100 + "%", L - 6, Y(v) + 4, { align: "right" }); });
      [[0, "horizon", "left"], [6, "÷ million", "center"], [12, "÷ trillion", "right"]].forEach(([q, s, al]) => f.text(s, X(q), B + 17, { align: al }));
      f.text("distance from the center", (L + Rr) / 2, B + 34, { align: "center" });
      const S = [[q => f.at(D.tunnel, q), C.blue, "entanglement, along"], [q => f.at(D.sphere, q), C.gold, "entanglement, around"], [q => f.reach(q) / Math.PI, C.ink, "contact"]];
      S.forEach(([h, c]) => { g.globalAlpha = .28; g.beginPath(); for (let q = 0; q <= 12.001; q += .05) g.lineTo(X(q), Y(h(q))); g.strokeStyle = c; g.lineWidth = 2; g.stroke();
        g.globalAlpha = 1; g.beginPath(); for (let q = 0; q <= f.k + .001; q += .05) g.lineTo(X(q), Y(h(q))); g.stroke(); });
      S.forEach(([h, c]) => { dot(g, X(f.k), Y(h(f.k)), 7, C.paper); dot(g, X(f.k), Y(h(f.k)), 5, c); });
      f.text(S[1][2], Rr, Y(.63) - 9, { align: "right", color: C.ink }); f.text(S[0][2], Rr, Y(.23) - 9, { align: "right", color: C.ink }); f.text(S[2][2], Rr, Y(0) - 8, { align: "right", color: C.ink });
      const deg = a * 180 / Math.PI, m = v => (v * 100).toFixed(0) + "%";
      f.say("Entanglement left: " + m(link) + " around, " + m(f.at(D.tunnel, f.k)) + " along. A signal can still travel " + (deg >= 10 ? deg.toFixed(0) : deg >= .1 ? deg.toFixed(1) : "under 0.1") + "° around the sphere.");
    }
  };

  /* 7. Moving clocks */
  FIGS.clocks = {
    label: "Two clocks. The traveler's clock runs slower as its speed approaches the speed of light.",
    height: W => Math.min(W * .5, 290),
    init(f) {
      f.v = .9; f.e = 0; f.tr = 0;
      f.slider("Traveler's speed", 0, 100, 1, 50, q => { f.v = q <= 50 ? q / 50 * .9 : 1 - Math.pow(10, -1 - (q - 50) / 50 * 3); }, q => { const v = q <= 50 ? q / 50 * .9 : 1 - Math.pow(10, -1 - (q - 50) / 50 * 3); return (v * 100).toFixed(q <= 50 ? 1 : 2) + "% of light speed"; });
      if (STILL) { f.e = 1; f.tr = Math.sqrt(1 - .81); }
    },
    draw(f, dt) {
      const gm = 1 / Math.sqrt(1 - f.v * f.v), g = f.g; f.e += dt * .25; f.tr += dt * .25 / gm;
      const R = Math.min(f.W / 4 - 18, f.H / 2 - 26);
      [[f.W * .26, f.e, "Earth", C.blue], [f.W * .74, f.tr, "Traveler", C.gold]].forEach(([x, t, n, c]) => {
        const y = R + 10; g.beginPath(); g.arc(x, y, R, 0, TAU); g.strokeStyle = C.ink; g.lineWidth = 2; g.stroke();
        for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; line(g, x + Math.sin(a) * R * .87, y - Math.cos(a) * R * .87, x + Math.sin(a) * R * .95, y - Math.cos(a) * R * .95, C.muted, 1.5); }
        const a = t * TAU; line(g, x, y, x + Math.sin(a) * R * .78, y - Math.cos(a) * R * .78, c, 4); dot(g, x, y, 5, C.ink);
        f.text(n, x, y + R + 24, { align: "center", color: C.ink, bold: 1, size: 14 });
      });
      f.say("One year for the traveler is " + (gm < 10 ? gm.toFixed(2) : gm.toFixed(1)) + " years on Earth.");
    }
  };

  /* 8. Page–Wootters */
  FIGS.pw = {
    label: "From outside, an entangled clock and system never change. From inside, the system moves as the clock advances.",
    height: W => W < 450 ? 180 : W < 560 ? 220 : 290,
    init(f) {
      f.k = 3; f.auto = !STILL;
      f.sl = f.slider("Inside clock reads", 0, 11, 1, 3, (v, u) => { f.k = v; f.s0 = v; if (u) f.auto = false; }, v => "" + (v === 0 ? 12 : v));
      f.button("Let it run", () => { f.auto = true; f.t = f.k * .8; });
      f.t = 3 * .8;
    },
    live: f => f.auto,
    draw(f, dt) {
      if (dt) { const k = Math.floor(f.t / .8) % 12; if (k !== f.k) f.sl.set(k); }
      const g = f.g, h = f.W / 2, R = Math.min(h / 4 - 7, f.H / 3.4), cy = f.H * .55;
      const face = (x, set, col) => {
        g.beginPath(); g.arc(x, cy, R, 0, TAU); g.strokeStyle = C.ink; g.lineWidth = 1.5; g.stroke();
        for (const [k, al] of set) { const a = k / 12 * TAU; g.globalAlpha = al; line(g, x, cy, x + Math.sin(a) * R * .8, cy - Math.cos(a) * R * .8, col, 3.5); } g.globalAlpha = 1;
      };
      const full = [...Array(12)].map((_, k) => [k, .32]);
      const pan = (o, name, set) => {
        f.text(name, o + h / 2, 22, { align: "center", color: C.ink, bold: 1, size: 14 });
        face(o + h * .26, set, C.blue); face(o + h * .74, set, C.gold);
        f.text("clock", o + h * .26, cy + R + 22, { align: "center" }); f.text("system", o + h * .74, cy + R + 22, { align: "center" });
      };
      pan(0, "Seen from outside", full); pan(h, "Seen from inside", [[f.k, 1]]);
      line(g, h, 8, h, f.H - 8, C.line, 1);
      f.say("Outside: all twelve pairings at once, and nothing ever changes. Inside: whatever the clock reads, the system matches it.");
    }
  };

  /* 9. The page that writes itself: Rule 110 */
  FIGS.rule = {
    label: "A pattern grows row by row from a fixed rule. Changing one cell in the first row changes much of the page below.",
    height: W => Math.min(W * .8, 460),
    init(f) {
      f.n = 121; f.rows = 96; const s = []; let x = 2026; for (let i = 0; i < f.n; i++) { x = (x * 1103515245 + 12345) % 2147483648; s.push(x / 2147483648 > .5 ? 1 : 0); }
      f.base = s; f.flip = -1; f.shown = STILL ? f.rows : 0;
      f.make = r0 => { const G = [r0.slice()]; for (let i = 1; i < f.rows; i++) { const p = G[i - 1], q = []; for (let j = 0; j < f.n; j++) { const c = (p[(j + f.n - 1) % f.n] << 2) | (p[j] << 1) | p[(j + 1) % f.n]; q.push((110 >> c) & 1); } G.push(q); } return G; };
      f.A = f.make(s); f.B = f.A;
      f.set = j => { f.flip = j; const t = s.slice(); if (j >= 0) t[j] ^= 1; f.B = f.make(t); f.shown = STILL ? f.rows : 0; };
      const pick = () => { let j; do j = Math.floor(f.n * (.35 + Math.random() * .6)); while (j === f.flip); return j; };
      f.button("Change one choice", () => f.set(pick())); f.button("Undo", () => f.set(-1));
      if (STILL) f.set(100);
    },
    live: f => f.shown < f.rows,
    draw(f, dt) {
      if (dt) f.shown = Math.min(f.rows, f.shown + dt * 26);
      const g = f.g, w = f.W / f.n, h = f.H / f.rows; let diff = 0, tot = 0;
      for (let i = 0; i < Math.floor(f.shown); i++) for (let j = 0; j < f.n; j++) {
        const b = f.B[i][j], d = b !== f.A[i][j]; tot++; if (d) diff++;
        if (b || d) { g.globalAlpha = d && !b ? .4 : 1; g.fillStyle = d ? C.gold : C.blue; g.fillRect(j * w, i * h, w + .3, h + .3); }
      }
      g.globalAlpha = 1;
      if (f.flip >= 0) { g.strokeStyle = C.ink; g.lineWidth = 2; g.strokeRect(f.flip * w - 3, 0, w + 6, h + 5); }
      f.say(f.flip < 0 ? "The rule never changes and nothing is random, yet the only general way to see row 96 is to live through rows 1 to 95." :
        "One changed choice (boxed) altered " + (tot ? (diff / tot * 100).toFixed(0) : 0) + "% of the cells so far, shown in the second color.");
    }
  };

  /* 15. A looped machine and a loop-free one with identical behavior */
  FIGS.loop = {
    label: "Two machines get the same input. One feeds its output back into itself and the other does not. Their outputs are always identical.",
    height: W => W < 450 ? 330 : 360,
    init(f) {
      f.reset = () => { f.u = []; f.o = []; f.x = [0, 0, 0]; f.line = Array(12).fill(0); f.w = 0; };
      f.step = u => {
        const x = f.x; f.x = [u ^ x[2], x[0], x[1]]; f.line = [u, ...f.line.slice(0, 11)];
        const b = f.line[2] ^ f.line[5] ^ f.line[8] ^ f.line[11];
        f.u.push(u); f.o.push([f.x[2], b]);
      };
      f.reset(); f.button("New random input", () => { f.reset(); if (STILL) f.fill(); });
      f.fill = () => { while (f.u.length < 12) f.step(Math.random() < .5 ? 1 : 0); };
      if (STILL) f.fill();
    },
    draw(f, dt) {
      f.w += dt; if (dt && f.w > .55) { if (f.u.length >= 12) { if (f.w > 3) f.reset(); } else { f.w = 0; f.step(Math.random() < .5 ? 1 : 0); } }
      const g = f.g, h = f.W / 2, r = f.W < 450 ? 11 : 15, y = 105;
      const node = (x, y, on, c, q) => { dot(g, x, y, q || r, on ? c : C.panel); g.beginPath(); g.arc(x, y, q || r, 0, TAU); g.strokeStyle = C.ink; g.lineWidth = 1.5; g.stroke(); };
      f.text("With a loop", h / 2, 20, { align: "center", bold: 1, color: C.ink, size: 14 });
      f.text("No loop", h * 1.5, 20, { align: "center", bold: 1, color: C.ink, size: 14 });
      const X = [h * .2, h * .5, h * .8];
      line(g, X[0], y, X[2], y, C.muted, 2);
      g.beginPath(); g.moveTo(X[2], y); g.bezierCurveTo(X[2], y - 85, X[0], y - 85, X[0], y); g.strokeStyle = C.gold; g.lineWidth = 3; g.stroke();
      X.forEach((x, i) => node(x, y, f.x[i], C.blue));
      const rr = Math.min(9, h / 34), L = i => h * 1.08 + i * h * .84 / 11, oy = y + 38;
      line(g, L(0), y - 30, L(11), y - 30, C.muted, 2);
      [2, 5, 8, 11].forEach(i => line(g, L(i), y - 30, h * 1.5, oy, C.muted, 1.5));
      f.line.forEach((v, i) => node(L(i), y - 30, v, C.blue, rr)); node(h * 1.5, oy, f.o.length ? f.o[f.o.length - 1][1] : 0, C.blue);
      line(g, h, 8, h, 160, C.line, 1);
      const lx = f.W < 450 ? 74 : 110, cw = (f.W - lx - 8) / 12, top = 190, ch = (f.H - top - 8) / 3;
      ["Input", "Loop", "No loop"].forEach((n, k) => {
        f.text(n, 4, top + ch * (k + .5), { color: C.ink, base: "middle" });
        for (let i = 0; i < 12; i++) {
          const on = i < f.u.length ? (k ? f.o[i][k - 1] : f.u[i]) : 0;
          g.fillStyle = on ? (k ? C.blue : C.gold) : C.panel; g.fillRect(lx + i * cw + 1.5, top + k * ch + 4, cw - 3, ch - 8);
        }
      });
      const same = f.o.every(q => q[0] === q[1]);
      f.say(f.u.length < 1 ? "Feeding both machines the same input." : "Steps so far: " + f.u.length + ". Outputs " + (same ? "identical." : "differ."));
    }
  };

  /* 16. Rendering against integration (computed data) */
  FIGS.nets = {
    label: "Three hundred random networks plotted by how well they render a hidden world and how integrated they are. The two do not rise together.",
    height: W => Math.min(W * .7, 400),
    init(f) { f.go = STILL ? 1 : 0; f.button("Replay", () => { f.go = STILL ? 1 : 0; }); },
    live: f => f.go < 1,
    draw(f, dt) {
      f.go = Math.min(1, f.go + dt / 4);
      const g = f.g, D = window.MIND.nets, L = 46, T = 30, B = f.H - 44, Rr = f.W - 12, X = v => lerp(L, Rr, v / .5), Y = v => lerp(B, T, Math.sqrt(v / .56));
      [0, .05, .2, .5].forEach(v => { line(g, L, Y(v), Rr, Y(v), C.line, 1); f.text("" + v, L - 8, Y(v) + 4, { align: "right" }); });
      [0, .25, .5].forEach(v => f.text("" + v, X(v), B + 17, { align: v === .5 ? "right" : "center" }));
      f.text("Integration (bits, stretched scale)", 4, 16); f.text("Rendering: information about the world (bits)", (L + Rr) / 2, B + 35, { align: "center" });
      const n = Math.round(D.length * f.go); g.globalAlpha = .75;
      for (let i = 0; i < n; i++) dot(g, X(D[i][0]), Y(D[i][1]), clamp(f.W / 150, 3, 4.5), C.blue); g.globalAlpha = 1;
      f.say(n < D.length ? "Networks measured: " + n + "." : "300 networks. Rank correlation −0.43. The rule needed at least +0.5.");
    }
  };

  /* 17. The mark of one choice (computed data) */
  FIGS.mark = {
    label: "The effect of changing one part spreads along a chain of twelve and fades from each part, while the whole chain keeps it completely.",
    height: W => W < 450 ? 430 : 470,
    init(f) {
      f.k = STILL ? 39 : 0; f.go = null;
      f.sl = f.slider("Time", 0, 39, 1, f.k, (v, u) => { f.k = v; if (u) f.go = null; }, v => (v / 2).toFixed(1));
      f.button("Replay", () => { f.go = 0; });
    },
    enter(f) { f.go = -.8; }, live: f => f.go !== null,
    draw(f, dt) {
      if (f.go !== null) { f.go += dt; const k = clamp(Math.floor(f.go * 5), 0, 39); f.sl.set(k); if (f.go > 8) f.go = null; }
      const g = f.g, D = window.MIND, n = 12, L = 4, w = (f.W - 8) / n, T = 28, mapH = f.H * .5 - T, h = mapH / 40;
      f.text("Twelve parts, side by side. Time runs down.", L, 16);
      for (let i = 0; i <= f.k; i++) for (let j = 0; j < n; j++) { g.fillStyle = mix(C.panel, C.gold, Math.sqrt(D.heat[i][j])); g.fillRect(L + j * w + 1, T + i * h, w - 2, h + .5); }
      const top = f.H * .5 + 34, B = f.H - 40;
      f.text(f.W < 450 ? "Mark shown by a piece of each size, late on" : "How much of the mark a piece of each size shows, at late times", L, top - 14);
      const done = f.k >= 39;
      line(g, L, B, f.W - 4, B, C.line, 1);
      D.size.forEach((v, i) => { g.globalAlpha = done ? 1 : .25; g.fillStyle = i === n - 1 ? C.gold : C.blue; g.fillRect(L + i * w + 3, lerp(B, top, v), w - 6, (B - top) * v); g.globalAlpha = 1; f.text("" + (i + 1), L + (i + .5) * w, B + 16, { align: "center" }); });
      f.text("parts you can look at", f.W / 2, B + 34, { align: "center" });
      f.say("Largest mark on any one part now: " + Math.max(...D.heat[f.k]).toFixed(2) + ". Mark on the whole chain: 1.00.");
    }
  };

  /* A looped machine and a loop-free one with identical behavior */
  FIGS.loop = {
    label: "Two machines get the same input. One feeds its output back into itself and the other does not. Their outputs are always identical.",
    height: W => W < 450 ? 330 : 360,
    init(f) {
      f.reset = () => { f.u = []; f.o = []; f.x = [0, 0, 0]; f.line = Array(12).fill(0); f.w = 0; };
      f.step = u => {
        const x = f.x; f.x = [u ^ x[2], x[0], x[1]]; f.line = [u, ...f.line.slice(0, 11)];
        const b = f.line[2] ^ f.line[5] ^ f.line[8] ^ f.line[11];
        f.u.push(u); f.o.push([f.x[2], b]);
      };
      f.reset(); f.button("New random input", () => { f.reset(); if (STILL) f.fill(); });
      f.fill = () => { while (f.u.length < 12) f.step(Math.random() < .5 ? 1 : 0); };
      if (STILL) f.fill();
    },
    draw(f, dt) {
      f.w += dt; if (dt && f.w > .55) { if (f.u.length >= 12) { if (f.w > 3) f.reset(); } else { f.w = 0; f.step(Math.random() < .5 ? 1 : 0); } }
      const g = f.g, h = f.W / 2, r = f.W < 450 ? 11 : 15, y = 105;
      const node = (x, y, on, c, q) => { dot(g, x, y, q || r, on ? c : C.panel); g.beginPath(); g.arc(x, y, q || r, 0, TAU); g.strokeStyle = C.ink; g.lineWidth = 1.5; g.stroke(); };
      f.text("With a loop", h / 2, 20, { align: "center", bold: 1, color: C.ink, size: 14 });
      f.text("No loop", h * 1.5, 20, { align: "center", bold: 1, color: C.ink, size: 14 });
      const X = [h * .2, h * .5, h * .8];
      line(g, X[0], y, X[2], y, C.muted, 2);
      g.beginPath(); g.moveTo(X[2], y); g.bezierCurveTo(X[2], y - 85, X[0], y - 85, X[0], y); g.strokeStyle = C.gold; g.lineWidth = 3; g.stroke();
      X.forEach((x, i) => node(x, y, f.x[i], C.blue));
      const rr = Math.min(9, h / 34), L = i => h * 1.08 + i * h * .84 / 11, oy = y + 38;
      line(g, L(0), y - 30, L(11), y - 30, C.muted, 2);
      [2, 5, 8, 11].forEach(i => line(g, L(i), y - 30, h * 1.5, oy, C.muted, 1.5));
      f.line.forEach((v, i) => node(L(i), y - 30, v, C.blue, rr)); node(h * 1.5, oy, f.o.length ? f.o[f.o.length - 1][1] : 0, C.blue);
      line(g, h, 8, h, 160, C.line, 1);
      const lx = f.W < 450 ? 74 : 110, cw = (f.W - lx - 8) / 12, top = 190, ch = (f.H - top - 8) / 3;
      ["Input", "Loop", "No loop"].forEach((n, k) => {
        f.text(n, 4, top + ch * (k + .5), { color: C.ink, base: "middle" });
        for (let i = 0; i < 12; i++) {
          const on = i < f.u.length ? (k ? f.o[i][k - 1] : f.u[i]) : 0;
          g.fillStyle = on ? (k ? C.blue : C.gold) : C.panel; g.fillRect(lx + i * cw + 1.5, top + k * ch + 4, cw - 3, ch - 8);
        }
      });
      const same = f.o.every(q => q[0] === q[1]);
      f.say(f.u.length < 1 ? "Feeding both machines the same input." : "Steps so far: " + f.u.length + ". Outputs " + (same ? "identical." : "differ."));
    }
  };

  /* Rendering against integration (computed data) */
  FIGS.nets = {
    label: "Three hundred random networks plotted by how well they render a hidden world and how integrated they are. The two do not rise together.",
    height: W => Math.min(W * .7, 400),
    init(f) { f.go = STILL ? 1 : 0; f.button("Replay", () => { f.go = STILL ? 1 : 0; }); },
    live: f => f.go < 1,
    draw(f, dt) {
      f.go = Math.min(1, f.go + dt / 4);
      const g = f.g, D = window.MIND.nets, L = 46, T = 30, B = f.H - 44, Rr = f.W - 12, X = v => lerp(L, Rr, v / .5), Y = v => lerp(B, T, Math.sqrt(v / .56));
      [0, .05, .2, .5].forEach(v => { line(g, L, Y(v), Rr, Y(v), C.line, 1); f.text("" + v, L - 8, Y(v) + 4, { align: "right" }); });
      [0, .25, .5].forEach(v => f.text("" + v, X(v), B + 17, { align: v === .5 ? "right" : "center" }));
      f.text("Integration (bits, stretched scale)", 4, 16); f.text("Rendering: information about the world (bits)", (L + Rr) / 2, B + 35, { align: "center" });
      const n = Math.round(D.length * f.go); g.globalAlpha = .75;
      for (let i = 0; i < n; i++) dot(g, X(D[i][0]), Y(D[i][1]), clamp(f.W / 150, 3, 4.5), C.blue); g.globalAlpha = 1;
      f.say(n < D.length ? "Networks measured: " + n + "." : "300 networks. Rank correlation −0.43. The rule needed at least +0.5.");
    }
  };

  /* The mark of one choice (computed data) */
  FIGS.mark = {
    label: "The effect of changing one part spreads along a chain of twelve and fades from each part, while the whole chain keeps it completely.",
    height: W => W < 450 ? 430 : 470,
    init(f) {
      f.k = STILL ? 39 : 0; f.go = null;
      f.sl = f.slider("Time", 0, 39, 1, f.k, (v, u) => { f.k = v; if (u) f.go = null; }, v => (v / 2).toFixed(1));
      f.button("Replay", () => { f.go = 0; });
    },
    enter(f) { f.go = -.8; }, live: f => f.go !== null,
    draw(f, dt) {
      if (f.go !== null) { f.go += dt; const k = clamp(Math.floor(f.go * 5), 0, 39); f.sl.set(k); if (f.go > 8) f.go = null; }
      const g = f.g, D = window.MIND, n = 12, L = 4, w = (f.W - 8) / n, T = 28, mapH = f.H * .5 - T, h = mapH / 40;
      f.text("Twelve parts, side by side. Time runs down.", L, 16);
      for (let i = 0; i <= f.k; i++) for (let j = 0; j < n; j++) { g.fillStyle = mix(C.panel, C.gold, Math.sqrt(D.heat[i][j])); g.fillRect(L + j * w + 1, T + i * h, w - 2, h + .5); }
      const top = f.H * .5 + 34, B = f.H - 40;
      f.text(f.W < 450 ? "Mark shown by a piece of each size, late on" : "How much of the mark a piece of each size shows, at late times", L, top - 14);
      const done = f.k >= 39;
      line(g, L, B, f.W - 4, B, C.line, 1);
      D.size.forEach((v, i) => { g.globalAlpha = done ? 1 : .25; g.fillStyle = i === n - 1 ? C.gold : C.blue; g.fillRect(L + i * w + 3, lerp(B, top, v), w - 6, (B - top) * v); g.globalAlpha = 1; f.text("" + (i + 1), L + (i + .5) * w, B + 16, { align: "center" }); });
      f.text("parts you can look at", f.W / 2, B + 34, { align: "center" });
      f.say("Largest mark on any one part now: " + Math.max(...D.heat[f.k]).toFixed(2) + ". Mark on the whole chain: 1.00.");
    }
  };

  /* Messages before the end of time (exact) */
  FIGS.messages = {
    label: "Two collapsing universes side by side. Light bounces between two people. On the left it stops arriving. On the right it bounces forever.",
    height: W => Math.min(W * .85, 430),
    init(f) { f.max = 14; f.u = STILL ? f.max : 0; f.button("Replay", () => { f.u = 0; }); },
    live: f => f.u < f.max,
    draw(f, dt) {
      f.u = Math.min(f.max, f.u + dt * 1.6);
      const g = f.g, T = 46, B = f.H - 26, D = 1.2, Y = u => lerp(T, B, u / f.max), pw = Math.min(170, f.W * .3), n = [];
      [[f.W * .24, u => 3 * (1 - Math.exp(-u / 3)), "ordinary matter"], [f.W * .77, u => u, "the matter described"]].forEach(([cx, eta, name]) => {
        const L = cx - pw / 2, R = cx + pw / 2, X = e => { const k = Math.floor(e / D), r = e / D - k; return k % 2 ? lerp(R, L, r) : lerp(L, R, r); };
        f.text(name, cx, 16, { align: "center", color: C.ink, bold: true });
        line(g, L, T, L, B, C.blue, 3); line(g, R, T, R, B, C.blue, 3);
        g.beginPath(); for (let u = 0; u <= f.u + 1e-9; u += .02) g.lineTo(X(eta(u)), Y(u)); g.strokeStyle = C.gold; g.lineWidth = 2; g.stroke();
        dot(g, X(eta(f.u)), Y(f.u), 5, C.gold); n.push(Math.floor(eta(f.u) / D + 1e-9));
      });
      f.text("time left: 1", f.W * .505, T + 4, { align: "center" }); f.text("a millionth", f.W * .505, B + 4, { align: "center" });
      f.say("Messages received: " + n[0] + " on the left, " + n[1] + " on the right" + (f.u >= f.max ? ". The left will never get another. The right has no last one." : "."));
    }
  };

  /* Does a choice last in a world with chance? (curves exact, histories simulated) */
  FIGS.fade = {
    label: "Two worlds with accidents. In each, one history starts all dark and one all light. Where cells only copy themselves the two histories dissolve into the same noise. Where neighbors vote, they stay apart.",
    height: W => W < 450 ? 470 : 500,
    init(f) {
      f.k = STILL ? 400 : 0; f.go = null;
      let x = 7; const rnd = () => (x = (x * 1103515245 + 12345) % 2147483648) / 2147483648;
      f.h = [0, 1].map(v => [0, 1].map(s => {
        let a = Array(10).fill(s); const rows = [a];
        for (let t = 1; t <= 400; t++) { a = a.map((q, i) => { const n = v ? +(a[(i + 9) % 10] + q + a[(i + 1) % 10] > 1) : q; return rnd() < .01 ? 1 - n : n; }); rows.push(a); }
        return rows;
      }));
      f.sl = f.slider("Rows", 0, 400, 4, f.k, (v, u) => { f.k = v; if (u) f.go = null; });
      f.button("Replay", () => { f.go = 0; });
    },
    enter(f) { f.go = -.6; }, live: f => f.go !== null,
    draw(f, dt) {
      if (f.go !== null) { f.go += dt; const p = clamp(f.go / 8, 0, 1); f.sl.set(Math.round(p * 100) * 4); if (p >= 1) f.go = null; }
      const g = f.g, D = window.HARDER, gap = 22, pw = (f.W - gap) / 2, T = 26, ph = f.H * .52 - T, rh = ph / 101, cw = (pw - 10) / 20;
      ["Each cell copies itself", "Neighbors vote"].forEach((n, v) => {
        const x0 = v * (pw + gap); f.text(n, x0, 16, { color: C.ink, bold: true });
        for (let s = 0; s < 2; s++) for (let r = 0; r <= f.k / 4; r++) f.h[v][s][r * 4].forEach((q, i) => {
          g.fillStyle = q ? C.gold : C.blue; g.fillRect(x0 + s * (10 * cw + 10) + i * cw, T + r * rh, cw + .3, rh + .3); });
      });
      const L = 34, R = f.W - 10, top = f.H * .52 + 40, B = f.H - 40, X = r => lerp(L, R, r / 400), Y = m => lerp(B, top, m);
      f.text("Can you still tell which start it had?", 0, top - 16, { color: C.ink });
      [0, 1].forEach(v => { line(g, L, Y(v), R, Y(v), C.line, 1); f.text(v ? "yes" : "no", L - 6, Y(v) + 4, { align: "right" }); });
      [0, 200, 400].forEach(r => f.text("" + r, X(r), B + 17, { align: r === 400 ? "right" : r ? "center" : "left" })); f.text("rows", (L + R) / 2, B + 34, { align: "center" });
      const at = q => { const i = Math.min(39, Math.floor(f.k / 10)); return lerp(q[i], q[i + 1], f.k / 10 - i); };
      [[D.copy, C.muted], [D.vote, C.gold]].forEach(([q, c]) => {
        g.beginPath(); q.forEach((m, i) => { if (i * 10 <= f.k) g.lineTo(X(i * 10), Y(m)); }); g.lineTo(X(f.k), Y(at(q))); g.strokeStyle = c; g.lineWidth = 2.5; g.stroke(); dot(g, X(f.k), Y(at(q)), 5, c); });
      if (f.k > 150) { f.text("voting", X(110), Y(.97) + 22, { color: C.ink }); f.text("copying", X(125), Y(.34), { color: C.ink }); }
      f.say("Row " + f.k + ". Mark of the start: " + at(D.copy).toFixed(2) + " with copying, " + at(D.vote).toFixed(2) + " with voting.");
    }
  };

  /* Fewer places to hide with every new light (computed data) */
  FIGS.looks = {
    label: "The share of real surfaces that could have a hidden twin falls from 90 percent under one light to 27 percent under ten.",
    height: W => Math.min(W * .7, 360),
    init(f) {
      f.k = STILL ? 10 : 1; f.go = null;
      f.sl = f.slider("Lights used", 1, 10, 1, f.k, (v, u) => { f.k = v; if (u) f.go = null; });
      f.button("Replay", () => { f.go = 0; });
    },
    enter(f) { f.go = -.6; }, live: f => f.go !== null,
    draw(f, dt) {
      if (f.go !== null) { f.go += dt; f.sl.set(clamp(1 + Math.floor(f.go / .6), 1, 10)); if (f.go > 6) f.go = null; }
      const g = f.g, D = window.HARDER.looks, L = 44, R = f.W - 4, T = 22, B = f.H - 42, w = (R - L) / 10, Y = v => lerp(B, T, v);
      [0, .5, 1].forEach(v => { line(g, L, Y(v), R, Y(v), C.line, 1); f.text(v * 100 + "%", L - 8, Y(v) + 4, { align: "right" }); });
      D.forEach(([n, v], i) => {
        const on = n <= f.k; g.fillStyle = on ? (n === f.k ? C.gold : C.blue) : C.panel; g.fillRect(L + i * w + 3, Y(v), w - 6, B - Y(v));
        if (n === f.k) f.text(Math.round(v * 100) + "%", L + (i + .5) * w, Y(v) - 7, { align: "center", color: C.ink, bold: true });
        f.text("" + n, L + (i + .5) * w, B + 17, { align: "center" });
      });
      f.text("different lights the surface is seen under", (L + R) / 2, B + 35, { align: "center" });
      f.say("Under " + f.k + (f.k > 1 ? " lights" : " light") + ", " + Math.round(D[f.k - 1][1] * 100) + "% of surfaces could still have a twin nobody could tell apart.");
    }
  };

  function boot() {
    readColors(); document.querySelectorAll("[data-fig]").forEach(mount); kick();
    let to; addEventListener("resize", () => { clearTimeout(to); to = setTimeout(() => { all.forEach(f => { if (f.host.clientWidth !== f.W) size(f); }); kick(); }, 120); });
    document.addEventListener("observerchange", () => { readColors(); drawAll(); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { drawAll(); });
    addEventListener("beforeprint", () => { all.forEach(size); drawAll(); });
  }
  window.FIGURES = { all, drawAll, size, FIGS, C, dot, line, STILL };

  /* Observer switch: same words, different rendering */
  const NAMES = ["1", "2", "3"];
  function setObs(n) {
    document.documentElement.dataset.observer = n; try { localStorage.setItem("observer", n); } catch (e) {}
    document.querySelectorAll("[data-observer-pick]").forEach(b => b.setAttribute("aria-pressed", b.dataset.observerPick === n));
    document.dispatchEvent(new Event("observerchange"));
  }
  document.addEventListener("DOMContentLoaded", () => {
    let n = "1"; try { n = localStorage.getItem("observer") || "1"; } catch (e) {}
    if (!NAMES.includes(n)) n = "1";
    document.querySelectorAll("[data-observer-pick]").forEach(b => b.addEventListener("click", () => setObs(b.dataset.observerPick)));
    setObs(n); boot();
  });
})();
