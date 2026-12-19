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

# ===== Ekologi-appen =====
def card(x,y,w,h,fill,stroke='#ccd'): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{stroke}"/>'
# 1 Biotop och habitat
b=[title(420,'Biotop och habitat'),card(20,50,380,230,'#eef7ea'),card(440,50,380,230,'#eef4fb'),
   t(210,80,'BIOTOP = en typ av natur',16,'700',G),t(210,140,'🌼🌾🦋🌼🌾🐝',34),t(210,200,'t.ex. en äng, en sjö, en granskog',14,'400','#444'),t(210,222,'med de växter och djur som brukar finnas där',13,'400','#555'),
   t(630,80,'HABITAT = det en art behöver',16,'700','#2f6fae'),t(545,140,'🌲',34),t(630,140,'🐦',30),t(715,140,'🌍',34),
   t(545,175,'sommar: häckar',12,'400','#444'),t(715,175,'vinter: Afrika',12,'400','#444'),ar(570,132,605,132,'#2f6fae',2),ar(655,132,690,132,'#2f6fae',2),
   t(630,215,'En flyttfågel behöver olika habitat',13,'400','#444'),t(630,235,'under olika delar av året.',13,'400','#444')]
save('bio7e_biotop_habitat.svg',b,840,295)
# 2 Konkurrens
b=[title(400,'Konkurrens om begränsade resurser'),t(230,150,'🐇',60),t(570,150,'🐇',60),t(400,150,'🥕',54),
   ar(275,135,355,135,'#c45'),ar(525,135,445,135,'#c45'),
   card(60,200,680,90,'#fff8e6','#e6c97a'),t(400,232,'Mat, ljus, vatten och plats finns bara i begränsad mängd.',15,'700','#7a5a10'),
   t(400,262,'Alla vill överleva och få många ungar → de tävlar om resurserna.',14,'400','#444')]
save('bio7e_konkurrens.svg',b,800,305)
# 3 Nisch
b=[title(420,'Två arter – samma nisch?'),card(20,50,380,240,'#fdecea'),card(440,50,380,240,'#eaf6ee'),
   t(210,80,'Samma nisch',16,'700','#c0453f'),t(140,140,'🐦',40),t(280,140,'🐤',40),t(210,140,'🐛',30),
   t(210,200,'Samma mat, samma plats',13,'400','#444'),t(210,222,'→ den som är lite bättre',13,'700','#c0453f'),t(210,242,'tränger undan den andra',13,'700','#c0453f'),
   t(630,80,'Olika nischer',16,'700',G),t(560,140,'🐦',40),t(700,140,'🦉',40),t(560,185,'äter larver på dagen',12,'400','#444'),t(700,185,'jagar möss på natten',12,'400','#444'),
   t(630,230,'→ kan leva sida vid sida',13,'700',G)]
save('bio7e_nisch.svg',b,840,305)
# 4 Tall och gran
def tree(x,y,s,kind):
    if kind=='tall': return f'<rect x="{x-5*s}" y="{y-110*s}" width="{10*s}" height="{110*s}" fill="#b5651d"/><ellipse cx="{x}" cy="{y-115*s}" rx="{40*s}" ry="{22*s}" fill="#4f8a3a"/><ellipse cx="{x-20*s}" cy="{y-95*s}" rx="{22*s}" ry="{12*s}" fill="#4f8a3a"/>'
    return f'<rect x="{x-4*s}" y="{y-20*s}" width="{8*s}" height="{20*s}" fill="#6b4a2a"/><path d="M{x},{y-150*s} L{x-40*s},{y-20*s} L{x+40*s},{y-20*s} Z" fill="#2f6b3a"/>'
b=[title(420,'Tall och gran – var vinner vem?'),card(20,50,380,260,'#f3eee3'),card(440,50,380,260,'#e6f1e3'),
   '<path d="M20,270 Q120,240 210,262 T400,258 L400,310 L20,310 Z" fill="#a9a29a"/>',tree(130,268,1,'tall'),tree(290,268,.9,'tall'),
   t(210,80,'Hällmark och myr – mager mark',15,'700','#7a5a10'),t(210,295,'Tallen klarar sig – granen har svårt',13,'700','#fff'),
   '<path d="M440,270 L820,270 L820,310 L440,310 Z" fill="#6b4a2a"/>',tree(520,270,1.1,'gran'),tree(620,270,1.2,'gran'),tree(730,270,1.1,'gran'),tree(675,270,.55,'tall'),
   t(630,80,'Bördig mark',15,'700','#2f6b3a'),t(630,295,'Granen växer fort och skuggar ut tallen',13,'700','#fff')]
save('bio7e_tall_gran.svg',b,840,325)
# 5 Strategier
def strat(x,ic,n,d1,d2,c):
    return card(x,50,250,200,c)+t(x+125,110,ic,44)+t(x+125,160,n,17,'700')+t(x+125,190,d1,13,'400','#444')+t(x+125,210,d2,13,'400','#444')
b=[title(400,'Tre strategier'),strat(15,'🐦‍⬛','Opportunist','anpassar sig lätt','t.ex. kråkor och duvor i stan','#eef2f8'),
   strat(275,'🦫','Specialist','mycket bra i just sin miljö','slår ut konkurrenter där','#eef7ea'),
   strat(535,'🌱','Pionjär','först på plats efter','skogsbrand eller jordskred','#fdf3e3'),t(400,278,'Ingen strategi är bäst överallt.',14,'700','#333')]
save('bio7e_strategier.svg',b,800,295)
# 8 Svängningar
import math as _m
b=[title(420,'Producenter och konsumenter svänger'),'<line x1="70" y1="260" x2="800" y2="260" stroke="#555" stroke-width="2"/>','<line x1="70" y1="260" x2="70" y2="50" stroke="#555" stroke-width="2"/>',t(800,282,'tid',13,'400','#555','end'),t(60,60,'antal',13,'400','#555','end')]
def wave(ph,amp,base,col):
    pts=' '.join(f'{x},{base-amp*_m.sin((x-70)/730*4*_m.pi+ph):.0f}' for x in range(70,801,8)); return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="4"/>'
b+=[wave(0,55,140,'#4f8a3a'),wave(-1.2,40,195,'#b5651d'),t(110,62,'— växter (producenter)',13,'700','#4f8a3a','start'),t(330,62,'— växtätare (konsumenter)',13,'700','#b5651d','start'),
    t(420,300,'Mycket växter → fler växtätare → växterna betas ner → färre växtätare → växterna ökar igen',13,'400','#333')]
save('bio7e_svangningar.svg',b,840,315)
# 9 Nedbrytare
b=[title(400,'Nedbrytarna sluter kretsloppet'),
   card(40,60,200,90,'#eef7ea'),t(140,100,'🌳🦌',30),t(140,135,'växter och djur',13,'700'),
   card(560,60,200,90,'#f3eee3'),t(660,100,'🍂💩',30),t(660,135,'döda löv, djur, spillning',13,'700'),
   card(300,190,200,100,'#fff'),t(400,230,'🍄🪱🦠',30),t(400,265,'svampar, maskar, bakterier',13,'700'),
   card(40,215,200,90,'#efe6da'),t(140,250,'🟤',26),t(140,285,'näringsämnen i jorden',13,'700'),
   ar(245,95,555,95,G),t(400,85,'dör',13,'700',G),ar(640,155,490,200,G),ar(300,250,245,255,G),t(272,238,'bryter ner',12,'700',G),
   ar(140,210,140,155,G),t(150,185,'tas upp av rötterna',12,'700',G,'start')]
save('bio7e_nedbrytare.svg',b,800,320)
# 11 Bioackumulering
b=[title(400,'Miljögifter samlas uppåt i näringskedjan')]
lev=[('🌿','växtplankton',2,'#4f8a3a'),('🦐','djurplankton',4,'#6a9e4a'),('🐟','strömming',8,'#c28a2a'),('🐟','lax',16,'#c4632a'),('🦅','havsörn',32,'#b0302a')]
for i,(ic,n,dots,c) in enumerate(lev):
    y=470-i*90; w=700-i*95
    b.append(f'<rect x="{400-w/2:.0f}" y="{y-75}" width="{w}" height="75" fill="{c}" opacity=".18" stroke="{c}"/>')
    b+= [t(400-w/2+40,y-28,ic,30),t(400-w/2+80,y-30,n,15,'700','#222','start')]
    for k in range(dots):
        b.append(f'<circle cx="{400+w/2-22-(k%8)*11:.0f}" cy="{y-62+(k//8)*15}" r="4.5" fill="#6a2c91"/>')
b+=[t(400,505,'Prickarna = miljögift. Giftet bryts inte ner utan lagras i fettet – halten ökar för varje steg.',13,'400','#333')]
save('bio7e_bioackumulering.svg',b,800,520)
