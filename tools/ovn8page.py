import re
exec(open('prov7page.py').read().split('# Provet')[0])
M='../b8-manniskokroppen/'
P.update({'cell':(M+'04-cellen.html','1. Cellen'),'skel':(M+'05-skelett-muskler-hud.html','2. Skelett, muskler och hud'),'andn':(M+'06-andning.html','3. Andning'),
'blodo':(M+'07-blodomloppet.html','4. Blodomloppet'),'blod':(M+'08-blod-blodgrupper.html','5. Blod och blodgrupper'),'fors':(M+'09-kroppens-forsvar.html','6. Kroppens försvar'),
'nerv':(M+'11-nervsystemet.html','8. Nervsystemet'),'horm':(M+'12-hormonsystemet.html','9. Hormonsystemet'),'hals':(M+'13-halsa-droger-sinnen.html','10. Hälsa, droger, sinnen, sömn'),
'mens':(M+'14-mens-fortplantning.html','11. Mens, fortplantning och graviditet'),'smit':(M+'15-smittskyddslagen.html','12. Smittskyddslagen'),
'prev':(M+'16-preventivmedel-konssjukdomar.html','13. Preventivmedel och könssjukdomar'),'sex':(M+'17-sexuell-laggning-konsidentitet.html','14. Sexuell läggning och könsidentitet'),
'samm8':(M+'02-sammanfattning.html','Sammanfattning'),'lax8':(M+'01-laxforhor.html','Läxförhör människokroppen'),'umo':('https://www.umo.se/','UMO')})
src=open('ovn8.py').read(); ns={}; exec(src[:src.index('qs = []')],ns); QB=ns['QB']
qs=[]
for line in open('ovn8.txt'):
    k,v=line.rstrip('\n').split('|',1)
    if k=='Q': qs.append({'t':v+'. Vilka påståenden stämmer?','a':[],'v':''})
    elif k in '+-': qs[-1]['a'].append((v,k=='+'))
    else: qs[-1]['v']=v
B=[]
for line in open('ovn8b.txt'):
    k,v=line.rstrip('\n').split('|',1)
    if k=='B': B.append({'t':v,'a':[]})
    else: B[-1]['a'].append(v)
rA=[['cell'],['skel'],['andn'],['blodo'],['blod'],['fors'],['fors','blodo'],['nerv','horm'],['hals'],['mens','horm'],['prev','smit'],['sex','umo']]
rB=[['blod','blodo'],['fors'],['mens','horm'],['hals','smit','umo']]
o=["---\ntitle: Övningsprov biologi åk 8\n---",
"Det här är ett övningsprov inför provet. Det testar samma kunskaper som det riktiga provet, men frågorna är andra. Gör provet utan att titta i materialet först och rätta sedan med svaren. Under varje svar står var i materialet du kan läsa mer.\n",
"Provet har två delar och ger totalt 29 poäng.\n",
"- **Del A (12 poäng):** flervalsfrågor. Varje fråga har 1–3 påståenden som stämmer. Kryssa i **alla** påståenden som du tycker stämmer. Du får 1 poäng om du har kryssat alla rätta och inga felaktiga.",
"- **Del B (17 poäng):** öppna frågor. Svara med hela meningar och använd biologiska begrepp.\n",
"Se också [vad provet handlar om](04-prov-biologi-ak8.html).\n","## Del A – Flervalsfrågor\n"]
for i,q in enumerate(qs,1):
    o.append(f"**{i}. {q['t']}**\n")
    for L,(a,c) in zip('ABCDE',q['a']): o.append(f"- {L}. {a}")
    rätt=', '.join(L for L,(a,c) in zip('ABCDE',q['a']) if c)
    lst=''.join(f"<li>{'✅' if c else '❌'} {L}. {a}</li>" for L,(a,c) in zip('ABCDE',q['a']))
    o.append(f"\n<details><summary>Visa svar</summary><p><b>Rätt: {rätt}</b></p><ul style=\"list-style:none;padding-left:0\">{lst}</ul><p><i>Varför:</i> {q['v']}</p>{ref(rA[i-1])}</details>\n")
o.append("## Del B – Öppna frågor\n")
for j,b in enumerate(B):
    n=b['t'].split('.')[0]; o.append(f"**{b['t']}**\n")
    subs=QB[n]; ans=b['a']
    if subs[0].startswith('*'): o.append(subs[0]+"\n"); subs=subs[1:]
    for sq,a in zip(subs,ans):
        a=re.sub(r'^[a-d]\) ','',a)
        o.append(sq+"\n")
        o.append("<details><summary>Visa bedömning</summary><p>"+a.replace(' <br>','<br>')+"</p></details>\n")
    o.append(ref(rB[j])+"\n")
open('/home/claude/site/content/b8-oversikt/05-ovningsprov.md','w').write("\n".join(o))
print(len(qs),len(B),[len(QB[b['t'].split('.')[0]]) for b in B],[len(b['a']) for b in B])
