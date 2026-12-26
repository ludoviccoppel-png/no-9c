---
title: Ljudvågor, frekvens och ton
---
## Så uppstår ljud

Allt ljud börjar med att något **vibrerar** (svänger fram och tillbaka): en gitarrsträng, ett trumskinn, stämbanden i halsen eller membranet i en högtalare. Vibrationen knuffar på luftmolekylerna intill, som knuffar på nästa, och så vidare. Molekylerna själva flyttar sig bara lite fram och tillbaka – det är **vibrationen** som sprids.

Där molekylerna trycks ihop blir det en **förtätning** (högre tryck). Där de dras isär blir det en **förtunning** (lägre tryck). När ljudvågen når örat sätter den trumhinnan i svängning i samma takt, och vi hör ett ljud.

![En ljudvåg](../img/fys8_ljudvag.svg)

Ljud behöver alltså ett material att färdas i. I rymden är det tyst – där finns inga molekyler som kan knuffa på varandra.

| Material | Ljudets fart |
|---|---|
| luft | ca 340 m/s |
| vatten | ca 1 500 m/s |
| glas | ca 4 500 m/s |
| stål | ca 5 000 m/s |

Ju tätare molekylerna sitter och ju hårdare de är bundna till varandra, desto snabbare går ljudet.

## Frekvens och amplitud

- **Frekvens** är antalet svängningar per sekund. Den mäts i **hertz (Hz)**: 1 Hz = 1 svängning per sekund. **Hög frekvens ger hög (ljus) ton, låg frekvens ger låg (mörk) ton.** Ju högre frekvens, desto kortare våglängd.
- **Amplitud** är hur kraftigt molekylerna svänger. **Stor amplitud ger starkt ljud.**

![Frekvens och amplitud](../img/fys8_frekvens_amplitud.svg)

## Prova själv: lyssna på frekvens och amplitud

Tryck på **Spela** och dra i reglagen. Börja med låg volym!

<div id="tone1" style="border:1px solid #cfd8dc;border-radius:12px;padding:12px;background:#fafcfd;max-width:640px">
<canvas id="tone-cv" width="600" height="180" style="width:100%;height:auto;display:block;background:#fff;border-radius:8px"></canvas>
<div style="display:grid;grid-template-columns:auto 1fr auto;gap:8px 12px;align-items:center;margin-top:10px">
<span>Frekvens</span><input id="tone-f" type="range" min="0" max="1000" value="400"><b id="tone-fv">440 Hz</b>
<span>Amplitud</span><input id="tone-a" type="range" min="0" max="100" value="30"><b id="tone-av">30 %</b>
</div>
<div style="margin-top:10px;display:flex;gap:10px;flex-wrap:wrap">
<button id="tone-play" type="button" style="padding:.4rem 1rem;border-radius:8px;border:1px solid #1e88e5;background:#1e88e5;color:#fff;cursor:pointer">▶ Spela</button>
<select id="tone-type" style="padding:.35rem;border-radius:8px;border:1px solid #90a4ae">
<option value="sine">Ren ton (stämgaffel)</option><option value="triangle">Mjuk klang (flöjt)</option><option value="sawtooth">Många övertoner (fiol)</option><option value="square">Fyrkant (gammalt dataspel)</option></select>
</div>
<p style="font-size:.9rem;color:#555;margin:.6rem 0 0">Prova att hålla samma frekvens men byta klang: tonhöjden är densamma, men ljudet låter olika – det är <b>klangfärg</b>.</p>
</div>
<script>
(function(){var cv=document.getElementById('tone-cv'),g=cv.getContext('2d'),fs=document.getElementById('tone-f'),as=document.getElementById('tone-a'),ty=document.getElementById('tone-type'),btn=document.getElementById('tone-play');
var ctx=null,osc=null,gain=null,on=false,ph=0;
function freq(){return Math.round(50*Math.pow(10000/50,fs.value/1000))}
function amp(){return as.value/100}
function upd(){document.getElementById('tone-fv').textContent=freq()+' Hz';document.getElementById('tone-av').textContent=as.value+' %';
if(osc){osc.frequency.setTargetAtTime(freq(),ctx.currentTime,.02);osc.type=ty.value;gain.gain.setTargetAtTime(amp()*0.3,ctx.currentTime,.02)}}
function start(){try{ctx=ctx||new (window.AudioContext||window.webkitAudioContext)();osc=ctx.createOscillator();gain=ctx.createGain();gain.gain.value=0;osc.connect(gain).connect(ctx.destination);osc.start();on=true;btn.textContent='■ Stoppa';upd()}catch(e){btn.textContent='Ljud stöds inte'}}
function stop(){if(osc){gain.gain.setTargetAtTime(0,ctx.currentTime,.03);var o=osc;setTimeout(function(){try{o.stop()}catch(e){}},150);osc=null}on=false;btn.textContent='▶ Spela'}
btn.addEventListener('click',function(){on?stop():start()});[fs,as,ty].forEach(function(e){e.addEventListener('input',upd)});
function shape(x){var t=ty.value,s=x-Math.floor(x);if(t==='sine')return Math.sin(2*Math.PI*x);if(t==='square')return s<.5?1:-1;if(t==='sawtooth')return 2*s-1;return s<.5?4*s-1:3-4*s}
function draw(){var W=cv.width,H=cv.height;g.clearRect(0,0,W,H);g.strokeStyle='#ddd';g.beginPath();g.moveTo(0,H/2);g.lineTo(W,H/2);g.stroke();
var f=freq(),cyc=Math.max(1.5,Math.min(40,f/40)),A=amp()*(H/2-12);g.strokeStyle='#1e88e5';g.lineWidth=2.5;g.beginPath();
for(var x=0;x<=W;x+=2){var y=H/2-A*shape(x/W*cyc+ph);x?g.lineTo(x,y):g.moveTo(x,y)}g.stroke();ph+=on?0.02:0;
g.fillStyle='#555';g.font='13px sans-serif';g.fillText(f<20?'infraljud':f>20000?'ultraljud':(f<250?'låg ton':f<2000?'mellanton':'hög ton'),10,18);requestAnimationFrame(draw)}
upd();draw()})();
</script>

Människan hör ungefär **20–20 000 Hz**. Unga hör ofta högre toner än vuxna – förmågan att höra höga toner minskar med åldern, och ännu mer om man utsätts för höga ljud.

## Resonans

Om en gitarrsträng spelar en ton börjar också gitarrens trälåda och luften inuti att svänga med samma frekvens. Då förstärks ljudet. Det kallas **resonans**. Tonen blir densamma men amplituden blir större. Därför har nästan alla instrument en resonanslåda, och därför kan en sångare som sjunger rätt ton få ett glas att vibrera.

## Grundton, övertoner och klangfärg

En **stämgaffel** svänger nästan bara med en frekvens – en **ren ton**. Ett instrument som spelar samma ton har både en **grundton** och flera **övertoner** med högre frekvenser. Blandningen av övertoner ger instrumentet dess **klangfärg**. Det är därför en fiol och en flöjt låter olika fast de spelar samma ton – och därför du känner igen dina kompisars röster.

## Musikinstrument

- **Stränginstrument** (gitarr, fiol, piano): kortare, tunnare och mer spänd sträng ger högre ton.
- **Blåsinstrument** (flöjt, trumpet): en luftpelare svänger. Kortare luftpelare ger högre ton.
- **Slagverk** (trummor): ett skinn eller en metallbit vibrerar. Mindre och mer spänt ger högre ton.
