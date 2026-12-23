"""Draws the diagrams in the README. Run: python3 docs/assets/build_assets.py"""
import json
from kit import *
RED = {'light': '#D30036', 'dark': '#FF6482'}
M = json.loads((OUT / 'measurements.json').read_text())
KB = {f['file']: f['transfer_bytes'] / 1000 for f in M['first_visit_phone_light']}
kb = lambda n: f'{KB[n]:.1f} KB'

def wrap(s, n):
    out = ['']
    for w in s.split(): out[-1:] = [(out[-1] + ' ' + w).strip()] if len(out[-1]) + len(w) < n else [out[-1], w]
    return out
AT = ('How a change reaches a reader', 'A git push to main is served by GitHub Pages as it is, with page generation turned off. The browser receives one HTML file, one stylesheet, one script and one picture, then chooses the palette, the picture size and the amount of motion from the reader’s own settings.')
def arch(c):
    a = RED[c['mode']]
    def box(x, y, w, h, t, rows, on=False): return rect(x, y, w, h, 18, c['panel'], a if on else c['line'], 2 if on else 1, 'filter="url(#lift)"') + text(x + 22, y + 34, t, 18, c['ink'], 700) + lines(x + 22, y + 62, rows, 15, c['sub'], 1.45)
    files = [('index.html', 'text and structure'), ('styles.css', 'both palettes, all motion'), ('site.js', 'adds motion only'), ('home-light-800.webp', 'first app screen')]
    def bundle(x, y, w):
        s = ''
        for i, (f, d) in enumerate(files): s += rect(x, y + i * 40, w, 34, 9, c['card'], c['line']) + text(x + 12, y + 22 + i * 40, f, 15 if w > 300 else 14, c['ink'], mono=True) + text(x + w - 12, y + 22 + i * 40, kb(f), 15 if w > 300 else 14, a, 600, 'end')
        return s
    b = box(36, 60, 196, 118, 'main branch', ['Plain files,', 'no build step']) + box(330, 60, 214, 118, 'GitHub Pages', ['.nojekyll: files are', 'served untouched'])
    b += arrow([(232, 118), (326, 118)], c, a, 2.5) + text(279, 104, 'git push', 15, a, 600, 'middle') + arrow([(544, 118), (620, 118)], c, a, 2.5) + text(582, 104, 'HTTPS', 15, a, 600, 'middle')
    b += rect(624, 36, 300, 232, 18, c['panel'], a, 2, 'filter="url(#lift)"') + text(644, 70, 'Reader’s browser', 18, c['ink'], 700) + bundle(642, 88, 264)
    ch = [('Light or dark?', 'prefers-color-scheme picks', 'the palette and the picture'), ('Which screen?', 'srcset picks the 400 or', '800 pixel WebP'), ('Less motion?', 'prefers-reduced-motion', 'shows everything at rest')]
    b += arrow([(778, 268), (778, 346)], c) + text(760, 302, 'the reader’s own settings', 15, c['sub'], a='end') + f'<path d="M180 326H778" stroke="{c["arrow"]}" stroke-width="2" stroke-linecap="round"/>'
    for i, (t, r1, r2) in enumerate(ch): b += (arrow([(180 + i * 299, 326), (180 + i * 299, 346)], c) if i < 2 else '') + box(36 + i * 299, 350, 290, 112, t, [r1, r2])
    svg('architecture', 960, 498, c, b, *AT)
    b = box(20, 20, 350, 88, 'main branch', ['Plain files, no build step']) + arrow([(60, 108), (60, 144)], c, a, 2.5) + text(76, 133, 'git push', 15, a, 600)
    b += box(20, 148, 350, 88, 'GitHub Pages', ['.nojekyll: files are served untouched']) + arrow([(60, 236), (60, 272)], c, a, 2.5) + text(76, 261, 'HTTPS', 15, a, 600)
    b += rect(20, 276, 350, 226, 18, c['panel'], a, 2, 'filter="url(#lift)"') + text(40, 310, 'Reader’s browser', 18, c['ink'], 700) + bundle(36, 326, 318)
    b += arrow([(60, 502), (60, 538)], c) + text(76, 526, 'the reader’s own settings', 15, c['sub'])
    for i, (t, r1, r2) in enumerate(ch): b += box(20, 542 + i * 122, 350, 110, t, [r1, r2])
    svg('architecture-phone', 390, 916, c, b, *AT)

FT = ('What the page does on each visit', 'The HTML already holds all the text. If JavaScript does not run, everything is still readable. If the reader asked for less motion, every section is shown at once. On a window of 900 pixels or more, one phone stays in place and changes screen with the chapter. On narrower windows the screens stack.')
FLOW = [('do', 'The HTML arrives', 'All the text and links are already in it', None),
        ('ask', 'Does JavaScript run?', 'A one-line script adds the class js', ('no', 'Nothing is hidden', 'The page reads top to bottom')),
        ('ask', 'Did the reader ask for less motion?', 'prefers-reduced-motion', ('yes', 'Everything at rest', 'All sections shown at once')),
        ('ask', 'Is the window 900 px or wider?', 'matchMedia, checked again on resize', ('no', 'Screens stack', 'Each sits under its chapter')),
        ('end', 'One phone stays, the chapter changes its screen', 'IntersectionObserver watches the middle of the window', None)]
def flow(c, ph=False):
    a = RED[c['mode']]; W = 390 if ph else 960; x, w = (20, 350) if ph else (36, 540); y = 24; b = ''
    for i, (k, h, d, side) in enumerate(FLOW):
        hd = wrap(h, 30) if ph else [h]; dd = wrap(d, 36) if ph else [d]; hh = 26 + len(hd) * 22 + len(dd) * 21 + (26 if side and ph else 0) + 8 if ph else 76
        if i:
            b += arrow([(x + 44, y - 32), (x + 44, y - 3)], c)
            if FLOW[i - 1][3]: b += text(x + 58, y - 12, 'yes' if FLOW[i - 1][3][0] == 'no' else 'no', 15, c['sub'], 500)
        b += rect(x, y, w, hh, 16, c['panel'], a if k == 'end' else c['line'], 2 if k == 'end' else 1, 'filter="url(#lift)"'); cy = y + (36 if ph else 38)
        b += f'<path d="M{x + 44} {cy - 15}l15 15l-15 15l-15 -15z" fill="none" stroke="{a}" stroke-width="2.5" stroke-linejoin="round"/>' if k == 'ask' else rect(x + 31, cy - 13, 26, 26, 8, a)
        b += lines(x + 78, y + 32, hd, 17 if ph else 18, c['ink'], 22 / 17, w=600) + lines(x + 78, y + 34 + len(hd) * 22, dd, 15, c['sub'], 1.4)
        if side and ph: b += text(x + 78, y + 36 + len(hd) * 22 + len(dd) * 21, f'{side[0].capitalize()}: {side[1][0].lower() + side[1][1:]}', 15, a, 600)
        if side and not ph: b += arrow([(x + w, cy), (x + w + 64, cy)], c, a) + text(x + w + 31, cy - 10, side[0], 15, a, 600, 'middle') + rect(x + w + 68, y, 280, hh, 16, c['card'], c['line']) + text(x + w + 88, y + 32, side[1], 17, c['ink'], 600) + text(x + w + 88, y + 56, side[2], 15, c['sub'])
        y += hh + 36
    svg('visit-flow' + ('-phone' if ph else ''), W, y - 10, c, b, *FT)
for c in T.values(): arch(c); flow(c); flow(c, True)
