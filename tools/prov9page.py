import re
G='../b1-genetik/'; EV='../b2-evolution/'
P={'gsamm':(G+'02-sammanfattning.html','Sammanfattning genetik'),'dna':(G+'03-dna-och-arvet.html','DNA och arvet'),'cell':(G+'04-celldelning-och-mutationer.html','Celldelning och mutationer'),
'arv':(G+'05-arv-och-arftliga-sjukdomar.html','Arv och ärftliga sjukdomar'),'tekn':(G+'06-bioteknik-och-genteknik.html','Arv och miljö, bioteknik och genteknik'),'kors':(G+'07-korsningsschema-ovningar.html','Övningar – korsningsschema'),
'evol':(EV+'02-vad-ar-evolution.html','Vad är evolution?'),'bevis':(EV+'03-bevis-for-evolution.html','Bevis för evolution'),'esamm':(EV+'01-sammanfattning.html','Sammanfattning evolution'),
'kropp':('../b4-manniskokroppen/01-sammanfattning.html','Sammanfattning människokroppen'),'eko':('../b3-ekologi/01-sammanfattning.html','Sammanfattning ekologi'),
'gift':('../04-miljo/04-miljogifter.html','Miljögifter'),'musk':('../00b-undersoka/04-muskelarbete.html','Muskelarbete (labben)')}
def ref(keys): return '<p class="hint" style="margin:.4em 0 0">📚 Läs: '+' · '.join(f'<a href="{P[k][0]}">{P[k][1]}</a>' for k in keys)+'</p>'
rA=[['dna','gsamm'],['cell'],['arv','kors'],['arv'],['dna'],['tekn'],['evol','esamm'],['bevis'],['kropp'],['kropp','musk'],['eko'],['eko','gift']]
def page(title,intro,A,fac,B,out):
    o=[f"---\ntitle: {title}\n---",intro,
    "- **Del A (12 poäng):** flervalsfrågor. Varje fråga har 1–3 påståenden som stämmer. Du får 1 poäng om du har kryssat alla rätta och inga felaktiga, och 0,5 poäng om du har högst ett missat eller felaktigt kryss.",
    "- **Del B (17 poäng):** öppna frågor. Svara med hela meningar och använd biologiska begrepp.\n",
    "Se också [vad provet handlar om](04-prov-biologi.html).\n","## Del A – Flervalsfrågor\n"]
    for n,(t,alts) in enumerate(A,1):
        o.append(f"**{n}. {t}**\n"); o+= [f"- {L}. {a}" for L,a in zip('ABCDE',alts)]
        lst=''.join(f"<li>{'✅' if L in fac[n-1] else '❌'} {L}. {a}</li>" for L,a in zip('ABCDE',alts))
        o.append(f"\n<details><summary>Visa svar</summary><p><b>Rätt: {', '.join(fac[n-1])}</b></p><ul style=\"list-style:none;padding-left:0\">{lst}</ul>{ref(rA[n-1])}</details>\n")
    o.append("## Del B – Öppna frågor\n")
    for t,intro2,table,subs,r in B:
        o.append(f"**{t}**\n")
        if intro2: o.append(intro2+"\n")
        if table: o.append(table+"\n")
        for sq,a in subs: o+= [sq+"\n","<details><summary>Visa bedömning</summary><p>"+a+"</p></details>\n"]
        o.append(ref(r)+"\n")
    open(out,'w').write("\n".join(o))
def parseA(path):
    A=[]
    for l in open(path):
        l=l.rstrip('\n')
        m=re.match(r'Q\|(.*)',l)
        if m: A.append((m.group(1),[])); continue
        A[-1][1].append(l)
    return A
# ---------- Provet ----------
A=parseA('prov9a.txt')
fac=[['A','C'],['A','C','D'],['A','C','D'],['A','B'],['A','E'],['A','B','D'],['A','C','E'],['A','B','D'],['A','C','E'],['A','B','C'],['A','B','D'],['A','C','E']]
T15="| Tillfälle | Puls elev 1 | Puls elev 2 | Puls elev 3 | Färgbyte elev 1 (s) | Färgbyte elev 2 (s) | Färgbyte elev 3 (s) |\n|---|---|---|---|---|---|---|\n| Vila | 70 | 72 | 94 | 16 | 11 | 9 |\n| Efter dynamiskt arbete (springa i trappan) | 128 | 180 | 151 | 13 | 7 | 8 |\n\n*Puls i slag/min. Färgbyte = hur många sekunder det tog för BTB-lösningen att byta färg.*"
B=[('13. Genetik – albinism (5 p)','Albinism innebär att kroppen inte kan tillverka färgpigment, så att hud, hår och ögon blir mycket ljusa. Anlaget för albinism (a) är recessivt, och anlaget för normalt pigment (A) är dominant. Emma och Jonas har båda normalt pigment. De får en son som har albinism.','',[
 ('a) Vilka anlag måste Emma och Jonas ha? Förklara hur du vet det. (2 p)','1 p: Båda har anlagen <b>Aa</b>.<br>1 p: Sonen har albinism och måste därför vara <b>aa</b>. Han har fått ett a från vardera föräldern, men eftersom båda har normalt pigment måste de också ha ett A.'),
 ('b) Rita ett korsningsschema. Hur stor är sannolikheten att deras nästa barn också får albinism? (2 p)','1 p: Korsningsschema Aa × Aa ger AA, Aa, Aa och aa.<br>1 p: Sannolikheten för albinism (aa) är 1 av 4 = <b>25 %</b>, varje gång de får ett barn.'),
 ('c) Emma och Jonas får också en dotter som har normalt pigment. Vilka anlag kan hon ha? Hur stor är sannolikheten för vart och ett av alternativen? (1 p)','1 p: Hon kan ha <b>AA</b> eller <b>Aa</b>. Bland barnen med normalt pigment (AA, Aa, Aa) är sannolikheten 1/3 för AA och 2/3 för Aa.')],['arv','kors']),
 ('14. Evolution – antibiotikaresistens (3 p)','När antibiotika används mycket, till exempel när det skrivs ut i onödan eller ges till friska djur, blir allt fler bakterier resistenta. Det betyder att antibiotikan inte längre dödar dem.','',[
 ('Förklara med hjälp av evolutionsteorin hur en bakteriepopulation kan bli resistent. Använd begreppen mutation, variation, naturligt urval och arv. (3 p)','1 p: Genom slumpmässiga mutationer uppstår variation, så att några få bakterier tål antibiotikan.<br>1 p: När antibiotika används dör de känsliga bakterierna, medan de resistenta överlever (naturligt urval).<br>1 p: De resistenta bakterierna förökar sig och för vidare resistensen till nya bakterier (arv). Ju mer antibiotika som används, desto snabbare blir de resistenta vanligare.')],['evol','cell']),
 ('15. Organsystemens samarbete vid muskelarbete (5 p)','I labben om muskelarbete mätte tre elever sin puls och hur länge det tog för BTB-lösningen att byta färg när de blåste i den. BTB byter färg från blå till grön/gul när det kommer koldioxid i lösningen.',T15,[
 ('a) Förklara varför pulsen och mängden koldioxid i utandningsluften ökar vid muskelarbete. Koppla din förklaring till cellandningen. (2 p)','1 p: Cellandning: druvsocker + syre → koldioxid + vatten + energi. Musklerna behöver mer energi när de arbetar, så cellandningen ökar och mer koldioxid bildas – därför byter BTB färg snabbare efter arbetet.<br>1 p: Pulsen ökar så att blodet snabbare kan föra syre och druvsocker till musklerna och föra bort koldioxiden till lungorna.'),
 ('b) Beskriv hur minst fyra av kroppens organsystem samarbetar när musklerna arbetar. Berätta vad varje organsystem gör. Följ sedan vägen för syre och druvsocker fram till muskelcellerna, och vägen för koldioxiden ut ur kroppen. (3 p)','1 p: Fyra organsystem med uppgift, till exempel: andningssystemet tar upp syre och avger koldioxid, blodomloppet transporterar, matspjälkningssystemet ger druvsocker, nervsystemet styr musklerna, rörelseapparaten (muskler och skelett) utför rörelsen, huden kyler kroppen.<br>1 p: Syret tas upp i lungblåsorna och druvsockret i tunntarmen. Blodet förs till hjärtat som pumpar ut det i det stora kretsloppet till kapillärerna i musklerna.<br>1 p: Koldioxiden från cellandningen går ut i blodet, förs med venerna till hjärtat och i det lilla kretsloppet till lungorna, där den andas ut.')],['kropp','musk']),
 ('16. Näringspyramid och bioackumulering (4 p)','I Östersjön finns en näringskedja: växtplankton → djurplankton → strömming → gråsäl. På 1970-talet hade sälarna så höga halter av miljögiftet PCB att många honor inte kunde få ungar, trots att halten i vattnet var mycket låg.','',[
 ('a) Förklara med hjälp av näringspyramiden varför det finns mycket färre sälar än strömmingar i Östersjön. (1 p)','1 p: Ungefär 90 % av energin går förlorad (som värme och rörelse) mellan varje nivå. Högst upp finns bara lite energi kvar, så det räcker till färre djur.'),
 ('b) Förklara varför sälarna hade så mycket högre halt av PCB än vattnet och planktonen. (2 p)','1 p: PCB är fettlösligt och bryts inte ner, utan lagras i djurens fettvävnad.<br>1 p: Varje djur äter många byten och samlar på sig allt deras gift. Halten ökar för varje steg, och sälen som toppkonsument får högst halt (bioackumulering).'),
 ('c) Jämför hur energi och miljögifter förflyttas genom näringskedjan. Vad är skillnaden, och varför? (1 p)','1 p: Energin minskar för varje steg eftersom den förbrukas till rörelse och värme, men miljögiftet kan inte förbrukas eller kissas ut. Därför minskar energin uppåt i kedjan medan halten miljögift ökar.')],['eko','gift'])]
page('Provet biologi åk 9 – frågor och svar',"Det här är biologiprovet i åk 9 (genetik, evolution och människokroppen) med svar. Under varje svar står var i materialet du kan läsa mer. Se också [omprovet med svar](06-omprovet-med-svar.html).\n",A,fac,B,'/home/claude/site/content/b0-oversikt/05-provet-med-svar.md')
# ---------- Omprovet ----------
A=parseA('omprov9a.txt')
fac=[['B','D','E'],['B','E'],['A','C','E'],['C'],['C','D'],['A','D'],['B','C','D'],['B','D'],['D'],['A','C','D'],['B','D'],['B','C','E']]
T="| Tillfälle | Puls (slag/min) | Andetag per minut |\n|---|---|---|\n| Vila | 68 | 14 |\n| Direkt efter löpning | 165 | 38 |"
B=[('13. Genetik – cystisk fibros (5 p)','Cystisk fibros är en ärftlig sjukdom som gör att slemmet i lungorna blir segt. Anlaget för cystisk fibros (c) är recessivt, och anlaget för att vara frisk (C) är dominant. Sara är frisk, men hennes pappa har cystisk fibros. Saras partner Ali är frisk och har anlagen Cc.','',[
 ('a) Vilka anlag har Sara? Förklara hur du vet det. (2 p)','1 p: Sara har anlagen <b>Cc</b>.<br>1 p: Hennes pappa är sjuk (cc) och har därför gett henne ett c. Eftersom Sara är frisk måste hon också ha ett C.'),
 ('b) Rita ett korsningsschema för Sara och Ali. Hur stor är sannolikheten att deras barn får cystisk fibros? (2 p)','1 p: Korsningsschema Cc × Cc ger CC, Cc, Cc och cc.<br>1 p: Sannolikheten att barnet får cystisk fibros (cc) är 1 av 4 = <b>25 %</b>.'),
 ('c) Hur stor är sannolikheten att deras barn blir bärare av anlaget utan att själv bli sjukt? (1 p)','1 p: Bärare = Cc. 2 av 4 = <b>50 %</b>.')],['arv','kors']),
 ('14. Evolution – björkmätaren (3 p)','Björkmätaren är en fjäril som vilar på trädstammar under dagen. Förr var nästan alla björkmätare i England ljusa, och de syntes dåligt mot de ljusa björkstammarna. När fabrikerna under 1800-talet gjorde trädstammarna svarta av sot blev de mörka björkmätarna allt vanligare.','',[
 ('Förklara med hjälp av evolutionsteorin varför de mörka björkmätarna blev vanligare. Använd begreppen mutation, variation, naturligt urval och arv. (3 p)','1 p: Genom mutationer fanns det variation i färg – några björkmätare var mörka.<br>1 p: På de sotiga stammarna syntes de ljusa fjärilarna och åts oftare av fåglar, medan de mörka klarade sig bättre (naturligt urval).<br>1 p: De mörka överlevde, fick fler ungar och förde vidare den mörka färgen genom arv. Efter många generationer var de flesta björkmätarna mörka.')],['evol']),
 ('15. Organsystemens samarbete vid muskelarbete (5 p)','Amir mäter sin puls och hur många andetag han tar per minut, först i vila och sedan direkt efter att han har sprungit 400 meter.',T,[
 ('a) Förklara varför både pulsen och antalet andetag ökar när Amir springer. Koppla din förklaring till cellandningen. (2 p)','1 p: Cellandning: druvsocker + syre → koldioxid + vatten + energi. Musklerna behöver mer energi när han springer, så cellandningen ökar.<br>1 p: Då behövs mer syre och mer koldioxid bildas. Han andas fler gånger för att ta upp syre och andas ut koldioxid, och pulsen ökar för att blodet ska föra syret och druvsockret snabbare till musklerna.'),
 ('b) Beskriv hur minst fyra av kroppens organsystem samarbetar när Amir springer. Berätta vad varje organsystem gör. Följ sedan vägen för druvsockret från maten han åt till frukost fram till muskelcellerna i benen. (3 p)','1 p: Fyra organsystem med uppgift, till exempel: matspjälkningssystemet bryter ner maten till druvsocker, andningssystemet tar upp syre, blodomloppet transporterar, nervsystemet styr musklerna, rörelseapparaten utför rörelsen, huden kyler kroppen.<br>1 p: Stärkelsen i maten bryts ner till druvsocker, som tas upp genom tunntarmens vägg till blodet.<br>1 p: Blodet förs till hjärtat som pumpar ut det i det stora kretsloppet. I kapillärerna i benen lämnar druvsockret blodet och går in i muskelcellerna.')],['kropp','musk']),
 ('16. Näringspyramid och bioackumulering (4 p)','I Östersjön finns en näringskedja: växtplankton → djurplankton → strömming → lax. Fisken innehåller miljögiftet dioxin, som är fettlösligt och bryts ner mycket långsamt. Livsmedelsverket råder därför barn, unga och kvinnor som kan bli gravida att begränsa hur ofta de äter vildfångad lax och stor strömming från Östersjön.','',[
 ('a) Förklara med hjälp av näringspyramiden varför det finns mycket färre laxar än strömmingar i Östersjön. (1 p)','1 p: Ungefär 90 % av energin går förlorad mellan varje nivå. Det finns mycket mindre energi kvar högst upp, så det räcker till färre laxar.'),
 ('b) Förklara varför laxen har högre halt av dioxin än strömmingen och planktonen. (2 p)','1 p: Dioxin är fettlösligt och bryts ner mycket långsamt, så det lagras i fettvävnaden.<br>1 p: Laxen äter många strömmingar som redan innehåller dioxin och samlar på sig allt deras gift. Halten ökar för varje steg uppåt i näringskedjan (bioackumulering).'),
 ('c) Rådet gäller stor strömming men inte liten. Förklara varför en stor strömming innehåller mer dioxin än en liten. (1 p)','1 p: En stor strömming är äldre och har ätit plankton under längre tid. Dioxinet har samlats i kroppen under hela livet.')],['eko','gift'])]
page('Omprovet biologi åk 9 – frågor och svar',"Det här är omprovet i biologi åk 9 (genetik, evolution och människokroppen) med svar. Under varje svar står var i materialet du kan läsa mer. Se också [provet med svar](05-provet-med-svar.html).\n",A,fac,B,'/home/claude/site/content/b0-oversikt/06-omprovet-med-svar.md')
print('ok')
