"""Skalmodeller (Bohr) för U2–U5 i 9C periodiska systemet."""
import math, os
OUT = '/home/claude/site/img'
FONT = 'Calibri, Carlito, Arial, sans-serif'
DEFS = '''<defs>
<radialGradient id="gk" cx="35%" cy="35%" r="70%"><stop offset="0" stop-color="#ff8a7a"/><stop offset="1" stop-color="#d9443a"/></radialGradient>
<radialGradient id="ge" cx="35%" cy="35%" r="70%"><stop offset="0" stop-color="#8cc2ff"/><stop offset="1" stop-color="#2b7bd6"/></radialGradient>
<radialGradient id="gv" cx="35%" cy="35%" r="70%"><stop offset="0" stop-color="#ffd08a"/><stop offset="1" stop-color="#f08c00"/></radialGradient>
<radialGradient id="gx" cx="35%" cy="35%" r="70%"><stop offset="0" stop-color="#9be39b"/><stop offset="1" stop-color="#2e9e45"/></radialGradient>
</defs>'''
SHELL_R = [26, 40, 54, 68]
SHELLS = {'H':[1],'He':[2],'B':[2,3],'C':[2,4],'N':[2,5],'O':[2,6],'F':[2,7],'Ne':[2,8],'Na':[2,8,1],'Mg':[2,8,2],
          'P':[2,8,5],'Cl':[2,8,7],'Ar':[2,8,8],'K':[2,8,8,1],'Ca':[2,8,8,2]}
Z = {'H':1,'He':2,'B':5,'C':6,'N':7,'O':8,'F':9,'Ne':10,'Na':11,'Mg':12,'P':15,'Cl':17,'Ar':18,'K':19,'Ca':20}

def e(x, y, g='ge', r=5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="url(#{g})" stroke="#00000033"/>'

def positions(n, r, cx, cy):
    """Elektroner på ett skal: 1–4 ensamma i N/O/S/V, 5–8 bildar par."""
    if r == SHELL_R[0]:
        base = [-90, 90][:n] if n <= 2 else [i * 360 / n - 90 for i in range(n)]
        return [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in base]
    dirs = [-90, 0, 90, 180]
    out = []
    for i in range(n):
        d = dirs[i % 4]
        if n > 4 and (i < n - 4 or False):
            pass
    # par: de första n-4 riktningarna får två elektroner
    pairs = max(0, n - 4)
    for k, d in enumerate(dirs):
        cnt = (2 if k < pairs else 1) if k < n else 0
        if cnt == 1:
            out.append(d)
        elif cnt == 2:
            out += [d - 11, d + 11]
    return [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in out]

def atom(cx, cy, sym, shells=None, charge='', extra=0, label_core=True, colors=None):
    """Ritar atom/jon. extra = antal upptagna elektroner (gröna) i yttersta skalet."""
    shells = shells or SHELLS[sym]
    s = []
    for i, n in enumerate(shells):
        r = SHELL_R[i]
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#5b6573" stroke-width="1.4"/>')
        last = i == len(shells) - 1
        pos = positions(n, r, cx, cy)
        for j, (x, y) in enumerate(pos):
            g = 'ge'
            if last and sym not in ('He',) and n < 8 or (last and charge == '' and n < 8):
                g = 'gv'
            if last and extra and j >= n - extra:
                g = 'gx'
            if colors:
                g = colors(i, j, n)
            s.append(e(x, y, g))
    s.append(f'<circle cx="{cx}" cy="{cy}" r="15" fill="url(#gk)" stroke="#00000033"/>')
    s.append(f'<text x="{cx}" y="{cy-1}" font-size="10" font-weight="700" fill="white" text-anchor="middle">{sym}</text>')
    s.append(f'<text x="{cx}" y="{cy+9}" font-size="8" fill="white" text-anchor="middle">{Z[sym]}+</text>')
    return ''.join(s)

def bracket(cx, cy, r, ch):
    h = r + 8
    return (f'<path d="M{cx-h+8},{cy-h} h-8 v{2*h} h8" fill="none" stroke="#333" stroke-width="2"/>'
            f'<path d="M{cx+h-8},{cy-h} h8 v{2*h} h-8" fill="none" stroke="#333" stroke-width="2"/>'
            f'<text x="{cx+h+3}" y="{cy-h+10}" font-size="15" font-weight="700" fill="#c0392b">{ch}</text>')

def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}"><rect width="{w}" height="{h}" fill="white"/>{DEFS}{body}</svg>'

def txt(x, y, t, size=13, w='400', fill='#222', anchor='middle'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>'

def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s); print(name)

def legend(x, y, items):
    out = []
    for i, (g, t) in enumerate(items):
        out.append(e(x, y + i * 20, g, 6) + txt(x + 12, y + i * 20 + 4, t, 12, anchor='start', fill='#444'))
    return ''.join(out)

# U2: tolv atomer
names = [('Fluor','F'),('Natrium','Na'),('Helium','He'),('Kalcium','Ca'),('Kol','C'),('Argon','Ar'),
         ('Syre','O'),('Neon','Ne'),('Fosfor','P'),('Bor','B'),('Magnesium','Mg'),('Klor','Cl')]
body = []
CW, CH = 200, 215
for k, (nm, sy) in enumerate(names):
    cx = 100 + (k % 4) * CW; cy = 95 + (k // 4) * CH
    sh = SHELLS[sy]
    def col(i, j, n, sh=sh):
        return 'gv' if i == len(sh) - 1 else 'ge'
    body.append(atom(cx, cy, sy, colors=col))
    v = sh[-1]
    body.append(txt(cx, cy + 90, f'{nm} ({sy})', 14, '700'))
    body.append(txt(cx, cy + 107, ' / '.join(map(str, sh)) + f' · {v} valenselektron' + ('er' if v != 1 else ''), 12, fill='#555'))
body.append(legend(20, 670, [('ge', 'elektroner i inre skal'), ('gv', 'valenselektroner (yttersta skalet)')]))
body.append(txt(790, 690, 'Ädelgaser (He, Ne, Ar) har fullt yttersta skal.', 12, fill='#555', anchor='end'))
save('u2_atomer.svg', svg(800, 700, ''.join(body)))

# Elektronskalen K, L, M, N (kalcium)
b = ['<g transform="translate(150,133) scale(1.55)">' + atom(0, 0, 'Ca', colors=lambda i, j, n: 'gv' if i == 3 else 'ge')]
for i, nm in enumerate('KLMN'):
    r = SHELL_R[i]
    x = r * math.cos(math.radians(45)); y = r * math.sin(math.radians(45))
    b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="white" stroke="#5b6573"/>' + txt(x, y + 3, nm, 8, '700', '#333'))
b.append('</g>')
for i, nm in enumerate('KLMN'):
    b.append(txt(320, 44 + i * 28, f'{nm}-skalet' + (f': högst {[2, 8][i]} elektroner' if i < 2 else ''), 13, anchor='start'))
b.append(txt(320, 170, 'Kalcium: 2 / 8 / 8 / 2', 14, '700', anchor='start'))
b.append(txt(320, 190, 'Elektronerna fyller skalen inifrån och ut.', 12, fill='#555', anchor='start'))
b.append(txt(320, 208, 'De i yttersta skalet kallas valenselektroner.', 12, fill='#555', anchor='start'))
b.append(txt(150, 254, "Kalciumatom Ca", 13, '700'))
save('elektronskal_klmn.svg', svg(600, 268, ''.join(b)))

# U3: natriumatom -> natriumjon
b = [atom(120, 120, 'Na', colors=lambda i, j, n: 'gv' if i == 2 else 'ge')]
b.append(txt(120, 220, 'Natriumatom Na', 14, '700')); b.append(txt(120, 238, '11 protoner, 11 elektroner (2, 8, 1)', 12, fill='#555'))
b.append('<path d="M190,58 C 240,20 300,20 330,55" fill="none" stroke="#e8590c" stroke-width="2" stroke-dasharray="5 4"/><path d="M330,55 l-2,-11 l-8,8 z" fill="#e8590c"/>')
b.append(e(338, 66, 'gv') + txt(260, 22, 'lämnar 1 elektron', 12, fill='#e8590c'))
b.append('<path d="M215,120 h70" stroke="#333" stroke-width="3"/><path d="M285,112 l14,8 l-14,8 z" fill="#333"/>')
b.append(atom(400, 120, 'Na', shells=[2, 8], colors=lambda i, j, n: 'ge') + bracket(400, 120, 40, '+'))
b.append(txt(400, 220, 'Natriumjon Na⁺', 14, '700')); b.append(txt(400, 238, '11 protoner, 10 elektroner (2, 8)', 12, fill='#555'))
b.append(txt(400, 254, 'laddning: 11 − 10 = +1', 12, fill='#c0392b'))
save('u3_natriumjon.svg', svg(540, 270, ''.join(b)))

# U4: kloratom -> kloridjon
b = [atom(120, 120, 'Cl', colors=lambda i, j, n: 'gv' if i == 2 else 'ge')]
b.append(txt(120, 220, 'Kloratom Cl', 14, '700')); b.append(txt(120, 238, '17 protoner, 17 elektroner (2, 8, 7)', 12, fill='#555'))
b.append(e(250, 60, 'gx') + txt(250, 40, 'tar upp 1 elektron', 12, fill='#2e9e45'))
b.append('<path d="M215,120 h70" stroke="#333" stroke-width="3"/><path d="M285,112 l14,8 l-14,8 z" fill="#333"/>')
b.append(atom(400, 120, 'Cl', shells=[2, 8, 8], colors=lambda i, j, n: ('gx' if j == 7 else 'gv') if i == 2 else 'ge') + bracket(400, 120, 54, '−'))
b.append(txt(400, 220, 'Kloridjon Cl⁻', 14, '700')); b.append(txt(400, 238, '17 protoner, 18 elektroner (2, 8, 8)', 12, fill='#555'))
b.append(txt(400, 254, 'laddning: 17 − 18 = −1', 12, fill='#c0392b'))
save('u4_kloridjon.svg', svg(540, 270, ''.join(b)))

# U5: polär vattenmolekyl
b = [     '<circle cx="150" cy="160" r="30" fill="#e9ecef" stroke="#adb5bd"/>', txt(144, 172, 'H', 18, '700', '#333'),
     '<circle cx="250" cy="160" r="30" fill="#e9ecef" stroke="#adb5bd"/>', txt(256, 172, 'H', 18, '700', '#333'),
     '<circle cx="200" cy="110" r="46" fill="url(#gk)" stroke="#00000033"/>', txt(200, 118, 'O', 26, '700', 'white'),
     txt(200, 46, 'δ−', 22, '700', '#2b7bd6'), txt(115, 215, 'δ+', 22, '700', '#c0392b'), txt(285, 215, 'δ+', 22, '700', '#c0392b'),
     txt(380, 80, 'Syreatomen drar hårdast i', 13, anchor='start'), txt(380, 98, 'de gemensamma elektronerna.', 13, anchor='start'),
     txt(380, 128, '→ syresidan blir lite negativ (δ−)', 13, fill='#2b7bd6', anchor='start'),
     txt(380, 148, '→ vätesidorna blir lite positiva (δ+)', 13, fill='#c0392b', anchor='start'),
     txt(380, 180, 'En sådan molekyl kallas polär.', 13, '700', anchor='start')]
save('u5_vatten_polar.svg', svg(620, 245, ''.join(b)))
