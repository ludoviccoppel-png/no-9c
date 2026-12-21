---
title: Tröghet
---
Tänk dig att du skjuter en kundvagn full med tunga varor. Det är jobbigt att få den att börja rulla. När den väl rullar i din gångfart är det mycket lättare att hålla den igång. Men när du kommer fram till kassan blir det tungt igen – nu för att få stopp på den.

![Kundvagn och tröghet](../img/fys_troghet.svg)

Orsaken kallas **tröghet**. Kundvagnen ”vill” behålla sin hastighet, och det krävs en kraft för att ändra den. När vagnen rullar med konstant hastighet fortsätter den så tills en kraft ändrar det. I praktiken bromsar friktionen i hjulen lite, så du behöver fortfarande skjuta – men med en mycket mindre kraft än den som krävs för att ändra vagnens hastighet.

**Ett föremål i vila förblir i vila om det inte påverkas av en kraft. Ett föremål i rörelse fortsätter med samma fart och riktning (rakt fram) om det inte påverkas av en kraft.**

Kom ihåg att krafter kan ta ut varandra. Boken på bordet påverkas av tyngdkraften, men normalkraften tar ut den – boken ligger still. När kundvagnen rullar med konstant fart tar din kraft ut friktionskraften. Den sammanlagda kraften blir noll, och vagnen fortsätter rakt fram med samma fart.

**Större massa ger större tröghet.** Det är svårare att sätta en full kundvagn i rörelse – och att stoppa den – än en tom.

Bilbälten och krockkuddar finns på grund av trögheten: när bilen tvärbromsar fortsätter din kropp framåt.

<div class="trog-anim" style="max-width:640px;margin:1rem 0;border:1px solid #d6dde6;border-radius:12px;overflow:hidden;background:#f7fbff">
<svg viewBox="0 0 640 260" style="display:block;width:100%" role="img" aria-label="Animering: en kundvagn tvärbromsar mot ett hinder och varorna flyger vidare framåt">
<rect x="0" y="0" width="640" height="260" fill="#eef5fb"/>
<rect x="0" y="222" width="640" height="38" fill="#c9d3dc"/>
<rect x="400" y="182" width="14" height="40" rx="3" fill="#7a5230"/>
<text x="407" y="176" text-anchor="middle" font-size="11" fill="#555">kant</text>
<g id="tg-cart">
<path d="M0,130 h120 l-14,62 h-92 z" fill="#dfe6ee" stroke="#4a5a6a" stroke-width="3"/>
<g stroke="#4a5a6a" stroke-width="1.5" opacity=".6"><line x1="20" y1="140" x2="114" y2="140"/><line x1="18" y1="155" x2="111" y2="155"/><line x1="16" y1="170" x2="108" y2="170"/><line x1="40" y1="132" x2="36" y2="190"/><line x1="70" y1="132" x2="68" y2="190"/><line x1="98" y1="132" x2="96" y2="190"/></g>
<path d="M0,130 l-28,-22 h-12" fill="none" stroke="#4a5a6a" stroke-width="4" stroke-linecap="round"/>
<line x1="14" y1="192" x2="10" y2="208" stroke="#4a5a6a" stroke-width="3"/><line x1="106" y1="192" x2="110" y2="208" stroke="#4a5a6a" stroke-width="3"/>
<circle cx="10" cy="213" r="9" fill="#333"/><circle cx="110" cy="213" r="9" fill="#333"/>
</g>
<g id="tg-goods">
<g><rect x="20" y="98" width="26" height="34" rx="3" fill="#e74c3c"/><rect x="24" y="106" width="18" height="8" fill="#fff" opacity=".8"/></g>
<g><rect x="50" y="88" width="20" height="44" rx="6" fill="#3498db"/><rect x="55" y="84" width="10" height="6" fill="#2c3e50"/></g>
<g><circle cx="88" cy="118" r="14" fill="#f39c12"/><path d="M88,104 q3,-6 8,-6" stroke="#27ae60" stroke-width="3" fill="none"/></g>
<g><rect x="74" y="106" width="0" height="0"/><ellipse cx="108" cy="122" rx="10" ry="10" fill="#f1c40f"/></g>
</g>
<text id="tg-label" x="320" y="34" text-anchor="middle" font-size="17" font-weight="700" fill="#1d2a44"></text>
<text id="tg-sub" x="320" y="56" text-anchor="middle" font-size="13" fill="#555"></text>
</svg>
<div style="display:flex;gap:8px;padding:8px 10px;border-top:1px solid #d6dde6;background:#fff;align-items:center;flex-wrap:wrap">
<button type="button" id="tg-play" style="font:inherit;padding:6px 14px;border-radius:8px;border:0;background:#2a8ab0;color:#fff;cursor:pointer">▶ Spela</button>
<button type="button" id="tg-slow" style="font:inherit;padding:6px 14px;border-radius:8px;border:1px solid #2a8ab0;background:#fff;color:#2a8ab0;cursor:pointer">🐢 Slow motion</button>
<span style="font-size:.88rem;color:#555">Vagnen stoppas av kanten – men ingen kraft stoppar varorna.</span>
</div>
</div>
<script>
(function(){
var svg=document.querySelector('.trog-anim svg'); if(!svg) return;
var cart=svg.querySelector('#tg-cart'), goods=[].slice.call(svg.querySelectorAll('#tg-goods > g')),
    lab=svg.querySelector('#tg-label'), sub=svg.querySelector('#tg-sub');
var base=[{x:20,w:26,b:132},{x:50,w:20,b:132},{x:74,w:28,b:132},{x:98,w:20,b:132}];
var V=150, STOP=280, G=520, raf=null, speed=1;
function reset(){cart.setAttribute('transform','translate(20,0)');goods.forEach(function(g){g.setAttribute('transform','translate(20,0)')});lab.textContent='';sub.textContent='';}
function run(sp){speed=sp; if(raf) cancelAnimationFrame(raf); reset();
 var t0=null, st=goods.map(function(){return {x:20,y:0,vx:V,vy:0,rot:0,land:false}}), cx=20, stopped=false, tStop=0;
 function step(ts){ if(!t0) t0=ts; var dt=Math.min(0.05,(ts-(step.last||ts))/1000)*speed; step.last=ts; var T=(ts-t0)/1000*speed;
  if(!stopped){ cx+=V*dt; if(cx>=STOP){cx=STOP;stopped=true;tStop=T;} }
  cart.setAttribute('transform','translate('+cx+',0)');
  lab.textContent = !stopped ? 'Vagnen och varorna rullar med samma fart' : 'Tvärstopp! Vagnen stannar …';
  sub.textContent = !stopped ? '' : '… men varorna fortsätter framåt på grund av trögheten';
  st.forEach(function(s,i){
   if(!stopped){ s.x=cx; }
   else{
     if(!s.land){ s.x+=s.vx*dt; var front=base[i].x+s.x; var inCart = front < cx+118;
       if(!inCart || s.vy!==0){ s.vy+=G*dt; s.y+=s.vy*dt; s.rot+= (i%2?1:-1)*140*dt; }
       if(s.y>=88-(i==1?0:0)+ (base[i].b<0?0:0) && s.y>0 && 132+s.y>=222){ s.y=222-132; s.land=true; s.vy=0; }
     } else { s.vx*=Math.pow(0.001,dt); s.x+=s.vx*dt; }
   }
   var cxp=base[i].x+base[i].w/2, cyp=base[i].b-15;
   goods[i].setAttribute('transform','translate('+s.x+','+s.y+') rotate('+s.rot.toFixed(1)+' '+cxp+' '+cyp+')');
  });
  if(!stopped || T-tStop<3.2) raf=requestAnimationFrame(step); else {raf=null;}
 }
 step.last=null; raf=requestAnimationFrame(step);
}
reset();
document.getElementById('tg-play').onclick=function(){run(1)};
document.getElementById('tg-slow').onclick=function(){run(0.35)};
})();
</script>

📺 Genomgångar: [Newtons första lag (del 1)](https://www.canva.com/design/DAHcN70QNfE/RfvMmqLFnzVRaXNcX6c7Bg) · [Newtons första lag (del 2)](https://www.canva.com/design/DAHcODrtyok/tji6nKpKMzwxv1xmsOu0Lg)
