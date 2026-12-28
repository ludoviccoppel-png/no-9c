# Prov kemi åk 9 (9C) – genererar elevversion och facit som PDF (+ md för ev. publicering)
import html
R={'atom':'Periodiska systemet och kemisk bindning → Atomen','ps':'→ Periodiska systemet','bind':'→ Kemisk bindning','sam1':'→ Sammanfattning',
   'reak':'Kemiska reaktioner','form':'→ Reaktionsformler','syra':'Syror och baser','ph':'→ pH visar hur surt det är','ind':'→ Indikatorer',
   'jon':'→ Surt och basiskt beror på joner','bas':'→ Baser bildar hydroxidjoner','vatten':'Rep. Vatten och organisk kemi → Vatten, vätebindning och partikelmodell','org':'→ Organisk kemi',
   'ester':'→ Estrar','mat':'→ Matens kemi','losn':'Grundkemi → Lösningar och blandningar',
   'salt1':'Salter → Salter består av joner','salt2':'→ Framställning av salter','salt3':'→ Identifiering och löslighet','tab':'→ Joner och periodiska systemet (tabellerna)'}
A=[
("Atomen. Vilka påståenden stämmer?",["Atomnumret talar om hur många protoner atomen har.","Neutronerna i atomkärnan är negativt laddade.","En natriumatom har 11 elektroner.","Valenselektronerna är elektronerna i det innersta skalet.","Alla atomer av samma grundämne har lika många neutroner."],"AC",
 "Neutroner är oladdade. Valenselektronerna sitter i det yttersta skalet. Atomer av samma grundämne har lika många protoner, men antalet neutroner kan variera (isotoper).",['atom','sam1']),
("Periodiska systemet och grundämnesfamiljer. Vilka påståenden stämmer?",["Perioden (raden) visar hur många elektronskal atomen har.","Kalium reagerar häftigare med vatten än litium.","Halogenerna tar gärna upp en elektron.","Ädelgaserna reagerar lätt, eftersom de har ett fullt yttersta skal.","Alkalimetallerna har två valenselektroner."],"ABC",
 "Längre ned i gruppen sitter valenselektronen längre från kärnan och släpper lättare. Ädelgaserna reagerar nästan inte alls just för att skalet är fullt. Alkalimetallerna har en valenselektron.",['ps','sam1']),
("Kemisk bindning. Vilka påståenden stämmer?",["I natriumklorid hålls jonerna ihop av jonbindning.","I en vattenmolekyl delar atomerna på elektronpar (molekylbindning).","I en metallbindning delar atomerna elektronpar två och två.","Jonbindning bildas oftast mellan två icke-metaller.","I en kvävemolekyl (N₂) delar atomerna på tre elektronpar (trippelbindning)."],"ABE",
 "I en metallbindning finns ett gemensamt ”moln” av fria elektroner. Jonbindning bildas mellan en metall och en icke-metall.",['bind','sam1']),
("Joner. Vilka påståenden stämmer?",["En magnesiumatom som lämnar ifrån sig två elektroner blir jonen Mg²⁺.","En kloratom som tar upp en elektron blir jonen Cl⁻.","En jon är alltid oladdad.","Sulfatjonen består av en enda atom.","En positiv jon har fler elektroner än protoner."],"AB",
 "En jon är laddad. Sulfatjonen SO₄²⁻ är en sammansatt jon av flera atomer. En positiv jon har färre elektroner än protoner.",['jon','salt1']),
("Kemiska reaktioner. Vilka påståenden stämmer?",["När magnesium brinner bildas ett nytt ämne, magnesiumoxid.","När is smälter sker en kemisk reaktion.","I en kemisk reaktion finns lika många atomer av varje slag före och efter reaktionen.","När kol brinner med gott om syre bildas koldioxid.","Koloxid (kolmonoxid) är ofarlig att andas in."],"ACD",
 "Smältning är en fysikalisk omvandling – det är fortfarande vatten. Koloxid är mycket giftig, eftersom den fastnar på de röda blodkropparna i stället för syret.",['reak']),
("Reaktionsformler. Vilka reaktionsformler är rätt balanserade?",["2H₂ + O₂ → 2H₂O","Mg + O₂ → MgO","C + O₂ → CO₂","Na + Cl₂ → NaCl","H₂ + O₂ → H₂O"],"AC",
 "Räkna atomerna på båda sidor. Rätt är 2Mg + O₂ → 2MgO och 2Na + Cl₂ → 2NaCl. I H₂ + O₂ → H₂O finns två syreatomer före men bara en efter.",['form']),
("Syror och baser. Vilka påståenden stämmer?",["Syror ger vätejoner (H⁺) när de löses i vatten.","Baser ger vätejoner (H⁺) när de löses i vatten.","En lösning med pH 3 är surare än en lösning med pH 5.","Ättiksyra är en stark syra.","BTB blir gul i en basisk lösning."],"AC",
 "Baser ger hydroxidjoner (OH⁻). Ättiksyra är en svag syra, eftersom bara en del av molekylerna delas upp i joner. BTB är gul i sur, grön i neutral och blå i basisk lösning.",['jon','bas','ph','ind']),
("Neutralisation. Vilka påståenden stämmer?",["Vid en neutralisation reagerar vätejoner och hydroxidjoner och bildar vatten.","En neutral lösning har pH 7.","En utspädd syra är alltid en svag syra.","När man blandar saltsyra och natriumhydroxid bildas natriumklorid och vatten.","pH-skalan går från 0 till 7."],"ABD",
 "Utspädd/koncentrerad handlar om hur mycket vatten syran är löst i, stark/svag om hur mycket den delas upp i joner. pH-skalan går från 0 till 14.",['bas','ph','salt2']),
("Vatten. Vilka påståenden stämmer?",["Vattenmolekylen är en dipol – den har en svagt positiv och en svagt negativ sida.","Vätebindningar gör att vatten har ovanligt hög kokpunkt.","Is har högre densitet än flytande vatten.","Olja löser sig i vatten, eftersom båda är vätskor.","Fasta ämnen löser sig oftast bättre i kallt vatten än i varmt."],"AB",
 "Is har lägre densitet och flyter. Olja är opolär och löser sig inte i det polära vattnet (lika löser lika). Fasta ämnen löser sig oftast bättre i varmt vatten.",['vatten','salt3']),
("Organisk kemi. Vilka påståenden stämmer?",["En kolatom bildar alltid fyra bindningar.","Eten (C₂H₄) är ett mättat kolväte.","Butan och isobutan är isomerer – de har samma molekylformel men olika struktur.","Alkoholer känns igen på karboxylgruppen (–COOH).","När etanol reagerar med luftens syre kan det bildas ättiksyra (etansyra)."],"ACE",
 "Eten har en dubbelbindning och är omättat. Alkoholer har en hydroxylgrupp (–OH) – karboxylgruppen finns i de organiska syrorna.",['org']),
("Salter. Vilka påståenden stämmer?",["Salter består av positiva och negativa joner.","Formeln för kalciumklorid är CaCl₂.","Salter av svavelsyra kallas nitrater.","Syra + metall → salt + vätgas.","En fast saltkristall leder elektrisk ström."],"ABD",
 "Svavelsyra ger sulfater, salpetersyra ger nitrater. Jonerna i en fast kristall sitter fast och kan inte röra sig – först när saltet löses i vatten leder lösningen ström.",['salt1','salt2','tab']),
("Lösningar och identifiering av salter. Vilka påståenden stämmer?",["En lösning är genomskinlig, men den kan vara färgad.","I en uppslamning är jonerna jämnt fördelade i vätskan.","Lågfärgen kan avslöja vilken positiv jon ett salt innehåller.","Silvernitrat ger en vit fällning med kloridjoner.","Gaser löser sig bättre i varmt vatten än i kallt."],"ACD",
 "I en uppslamning svävar olösta bitar som sjunker eller flyter upp. Gaser löser sig bättre i kallt vatten – därför kan det bli syrebrist för fiskar när vattnet blir varmt.",['salt3','losn']),
("Estrar. Vilka påståenden stämmer?",["En ester bildas när en alkohol och en syra reagerar.","När en ester bildas frigörs det också koldioxid.","Etylacetat är en ester som används som lösningsmedel i färg, lack och lim.","En katalysator förbrukas när den får en reaktion att gå snabbare.","Fett är estrar av glycerol och fettsyror."],"ACE",
 "Förutom estern bildas vatten, inte koldioxid. En katalysator får reaktionen att gå snabbare utan att själv förbrukas eller förändras.",['ester']),
("Matens kemi. Vilka påståenden stämmer?",["Glukos och fruktos är isomerer – samma molekylformel men olika struktur.","Stärkelse och cellulosa är disackarider.","Omättade fettsyror har minst en dubbelbindning mellan två kolatomer.","Proteiner innehåller kväve, till skillnad från kolhydrater och fett.","Fett innehåller mindre energi än samma mängd kolhydrat."],"ACD",
 "Stärkelse och cellulosa är polysackarider (många sockerringar), sackaros och laktos är disackarider. Fett innehåller mer än dubbelt så mycket energi som samma mängd kolhydrat.",['mat']),
]
B=[
("13. Atomer och joner (4 p)","Klor har atomnummer 17 och natrium har atomnummer 11.",None,[
 ("a) Hur är elektronerna fördelade i skalen i en kloratom? Hur många valenselektroner har den? (1 p)","1 p: 2, 8, 7 (K-, L- och M-skalet). 7 valenselektroner."),
 ("b) Natrium och klor reagerar mycket lätt med varandra. Förklara varför och vad som bildas. Använd begreppen valenselektron, jon och jonbindning. (3 p)",
  "1 p: Natrium har en valenselektron som det lätt lämnar ifrån sig och blir en positiv natriumjon Na⁺ (fullt yttersta skal).<br>1 p: Klor har sju valenselektroner och tar gärna upp en elektron och blir en negativ kloridjon Cl⁻ (fullt yttersta skal).<br>1 p: De motsatta laddningarna drar till sig varandra – jonbindning. Saltet natriumklorid (NaCl) bildas, en kristall av Na⁺ och Cl⁻.")],['atom','bind','salt1']),
("14. Formler för salter (3 p)","Använd jontabellerna och skriv formeln för saltet. 0,5 p per rätt formel.",None,[
 ("a) kaliumklorid &nbsp; b) magnesiumoxid &nbsp; c) aluminiumklorid &nbsp; d) kalciumnitrat &nbsp; e) natriumsulfat &nbsp; f) kalciumkarbonat",
  "a) KCl &nbsp; b) MgO &nbsp; c) AlCl₃ &nbsp; d) Ca(NO₃)₂ &nbsp; e) Na₂SO₄ &nbsp; f) CaCO₃<br>0,5 p per rätt formel. Laddningarna ska ta ut varandra.")],['tab','salt1']),
("15. Framställning av salter (4 p)","Du ska framställa saltet kopparsulfat i skolans labb.",None,[
 ("a) Vilka två ämnen kan du använda? Skriv reaktionen både med ord och med kemiska formler. (2 p)",
  "1 p: Svavelsyra + kopparoxid → kopparsulfat + vatten.<br>1 p: H₂SO₄ + CuO → CuSO₄ + H₂O (eller med joner: 2H⁺ + SO₄²⁻ + CuO → Cu²⁺ + SO₄²⁻ + H₂O)."),
 ("b) Kopparsulfatet är löst i vattnet. Hur får du fram fasta kristaller? Hur kan du visa att lösningen innehåller sulfatjoner? (2 p)",
  "1 p: Låt vattnet avdunsta (t.ex. värm försiktigt) så att kristaller bildas.<br>1 p: Tillsätt bariumklorid – det bildas en vit fällning av bariumsulfat (BaSO₄) om det finns sulfatjoner.")],['salt2','salt3']),
("16. Vatten, alkoholer och löslighet (3 p)","Etanol (C₂H₅OH) blandas lätt med vatten, men om du häller olja i vatten lägger oljan sig ovanpå.",None,[
 ("Förklara skillnaden. Använd begreppen dipol (polär), vätebindning och ”lika löser lika”. (3 p)",
  "1 p: Vattenmolekylen är en dipol (polär) och vattenmolekylerna håller ihop med vätebindningar.<br>1 p: Etanol har en hydroxylgrupp (–OH) som är polär och kan bilda vätebindningar med vattnet. Kolkedjan är kort, så etanolen löser sig bra.<br>1 p: Olja består av långa opolära kolkedjor som inte kan bilda vätebindningar med vattnet. Polärt löser polärt och opolärt löser opolärt – lika löser lika.")],['vatten','org']),
("17. Neutralisation (3 p)","I en bägare finns saltsyra med några droppar BTB. Du droppar försiktigt i natriumhydroxid och rör om.",None,[
 ("Beskriv hur färgen ändras och förklara vad som händer med jonerna. Skriv också reaktionsformeln. (3 p)",
  "1 p: Färgen går från gul (sur) till grön (neutral, pH 7) och blir blå om man droppar i för mycket bas.<br>1 p: Vätejonerna från syran reagerar med hydroxidjonerna från basen och bildar vatten: H⁺ + OH⁻ → H₂O. Natrium- och kloridjonerna blir kvar i lösningen (natriumklorid).<br>1 p: HCl + NaOH → NaCl + H₂O (eller H⁺ + Cl⁻ + Na⁺ + OH⁻ → Na⁺ + Cl⁻ + H₂O).")],['ind','bas','salt2']),
("18. Estrar och fett (3 p)","Fett är en ester. Matolja innehåller mycket omättade fettsyror, medan smör innehåller mycket mättade fettsyror.",None,[
 ("a) Vilka två slags ämnen bildar en ester? Vilka ämnen bildar fett? (1 p)","1 p: En alkohol och en syra. Fett bildas av alkoholen glycerol och fettsyror (och det bildas vatten)."),
 ("b) Förklara skillnaden mellan en mättad och en omättad fettsyra. Varför rekommenderas omättat fett framför mättat? (2 p)",
  "1 p: En mättad fettsyra har bara enkelbindningar mellan kolatomerna. En omättad har en (eller flera) dubbelbindningar.<br>1 p: Mycket mättat fett anses höja halten kolesterol i blodet, vilket ökar risken för hjärt- och kärlsjukdomar. Omättat fett sänker kolesterolhalten.")],['ester','mat']),
]
CSS='''body{font:11pt/1.45 Arial,sans-serif;color:#000;margin:0}h1{font-size:17pt;margin:0 0 .2em}h2{font-size:13pt;border-bottom:1px solid #999;margin-top:1.2em;break-after:avoid}
.q{break-inside:avoid;margin:.8em 0}.q b.t{display:block;margin-bottom:.2em}ul{list-style:none;padding-left:1em;margin:.2em 0}li{margin:.1em 0}
.box{height:7.5em;border:1px solid #bbb;border-radius:4px;margin:.3em 0 .9em}.sub{break-inside:avoid}.svar{background:#f2f7f2;border-left:4px solid #2e9e5b;padding:.35em .6em;margin:.3em 0 .8em;font-size:10pt}
.ref{font-size:9pt;color:#555}.intro{font-size:10.5pt}'''
def doc(facit):
    o=[f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>',
       '<h1>Prov kemi åk 9'+(' – facit och bedömning' if facit else '')+'</h1>',
       '<p class="intro">Periodiska systemet och kemisk bindning · Kemiska reaktioner · Syror och baser · Vatten och organisk kemi · Estrar och matens kemi · Salter</p>']
    if not facit: o.append('<p>Namn: ______________________________ &nbsp; Klass: ________</p>')
    o.append('<p class="intro">Provet har två delar och ger totalt 34 poäng. Du får använda periodiska systemet och tabellerna över joner, syror och baser.<br><b>Del A (14 poäng):</b> Flervalsfrågor. Varje fråga har 1–3 påståenden som stämmer. Kryssa i alla påståenden som du tycker stämmer. Du får 1 poäng om du har kryssat alla rätta och inga felaktiga, och 0,5 poäng om du har högst ett missat eller felaktigt kryss.<br><b>Del B (20 poäng):</b> Öppna frågor. Svara med hela meningar och använd kemiska begrepp.</p>')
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
            o.append(f'<div class="sub"><p>{sq}</p>'+(f'<div class="svar">{a}</div>' if facit else '<div class="box"></div>')+'</div>')
        if facit: o.append(f'<div class="ref">Läs: {" · ".join(R[r] for r in refs)}</div>')
    if facit: o.append('<h2>Nivåer 1–5 (förslag)</h2><p>Förslag på poänggränser – justera efter klassen.</p><table style="border-collapse:collapse"><tr><th style="padding:2px 14px;border:1px solid #bbb">Nivå</th><th style="padding:2px 14px;border:1px solid #bbb">Poäng</th></tr><tr><td style="padding:2px 14px;border:1px solid #bbb;text-align:center"><b>1</b></td><td style="padding:2px 14px;border:1px solid #bbb">0–8 p</td></tr><tr><td style="padding:2px 14px;border:1px solid #bbb;text-align:center"><b>2</b></td><td style="padding:2px 14px;border:1px solid #bbb">9–15 p</td></tr><tr><td style="padding:2px 14px;border:1px solid #bbb;text-align:center"><b>3</b></td><td style="padding:2px 14px;border:1px solid #bbb">16–22 p</td></tr><tr><td style="padding:2px 14px;border:1px solid #bbb;text-align:center"><b>4</b></td><td style="padding:2px 14px;border:1px solid #bbb">23–28 p</td></tr><tr><td style="padding:2px 14px;border:1px solid #bbb;text-align:center"><b>5</b></td><td style="padding:2px 14px;border:1px solid #bbb">29–34 p</td></tr></table><p>För nivå 4 och 5 bör en del av poängen komma från Del B, där eleven förklarar med egna ord och kemiska/fysikaliska begrepp.</p>')
    return '\n'.join(o)+'</body></html>'
import random
_rng=random.Random(9)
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
    for f,name in [(False,'Prov kemi ak9 9C'),(True,'Prov kemi ak9 9C facit')]:
        pg.set_content(doc(f)); pg.pdf(path=f'/home/claude/gen/kemi9/{name}.pdf',format='A4',margin={'top':'16mm','bottom':'16mm','left':'18mm','right':'18mm'},
          display_header_footer=True,header_template='<span></span>',footer_template='<div style="font-size:8pt;width:100%;text-align:center"><span class="pageNumber"></span>/<span class="totalPages"></span></div>')
    b.close()
print('ok')
