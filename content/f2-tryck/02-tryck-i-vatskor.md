---
title: Tryck i vätskor
---
<div class="bok-rad"><div class="bok"><img src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSZ7FMlpjOrSgJ2PqrLF4NXlx6UIKNh9cIxe6DiAWn0zw&amp;s=10" alt="Omslag: Titano Fysik" width="48" style="width:48px;max-width:48px;height:auto" loading="lazy"><span><b>Läs i boken:</b><br>Titano Fysik, sid. 64–65 och 70–71</span></div><a class="bok bok-form" href="https://inlasta.ilteducation.se/books/K9CJAz5fIGMXH6TKF8hgp" target="_blank" rel="noopener"><span style="font-size:1.6rem">🎧</span><span><b>Lyssna på boken</b><br>Titano Fysik – Inläsningstjänst</span></a></div>

Vätskan har en tyngd, och den trycker på allt som finns under den. **Ju djupare, desto större tryck.**

En bredare vattenpelare väger mer, men tyngden fördelas på en större yta – trycket blir detsamma. **Trycket i en vätska beror bara på djupet** (och på vätskans densitet), och det **verkar åt alla håll**.

I vatten ökar trycket med ungefär **10 kPa per meter**, alltså **100 kPa för varje 10 meter**.

![Vätsketryck och djup](../img/fys_vatsketryck.svg)

## Kommunicerande kärl

Kopplar man ihop rör med varandra ställer sig vätskan på **samma höjd** i alla rören, oavsett form. Det utnyttjas i **vattentorn**: tornet står högre än husen, och höjdskillnaden ger trycket i kranarna.

<div class="kk-anim" id="kk1" style="max-width:640px;margin:1rem 0;border:1px solid #d6dde6;border-radius:12px;overflow:hidden;background:#f7fbff">
<svg viewBox="0 0 640 370" style="display:block;width:100%" role="img" aria-label="Animering: kommunicerande kärl med olika former. När kranen öppnas ställer sig vattnet på samma höjd i alla kärl.">
<defs>
<clipPath id="kkA"><rect x="52" y="70" width="96" height="262"/><rect x="146" y="306" width="34" height="26"/></clipPath>
<clipPath id="kkB"><rect x="180" y="306" width="420" height="26"/><rect x="212" y="70" width="18" height="240"/><polygon points="292,310 315,310 385,90 362,90"/><path d="M442,310 L442,240 C400,230 395,160 442,150 L442,90 L462,90 L462,150 C510,160 505,230 462,240 L462,310 Z"/><polygon points="542,310 562,310 596,90 508,90"/></clipPath>
</defs>
<rect width="640" height="370" fill="#eef5fb"/>
<rect class="wA" x="0" y="0" width="640" height="340" fill="#5dade2" clip-path="url(#kkA)"/>
<rect class="wB" x="0" y="0" width="640" height="340" fill="#5dade2" clip-path="url(#kkB)"/>
<rect class="pour" x="92" y="30" width="10" height="0" fill="#5dade2" opacity=".85"/>
<g fill="none" stroke="#34495e" stroke-width="3" stroke-linejoin="round">
<path d="M50,70 L50,334 L602,334 L602,304 L598,304"/><path d="M150,70 L150,304 L210,304 L210,70"/><path d="M232,70 L232,304 L290,304 L360,88"/><path d="M387,88 L317,304 L440,304 L440,242 C396,232 392,158 440,148 L440,88"/><path d="M464,88 L464,148 C512,158 508,232 464,242 L464,304 L540,304 L506,88"/><path d="M598,88 L564,304 L598,304"/>
</g>
<g class="valve" transform="translate(180,319)"><rect x="-6" y="-16" width="12" height="32" fill="#c0392b"/><circle cy="-24" r="8" fill="#c0392b"/></g>
<line class="lnA" x1="40" x2="160" stroke="#1a5276" stroke-width="1.5" stroke-dasharray="5 4"/>
<line class="lnB" x1="160" x2="610" stroke="#1a5276" stroke-width="1.5" stroke-dasharray="5 4"/>
<text class="head" x="320" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1d2a44"></text>
<text class="sub" x="320" y="44" text-anchor="middle" font-size="12.5" fill="#555"></text>
<text x="180" y="356" text-anchor="middle" font-size="12" fill="#c0392b" class="vtx"></text>
</svg>
<div style="display:flex;gap:8px;padding:8px 10px;border-top:1px solid #d6dde6;background:#fff;align-items:center;flex-wrap:wrap">
<button type="button" data-m="valve" style="font:inherit;padding:6px 14px;border-radius:8px;border:0;background:#2a8ab0;color:#fff;cursor:pointer">🔧 Öppna kranen</button>
<button type="button" data-m="pour" style="font:inherit;padding:6px 12px;border-radius:8px;border:1px solid #2a8ab0;background:#fff;color:#2a8ab0;cursor:pointer">💧 Häll i vatten</button>
<button type="button" data-m="reset" style="font:inherit;padding:6px 12px;border-radius:8px;border:1px solid #2a8ab0;background:#fff;color:#2a8ab0;cursor:pointer">↺ Börja om</button>
</div></div>
<script>
(function(){var r=document.getElementById('kk1');if(!r)return;var s=r.querySelector('svg'),q=function(c){return s.querySelector('.'+c)};
var AA=96,AB=150,yA,yB,open,pour,raf=null,last=null,TOP=92,K=2.2;
function reset(){yA=120;yB=280;open=false;pour=false;}
function draw(){q('wA').setAttribute('y',yA);q('wB').setAttribute('y',yB);
 q('lnA').setAttribute('y1',yA);q('lnA').setAttribute('y2',yA);q('lnB').setAttribute('y1',yB);q('lnB').setAttribute('y2',yB);
 q('pour').setAttribute('height',pour?Math.max(0,yA-30):0);
 q('valve').setAttribute('transform','translate(180,319)'+(open?' rotate(90)':''));q('vtx').textContent=open?'kranen öppen':'kranen stängd';
 var eq=Math.abs(yA-yB)<1.5;q('lnA').style.display=eq?'none':'';q('lnB').setAttribute('x1',eq?40:160);
 var vb=r.querySelector('[data-m=valve]');vb.textContent=open?'🔧 Stäng kranen':'🔧 Öppna kranen';
 r.querySelector('[data-m=pour]').textContent=pour?'⏸ Sluta hälla':'💧 Häll i vatten';
 q('head').textContent=!open?'Kranen är stängd – olika höjd':(eq?'Samma höjd i alla kärl!':'Vattnet rinner över till de andra kärlen');
 q('sub').textContent=!open?'Öppna kranen och se vad som händer.':(eq?'Formen spelar ingen roll – vattenytan hamnar på samma nivå (streckad linje).':'Högre vattenpelare → större tryck vid botten → vattnet trycks bort mot lägre tryck.');}
function loop(t){var dt=last?Math.min(.04,(t-last)/1000):0;last=t;
 if(pour){yA-=60*dt*96/AA*(open?AA/(AA+AB):1);if(open)yB=Math.max(TOP,yB-60*dt*AB/(AA+AB)*96/AB);if(yA<=TOP){yA=TOP;pour=false;}}
 if(open){var d=(yB-yA)*K*dt,dv=d*AA*AB/(AA+AB);yA+=dv/AA;yB-=dv/AB;yA=Math.max(TOP,yA);yB=Math.max(TOP,yB);}
 draw();raf=requestAnimationFrame(loop);}
r.querySelectorAll('button').forEach(function(b){b.onclick=function(){var m=b.dataset.m;
 if(m=='valve')open=!open;else if(m=='pour')pour=!pour&&yA>TOP+2;else reset();draw();};});
reset();draw();raf=requestAnimationFrame(loop);})();
</script>

**Vattentornet** fungerar på samma sätt. Tornet och husens kranar är kommunicerande kärl. Vattnet trycks upp till samma höjd som vattenytan i tornet. Ju längre ner kranen sitter, desto högre tryck och desto kraftigare stråle.

<div class="kk-anim" id="kk2" style="max-width:640px;margin:1rem 0;border:1px solid #d6dde6;border-radius:12px;overflow:hidden;background:#f7fbff">
<svg viewBox="0 0 640 380" style="display:block;width:100%" role="img" aria-label="Animering: vattentorn kopplat till tre hus på olika höjd. Kranar under vattenytan i tornet ger vatten, kranen över vattenytan ger inget vatten.">
<defs><clipPath id="kkT"><rect x="44" y="62" width="112" height="96"/></clipPath></defs>
<rect width="640" height="380" fill="#eaf4fb"/>
<path d="M0,330 L300,330 C380,330 420,250 470,210 C510,180 560,110 640,100 L640,380 L0,380 Z" fill="#a9c98f"/>
<path class="pipe" d="M100,330 L100,350 L300,350 C380,350 420,270 470,230 C510,200 560,130 640,120" fill="none" stroke="#5dade2" stroke-width="6" opacity=".7"/>
<rect x="88" y="158" width="24" height="172" fill="#b8b0a6" stroke="#7d746a"/>
<rect class="tw" x="40" y="0" width="120" height="200" fill="#5dade2" clip-path="url(#kkT)"/>
<rect x="40" y="60" width="120" height="100" rx="8" fill="none" stroke="#5d6d7e" stroke-width="4"/>
<line class="lvl" x1="40" x2="640" stroke="#1a5276" stroke-width="1.5" stroke-dasharray="6 5"/>
<text class="lvt" x="170" text-anchor="start" font-size="12" fill="#1a5276">vattenytans höjd i tornet</text>
<g class="houses"></g><g class="jets" fill="none" stroke="#2e86c1" stroke-width="4" stroke-linecap="round"></g>
<text class="head" x="330" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="#1d2a44"></text>
<text class="sub" x="330" y="44" text-anchor="middle" font-size="12.5" fill="#555"></text>
</svg>
<div style="display:flex;gap:10px;padding:8px 10px;border-top:1px solid #d6dde6;background:#fff;align-items:center;flex-wrap:wrap">
<button type="button" data-m="tap" style="font:inherit;padding:6px 14px;border-radius:8px;border:0;background:#2a8ab0;color:#fff;cursor:pointer">🚰 Öppna kranarna</button>
<label style="font-size:.9rem;color:#333">Vatten i tornet: <input class="lv" type="range" min="0" max="100" value="80" style="vertical-align:middle"></label>
</div></div>
<script>
(function(){var r=document.getElementById('kk2');if(!r)return;var s=r.querySelector('svg'),q=function(c){return s.querySelector('.'+c)},NS='http://www.w3.org/2000/svg';
var H=[{x:260,y:330,n:'Hus 1'},{x:430,y:240,n:'Hus 2'},{x:590,y:104,n:'Hus 3'}],open=false,off=0;
function el(n,a){var e=document.createElementNS(NS,n);for(var k in a)e.setAttribute(k,a[k]);return e;}
H.forEach(function(h){var g=q('houses');g.appendChild(el('rect',{x:h.x-28,y:h.y-40,width:44,height:40,fill:'#f5e6c8',stroke:'#8d6e4a'}));
 g.appendChild(el('path',{d:'M'+(h.x-34)+','+(h.y-40)+' L'+(h.x-6)+','+(h.y-62)+' L'+(h.x+22)+','+(h.y-40)+'Z',fill:'#c0392b'}));
 g.appendChild(el('rect',{x:h.x+16,y:h.y-24,width:12,height:5,fill:'#7f8c8d'}));h.tx=el('text',{x:h.x-6,y:h.y+16,'text-anchor':'middle','font-size':11.5,fill:'#1d2a44'});g.appendChild(h.tx);});
function lvY(){return 156-0.9*(+r.querySelector('.lv').value);}
function draw(){var L=lvY();q('tw').setAttribute('y',L);q('lvl').setAttribute('y1',L);q('lvl').setAttribute('y2',L);q('lvt').setAttribute('y',L-5);
 var J=q('jets');J.innerHTML='';var any=0,none=0;
 H.forEach(function(h){var ty=h.y-21,dh=ty-L,txt;
  if(dh<=0){txt=h.n+': inget vatten';none++;}else{var v=Math.sqrt(dh)*1.0;txt=h.n+': '+(dh>120?'högt tryck':dh>50?'lagom tryck':'lågt tryck');any++;
   if(open){var d='M'+(h.x+28)+','+ty;for(var i=1;i<=12;i++){var tt=i*0.05;d+=' L'+(h.x+28+v*tt*20).toFixed(1)+','+(ty+0.5*160*tt*tt*20).toFixed(1);}
    var pth=el('path',{d:d,'stroke-dasharray':'8 6','stroke-dashoffset':off});J.appendChild(pth);}}
  h.tx.textContent=txt;});
 r.querySelector('[data-m=tap]').textContent=open?'🚰 Stäng kranarna':'🚰 Öppna kranarna';
 q('head').textContent=open?(none?'Kranen ovanför vattenytan i tornet ger inget vatten':'Alla kranar ligger under vattenytan – alla får vatten'):'Vattentorn och tre hus på olika höjd';
 q('sub').textContent=open?'Ju lägre kranen ligger under vattenytan, desto högre tryck och kraftigare stråle.':'Öppna kranarna. Ändra sedan vattennivån i tornet med reglaget.';}
function loop(){off-=1.5;if(open)draw();requestAnimationFrame(loop);}
r.querySelector('[data-m=tap]').onclick=function(){open=!open;draw();};r.querySelector('.lv').oninput=draw;draw();requestAnimationFrame(loop);})();
</script>

## Arkimedes princip

Varför är det lättare att lyfta en sten under vatten än på land? Trycket ökar med djupet och verkar åt alla håll. Därför trycker vattnet mer underifrån än ovanifrån på föremålet – det blir en **lyftkraft**.

**Ett föremål i en vätska påverkas av en lyftkraft som är lika stor som tyngden av den vätska som föremålet tränger undan.**

Exempel: ett föremål med volymen 100 liter under vatten får en lyftkraft lika stor som tyngden av 100 liter vatten (ca 100 kg · 10 N/kg = 1 000 N). Arkimedes formulerade principen för över 2 000 år sedan.

- Är lyftkraften **större** än föremålets tyngd **flyter** det.
- Är lyftkraften **mindre** **sjunker** det.

<div markdown="1" style="border:1px solid #c9b8e0;border-left:5px solid #8e44ad;background:#faf7fd;border-radius:10px;padding:.8rem 1.1rem;margin:1.2rem 0">

### 🔍 Fördjupning: Tryck i vätskor och Arkimedes princip

#### Varför ökar trycket med 10 kPa per meter?

Vatten har densiteten ungefär **1 kg/liter**. En liter vatten har alltså tyngden ca **10 N**. En liter kan vara en kub med sidan 1 dm som står på ytan 1 dm² = **0,01 m²**.

Trycket under kuben: p = 10 N / 0,01 m² = **1 000 Pa = 1 kPa**.

Ställer vi två kuber bredvid varandra dubblas både tyngden och ytan – trycket är fortfarande 1 kPa. Trycket beror alltså inte på hur bred vattenpelaren är, bara på hur hög den är. Staplar vi kuberna på varandra dubblas tyngden på samma yta, och trycket dubblas.

- 1 m djup = 10 kuber på varandra → **10 kPa**
- 10 m djup → **100 kPa** (ungefär lika mycket som hela lufttrycket)

#### Varför blir lyftkraften lika stor som tyngden av det undanträngda vattnet?

Vi använder att **trycket ökar med 10 kPa per meter** (se ovan) och att **kraft = tryck · area** (F = p · A).

Tänk dig en kub med sidan **1 dm** (volym 1 liter) under vatten. Varje sida har arean 1 dm² = **0,01 m²**. Kubens ovansida är 2 dm under ytan och undersidan 3 dm under ytan.

<svg viewBox="0 0 420 250" style="display:block;max-width:420px;width:100%;margin:.5rem 0" role="img" aria-label="Kub under vatten med tryckkrafter: 20 N nedåt på ovansidan, 30 N uppåt på undersidan, lika stora krafter från sidorna">
<defs><marker id="arkm" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="context-stroke"/></marker></defs>
<rect x="0" y="20" width="420" height="230" fill="#d6eaf8"/><line x1="0" y1="20" x2="420" y2="20" stroke="#2e86c1" stroke-width="3"/>
<text x="8" y="14" font-size="12" fill="#1a5276">vattenytan</text>
<rect x="170" y="140" width="60" height="60" fill="#b8b0a6" stroke="#5d6d7e" stroke-width="2"/>
<line x1="200" y1="100" x2="200" y2="136" stroke="#c0392b" stroke-width="5" marker-end="url(#arkm)"/>
<text x="210" y="108" font-size="13" font-weight="700" fill="#c0392b">20 N nedåt</text><text x="210" y="124" font-size="11.5" fill="#555">(2 kPa · 0,01 m²)</text>
<line x1="200" y1="248" x2="200" y2="204" stroke="#1e8449" stroke-width="8" marker-end="url(#arkm)"/>
<text x="212" y="226" font-size="13" font-weight="700" fill="#1e8449">30 N uppåt</text><text x="212" y="242" font-size="11.5" fill="#555">(3 kPa · 0,01 m²)</text>
<line x1="124" y1="170" x2="166" y2="170" stroke="#7d3c98" stroke-width="4" marker-end="url(#arkm)"/><line x1="276" y1="170" x2="234" y2="170" stroke="#7d3c98" stroke-width="4" marker-end="url(#arkm)"/>
<text x="286" y="166" font-size="11.5" fill="#7d3c98">sidokrafterna</text><text x="286" y="180" font-size="11.5" fill="#7d3c98">tar ut varandra</text>
<line x1="80" y1="20" x2="80" y2="140" stroke="#555" stroke-dasharray="3 3"/><line x1="76" y1="140" x2="170" y2="140" stroke="#555" stroke-dasharray="2 4"/><text x="86" y="84" font-size="11.5" fill="#555">2 dm</text>
<line x1="50" y1="20" x2="50" y2="200" stroke="#555" stroke-dasharray="3 3"/><line x1="46" y1="200" x2="170" y2="200" stroke="#555" stroke-dasharray="2 4"/><text x="18" y="218" font-size="11.5" fill="#555">3 dm</text>
</svg>

| Sida | Djup | Tryck | Kraft F = p · A |
|---|---|---|---|
| Ovansidan | 0,2 m | 2 kPa = 2 000 Pa | 2 000 · 0,01 = **20 N nedåt** |
| Undersidan | 0,3 m | 3 kPa = 3 000 Pa | 3 000 · 0,01 = **30 N uppåt** |

Krafterna från sidorna är lika stora åt båda hållen och tar ut varandra. Kvar blir:

**Lyftkraft = 30 N − 20 N = 10 N uppåt**

1 liter vatten väger 1 kg och har tyngden **10 N**. Lyftkraften är alltså precis lika stor som tyngden av den vattenmängd som kuben tränger undan. Det är Arkimedes princip!

**Spelar djupet någon roll?** Nej. Flyttar vi kuben 1 m djupare ökar trycket lika mycket på både ovansidan och undersidan (+10 kPa). Båda krafterna ökar med 100 N, och skillnaden är fortfarande 10 N.

**Flyta eller sjunka?** Lyftkraften beror bara på föremålets volym. Tyngden beror på massan. Jämför tre kuber på 1 liter:

| Kub (1 liter) | Massa | Tyngd | Lyftkraft helt under vatten | Resultat |
|---|---|---|---|---|
| Järn | 7,9 kg | 79 N | 10 N | **sjunker** (79 N > 10 N) |
| Vatten i en tunn påse | 1 kg | 10 N | 10 N | **svävar** (lika stora) |
| Trä | 0,6 kg | 6 N | 10 N | **flyter** (6 N < 10 N) |

Träkuben stiger upp tills bara en del är under vattnet. Den lägger sig så att den tränger undan **0,6 liter** vatten, som väger 6 N, lika mycket som kuben. Därför ligger **60 %** av träkuben under ytan. Ett föremål flyter alltså om det har **lägre densitet än vatten** (under 1 kg/liter).

<details><summary>Testa dig själv: Ett fartyg av stål väger 5 000 ton. Stål har mycket större densitet än vatten. Hur kan fartyget flyta?</summary>Fartyget är ihåligt och fyllt med luft, så det har en mycket stor volym. Det sjunker ner tills det har trängt undan <b>5 000 ton vatten</b>. Då är lyftkraften lika stor som fartygets tyngd. Fartygets <b>medeldensitet</b> (stål + luft) är lägre än vattnets.</details>

</div>

## Testa dig själv

Svara först själv. Klicka sedan på frågan för att se svaret.

<details><summary>1) Hur förändras trycket när du dyker allt djupare? Varför?</summary>Trycket ökar. Ju djupare du är, desto mer vatten finns ovanför dig, och vattnets tyngd trycker på dig.</details>
<details><summary>2) Hur mycket större är trycket på 3 m djup än vid vattenytan?</summary>Trycket ökar med ungefär 10 kPa per meter: 3 · 10 = <b>30 kPa</b>.</details>
<details><summary>3) En bred och en smal bassäng är båda 2 m djupa. I vilken är trycket på botten störst?</summary>Trycket är <b>lika stort</b>. Trycket i en vätska beror bara på djupet, inte på hur mycket vatten det finns runt omkring.</details>
<details><summary>4) En dykare står upprätt på botten av en sjö. Är trycket störst mot fötterna eller mot huvudet?</summary>Mot <b>fötterna</b>, eftersom de är längre ner. Skillnaden är liten eftersom en människa bara är ca 1,7 m lång. Trycket verkar åt alla håll.</details>
<details><summary>5) Vad är kommunicerande kärl? Ge två exempel.</summary>Kärl som är ihopkopplade så att vätskan kan rinna mellan dem. Vätskan ställer sig på samma höjd i alla. Exempel: vattentorn och kranar i husen, pipen på en vattenkanna, vattenlåset under handfatet, slangvattenpass.</details>
<details><summary>6) Förklara hur ett vattentorn gör att det kommer vatten ur kranen hemma.</summary>Vattentornet står högt och är kopplat till ledningarna i husen – de är kommunicerande kärl. Vattnet vill ställa sig på samma höjd som i tornet. Därför trycks det upp och ut ur kranen.</details>
<details><summary>7) Vilka två krafter verkar på en båt som flyter? Hur stora är de jämfört med varandra?</summary><b>Tyngdkraften</b> nedåt och <b>lyftkraften</b> uppåt. När båten flyter är de lika stora.</details>
<details><summary>8) Varför flyter du lättare i havet än i en insjö?</summary>Saltvatten har större densitet än sötvatten. Den vattenmängd du tränger undan väger då mer, och enligt Arkimedes princip blir lyftkraften större.</details>
<details><summary>9) En sten hänger i en dynamometer som visar 5 N i luften och 3 N när stenen är nedsänkt i vatten.<br>a) Hur stor är lyftkraften?<br>b) Varför minskar utslaget?</summary>a) 5 − 3 = <b>2 N</b><br>b) Vattnet trycker uppåt på stenen med en lyftkraft. Den tar ut en del av tyngden, så dynamometern behöver inte hålla lika mycket.</details>
<details><summary>10) En leksak tränger undan 0,2 liter vatten när den sänks ner helt. Leksaken väger 0,1 kg. Flyter den eller sjunker den?</summary>0,2 liter vatten väger 0,2 kg och har tyngden 2 N, så lyftkraften blir 2 N. Leksakens tyngd är bara 1 N. Lyftkraften är större än tyngden – leksaken <b>flyter</b>. Den sjunker bara ner så långt att lyftkraften blir 1 N.</details>
<details><summary>11) Varför ligger det mesta av ett isberg under vattenytan?</summary>Is har bara lite lägre densitet än vatten. För att lyftkraften ska bli lika stor som isbergets tyngd måste det tränga undan nästan lika mycket vatten som det självt väger. Därför hamnar omkring 90 % under ytan.</details>
