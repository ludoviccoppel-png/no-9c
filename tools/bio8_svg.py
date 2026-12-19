"""Egna bilder för 8D människokroppen."""
import os, math
OUT = '/home/claude/site/img'
F = 'Calibri, Carlito, Arial, sans-serif'
DEF = ('<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
       '<path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker>'
       '<marker id="as" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="2.6" markerHeight="2.6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>')
def svg(w, h, b): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{F}"><rect width="{w}" height="{h}" fill="white"/>{DEF}{b}</svg>'
def t(x, y, s, size=14, w='400', fill='#222', a='middle'): return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}">{s}</text>'
def ar(x1, y1, x2, y2, col='#555', w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" marker-end="url(#ar)"/>'
def ln(x1, y1, x2, y2, col='#888', w=1.5): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}"/>'
def lab(px, py, lx, ly, s, a='start', bold='700', col='#222'):
    return ln(px, py, lx, ly) + f'<circle cx="{px}" cy="{py}" r="3" fill="#444"/>' + t(lx + (6 if a == 'start' else -6), ly + 5, s, 14, bold, col, a)
def title(x, s): return t(x, 28, s, 18, '700', '#1f5f8b')
def save(n, b, w, h): open(os.path.join(OUT, n), 'w').write(svg(w, h, ''.join(b))); print(n)
RED, BLUE = '#d33b3b', '#3b6fd3'

# 1 Led
b = [title(350, 'En led i genomskärning'),
     '<path d="M250,60 L250,175 Q250,215 300,222 Q350,215 350,175 L350,60 Z" fill="#efe3c8" stroke="#9c8a62" stroke-width="2"/>',
     '<path d="M250,365 L250,265 Q250,238 300,236 Q350,238 350,265 L350,365 Z" fill="#efe3c8" stroke="#9c8a62" stroke-width="2"/>',
     '<path d="M254,190 Q300,232 346,190 Q350,212 300,222 Q250,212 254,190 Z" fill="#9fd3e6"/>',
     '<path d="M254,250 Q300,238 346,250 L346,262 Q300,248 254,262 Z" fill="#9fd3e6"/>',
     '<rect x="258" y="222" width="84" height="16" fill="#cfe8ff" opacity=".9"/>',
     '<path d="M236,160 Q222,230 236,300" stroke="#c98a4a" stroke-width="7" fill="none"/><path d="M364,160 Q378,230 364,300" stroke="#c98a4a" stroke-width="7" fill="none"/>',
     '<path d="M228,160 Q212,230 228,300 M372,160 Q388,230 372,300" stroke="#a06a3a" stroke-width="3" fill="none" stroke-dasharray="6 4"/>',
     lab(300, 120, 420, 110, 'ben'), lab(330, 205, 420, 175, 'ledbrosk'), lab(320, 230, 420, 232, 'ledvätska'),
     lab(366, 270, 420, 290, 'ledkapsel'), lab(226, 250, 160, 260, 'ledband', 'end')]
save('bio_led.svg', b, 600, 390)

# 2 Muskelpar
def arm(ox, bent):
    g = [f'<g transform="translate({ox},120)">']
    g.append('<rect x="40" y="90" width="150" height="26" rx="13" fill="#e7d8b5" stroke="#9c8a62"/>')  # överarm
    if bent:
        g.append('<g transform="rotate(-70 190 103)"><rect x="185" y="90" width="140" height="22" rx="11" fill="#e7d8b5" stroke="#9c8a62"/></g>')
        g.append('<ellipse cx="120" cy="78" rx="62" ry="24" fill="#d0525a"/>')  # biceps tjock
        g.append('<ellipse cx="115" cy="128" rx="60" ry="10" fill="#e8a0a4"/>')  # triceps tunn
        g.append(t(120, 52, 'biceps drar ihop sig', 13, '700', RED)); g.append(t(115, 158, 'triceps slappnar av', 13, '400', '#a55'))
    else:
        g.append('<rect x="190" y="92" width="140" height="22" rx="11" fill="#e7d8b5" stroke="#9c8a62"/>')
        g.append('<ellipse cx="115" cy="82" rx="62" ry="10" fill="#e8a0a4"/>')
        g.append('<ellipse cx="120" cy="130" rx="62" ry="22" fill="#d0525a"/>')
        g.append(t(115, 62, 'biceps slappnar av', 13, '400', '#a55')); g.append(t(120, 172, 'triceps drar ihop sig', 13, '700', RED))
    g.append('<circle cx="190" cy="103" r="9" fill="#9c8a62"/></g>')
    return ''.join(g)
b = [title(400, 'Musklerna arbetar i par'), arm(20, True), t(200, 330, 'Böja armen', 15, '700'), arm(420, False), t(600, 330, 'Sträcka armen', 15, '700')]
save('bio_muskelpar.svg', b, 820, 345)

# 3 Hud
b = [title(380, 'Hudens tre lager'),
     '<rect x="60" y="70" width="420" height="40" fill="#f3d2b5"/>', '<rect x="60" y="110" width="420" height="140" fill="#eab8a0"/>',
     '<rect x="60" y="250" width="420" height="90" fill="#f7e6a8"/>']
for x in range(80, 480, 38):
    for y in range(265, 335, 26): b.append(f'<circle cx="{x + (y % 2) * 10}" cy="{y}" r="11" fill="#f2d673" stroke="#d6b84f"/>')
b += ['<path d="M150,250 L150,80 L156,40" stroke="#5a3a20" stroke-width="3" fill="none"/>', '<ellipse cx="150" cy="235" rx="10" ry="16" fill="#c98f6a"/>',
      '<path d="M170,140 L152,200" stroke="#c45" stroke-width="4"/>',
      '<ellipse cx="185" cy="160" rx="16" ry="10" fill="#f0e2a0" stroke="#b9a24c"/>',
      '<path d="M330,230 q-14,-10 0,-20 q14,-10 0,-20 q-14,-10 0,-20 L330,70" stroke="#5aa0d0" stroke-width="3" fill="none"/>',
      '<path d="M60,200 Q200,170 300,205 T480,190" stroke="#d33" stroke-width="4" fill="none"/>', '<path d="M60,215 Q200,185 300,220 T480,205" stroke="#36c" stroke-width="4" fill="none"/>',
      '<ellipse cx="420" cy="150" rx="12" ry="7" fill="#f6a0b8" stroke="#c46"/>', '<path d="M420,157 L425,240" stroke="#c9a400" stroke-width="2"/>',
      t(70, 95, 'överhud', 15, '700', '#222', 'start'), t(70, 135, 'läderhud', 15, '700', '#222', 'start'), t(70, 326, 'underhud (fett)', 15, '700', '#222', 'start'),
      lab(156, 55, 520, 60, 'hårstrå'), lab(185, 160, 520, 120, 'talgkörtel'), lab(162, 175, 520, 150, 'hårresarmuskel'),
      lab(420, 150, 520, 180, 'känselkropp'), lab(330, 120, 520, 90, 'svettkörtelns gång'), lab(470, 200, 520, 210, 'blodkärl'),
      lab(150, 235, 520, 240, 'hårsäck')]
save('bio_hud.svg', b, 700, 355)

# 4 Luftvägar
b = [title(330, 'Luftvägarna'),
     '<path d="M250,190 Q240,90 330,70 Q420,80 410,190" fill="#f3d9c4" stroke="#b9967a" stroke-width="2"/>',
     '<path d="M300,120 Q320,112 345,122 L345,140 Q320,135 300,140 Z" fill="#f4b5b5"/>',
     '<path d="M300,160 Q325,150 350,165 L345,178 Q322,170 305,178 Z" fill="#f4b5b5"/>',
     '<path d="M330,140 L330,200 L322,200" stroke="#e08a8a" stroke-width="14" fill="none"/>',
     '<rect x="318" y="200" width="24" height="100" rx="6" fill="#f0c0c0" stroke="#c77"/>']
for y in range(212, 296, 12): b.append(f'<line x1="318" y1="{y}" x2="342" y2="{y}" stroke="#c77" stroke-width="2"/>')
b += ['<path d="M330,300 L280,340 M330,300 L380,340" stroke="#e08a8a" stroke-width="12" fill="none"/>',
      '<path d="M305,310 Q190,300 170,420 Q170,520 290,520 Q310,440 305,310 Z" fill="#f2a5a8" stroke="#c45" stroke-width="2"/>',
      '<path d="M355,310 Q470,300 490,420 Q490,520 370,520 Q350,440 355,310 Z" fill="#f2a5a8" stroke="#c45" stroke-width="2"/>']
def tree(x, y, ang, L, d):
    if d == 0: return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="#e66"/>'
    x2, y2 = x + L * math.cos(ang), y + L * math.sin(ang)
    return (f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#b33" stroke-width="{d}"/>' +
            tree(x2, y2, ang - .45, L * .7, d - 1) + tree(x2, y2, ang + .45, L * .7, d - 1))
b += [tree(280, 340, math.radians(110), 50, 4), tree(380, 340, math.radians(70), 50, 4),
      '<path d="M160,540 Q330,480 500,540" stroke="#a5672a" stroke-width="8" fill="none"/>',
      lab(330, 95, 120, 70, 'bihålor', 'end'), lab(320, 130, 120, 115, 'näshåla', 'end'), lab(320, 168, 120, 165, 'munhåla', 'end'),
      lab(332, 190, 520, 175, 'svalg'), lab(330, 210, 520, 215, 'struphuvud (stämband)'), lab(342, 260, 520, 255, 'luftstrupe'),
      lab(380, 340, 520, 310, 'luftrör'), lab(450, 450, 540, 430, 'lunga'), lab(215, 430, 110, 410, 'lungblåsor', 'end'),
      lab(330, 510, 520, 560, 'mellangärdet (diafragman)')]
save('bio_luftvagar.svg', b, 700, 580)

# 5 Lungblåsa
b = [title(350, 'Gasutbyte i en lungblåsa'),
     '<circle cx="250" cy="200" r="120" fill="#fbe1e1" stroke="#c45" stroke-width="3"/>',
     '<path d="M150,90 L150,40" stroke="#e08a8a" stroke-width="30"/>', t(150, 30, 'luft in och ut', 13),
     '<path d="M60,330 Q250,370 300,330 Q390,250 380,120 Q420,240 520,300" stroke="#7d8fd8" stroke-width="22" fill="none" stroke-linecap="round"/>',
     '<path d="M380,120 Q420,240 520,300" stroke="#d65a5a" stroke-width="22" fill="none" stroke-linecap="round"/>',
     ar(240, 240, 345, 285, '#2a9a5a'), t(250, 220, 'syre (O₂)', 15, '700', '#2a9a5a'),
     ar(330, 175, 230, 140, '#666'), t(260, 125, 'koldioxid (CO₂)', 15, '700', '#555'),
     t(120, 365, 'syrefattigt blod', 14, '700', BLUE, 'start'), t(530, 320, 'syrerikt blod', 14, '700', RED, 'start'),
     t(560, 150, 'Väggarna är så tunna', 14, '400', '#333'), t(560, 170, 'att gaserna kan passera', 14, '400', '#333'),
     t(250, 200, 'lungblåsa', 16, '700', '#a33'), t(470, 225, 'kapillär', 14, '700', '#555')]
save('bio_lungblasa.svg', b, 720, 390)

# 6 Kretslopp
b = [title(350, 'Det lilla och det stora kretsloppet'),
     '<rect x="250" y="60" width="200" height="70" rx="30" fill="#f6c9cb" stroke="#c45"/>', t(350, 100, 'lungorna', 16, '700'),
     '<rect x="250" y="390" width="200" height="70" rx="30" fill="#f1dcc0" stroke="#a87"/>', t(350, 422, 'kroppens organ', 16, '700'), t(350, 442, '(kapillärer)', 13),
     '<path d="M300,215 a50,50 0 1 1 0,90 Z" fill="#7d8fd8"/><path d="M400,215 a50,50 0 1 0 0,90 Z" fill="#d65a5a"/>',
     '<rect x="300" y="215" width="100" height="90" fill="none" stroke="#333" stroke-width="2"/>',
     t(325, 265, 'höger', 13, '700', '#fff'), t(375, 265, 'vänster', 13, '700', '#fff'), t(350, 330, 'hjärtat', 15, '700'),
     '<path d="M300,220 C200,200 200,140 250,100" stroke="#7d8fd8" stroke-width="10" fill="none" marker-end="url(#as)"/>',
     '<path d="M450,100 C500,140 500,200 400,220" stroke="#d65a5a" stroke-width="10" fill="none" marker-end="url(#as)"/>',
     '<path d="M400,300 C560,330 560,400 450,425" stroke="#d65a5a" stroke-width="10" fill="none" marker-end="url(#as)"/>',
     '<path d="M250,425 C140,400 140,330 300,300" stroke="#7d8fd8" stroke-width="10" fill="none" marker-end="url(#as)"/>',
     t(110, 160, 'LILLA', 16, '700', '#1f5f8b'), t(110, 180, 'kretsloppet', 14, '400', '#1f5f8b'),
     t(110, 365, 'STORA', 16, '700', '#1f5f8b'), t(110, 385, 'kretsloppet', 14, '400', '#1f5f8b'),
     t(570, 360, 'aorta → artärer', 13, '700', RED, 'start'), t(40, 440, 'vener → hålvenerna', 13, '700', BLUE, 'start'),
     t(560, 150, 'syrerikt blod', 13, '700', RED, 'start'), t(40, 250, 'syrefattigt blod', 13, '700', BLUE, 'start')]
save('bio_kretslopp.svg', b, 720, 480)

# 7 Hjärta
b = [title(320, 'Hjärtats fyra rum'),
     '<path d="M320,90 C220,40 120,110 160,230 C190,320 320,400 320,400 C320,400 450,320 480,230 C520,110 420,40 320,90 Z" fill="#f4d0d0" stroke="#a33" stroke-width="3"/>',
     '<path d="M320,95 L320,395" stroke="#a33" stroke-width="10"/>',
     '<path d="M175,190 L310,190 M330,190 L465,190" stroke="#a33" stroke-width="4"/>',
     '<path d="M190,105 Q240,95 305,110 L305,185 L180,185 Z" fill="#9fb0ea"/>', '<path d="M335,110 Q400,95 450,105 L460,185 L335,185 Z" fill="#ee9a9a"/>',
     '<path d="M180,200 L305,200 L305,360 Q230,310 190,240 Z" fill="#7d8fd8"/>', '<path d="M335,200 L460,200 Q440,290 335,380 Z" fill="#d65a5a"/>',
     t(245, 150, 'höger', 14, '700', '#fff'), t(245, 168, 'förmak', 14, '700', '#fff'), t(395, 150, 'vänster', 14, '700', '#fff'), t(395, 168, 'förmak', 14, '700', '#fff'),
     t(250, 260, 'höger', 15, '700', '#fff'), t(250, 280, 'kammare', 15, '700', '#fff'), t(395, 260, 'vänster', 15, '700', '#fff'), t(395, 280, 'kammare', 15, '700', '#fff'),
     '<path d="M215,193 l20,-8 l20,8 M370,193 l20,-8 l20,8" stroke="#fff" stroke-width="3" fill="none"/>',
     lab(245, 192, 60, 210, 'segelklaff', 'end'), lab(395, 192, 580, 210, 'segelklaff'),
     '<path d="M235,100 L235,55" stroke="#7d8fd8" stroke-width="16"/>', t(235, 48, 'hålven', 13, '700', BLUE),
     '<path d="M380,100 Q380,50 450,48" stroke="#d65a5a" stroke-width="16" fill="none"/>', t(500, 52, 'aorta', 13, '700', RED),
     t(320, 425, 'Vänster kammare har tjockast vägg – den pumpar ut i hela kroppen.', 13, '400', '#444'),
     ]
save('bio_hjarta.svg', b, 640, 440)

# 8 Venklaff
def vein(x, open_):
    g = [f'<rect x="{x}" y="60" width="70" height="260" fill="#cdd5f5" stroke="#3b6fd3" stroke-width="3"/>']
    if open_:
        g.append(f'<path d="M{x},200 L{x+28},160 M{x+70},200 L{x+42},160" stroke="#3b6fd3" stroke-width="4"/>')
        g.append(ar(x + 35, 290, x + 35, 90, '#3b6fd3', 5))
    else:
        g.append(f'<path d="M{x},180 L{x+35},205 L{x+70},180" stroke="#3b6fd3" stroke-width="4" fill="none"/>')
        g.append(ar(x + 35, 120, x + 35, 175, '#c33', 4)); g.append(t(x + 35, 230, '✕', 22, '700', '#c33'))
    return ''.join(g)
b = [title(330, 'Muskelpumpen och venklaffarna'),
     '<ellipse cx="85" cy="200" rx="45" ry="100" fill="#e39a9a"/>', '<ellipse cx="225" cy="200" rx="45" ry="100" fill="#e39a9a"/>',
     vein(120, True), t(155, 345, 'Musklerna pressar venen:', 13, '700'), t(155, 362, 'klaffen öppnas, blodet går uppåt', 13),
     '<ellipse cx="415" cy="200" rx="30" ry="100" fill="#efc2c2"/>', '<ellipse cx="555" cy="200" rx="30" ry="100" fill="#efc2c2"/>',
     vein(450, False), t(485, 345, 'Musklerna slappnar av:', 13, '700'), t(485, 362, 'klaffen stänger, blodet rinner inte tillbaka', 13),
     t(85, 75, 'muskel', 13, '700'), t(155, 50, 'ven', 13, '700', BLUE)]
save('bio_venklaff.svg', b, 660, 380)

# 9 Blodets delar
b = [title(380, 'Blodets delar'),
     '<rect x="80" y="50" width="90" height="280" rx="12" fill="#fff" stroke="#666" stroke-width="3"/>',
     '<rect x="83" y="53" width="84" height="150" fill="#f3d77a"/>', '<rect x="83" y="203" width="84" height="8" fill="#f2f2f2"/>',
     '<rect x="83" y="211" width="84" height="116" fill="#b52a2a"/>',
     lab(170, 130, 200, 120, 'blodplasma ca 55 %'), lab(170, 207, 200, 205, 'vita blodkroppar + blodplättar &lt; 1 %'), lab(170, 270, 200, 280, 'röda blodkroppar ca 45 %'),
     '<g transform="translate(520,90)"><ellipse rx="30" ry="30" fill="#d44"/><ellipse rx="13" ry="13" fill="#e77"/></g>', t(520, 140, 'röd blodkropp', 13, '700'), t(520, 156, 'syretransport (hemoglobin)', 12),
     '<g transform="translate(650,90)"><circle r="32" fill="#eef" stroke="#99b"/><path d="M-12,-8 q10,-14 20,0 q10,14 -6,18 q-16,4 -14,-18" fill="#99c"/></g>', t(650, 140, 'vit blodkropp', 13, '700'), t(650, 156, 'försvar', 12),
     '<g transform="translate(585,220)"><ellipse rx="10" ry="6" fill="#e9b04a"/><ellipse cx="22" cy="8" rx="8" ry="5" fill="#e9b04a"/><ellipse cx="-18" cy="10" rx="7" ry="5" fill="#e9b04a"/></g>',
     t(585, 255, 'blodplättar', 13, '700'), t(585, 271, 'får blodet att levra sig', 12)]
save('bio_blodets_delar.svg', b, 760, 350)

# 10 Immunförsvar
def bact(x, y): return f'<rect x="{x-14}" y="{y-7}" width="28" height="14" rx="7" fill="#6aa84f"/>'
b = [title(400, 'De vita blodkropparna samarbetar'),
     '<g transform="translate(130,170)"><circle r="55" fill="#e8eaff" stroke="#8890cc" stroke-width="2"/></g>', bact(120, 165), bact(140, 185),
     t(130, 250, '1. Ätarcell', 15, '700'), t(130, 268, 'äter upp bakterier', 13),
     '<g transform="translate(400,170)"><circle r="45" fill="#d9f0ff" stroke="#4d8fbf" stroke-width="2"/></g>', t(400, 176, 'T', 30, '700', '#2d6f9f'),
     t(400, 250, '2. T-cell', 15, '700'), t(400, 268, 'känner igen och larmar', 13),
     ar(455, 170, 560, 170, '#4d8fbf'), t(508, 160, 'larm!', 13, '700', '#4d8fbf'),
     '<g transform="translate(640,170)"><circle r="45" fill="#ffe9d6" stroke="#c97a3a" stroke-width="2"/></g>', t(640, 176, 'B', 30, '700', '#a55a1a'),
     t(640, 250, '3. B-cell', 15, '700'), t(640, 268, 'tillverkar antikroppar', 13)]
for i, (dx, dy) in enumerate([(70, -50), (80, 10), (60, 60)]):
    x, y = 640 + dx, 170 + dy
    b.append(f'<path d="M{x},{y+12} L{x},{y} L{x-8},{y-10} M{x},{y} L{x+8},{y-10}" stroke="#c97a3a" stroke-width="3" fill="none"/>')
b += [bact(760, 120), t(400, 310, 'Minnesceller kommer ihåg smittan → man blir immun', 14, '700', '#1f5f8b')]
save('bio_immunforsvar.svg', b, 800, 325)

# 11 Matspjälkning
b = [title(330, 'Matspjälkningsorganen'),
     '<path d="M300,60 Q340,50 360,80 L350,100 Q320,90 300,100 Z" fill="#f2b6a6"/>',
     '<path d="M335,100 L335,190" stroke="#e39486" stroke-width="16"/>',
     '<path d="M335,190 Q420,170 430,220 Q440,280 360,280 Q320,270 330,240" fill="#f2a28f" stroke="#c46" stroke-width="2"/>',
     '<path d="M200,190 Q260,160 330,200 Q300,250 220,250 Q190,230 200,190 Z" fill="#9b4a3a"/>',
     '<ellipse cx="270" cy="250" rx="20" ry="12" fill="#5fa04a"/>',
     '<path d="M300,290 Q360,300 420,285" stroke="#e6b06a" stroke-width="14" fill="none"/>',
     '<path d="M360,280 Q300,300 300,320" stroke="#f0a6a0" stroke-width="12" fill="none"/>',
     '<path d="M210,330 L210,480 L450,480 L450,330 Z" fill="none" stroke="#c9845a" stroke-width="26" stroke-linejoin="round"/>',
     '<path d="M330,480 L330,520" stroke="#c9845a" stroke-width="22"/>']
pts = [(250, 350), (410, 350), (410, 380), (250, 380), (250, 410), (410, 410), (410, 440), (250, 440), (250, 460), (330, 460)]
b.append('<polyline points="300,320 ' + ' '.join(f'{x},{y}' for x, y in pts) + '" fill="none" stroke="#f0a6a0" stroke-width="12" stroke-linejoin="round"/>')
b += [lab(330, 75, 120, 70, 'munhåla (saliv)', 'end'), lab(335, 140, 120, 130, 'matstrupe', 'end'), lab(215, 215, 120, 190, 'lever (galla)', 'end'),
      lab(270, 250, 120, 245, 'gallblåsa', 'end'), lab(410, 240, 520, 220, 'magsäck (magsaft, saltsyra)'),
      lab(420, 286, 520, 270, 'bukspottkörtel'), lab(305, 305, 520, 305, 'tolvfingertarm'), lab(380, 395, 520, 395, 'tunntarm (näring tas upp)'),
      lab(450, 450, 520, 460, 'tjocktarm (vatten tas upp)'), lab(330, 515, 520, 515, 'ändtarm')]
save('bio_matspjalkning.svg', b, 760, 540)

# 12 Nervcell
b = [title(380, 'En nervcell'), '<circle cx="150" cy="140" r="38" fill="#f6d28b" stroke="#c99a3a" stroke-width="2"/>', '<circle cx="150" cy="140" r="13" fill="#a36b2a"/>']
for a in range(0, 360, 45):
    if a in (0, 315, 45): continue
    x2, y2 = 150 + 85 * math.cos(math.radians(a)), 140 + 85 * math.sin(math.radians(a))
    b.append(f'<path d="M150,140 L{x2:.0f},{y2:.0f} l{-10 + a % 20},{-14 + a % 30}" stroke="#c99a3a" stroke-width="4" fill="none"/>')
b += ['<path d="M188,140 L600,140" stroke="#c99a3a" stroke-width="7"/>']
for x in range(230, 590, 60): b.append(f'<rect x="{x}" y="130" width="44" height="20" rx="10" fill="#f3efe0" stroke="#bbb"/>')
b += ['<path d="M600,140 L650,105 M600,140 L655,140 M600,140 L650,175" stroke="#c99a3a" stroke-width="4"/>',
      '<circle cx="660" cy="105" r="7" fill="#c99a3a"/><circle cx="665" cy="140" r="7" fill="#c99a3a"/><circle cx="660" cy="175" r="7" fill="#c99a3a"/>',
      '<path d="M680,90 Q700,140 680,190" stroke="#7a7aa5" stroke-width="8" fill="none"/>', t(715, 145, 'nästa cell', 13, '700', '#555', 'start'),
      ar(260, 205, 560, 205, '#c33'), t(410, 228, 'impulsens riktning', 14, '700', '#c33'),
      lab(150, 140, 60, 250, 'cellkärna', 'end'), lab(185, 160, 120, 285, 'cellkropp', 'end'), lab(105, 95, 200, 50, 'korta utskott (tar emot signaler)'),
      lab(560, 140, 560, 80, 'lång nervtråd'), lab(670, 140, 690, 60, 'synaps')]
save('bio_nervcell.svg', b, 820, 300)

# 13 Hjärna
b = [title(330, 'Hjärnans delar'),
     '<path d="M110,250 C80,130 200,50 330,60 C470,60 560,140 540,240 C530,290 470,300 430,290 L300,290 C230,300 140,300 110,250 Z" fill="#f4c6c8" stroke="#b06070" stroke-width="3"/>']
for d in ['M170,120 q30,30 60,0', 'M250,95 q25,35 55,5', 'M340,90 q30,30 60,5', 'M430,115 q25,30 55,10', 'M150,190 q40,20 70,-10', 'M260,170 q40,30 80,0', 'M380,170 q40,25 80,0', 'M470,200 q20,20 40,0']:
    b.append(f'<path d="{d}" stroke="#b06070" stroke-width="3" fill="none"/>')
b += ['<path d="M200,250 Q320,215 450,250" stroke="#e8e0c8" stroke-width="16" fill="none"/>',
      '<ellipse cx="330" cy="275" rx="40" ry="22" fill="#e9a2b0" stroke="#a05"/>',
      '<path d="M310,290 Q300,350 320,420 L350,420 Q360,350 350,290 Z" fill="#d98a9a" stroke="#a05"/>',
      '<path d="M380,300 C410,280 490,285 500,320 C505,355 430,370 395,345 Z" fill="#c5d78a" stroke="#7a8a3a" stroke-width="2"/>']
for i in range(5): b.append(f'<path d="M{395+i*2},{310+i*9} Q445,{300+i*9} {495-i*2},{318+i*8}" stroke="#7a8a3a" stroke-width="1.5" fill="none"/>')
b += [lab(420, 100, 560, 60, 'storhjärnan – hjärnbarken (tänkande)'), lab(330, 240, 600, 200, 'hjärnbalken'),
      lab(330, 275, 600, 260, 'mellanhjärnan (hypotalamus)'), lab(335, 380, 600, 390, 'hjärnstammen'), lab(470, 330, 600, 330, 'lillhjärnan (balans)'),
      ar(150, 330, 300, 400, '#888', 2), t(80, 325, 'till ryggmärgen', 13, '400', '#555', 'start')]
save('bio_hjarna.svg', b, 820, 440)

# 14 Reflex
b = [title(380, 'En reflex – kortaste vägen'),
     '<ellipse cx="620" cy="200" rx="70" ry="75" fill="#eee" stroke="#999" stroke-width="2"/><path d="M620,140 a30,30 0 1 0 0.1,0 Z" fill="#f4d0a0"/>',
     t(620, 205, 'ryggmärg', 14, '700'),
     '<path d="M60,300 l80,0 l20,-20 l30,0" stroke="#e4b48a" stroke-width="26" stroke-linecap="round" fill="none"/>', t(110, 345, 'fingret', 14, '700'),
     '<path d="M120,240 q-10,-30 10,-50 q-5,25 15,40 q-12,15 -25,10" fill="#f07a2a"/>', t(110, 180, 'värme!', 14, '700', '#d55'),
     '<path d="M190,280 C350,220 450,170 600,190" stroke="#2f8f5b" stroke-width="5" fill="none" marker-end="url(#ar)"/>',
     t(380, 180, '1. sensorisk nerv', 14, '700', '#2f8f5b'),
     '<path d="M600,220 C450,260 330,300 230,330" stroke="#c33" stroke-width="5" fill="none" marker-end="url(#ar)"/>',
     t(430, 352, '2. motorisk nerv → musklerna drar bort handen', 14, '700', '#c33'),
     '<path d="M620,125 L620,60" stroke="#7a7aa5" stroke-width="5" marker-end="url(#ar)"/>', t(640, 70, '3. sen signal till hjärnan: ”aj!”', 14, '700', '#5a5a95', 'start')]
save('bio_reflex.svg', b, 900, 375)

# 15 Hormonkörtlar
b = [title(300, 'Kroppens hormonkörtlar'),
     '<circle cx="300" cy="95" r="45" fill="#f1e0cc" stroke="#b39" stroke-width="0"/>',
     '<path d="M270,140 L330,140 L340,170 L400,185 Q420,300 380,330 L390,500 L320,500 L300,380 L280,500 L210,500 L220,330 Q180,300 200,185 L260,170 Z" fill="#f1e0cc"/>',
     '<circle cx="300" cy="85" r="7" fill="#c3437a"/>', '<circle cx="300" cy="100" r="6" fill="#7a43c3"/>',
     '<path d="M285,160 q15,10 30,0 l0,8 q-15,10 -30,0 Z" fill="#e0904a"/>',
     '<path d="M255,300 q10,-14 20,0 Z" fill="#d9b13a"/><path d="M325,300 q10,-14 20,0 Z" fill="#d9b13a"/>',
     '<path d="M280,320 Q320,312 350,325" stroke="#e6b06a" stroke-width="9" fill="none"/>',
     '<circle cx="265" cy="390" r="9" fill="#cc6688"/><circle cx="335" cy="390" r="9" fill="#cc6688"/>',
     lab(300, 85, 420, 60, 'hypotalamus'), lab(300, 100, 420, 95, 'hypofysen – tillväxthormon, styr andra körtlar'),
     lab(300, 163, 420, 150, 'sköldkörteln – högvarv eller lågvarv'), lab(340, 295, 440, 250, 'binjurarna – adrenalin, kortisol'),
     lab(330, 320, 440, 300, 'bukspottkörteln – insulin'), lab(335, 390, 440, 380, 'äggstockar – östrogen, progesteron'),
     t(446, 410, 'eller testiklar – testosteron', 14, '700', '#222', 'start')]
save('bio_hormonkortlar.svg', b, 820, 520)

# 16 Menscykel
b = [title(400, 'Menscykeln (ungefär 28 dagar)')]
X0, W = 80, 640
def dx(d): return X0 + (d - 1) * W / 27
segs = [(1, 5, '#e05a5a', 'mens'), (6, 13, '#f2c46a', 'ägget mognar'), (13.5, 14.5, '#5aa0e0', ''), (15, 28, '#a6d18a', 'ägget vandrar i äggledaren')]
for a, e, c, s in segs:
    b.append(f'<rect x="{dx(a):.0f}" y="210" width="{dx(e)-dx(a)+W/27:.0f}" height="40" fill="{c}"/>')
    if s: b.append(t((dx(a) + dx(e) + W / 27) / 2, 236, s, 13, '700'))
b.append(t(dx(14) + 12, 280, 'ägglossning ca dag 14', 13, '700', '#2b70b0'))
b.append(ar(dx(14) + 12, 266, dx(14) + 12, 253, '#2b70b0', 2))
for d in (1, 5, 14, 28): b.append(t(dx(d) + 12, 200, f'dag {d}', 12, '400', '#555'))
pts = []
for d in range(1, 29):
    h = 10 if d <= 5 else (10 + (d - 5) * 5 if d <= 14 else 55 + (d - 14) * 3 if d <= 21 else 76 - (d - 21) * 5)
    pts.append(f'{dx(d) + 12:.0f},{180 - h}')
b += ['<polyline points="' + ' '.join(pts) + '" fill="none" stroke="#c45" stroke-width="4"/>', t(X0, 80, 'livmoderslemhinnans tjocklek', 13, '700', '#c45', 'start'),
      t(400, 320, 'Befruktas inte ägget stöts slemhinnan ut och en ny cykel börjar.', 14, '400', '#333')]
save('bio_menscykel.svg', b, 800, 340)

# 17 Foster
b = [title(330, 'Fostret i livmodern'),
     '<ellipse cx="300" cy="250" rx="190" ry="190" fill="#f4c6c8" stroke="#c46" stroke-width="5"/>',
     '<ellipse cx="300" cy="255" rx="160" ry="160" fill="#d9eefa" stroke="#9bc" stroke-width="2" stroke-dasharray="8 5"/>',
     '<path d="M150,140 Q170,90 230,90 Q220,140 160,165 Z" fill="#b03a4a"/>',
     '<circle cx="320" cy="200" r="55" fill="#f5d2b8"/>', '<ellipse cx="300" cy="300" rx="70" ry="65" fill="#f5d2b8"/>',
     '<path d="M260,330 Q240,380 300,385 Q350,380 345,340" stroke="#e8bfa2" stroke-width="22" fill="none"/>',
     '<path d="M195,125 C230,180 230,260 280,300" stroke="#d48aa0" stroke-width="8" fill="none"/>',
     '<path d="M300,440 L300,470" stroke="#c46" stroke-width="16"/>',
     lab(190, 125, 520, 90, 'moderkaka', 'start'), lab(235, 230, 520, 150, 'navelsträng'), lab(420, 300, 520, 300, 'fostervatten'),
     lab(450, 200, 520, 230, 'fosterhinnor'), lab(470, 370, 520, 370, 'livmoderns vägg'), lab(300, 465, 520, 455, 'livmoderhals')]
save('bio_foster.svg', b, 720, 490)

# Växtcell med nummer (E-läxförhör)
b=['<rect x="40" y="30" width="420" height="300" rx="28" fill="#3f8a3a"/>','<rect x="52" y="42" width="396" height="276" rx="20" fill="#dcedd5"/>',
   '<rect x="62" y="52" width="376" height="256" rx="14" fill="#f3f9ef" stroke="#7fb06a" stroke-width="3"/>',
   '<rect x="160" y="100" width="200" height="150" rx="38" fill="#d2e6f5" stroke="#5a8fc0" stroke-width="2"/>',
   '<circle cx="400" cy="100" r="30" fill="#d9c8ef" stroke="#7a52b0" stroke-width="2"/>','<circle cx="400" cy="100" r="9" fill="#7a52b0"/>']
for x,y in [(110,95),(240,68),(110,262),(405,148),(405,228)]:
    b.append(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="11" fill="#4f9a3f" stroke="#2f6b2a"/>')
def num(n,px,py,y): return ln(px,py,560,y,'#333',1.5)+f'<circle cx="572" cy="{y}" r="13" fill="#1f6f8b"/>'+t(572,y+5,str(n),14,'700','#fff')
b+=[num(1,446,52,45),num(2,430,100,100),num(3,360,195,155),num(4,427,228,210),num(5,437,295,265)]
save('bio_vaxtcell_nummer.svg',b,600,345)
