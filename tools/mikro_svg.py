"""Mikroskop med delar + lökceller (egna bilder)."""
import os, math
OUT = '/home/claude/site/img'
F = 'Calibri, Carlito, Arial, sans-serif'
def t(x, y, s, size=14, w='400', fill='#222', a='start'): return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}">{s}</text>'
def lab(x1, y1, x2, y2, s, a='start'):
    tx = x2 + (6 if a == 'start' else -6)
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#666" stroke-width="1.2"/><circle cx="{x1}" cy="{y1}" r="2.5" fill="#666"/>' + t(tx, y2 + 5, s, 15, '600', '#1f3b57', a)
def microscope(labels=True):
    g = []
    # fot
    g.append('<rect x="170" y="430" width="260" height="34" rx="8" fill="#d9dde2" stroke="#4a5560" stroke-width="2"/>')
    # lampa
    g.append('<rect x="235" y="400" width="70" height="30" rx="4" fill="#b8c0c8" stroke="#4a5560" stroke-width="2"/><ellipse cx="270" cy="400" rx="30" ry="6" fill="#fff6c2" stroke="#4a5560"/>')
    # arm
    g.append('<path d="M340,430 L340,250 Q340,170 290,150 L270,140 L284,118 L306,128 Q372,158 372,250 L372,430 Z" fill="#e6e9ec" stroke="#4a5560" stroke-width="2"/>')
    # bländare
    g.append('<rect x="225" y="352" width="90" height="12" rx="3" fill="#7d8790" stroke="#4a5560"/><rect x="315" y="354" width="18" height="6" fill="#4a5560"/>')
    # objektbord
    g.append('<rect x="170" y="330" width="200" height="16" rx="2" fill="#3d4650" stroke="#222"/><rect x="263" y="331" width="14" height="6" fill="#c9e6f5"/>')
    g.append('<rect x="190" y="323" width="55" height="5" rx="2" fill="#aab3bb" stroke="#4a5560"/><rect x="295" y="323" width="55" height="5" rx="2" fill="#aab3bb" stroke="#4a5560"/>')
    # preparat
    g.append('<rect x="235" y="326" width="70" height="4" fill="#d4ecf7" stroke="#7aa"/>')
    # rattar
    g.append('<circle cx="384" cy="300" r="26" fill="#5b646d" stroke="#222" stroke-width="2"/><circle cx="384" cy="300" r="9" fill="#8b949c"/>')
    g.append('<circle cx="392" cy="352" r="14" fill="#77818a" stroke="#222" stroke-width="2"/>')
    # revolver + objektiv
    g.append('<ellipse cx="270" cy="232" rx="52" ry="14" fill="#c3c9cf" stroke="#4a5560" stroke-width="2"/>')
    for x, h in [(238, 44), (270, 56), (302, 36)]:
        g.append(f'<rect x="{x-9}" y="236" width="18" height="{h}" rx="3" fill="#9aa3ab" stroke="#4a5560" stroke-width="1.5"/><rect x="{x-9}" y="{236+h-8}" width="18" height="4" fill="#c0392b"/>')
    # tub + okular
    g.append('<path d="M250,220 L224,120 L256,112 L290,218 Z" fill="#e6e9ec" stroke="#4a5560" stroke-width="2"/>')
    g.append('<rect x="211" y="84" width="40" height="34" rx="4" transform="rotate(-14 231 101)" fill="#3d4650" stroke="#222"/>')
    if labels:
        g += [lab(232, 98, 120, 80, 'okular', 'end'), lab(232, 230, 120, 200, 'revolver', 'end'), lab(240, 270, 120, 250, 'objektiv', 'end'),
              lab(200, 325, 120, 306, 'objektklämma', 'end'), lab(236, 358, 120, 370, 'bländare', 'end'), lab(242, 410, 120, 412, 'lampa', 'end'),
              lab(178, 338, 120, 338, 'objektbord', 'end'), lab(400, 292, 470, 292, 'grovinställning'), lab(404, 352, 470, 352, 'fininställning'),
              lab(355, 200, 470, 180, 'stativ (arm)'), lab(400, 448, 470, 440, 'fot')]
    return ''.join(g)
def svg(w, h, b): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{F}"><rect width="{w}" height="{h}" fill="white"/>{b}</svg>'
b = t(300, 36, 'Mikroskopets delar', 18, '700', '#1f5f8b', 'middle') + microscope(True)
open(os.path.join(OUT, 'bio_mikroskop.svg'), 'w').write(svg(620, 480, b))

# lökceller
import random
random.seed(3)
cells = []
W0, H0, cw, ch = 40, 60, 130, 62
for r in range(5):
    off = (r % 2) * cw / 2
    for c in range(-1, 5):
        x = W0 + c * cw + off; y = H0 + r * ch
        if x + cw < W0 or x > W0 + 4 * cw: continue
        cells.append(f'<rect x="{x:.0f}" y="{y}" width="{cw}" height="{ch}" fill="#f3d3e6" stroke="#7a2a5a" stroke-width="3"/>')
        cells.append(f'<rect x="{x+6:.0f}" y="{y+6}" width="{cw-12}" height="{ch-12}" rx="6" fill="#c76aa3" opacity=".55"/>')
        nx, ny = x + random.uniform(22, cw - 22), y + random.uniform(18, ch - 18)
        if r == 4 and c == 3: nx, ny = x + 70, y + 31
        cells.append(f'<ellipse cx="{nx:.0f}" cy="{ny:.0f}" rx="9" ry="7" fill="#5b1d45"/>')
clip = f'<clipPath id="cp"><rect x="{W0}" y="{H0}" width="{4*cw}" height="{5*ch}" rx="10"/></clipPath>'
b = t(310, 34, 'Rödlökens celler i mikroskop', 18, '700', '#1f5f8b', 'middle') + f'<defs>{clip}</defs><g clip-path="url(#cp)">' + ''.join(cells) + '</g>'
b += f'<rect x="{W0}" y="{H0}" width="{4*cw}" height="{5*ch}" rx="10" fill="none" stroke="#999"/>'
lx = W0 + 4 * cw + 16
b += lab(430, 80, lx, 80, 'cellvägg')
b += lab(525, 140, lx, 140, 'vakuol med rött färgämne')
b += lab(438, 205, lx, 205, 'cellmembran och cytoplasma')
b += lab(500, H0 + 4 * ch + 31, lx, H0 + 4 * ch + 31, 'cellkärna')
open(os.path.join(OUT, 'bio_lokceller.svg'), 'w').write(svg(840, 390, b))
print('ok')

# numrerad version för "Minns du delarna?"
import re as _re
num = microscope(True)
names = _re.findall(r'font-weight="600" fill="#1f3b57" text-anchor="(?:start|end)">([^<]+)</text>', num)
for i, n in enumerate(names, 1):
    num = num.replace(f'>{n}</text>', f'>{i}</text>', 1)
b = t(300, 36, 'Minns du mikroskopets delar?', 18, '700', '#1f5f8b', 'middle') + num
open(os.path.join(OUT, 'bio_mikroskop_nr.svg'), 'w').write(svg(620, 480, b))
print(names)
