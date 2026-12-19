from playwright.sync_api import sync_playwright
S='/home/claude/site/'
J=[('b7-oversikt/06-provet-med-svar','prov-biologi-ak7','Prov biologi åk 7 – Ekologi och evolution'),
   ('b7-oversikt/07-omprovet-med-svar','omprov-biologi-ak7','Omprov biologi åk 7 – Ekologi och evolution'),
   ('b8-oversikt/06-provet-med-svar','prov-biologi-ak8','Prov biologi åk 8 – Människokroppen'),
   ('b8-oversikt/07-omprovet-med-svar','omprov-biologi-ak8','Omprov biologi åk 8 – Människokroppen'),
   ('b0-oversikt/05-provet-med-svar','prov-biologi-ak9','Prov biologi åk 9 – Genetik, evolution och människokroppen'),
   ('b0-oversikt/06-omprovet-med-svar','omprov-biologi-ak9','Omprov biologi åk 9 – Genetik, evolution och människokroppen')]
JS='''t=>{
const m=document.querySelector('main')||document.body;
m.querySelectorAll('details').forEach(d=>{const s=d.querySelector('summary');
 if(s&&/bedömning/i.test(s.textContent)){const b=document.createElement('div');b.className='svar';d.replaceWith(b)} else d.remove()});
m.querySelectorAll('.hint,.bok-rad,.lu-btn,button,.lax-card,.bio-lax').forEach(e=>e.remove());
// remove intro until first h2
let n=m.querySelector('h1')||m.firstElementChild; let h2=m.querySelector('h2');
const keep=[...m.children]; let cut=false; const intro=document.createElement('div');
intro.innerHTML='<p>Namn: ______________________________ &nbsp; Klass: ________</p><p><b>Del A (12 poäng):</b> Flervalsfrågor. Varje fråga har ett eller flera påståenden som stämmer. Kryssa i alla påståenden som du tycker stämmer.<br><b>Del B (17 poäng):</b> Öppna frågor. Svara med hela meningar och använd biologiska begrepp.</p>';
for(const c of keep){ if(c===h2) break; if(!c.matches('h1')) c.remove(); }
const h1=m.querySelector('h1'); if(h1){h1.textContent=t; h1.after(intro)} 
m.querySelectorAll('a').forEach(a=>{const s=document.createElement('span');s.innerHTML=a.innerHTML;a.replaceWith(s)});
document.body.innerHTML=''; document.body.appendChild(m);
const st=document.createElement('style');st.textContent=`body{font:11pt/1.4 Arial,sans-serif;color:#000;margin:0}main{max-width:none;padding:0;box-shadow:none}
h1{font-size:17pt;color:#000;margin:0 0 .3em}h2{font-size:13pt;border-bottom:1px solid #999;page-break-after:avoid}h2 button{display:none}
li{list-style:none} ul{padding-left:1em} ul li:before{content:"☐  ";font-size:12pt}
.svar{height:7em;border:1px solid #bbb;border-radius:4px;margin:.3em 0 1em}
p,ul,table,.svar{break-inside:avoid} p:has(> strong:only-child),h3,p:has(+ .svar){break-after:avoid} table{border-collapse:collapse;font-size:10pt} td,th{border:1px solid #888;padding:3px 6px}
img{max-width:60%} .eyebrow,.crumb,.pagenav,footer,nav,.lu-bar{display:none!important}`;
document.head.appendChild(st);}'''
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    pg.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    for src,out,t in J:
        pg.goto(f'file://{S}docs/{src}.html'); pg.wait_for_timeout(300)
        pg.evaluate(JS,t)
        pg.pdf(path=f'{S}pdf/{out}.pdf',format='A4',margin={'top':'18mm','bottom':'18mm','left':'18mm','right':'18mm'},
          display_header_footer=True,header_template='<span></span>',footer_template='<div style="font-size:8pt;width:100%;text-align:center"><span class="pageNumber"></span>/<span class="totalPages"></span></div>')
        print(out)
    b.close()
