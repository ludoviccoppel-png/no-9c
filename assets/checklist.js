/* Gör punktlistor till kryssrutor. Som standard finns kryssen bara kvar under besöket (sessionStorage).
   Bara om eleven själv bockar i "Spara mina kryss" sparas de i webbläsaren (localStorage). */
(function () {
  var main = document.querySelector('main');
  if (!main) return;
  var KEY = 'chk:' + location.pathname.replace(/\/index\.html$/, '/');
  var OPT = 'no9c-chk-spara';
  function persist() { try { return localStorage.getItem(OPT) === '1'; } catch (e) { return false; } }
  function box() { return persist() ? localStorage : sessionStorage; }
  // städa bort kryss som en äldre version av provsidan i fysik sparade utan att fråga
  try { Object.keys(localStorage).forEach(function (k) { if (k.indexOf('prov-fysik7-') === 0) localStorage.removeItem(k); }); } catch (e) {}
  var saved = {};
  try { saved = JSON.parse(box().getItem(KEY) || '{}'); } catch (e) {}
  function store() { try { box().setItem(KEY, JSON.stringify(saved)); } catch (e) {} }
  function hash(s) { var h = 0; for (var i = 0; i < s.length; i++) { h = (h * 31 + s.charCodeAt(i)) | 0; } return 'h' + (h >>> 0).toString(36); }
  var lists = Array.prototype.filter.call(main.querySelectorAll('ul'), function (ul) {
    if (ul.closest('details, nav, .bok-rad, .week-box, .bio-lax, .app-grid') || ul.parentElement.closest('ul') !== null) return false;
    var h = ul.previousElementSibling; while (h && !/^H[23]$/.test(h.tagName)) h = h.previousElementSibling;
    if (h && /träna|repetera|material|lektion|centralt innehåll|bedöm|läs mer|länkar/i.test(h.textContent)) return false;
    // listor som bara består av länkar är inte checklistor
    var lis = Array.prototype.filter.call(ul.children, function (li) { return li.tagName === 'LI'; });
    var linkOnly = lis.every(function (li) {
      var t = li.textContent.replace(/\s+/g, ''), a = Array.prototype.reduce.call(li.querySelectorAll('a'), function (n, x) { return n + x.textContent.replace(/\s+/g, '').length; }, 0);
      return t.length && a / t.length > 0.6;
    });
    return !linkOnly;
  });
  var all = [];
  lists.forEach(function (ul) {
    ul.classList.add('chk-list');
    var items = Array.prototype.slice.call(ul.children).filter(function (li) { return li.tagName === 'LI'; });
    var head = ul.previousElementSibling; while (head && !/^H[23]$/.test(head.tagName)) head = head.previousElementSibling;
    var prog = null;
    if (head && !head.querySelector('.chk-prog')) { prog = document.createElement('span'); prog.className = 'chk-prog'; head.appendChild(prog); }
    items.forEach(function (li) {
      var id = hash(li.textContent.trim());
      var lab = document.createElement('label'); lab.className = 'chk-item';
      var cb = document.createElement('input'); cb.type = 'checkbox'; cb.checked = !!saved[id];
      while (li.firstChild) lab.appendChild(li.firstChild);
      lab.insertBefore(cb, lab.firstChild);
      li.appendChild(lab); li.classList.toggle('chk-done', cb.checked);
      cb.addEventListener('change', function () {
        if (cb.checked) saved[id] = 1; else delete saved[id];
        li.classList.toggle('chk-done', cb.checked); store(); update();
      });
      all.push({ cb: cb, prog: prog, ul: ul });
    });
  });
  if (!all.length) return;
  var bar = document.createElement('div'); bar.className = 'chk-bar';
  bar.innerHTML = '<span class="chk-total"></span><span class="chk-meter"><span></span></span>' +
    '<label class="chk-save"><input type="checkbox"> Spara mina kryss på den här datorn</label>' +
    '<button type="button" class="chk-reset">Rensa mina kryss</button>' +
    '<span class="chk-note"></span>';
  var h1 = main.querySelector('h1'); (h1 ? h1.nextSibling : main.firstChild) && main.insertBefore(bar, h1 ? h1.nextSibling : main.firstChild);
  var sv = bar.querySelector('.chk-save input'), note = bar.querySelector('.chk-note');
  function noteText() {
    note.innerHTML = sv.checked
      ? 'Dina kryss – alltså vad du säger att du kan – sparas i den här webbläsaren tills du tar bort dem. Ingen annan kan se dem. <a href="' + (document.querySelector('footer a') || {}).getAttribute('href') + '">Läs mer</a>'
      : 'Kryssen finns bara kvar tills du stänger fliken. Bocka i rutan om du vill att datorn ska komma ihåg dem.';
  }
  sv.checked = persist();
  sv.addEventListener('change', function () {
    try {
      if (sv.checked) { localStorage.setItem(OPT, '1'); localStorage.setItem(KEY, JSON.stringify(saved)); sessionStorage.removeItem(KEY); }
      else {
        localStorage.removeItem(OPT);
        Object.keys(localStorage).forEach(function (k) { if (k.indexOf('chk:') === 0) localStorage.removeItem(k); });
        sessionStorage.setItem(KEY, JSON.stringify(saved));
      }
    } catch (e) {}
    noteText();
  });
  noteText();
  bar.querySelector('.chk-reset').addEventListener('click', function () {
    if (!confirm('Ta bort alla dina kryss på den här sidan?')) return;
    saved = {}; store(); all.forEach(function (o) { o.cb.checked = false; o.cb.closest('li').classList.remove('chk-done'); }); update();
  });
  function update() {
    var done = all.filter(function (o) { return o.cb.checked; }).length;
    bar.querySelector('.chk-total').textContent = done + ' av ' + all.length + ' klara';
    bar.querySelector('.chk-meter span').style.width = (100 * done / all.length) + '%';
    lists.forEach(function (ul) {
      var mine = all.filter(function (o) { return o.ul === ul; }); if (!mine.length || !mine[0].prog) return;
      var d = mine.filter(function (o) { return o.cb.checked; }).length;
      mine[0].prog.textContent = d + '/' + mine.length; mine[0].prog.classList.toggle('chk-all', d === mine.length);
    });
  }
  update();
})();
