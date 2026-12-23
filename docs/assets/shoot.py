"""Photographs this site and composes the pictures in the README.
Run from anywhere: python docs/assets/shoot.py (needs Playwright and Pillow). It serves the repository on a free local port."""
import base64, functools, http.server, io, json, threading
from PIL import Image
from playwright.sync_api import sync_playwright
from kit import *
ROOT = OUT.parent.parent
RED = {'light': '#D30036', 'dark': '#FF6482'}
FIELD = {'light': '#F2F4F6', 'dark': '#050505'}
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start()
U = f'http://127.0.0.1:{srv.server_address[1]}/'
uri = lambda b, t='webp': f'data:image/{t};base64,' + base64.b64encode(b).decode()
def pack(png, name=None, w=None, q=88):
    i = Image.open(io.BytesIO(png)); i = i.resize((w, round(i.height * w / i.width)), Image.LANCZOS) if w else i; o = io.BytesIO(); i.save(o, 'WEBP', quality=q, method=6)
    if name: (OUT / name).write_bytes(o.getvalue())
    return o.getvalue()

def css(m, c): return f'''<style>*{{margin:0;box-sizing:border-box}}body{{font-family:{FONT};color:{c["ink"]}}}
.card{{position:relative;overflow:hidden;background:{c["card"]};border-radius:28px}}.card.ph{{border-radius:22px}}
.win{{position:absolute;border-radius:14px;overflow:hidden;background:{FIELD[m]};box-shadow:0 0 0 1px {c["line"]},0 28px 70px rgba(0,0,0,{.22 if m == "light" else .7}),0 6px 16px rgba(0,0,0,{.08 if m == "light" else .4})}}
.bar{{height:34px;background:{c["panel"]};border-bottom:1px solid {c["line"]};display:flex;align-items:center;gap:7px;padding:0 14px;font-size:13px;color:{c["sub"]}}}.bar i{{width:10px;height:10px;border-radius:9px;background:{c["line"]}}}.bar span{{margin:auto;transform:translateX(-20px)}}
.win img{{display:block;width:100%}}
.phone{{position:absolute;background:linear-gradient(145deg,#2c2c2c,#0b0b0b 40%,#1b1b1b);box-shadow:inset 0 0 0 1px rgba(255,255,255,.14),0 24px 50px rgba(0,0,0,{.24 if m == "light" else .7})}}.phone img{{display:block;width:100%;height:100%;object-fit:cover;object-position:top}}
h1{{letter-spacing:-.025em;line-height:1.08}}p{{color:{c["sub"]};line-height:1.45}}b{{font-weight:600}}</style>'''
def window(x, y, w, h, img, addr=''): return f'<div class="win" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><div class="bar"><i></i><i></i><i></i><span>{addr}</span></div><img src="{img}"></div>'
def phone(x, y, w, img): return f'<div class="phone" style="left:{x}px;top:{y}px;width:{w}px;height:{w * 19.5 / 9:.0f}px;padding:{w * .031:.1f}px;border-radius:{w * .15:.1f}px"><img src="{img}" style="border-radius:{w * .12:.1f}px"></div>'

GEOM = '''()=>{const R=e=>{const b=(typeof e=='string'?document.querySelector(e):e).getBoundingClientRect();return{x:b.x,y:b.y,w:b.width,h:b.height}};const s=getComputedStyle(document.querySelector('h1'));const r=document.createRange();r.selectNodeContents(document.querySelector('h1'));
return{h1:R('h1'),line:[...r.getClientRects()].map(b=>b.width),lede:R('.lede'),btn:R('.cta-row .btn-primary'),phone:R('.hero-shot .phone'),fs:parseFloat(s.fontSize),lh:parseFloat(s.lineHeight),ls:parseFloat(s.letterSpacing),ink2:getComputedStyle(document.querySelector('.lede')).color,bg:getComputedStyle(document.body).backgroundColor}}'''
hexa = lambda s: '#' + ''.join(f'{int(v):02X}' for v in s[4:-1].split(','))

def redlines(g, k, red, m, small=False):
    """Dimension lines over the page. Every figure is read from the page itself."""
    s = ''; n = 0
    def dim(x0, y0, x1, y1):
        nonlocal s, n; t = 5; v = x0 == x1
        ends = f'M{x0 - t * v} {y0 - t * (not v)}L{x0 + t * v} {y0 + t * (not v)}M{x1 - t * v} {y1 - t * (not v)}L{x1 + t * v} {y1 + t * (not v)}'
        s += f'<path class="d" style="animation-delay:{.3 + n * .3:.2f}s" pathLength="1" d="M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}" stroke="{red}" stroke-width="2"/><path class="t" style="animation-delay:{.3 + n * .3:.2f}s" d="{ends}" stroke="{red}" stroke-width="2"/>'
    def lab(x, y, t, a='start'):
        nonlocal s, n
        for i, r in enumerate(t): s += f'<text class="t" style="animation-delay:{.55 + n * .3:.2f}s" x="{x:.1f}" y="{y + i * 20:.1f}" text-anchor="{a}" font-size="15" font-weight="600" fill="{red}">{esc(r)}</text>'
        n += 1
    cr = contrast(hexa(g['ink2']), hexa(g['bg'])); h, b, p, l = g['h1'], g['btn'], g['phone'], g['lede']
    if small:
        x = h['x'] + g['line'][0] + 14; dim(x * k, h['y'] * k, x * k, (h['y'] + g['lh']) * k); lab((x + 12) * k, (h['y'] + g['lh'] / 2) * k + 5, [f'{g["fs"]:.0f} px']) ; return s
    x = h['x'] + g['line'][0] + 26; dim(x * k, h['y'] * k, x * k, (h['y'] + g['lh']) * k); lab((x + 16) * k, (h['y'] + g['lh'] / 2) * k - 5, [f'{g["fs"]:.1f} px type, 0.98 leading', f'{g["ls"] / g["fs"]:.3f} em tracking'.replace('-', '−')])
    x = l['x'] + l['w'] + 6; dim(x * k, l['y'] * k, x * k, (l['y'] + l['h']) * k); lab((x + 16) * k, (l['y'] + l['h'] / 2) * k + 5, [f'{cr:.1f}:1 contrast'])
    x = b['x'] - 14; dim(x * k, b['y'] * k, x * k, (b['y'] + b['h']) * k); lab((x - 9) * k, (b['y'] + b['h'] / 2) * k + 5, [f'{b["h"]:.0f}'], 'end')
    y = p['y'] - 14; dim(p['x'] * k, y * k, (p['x'] + p['w']) * k, y * k); lab((p['x'] + p['w'] / 2) * k, y * k - 10, [f'{p["w"]:.0f} px'], 'middle')
    return s
ANIM = f'<style>.d{{stroke-dasharray:1;animation:d .8s {EASE} both}}.t{{animation:t .5s ease-out both}}@keyframes d{{from{{stroke-dashoffset:1}}}}@keyframes t{{from{{opacity:0}}}}</style>'

with sync_playwright() as p:
    b = p.chromium.launch()
    def shot(html, w, h, k=2):
        g = b.new_page(viewport=dict(width=w, height=h), device_scale_factor=k); g.set_content(html); g.wait_for_timeout(300); g.evaluate('document.getAnimations().forEach(a=>a.finish())'); r = g.screenshot(omit_background=True); g.close(); return r
    def app(n, w=400): return uri((ROOT / f'img/{n}-800.webp').read_bytes())
    measured = {}
    for m, c in T.items():
        red = RED[m]; pre = css(m, c)
        def grab(path, w, h, ph=False, to=None):
            x = b.new_context(viewport=dict(width=w, height=h), device_scale_factor=2, color_scheme=m, is_mobile=ph); g = x.new_page(); g.goto(U + path); g.wait_for_timeout(3400)
            if to: g.evaluate("e=>{document.documentElement.style.scrollBehavior='auto';document.querySelector(e).scrollIntoView({block:'center'})}", to); g.wait_for_timeout(1600)
            r = g.screenshot(), (g.evaluate(GEOM) if path == '' else None); x.close(); return r
        home, geo = grab('', 1280, 800); hp, gp = grab('', 390, 844, True); measured[m] = dict(desktop=geo, phone=gp)
        sup, _ = grab('support.html', 1280, 800); pri, _ = grab('privacy.html', 1280, 800); nf, _ = grab('404.html', 1280, 800)
        hon, _ = grab('', 1280, 800, to='#honest'); prv, _ = grab('', 1280, 800, to='#private')
        w1 = lambda x, w: uri(pack(x, w=w))
        # hero
        W, k = 840, 840 / 1280
        body = f'{pre}{ANIM}<div class="card" style="width:960px;height:700px"><h1 style="position:absolute;left:60px;top:42px;font-size:46px">The MoneyFlows website</h1><p style="position:absolute;left:62px;top:102px;font-size:20px">Plain HTML, one stylesheet, one script. Marked up with its own measurements.</p>{window(60, 156, W, 34 + 510, w1(home, 1680), "yrafique.github.io")}<svg style="position:absolute;left:60px;top:190px;overflow:hidden" width="{W}" height="510" fill="none">{redlines(geo, k, red, m)}</svg></div>'
        png = shot(body, 960, 700); pack(png, f'hero-{m}.webp', q=90)
        g = b.new_page(viewport=dict(width=960, height=700), device_scale_factor=2); g.set_content(body); g.wait_for_timeout(300); fr = []
        for i in range(28):
            g.evaluate('t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t})', i * 1000 / 12); fr.append(Image.open(io.BytesIO(g.screenshot(omit_background=True))))
        fr[0].save(OUT / f'hero-motion-{m}.webp', save_all=True, append_images=fr[1:], duration=83, loop=1, quality=82, method=6, minimize_size=True); g.close()
        if m == 'light': (OUT / 'social-preview.png').write_bytes(shot(body.replace('class="card" style="', f'class="card" style="border-radius:0;transform:scale(1.3333);transform-origin:0 0;'), 1280, 640, 1))
        k = 300 / 390
        pack(shot(f'{pre}<div class="card ph" style="width:390px;height:600px"><h1 style="position:absolute;left:24px;top:28px;font-size:34px">The MoneyFlows website</h1><p style="position:absolute;left:24px;top:112px;width:320px;font-size:17px">Plain HTML, one stylesheet, one script. Marked up with its own measurements.</p>{window(45, 204, 300, 34 + 500, w1(hp, 900), "yrafique.github.io")}<svg style="position:absolute;left:45px;top:238px" width="300" height="362" fill="none">{redlines(gp, k, red, m, True)}</svg></div>', 390, 600), f'hero-phone-{m}.webp')
        # the app screens the site publishes
        A = ('home-light' if m == 'light' else 'home', 'flows', 'sectors', 'stock', 'research')
        N = ('Today', 'Flows', 'Sectors', 'Stocks', 'Research desk')
        cap = lambda x, y, w, t, f: f'<b style="position:absolute;left:{x}px;top:{y}px;width:{w}px;text-align:center;font-size:{f}px">{t}</b>'
        pack(shot(pre + '<div class="card" style="width:960px;height:462px">' + ''.join(phone(40 + i * 180, 40, 160, app(a)) + cap(40 + i * 180, 404, 160, n, 16) for i, (a, n) in enumerate(zip(A, N))) + '</div>', 960, 462), f'screens-{m}.webp')
        pos = [(24, 24), (142, 24), (260, 24), (83, 306), (201, 306)]
        pack(shot(pre + '<div class="card ph" style="width:390px;height:588px">' + ''.join(phone(x, y, 106, app(a)) + cap(x - 6, y + 238, 118, n, 14) for (x, y), a, n in zip(pos, A, N)) + '</div>', 390, 588), f'screens-phone-{m}.webp')
        # page map
        line = lambda pts, col=None: arrow(pts, c, col or red, 2.5)
        t = lambda x, y, s, f=15, w=500, col=None: f'<text x="{x}" y="{y}" font-size="{f}" font-weight="{w}" fill="{col or c["ink"]}">{esc(s)}</text>'
        secs = [('#tour', 'Five app screens'), ('#honest', 'Where figures come from'), ('#private', 'What stays on the device'), ('#who', 'Who it is for'), ('#faq', 'Common questions'), ('#get', 'App Store link')]
        sv = ''.join(rect(40, 362 + i * 39, 430, 33, 10, c['panel'], c['line']) + f'<text x="54" y="{384 + i * 39}" font-size="15" font-family="{MONO}" fill="{red}">{a}</text>' + t(150, 384 + i * 39, d) for i, (a, d) in enumerate(secs))
        sv += line([(470, 150), (566, 150)]) + line([(470, 190), (520, 190), (520, 398), (566, 398)])
        sv += rect(40, 612, 430, 68, 16, c['panel'], c['line']) + t(60, 641, 'App Store listing', 17, 600) + t(60, 663, 'Its support and privacy links open here', 15, 400, c['sub'])
        sv += line([(470, 646), (546, 646), (546, 178), (566, 178)], c['arrow']) + line([(546, 600), (546, 426), (566, 426)], c['arrow'])
        sv += t(570, 296, 'support.html', 16, 600) + t(684, 296, 'help and contact', 15, 400, c['sub']) + t(570, 544, 'privacy.html', 16, 600) + t(680, 544, 'what the app keeps and sends', 15, 400, c['sub'])
        sv += t(40, 344, 'index.html', 16, 600) + t(134, 344, 'one page, six sections', 15, 400, c['sub']) + t(706, 618, '404.html', 16, 600) + t(706, 641, 'any other address', 15, 400, c['sub'])
        pack(shot(f'{pre}<div class="card" style="width:960px;height:716px">{window(40, 40, 430, 280, w1(home, 860))}{window(570, 40, 350, 230, w1(sup, 700))}{window(570, 312, 350, 206, w1(pri, 700))}{window(570, 584, 120, 96, w1(nf, 240)).replace("height:34px", "height:12px")}<svg style="position:absolute;inset:0;pointer-events:none" width="960" height="716">{sv}</svg></div>', 960, 716), f'map-{m}.webp')
        sv = t(24, 290, 'index.html', 16, 600) + t(116, 290, 'home', 15, 400, c['sub']) + ''.join(rect(24, 302 + i * 34, 342, 29, 10, c['panel'], c['line']) + f'<text x="36" y="{321 + i * 34}" font-size="14" font-family="{MONO}" fill="{red}">{a}</text>' + t(128, 321 + i * 34, d, 14) for i, (a, d) in enumerate(secs))
        sv += line([(105, 506), (105, 537)]) + line([(285, 506), (285, 537)]) + t(24, 668, 'support.html', 15, 600) + t(204, 668, 'privacy.html', 15, 600)
        sv += line([(105, 716), (105, 682)], c['arrow']) + line([(285, 716), (285, 682)], c['arrow']) + rect(24, 718, 342, 70, 14, c['panel'], c['line']) + t(40, 746, 'App Store listing', 16, 600) + t(40, 769, 'Its support and privacy links open here', 14, 400, c['sub'])
        pack(shot(f'{pre}<div class="card ph" style="width:390px;height:812px">{window(24, 24, 342, 240, w1(home, 700))}{window(24, 540, 162, 110, w1(sup, 340))}{window(204, 540, 162, 110, w1(pri, 340))}<svg style="position:absolute;inset:0" width="390" height="812">{sv}</svg></div>', 390, 812), f'map-phone-{m}.webp')
        # two sections and the phone layout
        pack(shot(f'{pre}<div class="card" style="width:960px;height:560px">{window(40, 40, 600, 34 + 375, w1(hon, 1200), "yrafique.github.io")}{window(236, 206, 470, 34 + 300, w1(prv, 960), "yrafique.github.io")}{phone(728, 76, 190, w1(hp, 380))}</div>', 960, 560), f'sections-{m}.webp')
    json.dump(measured, open(OUT / 'hero-geometry.json', 'w'), indent=1); b.close()
