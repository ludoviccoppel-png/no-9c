from playwright.sync_api import sync_playwright
def svg(n,w): s=open(f'/home/claude/site/img/{n}.svg').read(); return s.replace('<svg ',f'<svg width="{w}" ',1)
L=lambda n=1:'<div class="l"></div>'*n
CSS='''body{font:11pt/1.45 Arial,sans-serif;color:#111;margin:0}h1{font-size:24pt;margin:0}
h2{font-size:14pt;background:#e3f1f8;border-left:6px solid #2a8ab0;padding:4px 8px;margin:1.1em 0 .5em;break-after:avoid}
h2.v{background:#fbe7e4;border-left-color:#c0392b}h3{font-size:12pt;margin:.8em 0 .3em;break-after:avoid}
.box{border:1px solid #9cc;border-radius:8px;padding:8px 12px;margin:.5em 0;break-inside:avoid;background:#fafdff}
.box.v{border-color:#e6b0a8;background:#fffaf9}.l{border-bottom:1px solid #aaa;height:1.6em}.q{break-inside:avoid;margin:.6em 0}
table{border-collapse:collapse;width:100%}td,th{border:1px solid #888;padding:5px 7px;vertical-align:top}th{background:#f2f2f2;text-align:left}
.cover{text-align:center;padding-top:70px;break-after:page}.fac{font-size:10pt}.fac li{margin:.2em 0}.pb{break-before:page}'''
h=f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="cover"><h1>Repetition</h1><p style="font-size:16pt">Tryck och värme</p><p>inför läxförhöret</p>
<div style="margin:40px auto">{svg('fys_varmespridning',520)}</div>
<p style="font-size:13pt">Namn: ______________________________ &nbsp; Klass: ______</p>
<p style="font-size:10pt;color:#444;margin-top:30px">Läs i Titano Fysik: tryck sid. 59–72, värme sid. 23–31 och 34–37. Facit finns sist i häftet.</p></div>

<h2>Del 1 – Tryck: det viktigaste</h2>
<div class="box"><b>Tryck = kraft / area</b> &nbsp; p = F / A<br>
Tryck mäts i <b>pascal (Pa)</b>: 1 Pa = 1 N/m². &nbsp; 1 hPa = 100 Pa &nbsp; 1 kPa = 1 000 Pa<br>
Tyngd (N) = massa (kg) · 10<br>
<b>Liten yta → stort tryck</b> (spik, kniv). <b>Stor yta → litet tryck</b> (skidor, snöskor).</div>
<div class="box"><b>Tryck i vätskor:</b> trycket ökar med djupet, ca <b>10 kPa per meter</b>, och verkar åt alla håll. Det beror bara på djupet.<br>
<b>Kommunicerande kärl:</b> vätskan ställer sig på samma höjd – därför ger ett vattentorn tryck i kranarna.<br>
<b>Arkimedes princip:</b> lyftkraften = tyngden av den undanträngda vätskan. Lyftkraft ≥ tyngd → föremålet flyter.</div>
<div class="box"><b>Tryck i gaser:</b> normalt lufttryck ≈ <b>1 013 hPa</b> och lägre ju högre upp man kommer. Mäts med <b>barometer</b>.<br>
<b>Övertryck</b> = högre tryck än lufttrycket (cykeldäck). <b>Undertryck</b> = lägre (sugrör, dammsugare).<br>
Kall gas → partiklarna rör sig långsammare → lägre tryck i en sluten behållare.</div>

<h2>Del 2 – Tryck: öva</h2>
<h3>A. Räkna (visa uträkning och skriv enhet)</h3>
{''.join(f'<div class="q">{i}. {t}{L(2)}</div>' for i,t in enumerate([
'En låda väger 300 N och står på en yta på 0,5 m². Hur stort är trycket?',
'En elev med massan 60 kg står på båda fötterna. Skorna har tillsammans arean 0,04 m². Hur stort är trycket i kPa?',
'Samma elev tar på sig snöskor med arean 0,3 m². Hur stort blir trycket nu?',
'Hur stort är trycket på 8 meters djup? (Lufttrycket vid havsytan är ca 100 kPa.)',
'Räkna om: 2 500 Pa = ____ kPa &nbsp;&nbsp; 1 013 hPa = ____ Pa'],1))}
<h3>B. Förklara</h3>
{''.join(f'<div class="q">{i}. {t}{L(n)}</div>' for i,(t,n) in enumerate([
('Varför är en vass kniv lättare att skära med än en slö?',2),
('Varför byggs en damm tjockare längst ner?',2),
('En stålbåt flyter men en stålkula sjunker. Förklara med Arkimedes princip.',3),
('Varför slår öronen lock när man åker upp i ett högt berg eller i ett flygplan?',2),
('Hur kan du dricka med sugrör? Använd ordet undertryck.',2)],6))}

<h2 class="v pb">Del 3 – Värme: det viktigaste</h2>
<div class="box v"><b>Temperatur</b> = mått på hur snabbt partiklarna rör sig (°C, termometer).<br>
<b>Värme</b> = energi som flyttas från något varmare till något kallare (joule).<br>
<b>Absoluta nollpunkten</b> ≈ −273 °C – då står partiklarna helt stilla.</div>
<div style="text-align:center">{svg('fys_tillstand',480)}</div>
<div class="box v"><b>Värme sprids på tre sätt:</b><br>
1. <b>Ledning</b> – partiklarna knuffar på varandra. Metaller leder bra, trä och luft dåligt.<br>
2. <b>Strömning</b> – i vätskor och gaser; varmt blandas med kallt (elementet värmer luften).<br>
3. <b>Strålning</b> – ljus från en varm källa (solen) blir värme när det träffar något.</div>
<div class="box v"><b>Värmekapacitet</b> = hur mycket energi ett ämne kan lagra. Vatten har <b>hög</b> värmekapacitet: samma energi gör järn ca 9 gånger varmare än vatten. Därför ändrar havet temperatur långsamt.</div>

<h2 class="v">Del 4 – Värme: öva</h2>
<h3>C. Para ihop begrepp och förklaring</h3>
<table><tr><th>Begrepp</th><th>Bokstav</th><th>Förklaring</th></tr>
{''.join(f'<tr><td>{a}</td><td style="width:60px"></td><td>{b}</td></tr>' for a,b in [
('1. Temperatur','A. Värme sprids när varm vätska eller gas blandas med kall'),
('2. Värme','B. Värme sprids med ljus från en varm källa'),
('3. Ledning','C. Mått på hur snabbt partiklarna rör sig'),
('4. Strömning','D. Hur mycket energi ett ämne kan lagra'),
('5. Strålning','E. Energi som flyttas från varmt till kallt'),
('6. Värmekapacitet','F. Partiklarna knuffar rörelsen vidare till varandra')])}</table>
<h3>D. Rätt eller fel?</h3>
<table>{''.join(f'<tr><td>{i}. {t}</td><td style="width:40px">R ☐</td><td style="width:40px">F ☐</td></tr>' for i,t in enumerate([
'I fast form står partiklarna helt stilla.','Kyla går från snöbollen in i handen.','En termos isolerar med hjälp av luft eller vakuum.',
'Ett badkar med 40 °C vatten innehåller mer energi än en brinnande tändsticka.','Solens värme når jorden genom strömning.','Is flyter på vatten.'],1))}</table>
<h3>E. Förklara</h3>
{''.join(f'<div class="q">{i}. {t}{L(n)}</div>' for i,(t,n) in enumerate([
('Varför känns en järnstav kallare än en trästav, fast de har samma temperatur?',3),
('Varför håller en fleecetröja dig varm?',2),
('Varför är det ofta svalare vid havet en varm sommardag?',2),
('Beskriv hur partiklarna rör sig när is smälter och sedan kokar.',3)],11))}

<h2 class="pb">Facit</h2><div class="fac">
<b>A.</b><ol><li>p = 300 / 0,5 = 600 Pa</li><li>F = 600 N; p = 600 / 0,04 = 15 000 Pa = 15 kPa</li><li>p = 600 / 0,3 = 2 000 Pa (2 kPa)</li><li>Vattnet: 8 · 10 = 80 kPa. Plus lufttrycket ca 100 kPa = ca 180 kPa</li><li>2,5 kPa; 101 300 Pa</li></ol>
<b>B.</b><ol start="6"><li>Eggen har mycket liten yta, så samma kraft ger stort tryck.</li><li>Trycket i vattnet ökar med djupet, så det är störst längst ner.</li><li>Båten är ihålig och tränger undan mycket vatten – lyftkraften blir lika stor som båtens tyngd. Kulan tränger undan lite vatten, så lyftkraften är mindre än tyngden.</li><li>Lufttrycket utanför sjunker men trycket inne i örat är kvar, så trumhinnan buktar ut.</li><li>Du suger ut luft så att det blir undertryck i sugröret. Lufttrycket på ytan trycker upp drickan.</li></ol>
<b>C.</b> 1–C, 2–E, 3–F, 4–A, 5–B, 6–D<br>
<b>D.</b> 1 F (de vibrerar på plats), 2 F (värme går från handen till snöbollen), 3 R, 4 R, 5 F (strålning), 6 R<br>
<b>E.</b><ol start="11"><li>Järn leder värme mycket bättre än trä. Värmen leds snabbt bort från handen, så handen kyls och det känns kallt.</li><li>Mellan fibrerna finns luft, som leder värme dåligt.</li><li>Vatten har hög värmekapacitet och värms långsammare än land.</li><li>Partiklarna rör sig snabbare och snabbare: i isen vibrerar de på plats, när isen smälter börjar de glida förbi varandra, och när vattnet kokar får de så mycket energi att de lämnar vätskan som gas.</li></ol></div>
</body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.set_content(h)
    pg.pdf(path='/home/claude/site/pdf/repetition-tryck-och-varme.pdf',format='A4',margin={'top':'15mm','bottom':'15mm','left':'17mm','right':'17mm'},display_header_footer=True,header_template='<span></span>',footer_template='<div style="font-size:8pt;width:100%;text-align:center"><span class="pageNumber"></span>/<span class="totalPages"></span></div>')
    b.close()
