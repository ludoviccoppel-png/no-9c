"""Egna bilder för 8D människokroppen."""
import os, math
OUT = '/home/claude/site/img'
F = 'Calibri, Carlito, Arial, sans-serif'
DEF = ('<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
       '<path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker>'
       '<marker id="as" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="2.6" markerHeight="2.6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>')
def svg(w, h, b): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{F}"><rect width="{w}" height="{h}" fill="white"/>{DEF}{b}</svg>'
def t(x, y, s, size=14, w='400', fill='#222', a='middle'): return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}">{s}</text>'
def ar(x1, y1, x2, y2, col='#555', w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" marker-end="url(#ar)"/>'
def ln(x1, y1, x2, y2, col='#888', w=1.5): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}"/>'
def lab(px, py, lx, ly, s, a='start', bold='700', col='#222'):
    return ln(px, py, lx, ly) + f'<circle cx="{px}" cy="{py}" r="3" fill="#444"/>' + t(lx + (6 if a == 'start' else -6), ly + 5, s, 14, bold, col, a)
def title(x, s): return t(x, 28, s, 18, '700', '#1f5f8b')
def save(n, b, w, h): open(os.path.join(OUT, n), 'w').write(svg(w, h, ''.join(b))); print(n)
RED, BLUE = '#d33b3b', '#3b6fd3'

G='#2f8f5b'
# 1 Livets egenskaper
def box(x,y,ic,s1,s2):
    return f'<rect x="{x}" y="{y}" width="190" height="120" rx="14" fill="#eef7ef" stroke="#9cc9a6"/>'+t(x+95,y+48,ic,34)+t(x+95,y+80,s1,15,'700')+t(x+95,y+100,s2,13,'400','#555')
b=[title(420,'Det här har allt levande gemensamt'),
   box(20,50,'🍎','Näring och energi','äter eller gör fotosyntes'),box(230,50,'🔄','Förändras','nya arter över generationer'),
   box(440,50,'🐣','Förökar sig','får avkomma'),box(650,50,'🔬','Byggt av celler','en eller många celler')]
save('bio7_egenskaper.svg',b,860,190)
# 2 Livets uppkomst tidslinje
ev=[(14,'universum bildas','💥'),(4.6,'jorden och solsystemet','🌍'),(4.0,'haven bildas','🌊'),(3.5,'första livet','🦠'),(0.5,'djur och växter','🐟'),(0.0003,'människan','🧍')]
b=[title(450,'Från big bang till människan'),'<line x1="40" y1="150" x2="860" y2="150" stroke="#555" stroke-width="4" marker-end="url(#ar)"/>']
xs=[60,250,380,500,680,820]
for (a,s,ic),x in zip(ev,xs):
    b+=[f'<circle cx="{x}" cy="150" r="9" fill="{G}"/>',t(x,110,ic,30),t(x,182,s,14,'700'),t(x,200,('500 miljoner år sedan' if a==0.5 else '300 000 år sedan' if a<0.5 else f'{a} miljarder år sedan'.replace('.',',')),12,'400','#555')]
b.append(t(450,235,'Blixtar gav energi så att enkla ämnen i havet kunde bilda den första självkopierande molekylen.',13,'400','#333'))
save('bio7_uppkomst.svg',b,900,250)
# 3 Energiomvandling
def bx(x,y,ic,s,c): return f'<rect x="{x}" y="{y}" width="170" height="100" rx="14" fill="{c}"/>'+t(x+85,y+45,ic,32)+t(x+85,y+82,s,14,'700')
b=[title(380,'Energin byter form'),bx(20,105,'☀️','strålningsenergi','#fff4cc'),bx(280,105,'🍬','kemisk energi i socker','#e6f4e6'),
   bx(560,45,'🏃','rörelseenergi','#e3eefc'),bx(560,170,'🔥','värmeenergi','#fde4e0'),
   ar(192,155,275,155,G),t(233,140,'fotosyntes',13,'700',G),ar(452,140,555,95,'#c45'),ar(452,170,555,220,'#c45'),t(500,160,'cellandning',13,'700','#c45')]
save('bio7_energi.svg',b,760,290)
# 4 Mutation
seq='ATGCCTAG'; mut='ATGACTAG'
def strand(y,s,hl=-1):
    o=''
    for i,ch in enumerate(s):
        c={'A':'#e57373','T':'#64b5f6','G':'#81c784','C':'#ffd54f'}[ch]
        o+=f'<rect x="{180+i*60}" y="{y}" width="52" height="52" rx="8" fill="{c}" stroke="{"#d00" if i==hl else "#fff"}" stroke-width="{5 if i==hl else 1}"/>'+t(206+i*60,y+34,ch,22,'700','#222')
    return o
b=[title(400,'Mutation – ett kopieringsfel i DNA'),t(160,96,'original',14,'700','#555','end'),strand(64,seq),
   ar(400,125,400,160,'#555'),t(420,148,'cellen delar sig och DNA kopieras',13,'400','#555','start'),
   t(160,206,'kopia',14,'700','#555','end'),strand(174,mut,3),t(400,260,'En bokstav blev fel. Sker det i en könscell kan avkomman få en ny egenskap.',14,'400','#333')]
save('bio7_mutation.svg',b,800,280)
# 5 Sexuellt urval
def bird(x,tail,col):
    o=f'<g transform="translate({x},150)">'
    for a in range(-60,61,20):
        r=math.radians(a-90); L=tail
        o+=f'<line x1="0" y1="0" x2="{L*math.cos(r):.0f}" y2="{L*math.sin(r):.0f}" stroke="{col}" stroke-width="{10 if tail>60 else 5}" stroke-linecap="round"/>'
        if tail>60: o+=f'<circle cx="{L*math.cos(r):.0f}" cy="{L*math.sin(r):.0f}" r="9" fill="#1e5fa8" stroke="#ffd54f" stroke-width="3"/>'
    o+=f'<ellipse cx="0" cy="30" rx="26" ry="34" fill="#2a6fb0"/><circle cx="0" cy="-10" r="13" fill="#2a6fb0"/><circle cx="4" cy="-13" r="2.5" fill="#fff"/><path d="M10,-8 l12,4 l-12,3z" fill="#e3a21a"/></g>'
    return o
b=[title(400,'Sexuellt urval'),bird(200,45,'#7a9a7a'),bird(560,110,'#3c8c5a'),t(200,230,'kort stjärt',14,'700'),t(560,230,'stor, färgglad stjärt',14,'700'),
   t(560,250,'→ väljs oftare av honorna → fler ungar',13,'400',G),t(400,280,'Egenskaper som gör det lättare att få en partner sprids till nästa generation.',13,'400','#333')]
save('bio7_sexuellt_urval.svg',b,800,295)
# 6 Anpassning (fjällräv vs ökenräv)
def fox(x,ear,fur,lab1,lab2):
    return (f'<g transform="translate({x},140)"><ellipse cx="0" cy="40" rx="70" ry="38" fill="{fur}"/><circle cx="-70" cy="0" r="32" fill="{fur}"/>'
            f'<path d="M-90,-20 L-{90-ear//4},-{20+ear} L-70,-25 Z" fill="{fur}"/><path d="M-60,-25 L-{50-ear//4},-{25+ear} L-46,-15 Z" fill="{fur}"/>'
            f'<circle cx="-78" cy="-4" r="3" fill="#222"/><path d="M60,30 q60,-10 70,30" stroke="{fur}" stroke-width="22" fill="none" stroke-linecap="round"/></g>'
            +t(x,235,lab1,15,'700')+t(x,255,lab2,13,'400','#555'))
b=[title(400,'Anpassning till miljön'),'<rect x="0" y="40" width="400" height="230" fill="#eef6fb"/><rect x="400" y="40" width="400" height="230" fill="#fbf1dc"/>',
   fox(210,18,'#fdfdfd','fjällräv','små öron och tjock päls – tappar lite värme'),fox(610,70,'#e2b36b','ökenräv','stora öron – blir av med värme')]
save('bio7_anpassning.svg',b,800,280)
# 7 Fossil i lager
b=[title(380,'Fossil i jordlagren')]
lay=[('#e8d9b5','yngst','🦴 däggdjur'),('#d9c49a','','🦖 reptiler'),('#c9ae80','','🐟 fiskar'),('#b89868','','🐚 enkla havsdjur'),('#a6865a','äldst','🦠 encelliga')]
for i,(c,s,f) in enumerate(lay):
    y=50+i*50; b+=[f'<rect x="120" y="{y}" width="420" height="50" fill="{c}" stroke="#8a7050"/>',t(330,y+32,f,17,'700')]
    if s: b.append(t(105,y+32,s,14,'700','#555','end'))
b+=[ar(580,60,580,290,'#555'),t(600,170,'äldre och',13,'400','#555','start'),t(600,188,'enklare organismer',13,'400','#555','start')]
save('bio7_fossil.svg',b,760,310)
# 8 Fosterutveckling
def emb(x,lab,head):
    return (f'<g transform="translate({x},140)"><path d="M0,-40 C40,-40 45,10 25,40 C10,60 -20,55 -15,30 C-30,10 -30,-40 0,-40 Z" fill="#f3c9b5" stroke="#c98a6a"/>'
            f'<circle cx="0" cy="-30" r="{head}" fill="#f3c9b5" stroke="#c98a6a"/><circle cx="4" cy="-32" r="3" fill="#333"/>'
            + ''.join(f'<path d="M-12,{-12+i*8} q-8,3 -10,8" stroke="#c98a6a" fill="none"/>' for i in range(3)) + '</g>' + t(x,225,lab,14,'700'))
b=[title(430,'Tidiga foster är mycket lika'),emb(90,'fisk',18),emb(250,'höna',20),emb(410,'gris',21),emb(570,'kanin',21),emb(730,'människa',23),
   t(430,260,'Alla har gälbågsliknande veck och svans i början → gemensamt ursprung.',13,'400','#333')]
save('bio7_foster.svg',b,860,275)
# 9 DNA-likhet
b=[title(400,'Likheter i DNA med människan (ungefär)')]
for i,(n,p) in enumerate([('schimpans',98),('mus',85),('kyckling',65),('banan',60)]):
    y=60+i*50; b+=[t(150,y+24,n,15,'700','#222','end'),f'<rect x="165" y="{y}" width="{p*5}" height="32" rx="6" fill="{G}"/>',t(175+p*5,y+23,f'{p} %',14,'700','#222','start')]
b.append(t(400,285,'Ju mer lika DNA, desto närmare släkt.',14,'400','#333'))
save('bio7_dna.svg',b,800,300)

# Näringsväv i en sjö (prov åk 7, fråga 15)
N={'fiskgjuse':(400,90,'🦅'),'gädda':(400,195,'🐟'),'mört':(220,300,'🐠'),'abborre':(580,300,'🐟'),'djurplankton':(400,405,'🦐'),'växtplankton':(400,505,'🌿')}
b=[title(400,'Näringsväv i en sjö'),'<rect x="0" y="40" width="800" height="510" fill="#eaf4fb"/>']
def node(n):
    x,y,ic=N[n]; return f'<rect x="{x-80}" y="{y-32}" width="160" height="64" rx="12" fill="#fff" stroke="#7aa6c4"/>'+t(x-45,y+10,ic,26)+t(x+18,y+6,n,15,'700')
E=[('växtplankton','djurplankton'),('djurplankton','mört'),('djurplankton','abborre'),('mört','abborre'),('mört','gädda'),('abborre','gädda'),('gädda','fiskgjuse'),('abborre','fiskgjuse')]
for a,c in E:
    x1,y1,_=N[a]; x2,y2,_=N[c]
    dx,dy=x2-x1,y2-y1; L=(dx*dx+dy*dy)**.5
    if a=='abborre' and c=='fiskgjuse':
        b.append(f'<path d="M660,285 C730,210 730,110 485,90" stroke="#3b6f95" stroke-width="3" fill="none" marker-end="url(#ar)"/>'); continue
    if a=='mört' and c=='abborre':
        b.append(ar(305,300,492,300,'#3b6f95')); continue
    f=lambda: min(84/abs(dx) if dx else 9e9, 36/abs(dy) if dy else 9e9)
    k=f(); sx,sy=x1+dx*k,y1+dy*k; ex,ey=x2-dx*k*1.08,y2-dy*k*1.08
    b.append(ar(round(sx),round(sy),round(ex),round(ey),'#3b6f95'))
b+= [node(n) for n in N]
b.append(t(400,545,'Pilen pekar mot den som äter.',13,'400','#555'))
save('bio7_naringsvav_sjo.svg',b,800,555)

# Näringsväv i en skog (omprov åk 7, fråga 15)
N={'räv':(250,90,'🦊'),'uggla':(560,90,'🦉'),'hare':(170,280,'🐇'),'sork':(480,280,'🐭'),'blåbärsris':(330,450,'🫐')}
b=[title(400,'Näringsväv i en skog'),'<rect x="0" y="40" width="800" height="470" fill="#eef7ea"/>']
def node(n):
    x,y,ic=N[n]; return f'<rect x="{x-80}" y="{y-32}" width="160" height="64" rx="12" fill="#fff" stroke="#8ab37a"/>'+t(x-45,y+10,ic,26)+t(x+18,y+6,n,15,'700')
for a,c in [('blåbärsris','hare'),('blåbärsris','sork'),('sork','räv'),('sork','uggla'),('hare','räv'),('blåbärsris','räv')]:
    x1,y1,_=N[a]; x2,y2,_=N[c]; dx,dy=x2-x1,y2-y1
    k=min(84/abs(dx) if dx else 9e9, 36/abs(dy) if dy else 9e9)
    b.append(ar(round(x1+dx*k),round(y1+dy*k),round(x2-dx*k*1.08),round(y2-dy*k*1.08),'#4d7a3d'))
b+=[node(n) for n in N]+[t(400,500,'Pilen pekar mot den som äter.',13,'400','#555')]
save('bio7_naringsvav_skog.svg',b,800,515)
