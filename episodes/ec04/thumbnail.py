"""Draw the ec04 thumbnail (1280x720) with the channel engine's palette: python ec04/thumbnail.py"""
import base64, pathlib, sys
sys.path.insert(0, "youtube/pipeline")
from playwright.sync_api import sync_playwright
import render
ep = pathlib.Path(__file__).resolve().parent
JS = r"""() => {
  const c = document.createElement('canvas'); c.width = 1280; c.height = 720; const x = c.getContext('2d');
  x.fillStyle = C.bg; x.fillRect(0, 0, 1280, 720);
  const D = EP.data.cases, ground = 660, sc = 560 / 16000;      // heights to scale: 16 km = 560 px
  x.fillStyle = C.rock; x.fillRect(0, ground, 1280, 14);
  const cloud = (cx, k, kmpx, fill) => { const cs = D[k], pts = cs.tilt_path.filter((q) => q[1] <= cs.top_e), R = (q) => 16 + Math.min(44, (q[1] - cs.base) / 220);
    const tx = pts.length ? pts[pts.length - 1][0] / 1000 * kmpx : 0, anvil = cs.top_e > 9000;
    for (const pass of [0, 1]) { x.fillStyle = pass ? fill : C.ink; const g = pass ? 0 : 4;
      pts.forEach((q) => { x.beginPath(); x.arc(cx + q[0] / 1000 * kmpx, ground - q[1] * sc, R(q) + g, 0, 7); x.fill(); });
      if (anvil) { x.beginPath(); x.ellipse(cx + tx + 30, ground - cs.top_e * sc + 8, 120 + g, 20 + g, 0, 0, 7); x.fill(); } } };
  cloud(860, 3, 22, '#7d929c'); cloud(250, 0, 22, '#ffffff');
  x.fillStyle = C.ink; x.font = '900 34px Lato'; x.textAlign = 'center'; x.fillText('cumulus', 260, ground - 160); x.fillText('supercell', 1110, ground - 40);
  x.textAlign = 'left'; x.fillStyle = C.ink; x.font = '900 96px Lato'; x.fillText('SAME AIR.', 60, 130); x.fillStyle = C.ember; x.fillText('SUPERCELL?', 60, 230);
  x.fillStyle = C.sea; x.font = '900 40px Lato'; x.fillText('every storm, from one model', 64, 296);
  return c.toDataURL('image/png').split(',')[1]; }"""
with sync_playwright() as pw:
    b, p = render.open_page(pw, render.write_page(ep))
    out = ep / "publish" / "thumbnail.png"; out.write_bytes(base64.b64decode(p.evaluate(JS))); b.close()
print("wrote", out)
