---
title: Brytning och linser
---
<div class="bok-rad"><a class="bok bok-form" href="https://fysik.ugglansno.se/kurs-optik/" target="_blank" rel="noopener"><span style="font-size:1.6rem">📖</span><span><b>Läs mer: Optik</b><br>Ugglans NO</span></a></div>

## Brytning

Ljuset går långsammare i glas, plast och vatten än i luft. När ljuset går snett från ett material till ett annat ändrar det därför riktning – det **bryts**.

- Från luft till glas (eller vatten) bryts ljuset **mot normalen**: brytningsvinkeln blir mindre än infallsvinkeln.
- Från glas (eller vatten) till luft bryts ljuset **från normalen**: vinkeln blir större.
- Träffar ljuset ytan rakt (längs normalen) bryts det inte alls.

![Brytning genom en glasskiva](../img/fys8_brytning.svg)

En del av ljuset reflekteras också vid ytan, enligt reflektionslagen. Därför kan du se din egen spegelbild i ett fönster när det är mörkt ute.

Brytningen lurar ögat: en åra ser ut att knäckas vid vattenytan, och en sten på botten ser ut att ligga grundare än den gör.

## Totalreflektion

När ljuset ska gå ut från glas eller vatten till luft och träffar ytan **mycket snett** kommer det inte ut alls – allt ljus reflekteras tillbaka. Det kallas **totalreflektion**. Den vinkel där det börjar hända kallas gränsvinkel (för glas ungefär 42°).

![Totalreflektion och optisk fiber](../img/fys8_totalreflektion.svg)

## Prova själv: reflektion och brytning

Dra i reglaget och se vad som händer med strålen. Byt mellan att ljuset går **från luft till glas** och **från glas till luft**.

<div id="br1" style="border:1px solid #cfd8dc;border-radius:12px;padding:12px;background:#fafcfd;max-width:640px">
<svg viewBox="0 0 600 340" style="width:100%;height:auto;display:block">
<rect id="br-top" x="0" y="0" width="600" height="170" fill="#ffffff"/>
<rect id="br-bot" x="0" y="170" width="600" height="170" fill="#d6effa"/>
<line x1="0" y1="170" x2="600" y2="170" stroke="#0288d1" stroke-width="2"/>
<line x1="300" y1="10" x2="300" y2="330" stroke="#888" stroke-dasharray="5 4"/>
<text x="306" y="22" font-size="13" fill="#666">normal</text>
<text id="br-l1" x="14" y="24" font-size="15" fill="#333">luft</text><text id="br-l2" x="14" y="330" font-size="15" fill="#0277bd">glas</text>
<line id="br-in" stroke="#e53935" stroke-width="4"/>
<line id="br-refl" stroke="#e53935" stroke-width="2"/>
<line id="br-out" stroke="#e53935" stroke-width="4"/>
<text id="br-t1" font-size="14" fill="#1565c0"></text><text id="br-t2" font-size="14" fill="#2e7d32"></text>
<text id="br-tot" x="300" y="300" font-size="18" text-anchor="middle" fill="#c62828" font-weight="bold"></text>
</svg>
<div style="display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-top:8px">
<label>Infallsvinkel: <input id="br-ang" type="range" min="0" max="85" value="35" style="vertical-align:middle"> <b id="br-av">35°</b></label>
<button id="br-sw" type="button" style="padding:.35rem .8rem;border-radius:8px;border:1px solid #90a4ae;background:#fff;cursor:pointer">Byt: glas → luft</button>
</div>
</div>
<script>
(function(){var n1=1.0,n2=1.5,inGlass=false,s=document.getElementById('br-ang'),sw=document.getElementById('br-sw');
function E(i){return document.getElementById(i)}
function set(l,x1,y1,x2,y2){l.setAttribute('x1',x1);l.setAttribute('y1',y1);l.setAttribute('x2',x2);l.setAttribute('y2',y2)}
function draw(){var a=+s.value,r=a*Math.PI/180,L=160,na=inGlass?n2:n1,nb=inGlass?n1:n2;E('br-av').textContent=a+'°';
var x0=300,y0=170;set(E('br-in'),x0-L*Math.sin(r),y0-L*Math.cos(r),x0,y0);
var sinb=na/nb*Math.sin(r),tot=sinb>1;
set(E('br-refl'),x0,y0,x0+L*Math.sin(r),y0-L*Math.cos(r));E('br-refl').setAttribute('stroke-width',tot?4:1.6);E('br-refl').setAttribute('opacity',tot?1:.55);
if(tot){set(E('br-out'),x0,y0,x0,y0);E('br-tot').textContent='Totalreflektion!';E('br-t2').textContent=''}
else{var b=Math.asin(sinb);set(E('br-out'),x0,y0,x0+L*Math.sin(b),y0+L*Math.cos(b));E('br-tot').textContent='';
var t2=E('br-t2');t2.setAttribute('x',x0+10);t2.setAttribute('y',y0+60);t2.textContent='brytningsvinkel '+Math.round(b*180/Math.PI)+'°'}
var t1=E('br-t1');t1.setAttribute('x',x0-150);t1.setAttribute('y',y0-60);t1.textContent='infallsvinkel '+a+'°'}
function swap(){inGlass=!inGlass;E('br-top').setAttribute('fill',inGlass?'#d6effa':'#ffffff');E('br-bot').setAttribute('fill',inGlass?'#ffffff':'#d6effa');
E('br-l1').textContent=inGlass?'glas':'luft';E('br-l1').setAttribute('fill',inGlass?'#0277bd':'#333');E('br-l2').textContent=inGlass?'luft':'glas';E('br-l2').setAttribute('fill',inGlass?'#333':'#0277bd');
sw.textContent=inGlass?'Byt: luft → glas':'Byt: glas → luft';draw()}
s.addEventListener('input',draw);sw.addEventListener('click',swap);draw()})();
</script>

*Tips: Ställ in glas → luft och öka vinkeln långsamt. Vid ungefär 42° försvinner strålen ut – totalreflektion.*

## Optiska fibrer

En **optisk fiber** är en tunn tråd av mycket rent glas eller plast. Ljus som skickas in i ena änden träffar väggarna så snett att det totalreflekteras gång på gång – även när fibern böjs. Med optiska fibrer skickas internet och telefonsamtal som ljuspulser i enorm fart över hela världen, under haven och fram till husen (fiber). Inom sjukvården används fibrer i kameror som läkaren kan föra in i kroppen.

## Prisma

I ett **prisma** bryts ljuset två gånger: mot normalen på väg in och från normalen på väg ut. Olika färger bryts olika mycket, så vitt ljus delas upp i regnbågens färger (se [Färger](05-farger.html)).

## Linser

En **lins** är en genomskinlig glas- eller plastbit med böjda ytor. Ljuset bryts på väg in i linsen och på väg ut.

![Konvex och konkav lins](../img/fys8_linser.svg)

**Konvex lins (samlingslins)** – tjockast på mitten, buktar utåt.

- Strålar parallella med den optiska axeln bryts så att de går genom **brännpunkten (F)**.
- En stråle genom linsens mitt bryts inte.
- En stråle som går genom brännpunkten bryts så att den blir parallell med axeln.
- Avståndet från linsen till brännpunkten kallas **brännvidd**.

**Konkav lins (spridningslins)** – tunnast på mitten, buktar inåt.

- Strålar parallella med axeln sprids så att de ser ut att komma från brännpunkten framför linsen.
- En stråle genom linsens mitt bryts inte.

## Optiska instrument

- **Lupp** – en konvex lins. Håller man föremålet innanför brännvidden ser man en förstorad, rättvänd bild. Bilden är *virtuell*: den går inte att fånga på en skärm.
- **Kamera och projektor** – en konvex lins bildar en verklig bild som kan fångas på en sensor eller en duk. Bilden blir upp och ner.
- **Kikare, mikroskop och teleskop** – flera linser i rad som förstorar mycket.
- **Glasögon** – rättar synfel (se [Ögat och synfel](04-ogat-och-synfel.html)).
