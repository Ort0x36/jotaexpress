"""Gera ../og-image.jpg (1200x630). Uso: python3 assets-src/make_og.py"""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@500;700&family=DM+Sans:wght@700&family=Playfair+Display:ital,wght@1,600&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#E66A12;color:#fff;font-family:"DM Sans";position:relative}}
.l{{position:absolute;left:70px;top:60px;bottom:60px;width:640px;display:flex;flex-direction:column}}
.logo{{font:500 76px/1 Comfortaa;display:flex;align-items:center}}
.logo svg{{width:60px;height:60px;margin:0 4px}}
.logo i{{font:600 italic 30px "Playfair Display";color:#5A2307;letter-spacing:.06em;margin:22px 0 0 12px;text-transform:uppercase}}
h1{{margin-top:auto;font:700 60px/1.05 Comfortaa;letter-spacing:-.02em}}
h1 em{{display:block;font:600 italic 58px/1.1 "Playfair Display";color:#5A2307}}
.chips{{display:flex;gap:12px;margin-top:28px}}
.c{{height:54px;padding:0 24px;border-radius:99px;display:inline-flex;align-items:center;font:700 21px "DM Sans"}}
.c1{{background:#17181A}}.c2{{border:2.5px solid #fff}}
.ph{{position:absolute;border:8px solid #fff;border-radius:22px;overflow:hidden;background:#fff}}
.ph img{{width:100%;height:100%;object-fit:cover}}
.a{{width:250px;height:444px;right:250px;top:110px;transform:rotate(-6deg)}}
.b{{width:250px;height:444px;right:40px;top:60px;transform:rotate(5deg)}}
.st{{position:absolute;right:400px;top:40px;width:150px;height:150px;border-radius:50%;background:#17181A;display:grid;place-items:center;text-align:center;font:700 18px/1.2 Comfortaa;transform:rotate(-8deg);z-index:3}}
.st b{{display:block;font-size:38px;color:#FFB070}}
</style></head><body>
<div class="l"><div class="logo">J<svg viewBox="0 0 40 40"><circle cx="20" cy="21" r="16" fill="none" stroke="#fff" stroke-width="3.6"/><path d="M26 9c3-5 8-6 11-5-1 4-5 7-11 5z" fill="#3FA535"/><path d="M25 10c-1-4 1-8 4-9 1 4-1 7-4 9z" fill="#57C24B"/></svg>TA<i>Express</i></div>
<h1>Café, salgado e mercearia<em>no Jardim Guapituba.</em></h1>
<div class="chips"><span class="c c1">Peça pelo WhatsApp</span><span class="c c2">Mauá/SP</span></div></div>
<div class="ph a"><img src="{IMG}/loja-mesas.jpg"></div><div class="ph b"><img src="{IMG}/balcao.jpg"></div>
<div class="st"><span><b>6h45</b>aberto<br>cedinho</span></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
print("og-image.jpg", (HERE.parent / "og-image.jpg").stat().st_size // 1024, "KB")
