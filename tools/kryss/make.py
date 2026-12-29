Q=[
("Partiklar och temperatur",["Allt omkring oss är uppbyggt av mycket små partiklar, till exempel atomer och molekyler.","Partiklarna i ett fast ämne står helt stilla.","Ju högre temperatur ett ämne har, desto snabbare rör sig partiklarna.","Temperatur är ett mått på hur snabbt partiklarna rör sig i genomsnitt.","Partiklarna är så stora att man kan se dem i ett vanligt mikroskop."],"ACD",
 "Partiklarna i fast form vibrerar på sina platser – de står inte stilla. Partiklarna är för små för att synas ens i ett vanligt mikroskop."),
("Fast form, vätskeform och gasform",["I fast form vibrerar partiklarna på sina platser.","I vätskeform kan partiklarna glida förbi varandra.","I gasform är partiklarna långt ifrån varandra och rör sig fritt.","I gasform sitter partiklarna tätare än i fast form.","Partiklarna i en vätska rör sig inte alls."],"ABC",
 "I en gas är partiklarna långt ifrån varandra. I en vätska rör sig partiklarna hela tiden och glider förbi varandra."),
("Den absoluta nollpunkten",["Den absoluta nollpunkten är ungefär −273 °C.","Vid den absoluta nollpunkten rör sig partiklarna (förenklat) inte alls.","Det finns temperaturer som är lägre än den absoluta nollpunkten.","Vatten fryser vid den absoluta nollpunkten.","Den absoluta nollpunkten är den lägsta temperatur som finns."],"ABE",
 "Lägre än den absoluta nollpunkten går inte. Vatten fryser redan vid 0 °C."),
("Energi",["Energi är det som gör att saker kan förändras, till exempel få fart, lysa eller bli varmare.","Energi mäts i joule (J).","Energi kan finnas lagrad i ett föremål, till exempel termisk energi i vattnet i ett badkar.","Energi kan byta form, till exempel från elektrisk energi i en spisplatta till värme som går in i en kastrull.","Energi mäts i grader Celsius (°C)."],"ABCD",
 "Grader Celsius är enheten för temperatur. Energi mäts i joule."),
("Temperatur och värme",["Värme är energi som överförs från högre till lägre temperatur.","Temperatur mäts med en termometer.","Värme och temperatur betyder samma sak i fysiken.","Värme kan gå från ett kallt föremål till ett varmare.","Värme mäts i joule (J)."],"ABE",
 "Värme är energi på väg, temperatur är hur snabbt partiklarna rör sig. Värme går alltid från högre till lägre temperatur, aldrig tvärtom."),
("Ett varmt och ett kallt föremål rör vid varandra. Vilka påståenden stämmer?",["De snabba partiklarna i det varma föremålet krockar med de långsammare partiklarna i det kalla.","Vid krockarna lämnar de snabba partiklarna över en del av sin energi.","Det varma föremålets temperatur stiger.","Värmen fortsätter att flytta sig tills båda föremålen har samma temperatur.","När båda har samma temperatur säger man att de är i termisk jämvikt."],"ABDE",
 "Det varma föremålet svalnar – dess temperatur sjunker – medan det kalla föremålets temperatur stiger."),
("En kopp kaffe (80 °C) står i ett rum (20 °C). Vilka påståenden stämmer?",["Värme går från kaffet till luften i rummet.","Kyla går från luften in i kaffet.","Kaffet svalnar tills det har samma temperatur som rummet.","Partiklarna i kaffet rör sig långsammare när kaffet svalnar.","Kaffet blir till slut kallare än rummet."],"ACD",
 "Det finns ingen ”kyla” som flyttar sig – det är värme som går från det varmare till det kallare. Kaffet svalnar bara tills det har samma temperatur som rummet."),
("Värme i vardagen",["När du gnuggar händerna stiger händernas temperatur.","När du gnuggar händerna byter energin i rörelsen form, så att partiklarna i huden rör sig snabbare.","När du håller en snöboll går värme från handen till snöbollen.","När du håller en snöboll går kyla från snöbollen in i handen.","Ett badkar med varmt vatten har mer termisk energi än en brinnande tändsticka, trots att tändstickan har högre temperatur."],"ABCE",
 "Det är värme som går ut från handen – därför fryser du. Badkaret har lägre temperatur men så många fler partiklar att det totalt innehåller mycket mer termisk energi."),
]
CSS="body{font:11pt/1.45 Arial,sans-serif;margin:0;color:#1d2733}h1{font-size:17pt;margin:0 0 .2em}.q{break-inside:avoid;margin:0 0 1em}.q p{margin:.2em 0}.o{margin:.15em 0 .15em 1.2em}.box{display:inline-block;width:11px;height:11px;border:1.3px solid #333;margin-right:7px;vertical-align:-1px}.ok{color:#17824a;font-weight:bold}.ex{color:#1a5e9a;margin:.3em 0 0 1.2em;font-size:10pt}"
from playwright.sync_api import sync_playwright
def doc(facit):
    h=f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body><h1>{'Facit – ' if facit else ''}Värme och temperatur – flerval</h1>"
    h+="<p>Fysik 7B. <b>Det kan finnas flera rätta påståenden i varje fråga.</b> Markera alla som stämmer.</p>" 
    if not facit: h+="<p>Namn: ______________________________</p>"
    for i,(q,opts,ans,ex) in enumerate(Q,1):
        h+=f"<div class='q'><p><b>{i}. {q}.</b> Vilka påståenden stämmer?</p>" if not q.endswith('?') else f"<div class='q'><p><b>{i}. {q}</b></p>"
        for j,o in enumerate(opts):
            L='ABCDE'[j]; ok=facit and L in ans
            h+=f"<div class='o'><span class='box'></span>{L}. <span class='{'ok' if ok else ''}'>{o}{' ✓' if ok else ''}</span></div>"
        if facit: h+=f"<div class='ex'>Rätt: {', '.join(ans)}. {ex}</div>"
        h+="</div>"
    return h+"</body></html>"
txt=[]
for i,(q,opts,ans,ex) in enumerate(Q,1):
    txt.append(f"{i}. {q}{'' if q.endswith('?') else '. Vilka påståenden stämmer?'}")
    for j,o in enumerate(opts): txt.append(f"   {'ABCDE'[j]}. {o}")
    txt.append(f"   Rätt: {', '.join(ans)}\n")
open('Varme flerval facit text.txt','w').write("Värme och temperatur – flerval (flera rätt möjliga)\n\n"+"\n".join(txt))
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    for f,n in [(False,'Varme flerval 7B.pdf'),(True,'Varme flerval 7B facit.pdf')]:
        pg.set_content(doc(f)); pg.pdf(path=n,format='A4',margin={'top':'15mm','bottom':'15mm','left':'17mm','right':'17mm'},display_header_footer=True,header_template='<span></span>',footer_template="<div style='font-size:8pt;width:100%;text-align:center'><span class='pageNumber'></span>/<span class='totalPages'></span></div>")
    b.close()
