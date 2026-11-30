"""Draw the ec03 thumbnail (1280x720) with the channel engine's palette: python ec03/thumbnail.py"""
import base64, pathlib, sys
sys.path.insert(0, "youtube/pipeline")
from playwright.sync_api import sync_playwright
import render
ep = pathlib.Path(__file__).resolve().parent
JS = r"""() => {
  const c = document.createElement('canvas'); c.width = 1280; c.height = 720; const x = c.getContext('2d');
  x.fillStyle = C.bg; x.fillRect(0, 0, 1280, 720);
  // the simulated stones to scale: 5 mm embryo and the 124 mm stone, plus a baseball outline for comparison (1 mm = 3.2 px)
  const sc = 3.2, cy = 470;
  const ball = (cx, mm, fill, dash) => { x.beginPath(); x.arc(cx, cy - mm * sc / 2, mm * sc / 2, 0, 7); x.fillStyle = fill; x.fill(); x.lineWidth = 6; x.strokeStyle = C.deep; x.setLineDash(dash || []); x.stroke(); x.setLineDash([]); };
  ball(1010, 124, '#e3eef2'); ball(700, 70, 'rgba(0,0,0,0)', [14, 10]); ball(560, 5, '#e3eef2');
  x.fillStyle = C.rock; x.fillRect(80, cy + 4, 1140, 8);
  x.fillStyle = C.ink; x.font = '900 34px Lato'; x.textAlign = 'center'; x.fillText('5 mm', 560, cy + 60); x.fillText('baseball', 700, cy + 60); x.fillText('124 mm', 1010, cy + 60);
  x.textAlign = 'left'; x.fillStyle = C.ink; x.font = '900 104px Lato'; x.fillText('BIGGER THAN', 60, 140); x.fillStyle = C.ember; x.fillText('A BASEBALL', 60, 250);
  x.fillStyle = C.sea; x.font = '900 44px Lato'; x.fillText('one hailstone, 47 minutes', 64, 320);
  return c.toDataURL('image/png').split(',')[1]; }"""
with sync_playwright() as pw:
    b, p = render.open_page(pw, render.write_page(ep))
    out = ep / "publish" / "thumbnail.png"; out.write_bytes(base64.b64decode(p.evaluate(JS))); b.close()
print("wrote", out)
