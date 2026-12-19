import re
E='../b7-evolution/'; K='../b7-ekologi/'
P={'samband':(K+'03-samband-i-naturen.html','Samband i naturen'),'modeller':(K+'04-ekologiska-modeller.html','Ekologiska modeller'),
'kretslopp':(K+'05-kretslopp.html','Kretslopp'),'mangfald':(K+'06-biologisk-mangfald.html','Biologisk mångfald'),'tjanster':(K+'07-ekosystemtjanster.html','Ekosystemtjänster'),
'ekosamm':(K+'02-sammanfattning.html','Sammanfattning ekologi'),'biologi':(E+'03-vad-ar-biologi.html','Vad är biologi?'),'uppkomst':(E+'04-livets-uppkomst.html','Livets uppkomst och utveckling'),
'foto':(E+'05-fotosyntes-och-cellandning.html','Fotosyntes och cellandning'),'evol':(E+'06-vad-ar-evolution.html','Vad är evolution?'),'bevis':(E+'07-bevis-for-evolution.html','Bevis för evolution'),
'evosamm':(E+'02-sammanfattning.html','Sammanfattning evolution'),'app':('../assets/appar/evolution7.html','Träningsappen evolution')}
def ref(keys): return '<p class="hint" style="margin:.4em 0 0">📚 Läs: '+' · '.join(f'<a href="{P[k][0]}">{P[k][1]}</a>' for k in keys)+'</p>'
def parse(fa,fb):
    qs=[]
    for line in open(fa):
        k,v=line.rstrip('\n').split('|',1)
        if k=='Q': qs.append({'t':v,'a':[],'v':''})
        elif k in '+-': qs[-1]['a'].append((v,k=='+'))
        else: qs[-1]['v']=v
    B=[]
    for line in open(fb):
        k,v=line.rstrip('\n').split('|',1)
        if k=='B': B.append({'t':v,'q':'','i':'','a':[]})
        elif k=='q': B[-1]['q']=v
        elif k=='i': B[-1]['i']=v
        else: B[-1]['a'].append(v)
    return qs,B
def render(title,intro,qs,refsA,B,refsB):
    o=[f"---\ntitle: {title}\n---",intro,"## Del A – Flervalsfrågor\n"]
    for i,q in enumerate(qs,1):
        o.append(f"**{i}. {q['t']}**\n")
        for L,(a,c) in zip('ABCDE',q['a']): o.append(f"- {L}. {a}")
        rätt=', '.join(L for L,(a,c) in zip('ABCDE',q['a']) if c)
        lst=''.join(f"<li>{'✅' if c else '❌'} {L}. {a}</li>" for L,(a,c) in zip('ABCDE',q['a']))
        why=f"<p><i>Varför:</i> {q['v']}</p>" if q['v'] else ''
        o.append(f"\n<details><summary>Visa svar</summary><p><b>Rätt: {rätt}</b></p><ul style=\"list-style:none;padding-left:0\">{lst}</ul>{why}{ref(refsA[i-1])}</details>\n")
    o.append("## Del B – Öppna frågor\n")
    for j,b in enumerate(B):
        o.append(f"**{b['t']}**\n")
        if b['q']: o.append(b['q']+"\n")
        if b['i']: o.append(f"![](../img/{b['i']})\n")
        o.append("<details><summary>Visa bedömning</summary><ul>"+''.join(f"<li>{a.replace(' <br>','</li><li>')}</li>" for a in b['a'])+"</ul>"+ref(refsB[j])+"</details>\n")
    return "\n".join(o)
# Provet
qs,B=parse('prov7.txt','prov7b.txt')
assert len(qs)==12 and len(B)==5, (len(qs),len(B))
rA=[['samband','ekosamm'],['samband'],['samband'],['foto'],['foto'],['modeller'],['modeller'],['kretslopp'],['mangfald','tjanster'],['biologi','uppkomst'],['evol'],['bevis']]
rB=[['kretslopp','foto'],['evol','app'],['modeller'],['modeller'],['modeller']]
intro=("Det här är biologiprovet i åk 7 (ekologi och evolution) med svar. Under varje svar står var i materialet du kan läsa mer – sidorna vi gick igenom före provet.\n\n"
"- **Del A (12 poäng):** flervalsfrågor. Varje fråga har 1–3 påståenden som stämmer. Du får 1 poäng om du har kryssat alla rätta och inga felaktiga.\n"
"- **Del B (17 poäng):** öppna frågor. Svara med hela meningar och använd biologiska begrepp.\n\n"
"Se också [övningsprovet](05-ovningsprov.html) och [informationen om provet](04-prov-biologi-ak7.html).\n")
open('/home/claude/site/content/b7-oversikt/06-provet-med-svar.md','w').write(render('Provet biologi åk 7 – frågor och svar',intro,qs,rA,B,rB))
# Övningsprovet
qs,B=parse('ovn7a.txt','ovn7b.txt')
rA=[['samband','ekosamm'],['samband'],['samband'],['foto'],['foto'],['modeller'],['samband','ekosamm'],['kretslopp'],['mangfald','tjanster'],['uppkomst'],['evol'],['bevis']]
rB=[['kretslopp','foto'],['evol','bevis'],['modeller'],['modeller'],['modeller']]
intro=("Påståendena och de öppna frågorna på provet var andra, men de testade samma kunskaper. Under varje svar står var i materialet du kan läsa mer.\n\n"
"- **Flervalsfrågor (12 poäng).** Varje fråga har 1–4 påståenden som stämmer. Kryssa i **alla** påståenden som du tycker stämmer. Du får 1 poäng om du har kryssat alla rätta och inga felaktiga.\n"
"- **Öppna frågor (17 poäng).** Svara med hela meningar och använd biologiska begrepp.\n")
open('/home/claude/site/content/b7-oversikt/05-ovningsprov.md','w').write(render('Övningsprov biologi åk 7',intro,qs,rA,B,rB))
# Omprovet
qs,B=parse('omprov_a.txt','omprov_b.txt')
assert len(qs)==12 and len(B)==5
rA=[['samband','ekosamm'],['samband'],['samband'],['foto'],['foto'],['modeller'],['samband','kretslopp'],['kretslopp'],['mangfald','tjanster'],['uppkomst'],['evol'],['bevis']]
rB=[['kretslopp','foto'],['evol','app'],['modeller'],['modeller'],['modeller']]
intro=("Det här är omprovet i biologi åk 7 (ekologi och evolution) med svar. Under varje svar står var i materialet du kan läsa mer.\n\n"
"- **Del A (12 poäng):** flervalsfrågor. Varje fråga har 1–3 påståenden som stämmer. Du får 1 poäng om du har kryssat alla rätta och inga felaktiga, och 0,5 poäng om du har högst ett missat eller felaktigt kryss.\n"
"- **Del B (17 poäng):** öppna frågor. Svara med hela meningar, använd biologiska begrepp och förklara gärna med exempel.\n\n"
"Se också [provet med svar](06-provet-med-svar.html) och [övningsprovet](05-ovningsprov.html).\n")
open('/home/claude/site/content/b7-oversikt/07-omprovet-med-svar.md','w').write(render('Omprovet biologi åk 7 – frågor och svar',intro,qs,rA,B,rB))
