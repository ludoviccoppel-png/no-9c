from playwright.sync_api import sync_playwright
T=["Vad beror tryck på? Skriv formeln för tryck.","Vilken enhet har tryck? Hur många pascal är 1 hPa och 1 kPa?",
"En låda med tyngden 200 N står på en yta på 0,5 m². Hur stort är trycket? Visa hur du räknar.",
"Varför sjunker du mindre ner i snön med skidor än med vanliga kängor?",
"Vad avgör hur stort trycket är i en vätska? Hur stort är trycket på 5 meters djup?",
"Förklara hur ett vattentorn kan ge tryck i kranarna i husen.",
"Förklara Arkimedes princip. När flyter ett föremål och när sjunker det?",
"Hur stort är normalt lufttryck vid havsytan? Hur ändras lufttrycket när du klättrar upp på ett högt berg, och varför?",
"Vad menas med övertryck och undertryck? Ge ett exempel på vardera.",
"Varför sjunker trycket i ett cykeldäck när det blir kallt ute?"]
V=["Vad är värme, och vad är temperatur ett mått på?",
"Beskriv hur partiklarna rör sig i fast form, vätskeform och gasform.",
"Vad är den absoluta nollpunkten?",
"Redogör för de tre olika sätt som värme sprids på. Ge ett exempel på varje.",
"Vilka material leder värme bäst? Ge exempel på material som leder värme dåligt.",
"Varför känns en järnstav kallare än en trästav vid samma temperatur?",
"Vad menas med specifik värmekapacitet? Varför ändrar havet temperatur långsammare än land?"]
CSS="body{font:11pt/1.45 Arial,sans-serif;margin:0}h1{font-size:17pt;margin:0 0 .3em}h2{font-size:13pt;border-bottom:1px solid #999;margin-top:1.1em}.q{break-inside:avoid;margin:.7em 0}.l{border-bottom:1px solid #bbb;height:1.6em}"
def q(n,t): return f'<div class="q"><b>{n}.</b> {t}'+'<div class="l"></div>'*4+'</div>'
h=f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><h1>Läxförhör – tryck och värme</h1><p>Namn: ______________________________ &nbsp; Klass: ________</p><p>Svara med hela meningar. Visa hur du räknar och skriv enheten.</p><div style="border:1.5px solid #333;border-radius:6px;padding:.4em .8em;margin:.6em 0 0;display:inline-block"><b>Formelblad</b><br>Atmosfärstryck (lufttryck) vid havsytan ≈ 1 013 hPa ≈ 100 kPa</div><h2>Tryck</h2>'
n=1
for t in T: h+=q(n,t); n+=1
h+='<h2>Värme</h2>'
for t in V: h+=q(n,t); n+=1
h+='</body></html>'
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.set_content(h)
    pg.pdf(path='/home/claude/site/pdf/laxforhor-tryck-och-varme.pdf',format='A4',margin={'top':'16mm','bottom':'16mm','left':'18mm','right':'18mm'},display_header_footer=True,header_template='<span></span>',footer_template='<div style="font-size:8pt;width:100%;text-align:center"><span class="pageNumber"></span>/<span class="totalPages"></span></div>')
    b.close()
print('ok')
