/* pub.js – välj vad som är publicerat för eleverna.
   Eleverna: sidor och avsnitt som är dolda syns inte i menyn, på startsidorna eller som länkar.
     Listan läses från data/pub.json på den här webbplatsen (inga externa anrop för eleverna).
   Läraren: öppna valfri sida med ?redigera (stäng av med ?redigera=av) och logga in med Google.
     Då visas Publicerad/Dold vid varje sida och avsnitt. Valen sparas direkt i lärarens databas
     och kopieras till data/pub.json av GitHub-flödet "Publicering" (var 10:e minut). */
(function () {
  "use strict";
  var DB = "https://matte7b-c3b39-default-rtdb.europe-west1.firebasedatabase.app";
  var CFG = { apiKey: "AIzaSyCzUgHRxgBVAExCNdcr5yVMq4jyVD5GRH0", authDomain: "matte7b-c3b39.firebaseapp.com", projectId: "matte7b-c3b39", appId: "1:408499568130:web:bb203e8cffea03b60ab11b" };
  var PFX = "no9c~"; /* nycklar för den här webbplatsen i databasen (delas med matte7b) */
  var ACTIONS = "https://github.com/ludoviccoppel-png/no-9c/actions/workflows/publicering.yml";

  function ls(k, v) { try { if (v === undefined) return localStorage.getItem(k); if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { return null; } }
  var WANT = ls("no9c-edit") === "1";
  var me = document.currentScript || document.querySelector('script[src*="assets/pub.js"]');
  var ROOT = new URL("../", me.src);

  /* ---- nycklar: "05-vatten/03-estrar.html" för en sida, "05-vatten/" för ett helt avsnitt ---- */
  function keyOfUrl(u) {
    var url; try { url = new URL(u, location.href); } catch (e) { return null; }
    if (url.origin !== ROOT.origin || url.pathname.indexOf(ROOT.pathname) !== 0) return null;
    var p = decodeURIComponent(url.pathname.slice(ROOT.pathname.length));
    if (!p || p.indexOf("/") < 0) return null;            /* startsidor m.m. i roten */
    if (/^(assets|img|pdf|data)\//.test(p)) return null;
    if (/\/(index\.html)?$/.test(p)) return p.replace(/index\.html$/, "");
    return p;
  }
  function secOf(k) { return k.slice(0, k.indexOf("/") + 1); }
  function enc(k) { return PFX + k.replace(/\./g, ",").replace(/\//g, "~").replace(/[#$\[\]]/g, "_"); }
  function dec(e) { return e.slice(PFX.length).replace(/~/g, "/").replace(/,/g, "."); }

  var HIDDEN = {};      /* nyckel -> true om dold */
  var EDIT = false, token = null;
  function ownHidden(k) { return !!HIDDEN[k]; }
  function isHidden(k) { return !!k && (ownHidden(k) || ownHidden(secOf(k))); }

  /* ---- stil ---- */
  var css = document.createElement("style");
  css.textContent =
    ".pub-hide{display:none!important}" +
    ".pub-off{opacity:.5;filter:grayscale(1);outline:2px dashed #9aa0ad;outline-offset:1px}" +
    ".pub-btn{display:inline-block;margin-left:6px;font:700 10px/1 system-ui,sans-serif;border-radius:999px;padding:3px 7px;border:1.5px solid #17824a;color:#17824a;background:#fff;cursor:pointer;vertical-align:middle;white-space:nowrap}" +
    ".pub-btn.off{border-color:#6b7280;color:#6b7280}" +
    "#pub-bar{position:fixed;left:12px;bottom:12px;z-index:9999;background:#18223d;color:#fff;font:600 13px/1.3 system-ui,sans-serif;border-radius:14px;padding:10px 12px;box-shadow:0 6px 24px #0004;display:flex;gap:8px;align-items:center;flex-wrap:wrap;max-width:min(94vw,640px)}" +
    "#pub-bar button,#pub-bar a.b{font:700 12px system-ui,sans-serif;border:0;border-radius:9px;padding:6px 10px;cursor:pointer;text-decoration:none}" +
    "#pub-bar .g{background:#fff;color:#18223d}#pub-bar .x{background:#334155;color:#fff}" +
    ".pub-page{border:2px dashed #b45309;background:#fff7ed;color:#7c2d12;border-radius:10px;padding:.7rem 1rem;margin:0 0 1rem}" +
    ".pub-closed{text-align:center;padding:3rem 1rem;color:#5b6878}";
  document.head.appendChild(css);

  /* ---- markera länkar ---- */
  function addBtn(host, k, isSec) {
    var b = host.querySelector(":scope > .pub-btn");
    if (!b) {
      b = document.createElement("span"); b.className = "pub-btn"; b.setAttribute("role", "button");
      b.addEventListener("click", function (ev) { ev.preventDefault(); ev.stopPropagation(); toggle(k); }, true);
      host.appendChild(b);
    }
    var off = ownHidden(k);
    b.classList.toggle("off", off);
    b.textContent = off ? (isSec ? "Avsnittet dolt" : "Dold") : "Publicerad";
    b.title = off ? "Klicka för att publicera för eleverna" : "Klicka för att dölja för eleverna";
  }
  var busy = false, mo = null;
  function apply() {
    if (busy) return; busy = true; if (mo) mo.disconnect();
    try {
      /* menyavsnitt */
      document.querySelectorAll("nav.side details.sec").forEach(function (d) {
        var a = d.querySelector("ul a"); if (!a) return;
        var k = secOf(keyOfUrl(a.getAttribute("href")) || ""); if (!k) return;
        var sum = d.querySelector("summary");
        if (EDIT) { d.classList.remove("pub-hide"); sum.classList.toggle("pub-off", ownHidden(k)); addBtn(sum, k, true); }
        else d.classList.toggle("pub-hide", ownHidden(k));
      });
      /* kort på startsidorna */
      document.querySelectorAll(".cards .card").forEach(function (c) {
        var a = c.querySelector("h2 a"); if (!a) return;
        var k = keyOfUrl(a.getAttribute("href")); if (!k) return;
        if (EDIT) { c.classList.remove("pub-hide"); c.classList.toggle("pub-off", ownHidden(k)); addBtn(a.parentNode, k, true); }
        else c.classList.toggle("pub-hide", ownHidden(k));
      });
      /* alla länkar till enskilda sidor */
      document.querySelectorAll("a[href]").forEach(function (a) {
        if (a.closest("#pub-bar") || a.closest(".cards .card h2")) return;
        var k = keyOfUrl(a.getAttribute("href")); if (!k || /\/$/.test(k)) return;
        var hid = isHidden(k);
        var inList = a.closest("nav.side li, .cards li, main ol.toc li");
        if (EDIT) {
          a.classList.toggle("pub-off", hid);
          if (inList && a.closest("nav.side, .cards, main ol.toc")) addBtn(a, k, false);
          if (inList) inList.classList.remove("pub-hide");
        } else if (hid) {
          if (inList && a.closest("nav.side, .cards, main ol.toc")) inList.classList.add("pub-hide");
          else { var s = document.createElement("span"); s.innerHTML = a.innerHTML; s.className = a.className.replace(/\bsite\b/, ""); a.replaceWith(s); }
        } else if (inList) inList.classList.remove("pub-hide");
      });
      /* den aktuella sidan */
      var cur = keyOfUrl(location.href), main = document.querySelector("main");
      if (cur && main) {
        var note = document.getElementById("pub-page");
        if (EDIT || WANT) {
          if (isHidden(cur)) {
            if (!note) { note = document.createElement("div"); note.id = "pub-page"; note.className = "pub-page"; main.insertBefore(note, main.firstChild); }
            note.textContent = ownHidden(cur) || /\/$/.test(cur) ? "Den här sidan är dold för eleverna." : "Den här sidan är dold för eleverna eftersom hela avsnittet är dolt.";
          } else if (note) note.remove();
        } else if (isHidden(cur) && !main.querySelector(".pub-closed")) {
          main.innerHTML = '<div class="pub-closed"><h1>Sidan är inte publicerad än</h1><p>Din lärare har inte publicerat den här sidan ännu.</p><p><a href="' + ROOT.href + 'index.html">Till startsidan</a></p></div>';
        }
      }
    } finally {
      busy = false;
      document.documentElement.classList.remove("pub-wait");
      if (mo) mo.observe(document.body, { childList: true, subtree: true });
    }
  }

  /* ---- data ---- */
  function loadStatic() {
    return fetch(ROOT.href + "data/pub.json?t=" + Math.floor(Date.now() / 60000), { cache: "no-store" })
      .then(function (r) { return r.ok ? r.json() : { hidden: [] }; })
      .then(function (d) { HIDDEN = {}; (d.hidden || []).forEach(function (k) { HIDDEN[k] = true; }); })
      .catch(function () {});
  }
  function loadLive() {
    return fetch(DB + "/pub/items.json", { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : {}; })
      .then(function (d) { HIDDEN = {}; Object.keys(d || {}).forEach(function (e) { if (e.indexOf(PFX) === 0 && d[e] === false) HIDDEN[dec(e)] = true; }); });
  }

  /* ---- lärarläge ---- */
  function bar(msg) {
    var b = document.getElementById("pub-bar");
    if (!b) { b = document.createElement("div"); b.id = "pub-bar"; document.body.appendChild(b); }
    b.innerHTML = '<span>✏️ Publicering</span><span style="font-weight:400;opacity:.9">' + msg + "</span>" +
      (token ? '<a class="b x" href="' + ACTIONS + '" target="_blank" rel="noopener" title="Kör flödet Publicering direkt (kräver att du är inloggad på GitHub)">Uppdatera för eleverna nu</a><button class="x" id="pub-out" type="button">Logga ut</button>'
             : '<button class="g" id="pub-in" type="button">Logga in med Google</button>') +
      '<button class="x" id="pub-end" type="button">Avsluta lärarläge</button>';
    var i = document.getElementById("pub-in"); if (i) i.onclick = login;
    var o = document.getElementById("pub-out"); if (o) o.onclick = logout;
    document.getElementById("pub-end").onclick = function () { ls("no9c-edit", null); location.href = location.pathname; };
  }
  function sdk() {
    if (window.firebase && firebase.auth) return Promise.resolve();
    function s(u) { return new Promise(function (res, rej) { var e = document.createElement("script"); e.src = u; e.onload = res; e.onerror = rej; document.head.appendChild(e); }); }
    return s("https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js").then(function () { return s("https://www.gstatic.com/firebasejs/10.12.2/firebase-auth-compat.js"); });
  }
  function initAuth() {
    return sdk().then(function () {
      if (!firebase.apps.length) firebase.initializeApp(CFG);
      firebase.auth().onAuthStateChanged(function (u) {
        if (!u) { token = null; setEdit(false); bar("Logga in för att välja vad eleverna ser."); return; }
        u.getIdToken().then(function (t) {
          return fetch(DB + "/pub/items/" + PFX + "check.json?auth=" + encodeURIComponent(t), { method: "PUT", headers: { "Content-Type": "application/json" }, body: "true" }).then(function (r) {
            if (!r.ok) { token = null; setEdit(false); bar("Kontot " + (u.email || "") + " får inte ändra publiceringen."); return; }
            token = t;
            return loadLive().then(function () { setEdit(true); bar("Grått = dolt för eleverna. Klicka på Publicerad/Dold. Eleverna ser ändringen inom cirka 10–20 minuter."); });
          });
        }).catch(function () { setEdit(false); bar("Kunde inte kontrollera inloggningen."); });
      });
    });
  }
  function login() {
    sdk().then(function () { if (!firebase.apps.length) firebase.initializeApp(CFG); return firebase.auth().signInWithPopup(new firebase.auth.GoogleAuthProvider()); })
      .catch(function (e) { bar("Inloggningen misslyckades: " + ((e && e.code) || e)); });
  }
  function logout() { if (window.firebase && firebase.auth) firebase.auth().signOut(); token = null; setEdit(false); bar("Utloggad."); }
  function setEdit(v) {
    EDIT = v;
    if (!v) { document.querySelectorAll(".pub-btn,#pub-page").forEach(function (b) { b.remove(); }); document.querySelectorAll(".pub-off").forEach(function (e) { e.classList.remove("pub-off"); }); }
    apply();
  }
  function toggle(k) {
    if (!token) { bar("Logga in med Google först."); return; }
    var hide = !ownHidden(k);
    if (hide) HIDDEN[k] = true; else delete HIDDEN[k];
    apply();
    fetch(DB + "/pub/items/" + enc(k) + ".json?auth=" + encodeURIComponent(token), { method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify(!hide) })
      .then(function (r) { if (!r.ok) { if (hide) delete HIDDEN[k]; else HIDDEN[k] = true; apply(); bar(r.status === 401 ? "Inloggningen har gått ut – logga in igen." : "Kunde inte spara (HTTP " + r.status + ")."); } })
      .catch(function () { if (hide) delete HIDDEN[k]; else HIDDEN[k] = true; apply(); bar("Kunde inte spara – ingen kontakt med databasen."); });
  }

  function start() {
    var tm = null;
    mo = new MutationObserver(function () { clearTimeout(tm); tm = setTimeout(apply, 60); });
    loadStatic().then(apply);
    if (WANT) { bar("Kontrollerar inloggning …"); initAuth().catch(function () { bar("Kunde inte ladda Googles inloggning."); }); }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
  window.PUB = { isHidden: isHidden, keyOfUrl: keyOfUrl };
})();
