---
title: Kryssfrågor – värmeöverföring
---
Testa dig själv på avsnittet "Värme sprids på tre sätt" i [Värme och temperatur](01-varme-och-temperatur.html#värme-sprids-på-tre-sätt) – ledning, strömning och strålning. **Det kan finnas flera rätta påståenden i varje fråga.** Kryssa i alla som stämmer och tryck sedan på **Rätta**.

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
var Q=[{"q": "Ledning. Vilka påståenden stämmer?", "o": ["Vid ledning krockar partiklarna och för energin vidare utan att själva byta plats.", "Ledning kan bara ske i gaser.", "Metaller leder värme bra, bland annat för att de har fria elektroner.", "Ett stekpannehandtag av metall blir varmt genom ledning.", "En metallstång känns kallare än en trästång i samma rum eftersom metallen har lägre temperatur."], "a": [0, 2, 3], "e": "Ledning sker främst i fasta ämnen men även i vätskor och gaser. Metallen och träet har samma temperatur – metallen känns kallare för att den leder bort värmen från handen snabbare."}, {"q": "Isolering. Vilka påståenden stämmer?", "o": ["Trä, plast och luft leder värme dåligt.", "En fleecetröja håller värmen bra eftersom det finns mycket luft i den.", "Frigolit används som isolering eftersom det leder värme bra.", "En dålig värmeledare kallas för isolator.", "Ett kylskåp har isolerade väggar så att det inte ska komma in värme utifrån."], "a": [0, 1, 3, 4], "e": "Frigolit isolerar just för att det leder värme dåligt – det innehåller mycket luft."}, {"q": "Strömning. Vilka påståenden stämmer?", "o": ["Strömning sker i vätskor och gaser.", "Strömning sker lättast i fasta ämnen.", "Varm luft stiger eftersom den har lägre densitet än kall luft.", "Kall vätska eller gas sjunker.", "Luften i ett rum värms av ett element genom strömning: varm luft stiger och kall luft sjunker mot elementet."], "a": [0, 2, 3, 4], "e": "I fasta ämnen sitter partiklarna på sina platser och kan inte strömma iväg."}, {"q": "Strålning. Vilka påståenden stämmer?", "o": ["Bara solen sänder ut strålning.", "Allt som är varmt sänder ut strålning, även din kropp.", "Det mesta av värmestrålningen är infraröd strålning som vi inte kan se.", "Strålning kan gå genom tomrum, till exempel genom rymden.", "Strålning behöver luft för att kunna spridas."], "a": [1, 2, 3], "e": "En brasa, ett element och din kropp strålar också. Strålning behöver inget ämne att färdas i."}, {"q": "Strålning och ytor. Vilka påståenden stämmer?", "o": ["Mörka, matta ytor tar upp mycket strålning.", "Blanka ytor reflekterar mycket av strålningen.", "En svart bil i solen får högre temperatur än en vit bil.", "Vita kläder tar upp mer strålning än svarta.", "En räddningsfilt är blank för att reflektera tillbaka kroppens värmestrålning."], "a": [0, 1, 2, 4], "e": "Ljusa och blanka ytor reflekterar strålning, så vita kläder tar upp mindre strålning än svarta."}, {"q": "Du kokar vatten i en kastrull på en gasspis. Vilka påståenden stämmer?", "o": ["Kastrullens handtag blir varmt genom ledning.", "Vattnet i kastrullen strömmar runt: varmt vatten stiger och kallt sjunker.", "Lågan värmer kastrullen bara genom ledning.", "Lågan sänder ut strålning både uppåt mot kastrullen och åt sidorna.", "De heta gaserna från lågan strömmar upp mot kastrullens botten och värmer den."], "a": [0, 1, 3, 4], "e": "I kastrullen sprids värmen på alla tre sätten samtidigt. Lågan värmer kastrullen genom strålning och genom att de heta gaserna strömmar upp mot botten."}];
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
