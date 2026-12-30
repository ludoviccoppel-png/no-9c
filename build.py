#!/usr/bin/env python3
"""Bygger den statiska webbplatsen från content/ till docs/."""
import os, re, shutil, html
import markdown
from markdown.extensions.toc import slugify_unicode

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, 'content')
OUT = os.path.join(ROOT, 'docs')

# (namn, färg, ämne) – ämne: 'gem' = gemensamt, 'kemi' eller 'bio'. Ordningen här = ordningen i menyn.
SECTIONS = {
    '0-planering':   ('Planering', '#e0b43a', ('kemi', 'bio', 'fys9')),
    '00-oversikt':   ('Översikt', '#c9a227', 'kemi'),
    'b0-oversikt':   ('Översikt', '#c9a227', 'bio'),
    'k8-planering':  ('Planering', '#e0b43a', ('kemi8', 'bio8', 'fys8')),
    'p0-oversikt':   ('Översikt', '#c9a227', ('fys9', 'fys8')),
    'k8-oversikt':   ('Översikt', '#c9a227', 'kemi8'),
    'b8-oversikt':   ('Översikt', '#c9a227', 'bio8'),
    '00a-resonera':  ('RESONERA', '#b0428f', ('kemi', 'bio', 'fys9', 'kemi8', 'bio8', 'fys8')),
    '00b-undersoka': ('UNDERSÖKA', '#c99a12', ('kemi', 'bio', 'fys9', 'kemi8', 'bio8', 'fys8')),
    'f00-planering': ('Planering', '#e0b43a', ('fys', 'bio7', 'kemi7', 'tek7')),
    'f0-oversikt':   ('Översikt', '#c9a227', 'fys'),
    'b7-oversikt':   ('Översikt', '#c9a227', 'bio7'),
    'k7-oversikt':   ('Översikt', '#c9a227', 'kemi7'),
    't0-oversikt':   ('Översikt', '#c9a227', 'tek7'),
    'f0a-resonera':  ('RESONERA', '#b0428f', ('fys', 'bio7', 'kemi7')),
    'f0b-planera':   ('UNDERSÖKA', '#c99a12', ('fys', 'bio7', 'kemi7')),
    '01-periodiska': ('Periodiska systemet och kemisk bindning', '#2b7bb9', ('kemi', 'kemi8')),
    '02-reaktioner': ('Kemiska reaktioner', '#7b3fb5', 'kemi'),
    '03-syror':      ('Syror och baser', '#c0392b', ('kemi', 'kemi7')),
    '04-miljo':      ('Miljökemi', '#2e9e5b', 'kemi'),
    '05-vatten':     ('Rep. Vatten och organisk kemi', '#178f9e', 'kemi'),
    '06-salter':     ('Salter', '#d4762c', 'kemi'),
    '07-grundkemi':  ('Grundkemi (åk 7)', '#5a6b7b', ('kemi', 'kemi7', 'kemi8')),
    'b1-genetik':    ('Genetik', '#7a4fc0', 'bio'),
    'b2-evolution':  ('Evolution', '#2f8f5b', 'bio'),
    'b3-ekologi':    ('Ekologi', '#5b9a2a', ('bio', 'bio8')),
    'b4-manniskokroppen': ('Människokroppen', '#c2455a', 'bio'),
    'b8-manniskokroppen': ('Människokroppen', '#c2455a', 'bio8'),
    'k7-reaktioner': ('Kemiska reaktioner', '#7b3fb5', 'kemi7'),
    'k8-reaktioner': ('Kemiska reaktioner', '#7b3fb5', 'kemi8'),
    'k8-organisk':   ('Organisk kemi', '#3a8a4a', 'kemi8'),
    'b7-evolution':  ('Evolution', '#2f8f5b', 'bio7'),
    'b7-ekologi':    ('Ekologi', '#5b9a2a', 'bio7'),
    'o1-optik':      ('Optik', '#1f7a8c', 'fys8'),
    'o2-akustik':    ('Akustik', '#b0428f', 'fys8'),
    'f1-mekanik':    ('Mekanik – kraft och rörelse', '#d0682a', ('fys', 'fys8')),
    'f2-tryck':      ('Tryck', '#2a8ab0', ('fys', 'fys8')),
    'f3-varme':      ('Värme', '#c0392b', ('fys', 'fys8')),
    'f4-elektromagnetism': ('Elektromagnetism', '#6b3fb5', 'fys'),
    'f5-elektromagnetism': ('Elektromagnetism', '#6b3fb5', ('fys8', 'fys9')),
    'p2-atomfysik':  ('Atomfysik', '#b8452e', 'fys9'),
    'p3-energi':     ('Kraft, rörelse och energi', '#d0682a', 'fys9'),
    'p4-universum':  ('Universum', '#24307a', 'fys9'),
    't1-teknik':     ('Design och teknikutveckling', '#2f6f6a', 'tek7'),
    't2-hallfasthet': ('Hållfasthet', '#8a5a2b', 'tek7'),
    't3-internet':   ('Internet och digital teknik', '#2a6f97', 'tek7'),
    't4-styrning':   ('Styrning och reglering', '#6a4c93', 'tek7'),
}
SUBJ = {'kemi': ('9C Kemi', '9C – Kemi', 'index.html'),
        'bio':  ('9C Biologi', '9C – Biologi', 'biologi.html'),
        'fys9': ('9C Fysik', '9C – Fysik', 'fysik9c.html'),
        'fys':  ('7B Fysik', '7B – Fysik', 'fysik.html'),
        'bio7': ('7B Biologi', '7B – Biologi', 'biologi7b.html'),
        'kemi7': ('7B Kemi', '7B – Kemi', 'kemi7b.html'),
        'tek7': ('7B Teknik', '7B – Teknik', 'teknik7b.html'),
        'kemi8': ('8D Kemi', '8D – Kemi', 'kemi8d.html'),
        'bio8': ('8D Biologi', '8D – Biologi', 'biologi8d.html'),
        'fys8': ('8D Fysik', '8D – Fysik', 'fysik8d.html')}
# Sidor som ska ligga först i ett avsnitt (i denna ordning), övriga sorteras på filnamn
PAGE_FIRST = {'07-grundkemi': ['00-det-har-ska-du-kunna.md', '07-laxforhor-grundkemi.md', '00-kemisakerhet.md']}

CLASS = {'kemi': '9C', 'bio': '9C', 'fys9': '9C', 'fys': '7B', 'bio7': '7B', 'kemi7': '7B', 'tek7': '7B', 'kemi8': '8D', 'bio8': '8D', 'fys8': '8D'}
SITE = '9C – Kemi'
import hashlib as _h
CSS_V = _h.md5(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'style.css'), 'rb').read()).hexdigest()[:8]

# Interaktiva läxförhör (biologi-lgc): <!--LAX ämne1 ämne2-->
LAX_CARDS = {
    'elektronskal9': ('⚛️', 'Atom och elektronskal', True),
    'periodiska9': ('⚛️', 'Periodiska systemet åk 7–9', False),
    'salter9': ('🧂', 'Salter och kemisk bindning åk 9', True),
    'genetik': ('🧬', 'Genetik åk 9', False),
    'biologi9': ('🔬', 'Biologi åk 9 – blandade frågor', False),
    'evolution': ('🦋', 'Evolution åk 9', True),
    'evolution7': ('🦎', 'Evolution åk 7', False),
    'ekologi7': ('🌳', 'Ekologi', False),
    'manniska8': ('🫀', 'Människokroppen', False),
    'resonera9': ('🧠', 'Resonera åk 9', True),
    'planera9': ('🧪', 'Planera undersökningar åk 9', False),
    'biologi7': ('🌿', 'Prov biologi åk 7 – övning', False),
    'biologi8': ('🩺', 'Prov biologi åk 8 – övning', False),
    'kraft7': ('🚀', 'Kraft och rörelse åk 7', False),
    'tryck7': ('🌊', 'Tryck åk 7', False),
    'varme7': ('🔥', 'Värme åk 7', False),
    'grundkemi7': ('🧪', 'Grundkemi åk 7', False),
    'sakerhet7': ('🥽', 'Kemisäkerhet', False),
    'el7': ('⚡', 'Elektricitet och elektromagnetism', False),
}
def lax_block(topics):
    cards = ''.join(
        f'<div class="lax-card" data-topic="{t}"{" data-ordered=\"true\"" if LAX_CARDS[t][2] else ""}>'
        f'<div class="lax-icon">{LAX_CARDS[t][0]}</div><div class="lax-name">{LAX_CARDS[t][1]}</div><div class="lax-status">Kommer snart</div></div>'
        for t in topics)
    return ('<link rel="stylesheet" href="../assets/bio-lax.css">\n<div class="bio-lax">\n'
            '<aside id="lax-pt" class="pt-box" hidden aria-label="Periodiska systemet"></aside>\n'
            '<div class="section-header"><div class="section-label-tag">Läxförhör</div><div class="section-desc">Klicka på ett kort för att starta. Svara, få ditt svar bedömt, be om tips och ställ följdfrågor.</div></div>\n'
            f'<div class="lax-grid">{cards}</div>\n'
            '<div id="lax-panel" style="display:none;margin-top:20px">\n<div class="scorebar">\n'
            '<div class="score-info"><span>Fråga <strong id="lax-q-num">0</strong></span><span>Rätt: <strong id="lax-score">0</strong><span class="muted"> / </span><strong id="lax-max">0</strong></span></div>\n'
            '<div class="pips" id="lax-pips"></div>\n'
            '<button class="btn-ghost" id="lax-pt-btn" hidden onclick="Lax.togglePT()">🧪 Periodiska systemet och joner</button>\n'
            '<button class="btn-ghost" onclick="closeLax()">✕ Stäng</button>\n</div>\n'
            '<div class="q-card" id="lax-q-card">\n<div class="q-meta"><span class="q-type-tag" id="lax-type-tag"></span><span class="q-area-tag" id="lax-area-tag"></span></div>\n'
            '<div class="q-text" id="lax-q-text"></div>\n<div id="lax-q-body"></div>\n'
            '<div class="feedback-box" id="lax-feedback" style="display:none"></div>\n<div class="q-actions" id="lax-actions"></div>\n</div>\n</div>\n</div>\n'
            '<script src="../assets/bio-lax-data.js"></script>\n<script src="../assets/bio-lax.js"></script>')


# Interaktiva kemi-appar (biologi-lgc apps/): <!--APP namn1 namn2-->
APP_CARDS = {
    'periodiska': ('🧪', 'Periodiska systemet', 'Utforska + övning'),
    'jonbildning': ('🧂', 'Jonbildning', 'Jonföreningar'),
    'molekyl': ('🔗', 'Molekylbyggaren', 'Molekyler'),
    'organisk': ('🧴', 'Alkoholer, syror och estrar', 'Strukturformler'),
}
def app_block(names):
    cards = ''.join(
        f'<div class="lax-card ready app-card" data-app="../assets/appar/kemi/{n}.html" data-title="{APP_CARDS[n][1]}">'
        f'<div class="lax-icon">{APP_CARDS[n][0]}</div><div class="lax-name">{APP_CARDS[n][1]}</div><div class="lax-status">{APP_CARDS[n][2]}</div></div>'
        for n in names)
    return ('<link rel="stylesheet" href="../assets/bio-lax.css">\n<div class="bio-lax app-block">\n'
            '<div class="section-header"><div class="section-label-tag">Interaktiva övningar</div><div class="section-desc">Klicka på ett kort för att öppna övningen.</div></div>\n'
            f'<div class="lax-grid">{cards}</div>\n'
            '<div class="app-panel" style="display:none;margin-top:20px"><div class="scorebar"><div class="score-info"><span class="app-title"></span></div><div class="pips"></div>'
            '<button class="btn-ghost app-close">✕ Stäng</button></div>'
            '<iframe class="app-frame" title="Interaktiv övning" style="width:100%;height:760px;border:1px solid var(--border);border-radius:10px;background:#0b0f1a"></iframe></div>\n</div>\n'
            '<script>document.querySelectorAll(".app-block").forEach(function(bl){var p=bl.querySelector(".app-panel"),f=bl.querySelector(".app-frame");'
            'bl.querySelectorAll(".app-card").forEach(function(c){c.addEventListener("click",function(){bl.querySelectorAll(".app-card").forEach(function(x){x.classList.remove("active")});'
            'c.classList.add("active");bl.querySelector(".app-title").textContent=c.dataset.title;f.src=c.dataset.app;p.style.display="";p.scrollIntoView({behavior:"smooth",block:"start"})})});'
            'bl.querySelector(".app-close").addEventListener("click",function(){p.style.display="none";f.src="about:blank";bl.querySelectorAll(".app-card").forEach(function(x){x.classList.remove("active")})})});</script>')


def read_page(path):
    txt = open(path, encoding='utf-8').read()
    title = os.path.splitext(os.path.basename(path))[0]
    m = re.match(r'^---\n(.*?)\n---\n', txt, re.S)
    if m:
        for line in m.group(1).splitlines():
            if line.startswith('title:'):
                title = line.split(':', 1)[1].strip()
        txt = txt[m.end():]
        for line in m.group(1).splitlines():
            if line.startswith('include:'):
                # Sidan visar samma innehåll som en annan sida (en källa att underhålla)
                extra = txt.strip()
                t2, txt = read_page(os.path.join(os.path.dirname(path), line.split(':', 1)[1].strip()))
                if extra:
                    txt = extra + '\n\n' + txt
                if not any(l.startswith('title:') for l in m.group(1).splitlines()):
                    title = t2
    return title, txt


def collect():
    secs = []
    present = set(os.listdir(SRC))
    for d in SECTIONS:
        if d not in present:
            continue
        pages = []
        first = PAGE_FIRST.get(d, [])
        files = sorted(os.listdir(os.path.join(SRC, d)))
        for f in [x for x in first if x in files] + [x for x in files if x not in first]:
            if f.endswith('.md'):
                title, body = read_page(os.path.join(SRC, d, f))
                pages.append({'file': f[:-3] + '.html', 'title': title, 'body': body})
        secs.append({'dir': d, 'name': SECTIONS[d][0], 'color': SECTIONS[d][1], 'subj': (SECTIONS[d][2],) if isinstance(SECTIONS[d][2], str) else tuple(SECTIONS[d][2]), 'pages': pages})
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
    for f in sorted(os.listdir(d)):
        if os.path.isfile(os.path.join(d,f)): h.update(open(os.path.join(d,f),'rb').read())
    return h.hexdigest()[:8]
ASSET_V=_asset_v()


# AI-läxförhör (AI-bedömning via biologi-lgc) – pausat tills kommunen gett besked.
# Sätt AI_ENABLED = True för att visa dem igen.
AI_ENABLED = False
_LAXEND = r'(?:<!--LAX [\w ]+-->|<div class="bio-lax">.*?bio-lax\.js"></script>)'
def strip_ai(text):
    text = re.sub(r'^#{2,3} [^\n]*AI-(?:läxförhör|bedömning)[^\n]*\n.*?' + _LAXEND + r'\n?', '', text, flags=re.S | re.M)
    text = re.sub(r'(?:<link rel="stylesheet" href="\.\./assets/bio-lax\.css">\n)?' + _LAXEND + r'\n?', '', text, flags=re.S)
    text = re.sub(r'<link rel="stylesheet" href="\.\./assets/bio-lax\.css">\n(?!<div class="bio-lax app-block">)', '', text)
    text = re.sub(r'^- AI-läxförhöret[^\n]*\n', '', text, flags=re.M)
    text = text.replace(' – och med AI-läxförhöret längst ned på den här sidan', '')
    text = text.replace(', som PDF och som AI-läxförhör', ' och som PDF')
    text = re.sub(r' ?[^.\n>]*AI-läxförhör[^.\n]*\.', '', text)
    return text

# YouTube laddas först när eleven klickar (ingen kontakt med Google innan dess).
def yt_facade(m):
    tag = m.group(0)
    src = re.search(r'src="([^"]+)"', tag).group(1)
    title = (re.search(r'title="([^"]*)"', tag) or [None, 'Film'])[1]
    vid = src.split('/embed/')[1].split('?')[0]
    full = src + ('&' if '?' in src else '?') + 'autoplay=1'
    return (f'<button type="button" class="yt-facade" data-src="{full}" data-title="{title}" '
            'onclick="var f=document.createElement(\'iframe\');f.src=this.dataset.src;f.title=this.dataset.title;'
            'f.allow=\'autoplay; encrypted-media; picture-in-picture; fullscreen\';f.allowFullscreen=true;this.replaceWith(f)">'
            f'<span class="yt-play">▶</span><span class="yt-t">{title}</span>'
            '<span class="yt-n">Filmen laddas från YouTube när du klickar.</span></button>')

def _md(text):
    text = re.sub(r'<iframe[^>]*src="https://www\.youtube(?:-nocookie)?\.com/embed/[^"]*"[^>]*>\s*</iframe>', yt_facade, text)
    if not AI_ENABLED:
        text = strip_ai(text)
    text = re.sub(r'<!--LAX ([\w ]+)-->', lambda m: lax_block(m.group(1).split()), text)
    text = re.sub(r'<!--APP ([\w ]+)-->', lambda m: app_block(m.group(1).split()), text)
    text = text.replace('<!--CHECKLIST-->', '<script src="../assets/checklist.js" defer></script>')
    text = re.sub(r'(\.\./assets/[\w.-]+\.(?:js|css))', r'\1?v='+ASSET_V, text)
    text = fix_lists(text)
    text = re.sub(r'<details>', '<details markdown="1">', text)
    text = text.replace('](img/', '](../img/')
    out = markdown.markdown(text, extensions=['tables', 'fenced_code', 'md_in_html', 'sane_lists', 'attr_list', 'toc'],
                           extension_configs={'toc': {'slugify': slugify_unicode, 'toc_depth': '2-3'}})
    # öppna externa länkar i ny flik
    out = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', out)
    # bilder: lat inladdning
    out = out.replace('<img ', '<img loading="lazy" ')
    return out


CSS = open(os.path.join(ROOT, 'style.css'), encoding='utf-8').read() if os.path.exists(os.path.join(ROOT, 'style.css')) else ''



def md(text):
    # PDF:er (häften, läxförhör m.m.) öppnas alltid i en ny flik
    return re.sub(r'<a href="([^"]+\.pdf)"(?![^>]*target=)', r'<a href="\1" target="_blank" rel="noopener"', _md(text))

def secname(n):
    m = re.match(r'^(\d+\) )?(.*?)( \(åk 7\))?$', n)
    pre, mid, suf = m.group(1), m.group(2), m.group(3)
    return ((f'<span class="sec-nr">{html.escape(pre)}</span>' if pre else '') + html.escape(mid)
            + (f'<span class="sec-ak">{html.escape(suf)}</span>' if suf else ''))


def nav(secs, cur_dir=None, cur_file=None, prefix='../'):
    h = ['<nav class="side">' + switcher(prefix)]
    for s in secs:
        open_ = ' open' if s['dir'] == cur_dir else ''
        h.append(f'<details class="sec d-{s["dir"]} {" ".join("s-" + x for x in s["subj"])}"{open_} style="--c:{s["color"]}"><summary>{secname(s["name"])}</summary><ul>')
        for p in s['pages']:
            cls = ' class="cur"' if (s['dir'] == cur_dir and p['file'] == cur_file) else ''
            h.append(f'<li><a{cls} href="{prefix}{s["dir"]}/{p["file"]}">{html.escape(p["title"])}</a></li>')
        h.append('</ul></details>')
    h.append('</nav>')
    return '\n'.join(h)


GDOC = {'9c': '15_p3YJuE0l3JgbvDV8FfJShbpZaT8sVBn991QiZHCRk', '7b': '1-owHbvti5SEdagilTAKOEfTmyKWYBUKuYnvO0LdX4sg', '8d': '1L4POEX1nw9LEqEH5ey53vhDYvE4XkmJkuYrceq1INcA'}
def gdoc_a(k):
    return f' · <a class="gdoc-mini" href="https://docs.google.com/document/d/{GDOC[k]}/edit" target="_blank" rel="noopener">Planeringen i Google Docs</a>'


def switcher(prefix):
    h = '<div class="subj-switch" role="tablist" aria-label="Välj ämne">'
    for k, (label, _, fname) in SUBJ.items():
        h += (f'<a class="sw-{k}" href="{prefix}{fname}" '
              f'onclick="try{{localStorage.setItem(\'no9c-subj\',\'{k}\')}}catch(e){{}}">{label}</a>')
    return h + '</div>'


def page(title, body, navhtml, prefix='../', color='#2b7bb9', crumbs='', subj=('kemi',)):
    if isinstance(subj, str):
        subj = (subj,)
    if len(subj) == 1:
        site = SUBJ[subj[0]][1]
        js = f"try{{localStorage.setItem('no9c-subj','{subj[0]}')}}catch(e){{}}"
        attr = f' data-subj="{subj[0]}"'
    else:  # sida som delas av flera ämnen: visa menyn för det ämne man senast valde
        site = CLASS[subj[0]] + ' – NO' if len({CLASS[x] for x in subj}) == 1 else 'NO'
        allowed = ",".join("'" + x + "'" for x in subj)
        js = (f"var a=[{allowed}],s=a[0];try{{var t=localStorage.getItem('no9c-subj');if(a.indexOf(t)>=0)s=t}}catch(e){{}};"
              "document.documentElement.setAttribute('data-subj',s)")
        attr = ''
    klass = CLASS[subj[0]] if len({CLASS[x] for x in subj}) == 1 else None
    return f'''<!DOCTYPE html>
<html lang="sv"{attr}><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title) if title == site else html.escape(title) + " – " + site}</title>
<link rel="stylesheet" href="{prefix}style.css?v={CSS_V}">
<link rel="icon" href="{prefix}img/favicon.svg">
<script>{js}</script>
<script src="{prefix}assets/lasupp.js?v={ASSET_V}" defer></script>
<script>document.documentElement.classList.add('pub-wait');setTimeout(function(){{document.documentElement.classList.remove('pub-wait')}},1500)</script>
<script src="{prefix}assets/pub.js?v={ASSET_V}" defer></script>
</head><body style="--c:{color}">
<header class="top"><button class="menu" onclick="document.body.classList.toggle('navopen')" aria-label="Meny">☰</button>{switcher(prefix)}</header>
<div class="wrap">{navhtml}
<main>{crumbs}<h1>{html.escape(title)}</h1>
{body}
</main></div>
<script>(function(){{try{{var q=location.search;if(/[?&]redigera=av/.test(q))localStorage.removeItem("no9c-edit");else if(/[?&]redigera\\b/.test(q))localStorage.setItem("no9c-edit","1");if(localStorage.getItem("no9c-edit")==="1")document.querySelectorAll(".edit-btn,.gdoc-link").forEach(function(e){{e.hidden=false}})}}catch(e){{}}}})()</script>
<footer>Egen sammanställning{' för ' + klass if klass else ''}, läsåret 2026/27. Läroboksmaterial, nationella prov och förlagens arbetsblad publiceras inte här.<br><b>Bilder och animeringar är genererade med AI om inget annat anges.</b> Inga cookies – <a href="{prefix}om-webbplatsen.html">om webbplatsen och vad som sparas</a>.</footer>
</body></html>'''


def build():
    secs = collect()
    # docs/data/veckoplanering.html uppdateras dagligen direkt på GitHub (från OneNote) – behåll den
    keep = {}
    for fn in ('veckoplanering.html', 'veckoplanering-7b.html', 'veckoplanering-8d.html', 'pub.json'):
        vp = os.path.join(OUT, 'data', fn)
        if os.path.exists(vp):
            keep[fn] = open(vp, encoding='utf-8').read()
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(ROOT, 'img'), os.path.join(OUT, 'img'))
    if os.path.isdir(os.path.join(ROOT, 'pdf')):
        shutil.copytree(os.path.join(ROOT, 'pdf'), os.path.join(OUT, 'pdf'))
    shutil.copy(os.path.join(ROOT, 'style.css'), os.path.join(OUT, 'style.css'))
    shutil.copytree(os.path.join(ROOT, 'assets'), os.path.join(OUT, 'assets'))
    os.makedirs(os.path.join(OUT, 'data'), exist_ok=True)
    for k, v in keep.items():
        open(os.path.join(OUT, 'data', k), 'w', encoding='utf-8').write(v)
    # data/pub.json: dolda sidor/avsnitt (skrivs av GitHub-flödet Publicering från lärarens val)
    if 'pub.json' not in keep:
        open(os.path.join(OUT, 'data', 'pub.json'), 'w', encoding='utf-8').write('{"hidden": []}\n')
    import json as _json
    def heads(body):
        return [[slugify_unicode(re.sub(r'[*_`]', '', h).strip(), '-'), re.sub(r'[*_`]', '', h).strip()]
                for h in re.findall(r'^#{2,3} +(.+?)\s*$', body if AI_ENABLED else strip_ai(body), re.M)]
    _json.dump([{'dir': s['dir'], 'file': p['file'], 'title': p['title'], 'subj': list(s['subj']), 'h': heads(p['body'])} for s in secs for p in s['pages']],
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
            src = p['file'][:-5] + '.md'
            body += (f'<a class="edit-btn" hidden href="https://github.com/ludoviccoppel-png/no-9c/edit/main/content/{s["dir"]}/{src}" '
                     'target="_blank" rel="noopener">✏️ Redigera sidan</a>')
            crumbs = f'<div class="crumb"><a href="index.html">{secname(s["name"])}</a></div>'
            open(os.path.join(OUT, s['dir'], p['file']), 'w', encoding='utf-8').write(
                page(p['title'], body, nav(secs, s['dir'], p['file']), color=s['color'], crumbs=crumbs, subj=s['subj']))
        # avsnittets startsida
        lis = ''.join(f'<li><a href="{p["file"]}">{html.escape(p["title"])}</a></li>' for p in s['pages'])
        open(os.path.join(OUT, s['dir'], 'index.html'), 'w', encoding='utf-8').write(
            page(s['name'], f'<ol class="toc">{lis}</ol>', nav(secs, s['dir']), color=s['color'], subj=s['subj']))
    # startsidor: index.html (kemi) och biologi.html (biologi)
    for subj, (label, site, fname) in SUBJ.items():
        cards = ''
        for s in (sorted(secs, key=lambda x: {'07-grundkemi': 1, 'k7-reaktioner': 2, '03-syror': 3}.get(x['dir'], 0)) if subj == 'kemi7' else sorted(secs, key=lambda x: x['dir'] == '07-grundkemi') if subj == 'kemi8' else secs):
            if subj not in s['subj']:
                continue
            lis = ''.join(f'<li><a href="{s["dir"]}/{p["file"]}">{html.escape(p["title"])}</a></li>' for p in s['pages'])
            cards += f'<section class="card" style="--c:{s["color"]}"><h2><a href="{s["dir"]}/index.html">{secname(s["name"])}</a></h2><ul>{lis}</ul></section>'
        amne = {'kemi': 'kemiavsnitten', 'bio': 'biologiavsnitten', 'fys': 'fysikavsnitten', 'kemi8': 'kemiavsnitten', 'bio7': 'biologiavsnitten', 'bio8': 'biologiavsnitten', 'kemi7': 'kemiavsnitten', 'tek7': 'teknikavsnitten', 'fys9': 'fysikavsnitten', 'fys8': 'fysikavsnitten'}[subj]
        if subj == 'kemi8':
            intro = ('<p class="lead">Här finns kemiavsnitten från 8D:s digitala anteckningsbok i OneNote, samlade som en webbplats. '
                     'Välj ett avsnitt nedan eller i menyn. Byt ämne/klass uppe till vänster. '
                     'Avsnittet om periodiska systemet och RESONERA/UNDERSÖKA är samma som för 9C.</p>'
                     '<p class="note">Filmerna från SLI och Begreppa kräver inloggning via skolan.</p>'
                     '<div class="week-box"><div class="veckoplanering" data-prefix="./" data-mode="week" data-src="data/veckoplanering-8d.html" data-book="8d">Laddar veckans planering …</div>'
                     '<a href="k8-planering/01-veckoplanering.html">Hela veckoplaneringen →</a>' + gdoc_a('8d') + '</div>'
                     '<script src="assets/planering.js?v=' + ASSET_V + '"></script>')
        elif subj == 'fys8':
            intro = ('<p class="lead">Här finns fysikavsnitten för 8D: optik och akustik. '
                     'Längre ner finns åk 7-avsnitten Mekanik, Tryck och Värme som repetition – de är samma som för 7B. '
                     'Byt ämne/klass uppe till vänster. Planering, RESONERA och UNDERSÖKA är gemensamma med 8D:s kemi och biologi.</p>'
                     '<p class="note">Filmerna från Begreppa och Studi kräver inloggning via skolan.</p>'
                     '<div class="week-box"><div class="veckoplanering" data-prefix="./" data-mode="week" data-src="data/veckoplanering-8d.html" data-book="8d">Laddar veckans planering …</div>'
                     '<a href="k8-planering/01-veckoplanering.html">Hela veckoplaneringen →</a>' + gdoc_a('8d') + '</div>'
                     '<script src="assets/planering.js?v=' + ASSET_V + '"></script>')
        elif subj == 'fys9':
            intro = ('<p class="lead">Här finns fysikavsnitten för 9C: elektromagnetism, atomfysik, kraft–rörelse–energi och universum. '
                     'Välj ett avsnitt nedan eller i menyn. Byt ämne/klass uppe till vänster. '
                     'Planering, RESONERA och UNDERSÖKA är gemensamma med kemi och biologi. Avsnittet om elektromagnetism är samma som för 7B.</p>'
                     '<p class="note">Filmerna från Begreppa kräver inloggning via skolan.</p>'
                     '<div class="week-box"><div class="veckoplanering" data-prefix="./" data-mode="week">Laddar veckans planering …</div>'
                     '<a href="0-planering/01-veckoplanering.html">Hela veckoplaneringen →</a>' + gdoc_a('9c') + '</div>'
                     '<script src="assets/planering.js?v=' + ASSET_V + '"></script>')
        elif subj == 'tek7':
            intro = ('<p class="lead">Här finns teknikavsnitten för 7B. '
                     'Välj ett avsnitt nedan eller i menyn. Byt ämne/klass uppe till vänster. '
                     'Planeringen är gemensam med de andra NO-ämnena i klassen.</p>'
                     '<p class="note">Uppgifterna på NE.se kräver inloggning via skolan.</p>'
                     '<div class="week-box"><div class="veckoplanering" data-prefix="./" data-mode="week" data-src="data/veckoplanering-7b.html" data-book="7b">Laddar veckans planering …</div>'
                     '<a href="f00-planering/01-veckoplanering.html">Hela veckoplaneringen →</a>' + gdoc_a('7b') + '</div>'
                     '<script src="assets/planering.js?v=' + ASSET_V + '"></script>')
        elif subj in ('bio7', 'bio8', 'kemi7', 'tek7'):
            kl, src, book, plan = ('7B', 'veckoplanering-7b.html', '7b', 'f00-planering') if subj in ('bio7', 'kemi7', 'tek7') else ('8D', 'veckoplanering-8d.html', '8d', 'k8-planering')
            intro = (f'<p class="lead">Här finns {amne} från {kl}:s digitala anteckningsbok i OneNote, samlade som en webbplats. '
                     'Välj ett avsnitt nedan eller i menyn. Byt ämne/klass uppe till vänster. '
                     'Planering, RESONERA och UNDERSÖKA är gemensamma med de andra NO-ämnena i klassen.</p>'
                     '<p class="note">Filmerna från Begreppa och SLI kräver inloggning via skolan.</p>'
                     f'<div class="week-box"><div class="veckoplanering" data-prefix="./" data-mode="week" data-src="data/{src}" data-book="{book}">Laddar veckans planering …</div>'
                     f'<a href="{plan}/01-veckoplanering.html">Hela veckoplaneringen →</a>' + gdoc_a(book) + f'</div>'
                     '<script src="assets/planering.js?v=' + ASSET_V + '"></script>')
        elif subj == 'fys':
            intro = ('<p class="lead">Här finns fysikavsnitten från 7B:s digitala anteckningsbok i OneNote, samlade som en webbplats. '
                     'Välj ett avsnitt nedan eller i menyn. Byt ämne/klass uppe till vänster.</p>'
                     '<p class="note">Filmerna från Begreppa kräver inloggning via skolan.</p>'
                     '<div class="week-box"><div class="veckoplanering" data-prefix="./" data-mode="week" data-src="data/veckoplanering-7b.html" data-book="7b">Laddar veckans planering …</div>'
                     '<a href="f00-planering/01-veckoplanering.html">Hela veckoplaneringen →</a>' + gdoc_a('7b') + '</div>'
                     '<script src="assets/planering.js?v=' + ASSET_V + '"></script>')
        else:
            intro = (f'<p class="lead">Här finns {amne} från klassens digitala anteckningsbok i OneNote, samlade som en webbplats. '
                     'Välj ett avsnitt nedan eller i menyn. Byt ämne uppe till vänster. '
                     'Planering, RESONERA och UNDERSÖKA är gemensamma för kemi och biologi.</p>'
                     '<p class="note">Filmerna från SLI och Begreppa kräver inloggning via skolan.</p>'
                     '<div class="week-box"><div class="veckoplanering" data-prefix="./" data-mode="week">Laddar veckans planering …</div>'
                     '<a href="0-planering/01-veckoplanering.html">Hela veckoplaneringen →</a>' + gdoc_a('9c') + '</div>'
                     '<script src="assets/planering.js?v=' + ASSET_V + '"></script>')
        open(os.path.join(OUT, fname), 'w', encoding='utf-8').write(
            page(site, intro + f'<div class="cards">{cards}</div>', nav(secs, prefix=''), prefix='', subj=subj).replace('<h1>', '<h1 class="hero">'))
    om = open(os.path.join(ROOT, 'om.md'), encoding='utf-8').read()
    open(os.path.join(OUT, 'om-webbplatsen.html'), 'w', encoding='utf-8').write(
        page('Om webbplatsen', md(om), nav(secs, prefix=''), prefix='', subj=tuple(SUBJ)))
    total = sum(len(s['pages']) for s in secs)
    print(f'Byggt: {total} sidor i {len(secs)} avsnitt -> {OUT}')


if __name__ == '__main__':
    build()
