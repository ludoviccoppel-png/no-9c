/* Uppläsning: läser upp sidan, ett avsnitt eller markerad text med webbläsarens svenska röst. */
(function () {
  if (!('speechSynthesis' in window)) return;
  var synth = window.speechSynthesis, voice = null, queue = [], idx = 0, playing = false, paused = false, rate = 1;
  try { rate = parseFloat(localStorage.getItem('lu-rate')) || 1; } catch (e) {}

  var voices = [], chosen = null;
  try { chosen = localStorage.getItem('lu-voice'); } catch (e) {}
  function isSv(x) { return /^sv/i.test(x.lang) || /svensk|swedish|sverige/i.test(x.name); }
  function pickVoice() {
    voices = synth.getVoices().filter(isSv);
    voice = voices.find(function (x) { return x.name === chosen; })
      || voices.find(function (x) { return /natural|neural|online|premium|enhanced/i.test(x.name); })
      || voices[0] || null;
    fillVoices();
  }
  function fillVoices() {
    var vs = document.querySelector('.lu-voice');
    if (!vs) return;
    vs.innerHTML = voices.map(function (x, i) { return '<option value="' + i + '"' + (x === voice ? ' selected' : '') + '>' + x.name.replace(/^(Microsoft|Google)\s+/, '').replace(/\s*[-–(].*$/, '') + '</option>'; }).join('');
    vs.hidden = voices.length < 2;
  }
  if (synth.onvoiceschanged !== undefined) synth.onvoiceschanged = pickVoice;

  function noVoiceHelp() {
    if (voice || document.querySelector('.lu-help')) return;
    var d = document.createElement('div');
    d.className = 'lu-help';
    d.innerHTML = '<b>Ingen svensk röst på den här datorn</b> – därför kan uppläsningen låta som en annan språkröst med brytning.<br>' +
      'Lösning: öppna sidan i <b>Microsoft Edge</b> (har svenska röster), eller lägg till svenska i Windows: ' +
      '<i>Inställningar → Tid och språk → Tal → Lägg till röster → Svenska</i>, och starta om webbläsaren.' +
      '<button type="button" aria-label="Stäng">✕</button>';
    d.querySelector('button').onclick = function () { d.remove(); };
    document.body.appendChild(d);
  }

  var BLOCK = 'h1,h2,h3,h4,p,li,blockquote,summary,figcaption,tr,dt,dd';
  var SKIP = 'nav,header,footer,script,style,.lu-bar,.lu-btn,.lu-sel,.bio-lax,.lax-grid,#lax-panel,.bok-rad,svg,button,textarea';

  function clean(t) {
    return t.replace(/\t+/g, ', ').replace(/\s+/g, ' ')
      .replace(/→/g, ' ger ').replace(/←/g, ' ').replace(/✅|✔|☒/g, 'rätt: ').replace(/❌|✗|☐/g, ' ')
      .replace(/[\p{Extended_Pictographic}\uFE0F⌂▶▼►•·]/gu, ' ')
      .replace(/\bt\.ex\./gi, 'till exempel').replace(/\bbl\.a\./gi, 'bland annat').replace(/\bca\b\.?/gi, 'cirka')
      .replace(/\bsid\.\s*/gi, 'sidan ').replace(/\båk\s*(\d)/gi, 'årskurs $1').replace(/\bosv\.?/gi, 'och så vidare')
      .replace(/(\d)\s*–\s*(\d)/g, '$1 till $2').replace(/\s\+\s/g, ' plus ').replace(/\bp\b(?=[:.)\s])/g, 'poäng')
      .replace(/\s+/g, ' ').trim();
  }

  function blocks(root, stopAt) {
    var out = [], all = root.querySelectorAll(BLOCK);
    for (var i = 0; i < all.length; i++) {
      var el = all[i];
      if (stopAt && el === stopAt) break;
      if (el.closest(SKIP)) continue;
      var d = el.closest('details');
      if (d && !d.open && el.tagName !== 'SUMMARY') continue;
      if (el.parentElement && el.parentElement.closest(BLOCK) && el.tagName !== 'LI') continue; // undvik dubbletter
      if (el.tagName === 'LI' && el.querySelector('li')) {
        // läs bara listpunktens egen text, underpunkterna läses separat
        var c = el.cloneNode(true); c.querySelectorAll('ul,ol').forEach(function (x) { x.remove(); });
        var tt = clean(c.textContent); if (tt) out.push({ el: el, text: tt }); continue;
      }
      var t = clean(el.innerText || el.textContent);
      if (t && /[a-zåäö0-9]/i.test(t)) out.push({ el: el, text: t });
    }
    return out;
  }

  function sectionBlocks(h) {
    var level = +h.tagName[1], list = [{ el: h, text: clean(h.textContent) }], n = h.nextElementSibling;
    while (n && !(/^H[1-6]$/.test(n.tagName) && +n.tagName[1] <= level)) {
      if (n.matches(BLOCK) && !n.closest(SKIP)) { var t = clean(n.innerText); if (t) list.push({ el: n, text: t }); }
      else if (!n.matches(SKIP)) list = list.concat(blocks(n));
      n = n.nextElementSibling;
    }
    return list;
  }

  function mark(el) {
    document.querySelectorAll('.lu-current').forEach(function (x) { x.classList.remove('lu-current'); });
    if (el) {
      el.classList.add('lu-current');
      var r = el.getBoundingClientRect();
      if (r.top < 60 || r.bottom > innerHeight - 80) el.scrollIntoView({ behavior: 'smooth', block: 'center' });
    }
  }

  function speakNext() {
    if (!playing) return;
    if (idx >= queue.length) return stop();
    var item = queue[idx];
    mark(item.el);
    var u = new SpeechSynthesisUtterance(item.text);
    u.lang = 'sv-SE'; if (voice) u.voice = voice; u.rate = rate;
    u.onend = function () { if (playing && !paused) { idx++; speakNext(); } };
    u.onerror = function (e) { if (e.error !== 'interrupted' && e.error !== 'canceled') { idx++; speakNext(); } };
    synth.speak(u);
  }

  function start(list) {
    synth.cancel();
    if (!voice) pickVoice();
    noVoiceHelp();
    queue = list; idx = 0; playing = true; paused = false;
    ui();
    setTimeout(speakNext, 60);
  }
  function stop() { playing = false; paused = false; synth.cancel(); mark(null); ui(); }
  function togglePause() {
    if (!playing) return;
    if (paused) { paused = false; synth.cancel(); speakNext(); }   // börja om stycket – pålitligare än resume()
    else { paused = true; synth.cancel(); }
    ui();
  }
  function step(d) { if (!playing) return; idx = Math.max(0, Math.min(queue.length - 1, idx + d)); paused = false; synth.cancel(); setTimeout(speakNext, 30); ui(); }

  // ── Verktygsrad ──
  var bar = document.createElement('div');
  bar.className = 'lu-bar';
  bar.setAttribute('role', 'region'); bar.setAttribute('aria-label', 'Uppläsning');
  bar.innerHTML =
    '<button class="lu-main" type="button" title="Läs upp hela sidan">🔊 <span>Lyssna</span></button>' +
    '<button class="lu-ctl" data-a="prev" type="button" title="Föregående stycke" aria-label="Föregående stycke">⏮</button>' +
    '<button class="lu-ctl" data-a="pause" type="button" title="Pausa" aria-label="Pausa">⏸</button>' +
    '<button class="lu-ctl" data-a="next" type="button" title="Nästa stycke" aria-label="Nästa stycke">⏭</button>' +
    '<button class="lu-ctl" data-a="stop" type="button" title="Stoppa" aria-label="Stoppa">⏹</button>' +
    '<select class="lu-voice" title="Röst" aria-label="Röst" hidden></select><select class="lu-rate" title="Hastighet" aria-label="Hastighet"><option value="0.75">0,75×</option><option value="0.9">0,9×</option><option value="1">1×</option><option value="1.15">1,15×</option><option value="1.3">1,3×</option></select>';
  function ui() {
    bar.classList.toggle('on', playing);
    bar.querySelector('[data-a=pause]').textContent = paused ? '▶' : '⏸';
    bar.querySelector('[data-a=pause]').title = paused ? 'Fortsätt' : 'Pausa';
  }

  function init() {
    var main = document.querySelector('main');
    if (!main) return;
    document.body.appendChild(bar);
    var sel = bar.querySelector('.lu-rate'); sel.value = String(rate);
    if (!sel.value) sel.value = '1';
    sel.onchange = function () { rate = parseFloat(sel.value); try { localStorage.setItem('lu-rate', rate); } catch (e) {} if (playing && !paused) { synth.cancel(); speakNext(); } };
    var vsel = bar.querySelector('.lu-voice');
    vsel.onchange = function () { voice = voices[+vsel.value] || voice; try { localStorage.setItem('lu-voice', voice.name); } catch (e) {} if (playing && !paused) { synth.cancel(); speakNext(); } };
    pickVoice();
    bar.querySelector('.lu-main').onclick = function () { playing ? stop() : start(blocks(main)); };
    bar.querySelectorAll('.lu-ctl').forEach(function (b) {
      b.onclick = function () { var a = b.dataset.a; if (a === 'stop') stop(); else if (a === 'pause') togglePause(); else step(a === 'next' ? 1 : -1); };
    });

    // 🔊 vid varje rubrik: läs avsnittet
    main.querySelectorAll('h2,h3').forEach(function (h) {
      if (h.closest(SKIP) || h.closest('.card')) return;
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'lu-btn'; b.textContent = '🔊';
      b.title = 'Läs upp avsnittet'; b.setAttribute('aria-label', 'Läs upp avsnittet ' + h.textContent);
      b.onclick = function (e) { e.preventDefault(); start(sectionBlocks(h)); };
      h.appendChild(b);
    });

    // Läs markerad text
    var pop = document.createElement('button');
    pop.type = 'button'; pop.className = 'lu-sel'; pop.textContent = '🔊 Läs markerat'; pop.hidden = true;
    document.body.appendChild(pop);
    pop.onmousedown = function (e) { e.preventDefault(); };
    pop.onclick = function () {
      var t = clean(String(getSelection())); pop.hidden = true;
      if (t) start(t.split(/(?<=[.!?])\s+/).map(function (s) { return { el: null, text: s }; }));
    };
    document.addEventListener('selectionchange', function () {
      var s = getSelection();
      if (!s || s.isCollapsed || !String(s).trim() || !main.contains(s.anchorNode)) { pop.hidden = true; return; }
      var r = s.getRangeAt(0).getBoundingClientRect();
      pop.style.top = (scrollY + r.bottom + 8) + 'px';
      pop.style.left = Math.max(8, Math.min(scrollX + r.left, scrollX + innerWidth - 150)) + 'px';
      pop.hidden = false;
    });
    addEventListener('beforeunload', function () { synth.cancel(); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
