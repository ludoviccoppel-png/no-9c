/* Gör punktlistor till kryssrutor. Kryssen sparas bara i elevens egen webbläsare (localStorage). */
(function () {
  var main = document.querySelector('main');
  if (!main) return;
  var KEY = 'chk:' + location.pathname.replace(/\/index\.html$/, '/');
  var saved = {};
  try { saved = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) {}
  function store() { try { localStorage.setItem(KEY, JSON.stringify(saved)); } catch (e) {} }
  function hash(s) { var h = 0; for (var i = 0; i < s.length; i++) { h = (h * 31 + s.charCodeAt(i)) | 0; } return 'h' + (h >>> 0).toString(36); }
  var lists = Array.prototype.filter.call(main.querySelectorAll('ul'), function (ul) {
    return !ul.closest('details, nav, .bok-rad, .week-box, .bio-lax, .app-grid') && ul.parentElement.closest('ul') === null;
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
    '<button type="button" class="chk-reset">Rensa mina kryss</button>' +
    '<span class="chk-note">Kryssen sparas bara på den här datorn.</span>';
  var h1 = main.querySelector('h1'); (h1 ? h1.nextSibling : main.firstChild) && main.insertBefore(bar, h1 ? h1.nextSibling : main.firstChild);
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
