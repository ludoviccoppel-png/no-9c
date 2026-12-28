# Prov fysik åk 7 (7B) – genererar elevversion och facit som PDF (+ md för ev. publicering)
import html
R={'kraft':'Mekanik → Kraft','norm':'Mekanik → Normalkraft','frik':'Mekanik → Friktion','tp':'Mekanik → Tyngdpunkt och stödyta','fart':'Mekanik → Hastighet, fart och acceleration','tro':'Mekanik → Tröghet','newton':'Mekanik → Newtons rörelselagar','fall':'Mekanik → Fritt fall',
'tryck':'Tryck → Vad är tryck?','vatska':'Tryck → Tryck i vätskor','gas':'Tryck → Tryck i gaser',
'varme':'Värme → Värme och temperatur','vkap':'Värme → Värmekapacitet',
'ladd':'Elektromagnetism → Laddning, ström och magneter','krets':'Elektromagnetism → Elektriska kretsar','em':'Elektromagnetism → Elektromagnetism, motor och generator','sak':'Elektromagnetism → Elsäkerhet i hemmet'}
A=[
("Kraft, massa och tyngd. Vilka påståenden stämmer?",["Kraft mäts i newton (N) med en dynamometer.","En kraft kan ändra ett föremåls hastighet eller form.","Massa och tyngd är samma sak och mäts i kilogram.","Ett föremål med massan 5 kg har tyngden ungefär 5 N.","Tyngdkraften verkar bara när föremål rör vid varandra."],"AB",
 "Massa mäts i kg och tyngd (en kraft) i N. 5 kg ger tyngden ca 50 N. Tyngdkraften är en kraft som verkar på avstånd.",['kraft']),
("Normalkraft, friktion och jämvikt. Vilka påståenden stämmer?",["En bok som ligger stilla på ett bord påverkas av tyngdkraften och en lika stor normalkraft.","Friktion behövs för att vi ska kunna gå och bromsa.","Friktionen är alltid lika stor, oavsett underlag.","Ett föremål välter när lodlinjen från tyngdpunkten hamnar utanför stödytan.","Om alla krafter tar ut varandra måste föremålet stå stilla."],"ABD",
 "Friktionen beror på underlaget. När resultanten är noll kan föremålet också röra sig med konstant hastighet.",['norm','frik','tp']),
("Newtons lagar. Vilka påståenden stämmer?",["När bussen bromsar in fortsätter kroppen framåt på grund av trögheten.","Ju större massa ett föremål har, desto större acceleration får det av samma kraft.","Krafter uppträder alltid i par: kraft och en lika stor motkraft.","F = m · a betyder att kraften är massan gånger accelerationen.","En raket behöver luft att trycka mot för att kunna röra sig framåt."],"ACD",
 "Större massa ger mindre acceleration. Raketen trycker ut gaser bakåt och gaserna trycker raketen framåt – det fungerar även i rymden.",['tro','newton']),
("Fart och acceleration. Vilka påståenden stämmer?",["En bil som kör 300 km på 3 timmar har medelfarten 100 km/h.","Acceleration är hur snabbt hastigheten ändras.","En cyklist som håller jämn fart i en kurva accelererar inte.","Ett föremål som faller fritt får ungefär 10 m/s högre fart varje sekund.","Ett pappersklot och ett järnklot faller alltid lika fort på jorden."],"ABD",
 "I en kurva ändras riktningen och därmed hastigheten – det är en acceleration. I luft bromsar luftmotståndet pappersklotet mer; bara i vakuum faller de lika fort.",['fart','fall']),
("Tryck. Vilka påståenden stämmer?",["Tryck = kraft / area.","Samma kraft ger större tryck på en liten yta än på en stor.","1 kPa = 100 Pa.","Skidor minskar trycket mot snön eftersom tyngden fördelas på en större yta.","En vass kniv skär bra eftersom den har stor yta."],"ABD",
 "1 kPa = 1 000 Pa (1 hPa = 100 Pa). En vass kniv har liten yta, vilket ger stort tryck.",['tryck']),
("Tryck i vätskor. Vilka påståenden stämmer?",["Trycket i vatten ökar med ungefär 10 kPa per meter.","Trycket i en vätska verkar bara nedåt.","Lyftkraften är lika stor som tyngden av den vätska som föremålet tränger undan.","I en bred bassäng är trycket på botten större än i en smal, lika djup bassäng.","Ett föremål flyter om lyftkraften kan bli lika stor som dess tyngd."],"ACE",
 "Trycket verkar åt alla håll och beror bara på djupet, inte på hur bred bassängen är.",['vatska']),
("Lufttryck. Vilka påståenden stämmer?",["Normalt lufttryck vid havsytan är ungefär 1 013 hPa.","Lufttrycket är högre uppe på ett högt berg.","Lufttrycket mäts med en barometer.","När man dricker med sugrör blir det övertryck i munnen.","Trycket i ett cykeldäck ökar när det blir kallt."],"AC",
 "Med sugrör blir det undertryck i munnen, och lufttrycket trycker upp drickan. Högre upp finns mindre luft ovanför, så trycket är lägre. När luften blir kallare rör sig partiklarna långsammare och trycket sjunker.",['gas']),
("Värme och temperatur. Vilka påståenden stämmer?",["Temperatur är ett mått på hur snabbt partiklarna rör sig.","I fast form står partiklarna helt stilla.","Värme går av sig själv från ett varmare till ett kallare föremål.","Den absoluta nollpunkten är ungefär −273 °C.","Vatten har låg värmekapacitet och värms därför snabbt."],"ACD",
 "I fast form vibrerar partiklarna på plats. Vatten har hög värmekapacitet – det tar mycket energi att värma det, så det ändrar temperatur långsamt.",['varme','vkap']),
("Hur värme sprids. Vilka påståenden stämmer?",["Metaller är bra värmeledare.","Strömning sker bara i fasta material.","Solens värme når jorden genom strömning.","Kläder med luft emellan, som fleece, isolerar bra eftersom luft är en dålig värmeledare.","Ett element värmer rummet främst genom ledning genom väggarna."],"AD",
 "Solens värme når jorden genom strålning. Strömning sker i vätskor och gaser. Elementet värmer luften, som sprids i rummet genom strömning.",['varme']),
("Laddning och ström. Vilka påståenden stämmer?",["Protoner är positivt laddade och elektroner negativt laddade.","Två negativa laddningar attraherar varandra.","Metaller leder ström bra eftersom elektronerna kan röra sig fritt.","Plast och glas är bra ledare.","Spänning mäts i ampere (A) och ström i volt (V)."],"AC",
 "Det är tvärtom: spänning mäts i volt (V) och ström i ampere (A). Lika laddningar repellerar varandra. Plast och glas är isolatorer.",['ladd']),
("Elektriska kretsar. Vilka påståenden stämmer?",["I en seriekoppling slocknar alla lampor om en lampa skruvas ur.","En amperemeter kopplas parallellt över en lampa.","I en parallellkoppling fortsätter de andra lamporna att lysa om en skruvas ur.","Ohms lag kan skrivas U = R · I.","Seriekopplade batterier ger lägre spänning än ett batteri."],"ACD",
 "Amperemetern kopplas i serie, voltmetern parallellt. Seriekopplade batterier ger högre spänning.",['krets']),
("Magnetism och elsäkerhet. Vilka påståenden stämmer?",["Två nordpoler repellerar varandra.","En elektromagnet kan slås på och av.","Fältlinjerna runt en magnet går från syd till nord.","En säkring bryter strömmen när strömstyrkan blir för hög.","Vid kortslutning blir resistansen mycket hög och strömmen liten."],"ABD",
 "Fältlinjerna går från nord till syd. Vid kortslutning är resistansen låg och strömmen blir stor – det kan börja brinna.",['ladd','em','sak']),
]
B=[
("13. Kraft och rörelse (4 p)","En bil med massan 1 200 kg står still vid ett rödljus. När det blir grönt ökar bilen farten till 20 m/s på 8 sekunder.",None,[
 ("a) Hur stor är bilens acceleration? Visa hur du räknar. (1 p)","1 p: a = ändring av hastighet / tid = 20 / 8 = <b>2,5 m/s²</b>."),
 ("b) Hur stor kraft behövs för den accelerationen? Använd F = m · a. (1 p)","1 p: F = 1 200 · 2,5 = <b>3 000 N</b>."),
 ("c) Senare tvärbromsar bilen. Förklara med Newtons första lag (tröghetslagen) vad som händer med passagerarna, och varför man ska ha bilbälte. (2 p)","1 p: Kroppen vill behålla sin fart (tröghet) och fortsätter framåt när bilen bromsar.<br>1 p: Bilbältet ger den kraft som bromsar kroppen tillsammans med bilen, så att man inte slungas framåt mot ratt, ruta eller stolen framför.")],['fart','newton','tro']),
("14. Tryck (4 p)","En elev med massan 50 kg står i djup snö.",None,[
 ("a) Eleven står i kängor. Sulorna har tillsammans arean 0,05 m². Hur stort är trycket mot snön? Svara i kPa. (2 p)","1 p: Tyngden är 50 · 10 = 500 N.<br>1 p: p = F / A = 500 / 0,05 = 10 000 Pa = <b>10 kPa</b>."),
 ("b) Eleven tar på sig skidor med arean 0,5 m². Hur stort blir trycket nu, och varför sjunker eleven inte lika djupt? (1 p)","1 p: p = 500 / 0,5 = <b>1 000 Pa (1 kPa)</b>. Samma kraft fördelas på en tio gånger större yta, så trycket blir tio gånger mindre."),
 ("c) Eleven dyker senare ner till 15 meters djup i en sjö. Ungefär hur mycket större är vattentrycket där än vid ytan? (1 p)","1 p: Ca 10 kPa per meter: 15 · 10 = <b>150 kPa</b>.")],['tryck','vatska']),
("15. Värme (3 p)","En kall vinterdag har ett metallräcke och ett trästaket samma temperatur. Ändå känns metallräcket mycket kallare när man tar i det.",None,[
 ("Förklara varför. Använd begreppen partiklar, värme och värmeledning. (3 p)","1 p: Räcket och staketet har samma temperatur – partiklarna rör sig lika mycket. Handen är varmare, så värme går från handen till föremålet.<br>1 p: Metall är en bra värmeledare. Partiklarna för snabbt vidare rörelsen, så värmen leds bort från handen fort och handen kyls – det känns kallt.<br>1 p: Trä är en dålig värmeledare och leder bort värmen långsamt, så det känns inte lika kallt.")],['varme']),
("16. Elektriska kretsar (3 p)","Du har ett batteri, två lampor, en strömbrytare och en amperemeter.",None,[
 ("a) Rita ett kopplingsschema där de två lamporna är parallellkopplade, strömbrytaren släcker båda lamporna och amperemetern mäter hela strömmen från batteriet. (2 p)","1 p: Rätt symboler och lamporna parallellkopplade (två grenar).<br>1 p: Strömbrytaren och amperemetern sitter i serie med batteriet i huvudledningen (före förgreningen)."),
 ("b) En av lamporna är kopplad till 6 V och strömmen genom den är 0,5 A. Hur stor är lampans resistans? (1 p)","1 p: R = U / I = 6 / 0,5 = <b>12 Ω</b>.")],['krets']),
("17. Elektromagnetism (3 p)","Ett vindkraftverk har en generator. Elen förs sedan i kraftledningar med mycket hög spänning.",None,[
 ("Förklara hur generatorn ger elektricitet och varför man använder hög spänning i kraftledningarna. (3 p)","1 p: Vinden får en magnet att rotera i (eller nära) en spole. Det varierande magnetfältet inducerar en spänning i spolen – induktion.<br>1 p: Eftersom magneten roterar byter strömmen riktning hela tiden – det blir växelström.<br>1 p: En transformator höjer spänningen. Då blir strömmen mindre och ledningarna blir inte så varma, så mindre energi går förlorad som värme.")],['em']),
]
CSS='''body{font:11pt/1.45 Arial,sans-serif;color:#000;margin:0}h1{font-size:17pt;margin:0 0 .2em}h2{font-size:13pt;border-bottom:1px solid #999;margin-top:1.2em;break-after:avoid}
.q{break-inside:avoid;margin:.8em 0}.q b.t{display:block;margin-bottom:.2em}ul{list-style:none;padding-left:1em;margin:.2em 0}li{margin:.1em 0}
.box{height:7.5em;border:1px solid #bbb;border-radius:4px;margin:.3em 0 .9em}.sub{break-inside:avoid}.svar{background:#f2f7f2;border-left:4px solid #2e9e5b;padding:.35em .6em;margin:.3em 0 .8em;font-size:10pt}
.ref{font-size:9pt;color:#555}.intro{font-size:10.5pt}'''
def doc(facit):
    o=[f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>',
       '<h1>Prov fysik åk 7'+(' – facit och bedömning' if facit else '')+'</h1>',
       '<p class="intro">Kraft och rörelse · Tryck · Värme · Elektricitet och elektromagnetism</p>']
    if not facit: o.append('<p>Namn: ______________________________ &nbsp; Klass: ________</p>')
    o.append('<p class="intro">Provet har två delar och ger totalt 29 poäng. Du får använda miniräknare. Visa hur du räknar och skriv enheten.<br><b>Del A (12 poäng):</b> Flervalsfrågor. Varje fråga har 1–3 påståenden som stämmer. Kryssa i alla påståenden som du tycker stämmer. Du får 1 poäng om du har kryssat alla rätta och inga felaktiga, och 0,5 poäng om du har högst ett missat eller felaktigt kryss.<br><b>Del B (17 poäng):</b> Öppna frågor. Svara med hela meningar och använd fysikaliska begrepp.</p>')
    o.append('<h2>Del A – Flervalsfrågor</h2>')
    for n,(t,alts,rt,why,refs) in enumerate(A,1):
        lis=''.join(f'<li>{("✅" if L in rt else "❌") if facit else "☐"} {L}. {html.escape(a)}</li>' for L,a in zip('ABCDE',alts))
        s=f'<div class="q"><b class="t">{n}. {t}</b><ul>{lis}</ul>'
        if facit: s+=f'<div class="svar"><b>Rätt: {", ".join(rt)}.</b> {why}<div class="ref">Läs: {" · ".join(R[r] for r in refs)}</div></div>'
        o.append(s+'</div>')
    o.append('<h2>Del B – Öppna frågor</h2>')
    for t,intro,tab,subs,refs in B:
        o.append(f'<div class="q" style="break-after:avoid"><b class="t">{t}</b><p>{intro}</p></div>')
        for sq,a in subs:
            o.append(f'<div class="sub"><p>{sq}</p>'+(f'<div class="svar">{a}</div>' if facit else ('<div class="box" style="height:15em"></div>' if 'Rita' in sq else '<div class="box"></div>'))+'</div>')
        if facit: o.append(f'<div class="ref">Läs: {" · ".join(R[r] for r in refs)}</div>')
    if facit: o.append('<h2>Nivåer 1–5 (förslag)</h2><p>Förslag på poänggränser – justera efter klassen.</p><table style="border-collapse:collapse"><tr><th style="padding:2px 14px;border:1px solid #bbb">Nivå</th><th style="padding:2px 14px;border:1px solid #bbb">Poäng</th></tr><tr><td style="padding:2px 14px;border:1px solid #bbb;text-align:center"><b>1</b></td><td style="padding:2px 14px;border:1px solid #bbb">0–7 p</td></tr><tr><td style="padding:2px 14px;border:1px solid #bbb;text-align:center"><b>2</b></td><td style="padding:2px 14px;border:1px solid #bbb">8–13 p</td></tr><tr><td style="padding:2px 14px;border:1px solid #bbb;text-align:center"><b>3</b></td><td style="padding:2px 14px;border:1px solid #bbb">14–19 p</td></tr><tr><td style="padding:2px 14px;border:1px solid #bbb;text-align:center"><b>4</b></td><td style="padding:2px 14px;border:1px solid #bbb">20–24 p</td></tr><tr><td style="padding:2px 14px;border:1px solid #bbb;text-align:center"><b>5</b></td><td style="padding:2px 14px;border:1px solid #bbb">25–29 p</td></tr></table><p>För nivå 4 och 5 bör en del av poängen komma från Del B, där eleven förklarar med egna ord och kemiska/fysikaliska begrepp.</p>')
    return '\n'.join(o)+'</body></html>'
import random
_rng=random.Random(7)
_A=[]
for t,alts,rt,why,refs in A:
    idx=list(range(5)); _rng.shuffle(idx)
    nalts=[alts[i] for i in idx]; nrt=''.join(sorted('ABCDE'[k] for k,i in enumerate(idx) if 'ABCDE'[i] in rt))
    _A.append((t,nalts,nrt,why,refs))
A=_A
print([x[2] for x in A])
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    for f,name in [(False,'Prov fysik ak7 7B'),(True,'Prov fysik ak7 7B facit')]:
        pg.set_content(doc(f)); pg.pdf(path=f'/home/claude/gen/fys7/{name}.pdf',format='A4',margin={'top':'16mm','bottom':'16mm','left':'18mm','right':'18mm'},
          display_header_footer=True,header_template='<span></span>',footer_template='<div style="font-size:8pt;width:100%;text-align:center"><span class="pageNumber"></span>/<span class="totalPages"></span></div>')
    b.close()
print('ok')
