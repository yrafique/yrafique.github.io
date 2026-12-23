"""Repaints the name block in the middle of og.png. The app screens on either side are never touched.
Run: python3 docs/assets/build_og.py   (needs Pillow and Playwright; macOS for the system font)"""
import io, pathlib
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).parent; OG = HERE.parent.parent / 'og.png'
NAME, LINE = 'MoneyFlows', 'See where money moved today'
BOX = (330, 240, 870, 390)   # everything that is redrawn
old = Image.open(OG).convert('RGB'); assert old.size == (1200, 630)

# the backdrop: a blurred green ellipse fitted to the artwork, then corrected per column so its top and bottom edges match exactly
glow = Image.new('RGB', old.size, (5, 5, 5)); ImageDraw.Draw(glow).ellipse((384, 63, 816, 567), fill=(16, 52, 34))
bg = glow.filter(ImageFilter.GaussianBlur(126)); X0, Y0, X1, Y1 = BOX
for x in range(X0, X1):
    top, bot = ([o - m for o, m in zip(old.getpixel((x, y)), bg.getpixel((x, y)))] for y in (Y0, Y1 - 1))
    for y in range(Y0, Y1):
        k = (y - Y0) / (Y1 - 1 - Y0)
        bg.putpixel((x, y), tuple(round(m + a + (b - a) * k) for m, a, b in zip(bg.getpixel((x, y)), top, bot)))
edge = max(abs(a - b) for x in (X0, X0 + 20, X1 - 20, X1 - 1) for y in range(Y0, Y1) for a, b in zip(old.getpixel((x, y)), bg.getpixel((x, y))))
assert edge <= 1, f'backdrop does not match: {edge}'

html = f'''<body style="margin:0;height:630px;display:flex;align-items:center;justify-content:center;gap:24px;font-family:system-ui">
<div style="width:100px;height:100px;border-radius:22.4px;overflow:hidden">{(HERE / 'icon.svg').read_text().replace('<svg ', '<svg width="100" height="100" ').replace('rx="7"', '')}</div>
<div><div style="font:700 44px/1.1 system-ui;letter-spacing:-.4px;color:#F7F5EE">{NAME}</div><div style="font:500 21px/1.2 system-ui;color:#39A36B;margin-top:7px">{LINE}</div></div>'''
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport=dict(width=1200, height=630), device_scale_factor=4)
    g.set_content(html); block = Image.open(io.BytesIO(g.screenshot(omit_background=True))).resize((1200, 630), Image.LANCZOS); b.close()
l, t, r, bt = block.getbbox(); assert l > BOX[0] and r < BOX[2] and t > BOX[1] and bt < BOX[3], block.getbbox()
new = old.copy(); new.paste(bg.crop(BOX), BOX[:2]); new.paste(block, (0, 0), block)
x0, y0, x1, y1 = ImageChops.difference(old, new).getbbox() or BOX
assert x0 >= BOX[0] and y0 >= BOX[1] and x1 <= BOX[2] and y1 <= BOX[3]
new.save(OG, optimize=True); print('changed only', (x0, y0, x1, y1), 'backdrop error', edge, OG.stat().st_size, 'bytes')
