"""Bilder för 7B/8D biologi (egna)."""
import os
OUT = '/home/claude/site/img'
F = 'Calibri, Carlito, Arial, sans-serif'
DEF = ('<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
       '<path d="M0,0 L10,5 L0,10 z" fill="#555"/></marker></defs>')
def svg(w, h, b): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{F}"><rect width="{w}" height="{h}" fill="white"/>{DEF}{b}</svg>'
def t(x, y, s, size=14, w='400', fill='#222', a='middle'): return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}">{s}</text>'
def arrow(x1, y1, x2, y2, col='#555', w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" marker-end="url(#ar)"/>'
def save(n, b, w, h): open(os.path.join(OUT, n), 'w').write(svg(w, h, b)); print(n)

# Näringskedja
def plum(x, y): return f'<circle cx="{x}" cy="{y}" r="22" fill="#6a3d8f"/><path d="M{x},{y-22} q6,-14 16,-16" stroke="#3b7a2a" stroke-width="3" fill="none"/>'
def fly(x, y): return (f'<ellipse cx="{x}" cy="{y}" rx="16" ry="9" fill="#333"/><ellipse cx="{x-6}" cy="{y-12}" rx="10" ry="6" fill="#bcd" opacity=".8"/>'
                       f'<ellipse cx="{x+6}" cy="{y-12}" rx="10" ry="6" fill="#bcd" opacity=".8"/><circle cx="{x+16}" cy="{y}" r="6" fill="#a22"/>')
def bird(x, y, s=1, col='#8a6d4a'):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="26" ry="16" fill="{col}"/><circle cx="22" cy="-12" r="11" fill="{col}"/>'
            f'<path d="M32,-12 l10,3 l-10,3 z" fill="#e3a21a"/><circle cx="25" cy="-14" r="2" fill="#000"/><path d="M-10,-6 q-18,-20 -30,-4 q14,2 26,12 z" fill="#5c4630"/>'
            f'<path d="M-24,4 l-16,6 l16,0 z" fill="#5c4630"/></g>')
b = [t(450, 30, 'Näringskedja i en trädgård', 18, '700', '#1f5f8b')]
items = [(90, plum(90, 110), 'plommon', 'producent'), (300, fly(300, 110), 'fluga', 'växtätare'),
         (520, bird(520, 110, 0.9, '#9a8a6a'), 'flugsnappare', 'rovdjur'), (760, bird(760, 110, 1.3, '#6b5a45'), 'sparvhök', 'toppkonsument')]
for i, (x, g, n, r) in enumerate(items):
    b += [g, t(x, 175, n, 15, '700'), t(x, 194, r, 13, fill='#2f8f5b' if i == 0 else '#555')]
    if i < 3:
        b.append(arrow(x + 50, 110, items[i + 1][0] - 60, 110))
b.append(t(450, 230, 'Pilen visar vart näringen och energin går: ”blir uppäten av”', 13, fill='#555'))
save('bio_naringskedja.svg', ''.join(b), 900, 245)

# Vattnets kretslopp
b = [t(450, 28, 'Vattnets kretslopp', 18, '700', '#1f5f8b'),
     '<circle cx="90" cy="80" r="34" fill="#f6c443"/>',
     '<path d="M0,330 L900,330 L900,380 L0,380 Z" fill="#8fbf6a"/>',
     '<path d="M0,300 Q120,290 260,300 L330,330 L0,330 Z" fill="#4a90c8"/>',
     '<path d="M560,330 L700,160 L840,330 Z" fill="#9aa3a8"/><path d="M660,210 L700,160 L740,210 Z" fill="white"/>',
     '<ellipse cx="420" cy="90" rx="80" ry="30" fill="#dfe6ee"/><ellipse cx="470" cy="75" rx="60" ry="28" fill="#e9eef3"/>',
     '<ellipse cx="640" cy="95" rx="70" ry="26" fill="#c7d0da"/>']
for x in range(610, 680, 14): b.append(f'<line x1="{x}" y1="125" x2="{x-8}" y2="150" stroke="#4a90c8" stroke-width="3"/>')
b += [arrow(170, 280, 340, 120, '#4a90c8'), t(205, 190, 'avdunstning', 14, '700', '#1f5f8b', 'start'),
      arrow(500, 90, 570, 92, '#555'), t(520, 72, 'moln bildas', 13, fill='#555'), t(420, 140, 'kondensation', 14, '700', '#1f5f8b'),
      t(720, 135, 'nederbörd', 14, '700', '#1f5f8b', 'start'), t(640, 165, '(regn och snö)', 12, '400', '#555', 'start'),
      arrow(600, 330, 330, 318, '#4a90c8'), t(470, 315, 'vattnet rinner tillbaka', 13, fill='#1f5f8b'),
      '<path d="M380,345 L560,345" stroke="#3a6fa0" stroke-width="3" stroke-dasharray="7 6"/>', t(470, 370, 'grundvatten – renas i sand och grus', 13, fill='#fff')]
save('bio_vattnets_kretslopp.svg', ''.join(b), 900, 385)

# Kolets snabba kretslopp
def box(x, y, w, h, s, col): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{col}" stroke="#555"/>' + t(x + w / 2, y + h / 2 + 5, s, 15, '700')
b = [t(450, 30, 'Kolets snabba kretslopp', 18, '700', '#1f5f8b'),
     box(350, 50, 200, 50, 'koldioxid i luften', '#e3edf7'),
     box(60, 200, 180, 50, 'växter', '#d6efc9'), box(360, 300, 180, 50, 'djur och människor', '#f7e3c9'),
     box(660, 200, 180, 50, 'nedbrytare', '#e7dfd2'),
     arrow(370, 100, 200, 198, '#2f8f5b'), t(210, 140, 'fotosyntes', 14, '700', '#2f8f5b'),
     arrow(220, 252, 360, 315, '#555'), t(250, 300, 'äts', 13, fill='#555'),
     arrow(450, 298, 450, 104, '#c0392b'), t(458, 205, 'cellandning', 14, '700', '#c0392b', 'start'),
     arrow(540, 320, 680, 254, '#555'), t(640, 300, 'dör', 13, fill='#555'),
     arrow(150, 252, 660, 240, '#999'), t(420, 236, 'döda växter', 12, fill='#777'),
     arrow(750, 198, 540, 100, '#c0392b'), t(700, 140, 'nedbrytning', 14, '700', '#c0392b')]
save('bio_kolets_kretslopp.svg', ''.join(b), 900, 370)
