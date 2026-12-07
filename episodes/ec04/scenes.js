/* ec04 scenes: every kind of storm from one parcel model. Loaded after earth/engine/engine.js. */
const EC4_COL = [C.leaf, C.sea, C.sun, C.ember];
/* temperature against height: the environment (ink) and the rising parcel (colour); positive buoyancy shaded */
S.ec04_sounding = (t, d, p) => {
  const c = p.cap !== undefined ? EP.data.capcases[p.cap] : EP.data.cases[p.k], top = p.entrain ? c.top_e : c.top_u, P = (p.entrain ? c.prof_e : c.prof_u).filter((q) => q[0] <= (top || 0) + 250), x0 = 300, y0 = 180, w = 1000, h = 780, zmax = 16000, Tmin = -70, Tmax = 40;
  const X = (T) => x0 + ((T - Tmin) / (Tmax - Tmin)) * w, Y = (z) => y0 + h - (z / zmax) * h;
  text(p.head || ("temperature against height · " + c.name + " · ground " + c.T0 + " °C, dewpoint " + c.Td0 + " °C" + (p.entrain ? " · rising air mixes 10% per km" : "")), x0 - 100, 150, { px: 28, color: C.dim });
  rect(x0, y0, w, h, "#fbf8f1", 6, C.faint, 2);
  for (let z = 0; z <= zmax; z += 2000) { ctx.fillStyle = C.grid; ctx.fillRect(x0, Y(z), w, 2); text(z / 1000 + " km", x0 - 14, Y(z) + 8, { px: 22, color: C.dim, align: "right" }); }
  for (let T = -60; T <= 40; T += 20) text(T + " °C", X(T), y0 + h + 36, { px: 22, color: C.dim, align: "center" });
  const n = Math.max(2, Math.floor(P.length * ease(prog(t, d * 0.05, d * 0.75)))), col = EC4_COL[p.k];
  for (let i = 1; i < n; i++) { const a = P[i - 1], b = P[i]; if (b[2] > b[1] && a[2] > a[1]) {
      ctx.fillStyle = "rgba(217,85,44,0.22)"; ctx.beginPath(); ctx.moveTo(X(a[1]), Y(a[0])); ctx.lineTo(X(a[2]), Y(a[0])); ctx.lineTo(X(b[2]), Y(b[0])); ctx.lineTo(X(b[1]), Y(b[0])); ctx.closePath(); ctx.fill(); } }
  const Pe = (p.entrain ? c.prof_e : c.prof_u); line(Pe.map((q) => [X(q[1]), Y(q[0])]), C.ink, 4);
  ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, w, h); ctx.clip(); line(P.slice(0, n).map((q) => [X(q[2]), Y(q[0])]), col, 6); ctx.restore();
  if (n >= P.length && top) { line([[x0, Y(top)], [x0 + w, Y(top)]], col, 2, [4, 6]); text("cloud top " + (top / 1000).toFixed(1) + " km", x0 + 12, Y(top) - 10, { px: 22, color: col, weight: 700 }); }
  const q = P[n - 1]; ctx.fillStyle = col; ctx.beginPath(); ctx.arc(X(q[2]), Y(q[0]), 12, 0, 7); ctx.fill();
  if (c.base) { line([[x0, Y(c.base)], [x0 + w, Y(c.base)]], C.sea, 2, [10, 8]); text("cloud base " + (c.base / 1000).toFixed(1) + " km", x0 + w - 12, Y(c.base) - 10, { px: 22, color: C.sea, align: "right", weight: 700 }); }
  const lx = x0 + w + 50; text("air around it", lx, 330, { px: 30, weight: 900 }); ctx.fillStyle = C.ink; ctx.fillRect(lx - 40, 320, 28, 5);
  text("rising air", lx, 380, { px: 30, weight: 900, color: col }); ctx.fillStyle = col; ctx.fillRect(lx - 40, 370, 28, 6);
  text("warmer than around it:", lx, 440, { px: 26, color: C.ember }); text("it keeps rising", lx, 474, { px: 26, color: C.ember });
  rect(lx - 10, 540, 360, 120, C.ink, 8);
  text("height " + (Math.min(q[0], top || q[0]) / 1000).toFixed(1) + " km", lx + 10, 590, { px: 30, weight: 900, color: "#fbf8f1", mono: true });
  text("speed " + q[3].toFixed(0) + " m/s", lx + 10, 636, { px: 30, weight: 900, color: "#fbf8f1", mono: true });
};
/* the four clouds side by side, base and top from the model, each tilted by its own wind shear */
S.ec04_clouds = (t, d, p) => {
  const K = p.ks || [0, 1, 2, 3], x0 = 160, y0 = 190, h = 700, zmax = 16000, Y = (z) => y0 + h - (z / zmax) * h, slot = (W - 320) / K.length, kmpx = 14;
  text(p.head || "cloud base to cloud top, from the model (rising air mixes 10% per km) · drift sideways from the wind at each height", x0, 150, { px: 28, color: C.dim });
  ctx.fillStyle = C.rock; ctx.fillRect(x0, Y(0), W - 320, 8);
  for (let z = 0; z <= zmax; z += 4000) text(z / 1000 + " km", x0 - 14, Y(z) + 8, { px: 22, color: C.dim, align: "right" });
  K.forEach((k, j) => { const c = EP.data.cases[k], a = fadeIn(t, d * (0.05 + j * 0.12), 0.6); ctx.globalAlpha = a;
    const cx = x0 + slot * j + slot * 0.32, top = p.undil ? c.top_u : c.top_e, path = c.tilt_path.filter((q) => q[1] <= top);
    const grow = ease(prog(t, d * (0.05 + j * 0.12), d * (0.45 + j * 0.12))), ztop = c.base + (top - c.base) * grow;
    ctx.fillStyle = "#9db4c4"; ctx.strokeStyle = C.dim; ctx.lineWidth = 2;
    path.filter((q) => q[1] <= ztop).forEach((q, i) => { const r = 28 + Math.min(70, (q[1] - c.base) / 160); ctx.beginPath(); ctx.arc(cx + (q[0] / 1000) * kmpx, Y(q[1]), r, 0, 7); ctx.fill(); });
    if (top > 9000 && grow > 0.97) { const tx = path.length ? path[path.length - 1][0] / 1000 * kmpx : 0; ctx.beginPath(); ctx.ellipse(cx + tx + 40, Y(top) + 10, 150, 26, 0, 0, 7); ctx.fill(); }
    text(c.name, cx + 30, Y(0) + 46, { px: 30, weight: 900, align: "center", color: EC4_COL[k] });
    text("top " + (top / 1000).toFixed(1) + " km", cx + 30, Y(0) + 82, { px: 24, align: "center", mono: true, color: C.dim });
    if (p.tilt) text("drift " + (c.tilt / 1000).toFixed(1) + " km", cx + 30, Y(0) + 114, { px: 24, align: "center", mono: true, color: C.ember }); });
  ctx.globalAlpha = 1;
};
/* CAPE against 0-6 km wind change, with the bulk Richardson number lines from the literature and the four cases */
S.ec04_regime = (t, d, p) => {
  const D = EP.data, x0 = 300, y0 = 190, w = 1150, h = 700, Umax = 35, Cmax = 3500, X = (u) => x0 + (u / Umax) * w, Y = (c) => y0 + h - (c / Cmax) * h;
  text("fuel (CAPE) against wind change from the ground to 6 km · lines: bulk Richardson number 15 and 45", x0 - 100, 150, { px: 28, color: C.dim });
  rect(x0, y0, w, h, "#fbf8f1", 6, C.faint, 2);
  for (let u = 0; u <= Umax; u += 5) text(u + " m/s", X(u), y0 + h + 36, { px: 22, color: C.dim, align: "center" });
  for (let c = 0; c <= Cmax; c += 500) text(String(c), x0 - 14, Y(c) + 8, { px: 22, color: C.dim, align: "right" });
  text("J/kg", x0 - 60, y0 + 40, { px: 22, color: C.dim, align: "right" });
  const brnLine = (B) => { const pts = []; for (let u = 1; u <= Umax; u += 0.25) { const dv = u * D.dv_ratio, c = B * 0.5 * dv * dv; if (c <= Cmax) pts.push([X(u), Y(c)]); } return pts; };
  ctx.globalAlpha = fadeIn(t, d * 0.08, 0.6);
  ctx.save(); ctx.beginPath(); ctx.rect(x0, y0, w, h); ctx.clip();
  const l15 = brnLine(15), l45 = brnLine(45);
  ctx.fillStyle = "rgba(217,85,44,0.13)"; ctx.beginPath(); l45.forEach(([a, b], i) => i ? ctx.lineTo(a, b) : ctx.moveTo(a, b)); for (let i = l15.length - 1; i >= 0; i--) ctx.lineTo(l15[i][0], l15[i][1]); ctx.closePath(); ctx.fill();
  line(l15, C.ember, 3, [10, 8]); line(l45, C.ember, 3);
  ctx.restore();
  text("multicells: BRN above 45", X(4), Y(3100), { px: 28, weight: 900, color: C.sun });
  text("supercells: BRN 15 to 45", X(17.5), Y(880), { px: 28, weight: 900, color: C.ember });
  ctx.globalAlpha = fadeIn(t, d * 0.3, 0.6); line([[X(D.kt40_ms), y0], [X(D.kt40_ms), y0 + h]], C.deep, 3, [4, 8]);
  text("40 knots: NWS supercell guide", X(D.kt40_ms) + 10, y0 + h - 20, { px: 22, color: C.deep, weight: 700 });
  D.cases.slice(1).forEach((c, j) => { ctx.globalAlpha = fadeIn(t, d * (0.45 + j * 0.1), 0.5); ctx.fillStyle = EC4_COL[j + 1];
    ctx.beginPath(); ctx.arc(X(c.U6), Y(c.cape), 16, 0, 7); ctx.fill();
    const below = j === 1, lab = c.name + " · BRN " + Math.round(c.brn);
    text(lab, X(c.U6) + (j === 0 ? 90 : 24), Y(c.cape) + (j === 0 ? -30 : below ? 46 : 9), { px: 26, weight: 900, align: j === 0 ? "center" : "left" }); });
  ctx.globalAlpha = 1;
};
