---
title: Undersök – serie- och parallellkoppling
---
<div class="bok-rad"><a class="bok bok-form" href="../pdf/skriv-i-hafte-elektriska-kretsar.pdf" target="_blank" rel="noopener"><span style="font-size:1.6rem">📘</span><span><b>Skriv-i-häfte</b><br>elektriska kretsar</span></a><a class="bok bok-form" href="https://phet.colorado.edu/sims/html/circuit-construction-kit-dc/latest/circuit-construction-kit-dc_all.html?locale=sv" target="_blank" rel="noopener"><span style="font-size:1.6rem">🔌</span><span><b>Simulering: Kretsbyggare (likström)</b><br>PhET</span></a></div>

Undersök kretsen här nedanför, eller bygg samma kretsar själv i PhET-simuleringen. Alla lampor är likadana.

## Undersök 1 – två lampor i serie och en parallellt

**Steg 1.** Koppla ett batteri och en glödlampa. Lägg till en amperemätare. Hur stor är strömmen?

**Steg 2.** Lägg till en glödlampa som är seriekopplad med den förra, och en som är parallellkopplad med de andra två.

**Steg 3.** Lägg till två amperemätare till – en i varje gren.

<div id="kk" class="kk">
<div class="kk-bar">
  <button type="button" data-steg="1" class="on">Steg 1: en lampa</button>
  <button type="button" data-steg="2">Steg 2: tre lampor</button>
  <button type="button" data-steg="3">Steg 3: fler amperemätare</button>
</div>
<div class="kk-bar kk-bar2">
  <label>Batteriets spänning: <input type="range" id="kk-v" min="1.5" max="12" step="1.5" value="9"> <b id="kk-vt">9,0 V</b></label>
  <label><input type="checkbox" id="kk-vm"> Visa spänningen över lamporna och batteriet (voltmeter)</label>
</div>
<svg id="kk-svg" viewBox="0 0 640 400" role="img" aria-label="Interaktiv krets med batteri, lampor och amperemätare"></svg>
<div id="kk-info" aria-live="polite"></div>
<p class="kk-tips">Klicka på en lampa för att skruva ur den eller skruva i den igen. Alla lampor är likadana (10 Ω).</p>
</div>
<style>
.kk{border:1px solid #d6dbe4;border-radius:14px;padding:.8rem;background:#f4f8ff;margin:1rem 0}
.kk-bar{display:flex;gap:.4rem;flex-wrap:wrap;margin-bottom:.5rem}
.kk-bar button{font:600 .9rem system-ui,sans-serif;border:1.5px solid #3a5ea8;background:#fff;color:#3a5ea8;border-radius:9px;padding:.4rem .8rem;cursor:pointer}
.kk-bar button.on{background:#3a5ea8;color:#fff}
.kk-bar2{font-size:.92rem;gap:1.2rem;align-items:center}
.kk-bar2 input[type=range]{vertical-align:middle;width:140px}
#kk-svg,.ksvg{width:100%;height:auto;background:#9cc2ff;border-radius:10px;display:block}
#kk-svg .lamp{cursor:pointer}
#kk-svg .bat{cursor:pointer}
#kk-info{min-height:1.6em;font-weight:600;margin:.5rem .2rem 0}
.kk-tips{font-size:.85rem;color:#5b6878;margin:.3rem .2rem 0}
</style>
<script>
(function(){
var R=10, V=9, steg=1, ut={L1:false,L2:false,L3:false}, vm=false, sel=null;
var svg=document.getElementById('kk-svg'), info=document.getElementById('kk-info');
function f(x,d){return x.toFixed(d===undefined?2:d).replace('.',',');}
function calc(){
  var I1=0,I3=0;
  if(steg===1){ I1=ut.L1?0:V/R; }
  else{ I1=(ut.L1||ut.L2)?0:V/(2*R); I3=ut.L3?0:V/R; }
  return {I1:I1,I3:I3,I:I1+I3};
}
function W(pts,cls){return '<polyline points="'+pts+'" fill="none" stroke="#b87351" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>';}
function lamp(id,x,y,I){
  var out=ut[id], P=I*I*R, k=Math.min(1,Math.sqrt(P/8.1)), s='';
  s+='<g class="lamp" data-id="'+id+'" tabindex="0">';
  if(!out && P>0.001){
    var n=16,len=18+60*k;
    for(var i=0;i<n;i++){var a=i/n*2*Math.PI;s+='<line x1="'+(x+Math.cos(a)*30)+'" y1="'+(y-18+Math.sin(a)*30)+'" x2="'+(x+Math.cos(a)*(30+len))+'" y2="'+(y-18+Math.sin(a)*(30+len))+'" stroke="#fff25a" stroke-width="2.5" opacity="'+(0.35+0.65*k)+'"/>';}
  }
  if(out){ s+='<rect x="'+(x-14)+'" y="'+(y-6)+'" width="28" height="18" rx="3" fill="#888"/><text x="'+x+'" y="'+(y-14)+'" text-anchor="middle" font-size="12" font-weight="700" fill="#7a1f12">urskruvad</text>'; }
  else{
    var glow=P>0.001?'rgba(255,245,150,'+(0.35+0.6*k)+')':'#dfe8f5';
    s+='<path d="M'+(x-22)+','+(y-18)+' a22,24 0 1,1 44,0 c0,10 -8,14 -9,22 h-26 c-1,-8 -9,-12 -9,-22z" fill="'+glow+'" stroke="#333" stroke-width="2"/>';
    s+='<path d="M'+(x-6)+','+(y+3)+' l0,-22 h12 v8" fill="none" stroke="#e07a5f" stroke-width="3"/>';
    s+='<rect x="'+(x-13)+'" y="'+(y+4)+'" width="26" height="14" fill="#c9c9c9" stroke="#555"/><rect x="'+(x-9)+'" y="'+(y+18)+'" width="18" height="6" fill="#222"/>';
  }
  s+='<text x="'+x+'" y="'+(y+42)+'" text-anchor="middle" font-size="14" font-weight="700" fill="#1d2733">'+id.replace('L','Lampa ')+'</text></g>';
  return s;
}
function meter(x,y,I,vert,lab){
  var w=vert?44:110,h=vert?110:44, s='<g><rect x="'+(x-w/2)+'" y="'+(y-h/2)+'" width="'+w+'" height="'+h+'" rx="6" fill="#f59a23" stroke="#333" stroke-width="2"/>';
  s+='<rect x="'+(x-34)+'" y="'+(y-13)+'" width="68" height="26" rx="5" fill="#fff" stroke="#333" transform="'+(vert?'rotate(90 '+x+' '+y+')':'')+'"/>';
  s+='<text x="'+x+'" y="'+(y+6)+'" text-anchor="middle" font-size="16" font-weight="700" fill="#111" transform="'+(vert?'rotate(90 '+x+' '+y+')':'')+'">'+f(I)+' A</text>';
  if(lab) s+='<text x="'+(vert?x-30:x)+'" y="'+(vert?y:y-28)+'" text-anchor="'+(vert?'end':'middle')+'" font-size="12" font-weight="700" fill="#1d2733">'+lab+'</text>';
  return s+'</g>';
}
function draw(){
  var c=calc(), s='';
  if(steg===1){
    s+=W('60,60 560,60 560,200 60,200 60,60');
  } else {
    s+=W('60,60 560,60 560,200 60,200 60,60')+W('60,200 60,330 560,330 560,200');
  }
  // batteri
  s+='<g class="bat" data-id="bat"><rect x="230" y="40" width="90" height="40" fill="#222" rx="4"/><rect x="320" y="40" width="40" height="40" fill="#f5a623" rx="4"/><text x="275" y="66" text-anchor="middle" font-size="13" fill="#fff" font-weight="700">−</text><text x="340" y="66" text-anchor="middle" font-size="16" fill="#222" font-weight="700">+</text><text x="295" y="30" text-anchor="middle" font-size="13" font-weight="700" fill="#1d2733">'+f(V,1)+' V</text></g>';
  s+=meter(560,125,c.I,true,steg===3?'från batteriet':'');
  if(steg===1){ s+=lamp('L1',300,200,c.I1); }
  else{
    s+=lamp('L1',200,200,c.I1)+lamp('L2',360,200,c.I1)+lamp('L3',300,330,c.I3);
    if(steg===3){ s+=meter(480,200,c.I1,false,'övre grenen')+meter(560,265,c.I3,true,'undre grenen'); }
  }
  if(steg===1){ s+=vlab(300,262,'L1'); } else { s+=vlab(200,262,'L1')+vlab(360,262,'L2')+vlab(300,392-4,'L3'); }
  s+=vlab(380,24,'bat');
  svg.innerHTML=s;
  svg.querySelectorAll('.lamp').forEach(function(g){g.addEventListener('click',function(){klick(g.getAttribute('data-id'));});});
  svg.querySelector('.bat').addEventListener('click',function(){klick('bat');});
  visa();
}
function vlab(x,y,id){return vm?'<g><rect x="'+(x-34)+'" y="'+(y-12)+'" width="68" height="22" rx="5" fill="#1d2733"/><text x="'+x+'" y="'+(y+4)+'" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">'+f(spanning(id))+' V</text></g>':'';}
function spanning(id){
  var c=calc();
  if(id==='bat') return V;
  if(ut[id]){ // över en urskruvad lampa
    if(id==='L3') return V;
    if(steg===1) return V;
    var other=id==='L1'?'L2':'L1'; return ut[other]?0:V;
  }
  if(id==='L3') return c.I3*R;
  return c.I1*R;
}
function visa(){
  var c=calc(); info.textContent='Strömmen från batteriet: '+f(c.I)+' A';
}
function klick(id){
  if(id==='bat') return;
  ut[id]=!ut[id]; draw();
}
document.querySelectorAll('#kk [data-steg]').forEach(function(b){b.addEventListener('click',function(){
  document.querySelectorAll('#kk [data-steg]').forEach(function(x){x.classList.remove('on')}); b.classList.add('on');
  steg=+b.getAttribute('data-steg'); ut={L1:false,L2:false,L3:false}; sel=null; draw();});});
document.getElementById('kk-v').addEventListener('input',function(e){V=+e.target.value;document.getElementById('kk-vt').textContent=f(V,1)+' V';draw();});
document.getElementById('kk-vm').addEventListener('change',function(e){vm=e.target.checked;draw();});
draw();
})();
</script>


### Frågor

<details><summary>1) Hur stor är strömmen i steg 1? Vad händer om du ändrar batteriets spänning?</summary>Med 9 V och en lampa på 10 Ω blir strömmen 9 / 10 = 0,90 A. Dubbelt så stor spänning ger dubbelt så stor ström – det är Ohms lag, I = U / R.</details>
<details><summary>2) Varför lyser ena lampan (lampa 3) starkare än de två andra?</summary>Lampa 3 sitter ensam i sin gren och har hela batteriets spänning över sig. Lampa 1 och 2 är seriekopplade – de delar på spänningen (4,5 V var) och resistansen i deras gren är dubbelt så stor. Då går det bara hälften så mycket ström genom dem.</details>
<details><summary>3) Varför lyser de två andra lika starkt?</summary>De är seriekopplade, så samma ström går genom båda (0,45 A). De är likadana och har samma resistans, så de får lika stor spänning och lyser lika starkt.</details>
<details><summary>4) Hur fördelas strömmen från batteriet?</summary>Strömmen från batteriet (1,35 A) delar sig i de två grenarna: 0,45 A i den övre grenen med två lampor och 0,90 A i den undre grenen med en lampa. 0,45 + 0,90 = 1,35 A – strömmen som går ut i grenarna är lika stor som strömmen från batteriet. Grenen med minst resistans får mest ström.</details>
<details><summary>5) Slå på voltmetern och läs av spänningen över lampa 1, lampa 3 och batteriet. Vad ser du?</summary>Över lampa 3 är spänningen 9 V – samma som batteriets. Över lampa 1 är den 4,5 V, eftersom lampa 1 och 2 delar på spänningen. 4,5 + 4,5 = 9 V.</details>
<details><summary>6) Skruva ur lampa 3. Vad händer med lampa 1 och 2? Skruva sedan ur lampa 1 – vad händer då?</summary>När lampa 3 skruvas ur lyser lampa 1 och 2 precis som förut – grenarna är parallellkopplade. Strömmen från batteriet minskar till 0,45 A. När lampa 1 skruvas ur slocknar både lampa 1 och 2, eftersom de sitter i serie i samma gren. Lampa 3 lyser som förut.</details>

## Undersök 2 – en lampa i serie med två parallellkopplade

Nu sitter lampa a i serie med två parallellkopplade lampor b och c – samma koppling som i [sammanfattningen](06-sammanfattning.html#en-blandad-koppling). Bygg den gärna i PhET också.

**Steg 1.** Lampa a och b i serie med en amperemätare. **Steg 2.** Lägg till lampa c parallellt med lampa b. **Steg 3.** Lägg till en amperemätare i grenen med b och en i grenen med c.

<div id="kq2" class="kk">
<div class="kk-bar">
  <button type="button" data-steg="1" class="on">Steg 1: lampa a och b</button>
  <button type="button" data-steg="2">Steg 2: lägg till lampa c</button>
  <button type="button" data-steg="3">Steg 3: fler amperemätare</button>
</div>
<div class="kk-bar kk-bar2">
  <label>Batteriets spänning: <input type="range" class="kv" min="1.5" max="12" step="1.5" value="9"> <b class="kvt">9,0 V</b></label>
  <label><input type="checkbox" class="kvm"> Visa spänningen över lamporna och batteriet (voltmeter)</label>
</div>
<svg class="ksvg" viewBox="0 0 640 400" role="img" aria-label="Interaktiv krets där lampa a är seriekopplad med två parallellkopplade lampor b och c"></svg>
<div class="kinfo" aria-live="polite" style="min-height:1.6em;font-weight:600;margin:.5rem .2rem 0"></div>
<p class="kk-tips">Klicka på en lampa för att skruva ur den eller skruva i den igen. Alla lampor är likadana (10 Ω).</p>
</div>
<script>
(function(){
var root=document.getElementById('kq2');
var R=10, V=9, steg=1, ut={a:false,b:false,c:false}, vm=false, sel=null;
var svg=root.querySelector('.ksvg'), info=root.querySelector('.kinfo');
function f(x,d){return x.toFixed(d===undefined?2:d).replace('.',',');}
function calc(){
  var Ib=0,Ic=0,I=0;
  if(ut.a) return {I:0,Ib:0,Ic:0};
  var bOn=!ut.b, cOn=(steg>1)&&!ut.c;
  if(!bOn&&!cOn) return {I:0,Ib:0,Ic:0};
  var Rp = (bOn&&cOn)? R/2 : R;
  I=V/(R+Rp); var Vp=I*Rp;
  Ib=bOn?Vp/R:0; Ic=cOn?Vp/R:0;
  return {I:I,Ib:Ib,Ic:Ic};
}
function W(pts){return '<polyline points="'+pts+'" fill="none" stroke="#b87351" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>';}
function lamp(id,x,y,I){
  var out=ut[id], P=I*I*R, k=Math.min(1,Math.sqrt(P/8.1)), s='<g class="lamp" data-id="'+id+'" tabindex="0">';
  if(!out && P>0.001){ var n=16,len=14+60*k;
    for(var i=0;i<n;i++){var a=i/n*2*Math.PI;s+='<line x1="'+(x+Math.cos(a)*30)+'" y1="'+(y-18+Math.sin(a)*30)+'" x2="'+(x+Math.cos(a)*(30+len))+'" y2="'+(y-18+Math.sin(a)*(30+len))+'" stroke="#fff25a" stroke-width="2.5" opacity="'+(0.35+0.65*k)+'"/>';} }
  if(out){ s+='<rect x="'+(x-14)+'" y="'+(y-6)+'" width="28" height="18" rx="3" fill="#888"/><text x="'+x+'" y="'+(y-14)+'" text-anchor="middle" font-size="12" font-weight="700" fill="#7a1f12">urskruvad</text>'; }
  else{ var glow=P>0.001?'rgba(255,245,150,'+(0.35+0.6*k)+')':'#dfe8f5';
    s+='<path d="M'+(x-22)+','+(y-18)+' a22,24 0 1,1 44,0 c0,10 -8,14 -9,22 h-26 c-1,-8 -9,-12 -9,-22z" fill="'+glow+'" stroke="#333" stroke-width="2"/>';
    s+='<path d="M'+(x-6)+','+(y+3)+' l0,-22 h12 v8" fill="none" stroke="#e07a5f" stroke-width="3"/>';
    s+='<rect x="'+(x-13)+'" y="'+(y+4)+'" width="26" height="14" fill="#c9c9c9" stroke="#555"/><rect x="'+(x-9)+'" y="'+(y+18)+'" width="18" height="6" fill="#222"/>'; }
  return s+'<text x="'+(x+36)+'" y="'+(y+18)+'" font-size="16" font-weight="700" fill="#7a1f12">'+id+'</text></g>';
}
function meter(x,y,I,vert,lab){
  var w=vert?44:110,h=vert?110:44, s='<g><rect x="'+(x-w/2)+'" y="'+(y-h/2)+'" width="'+w+'" height="'+h+'" rx="6" fill="#f59a23" stroke="#333" stroke-width="2"/>';
  var tr=vert?'rotate(90 '+x+' '+y+')':'';
  s+='<rect x="'+(x-34)+'" y="'+(y-13)+'" width="68" height="26" rx="5" fill="#fff" stroke="#333" transform="'+tr+'"/><text x="'+x+'" y="'+(y+6)+'" text-anchor="middle" font-size="16" font-weight="700" fill="#111" transform="'+tr+'">'+f(I)+' A</text>';
  if(lab) s+='<text x="'+(vert?x-30:x)+'" y="'+(vert?y:y-28)+'" text-anchor="'+(vert?'end':'middle')+'" font-size="12" font-weight="700" fill="#1d2733">'+lab+'</text>';
  return s+'</g>';
}
function draw(){
  var c=calc(), s='';
  s+=W('60,60 560,60 560,330 420,330 420,200 60,200 60,60');
  if(steg>1) s+=W('420,330 60,330 60,200');
  s+='<g class="bat" data-id="bat"><rect x="190" y="40" width="90" height="40" fill="#222" rx="4"/><rect x="280" y="40" width="40" height="40" fill="#f5a623" rx="4"/><text x="235" y="66" text-anchor="middle" font-size="13" fill="#fff" font-weight="700">−</text><text x="300" y="66" text-anchor="middle" font-size="16" fill="#222" font-weight="700">+</text><text x="255" y="30" text-anchor="middle" font-size="13" font-weight="700" fill="#1d2733">'+f(V,1)+' V</text></g>';
  s+=meter(440,60,c.I,false,'från batteriet');
  s+=lamp('a',560,200,c.I)+lamp('b',240,200,c.Ib);
  if(steg>1) s+=lamp('c',240,330,c.Ic);
  if(steg===3){ s+=meter(420,265,c.Ib,true,'gren b')+meter(330,330,c.Ic,false,'gren c'); }
  s+=vlab(600,250,'a')+vlab(150,250,'b')+(steg>1?vlab(150,375,'c'):'')+vlab(355,24,'bat');
  svg.innerHTML=s;
  svg.querySelectorAll('.lamp').forEach(function(g){g.style.cursor='pointer';g.addEventListener('click',function(){klick(g.getAttribute('data-id'));});});
  svg.querySelector('.bat').addEventListener('click',function(){klick('bat');});
  visa();
}
function vlab(x,y,id){return vm?'<g><rect x="'+(x-34)+'" y="'+(y-12)+'" width="68" height="22" rx="5" fill="#1d2733"/><text x="'+x+'" y="'+(y+4)+'" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">'+f(spanning(id))+' V</text></g>':'';}
function spanning(id){
  var c=calc();
  if(id==='bat') return V;
  if(id==='a') return ut.a ? ((!ut.b||(steg>1&&!ut.c))?V:0) : c.I*R;
  var Vp=(c.Ib+c.Ic>0)? (c.Ib||c.Ic)*R : 0;
  if(ut[id]) { var other=id==='b'?'c':'b'; var otherOn=other==='c'?(steg>1&&!ut.c):!ut.b; return (!ut.a && !otherOn)?V:Vp; }
  return id==='b'?c.Ib*R:c.Ic*R;
}
function visa(){
  info.textContent='Strömmen från batteriet: '+f(calc().I)+' A';
}
function klick(id){ if(id==='bat')return; ut[id]=!ut[id]; draw(); }
root.querySelectorAll('[data-steg]').forEach(function(b){b.addEventListener('click',function(){
  root.querySelectorAll('[data-steg]').forEach(function(x){x.classList.remove('on')}); b.classList.add('on');
  steg=+b.getAttribute('data-steg'); ut={a:false,b:false,c:false}; sel=null; draw();});});
root.querySelector('.kv').addEventListener('input',function(e){V=+e.target.value;root.querySelector('.kvt').textContent=f(V,1)+' V';draw();});
root.querySelector('.kvm').addEventListener('change',function(e){vm=e.target.checked;draw();});
draw();
})();
</script>


### Frågor

<details><summary>1) Vilken lampa lyser starkast i steg 2? Varför?</summary>Lampa a. All ström från batteriet går genom a (0,60 A) och delar sig sedan mellan b och c (0,30 A var). Lampa a får också större spänning: 6 V, medan b och c får 3 V var.</details>
<details><summary>2) Varför lyser b och c lika starkt?</summary>De är parallellkopplade och har samma spänning över sig. De är likadana, så de får lika mycket ström var – strömmen delar sig lika.</details>
<details><summary>3) Hur fördelas strömmen från batteriet?</summary>Hela strömmen (0,60 A) går genom lampa a. Sedan delar den sig: 0,30 A genom b och 0,30 A genom c. 0,30 + 0,30 = 0,60 A.</details>
<details><summary>4) Jämför steg 1 och steg 2. Lyser lampa a starkare eller svagare när lampa c kopplas in? Varför?</summary>Starkare. När c kopplas in parallellt med b får elektronerna en väg till och resistansen i kretsen minskar (från 20 Ω till 15 Ω). Då ökar strömmen från batteriet – från 0,45 A till 0,60 A – och all den strömmen går genom a.</details>
<details><summary>5) Skruva ur lampa b. Vad händer med lampa a och c?</summary>Lampa a lyser svagare och lampa c starkare. Nu är a och c seriekopplade och lyser lika starkt (0,45 A, 4,5 V var). Ingen lampa slocknar.</details>
<details><summary>6) Skruva ur lampa a. Vad händer?</summary>Alla lampor slocknar. Lampa a sitter i den del av kretsen som all ström måste gå igenom.</details>

## Utmaning – räkna med Ohms lag

Du kan räkna ut alla strömmar i apparna med tre formler:

<div markdown="1" style="border:1px solid #b9dfc6;border-left:5px solid #2e9e5b;background:#f3fbf6;border-radius:10px;padding:.7rem 1.1rem;margin:1rem 0">

- **Ohms lag:** U = R · I &nbsp;&nbsp; eller &nbsp;&nbsp; I = U / R
- **Seriekoppling:** R = R₁ + R₂ – resistanserna läggs ihop.
- **Parallellkoppling:** 1/R = 1/R₁ + 1/R₂ – den sammanlagda resistansen blir *mindre* än den minsta.

</div>

Alla lampor har resistansen 10 Ω och batteriet 9 V, om inget annat står. Räkna först – kontrollera sedan i apparna.

**Uppgift 1**

<img src="../img/fys_utm1.svg" alt="Två lampor på 10 Ω i serie med ett 9 V-batteri" style="max-width:300px">

<details><summary>1) Två lampor i serie (steg 1 i Undersök 2). Hur stor är den sammanlagda resistansen och strömmen?</summary>R = 10 + 10 = 20 Ω. I = U / R = 9 / 20 = <b>0,45 A</b>.</details>
**Uppgift 2**

<img src="../img/fys_utm2.svg" alt="Två lampor på 10 Ω parallellt med ett 9 V-batteri" style="max-width:300px">

<details><summary>2) Två lampor parallellt. Hur stor är den sammanlagda resistansen?</summary>1/R = 1/10 + 1/10 = 2/10, så R = 10 / 2 = <b>5 Ω</b> – hälften av en lampas resistans.</details>
**Uppgift 3**

<img src="../img/fys_utm3.svg" alt="Lampa 1 och 2 i serie, lampa 3 parallellt, 9 V" style="max-width:360px">

<details><summary>3) Undersök 1, steg 2: lampa 1 och 2 i serie, och lampa 3 parallellt med dem. Räkna ut strömmen i varje gren och från batteriet.</summary>Övre grenen: R = 10 + 10 = 20 Ω, I = 9 / 20 = 0,45 A. Undre grenen: I = 9 / 10 = 0,90 A. Från batteriet: 0,45 + 0,90 = <b>1,35 A</b>.<br>Eller med formeln: 1/R = 1/20 + 1/10 = 3/20, R = 20/3 ≈ 6,67 Ω, och I = 9 / 6,67 ≈ 1,35 A.</details>
**Uppgift 4**

<img src="../img/fys_utm4.svg" alt="Lampa a i serie med de parallellkopplade lamporna b och c, 9 V" style="max-width:380px">

<details><summary>4) Undersök 2, steg 2: lampa a i serie med de parallellkopplade lamporna b och c. Hur stor blir strömmen, och vilken spänning får varje lampa?</summary>b och c parallellt: 5 Ω. I serie med a: R = 10 + 5 = 15 Ω. I = 9 / 15 = <b>0,60 A</b>. Spänningen över a: U = 10 · 0,60 = 6 V. Över b och c: U = 5 · 0,60 = 3 V. Strömmen genom b och c: 3 / 10 = 0,30 A var.</details>
**Uppgift 5**

<img src="../img/fys_utm5.svg" alt="Tre lampor på 10 Ω parallellt med ett 9 V-batteri" style="max-width:320px">

<details><summary>5) Tre lampor parallellt med batteriet. Hur stor blir den sammanlagda resistansen och strömmen från batteriet?</summary>1/R = 1/10 + 1/10 + 1/10 = 3/10, R ≈ 3,3 Ω. I = 9 / 3,33 = <b>2,7 A</b> (0,90 A genom varje lampa).</details>
**Uppgift 6**

<img src="../img/fys_utm6.svg" alt="Motstånd på 30 Ω och 60 Ω seriekopplade och parallellkopplade med 9 V" style="max-width:620px">

<details><summary>6) Ett motstånd på 30 Ω och ett på 60 Ω kopplas till ett 9 V-batteri. Räkna ut strömmen från batteriet när de är seriekopplade och när de är parallellkopplade.</summary>Serie: R = 30 + 60 = 90 Ω, I = 9 / 90 = <b>0,10 A</b>.<br>Parallellt: 1/R = 1/30 + 1/60 = 2/60 + 1/60 = 3/60, R = 20 Ω, I = 9 / 20 = <b>0,45 A</b>. (Eller: 9/30 = 0,30 A och 9/60 = 0,15 A, tillsammans 0,45 A.)</details>
**Uppgift 7**

<img src="../img/fys_utm7.svg" alt="Två lampor på 10 Ω i serie, okänd spänning, amperemetern visar 0,50 A" style="max-width:340px">

<details><summary>7) Vilken spänning måste batteriet ha för att det ska gå 0,50 A genom två seriekopplade lampor på 10 Ω?</summary>R = 20 Ω. U = R · I = 20 · 0,50 = <b>10 V</b>.</details>
