"""Renders assets/apple-touch-icon.png and assets/og.png from assets/favicon.svg (needs playwright + chrome)."""
import os, base64
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
svg = open(f"{R}/assets/favicon.svg", encoding="utf-8").read()
icons = "".join(f'<img src="data:image/png;base64,{base64.b64encode(open(f"{R}/assets/icons/{k}.png","rb").read()).decode()}">'
                for k in ("altin-vakit", "acik-kasa", "block-miner", "cozoku") if os.path.exists(f"{R}/assets/icons/{k}.png"))
og = f"""<body style="margin:0;width:1200px;height:630px;background:radial-gradient(700px 500px at 85% 10%,#1c1f29,transparent),#08090c;
font-family:Inter,sans-serif;color:#f3f4f7;position:relative;overflow:hidden">
<div style="position:absolute;left:80px;top:72px;display:flex;align-items:center;gap:18px;font:800 44px Inter;letter-spacing:-1.5px">
<div style="width:72px">{svg}</div>Zaferix</div>
<div style="position:absolute;left:80px;top:220px;font:800 84px/1 Inter;letter-spacing:-3.5px">Oyunlar ve uygulamalar.<br><span style="color:#8d95a8">Özenle tasarlandı.</span></div>
<div style="position:absolute;left:80px;bottom:72px;display:flex;gap:18px">{icons}</div>
<style>img{{width:84px;height:84px;border-radius:20px}}</style></body>"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 1200, "height": 630}); pg.set_content(og); pg.screenshot(path=f"{R}/assets/og.png")
    pg = b.new_page(viewport={"width": 180, "height": 180})
    touch = svg
    pg.set_content(f'<body style="margin:0;background:#0b0c10"><div style="width:180px;height:180px">{touch}</div></body>')
    pg.screenshot(path=f"{R}/assets/apple-touch-icon.png"); b.close()
print("ok")
