"""공유 미리보기 그림(assets/img/og.png, 1200x630) 만들기 — 카톡·문자에 링크를 붙였을 때 나오는 그림."""
import os, base64
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
logo = base64.b64encode(open(os.path.join(ROOT, 'assets/img/logo-v.png'), 'rb').read()).decode()
bg = base64.b64encode(open(os.path.join(ROOT, 'assets/video/hero.jpg'), 'rb').read()).decode()

HTML = f'''<html><head>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.min.css">
<link href="https://fonts.googleapis.com/css2?family=Marcellus&display=swap" rel="stylesheet">
<style>
body{{margin:0;width:1200px;height:630px;overflow:hidden;background:#0B0535;font-family:Pretendard,sans-serif;color:#fff;word-break:keep-all}}
.bg{{position:absolute;inset:0;background:url(data:image/jpeg;base64,{bg}) center/cover;opacity:.28;filter:saturate(1.2)}}
.sh{{position:absolute;inset:0;background:linear-gradient(90deg,#0B0535 38%,rgba(11,5,53,.55))}}
.glow{{position:absolute;left:-120px;bottom:-200px;width:620px;height:620px;border-radius:50%;background:radial-gradient(#F0782E66,transparent 65%)}}
.logo{{position:absolute;left:80px;top:150px;width:250px}}
.t{{position:absolute;left:400px;top:150px;right:70px}}
.en{{font-family:Marcellus,serif;font-size:30px;letter-spacing:.18em;color:#F5C431}}
h1{{margin:14px 0 0;font-size:66px;line-height:1.15;font-weight:900;letter-spacing:-.02em}}
h1 em{{font-style:normal;background:linear-gradient(90deg,#FFE28A,#F5C431,#F0782E);-webkit-background-clip:text;color:transparent}}
p{{margin:22px 0 0;font-size:27px;color:#d8d4ee}}
.tel{{margin-top:30px;font-family:Marcellus,serif;font-size:40px;color:#FFE28A}}
</style></head><body>
<div class="bg"></div><div class="sh"></div><div class="glow"></div>
<img class="logo" src="data:image/png;base64,{logo}">
<div class="t"><div class="en">PHOENIX INTERACTIVE</div>
<h1>작은 소리를<br><em>큰 울림</em>으로</h1>
<p>음향 장비 · 조명 · 영상 · 무대 · 가수 사회자 섭외</p>
<div class="tel">02-555-1560</div></div>
</body></html>'''

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1200, 'height': 630})
    pg.set_content(HTML, wait_until='networkidle')
    pg.wait_for_timeout(800)
    pg.screenshot(path=os.path.join(ROOT, 'assets/img/og.png'))
    b.close()
print('og.png 만듦')
