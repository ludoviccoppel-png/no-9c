"""python3 pdf.py q2.py 'Rubrik' 'filnamn-bas'  -> elev-PDF, facit-PDF och text för exam.net"""
import sys
ns={}; exec(open(sys.argv[1]).read(),ns); Q=ns['Q']; TIT=sys.argv[2]; BASE=sys.argv[3]
CSS="body{font:11pt/1.45 Arial,sans-serif;margin:0;color:#1d2733}h1{font-size:17pt;margin:0 0 .2em}.q{break-inside:avoid;margin:0 0 1em}.q p{margin:.2em 0}.o{margin:.15em 0 .15em 1.2em}.box{display:inline-block;width:11px;height:11px;border:1.3px solid #333;margin-right:7px;vertical-align:-1px}.ok{color:#17824a;font-weight:bold}.ex{color:#1a5e9a;margin:.3em 0 0 1.2em;font-size:10pt}"
def qt(q): return q if q.endswith('?') else q+'. Vilka påståenden stämmer?'
def doc(facit):
    h=f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body><h1>{'Facit – ' if facit else ''}{TIT}</h1><p>Fysik 7B. <b>Det kan finnas flera rätta påståenden i varje fråga.</b> Markera alla som stämmer.</p>"
    if not facit: h+="<p>Namn: ______________________________</p>"
    for i,(q,opts,ans,ex) in enumerate(Q,1):
        h+=f"<div class='q'><p><b>{i}. {qt(q)}</b></p>"
        for j,o in enumerate(opts):
            L='ABCDE'[j]; ok=facit and L in ans
            h+=f"<div class='o'><span class='box'></span>{L}. <span class='{'ok' if ok else ''}'>{o}{' ✓' if ok else ''}</span></div>"
        if facit: h+=f"<div class='ex'>Rätt: {', '.join(ans)}. {ex}</div>"
        h+="</div>"
    return h+"</body></html>"
t=[f"{TIT} (flera rätt möjliga)\n"]
for i,(q,opts,ans,ex) in enumerate(Q,1):
    t.append(f"{i}. {qt(q)}"); t+= [f"   {'ABCDE'[j]}. {o}" for j,o in enumerate(opts)]; t.append(f"   Rätt: {', '.join(ans)}\n")
open(f'/home/claude/out/{BASE} facit text.txt','w').write("\n".join(t))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    for f,n in [(False,f'{BASE}.pdf'),(True,f'{BASE} facit.pdf')]:
        pg.set_content(doc(f)); pg.pdf(path='/home/claude/out/'+n,format='A4',margin={'top':'15mm','bottom':'15mm','left':'17mm','right':'17mm'},display_header_footer=True,header_template='<span></span>',footer_template="<div style='font-size:8pt;width:100%;text-align:center'><span class='pageNumber'></span>/<span class='totalPages'></span></div>")
    b.close()
