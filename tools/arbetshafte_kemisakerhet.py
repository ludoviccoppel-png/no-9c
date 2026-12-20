import re
from playwright.sync_api import sync_playwright
svg=open('/home/claude/site/img/kemi_faropiktogram.svg').read()
# varje piktogram separat utan etikett
groups=re.findall(r'(<g transform="translate\(85,80\)">.*?</g>)<text',svg,re.S)
def pikto(i):
    inner=groups[i]
    return f'<svg viewBox="0 0 170 160" width="110" height="107" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'
L=lambda n=1:'<div class="l"></div>'*n
CSS='''body{font:11pt/1.45 Arial,sans-serif;color:#111;margin:0}
h1{font-size:24pt;margin:0}h2{font-size:14pt;background:#fde8e8;border-left:6px solid #d81e1e;padding:4px 8px;margin:1.1em 0 .5em;break-after:avoid}
.l{border-bottom:1px solid #aaa;height:1.6em}.sec{break-inside:avoid}.cover{text-align:center;padding-top:60px;break-after:page}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px 18px}.cell{text-align:center;break-inside:avoid}.cell .l{margin-top:4px}
table{border-collapse:collapse;width:100%}td,th{border:1px solid #888;padding:6px;vertical-align:top}th{background:#f2f2f2;text-align:left}
.bank{border:1px dashed #d81e1e;padding:6px 10px;border-radius:6px;margin:.4em 0}.box{border:1px solid #999;height:9cm;border-radius:6px}
.rf td:nth-child(2),.rf td:nth-child(3){width:38px;text-align:center}.small{font-size:9.5pt;color:#444}'''
h=f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="cover"><h1>Kemisäkerhet</h1><p style="font-size:14pt">Arbetshäfte</p><div style="margin:30px auto;width:360px">{pikto(0)}{pikto(1)}{pikto(2)}</div>
<p style="font-size:13pt">Namn: ______________________________</p><p style="font-size:13pt">Klass: __________</p>
<p class="small" style="margin-top:50px">Läs lektionen <b>Kemisäkerhet</b> på klassens webbsida innan du börjar.</p></div>

<div class="sec"><h2>1. Varför behövs kemisäkerhet?</h2>
<p>a) Alla ämnen är kemikalier – även vatten och salt. Varför behöver vi ändå vara försiktiga med vissa kemikalier?</p>{L(3)}
<p>b) Varför tror du att de flesta olyckor i ett labb händer?</p>{L(2)}
<p>c) Skriv tre kemikalier som finns hemma hos dig.</p>{L(2)}</div>

<div class="sec"><h2>2. Regler i labbet – fyll i luckorna</h2>
<div class="bank"><b>Ordbank:</b> skyddsglasögon · vifta · mynningen · syran · vattnet · läraren · äta · händerna · små · instruktionen · vasken · uppsatt</div>
<ol>
<li>Läs hela ____________________ innan du börjar.</li>
<li>Ha alltid ____________________ på dig när någon arbetar med kemikalier eller värme.</li>
<li>Långt hår ska vara ____________________.</li>
<li>Man får aldrig ____________________ eller dricka i labbet.</li>
<li>När du luktar ska du ____________________ ångorna mot näsan med handen.</li>
<li>Värm provrör med ____________________ riktad bort från dig själv och andra.</li>
<li>Använd bara ____________________ mängder kemikalier.</li>
<li>Häll ____________________ i ____________________ – aldrig tvärtom.</li>
<li>Säg till ____________________ direkt om något går sönder eller spills.</li>
<li>Häll aldrig något i ____________________ utan att fråga.</li>
<li>Tvätta ____________________ när du är klar.</li></ol></div>

<div class="sec"><h2>3. Rätt eller fel?</h2><p>Kryssa i R (rätt) eller F (fel). Rätta de påståenden som är fel på raden under tabellen.</p>
<table class="rf"><tr><th>Påstående</th><th>R</th><th>F</th></tr>
{''.join(f'<tr><td>{i}. {t}</td><td>☐</td><td>☐</td></tr>' for i,t in enumerate([
'Man behöver bara skyddsglasögon när man själv värmer något.',
'Man ska lukta på en kemikalie genom att sticka ner näsan i provröret.',
'Faropiktogram ser likadana ut i hela EU.',
'Flamman över en ring betyder att ämnet är oxiderande och kan göra en brand värre.',
'Får man en kemikalie i ögat ska man skölja i minst 15 minuter.',
'Brinnande olja i en kastrull släcker man med vatten.',
'Det är ofarligt att blanda olika rengöringsmedel.',
'Hushållskemikalier ska förvaras i originalförpackningen.','Har man tagit för mycket av en kemikalie häller man tillbaka resten i flaskan.'],1))}</table>
<p>Rättelser:</p>{L(3)}</div>

<div class="sec"><h2>4. Faropiktogram – vad betyder symbolerna?</h2><p>Skriv under varje symbol vad den betyder och ge ett exempel på en produkt.</p>
<div class="grid">{''.join(f'<div class="cell">{pikto(i)}<div class="l"></div><div class="l"></div></div>' for i in range(9))}</div></div>

<div class="sec"><h2>5. Vilket piktogram passar?</h2><p>Skriv vilket faropiktogram du tror finns på produkten och varför.</p>
<table><tr><th style="width:35%">Produkt</th><th>Piktogram</th><th>Varför?</th></tr>
{''.join(f'<tr><td>{p}</td><td style="height:2.2em"></td><td></td></tr>' for p in ['Avloppsrensare','Tändvätska','Gasolflaska','Fyrverkerier','Bekämpningsmedel som skadar fiskar','Stark väteperoxid'])}</table></div>

<div class="sec"><h2>6. Vad gör du om …?</h2>
{''.join(f'<p>{c}) {t}</p>'+L(2) for c,t in zip('abcde',[
'… din kompis får en droppe syra i ögat?',
'… du spiller en kemikalie på armen?',
'… det börjar brinna i en bägare med olja?',
'… någons tröja fattar eld?',
'… en liten kusin har druckit av en flaska med diskmaskinsmedel?']))}</div>

<div class="sec"><h2>7. Brännaren och brandtriangeln</h2>
<p>a) Skriv i rätt ordning hur man tänder en brännare.</p>{L(3)}
<p>b) Hur släcker man brännaren? Varför ska den brinna med gul låga när du inte värmer något?</p>{L(2)}
<p>c) Vilka tre saker behövs för att något ska brinna? Rita brandtriangeln.</p>{L(2)}
<p>d) Varför ska man aldrig hälla vatten på brinnande olja?</p>{L(2)}</div>

<div class="sec"><h2>8. Symboljakt</h2><p>Leta upp minst tre produkter med faropiktogram – i labbet eller hemma (be en vuxen om lov).</p>
<table><tr><th>Produkt</th><th>Piktogram</th><th>Vad betyder det?</th><th>Hur skyddar du dig?</th></tr>
{'<tr><td style="height:3em"></td><td></td><td></td><td></td></tr>'*4}</table></div>

<div class="sec"><h2>9. Kemisalen</h2><p>Rita en enkel karta över kemisalen. Markera var <b>ögonduschen</b>, <b>nödduschen</b>, <b>förbandslådan</b>, <b>brandfilten</b>, <b>brandsläckaren</b> och <b>nödutgången</b> finns.</p><div class="box"></div></div>

<div class="sec"><h2>10. Hur säker är du?</h2><table><tr><th>Jag kan …</th><th style="width:70px">Säker</th><th style="width:90px">Lite osäker</th><th style="width:70px">Osäker</th></tr>
{''.join(f'<tr><td>{t}</td><td>☐</td><td>☐</td><td>☐</td></tr>' for t in ['följa reglerna i labbet','känna igen de nio faropiktogrammen','veta vad jag gör om en olycka händer','förvara kemikalier hemma på ett säkert sätt'])}</table></div>
</body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.set_content(h)
    pg.pdf(path='/home/claude/site/pdf/arbetshafte-kemisakerhet.pdf',format='A4',display_header_footer=True,header_template='<span></span>',footer_template='<div style="font-size:8pt;width:100%;text-align:center"><span class="pageNumber"></span>/<span class="totalPages"></span></div>',margin={'top':'16mm','bottom':'16mm','left':'17mm','right':'17mm'})
    b.close()
print(len(groups))
