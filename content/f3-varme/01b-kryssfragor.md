---
title: Kryssfrågor – värme och temperatur
---
Testa dig själv på första delen av [Värme och temperatur](01-varme-och-temperatur.html) – allt före "Värme sprids på tre sätt". **Det kan finnas flera rätta påståenden i varje fråga.** Kryssa i alla som stämmer och tryck sedan på **Rätta**.

<div id="kq"></div>
<p><button type="button" id="kq-ratta" class="kq-btn">Rätta</button> <button type="button" id="kq-om" class="kq-btn kq-btn2">Börja om</button></p>
<div id="kq-res" aria-live="polite"></div>

<style>
.kq-q{border:1px solid #d6dbe4;border-radius:12px;padding:.8rem 1rem;margin:0 0 1rem;background:#fff}
.kq-q h3{margin:.1rem 0 .5rem;font-size:1.02rem}
.kq-o{display:flex;gap:.55rem;align-items:flex-start;padding:.3rem .45rem;border-radius:8px;cursor:pointer}
.kq-o:hover{background:#f3f6fa}
.kq-o input{margin-top:.25rem;width:1.05rem;height:1.05rem;flex:none}
.kq-o.ratt{background:#e7f6ec}.kq-o.fel{background:#fdecea}.kq-o.miss{outline:2px dashed #2e9e5b}
.kq-fb{margin:.5rem 0 0;font-size:.95rem}.kq-fb b{margin-right:.3rem}
.kq-btn{font:600 1rem system-ui,sans-serif;border:0;border-radius:10px;padding:.55rem 1.2rem;background:#d9472b;color:#fff;cursor:pointer}
.kq-btn2{background:#6b7280}
#kq-res{font-size:1.1rem;font-weight:700;margin:.6rem 0 1.5rem}
</style>
<script>
(function(){
var Q=[{"q": "Partiklar och temperatur. Vilka påståenden stämmer?", "o": ["Allt omkring oss är uppbyggt av mycket små partiklar, till exempel atomer och molekyler.", "Partiklarna i ett fast ämne står helt stilla.", "Ju högre temperatur ett ämne har, desto snabbare rör sig partiklarna.", "Temperatur är ett mått på hur snabbt partiklarna rör sig i genomsnitt.", "Partiklarna är så stora att man kan se dem i ett vanligt mikroskop."], "a": [0, 2, 3], "e": "Partiklarna i fast form vibrerar på sina platser – de står inte stilla. Partiklarna är för små för att synas ens i ett vanligt mikroskop."}, {"q": "Fast form, vätskeform och gasform. Vilka påståenden stämmer?", "o": ["I fast form vibrerar partiklarna på sina platser.", "I vätskeform kan partiklarna glida förbi varandra.", "I gasform är partiklarna långt ifrån varandra och rör sig fritt.", "I gasform sitter partiklarna tätare än i fast form.", "Partiklarna i en vätska rör sig inte alls."], "a": [0, 1, 2], "e": "I en gas är partiklarna långt ifrån varandra. I en vätska rör sig partiklarna hela tiden och glider förbi varandra."}, {"q": "Den absoluta nollpunkten. Vilka påståenden stämmer?", "o": ["Den absoluta nollpunkten är ungefär −273 °C.", "Vid den absoluta nollpunkten rör sig partiklarna (förenklat) inte alls.", "Det finns temperaturer som är lägre än den absoluta nollpunkten.", "Vatten fryser vid den absoluta nollpunkten.", "Den absoluta nollpunkten är den lägsta temperatur som finns."], "a": [0, 1, 4], "e": "Lägre än den absoluta nollpunkten går inte. Vatten fryser redan vid 0 °C."}, {"q": "Energi. Vilka påståenden stämmer?", "o": ["Energi är det som gör att saker kan förändras, till exempel få fart, lysa eller bli varmare.", "Energi mäts i joule (J).", "Energi kan finnas lagrad i ett föremål, till exempel termisk energi i vattnet i ett badkar.", "Energi kan byta form, till exempel från elektrisk energi i en spisplatta till värme som går in i en kastrull.", "Energi mäts i grader Celsius (°C)."], "a": [0, 1, 2, 3], "e": "Grader Celsius är enheten för temperatur. Energi mäts i joule."}, {"q": "Temperatur och värme. Vilka påståenden stämmer?", "o": ["Värme är energi som överförs från högre till lägre temperatur.", "Temperatur mäts med en termometer.", "Värme och temperatur betyder samma sak i fysiken.", "Värme kan gå från ett kallt föremål till ett varmare.", "Värme mäts i joule (J)."], "a": [0, 1, 4], "e": "Värme är energi på väg, temperatur är hur snabbt partiklarna rör sig. Värme går alltid från högre till lägre temperatur, aldrig tvärtom."}, {"q": "Ett varmt och ett kallt föremål rör vid varandra. Vilka påståenden stämmer?", "o": ["De snabba partiklarna i det varma föremålet krockar med de långsammare partiklarna i det kalla.", "Vid krockarna lämnar de snabba partiklarna över en del av sin energi.", "Det varma föremålets temperatur stiger.", "Värmen fortsätter att flytta sig tills båda föremålen har samma temperatur.", "När båda har samma temperatur säger man att de är i termisk jämvikt."], "a": [0, 1, 3, 4], "e": "Det varma föremålet svalnar – dess temperatur sjunker – medan det kalla föremålets temperatur stiger."}, {"q": "En kopp kaffe (80 °C) står i ett rum (20 °C). Vilka påståenden stämmer?", "o": ["Värme går från kaffet till luften i rummet.", "Kyla går från luften in i kaffet.", "Kaffet svalnar tills det har samma temperatur som rummet.", "Partiklarna i kaffet rör sig långsammare när kaffet svalnar.", "Kaffet blir till slut kallare än rummet."], "a": [0, 2, 3], "e": "Det finns ingen ”kyla” som flyttar sig – det är värme som går från det varmare till det kallare. Kaffet svalnar bara tills det har samma temperatur som rummet."}, {"q": "Värme i vardagen. Vilka påståenden stämmer?", "o": ["När du gnuggar händerna stiger händernas temperatur.", "När du gnuggar händerna byter energin i rörelsen form, så att partiklarna i huden rör sig snabbare.", "När du håller en snöboll går värme från handen till snöbollen.", "När du håller en snöboll går kyla från snöbollen in i handen.", "Ett badkar med varmt vatten har mer termisk energi än en brinnande tändsticka, trots att tändstickan har högre temperatur."], "a": [0, 1, 2, 4], "e": "Det är värme som går ut från handen – därför fryser du. Badkaret har lägre temperatur men så många fler partiklar att det totalt innehåller mycket mer termisk energi."}];
var root=document.getElementById('kq');
Q.forEach(function(q,i){
  var d=document.createElement('div');d.className='kq-q';
  var h='<h3>'+(i+1)+'. '+q.q+'</h3>';
  q.o.forEach(function(o,j){h+='<label class="kq-o"><input type="checkbox" name="q'+i+'" value="'+j+'"><span>'+'ABCDE'[j]+'. '+o+'</span></label>';});
  d.innerHTML=h+'<div class="kq-fb" hidden></div>';root.appendChild(d);
});
function ratta(){
  var tot=0;
  Q.forEach(function(q,i){
    var box=root.children[i],ok=true;
    box.querySelectorAll('.kq-o').forEach(function(l,j){
      var c=l.querySelector('input').checked,r=q.a.indexOf(j)>=0;
      l.classList.remove('ratt','fel','miss');
      if(c&&r)l.classList.add('ratt'); else if(c&&!r){l.classList.add('fel');ok=false;} else if(!c&&r){l.classList.add('miss');ok=false;}
    });
    if(ok)tot++;
    var fb=box.querySelector('.kq-fb');fb.hidden=false;
    fb.innerHTML=(ok?'<b style="color:#17824a">✓ Rätt!</b>':'<b style="color:#c0392b">✗ Inte helt rätt.</b> Rätt svar: '+q.a.map(function(k){return 'ABCDE'[k]}).join(', ')+'. ')+q.e;
  });
  document.getElementById('kq-res').innerHTML='Du hade '+tot+' av '+Q.length+' frågor helt rätt.<br><span style="font-weight:400;font-size:.92rem">Grönt = rätt kryss · rött = fel kryss · streckad grön ram = rätt påstående som du missade.</span>';
}
document.getElementById('kq-ratta').onclick=ratta;
document.getElementById('kq-om').onclick=function(){root.querySelectorAll('input').forEach(function(x){x.checked=false});root.querySelectorAll('.kq-o').forEach(function(l){l.classList.remove('ratt','fel','miss')});root.querySelectorAll('.kq-fb').forEach(function(f){f.hidden=true});document.getElementById('kq-res').textContent='';window.scrollTo(0,root.offsetTop-80);};
})();
</script>
