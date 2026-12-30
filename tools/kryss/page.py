import json,html
import sys
ns={}; src=open(sys.argv[1]).read(); exec(src,ns); Q=ns['Q']; TITLE=ns['TITLE']; INTRO=ns['INTRO']; OUT=ns['OUT']
data=[{"q":(q if q.endswith('?') else q+'. Vilka påståenden stämmer?'),"o":o,"a":[ 'ABCDE'.index(c) for c in a],"e":e} for q,o,a,e in Q]
md='''---
title: '''+TITLE+'''
---
'''+INTRO+'''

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
var Q=__DATA__;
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
'''.replace('__DATA__',json.dumps(data,ensure_ascii=False))
if ns.get('APPEND'):
    body=md.split('<div id="kq">',1)[1]
    block='<!--KRYSS-->\n## Kryssfrågor\n\n'+INTRO+'\n\n<div id="kq">'+body.rstrip()+'\n<!--/KRYSS-->\n'
    t=open(OUT).read()
    if '<!--KRYSS-->' in t: t=t[:t.index('<!--KRYSS-->')]+block+t[t.index('<!--/KRYSS-->')+len('<!--/KRYSS-->\n'):]
    else: t=t.rstrip()+'\n\n'+block
    open(OUT,'w').write(t)
else:
    open(OUT,'w').write(md)
