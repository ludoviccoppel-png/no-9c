---
title: Kryssfrågor – värmekapacitet
---
Testa dig själv på sidan [Värmekapacitet](02-varmekapacitet.html). **Det kan finnas flera rätta påståenden i varje fråga.** Kryssa i alla som stämmer och tryck sedan på **Rätta**.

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
var Q=[{"q": "Specifik värmekapacitet. Vilka påståenden stämmer?", "o": ["Specifik värmekapacitet är hur mycket energi som behövs för att höja temperaturen hos 1 kg av ett ämne med 1 °C.", "Alla ämnen har samma specifika värmekapacitet.", "Ett ämne med hög värmekapacitet behöver mycket energi för att temperaturen ska stiga.", "Ett ämne med hög värmekapacitet ändrar temperatur långsamt.", "Specifik värmekapacitet mäts med en termometer."], "a": [0, 2, 3], "e": "Olika ämnen har olika värmekapacitet. En termometer mäter temperatur – värmekapaciteten tar man reda på genom att mäta hur mycket energi som behövs."}, {"q": "1 kg vatten och 1 kg järn tar upp lika mycket värme. Vilka påståenden stämmer?", "o": ["Järnets temperatur stiger ungefär 9 gånger mer än vattnets.", "Vattnets temperatur stiger mest.", "Vatten har mycket högre värmekapacitet än järn.", "Det behövs ungefär 4 200 J för att höja temperaturen hos 1 kg vatten med 1 °C.", "Det behövs mer energi för att höja temperaturen hos 1 kg järn än hos 1 kg vatten med 1 °C."], "a": [0, 2, 3], "e": "Järn behöver bara ca 450 J per kg och grad, vatten ca 4 200 J. Därför stiger järnets temperatur mycket mer."}, {"q": "Vart tar energin vägen när ett ämne tar upp värme?", "o": ["En del av energin får partiklarna att röra sig snabbare – det syns som en högre temperatur.", "En del av energin kan gå till att molekylerna snurrar och till krafterna mellan partiklarna.", "Den energi som går till krafterna mellan partiklarna höjer inte temperaturen.", "All energi går alltid till att höja temperaturen.", "I vatten går en stor del av energin till att molekylerna snurrar och drar i varandra."], "a": [0, 1, 2, 4], "e": "Energin delas upp. Bara den del som får partiklarna att röra sig snabbare höjer temperaturen – därför stiger vattnets temperatur långsamt."}, {"q": "Vatten i vardagen. Vilka påståenden stämmer?", "o": ["Havet värms upp långsammare än land på sommaren.", "Havet svalnar långsammare än land på hösten, så det är ofta mildare vid kusten.", "En värmeflaska med vatten håller värmen länge eftersom vatten har hög värmekapacitet.", "Fyllningen i en pizza kan bränna i munnen fast kanten har svalnat, eftersom fyllningen innehåller mycket vatten.", "Vatten och matolja som får lika mycket värme får lika stor temperaturökning."], "a": [0, 1, 2, 3], "e": "Matoljans temperatur stiger ungefär dubbelt så mycket, eftersom vatten behöver ungefär dubbelt så mycket energi per grad."}, {"q": "Energin kommer tillbaka. Vilka påståenden stämmer?", "o": ["När ett varmt ämne svalnar ger det ifrån sig värme till omgivningen.", "Den energi som ett ämne har lagrat finns kvar i ämnet tills det svalnar.", "Ett ämne med hög värmekapacitet kan ge ifrån sig mycket värme när det svalnar.", "När ett ämne svalnar försvinner energin.", "Havet lagrar värme från sommaren och ger ifrån sig den på hösten."], "a": [0, 1, 2, 4], "e": "Energin försvinner inte – den ges ifrån som värme till omgivningen när ämnet svalnar."}, {"q": "Samma temperatur – olika mycket energi. Vilka påståenden stämmer?", "o": ["Luften och plåten i en ugn på 200 °C har samma temperatur.", "Man bränner sig på plåten eftersom den har högre temperatur än luften i ugnen.", "Plåten lämnar över mycket energi till huden på kort tid, eftersom den har tätt packade atomer och leder värme bra.", "Vatten på 80 °C är farligare än luft på 80 °C i en bastu, eftersom många fler partiklar lämnar över energi till huden.", "I bastun kyls huden av att svetten avdunstar."], "a": [0, 2, 3, 4], "e": "Plåten och luften har samma temperatur. Skillnaden är hur mycket energi som kan gå över till huden – det beror på hur mycket ämne det finns och hur bra det leder värme."}];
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
