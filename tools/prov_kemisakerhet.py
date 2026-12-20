import re, random, html
from playwright.sync_api import sync_playwright
svg=open('/home/claude/site/img/kemi_faropiktogram.svg').read()
groups=re.findall(r'(<g transform="translate\(85,80\)">.*?</g>)<text',svg,re.S)
def pik(i,w=90): return f'<svg viewBox="0 0 170 160" width="{w}" height="{int(w*160/170)}" xmlns="http://www.w3.org/2000/svg">{groups[i]}</svg>'
burner=open('/home/claude/site/img/kemi_brannare.svg').read()
A=[
("Vilka regler gäller alltid i NO-salen?",["Man får dricka vatten ur kranen om man är törstig.","Man får aldrig smaka på en kemikalie.","Man ska veta var ögonduschen och brandfilten finns.","Man får springa om man är försiktig.","Kemikalier som man inte vet är ofarliga ska inte röras med händerna."],"BCE","Man får aldrig äta eller dricka i NO-salen och aldrig springa där."),
("Vad ska du göra innan du börjar laborera?",["Läsa igenom hela instruktionen.","Ta på skyddsglasögon.","Lägga väskan bredvid dig på bänken.","Sätta upp långt hår om ni ska arbeta med eld.","Börja direkt för att hinna klart."],"ABD","Väskor och jackor ska ligga i skåpet eller där läraren säger, inte vid labbplatsen."),
("Du har tagit för mycket av en kemikalie. Vad gör du?",["Häller tillbaka resten i flaskan.","Delar med dig till någon annan som behöver den.","Häller ut den i vasken.","Frågar läraren om du är osäker.","Gömmer den i bänken."],"BD","Häller man tillbaka kan hela flaskan bli förorenad. Man häller aldrig något i vasken utan att fråga."),
("Hur gör man på ett säkert sätt?",["Man luktar genom att vifta ångorna mot näsan.","Man värmer provrör med mynningen mot sig så att man ser bra.","Man häller syran i vattnet när man späder en syra.","Man häller vattnet i syran när man späder en syra.","Man använder små mängder kemikalier."],"ACE","Mynningen ska riktas bort från alla. Minnesregel: först vatten, sedan syra."),
("Vad betyder faropiktogrammen?",["Flamman betyder brandfarligt.","Dödskallen betyder att ämnet är akut giftigt.","Utropstecknet betyder explosivt.","Trädet och fisken betyder miljöfarligt.","Flamman över en ring betyder att ämnet kan släcka bränder."],"ABD","Utropstecknet betyder skadligt eller irriterande. Flamman över en ring betyder oxiderande – ämnet kan göra en brand värre."),
("Gasbrännaren. Vilka påståenden stämmer?",["Man tänder tändstickan innan man öppnar gasen.","Den gula lågan kallas säkerhetslåga.","Den blå lågan är kallare än den gula.","Mer luft genom lufthålen gör lågan blå och varmare.","Brännaren kan man ställa undan direkt när den släckts."],"ABD","Den blå lågan är varmast och nästan osynlig. Brännaren är varm en stund efter användning och måste få svalna."),
("Om en olycka händer. Vilka påståenden stämmer?",["Får man en kemikalie i ögat sköljer man i minst 15 minuter.","Brinnande olja i en kastrull släcker man med vatten.","En brännskada kyls med svalt vatten.","Har någon svalt en kemikalie ska man framkalla kräkning.","Börjar en tröja brinna kan man kväva elden med en brandfilt."],"ACE","Vatten på brinnande olja kan få oljan att spruta – kväv med lock eller brandfilt. Man ska inte framkalla kräkning, utan ringa Giftinformationscentralen eller 112."),
("Kemikalier hemma. Vilka påståenden stämmer?",["Avloppsrensare och maskindiskmedel är ofta frätande.","Man kan hälla över kemikalier i en tom läskflaska för att spara plats.","Man ska aldrig blanda olika rengöringsmedel.","Kemikalier ska förvaras oåtkomligt för barn.","Ett faropiktogram betyder att produkten är olaglig."],"ACD","Kemikalier ska ligga kvar i originalförpackningen så att ingen tar fel. Piktogrammet varnar bara för hur produkten kan vara farlig."),
]
rng=random.Random(5); AA=[]
for t,alts,rt,why in A:
    idx=list(range(5)); rng.shuffle(idx)
    AA.append((t,[alts[i] for i in idx],''.join(sorted('ABCDE'[k] for k,i in enumerate(idx) if 'ABCDE'[i] in rt)),why))
B=[("9. Faropiktogram (2 p)",f'<p>Skriv vad symbolerna betyder.</p><div style="display:flex;gap:28px">{"".join(f"<div style=text-align:center>{pik(i)}<br>{c}) ______________</div>" for c,i in zip("abcd",[1,2,6,5]))}</div>',
    "0,5 p per rätt: a) frätande b) akut giftigt c) oxiderande d) miljöfarligt.",None),
   ("10. Gasbrännaren (3 p)","<p>Beskriv steg för steg hur du tänder brännaren, får en blå arbetslåga och släcker den. Förklara också varför man använder den gula lågan när man inte värmer något.</p>",
    "1 p: Lufthålen nästan stängda, tänd tändsticka ovanför öppningen, sedan öppnas gasventilen (gul låga).<br>1 p: Mer luft genom kragen ger blå, varm låga; gasventilen styr storleken. Släck genom att stänga gasventilen helt, kontrollera att lågan slocknat och låt brännaren svalna.<br>1 p: Den gula säkerhetslågan syns tydligt – den blå är nästan osynlig, så någon kan bränna sig.",7),
   ("11. Brandtriangeln (2 p)","<p>Vilka tre saker behövs för att något ska brinna? Förklara hur en brandfilt släcker en brand och varför man inte ska hälla vatten på brinnande olja.</p>",
    "1 p: Brännbart ämne, syre och värme.<br>1 p: Brandfilten stänger ute syret. Vatten på brinnande olja förångas explosionsartat och får oljan att spruta, så branden sprids.",5),
   ("12. Olyckan (2 p)","<p>Din labbkamrat får stänk av en frätande vätska i ansiktet och i ena ögat. Beskriv vad ni gör.</p>",
    "1 p: Skölj ögat direkt i ögonduschen i minst 15 minuter (och skölj huden med mycket vatten).<br>1 p: Säg till läraren direkt / larma, ta av förorenade kläder, ring 112 vid allvarlig skada.",5),
   ("13. Labbregler (2 p)","<p>Välj två regler i NO-salen och förklara <i>varför</i> de finns.</p>",
    "1 p per regel med rimlig förklaring, t.ex. skyddsglasögon – stänk kan skada ögonen för alltid; inte äta eller dricka – man kan få i sig kemikalierester; inte springa – man kan stöta till någon som håller i en kemikalie.",5)]
CSS="body{font:11pt/1.45 Arial,sans-serif;margin:0}h1{font-size:18pt;margin:0}h2{font-size:13pt;border-bottom:1px solid #999;margin-top:1em;break-after:avoid}.q{break-inside:avoid;margin:.7em 0}ul{list-style:none;padding-left:1em;margin:.2em 0}.l{border-bottom:1px solid #aaa;height:1.6em}.svar{background:#f2f7f2;border-left:4px solid #2e9e5b;padding:.35em .6em;margin:.3em 0 .6em;font-size:10pt}"
def doc(f):
    h=f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><h1>Prov – kemisäkerhet'+(' (facit)' if f else '')+'</h1>'
    if not f: h+='<p>Namn: ______________________________ &nbsp; Klass: ________</p>'
    h+='<p><b>Del A (8 p):</b> Varje fråga har 2–3 påståenden som stämmer. Kryssa i alla som stämmer. 1 p om allt är rätt, 0,5 p om högst ett kryss är fel eller saknas.<br><b>Del B (11 p):</b> Svara med hela meningar. Totalt 19 poäng.</p><h2>Del A</h2>'
    for n,(t,alts,rt,why) in enumerate(AA,1):
        lis=''.join(f'<li>{("✅" if L in rt else "❌") if f else "☐"} {L}. {html.escape(a)}</li>' for L,a in zip('ABCDE',alts))
        h+=f'<div class="q"><b>{n}. {t}</b><ul>{lis}</ul>'+(f'<div class="svar"><b>Rätt: {", ".join(rt)}.</b> {why}</div>' if f else '')+'</div>'
    h+='<h2>Del B</h2>'
    for t,q,a,lines in B:
        h+=f'<div class="q"><b>{t}</b>{q}'+(f'<div class="svar">{a}</div>' if f else ('<div class="l"></div>'*lines if lines else ''))+'</div>'
    return h+'</body></html>'
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page()
    for f,n in [(False,'Prov kemisakerhet'),(True,'Prov kemisakerhet facit')]:
        pg.set_content(doc(f));pg.pdf(path=f'/home/claude/gen/ksprov/{n}.pdf',format='A4',margin={'top':'15mm','bottom':'15mm','left':'17mm','right':'17mm'},display_header_footer=True,header_template='<span></span>',footer_template='<div style="font-size:8pt;width:100%;text-align:center"><span class="pageNumber"></span>/<span class="totalPages"></span></div>')
    b.close()
print([x[2] for x in AA])
