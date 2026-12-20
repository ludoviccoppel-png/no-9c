from playwright.sync_api import sync_playwright
svg=open('/home/claude/site/img/kemi_brannare.svg').read()
L=lambda n=1:'<div class="l"></div>'*n
CSS="body{font:11pt/1.45 Arial,sans-serif;margin:0}h1{font-size:20pt;margin:0}h2{font-size:13pt;background:#fff1dc;border-left:6px solid #e67e22;padding:4px 8px;margin:1em 0 .5em;break-after:avoid}.l{border-bottom:1px solid #aaa;height:1.6em}.q{break-inside:avoid}table{border-collapse:collapse;width:100%}td,th{border:1px solid #888;padding:5px 7px;vertical-align:top}th{background:#f2f2f2;text-align:left}td.c{width:60px;text-align:center}.kort{border:3px solid #e67e22;border-radius:12px;padding:12px 16px;margin-top:18px;break-inside:avoid}"
steg=['Sätter upp långt hår och tar bort löst hängande kläder och smycken','Kontrollerar att bänken är ren och fri från brännbart material','Ställer brännaren på en värmetålig yta och håller den vid foten','Vrider kragen så att lufthålen är nästan stängda','Tänder tändstickan, håller den ovanför öppningen och öppnar sedan gasventilen','Släcker tändstickan och visar en gul säkerhetslåga','Ställer in en blå arbetslåga med kragen och lagom storlek med gasventilen','Lämnar inte brännaren utan uppsikt','Stänger gasventilen helt och kontrollerar att ingen låga finns kvar','Låter brännaren svalna innan den ställs undan']
h=f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<h1>Brännarkörkort 🔥</h1><p>Namn: ______________________________ &nbsp; Klass: ________</p>
<p>För att få använda gasbrännaren själv behöver du kunna hur den fungerar, vilka risker som finns, hur du hanterar den och vad du gör om något börjar brinna.</p>
<div style="text-align:center">{svg.replace('<svg ','<svg width="430" ',1)}</div>
<h2>Del 1 – Teori</h2>
{''.join(f'<div class="q"><p>{i}. {t}</p>{L(n)}</div>' for i,(t,n) in enumerate([
('Vilken brandskyddsutrustning finns i vårt klassrum, och var finns den?',2),
('Hur används brandfilten och brandsläckaren – och vem får använda dem?',2),
('Var finns nödutgångarna och brandvarnarna?',1),
('Vilka risker finns när man använder en gasbrännare? Ge minst tre exempel.',3),
('Vad är skillnaden mellan den gula och den blå lågan? När använder man vilken?',2),
('Vad gör du om det börjar brinna, eller vid en annan nödsituation?',3)],1))}
<h2>Del 2 – Praktiskt prov</h2><p>Visa läraren alla steg. Läraren bockar av.</p>
<table><tr><th>Steg</th><th>Godkänt</th></tr>{''.join(f'<tr><td>{i}. {s}</td><td class="c">☐</td></tr>' for i,s in enumerate(steg,1))}</table>
<div class="kort"><b style="font-size:14pt">BRÄNNARKÖRKORT</b><br><br>Namn: ______________________________ &nbsp; Klass: ________<br><br>
har visat att hen kan hantera gasbrännaren säkert och får använda den på laborationer.<br><br>
Datum: ______________ &nbsp;&nbsp; Lärarens underskrift: ______________________________</div>
</body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.set_content(h)
    pg.pdf(path='/home/claude/site/pdf/brannarkorkort.pdf',format='A4',margin={'top':'15mm','bottom':'15mm','left':'17mm','right':'17mm'},display_header_footer=True,header_template='<span></span>',footer_template='<div style="font-size:8pt;width:100%;text-align:center"><span class="pageNumber"></span>/<span class="totalPages"></span></div>')
    b.close()
