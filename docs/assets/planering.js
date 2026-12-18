/* Veckoplanering: läser docs/data/veckoplanering.html (uppdateras dagligen från OneNote)
   och visar tabellen med länkar till sidorna på webbplatsen. */
(function () {
  const SECTIONS = {
    "1) Periodiska systemet - Kemisk bindning": "01-periodiska",
    "2) Kemiska reaktioner": "02-reaktioner",
    "3) Syror och baser": "03-syror",
    "4) Miljokemi": "04-miljo",
    "5) Rep. Vatten och organisk kemi": "05-vatten",
    "6) Salter": "06-salter",
    "Grundkemi (ak7)": "07-grundkemi",
    "OVERSIKT": "00-oversikt"
  };
  const BIO = {
    "OVERSIKT": "b0-oversikt",
    "Genetik": "b1-genetik",
    "Evolution": "b2-evolution",
    "Ekologi": "b3-ekologi",
    "Manniskokroppen": "b4-manniskokroppen"
  };
  const norm = s => s.toLowerCase().normalize("NFC").replace(/[–—\-,.()]/g, " ").replace(/\b(och|mm)\b/g, " ").replace(/\s+/g, " ").trim();
  const words = s => new Set(norm(s).split(" ").filter(w => w.length > 1));
  function findPage(pages, dir, title) {
    const cands = dir ? pages.filter(p => p.dir === dir) : pages;
    const n = norm(title);
    let hit = cands.find(p => norm(p.title) === n) || cands.find(p => norm(p.title).startsWith(n) || n.startsWith(norm(p.title)));
    if (hit) return hit;
    const w = words(title); let best = null, bs = 0;
    cands.forEach(p => { const pw = words(p.title); let c = 0; w.forEach(x => pw.has(x) && c++); const s = c / Math.max(w.size, pw.size); if (s > bs) { bs = s; best = p; } });
    return bs >= 0.5 ? best : null;
  }
  const BOOK7B = { "Mekanik": "f1-mekanik", "ÖVERSIKT": "f0-oversikt", "OVERSIKT": "f0-oversikt" };
  function resolve8d(href, pages, prefix) {
    if (!href.startsWith("onenote:")) return null;
    const m = href.match(/^onenote:[^#]*?([^\\/#]+)\.one#([^&]+)/);
    if (!m) return { none: true };
    const ALIAS = { "Lab 1 alkalimetaller": "U3 – Alkalimetaller" };
    let page = decodeURIComponent(m[2]); page = ALIAS[page] || page;
    let dir = null;
    if (/\\KEMI\\1\)/.test(href) || /\\KEMI\\1%29/.test(href)) dir = "01-periodiska";
    else if (/\\KEMI\\2/.test(href)) dir = "k8-reaktioner";
    else if (/\\KEMI\\3|Organisk/.test(href)) dir = "k8-organisk";
    else if (/\\_RESONERA\\/.test(href)) dir = "00a-resonera";
    else if (/\\_UNDERSOKA\\/.test(href)) dir = "00b-undersoka";
    if (!dir) return { none: true, page };
    const p = findPage(pages, dir, page);
    if (!p && (dir === "00a-resonera" || dir === "00b-undersoka")) return { none: true, page };
    return { url: prefix + dir + "/" + (p ? p.file : "index.html") };
  }
  function resolve7b(href, pages, prefix) {
    if (!href.startsWith("onenote:")) return null;
    const m = href.match(/^onenote:[^#]*?([^\\/#]+)\.one#([^&]+)/);
    if (!m) return { none: true };
    const section = decodeURIComponent(m[1].replace(/%(?![0-9A-F]{2})/gi, "%25"));
    const ALIAS = { "En första uppgift (svår)": "Hotet mot pollinerarna", "Planering av systematiska undersökningar": "Planera en systematisk undersökning", "Uppgifter HT26": "Uppgifter – planera", "4) Tryck": "Vad är tryck?", "Tryck": "Vad är tryck?" };
    let page = decodeURIComponent(m[2]); page = ALIAS[page] || page;
    let dir = null;
    if (/\\_RESONERA\\/.test(href)) dir = "f0a-resonera";
    else if (/\\_UNDERSOKA\\(Planera|Systematisk)/.test(href)) dir = "f0b-planera";
    else if (/\\FYSIK\\/.test(href)) dir = /tryck/i.test(page) ? "f2-tryck" : BOOK7B[section];
    if (!dir) return { none: true, page };
    const p = findPage(pages, dir, page);
    return { url: prefix + dir + "/" + (p ? p.file : "index.html") };
  }
  function resolve(href, pages, prefix) {
    if (!href.startsWith("onenote:")) return null;
    const m = href.match(/^onenote:[^#]*?([^\\/#]+)\.one#([^&]+)/);
    if (!m) return { none: true };
    const section = decodeURIComponent(m[1].replace(/%(?![0-9A-F]{2})/gi, "%25"));
    const page = decodeURIComponent(m[2]);
        let dir;
    if (/\\_RESONERA\\/.test(href)) dir = "00a-resonera";
    else if (/\\_UNDERSOKA\\/.test(href)) dir = "00b-undersoka";
    else if (/\\KEMI\\/.test(href)) dir = SECTIONS[section];
    else if (/\\BIOLOGI\\|\/BIOLOGI($|[&#])/.test(href)) dir = BIO[section];
    else return { none: true, page };
    const p = findPage(pages, dir, page) || (dir && dir.startsWith("b") ? null : findPage(pages, null, page));
    return p ? { url: prefix + p.dir + "/" + p.file } : { none: true, page };
  }
  function isoWeek(d) {
    const t = new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()));
    const day = t.getUTCDay() || 7; t.setUTCDate(t.getUTCDate() + 4 - day);
    const y = new Date(Date.UTC(t.getUTCFullYear(), 0, 1));
    return Math.ceil(((t - y) / 864e5 + 1) / 7);
  }
  async function render(el) {
    const prefix = el.dataset.prefix ?? "../";
    const onlyWeek = el.dataset.mode === "week";
    try {
      const [tblHtml, pages] = await Promise.all([
        fetch(prefix + (el.dataset.src || "data/veckoplanering.html") + "?t=" + Date.now()).then(r => r.text()),
        fetch(prefix + "data/pages.json?t=" + Date.now()).then(r => r.json())
      ]);
      const doc = new DOMParser().parseFromString(tblHtml, "text/html");
      const tbl = doc.querySelector("table");
      const upd = (tblHtml.match(/<!--\s*uppdaterad:\s*([^>]*?)\s*-->/) || [])[1];
      tbl.className = "vp";
      const SITE = "https://ludoviccoppel-png.github.io/no-9c/";
      tbl.querySelectorAll("a").forEach(a => {
        const h0 = a.getAttribute("href") || "";
        if (h0.startsWith(SITE)) { a.href = prefix + h0.slice(SITE.length); a.classList.add("site"); return; }
        const r = (el.dataset.book === "7b" ? resolve7b : el.dataset.book === "8d" ? resolve8d : resolve)(a.getAttribute("href") || "", pages, prefix);
        if (!r) { a.target = "_blank"; a.rel = "noopener"; return; }
        if (r.url) { a.href = r.url; a.classList.add("site"); return; }
        const s = document.createElement("span"); s.className = "onenote-only"; s.title = "Finns i OneNote-anteckningsboken"; s.innerHTML = a.innerHTML; a.replaceWith(s);
      });
      // Rader utan länk i OneNote: länka om texten motsvarar en sidtitel eller rubrik på webbplatsen
      const BOOKSUBJ = { "7b": ["fys"], "8d": ["kemi8"], "9c": ["kemi", "bio"] };
      const want = BOOKSUBJ[el.dataset.book] || BOOKSUBJ["9c"];
      const subjOf = {}; pages.forEach(p => { subjOf[p.dir] = [].concat(p.subj || []); });
      const okDir = d => (subjOf[d] || []).some(x => want.includes(x));
      const targets = [];
      pages.filter(p => okDir(p.dir)).forEach(p => {
        targets.push([norm(p.title), prefix + p.dir + "/" + p.file]);
        (p.h || []).forEach(([id, t]) => targets.push([norm(t), prefix + p.dir + "/" + p.file + "#" + encodeURIComponent(id)]));
      });
      const lookup = txt => {
        const n = norm(txt); if (n.length < 4 || /^(uppgift(er)?|exempel|svar|rep|repetition|labb|film)$/.test(n)) return null;
        const hit = targets.find(([t]) => t === n) || targets.find(([t]) => t.startsWith(n + " ") && n.split(" ").length >= 2);
        return hit ? hit[1] : null;
      };
      tbl.querySelectorAll("td").forEach(td => {
        [...td.childNodes].forEach(nd => {
          if (nd.nodeType !== 3 || !nd.textContent.trim()) return;
          const url = lookup(nd.textContent.trim());
          if (!url) return;
          const a = document.createElement("a"); a.href = url; a.className = "site auto"; a.textContent = nd.textContent.trim();
          nd.replaceWith(a);
        });
      });
      tbl.querySelectorAll("td[data-bg]").forEach(td => { td.style.background = td.dataset.bg; });
      const rows = [...tbl.querySelectorAll("tr")];
      const head = rows[0]; head.classList.add("vp-head");
      const wk = isoWeek(new Date());
      let cur = null;
      rows.slice(1).forEach(tr => { const n = parseInt(tr.cells[0].textContent, 10); if (n === wk) { tr.classList.add("vp-now"); cur = tr; } });
      if (!cur) { // närmaste kommande vecka (hösttermin 34–52, vårtermin 1–26)
        const order = n => (n >= 30 ? n : n + 53);
        const later = rows.slice(1).filter(tr => order(parseInt(tr.cells[0].textContent, 10)) >= order(wk));
        cur = later[0] || null; if (cur) cur.classList.add("vp-next");
      }
      el.innerHTML = "";
      if (onlyWeek) {
        if (!cur) { el.textContent = "Ingen planering hittades för den här veckan."; return; }
        const t = document.createElement("table"); t.className = "vp";
        t.append(head.cloneNode(true), cur.cloneNode(true));
        const h = document.createElement("div"); h.className = "vp-title";
        h.textContent = (cur.classList.contains("vp-now") ? "Den här veckan – vecka " : "Nästa vecka med planering – vecka ") + cur.cells[0].textContent.trim();
        el.append(h, t);
      } else {
        el.appendChild(tbl);
        if (cur) setTimeout(() => cur.scrollIntoView({ block: "center" }), 50);
      }
      if (upd) { const u = document.createElement("div"); u.className = "vp-upd"; u.textContent = "Hämtad från OneNote " + upd; el.appendChild(u); }
    } catch (e) {
      el.textContent = "Kunde inte läsa veckoplaneringen (" + e.message + ").";
    }
  }
  function boot() { document.querySelectorAll(".veckoplanering").forEach(render); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})();
