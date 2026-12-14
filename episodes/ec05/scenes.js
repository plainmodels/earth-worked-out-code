/* ec05: Tornado Alley. Episode-only scenes, loaded after earth/engine/engine.js. */
const EC5 = { lon0: -125, lon1: -65, lat0: 18, lat1: 56 };
const ec05_cols = { moist: [31, 111, 139], dry: [196, 128, 58], jet: [112, 82, 160], index: [217, 85, 44] };
function ec05_proj(x0, y0, w) {           // equirectangular, latitude stretched 1.17x (about 1/cos 31 deg) so mid-latitudes look right
  const sx = w / (EC5.lon1 - EC5.lon0), sy = sx * 1.17;
  return { X: (lo) => x0 + (lo - EC5.lon0) * sx, Y: (la) => y0 + (EC5.lat1 - la) * sy, h: (EC5.lat1 - EC5.lat0) * sy, sx, sy };
}
function ec05_ring(P, r) { ctx.beginPath(); r.forEach(([lo, la], i) => (i ? ctx.lineTo(P.X(lo), P.Y(la)) : ctx.moveTo(P.X(lo), P.Y(la)))); ctx.closePath(); }
function ec05_base(P, w) {
  ctx.save(); ctx.beginPath(); ctx.rect(P.X(EC5.lon0), P.Y(EC5.lat1), w, P.h); ctx.clip();
  ctx.fillStyle = "#dfe9ec"; ctx.fillRect(P.X(EC5.lon0), P.Y(EC5.lat1), w, P.h);                  // sea
  ctx.fillStyle = "#f6f1e6"; EP.data.land.forEach((r) => { ec05_ring(P, r); ctx.fill(); });       // land
  ctx.restore();
}
function ec05_layer(P, name, col, alpha) {
  const L = EP.data.layers[name], lo = EP.data.lons, la = EP.data.lats, c = ec05_cols[col] || col, cw = P.sx * 0.5 + 1.6, ch = P.sy * 0.5 + 1.6;
  for (let i = 0; i < la.length; i++) for (let k = 0; k < lo.length; k++) { const v = L[i][k]; if (v < 0.02) continue;
    ctx.fillStyle = `rgba(${c[0]},${c[1]},${c[2]},${(Math.min(1, v) * 0.85 * alpha).toFixed(3)})`; ctx.fillRect(P.X(lo[k]) - cw / 2, P.Y(la[i]) - ch / 2, cw, ch); }
}
function ec05_lines(P, w) {
  ctx.save(); ctx.beginPath(); ctx.rect(P.X(EC5.lon0), P.Y(EC5.lat1), w, P.h); ctx.clip();
  ctx.strokeStyle = "rgba(31,42,48,0.55)"; ctx.lineWidth = 1.6; EP.data.countries.forEach((r) => { ec05_ring(P, r); ctx.stroke(); });
  ctx.restore(); rect(P.X(EC5.lon0), P.Y(EC5.lat1), w, P.h, null, 4, C.faint, 2);
}
function ec05_front(P, a) {
  ctx.globalAlpha = a; line(EP.data.front.map(([la, lo]) => [P.X(lo), P.Y(la)]), C.rock, 6, [16, 10]);
  ctx.fillStyle = "rgba(138,122,99,0.16)"; ctx.beginPath(); ctx.moveTo(P.X(EC5.lon0), P.Y(EC5.lat1));
  EP.data.front.slice().reverse().forEach(([la, lo]) => ctx.lineTo(P.X(lo), P.Y(la))); ctx.lineTo(P.X(EC5.lon0), P.Y(EC5.lat0)); ctx.closePath(); ctx.fill(); ctx.globalAlpha = 1;
}
function ec05_peak(P, name, lab) {
  const R = EP.data.runs[name]; if (!R) return; const x = P.X(R.peak_lon), y = P.Y(R.peak_lat);
  ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(x, y, 16, 0, 7); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x - 26, y); ctx.lineTo(x + 26, y); ctx.moveTo(x, y - 26); ctx.lineTo(x, y + 26); ctx.stroke();
  if (lab) text(lab, x + 30, y - 18, { px: 26, weight: 900 });
}
function ec05_city(P, nm, a) {
  const c = EP.data.cities[nm]; if (!c) return; ctx.globalAlpha = a; ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(P.X(c.lon), P.Y(c.lat), 6, 0, 7); ctx.fill();
  text(nm, P.X(c.lon) + 10, P.Y(c.lat) - 8, { px: 22, weight: 700 }); ctx.globalAlpha = 1;
}
const EC5_ARROWS = { gulf: [[-95, 24], [-97, 37], C.sea, "warm, moist air from the Gulf"], west: [[-112, 37], [-100, 36], "#b07a3c", "dry air off the high ground"],
                     north: [[-100, 54], [-97, 45], C.deep, "cold air from Canada"], jet: [[-118, 42], [-82, 40], "#70529f", "jet stream"] };
S.ec05_map = (t, d, p) => {
  const w = 1100, P = ec05_proj(110, 165, w); ec05_base(P, w);
  (p.layers || []).forEach((L, i) => ec05_layer(P, L[0], L[1], fadeIn(t, d * (L[2] !== undefined ? L[2] : 0.05 + 0.2 * i), 0.8)));
  ec05_lines(P, w); if (p.front) ec05_front(P, fadeIn(t, d * p.front, 0.6));
  if (p.wall) { ctx.globalAlpha = fadeIn(t, d * 0.15, 0.5); line([[P.X(-100), P.Y(31)], [P.X(-82), P.Y(31)]], C.ink, 12); text("imaginary wall", P.X(-99), P.Y(31) + 36, { px: 24, weight: 900 }); ctx.globalAlpha = 1; }
  if (p.nogulf) { ctx.globalAlpha = fadeIn(t, d * 0.15, 0.5); ctx.fillStyle = "rgba(246,241,230,0.92)"; ctx.fillRect(P.X(-98), P.Y(31), P.X(-80.5) - P.X(-98), P.Y(18) - P.Y(31)); text("Gulf made cold", P.X(-94), P.Y(25), { px: 26, weight: 900, color: C.dim }); ctx.globalAlpha = 1; }
  (p.arrows || []).forEach((k, i) => { const A = EC5_ARROWS[k], a = fadeIn(t, d * (0.15 + 0.15 * i), 0.6); ctx.globalAlpha = a;
    arrow(P.X(A[0][0]), P.Y(A[0][1]), P.X(A[1][0]), P.Y(A[1][1]), A[2], 9); text(A[3], P.X(A[0][0]) + (k === "west" ? -10 : 14), P.Y(A[0][1]) + (k === "north" ? -14 : 34), { px: 24, weight: 900, color: A[2], align: k === "west" ? "right" : "left" }); ctx.globalAlpha = 1; });
  (p.cities || []).forEach((nm, i) => ec05_city(P, nm, fadeIn(t, d * (0.3 + 0.05 * i), 0.4)));
  if (p.peak) { ctx.globalAlpha = fadeIn(t, d * 0.6, 0.5); ec05_peak(P, p.peak, p.peaklab); ctx.globalAlpha = 1; }
  if (p.head) text(p.head, 110, 140, { px: 28, color: C.dim });
  const sx = 1270; (p.side || []).forEach((s, i) => { ctx.globalAlpha = fadeIn(t, d * (0.1 + 0.12 * i), 0.5); ctx.fillStyle = i === 0 ? C.ink : C.dim; font(i === 0 ? 40 : 30, SANS, i === 0 ? 900 : 700); ctx.textAlign = "left";
    wrapLines(ctx, s, 560).forEach((l, j) => ctx.fillText(l, sx, 260 + i * 150 + j * (i === 0 ? 48 : 38))); }); ctx.globalAlpha = 1;
  if (p.legend) { const c = ec05_cols[p.legend[0]]; for (let j = 0; j < 10; j++) { ctx.fillStyle = `rgba(${c[0]},${c[1]},${c[2]},${(0.085 * (j + 1)).toFixed(2)})`; ctx.fillRect(sx + j * 40, 900, 40, 26); }
    text(p.legend[1], sx, 960, { px: 24, color: C.dim }); text(p.legend[2], sx + 400, 960, { px: 24, color: C.dim, align: "right" }); }
};
S.ec05_jet = (t, d, p) => {
  const runs = [32, 35, 38, 42, 46], k = Math.min(runs.length - 1, Math.floor(prog(t, d * 0.06, d * 0.86) * runs.length)), pj = runs[k];
  const w = 1100, P = ec05_proj(110, 165, w); ec05_base(P, w); ec05_layer(P, "index_jet" + pj, "index", 1); ec05_lines(P, w); ec05_front(P, 0.8);
  ctx.globalAlpha = 0.85; line([[P.X(-124), P.Y(pj)], [P.X(-66), P.Y(pj)]], "#70529f", 5, [14, 10]); text("jet stream at " + pj + "°N", P.X(-123), P.Y(pj) - 14, { px: 26, weight: 900, color: "#70529f" }); ctx.globalAlpha = 1;
  ec05_peak(P, "jet_" + pj, "peak " + EP.data.runs["jet_" + pj].peak_lat.toFixed(1) + "°N");
  text(p.head || "same model, the jet stream moved north step by step (as it does into summer) · each map scaled to its own maximum", 110, 140, { px: 28, color: C.dim });
  const sx = 1270; text("Move the jet north,", sx, 300, { px: 40, weight: 900 }); text("the overlap follows.", sx, 350, { px: 40, weight: 900, color: C.ember });
  runs.forEach((r, i) => { const on = i === k; text(`jet ${r}°N  →  peak ${EP.data.runs["jet_" + r].peak_lat.toFixed(1)}°N`, sx, 450 + i * 54, { px: 30, weight: on ? 900 : 400, mono: true, color: on ? C.ink : C.faint }); });
};
S.ec05_four = (t, d, p) => {
  const tiles = p.tiles, w = 700, gapx = 860, gapy = 455, syy = (w / 60) * 1.17, th = 30 * syy;   // tiles show 22N-52N
  tiles.forEach(([lay, title, sub, extra, col], i) => { const a = fadeIn(t, d * (0.04 + i * 0.12), 0.6); ctx.globalAlpha = a;
    const x0 = 160 + (i % 2) * gapx, y0 = 130 + Math.floor(i / 2) * gapy, P = ec05_proj(x0, y0 + 40 - 4 * syy, w);
    ctx.save(); ctx.beginPath(); ctx.rect(x0, y0 + 40, w, th); ctx.clip();
    ec05_base(P, w); ec05_layer(P, lay, col || "index", a); ec05_lines(P, w); ec05_front(P, 0.6 * a);
    if (p.peaks && p.peaks[i]) { const q = p.peaks[i], x = P.X(q.lon), y = P.Y(q.lat); ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(x, y, 11, 0, 7); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(x - 18, y); ctx.lineTo(x + 18, y); ctx.moveTo(x, y - 18); ctx.lineTo(x, y + 18); ctx.stroke(); }
    if (extra === "wall") line([[P.X(-100), P.Y(31)], [P.X(-82), P.Y(31)]], C.ink, 8);
    if (extra === "nogulf") { ctx.fillStyle = "rgba(246,241,230,0.92)"; ctx.fillRect(P.X(-98), P.Y(31), P.X(-80.5) - P.X(-98), P.Y(18) - P.Y(31)); }
    ctx.restore(); rect(x0, y0 + 40, w, th, null, 4, C.faint, 2); text(title, x0, y0 + 26, { px: 30, weight: 900 }); text(sub, x0 + w, y0 + 26, { px: 26, weight: 700, color: C.ember, align: "right" }); ctx.globalAlpha = 1; });
  if (p.foot) { ctx.globalAlpha = fadeIn(t, d * 0.7, 0.5); text(p.foot, 1700, 112, { px: 24, color: C.dim, align: "right" }); ctx.globalAlpha = 1; }
};
