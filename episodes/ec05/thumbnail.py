"""Draw the ec05 thumbnail (1280x720) with the channel engine's palette: python ec05/thumbnail.py"""
import base64, pathlib, sys
sys.path.insert(0, "youtube/pipeline")
from playwright.sync_api import sync_playwright
import render
ep = pathlib.Path(__file__).resolve().parent
JS = r"""() => {
  const c = document.createElement('canvas'); c.width = 1920; c.height = 1080; ctx = c.getContext('2d');
  ctx.fillStyle = C.bg; ctx.fillRect(0, 0, 1920, 1080);
  const w = 1500, P = ec05_proj(-200, 40, w); ec05_base(P, w); ec05_layer(P, "index", "index", 1.2); ec05_lines(P, w); ec05_front(P, 0.8);
  ec05_peak(P, "base_may", "");
  ctx.fillStyle = "rgba(243,237,226,0.88)"; ctx.fillRect(1180, 0, 740, 1080);
  text("WHY", 1240, 330, { px: 150, weight: 900 }); text("HERE?", 1240, 480, { px: 150, weight: 900, color: C.ember });
  text("Tornado Alley,", 1246, 590, { px: 64, weight: 900, color: C.sea }); text("worked out", 1246, 670, { px: 64, weight: 900, color: C.sea });
  const o = document.createElement('canvas'); o.width = 1280; o.height = 720; o.getContext('2d').drawImage(c, 0, 0, 1280, 720);
  return o.toDataURL('image/png').split(',')[1]; }"""
with sync_playwright() as pw:
    b, p = render.open_page(pw, render.write_page(ep))
    out = ep / "publish" / "thumbnail.png"; out.write_bytes(base64.b64decode(p.evaluate(JS))); b.close()
print("wrote", out)
