"""Gör om en planering exporterad från Google Docs (HTML) till sajtens tabellformat.

Användning: python3 tools/gdoc_to_table.py export.html > docs/data/veckoplanering-8d.html
Resultat: första raden <!-- uppdaterad: ... -->, sedan <table> med <tr>/<td>, <b>, <a>,
<span class="red"> och data-bg="rgb(r, g, b)" – samma format som assets/planering.js läser.
"""
import sys, re, html, datetime
from urllib.parse import urlparse, parse_qs
from bs4 import BeautifulSoup, NavigableString

def style(tag):
    return dict(
        (k.strip().lower(), v.strip()) for k, v in
        (p.split(':', 1) for p in (tag.get('style') or '').split(';') if ':' in p))

def rgb(c):
    c = c.strip().lower()
    m = re.fullmatch(r'#([0-9a-f]{6})', c)
    if m:
        h = m.group(1); return f'rgb({int(h[0:2],16)}, {int(h[2:4],16)}, {int(h[4:6],16)})'
    m = re.fullmatch(r'#([0-9a-f]{3})', c)
    if m:
        h = m.group(1); return f'rgb({int(h[0]*2,16)}, {int(h[1]*2,16)}, {int(h[2]*2,16)})'
    m = re.fullmatch(r'rgb\((\d+),\s*(\d+),\s*(\d+)\)', c)
    return f'rgb({m.group(1)}, {m.group(2)}, {m.group(3)})' if m else None

def is_red(c):
    r = rgb(c or '')
    if not r: return False
    a, b, d = map(int, re.findall(r'\d+', r))
    return a >= 150 and b <= 90 and d <= 90

def unwrap_google(url):
    u = urlparse(url)
    if u.netloc.endswith('google.com') and u.path == '/url':
        q = parse_qs(u.query).get('q')
        if q: return q[0]
    return url

def inline(node):
    out = []
    for ch in node.children:
        if isinstance(ch, NavigableString):
            out.append(html.escape(str(ch), quote=False)); continue
        if ch.name == 'br':
            out.append(' <br>'); continue
        inner = inline(ch)
        if ch.name == 'a' and ch.get('href'):
            inner = f'<a href="{html.escape(unwrap_google(ch["href"]))}">{inner}</a>'
        if ch.name == 'span':
            st = style(ch)
            if not inner.strip():
                out.append(inner); continue
            if st.get('font-weight', '400') in ('700', 'bold', '600', '800', '900'):
                inner = f'<b>{inner}</b>'
            if is_red(st.get('color')):
                inner = f'<span class="red">{inner}</span>'
        out.append(inner)
    return ''.join(out).replace('\xa0', ' ')

COUNTERS = {}

def para(p):
    txt = inline(p).strip()
    ol = p.find_parent('ol') if p.name == 'li' else None
    if ol is None or not txt:
        return txt
    # numrerade listor i Google Docs: behåll numreringen (räknas vidare mellan celler som i dokumentet)
    cls = ol.get('class') or []
    key = next((c for c in cls if c.startswith('lst-')), id(ol))
    if 'start' in cls or key not in COUNTERS:
        if ol.get('_started') is None:
            COUNTERS[key] = int(ol.get('start', 1)) - 1
            ol['_started'] = '1'
    COUNTERS[key] += 1
    return f'{COUNTERS[key]}. {txt}'

def cell(td):
    paras = [para(p) for p in td.find_all(['p', 'li'], recursive=True)] or [inline(td).strip()]
    paras = [p for p in paras if p]
    txt = ' <br>'.join(paras)
    txt = re.sub(r'</b><b>', '', txt)
    bg = rgb(style(td).get('background-color', ''))
    if bg in (None, 'rgb(255, 255, 255)'):
        return f'<td>{txt}</td>'
    return f'<td data-bg="{bg}">{txt}</td>'

def main(path):
    soup = BeautifulSoup(open(path, encoding='utf-8').read(), 'html.parser')
    tbl = soup.find('table')
    rows = []
    for tr in tbl.find_all('tr'):
        cells = [cell(td) for td in tr.find_all('td', recursive=False)]
        if not cells: continue
        # veckonummer i första kolumnen visas fetstilt
        c0 = re.sub(r'<[^>]+>', '', cells[0])
        m = re.fullmatch(r'<td( data-bg="[^"]*")?>(\d{1,2})</td>', cells[0].replace('<b>', '').replace('</b>', ''))
        if m and rows:
            cells[0] = f'<td><b>{m.group(2)}</b></td>'
        rows.append('<tr>' + ''.join(cells) + '</tr>')
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1)))
    try:
        from zoneinfo import ZoneInfo
        now = datetime.datetime.now(ZoneInfo('Europe/Stockholm'))
    except Exception:
        pass
    sys.stdout.write(f'<!-- uppdaterad: {now:%Y-%m-%d %H:%M} -->\n<table>\n' + '\n'.join(rows) + '\n</table>\n')

if __name__ == '__main__':
    main(sys.argv[1])
