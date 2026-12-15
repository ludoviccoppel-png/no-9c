#!/usr/bin/env python3
"""Bygger den statiska webbplatsen från content/ till docs/."""
import os, re, shutil, html
import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, 'content')
OUT = os.path.join(ROOT, 'docs')

SECTIONS = {
    '0-planering': ('Planering', '#e0b43a'),
    '00-oversikt':   ('Översikt', '#c9a227'),
    '00a-resonera':  ('RESONERA', '#b0428f'),
    '00b-undersoka': ('UNDERSÖKA', '#c99a12'),
    '01-periodiska': ('1) Periodiska systemet och kemisk bindning', '#2b7bb9'),
    '02-reaktioner': ('2) Kemiska reaktioner', '#7b3fb5'),
    '03-syror':      ('3) Syror och baser', '#c0392b'),
    '04-miljo':      ('4) Miljökemi', '#2e9e5b'),
    '05-vatten':     ('5) Rep. Vatten och organisk kemi', '#178f9e'),
    '06-salter':     ('6) Salter', '#d4762c'),
    '07-grundkemi':  ('Grundkemi (åk 7)', '#5a6b7b'),
}
SITE = 'KA 9C – Kemi'


def read_page(path):
    txt = open(path, encoding='utf-8').read()
    title = os.path.splitext(os.path.basename(path))[0]
    m = re.match(r'^---\n(.*?)\n---\n', txt, re.S)
    if m:
        for line in m.group(1).splitlines():
            if line.startswith('title:'):
                title = line.split(':', 1)[1].strip()
        txt = txt[m.end():]
    return title, txt


def collect():
    secs = []
    for d in sorted(os.listdir(SRC)):
        if d not in SECTIONS:
            continue
        pages = []
        for f in sorted(os.listdir(os.path.join(SRC, d))):
            if f.endswith('.md'):
                title, body = read_page(os.path.join(SRC, d, f))
                pages.append({'file': f[:-3] + '.html', 'title': title, 'body': body})
        secs.append({'dir': d, 'name': SECTIONS[d][0], 'color': SECTIONS[d][1], 'pages': pages})
    return secs


def fix_lists(text):
    out = []; prev = ''
    for line in text.split('\n'):
        m = re.match(r'^((?:>\s?)*)(.*)$', line)
        pre, rest = m.group(1), m.group(2)
        pm = re.match(r'^((?:>\s?)*)(.*)$', prev)
        ppre, prest = pm.group(1), pm.group(2)
        is_item = re.match(r'^(\s*)([-*]|\d+\.)\s', rest)
        prev_item = re.match(r'^(\s*)([-*]|\d+\.)\s', prest) or prest.startswith('  ')
        if is_item and not is_item.group(1) and prest.strip() and not prev_item and pre.strip() == ppre.strip() and not prest.startswith('|'):
            out.append(pre.rstrip())
        out.append(line); prev = line
    return '\n'.join(out)


import hashlib
def _asset_v():
    h=hashlib.md5()
    d=os.path.join(ROOT,'assets')
    for f in sorted(os.listdir(d)): h.update(open(os.path.join(d,f),'rb').read())
    return h.hexdigest()[:8]
ASSET_V=_asset_v()


def md(text):
    text = re.sub(r'(\.\./assets/[\w.-]+\.(?:js|css))', r'\1?v='+ASSET_V, text)
    text = fix_lists(text)
    text = re.sub(r'<details>', '<details markdown="1">', text)
    text = text.replace('](img/', '](../img/')
    out = markdown.markdown(text, extensions=['tables', 'md_in_html', 'sane_lists', 'attr_list'])
    # öppna externa länkar i ny flik
    out = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', out)
    # bilder: lat inladdning
    out = out.replace('<img ', '<img loading="lazy" ')
    return out


CSS = open(os.path.join(ROOT, 'style.css'), encoding='utf-8').read() if os.path.exists(os.path.join(ROOT, 'style.css')) else ''


def nav(secs, cur_dir=None, cur_file=None, prefix='../'):
    h = ['<nav class="side"><a class="home" href="%sindex.html">%s</a>' % (prefix, SITE)]
    for s in secs:
        open_ = ' open' if s['dir'] == cur_dir else ''
        h.append(f'<details class="sec"{open_} style="--c:{s["color"]}"><summary>{html.escape(s["name"])}</summary><ul>')
        for p in s['pages']:
            cls = ' class="cur"' if (s['dir'] == cur_dir and p['file'] == cur_file) else ''
            h.append(f'<li><a{cls} href="{prefix}{s["dir"]}/{p["file"]}">{html.escape(p["title"])}</a></li>')
        h.append('</ul></details>')
    h.append('</nav>')
    return '\n'.join(h)


def page(title, body, navhtml, prefix='../', color='#2b7bb9', crumbs=''):
    return f'''<!DOCTYPE html>
<html lang="sv"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title) if title == SITE else html.escape(title) + " – " + SITE}</title>
<link rel="stylesheet" href="{prefix}style.css">
<link rel="icon" href="{prefix}img/favicon.svg">
</head><body style="--c:{color}">
<header class="top"><button class="menu" onclick="document.body.classList.toggle('navopen')" aria-label="Meny">☰</button><a href="{prefix}index.html">{SITE}</a></header>
<div class="wrap">{navhtml}
<main>{crumbs}<h1>{html.escape(title)}</h1>
{body}
</main></div>
<footer>Egen sammanställning för KA 9C, läsåret 2026/27. Texter och bilder är skrivna och ritade för den här sidan; läroboksmaterial, nationella prov och förlagens arbetsblad publiceras inte här.</footer>
</body></html>'''


def build():
    secs = collect()
    # docs/data/veckoplanering.html uppdateras dagligen direkt på GitHub (från OneNote) – behåll den
    keep = {}
    vp = os.path.join(OUT, 'data', 'veckoplanering.html')
    if os.path.exists(vp):
        keep['veckoplanering.html'] = open(vp, encoding='utf-8').read()
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(ROOT, 'img'), os.path.join(OUT, 'img'))
    shutil.copy(os.path.join(ROOT, 'style.css'), os.path.join(OUT, 'style.css'))
    shutil.copytree(os.path.join(ROOT, 'assets'), os.path.join(OUT, 'assets'))
    os.makedirs(os.path.join(OUT, 'data'), exist_ok=True)
    for k, v in keep.items():
        open(os.path.join(OUT, 'data', k), 'w', encoding='utf-8').write(v)
    import json as _json
    _json.dump([{'dir': s['dir'], 'file': p['file'], 'title': p['title']} for s in secs for p in s['pages']],
               open(os.path.join(OUT, 'data', 'pages.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    open(os.path.join(OUT, '.nojekyll'), 'w').close()
    for s in secs:
        os.makedirs(os.path.join(OUT, s['dir']))
        n = len(s['pages'])
        for i, p in enumerate(s['pages']):
            body = md(p['body'])
            pn = []
            if i > 0:
                q = s['pages'][i - 1]; pn.append(f'<a class="prev" href="{q["file"]}">← {html.escape(q["title"])}</a>')
            else:
                pn.append('<span></span>')
            if i < n - 1:
                q = s['pages'][i + 1]; pn.append(f'<a class="next" href="{q["file"]}">{html.escape(q["title"])} →</a>')
            body += '<div class="pn">' + ''.join(pn) + '</div>'
            crumbs = f'<div class="crumb"><a href="index.html">{html.escape(s["name"])}</a></div>'
            open(os.path.join(OUT, s['dir'], p['file']), 'w', encoding='utf-8').write(
                page(p['title'], body, nav(secs, s['dir'], p['file']), color=s['color'], crumbs=crumbs))
        # avsnittets startsida
        lis = ''.join(f'<li><a href="{p["file"]}">{html.escape(p["title"])}</a></li>' for p in s['pages'])
        open(os.path.join(OUT, s['dir'], 'index.html'), 'w', encoding='utf-8').write(
            page(s['name'], f'<ol class="toc">{lis}</ol>', nav(secs, s['dir']), color=s['color']))
    # startsida
    cards = ''
    for s in secs:
        lis = ''.join(f'<li><a href="{s["dir"]}/{p["file"]}">{html.escape(p["title"])}</a></li>' for p in s['pages'])
        cards += f'<section class="card" style="--c:{s["color"]}"><h2><a href="{s["dir"]}/index.html">{html.escape(s["name"])}</a></h2><ul>{lis}</ul></section>'
    intro = ('<p class="lead">Här finns kemiavsnitten från klassens digitala anteckningsbok i OneNote, samlade som en webbplats. '
             'Välj ett avsnitt nedan eller i menyn.</p>'
             '<p class="note">Filmerna från SLI och Begreppa kräver inloggning via skolan.</p>'
             '<div class="week-box"><div class="veckoplanering" data-prefix="" data-mode="week">Laddar veckans planering …</div>'
             '<a href="0-planering/01-veckoplanering.html">Hela veckoplaneringen →</a></div>'
             '<script src="assets/planering.js?v=' + ASSET_V + '"></script>')
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(
        page(SITE, intro + f'<div class="cards">{cards}</div>', nav(secs, prefix=''), prefix='').replace('<h1>', '<h1 class="hero">'))
    total = sum(len(s['pages']) for s in secs)
    print(f'Byggt: {total} sidor i {len(secs)} avsnitt -> {OUT}')


if __name__ == '__main__':
    build()
