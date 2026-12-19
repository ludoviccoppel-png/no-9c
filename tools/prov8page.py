import re
exec(open('ovn8page.py').read().split('src=open')[0])
qs=[]
for line in open('prov8a.txt'):
    k,v=line.rstrip('\n').split('|',1)
    if k=='Q': qs.append({'t':v,'a':[]})
    else: qs[-1]['a'].append((v,k=='+'))
B=[
 ('13. Syret och cellandningen (5 p)','*Sara springer ett lopp på idrottslektionen. Musklerna i hennes ben behöver mycket syre.*',[
  ('a) Beskriv syrets väg från luften till en muskelcell i benet. Använd begreppen lungblåsor, kapillärer, röda blodkroppar, hjärtat och det lilla och det stora kretsloppet. (3 p)',
   '1 p: Luften går ner till lungblåsorna, där syret går över genom de tunna väggarna till blodet i kapillärerna och binds till de röda blodkropparna.<br>1 p: Det syrerika blodet går i det lilla kretsloppet tillbaka till hjärtat, som pumpar ut det i det stora kretsloppet.<br>1 p: Blodet förs i artärer ut till benet. I kapillärerna vid muskeln lämnar syret blodet och går in i muskelcellen.'),
  ('b) Förklara varför Saras puls och andning ökar när hon springer. Koppla din förklaring till cellandningen. (2 p)',
   '1 p: Cellandning: druvsocker + syre → koldioxid + vatten + energi. Musklerna behöver mer energi när hon springer, så cellandningen ökar.<br>1 p: Då behövs mer syre och mer koldioxid bildas. Hjärtat slår fortare (pulsen ökar) och andningen ökar för att föra fram mer syre och föra bort koldioxiden.')],
  ['andn','blodo','blod','foto']),
 ('14. Kroppens försvar (4 p)','*Elias har fått halsont och feber. Bakterier har tagit sig förbi kroppens yttre försvar.*',[
  ('a) Beskriv hur kroppens inre försvar bekämpar bakterierna. Använd begreppen ätarceller, T-celler, B-celler och antikroppar. (2 p)',
   '1 p: Ätarcellerna äter upp bakterier. T-cellerna känner igen inkräktarna och larmar B-cellerna.<br>1 p: B-cellerna tillverkar antikroppar som binder till bakterierna så att de förstörs. Minnesceller gör att kroppen känner igen bakterien nästa gång.'),
  ('b) Elias kompis Nora har också halsont, men hos henne orsakas det av ett virus. Läkaren säger att antibiotika inte hjälper. Förklara varför antibiotika inte hjälper Nora, och varför det är ett problem om man använder antibiotika i onödan. (2 p)',
   '1 p: Antibiotika verkar bara mot bakterier. Virus förökar sig inne i kroppens celler och påverkas inte av antibiotika.<br>1 p: Används antibiotika i onödan kan bakterier bli resistenta, så att antibiotikan inte längre fungerar när den verkligen behövs.')],
  ['fors']),
 ('15. Menscykel och befruktning (4 p)','',[
  ('a) Beskriv vad som händer i livmodern och äggstockarna under en menscykel. Ta med livmoderslemhinnan, ägglossning och mens. (2 p) Förklara också varför det är svårt att veta exakt när ett samlag kan leda till graviditet. (1 p)',
   '1 p: Livmoderslemhinnan byggs upp samtidigt som ett ägg mognar i äggstocken. Ungefär dag 14 sker ägglossning: ägget lossnar och går in i äggledaren.<br>1 p: Blir ägget inte befruktat stöts slemhinnan ut – det är mensen – och en ny cykel börjar.<br>1 p: Spermierna kan leva flera dygn i kroppen och vänta på ägglossningen, och cykeln är inte alltid lika lång.'),
  ('b) Förklara skillnaden mellan hur enäggstvillingar och tvåäggstvillingar bildas. (1 p)',
   '1 p: Enäggstvillingar kommer från ett befruktat ägg som delar sig i två individer (samma gener). Tvåäggstvillingar bildas när två ägg befruktas av var sin spermie.')],
  ['mens','horm']),
 ('16. Preventivmedel, smittskydd och samtycke (4 p)','*Alex och Kim har varit tillsammans ett tag. Kim använder p-piller.*',[
  ('a) Alex tycker att de inte behöver använda kondom, eftersom Kim tar p-piller. Förklara vad p-piller skyddar mot och vad kondom skyddar mot, och varför kondom ändå kan behövas. (2 p)',
   '1 p: P-piller innehåller hormoner som hindrar ägglossningen och skyddar bara mot graviditet.<br>1 p: Kondom skyddar både mot graviditet och mot könssjukdomar, till exempel klamydia. Därför behövs kondom, till exempel om någon av dem kan ha en könssjukdom utan att veta om det.'),
  ('b) Många könssjukdomar ger inga symtom. Förklara vad smittskyddslagen säger och varför den är viktig för att stoppa smittspridning. (1 p)',
   '1 p: Den som misstänker att hen har smittats av vissa könssjukdomar måste testa sig och berätta vem hen kan ha smittat, så att vården kan kontakta dem. Då hittas smittade som inte har symtom och smittan stoppas.'),
  ('c) En kväll vill Kim plötsligt sluta. Alex säger: ”Men du sa ju ja förut.” Förklara vad samtycke innebär och vad samtyckeslagen säger om den här situationen. (1 p)',
   '1 p: Samtycke betyder att båda frivilligt vill och visar det, och man får alltid ändra sig. Enligt samtyckeslagen måste sex vara frivilligt hela tiden – när Kim vill sluta ska Alex sluta. Att hon sa ja förut gäller inte längre.')],
  ['prev','smit','sex','umo'])]
rA=[['cell'],['skel'],['andn'],['blodo'],['blod'],['fors'],['fors'],['nerv','horm'],['hals'],['mens','horm'],['mens','prev','smit'],['sex','umo']]
o=["---\ntitle: Provet biologi åk 8 – frågor och svar\n---",
"Det här är biologiprovet i åk 8 (människokroppen, sexualitet, relationer och samtycke) med svar. Under varje svar står var i materialet du kan läsa mer.\n",
"- **Del A (12 poäng):** flervalsfrågor. Varje fråga har 1–3 påståenden som stämmer. Du får 1 poäng om du har kryssat alla rätta och inga felaktiga, och 0,5 poäng om du har högst ett missat eller felaktigt kryss.",
"- **Del B (17 poäng):** öppna frågor. Svara med hela meningar och använd biologiska begrepp.\n",
"Se också [övningsprovet](05-ovningsprov.html) och [vad provet handlar om](04-prov-biologi-ak8.html).\n","## Del A – Flervalsfrågor\n"]
for i,q in enumerate(qs,1):
    o.append(f"**{i}. {q['t']}**\n")
    for L,(a,c) in zip('ABCDE',q['a']): o.append(f"- {L}. {a}")
    rätt=', '.join(L for L,(a,c) in zip('ABCDE',q['a']) if c)
    lst=''.join(f"<li>{'✅' if c else '❌'} {L}. {a}</li>" for L,(a,c) in zip('ABCDE',q['a']))
    o.append(f"\n<details><summary>Visa svar</summary><p><b>Rätt: {rätt}</b></p><ul style=\"list-style:none;padding-left:0\">{lst}</ul>{ref(rA[i-1])}</details>\n")
o.append("## Del B – Öppna frågor\n")
for t,intro,subs,r in B:
    o.append(f"**{t}**\n")
    if intro: o.append(intro+"\n")
    for sq,a in subs:
        o+= [sq+"\n","<details><summary>Visa bedömning</summary><p>"+a+"</p></details>\n"]
    o.append(ref(r)+"\n")
open('/home/claude/site/content/b8-oversikt/06-provet-med-svar.md','w').write("\n".join(o))
print(len(qs))
