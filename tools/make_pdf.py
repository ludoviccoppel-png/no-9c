# Skapar PDF:er av läxsidorna (kör efter build.py; kör sedan build.py igen så kopieras pdf/ till docs/).
import http.server, threading, functools, os
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = {
    # egen PDF från läraren:     '02-reaktioner/03-laxa-reaktionsformler.html': 'laxa-reaktionsformler',
    '02-reaktioner/04-laxa-periodiska-reaktioner.html': 'laxa-periodiska-systemet-och-reaktioner',
    '01-periodiska/01-laxforhor.html': 'laxforhor-periodiska-systemet',
    '06-salter/01-laxforhor.html': 'laxforhor-salter',
}
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8790), functools.partial(Q, directory=os.path.join(ROOT, 'docs')))
threading.Thread(target=srv.serve_forever, daemon=True).start()
os.makedirs(os.path.join(ROOT, 'pdf'), exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    for page, slug in PAGES.items():
        pg.goto('http://127.0.0.1:8790/' + page); pg.wait_for_timeout(600)
        pg.emulate_media(media='print')
        pg.pdf(path=os.path.join(ROOT, 'pdf', slug + '.pdf'), format='A4', print_background=True,
               margin={'top': '15mm', 'bottom': '15mm', 'left': '14mm', 'right': '14mm'},
               display_header_footer=True, header_template='<span></span>',
               footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#888">KA 9C Kemi – sida <span class="pageNumber"></span> av <span class="totalPages"></span></div>')
        print(slug, 'ok')
    b.close()
srv.shutdown()
