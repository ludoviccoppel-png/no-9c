import re
exec(open('ovn8page.py').read().split('src=open')[0])
P.update({'eko8':('../b3-ekologi/01-sammanfattning.html','Sammanfattning ekologi'),'syst':('../00b-undersoka/01-systematisk-undersokning.html','Systematisk undersökning'),
 'musk':('../00b-undersoka/04-muskelarbete.html','Muskelarbete'),'res':('../00a-resonera/01-att-resonera.html','Att resonera naturvetenskapligt'),'matsp':(M+'10-matspjalkning.html','7. Matspjälkning')})
L=[l.rstrip('\n') for l in open('/mnt/user-data/uploads/992ad622-attachment.txt')]
L=[re.sub(r'^\s*\d+\t','',l) for l in L]
i0=L.index('Del A – Flervalsfrågor'); i1=L.index('Del B – Öppna frågor'); i2=L.index('Del 2 – Resonera, planera och utvärdera'); i3=L.index('Facit och bedömningsanvisning')
qs=[]
for l in L[i0+1:i1]:
    m=re.match(r'(\d+)\. (.*)',l)
    if m: qs.append({'t':m.group(2),'a':[]}); continue
    m=re.match(r'☐ ([A-E])\. (.*)',l)
    if m: qs[-1]['a'].append((m.group(1),m.group(2)))
fac={}
for l in L[i3:]:
    for m in re.finditer(r'(\d+) [^\t]*?\t([A-E](?:, [A-E])*)',l): fac[int(m.group(1))]=m.group(2).split(', ')
assert len(qs)==12 and len(fac)==12, (len(qs),fac)
bed={}
for l in L[i3:]:
    m=re.match(r'(\d+) ([a-c]) \((\d) p\): (.*)',l)
    if m: bed[(int(m.group(1)),m.group(2))]=m.group(4)
rA=[['cell'],['skel'],['andn'],['blodo'],['blod'],['fors'],['fors','blodo'],['nerv','horm'],['hals'],['mens','horm'],['mens','prev','smit'],['sex','umo']]
rB={13:['matsp','blodo','foto'],14:['fors'],15:['horm','mens','prev'],16:['sex','smit','prev','umo']}
o=["---\ntitle: Omprovet biologi åk 8 – frågor och svar\n---",
"Det här är omprovet i biologi åk 8 (människokroppen, sexualitet, relationer och samtycke) med svar. Samma område och poäng som det ordinarie provet, men med nya frågor. Under varje svar står var i materialet du kan läsa mer.\n",
"- **Del A (12 poäng):** flervalsfrågor. Varje fråga har 1–3 påståenden som stämmer. Du får 1 poäng om du har kryssat alla rätta och inga felaktiga, och 0,5 poäng om du har högst ett missat eller felaktigt kryss.",
"- **Del B (17 poäng):** öppna frågor. Svara med hela meningar och använd biologiska begrepp.",
"- **Del 2:** resonera i flera led och planera en undersökning. Bedöms för sig på förmågorna resonera samt planera och utvärdera.\n",
"Se också [provet med svar](06-provet-med-svar.html) och [övningsprovet](05-ovningsprov.html).\n","## Del A – Flervalsfrågor\n"]
for n,q in enumerate(qs,1):
    o.append(f"**{n}. {q['t']}**\n")
    for Lt,a in q['a']: o.append(f"- {Lt}. {a}")
    lst=''.join(f"<li>{'✅' if Lt in fac[n] else '❌'} {Lt}. {a}</li>" for Lt,a in q['a'])
    o.append(f"\n<details><summary>Visa svar</summary><p><b>Rätt: {', '.join(fac[n])}</b></p><ul style=\"list-style:none;padding-left:0\">{lst}</ul>{ref(rA[n-1])}</details>\n")
o.append("## Del B – Öppna frågor\n")
cur=None
def pts(s): return re.sub(r' \((\d) p\)', r' <b>(\1 p)</b>', s)
for l in L[i1+1:i2]:
    m=re.match(r'(1[3-6])\. (.*)',l)
    if m:
        if cur: o.append(ref(rB[cur])+"\n")
        cur=int(m.group(1)); o.append(f"**{cur}. {m.group(2)}**\n"); continue
    m=re.match(r'([a-c])\) (.*)',l)
    if m:
        o.append(f"{l}\n")
        b=bed[(cur,m.group(1))].replace(' → ',' → ')
        o.append(f"<details><summary>Visa bedömning</summary><p>{b}</p></details>\n"); continue
    if l.strip(): o.append(f"*{l.strip()}*\n")
o.append(ref(rB[cur])+"\n")
# Del 2
o.append("## Del 2 – Resonera, planera och utvärdera\n")
d2=L[i2+1:i3]; idx=[k for k,l in enumerate(d2) if re.match(r'Fråga \d',l)]+[len(d2)]
b2=L[L.index('Del 2 – bedömning'):]
def block(start,stop):
    s=[k for k,l in enumerate(b2) if l.startswith(start)][0]
    e=[k for k,l in enumerate(b2) if stop and l.startswith(stop)]
    return b2[s:(e[0] if e else len(b2))]
bb={1:block('Fråga 1','Fråga 2'),2:block('Fråga 2','Fråga 3'),3:block('Fråga 3','Fråga 4'),4:block('Fråga 4',None)}
refs2={1:['andn','blodo','hals','res'],2:['eko8','res'],3:['syst','musk'],4:['syst','musk']}
rules=[l for l in b2[1:8] if l.strip()]
for k in range(4):
    seg=d2[idx[k]:idx[k+1]]; o.append(f"### {seg[0]}\n")
    lst=[]
    for l in seg[1:]:
        if not l.strip(): continue
        if re.match(r'\d\.\s+',l): lst.append(re.sub(r'^(\d)\.\s+',r'\1. ',l)); continue
        if lst: o.append("\n".join(lst)+"\n"); lst=[]
        o.append(l+"\n")
    if lst: o.append("\n".join(lst)+"\n")
    body=[]
    for l in bb[k+1]:
        l=l.strip()
        if not l: continue
        if l.startswith('•'): body.append('<li>'+l[1:].strip()+'</li>')
        else: body.append('<p>'+l+'</p>')
    h=''.join(body); h=re.sub(r'(<li>.*?</li>)+',lambda m:'<ul>'+m.group(0)+'</ul>',h)
    o.append("<details><summary>Visa bedömning</summary>"+h+"</details>\n")
    o.append(ref(refs2[k+1])+"\n")
o.append("<details><summary>Så bedöms del 2</summary><p>"+rules[0].replace('Samma regler som på ordinarie prov:','')+"</p><ul>"+''.join('<li>'+r.lstrip('• ')+'</li>' for r in rules[1:])+"</ul></details>\n")
open('/home/claude/site/content/b8-oversikt/07-omprovet-med-svar.md','w').write("\n".join(o))
print('ok',len(qs),len(bed))
