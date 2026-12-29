/* Figures for "The Price of an Event". Uses the canvas helpers exposed by assets/anim.js. */
(function () {
  "use strict";
  const { FIGS, C, dot, line, STILL } = window.FIGURES, TAU = Math.PI * 2;

  FIGS.sum = {
    label: "A grid of events with places along a row and time running up. One event at a time lights up and sends out two flashes. Bars below show the price of telling when, the price of telling where, and the price of the event, which is their sum.",
    height: W => Math.max(400, Math.min(W * .74, 450)),
    init(f) { f.r = 1; f.slider("Distance between places, in light steps", .4, 3, .05, 1, v => { f.r = +v; }, v => (+v).toFixed(2)); },
    draw(f) {
      const g = f.g, r = f.r, top = 14, bot = f.H - 178, st = (bot - top) / 5, L = 2, nx = Math.max(1, Math.floor((f.W / 2 - 12) / (st * r))), cx = f.W / 2, t = STILL ? .55 : f.t * .45, n = Math.floor(t), u = t - n, m = 2 * nx + 1;
      const ex = (n * 7 + 3) % m - nx, ey = (n * 3 + 1) % 4, X = cx + ex * st * r, Y = bot - 8 - ey * st - st * .3, d = u * st * 3;
      g.save(); g.beginPath(); g.rect(0, 0, f.W, bot + 6); g.clip();
      g.globalAlpha = 1 - u * .8; line(g, X, Y, X - d, Y - d, C.gold, 2.5); line(g, X, Y, X + d, Y - d, C.gold, 2.5); g.globalAlpha = 1;
      for (let i = -nx; i <= nx; i++) for (let j = 0; j < 5; j++) dot(g, cx + i * st * r, bot - 8 - j * st - st * .3, 4, C.blue);
      dot(g, X, Y, 8, C.gold); g.restore();
      const wh = .25 / r, full = 1.2, W = f.W - 60, y0 = f.H - 142, sc = v => W * v / full;
      [["Telling when", [[.5, C.blue]]], ["Telling where", [[wh, C.gold]]], ["Telling the event", [[.5, C.blue], [wh, C.gold]]]].forEach(([s, ps], i) => { const y = y0 + i * 48; let x = L; f.text(s, L, y, { color: C.ink }); ps.forEach(([v, c]) => { g.fillStyle = c; g.fillRect(x, y + 8, sc(v), 14); x += sc(v); }); f.text(ps.reduce((a, p) => a + p[0], 0).toFixed(2), x + 8, y + 20, { color: C.ink }); });
      f.say("Least energy, in units of h divided by the time step. " + (Math.abs(r - 1) < .01 ? "Here telling where costs half as much as telling when." : r < 1 ? "Places closer together cost more to tell apart." : "Places further apart cost less to tell apart."));
    }
  };

  FIGS.cone = {
    label: "Energy against momentum, with the cone that every messenger must stay inside. The floor fills the bottom of the cone up to a flat top. The upright grid fills a chevron of the same area, which reaches higher.",
    height: W => Math.min((W / 2 - 16) / 2.5, 190) * 1.55 + 92,
    init(f) { f.s = 1; f.slider("Share of the messenger filled in", .05, 1, .01, 1, v => { f.s = +v; }, v => Math.round(v * 100) + "%"); },
    draw(f) {
      const g = f.g, w = f.W / 2, S = Math.min((w - 16) / 2.5, 190), y0 = f.H - 40, s = STILL ? 1 : f.s;
      [w / 2, w * 1.5].forEach((cx, q) => {
        const X = p => cx + p * S, Y = e => y0 - e * S; g.beginPath();
        if (q === 0) { const h = Math.sqrt(s); g.moveTo(X(0), Y(0)); g.lineTo(X(-h), Y(h)); g.lineTo(X(h), Y(h)); }
        else { g.moveTo(X(0), Y(0)); g.lineTo(X(-.5), Y(.5)); g.lineTo(X(-.5), Y(.5 + s)); g.lineTo(X(0), Y(s)); g.lineTo(X(.5), Y(.5 + s)); g.lineTo(X(.5), Y(.5)); }
        g.closePath(); g.globalAlpha = .55; g.fillStyle = q ? C.gold : C.blue; g.fill(); g.globalAlpha = 1;
        line(g, X(0), Y(0), X(-1.2), Y(1.2), C.ink, 1.5); line(g, X(0), Y(0), X(1.2), Y(1.2), C.ink, 1.5);
        const m = q ? .25 + s / 2 : 2 / 3 * Math.sqrt(s); line(g, X(-1.2), Y(m), X(1.2), Y(m), C.line, 2); 
        f.text(q ? "Upright grid" : "The floor", cx, 16, { align: "center", color: C.ink }); f.text("average energy " + m.toFixed(2), cx, 36, { align: "center" });
        f.text("momentum", cx, y0 + 26, { align: "center" });
      });
      f.say(s > .995 ? "Both are full. The floor averages 0.67, an upright grid 0.75. The best slanted grid we found has 0.68." : "The level line marks the average energy so far. Energy runs up.");
    }
  };

  FIGS.flash = {
    label: "Space across and time up, with a grid of events. With one flash, all events along a slanted light path fit. With two flashes, only the event where both paths cross fits.",
    height: W => Math.min(W * .8, 400),
    init(f) { f.two = 0; f.slider("Flashes", 1, 2, 1, 1, v => { f.two = Math.round(v) - 1; }, v => String(Math.round(v))); },
    draw(f) {
      const g = f.g, st = Math.min(f.W / 9.4, (f.H - 30) / 6.6), cx = f.W / 2, y0 = f.H - 34, n = STILL ? 0 : Math.floor(f.t / 4), ex = [0, -1, 1, 0][n % 4], ey = [2, 1, 2, 3][n % 4], X = i => cx + i * st, Y = j => y0 - j * st;
      g.save(); g.beginPath(); g.rect(0, 24, f.W, y0 + st * .45 - 24); g.clip();
      line(g, X(ex - 7), Y(ey - 7), X(ex + 7), Y(ey + 7), C.gold, 2.5); if (f.two) line(g, X(ex + 7), Y(ey - 7), X(ex - 7), Y(ey + 7), C.gold, 2.5);
      let c = 0; for (let i = -4; i <= 4; i++) for (let j = 0; j <= 5; j++) { const fit = f.two ? i === ex && j === ey : i - ex === j - ey; c += fit; dot(g, X(i), Y(j), fit ? 8 : 4, fit ? C.gold : C.blue); }
      g.restore(); f.text("space", cx, f.H - 2, { align: "center" }); f.text("time ↑", 2, 14);
      f.say(f.two ? "Two flashes: one event fits." : "One flash: " + c + " of the events shown fit, all on one light path. Move the slider to add a second flash.");
    }
  };
})();
