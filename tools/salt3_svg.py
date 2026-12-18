"""Bilder till 6) Salter – 3. Identifiering och löslighet."""
import random, os
OUT = '/home/claude/site/img'
F = 'Calibri, Carlito, Arial, sans-serif'
def svg(w, h, b): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{F}"><rect width="{w}" height="{h}" fill="white"/>{b}</svg>'
def t(x, y, s, size=13, w='400', fill='#222', a='middle'): return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}">{s}</text>'
def save(n, s): open(os.path.join(OUT, n), 'w').write(s); print(n)

def beaker(x, y, w=130, h=150, liquid='#d6ecfa', level=0.62):
    ly = y + h * (1 - level)
    return (f'<path d="M{x},{ly} L{x},{y+h-12} Q{x},{y+h} {x+12},{y+h} L{x+w-12},{y+h} Q{x+w},{y+h} {x+w},{y+h-12} L{x+w},{ly} Z" fill="{liquid}"/>'
            f'<path d="M{x-6},{y} L{x},{y+6} L{x},{y+h-12} Q{x},{y+h} {x+12},{y+h} L{x+w-12},{y+h} Q{x+w},{y+h} {x+w},{y+h-12} L{x+w},{y}" fill="none" stroke="#4a5560" stroke-width="3"/>'), ly

# 1. Tre sorters blandningar
random.seed(4)
b = [t(400, 26, 'Tre sorters blandningar', 17, '700', '#1f5f8b')]
# lösning
bx, ly = beaker(45, 50)
b.append(bx)
for _ in range(70):
    x = random.uniform(52, 168); y = random.uniform(ly + 6, 192)
    b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="#e8590c"/>')
b += [t(110, 228, 'Lösning', 15, '700'), t(110, 246, 'jämnt fördelade små partiklar', 12, fill='#555'), t(110, 262, 'genomskinlig – t.ex. saltvatten', 12, fill='#555')]
# slamning
bx, ly = beaker(335, 50, liquid='#e3ddd3')
b.append(bx)
for _ in range(16):
    x = random.uniform(345, 455); y = random.uniform(ly + 8, 180)
    b.append(f'<path d="M{x:.0f},{y:.0f} l7,-3 l5,5 l-3,6 l-8,-1 z" fill="#8a6a45"/>')
for i in range(14):
    x = 342 + i * 8.5; b.append(f'<path d="M{x:.0f},196 l6,-6 l6,6 z" fill="#8a6a45"/>')
b += [t(400, 228, 'Slamning', 15, '700'), t(400, 246, 'olösta bitar svävar runt', 12, fill='#555'), t(400, 262, 'sjunker eller flyter upp – t.ex. lera i vatten', 12, fill='#555')]
# emulsion
bx, ly = beaker(625, 50, liquid='#dcedf7')
b.append(bx)
for _ in range(20):
    x = random.uniform(636, 744); y = random.uniform(ly + 10, 188); r = random.uniform(4, 8)
    b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#f6d365" stroke="#d4a017"/>')
b += [t(690, 228, 'Emulsion', 15, '700'), t(690, 246, 'droppar av en vätska i en annan', 12, fill='#555'), t(690, 262, 't.ex. olja i vatten, hudkräm', 12, fill='#555')]
save('salt_blandningar.svg', svg(800, 280, ''.join(b)))

# 2. Utspädd, koncentrerad, mättad
random.seed(7)
b = [t(400, 26, 'Hur mycket ämne är löst?', 17, '700', '#1f5f8b')]
for i, (name, n, col, extra, sub) in enumerate([('utspädd', 18, '#f3e3f6', 0, 'lite löst ämne'), ('koncentrerad', 70, '#dcb3e3', 0, 'mycket löst ämne'), ('mättad', 95, '#cf9cd9', 30, 'det går inte att lösa mer')]):
    x0 = 70 + i * 250
    bx, ly = beaker(x0, 50, liquid=col)
    b.append(bx)
    for _ in range(n):
        x = random.uniform(x0 + 8, x0 + 122); y = random.uniform(ly + 6, 186)
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2" fill="#7b2d8b"/>')
    for k in range(extra):
        x = random.uniform(x0 + 25, x0 + 105); y = random.uniform(188, 196)
        b.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="5" height="4" fill="#5c1d6a"/>')
    b += [t(x0 + 65, 228, name, 15, '700'), t(x0 + 65, 246, sub, 12, fill='#555')]
b.append(t(570, 262, 'olöst ämne på botten', 11, fill='#5c1d6a'))
save('salt_mattad.svg', svg(800, 272, ''.join(b)))

# 3. Lågfärger (sex metalljoner)
fl = [('#b5d334', 'gulgrön', 'barium Ba²⁺'), ('#b07ee0', 'violett', 'kalium K⁺'), ('#f7b52b', 'gulorange', 'natrium Na⁺'),
      ('#f07a2a', 'rödorange', 'kalcium Ca²⁺'), ('#2fb3a0', 'blågrön', 'koppar Cu²⁺'), ('#e23b3b', 'röd', 'strontium Sr²⁺')]
b = [t(390, 26, 'Lågfärgen avslöjar den positiva jonen', 17, '700', '#1f5f8b')]
for i, (c, nm, ion) in enumerate(fl):
    x = 70 + i * 128
    b.append(f'<path d="M{x},60 C{x+26},100 {x+30},128 {x},150 C{x-30},128 {x-26},100 {x},60 Z" fill="{c}"/>')
    b.append(f'<path d="M{x},100 C{x+12},118 {x+12},134 {x},146 C{x-12},134 {x-12},118 {x},100 Z" fill="white" opacity=".55"/>')
    b.append(f'<rect x="{x-38}" y="152" width="76" height="14" rx="3" fill="#c9cdd2"/>')
    b += [t(x, 190, nm, 14, '700'), t(x, 208, ion, 12, fill='#555')]
b.append(t(390, 236, 'Saltet hålls i en låga eller blandas med metanol som tänds på (urglas).', 12, fill='#555'))
save('salt_lagfarg.svg', svg(780, 248, ''.join(b)))

# 4. Fällningsförsök – två reagens
def tube(x, y, liquid, ppt=None):
    s = f'<path d="M{x},{y+40} V{y+120} a17,17 0 0 0 34,0 V{y+40} Z" fill="{liquid}"/><path d="M{x},{y} V{y+120} a17,17 0 0 0 34,0 V{y}" fill="none" stroke="#4a5560" stroke-width="3"/>'
    if ppt:
        random.seed(x)
        for _ in range(40):
            s += f'<circle cx="{x+random.uniform(6,28):.1f}" cy="{y+random.uniform(108,132):.1f}" r="2.4" fill="#ffffff" stroke="#8a96a3" stroke-width=".8"/>'
    return s
b = [t(400, 26, 'Fällningsförsök: vilken negativ jon finns i saltet?', 17, '700', '#1f5f8b')]
rows = [('karbonat CO₃²⁻', True, True), ('klorid Cl⁻', True, False), ('sulfat SO₄²⁻', False, True), ('nitrat NO₃⁻', False, False)]
b.append(t(140, 62, '+ silvernitrat (Ag⁺)', 13, '700', '#555'))
b.append(t(140, 240, '+ bariumklorid (Ba²⁺)', 13, '700', '#555'))
for i, (nm, ag, ba) in enumerate(rows):
    x = 290 + i * 130
    b.append(t(x + 17, 62, nm, 13, '700'))
    b.append(tube(x, 72, '#e4f1fb', '#f4f4f4' if ag else None))
    b.append(tube(x, 250, '#e4f1fb', '#f4f4f4' if ba else None))
    b.append(t(x + 17, 238 - 6, 'fällning' if ag else 'ingen', 12, '700' if ag else '400', '#c0392b' if ag else '#888'))
    b.append(t(x + 17, 416, 'fällning' if ba else 'ingen', 12, '700' if ba else '400', '#c0392b' if ba else '#888'))
b.append(t(140, 120, 'Lös lite av saltet i', 12, fill='#555'))
b.append(t(140, 136, 'vatten i två provrör.', 12, fill='#555'))
b.append(t(140, 300, 'Droppa i reagenset', 12, fill='#555'))
b.append(t(140, 316, 'och titta: blir det', 12, fill='#555'))
b.append(t(140, 332, 'en vit fällning?', 12, fill='#555'))
save('salt_fallningstest.svg', svg(820, 430, ''.join(b)))
