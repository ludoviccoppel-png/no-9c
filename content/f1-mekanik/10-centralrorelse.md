---
title: Centralrörelse
---
<div class="bok-rad"><div class="bok"><img src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSZ7FMlpjOrSgJ2PqrLF4NXlx6UIKNh9cIxe6DiAWn0zw&amp;s=10" alt="Omslag: Titano Fysik" width="48" style="width:48px;max-width:48px;height:auto" loading="lazy"><span><b>Läs i boken:</b><br>Titano Fysik, sid. 57</span></div><a class="bok bok-form" href="https://inlasta.ilteducation.se/books/K9CJAz5fIGMXH6TKF8hgp" target="_blank" rel="noopener"><span style="font-size:1.6rem">🎧</span><span><b>Lyssna på boken</b><br>Titano Fysik – Inläsningstjänst</span></a><a class="bok bok-form bok-film" href="https://app.begreppa.se/videos/fysik/krafter-och-rorelser/vad-ar-centripetalkraft" target="_blank" rel="noopener"><span style="font-size:1.6rem">🎬</span><span><b>Film: Vad är centripetalkraft?</b><br>Begreppa</span></a></div>

En **centralrörelse** är när ett föremål rör sig i en cirkelbana runt en mittpunkt – t.ex. en slägga som snurras, en karusell eller månen runt jorden.

Hela tiden verkar en kraft **in mot mitten** av cirkeln. Den kallas **centripetalkraft**. Utan den skulle föremålet inte svänga utan fortsätta rakt fram.

<div class="cr-anim" id="cr1" style="max-width:560px;margin:1rem 0;border:1px solid #d6dde6;border-radius:12px;overflow:hidden;background:#f7fbff">
<svg viewBox="0 0 560 400" style="display:block;width:100%" role="img" aria-label="Animering: en boll snurras i ett snöre sedd ovanifrån och far iväg rakt fram när snöret släpps">
<defs><marker id="crm" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="context-stroke"/></marker></defs>
<rect width="560" height="400" fill="#eef5fb"/>
<circle cx="280" cy="210" r="130" fill="none" stroke="#9fb3c8" stroke-width="2" stroke-dasharray="6 7"/>
<path class="trail" d="" fill="none" stroke="#e67e22" stroke-width="2" stroke-dasharray="5 5" opacity=".8"/>
<line class="str" x1="280" y1="210" x2="410" y2="210" stroke="#7a5230" stroke-width="3"/>
<circle cx="280" cy="210" r="11" fill="#f1c7a3" stroke="#a0715a" stroke-width="2"/><text x="280" y="244" text-anchor="middle" font-size="12" fill="#555">handen</text>
<line class="aF" x1="0" y1="0" x2="0" y2="0" stroke="#d9472b" stroke-width="5" marker-end="url(#crm)"/>
<line class="aV" x1="0" y1="0" x2="0" y2="0" stroke="#2a8ab0" stroke-width="5" marker-end="url(#crm)"/>
<circle class="ball" cx="410" cy="210" r="14" fill="#e74c3c" stroke="#922" stroke-width="2"/>
<text class="tF" font-size="13" font-weight="700" fill="#d9472b"></text><text class="tV" font-size="13" font-weight="700" fill="#2a8ab0"></text>
<text class="head" x="280" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="#1d2a44"></text>
<text class="sub" x="280" y="48" text-anchor="middle" font-size="12.5" fill="#555"></text>
</svg>
<div style="display:flex;gap:8px;padding:8px 10px;border-top:1px solid #d6dde6;background:#fff;align-items:center;flex-wrap:wrap">
<button type="button" data-m="spin" style="font:inherit;padding:6px 14px;border-radius:8px;border:0;background:#2a8ab0;color:#fff;cursor:pointer">▶ Snurra</button>
<button type="button" data-m="release" style="font:inherit;padding:6px 12px;border-radius:8px;border:1px solid #2a8ab0;background:#fff;color:#2a8ab0;cursor:pointer">✋ Släpp snöret</button>
<button type="button" data-m="reset" style="font:inherit;padding:6px 12px;border-radius:8px;border:1px solid #2a8ab0;background:#fff;color:#2a8ab0;cursor:pointer">↺ Börja om</button>
<span style="font-size:.88rem;color:#555"><b style="color:#d9472b">röd</b> = kraft in mot mitten, <b style="color:#2a8ab0">blå</b> = rörelseriktning</span>
</div></div>
<script>
(function(){var r=document.getElementById('cr1');if(!r)return;var s=r.querySelector('svg'),q=function(c){return s.querySelector('.'+c)};
var CX=280,CY=210,R=130,W=1.4,ang=0,mode='stop',bx=410,by=210,vx=0,vy=0,raf=null,last=null,trail=[];
function ar(el,x1,y1,x2,y2,sh){el.setAttribute('x1',x1);el.setAttribute('y1',y1);el.setAttribute('x2',x2);el.setAttribute('y2',y2);el.style.display=sh?'':'none';}
function tx(el,x,y,t){el.setAttribute('x',x);el.setAttribute('y',y);el.textContent=t;el.setAttribute('text-anchor','middle');}
function draw(){var b=q('ball');b.setAttribute('cx',bx);b.setAttribute('cy',by);
 var onStr=mode!='free';q('str').style.display=onStr?'':'none';if(onStr){q('str').setAttribute('x2',bx);q('str').setAttribute('y2',by);}
 var ux=(CX-bx)/R,uy=(CY-by)/R;ar(q('aF'),bx+ux*18,by+uy*18,bx+ux*70,by+uy*70,mode=='spin');tx(q('tF'),bx+ux*95,by+uy*95+4,mode=='spin'?'kraft':'');
 var sp=Math.hypot(vx,vy)||1,dx=vx/sp,dy=vy/sp;ar(q('aV'),bx+dx*18,by+dy*18,bx+dx*75,by+dy*75,mode!='stop');tx(q('tV'),bx+dx*98-dy*0,by+dy*98+4,mode!='stop'?'fart':'');
 q('trail').setAttribute('d',trail.length?'M'+trail.map(function(p){return p[0].toFixed(1)+','+p[1].toFixed(1)}).join(' L'):'');
 q('head').textContent={stop:'Bollen sitter i ett snöre – sedd ovanifrån',spin:'Snöret drar hela tiden in bollen mot mitten',free:'Snöret släppt – ingen kraft in mot mitten'}[mode];
 q('sub').textContent={stop:'Tryck på ▶ Snurra',spin:'Kraften (röd) böjer hela tiden banan. Rörelsen (blå) går längs cirkelns tangent.',free:'Bollen fortsätter rakt fram längs tangenten – tröghetslagen!'}[mode];}
function loop(t){var dt=last?Math.min(.05,(t-last)/1000):0;last=t;
 if(mode=='spin'){ang+=W*dt;bx=CX+R*Math.cos(ang);by=CY+R*Math.sin(ang);vx=-R*W*Math.sin(ang);vy=R*W*Math.cos(ang);}
 else if(mode=='free'){bx+=vx*dt;by+=vy*dt;trail.push([bx,by]);if(bx<-40||bx>600||by<-40||by>440){raf=null;draw();return;}}
 draw();raf=requestAnimationFrame(loop);}
function go(){if(!raf){last=null;raf=requestAnimationFrame(loop);}}
r.querySelectorAll('button').forEach(function(b){b.onclick=function(){var m=b.dataset.m;
 if(m=='spin'){if(mode=='free'){ang=0;bx=CX+R;by=CY;trail=[];}mode='spin';go();}
 else if(m=='release'){if(mode=='spin'){mode='free';trail=[[bx,by]];go();}}
 else {mode='stop';ang=0;bx=CX+R;by=CY;vx=vy=0;trail=[];draw();}};});
draw();})();
</script>

## Varför far föremålet rakt fram när snöret släpps?

Ett föremål fortsätter alltid i samma riktning med samma fart om ingen kraft påverkar det (**tröghetslagen**, Newtons första lag). Snöret tvingar hela tiden in bollen i en kurva. När snöret släpps finns ingen kraft kvar som böjer banan, och bollen far iväg i en **rak linje** – längs **tangenten**, alltså åt det håll den rörde sig just i det ögonblicket.

## Vad är centripetalkraften i olika situationer?

| Situation | Kraften som håller föremålet i banan |
|---|---|
| Släggkastning | Dragkraften i vajern |
| Bil i en kurva | Friktionen mellan däck och väg |
| Karusell | Sätet eller kedjan som drar dig inåt |
| Månen runt jorden | Gravitationen (jordens dragningskraft) |
| Centrifugen i tvättmaskinen | Trummans vägg trycker tvätten inåt – vattnet slungas ut genom hålen |

## Centrifugalkraft – en känsla, inte en riktig kraft

I en karusell eller en snabb kurva känns det som om något trycker dig **utåt**. Det kallas **centrifugalkraft**, men den finns egentligen inte. Din kropp vill fortsätta rakt fram (tröghet), medan karusellen eller bilen tvingar den att svänga. I fysiken kallas centrifugalkraften därför en **skenkraft** – en effekt av trögheten. Den enda riktiga kraften i centralrörelsen är centripetalkraften inåt.

**Vanligt misstag:** bollen far inte rakt ut från mitten när du släpper snöret – den far rakt fram längs tangenten.
