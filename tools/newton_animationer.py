CART='''<g>
<path d="M0,-82 h110 l-13,58 h-84 z" fill="#dfe6ee" stroke="#4a5a6a" stroke-width="3"/>
<g stroke="#4a5a6a" stroke-width="1.4" opacity=".55"><line x1="18" y1="-72" x2="104" y2="-72"/><line x1="16" y1="-58" x2="101" y2="-58"/><line x1="15" y1="-44" x2="99" y2="-44"/><line x1="40" y1="-80" x2="36" y2="-26"/><line x1="70" y1="-80" x2="68" y2="-26"/></g>
<line x1="13" y1="-24" x2="10" y2="-9" stroke="#4a5a6a" stroke-width="3"/><line x1="97" y1="-24" x2="100" y2="-9" stroke="#4a5a6a" stroke-width="3"/>
<circle cx="10" cy="-8" r="8" fill="#333"/><circle cx="100" cy="-8" r="8" fill="#333"/>
LOAD</g>'''
LOAD='<g class="load"><rect x="18" y="-112" width="26" height="30" rx="3" fill="#e74c3c"/><rect x="48" y="-120" width="22" height="38" rx="5" fill="#3498db"/><circle cx="86" cy="-96" r="14" fill="#f39c12"/></g>'
MARK='<defs><marker id="ID" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="context-stroke"/></marker></defs>'
def arrow(cls,col): return f'<line class="{cls}" x1="0" y1="0" x2="0" y2="0" stroke="{col}" stroke-width="5" marker-end="url(#MK)"/>'
def lbl(cls,col): return f'<text class="{cls}" font-size="13" font-weight="700" fill="{col}"></text>'
BTN='style="font:inherit;padding:6px 12px;border-radius:8px;border:1px solid #2a8ab0;background:#fff;color:#2a8ab0;cursor:pointer"'
BOX='style="max-width:660px;margin:1rem 0;border:1px solid #d6dde6;border-radius:12px;overflow:hidden;background:#f7fbff"'
BAR='style="display:flex;gap:8px;padding:8px 10px;border-top:1px solid #d6dde6;background:#fff;align-items:center;flex-wrap:wrap"'
COMMON='''<script>
window.NLA=window.NLA||{arrow:function(el,x1,y1,x2,y2,show){el.setAttribute('x1',x1);el.setAttribute('y1',y1);el.setAttribute('x2',x2);el.setAttribute('y2',y2);el.style.display=show?'':'none';},
txt:function(el,x,y,s,anchor){el.setAttribute('x',x);el.setAttribute('y',y);el.textContent=s;el.setAttribute('text-anchor',anchor||'middle');}};
</script>'''
# ---------- Lag 1 ----------
L1=f'''<div class="nl-anim" id="nl1" {BOX}>
<svg viewBox="0 0 660 250" style="display:block;width:100%" role="img" aria-label="Animering av Newtons första lag med krafter på en kundvagn">
{MARK.replace('ID','mk1')}
<rect width="660" height="250" fill="#eef5fb"/><rect y="210" width="660" height="40" fill="#c9d3dc"/>
<g class="ticks"></g>
<g class="cart" transform="translate(80,210)">{CART.replace('LOAD','')}</g>
{arrow('aG','#8e44ad').replace('MK','mk1')}{arrow('aN','#27ae60').replace('MK','mk1')}{arrow('aD','#2a8ab0').replace('MK','mk1')}{arrow('aF','#d35400').replace('MK','mk1')}
{lbl('tG','#8e44ad')}{lbl('tN','#27ae60')}{lbl('tD','#2a8ab0')}{lbl('tF','#d35400')}
<text class="head" x="330" y="28" text-anchor="middle" font-size="16" font-weight="700" fill="#1d2a44"></text>
<text class="speed" x="330" y="50" text-anchor="middle" font-size="13" fill="#555"></text>
</svg>
<div {BAR}><button type="button" data-m="lika" {BTN}>Dragkraft = friktion</button><button type="button" data-m="mer" {BTN}>Dra hårdare</button><button type="button" data-m="slapp" {BTN}>Sluta dra</button><button type="button" data-m="reset" {BTN}>↺ Börja om</button></div>
</div>
<script>
(function(){{var r=document.getElementById('nl1');if(!r)return;var s=r.querySelector('svg'),q=function(c){{return s.querySelector('.'+c)}};
var cart=q('cart'),ticks=q('ticks'),x=80,v=0,mode='vila',F=40,raf=null,last=null,off=0,auto=false;
for(var i=0;i<14;i++){{var l=document.createElementNS('http://www.w3.org/2000/svg','line');l.setAttribute('y1',214);l.setAttribute('y2',246);l.setAttribute('stroke','#aab6c2');l.setAttribute('stroke-width',3);ticks.appendChild(l);}}
function draw(){{cart.setAttribute('transform','translate('+x+',210)');var cx=x+55,D=mode=='lika'?F:mode=='mer'?F*2:0,Fr=(mode=='lika'||v>0.5||mode=='mer')?F:0;
NLA.arrow(q('aG'),cx+18,140,cx+18,196,1);NLA.txt(q('tG'),x+116,124,'tyngdkraft ↓','start');
NLA.arrow(q('aN'),cx-18,180,cx-18,82,1);NLA.txt(q('tN'),cx-18,74,'normalkraft ↑','middle');
NLA.arrow(q('aD'),x+112,165,x+112+D*1.6,165,D>0);NLA.txt(q('tD'),x+116+D*0.8,155,D?'dragkraft':'',null);
NLA.arrow(q('aF'),x-2,195,x-2-Fr*1.6,195,Fr>0);NLA.txt(q('tF'),x-4-Fr*0.8,186,Fr?'friktion':'',null);
var k=ticks.children;for(var i=0;i<k.length;i++){{var tx=((i*50-off)%700+700)%700-20;k[i].setAttribute('x1',tx);k[i].setAttribute('x2',tx-12);}}
var h={{vila:'Vagnen står still – alla krafter tar ut varandra',lika:(v>0.5?(auto?'Toppfart nådd: nu drar du lika hårt som friktionen → konstant fart':'Dragkraft = friktion → resultanten är noll → konstant fart'):'Dragkraft = friktion → resultanten är noll → vagnen står kvar'),mer:'Dragkraften är större än friktionen → farten ökar',slapp:'Ingen dragkraft – friktionen bromsar vagnen'}}[mode];
q('head').textContent=h;q('speed').textContent='Fart: '+(v/40).toFixed(1)+' m/s';}}
function loop(t){{var dt=last?Math.min(.05,(t-last)/1000):0;last=t;var a=0;
 if(mode=='lika'){{a=0;}}else if(mode=='mer'){{a=70;}}else if(mode=='slapp'){{a=v>0?-60:0;}}
 v=Math.max(0,v+a*dt);if(mode=='mer'&&v>=260){{v=260;mode='lika';auto=true;}}var scr=v*dt;if(x<300&&v>0){{x=Math.min(300,x+scr);}}else off+=scr;draw();raf=requestAnimationFrame(loop);}}
r.querySelectorAll('button').forEach(function(b){{b.onclick=function(){{var m=b.dataset.m;auto=false;if(m=='reset'){{x=80;v=0;off=0;mode='vila';}}else mode=m;if(!raf){{last=null;raf=requestAnimationFrame(loop);}}}};}});
draw();}})();
</script>'''
# ---------- Lag 2 ----------
L2=f'''<div class="nl-anim" id="nl2" {BOX}>
<svg viewBox="0 0 660 330" style="display:block;width:100%" role="img" aria-label="Animering av Newtons andra lag: större kraft ger större acceleration">
{MARK.replace('ID','mk2')}
<rect width="660" height="330" fill="#eef5fb"/><rect y="140" width="660" height="14" fill="#c9d3dc"/><rect y="300" width="660" height="30" fill="#c9d3dc"/>
<line x1="610" y1="36" x2="610" y2="330" stroke="#1d2a44" stroke-width="3" stroke-dasharray="8 6"/><text x="606" y="34" text-anchor="end" font-size="12" fill="#1d2a44">mål</text>
<g class="c1" transform="translate(20,140)">{CART.replace('LOAD',LOAD.replace('class="load"','class="load l1"'))}</g>
<g class="c2" transform="translate(20,300)">{CART.replace('LOAD',LOAD.replace('class="load"','class="load l2"'))}</g>
{arrow('a1','#2a8ab0').replace('MK','mk2')}{arrow('a2','#2a8ab0').replace('MK','mk2')}
{lbl('t1','#1d2a44')}{lbl('t2','#1d2a44')}
<text class="head" x="330" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="#1d2a44"></text>
</svg>
<div {BAR}><button type="button" data-m="go" style="font:inherit;padding:6px 14px;border-radius:8px;border:0;background:#2a8ab0;color:#fff;cursor:pointer">▶ Starta</button>
<label style="display:flex;gap:6px;align-items:center;font-size:.92rem">Kraft på nedre vagnen <select class="fsel" style="font:inherit"><option value="2">2 × kraften</option><option value="1">samma kraft</option><option value="3">3 × kraften</option></select></label>
<label style="display:flex;gap:6px;align-items:center;font-size:.92rem"><input type="checkbox" class="full"> Lasta nedre vagnen (dubbel massa)</label></div>
</div>
<script>
(function(){{var r=document.getElementById('nl2');if(!r)return;var s=r.querySelector('svg'),q=function(c){{return s.querySelector('.'+c)}};
var raf=null,t0=null,F=1,mult=2,full=false;
function setup(){{mult=+r.querySelector('.fsel').value;full=r.querySelector('.full').checked;s.querySelector('.l1').style.display='none';s.querySelector('.l2').style.display=full?'':'none';}}
function draw(t){{var a1=F/1, a2=F*mult/(full?2:1), x1=20+30*a1*t*t, x2=20+30*a2*t*t; x1=Math.min(x1,500);x2=Math.min(x2,500);
q('c1').setAttribute('transform','translate('+x1+',140)');q('c2').setAttribute('transform','translate('+x2+',300)');
NLA.arrow(q('a1'),x1+112,102,x1+112+40,102,1);NLA.arrow(q('a2'),x2+112,262,x2+112+40*mult,262,1);
NLA.txt(q('t1'),x1+55,46,'Kraft F, massa m → a = F/m');NLA.txt(q('t2'),x2+55,172,'Kraft '+(mult==1?'F':mult+'F')+', massa '+(full?'2m':'m')+' → a = '+(mult/(full?2:1)==1?'':mult/(full?2:1)+' · ')+'F/m');
var h='';if(t>0){{h=a2>a1?'Nedre vagnen accelererar snabbare':a2<a1?'Övre vagnen accelererar snabbare':'Lika stor acceleration – lika fort';}}q('head').textContent=h;}}
function loop(ts){{if(!t0)t0=ts;var t=(ts-t0)/1000;draw(t);if(t<3.5)raf=requestAnimationFrame(loop);else raf=null;}}
r.querySelector('[data-m=go]').onclick=function(){{setup();if(raf)cancelAnimationFrame(raf);t0=null;raf=requestAnimationFrame(loop);}};
r.querySelector('.fsel').onchange=r.querySelector('.full').onchange=function(){{setup();draw(0);}};
setup();draw(0);}})();
</script>'''
# ---------- Lag 3 ----------
PERSON='''<g class="pers"><circle cx="0" cy="-118" r="13" fill="#f1c7a3" stroke="#a0715a" stroke-width="2"/>
<line x1="0" y1="-105" x2="-6" y2="-55" stroke="#2c3e50" stroke-width="9" stroke-linecap="round"/>
<line x1="-6" y1="-55" x2="-22" y2="-2" stroke="#34495e" stroke-width="8" stroke-linecap="round"/><line x1="-6" y1="-55" x2="8" y2="-2" stroke="#34495e" stroke-width="8" stroke-linecap="round"/>
<line x1="-2" y1="-95" x2="38" y2="-82" stroke="#2c3e50" stroke-width="7" stroke-linecap="round"/>
<g class="skates" style="display:none"><line x1="-34" y1="3" x2="-8" y2="3" stroke="#555" stroke-width="3"/><line x1="-4" y1="3" x2="22" y2="3" stroke="#555" stroke-width="3"/></g></g>'''
L3=f'''<div class="nl-anim" id="nl3" {BOX}>
<svg viewBox="0 0 660 250" style="display:block;width:100%" role="img" aria-label="Animering av Newtons tredje lag: du puttar på vagnen och vagnen puttar på dig">
{MARK.replace('ID','mk3')}
<rect width="660" height="250" fill="#eef5fb"/><rect class="ground" y="210" width="660" height="40" fill="#c9d3dc"/>
<g class="person" transform="translate(250,210)">{PERSON}</g>
<g class="cart" transform="translate(290,210)">{CART.replace('LOAD','')}</g>
{arrow('aP','#2a8ab0').replace('MK','mk3')}{arrow('aM','#d35400').replace('MK','mk3')}
{lbl('tP','#2a8ab0')}{lbl('tM','#d35400')}
<text class="head" x="330" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="#1d2a44"></text>
<text class="sub" x="330" y="48" text-anchor="middle" font-size="12.5" fill="#555"></text>
</svg>
<div {BAR}><button type="button" data-m="push" style="font:inherit;padding:6px 14px;border-radius:8px;border:0;background:#2a8ab0;color:#fff;cursor:pointer">▶ Putta</button>
<label style="display:flex;gap:6px;align-items:center;font-size:.92rem"><input type="checkbox" class="ice"> Ingen friktion under fötterna (skridskor på is)</label></div>
</div>
<script>
(function(){{var r=document.getElementById('nl3');if(!r)return;var s=r.querySelector('svg'),q=function(c){{return s.querySelector('.'+c)}};
var raf=null,t0=null,ice=false;
function draw(t){{var push=t<0.6, tp=Math.min(t,0.6), xc=290+(t<0.6?120*tp*tp:43+86*(t-0.6)), xp=250-(ice?(t<0.6?80*tp*tp:29+58*(t-0.6)):0);
xc=Math.min(xc,520);xp=Math.max(xp,40);
q('cart').setAttribute('transform','translate('+xc+',210)');q('person').setAttribute('transform','translate('+xp+',210)');
var hand=xp+38, show=t>0&&push;
NLA.arrow(q('aP'),xc+2,112,xc+66,112,show);NLA.txt(q('tP'),xc+34,100,show?'du puttar på vagnen':'');
NLA.arrow(q('aM'),hand-2,150,hand-66,150,show);NLA.txt(q('tM'),hand-72,155,show?'vagnen puttar på dig':'','end');
q('ground').setAttribute('fill',ice?'#cfeaf7':'#c9d3dc');s.querySelector('.skates').style.display=ice?'':'none';
q('head').textContent=t>0?'Lika stora krafter – åt motsatta håll':'Tryck på ▶ Putta';
q('sub').textContent=t>0?(ice?'Utan friktion under fötterna åker du bakåt!':'Friktionen under fötterna håller dig kvar – bara vagnen rullar iväg.'):(ice?'Du står på is med skridskor':'Du står på vanligt golv');}}
function loop(ts){{if(!t0)t0=ts;var t=(ts-t0)/1000;draw(t);if(t<3)raf=requestAnimationFrame(loop);else raf=null;}}
r.querySelector('[data-m=push]').onclick=function(){{ice=r.querySelector('.ice').checked;if(raf)cancelAnimationFrame(raf);t0=null;raf=requestAnimationFrame(loop);}};
r.querySelector('.ice').onchange=function(){{ice=this.checked;draw(0);}};
draw(0);}})();
</script>'''
import json
json.dump({'common':COMMON,'l1':L1,'l2':L2,'l3':L3},open('/home/claude/gen/nl/anims.json','w'))
