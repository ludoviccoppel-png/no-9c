/* Interaktivt läxförhör – portat från biologi-lgc.vercel.app.
   Frågetyper: open (skriv svar, visa facit, bedöm själv), shells (fyll elektronskal), molecule (bygg molekyl).
   Användning: <div class="lax" data-quiz="LAX_PERIODISKA" data-key="periodiska9"></div> */
(function () {
  const NS = "http://www.w3.org/2000/svg";
  const mk = (tag, attrs, text) => {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (text !== undefined) e.textContent = text;
    return e;
  };
  const h = (tag, cls, text) => {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined) e.textContent = text;
    return e;
  };
  const btn = (label, cls, fn) => { const b = h("button", "lx-btn " + (cls || ""), label); b.type = "button"; b.addEventListener("click", fn); return b; };

  const SECTIONS = { 1: "Atomens uppbyggnad", 2: "Elektronskal", 3: "Periodiska systemet", 4: "Kemisk bindning" };
  const TYPE = { open: "Skriv svar", shells: "Fyll skalen", molecule: "Bygg molekyl" };

  // ── Elektronskal ──
  const SHELL_CAP = [2, 8, 8, 2], SHELL_NAME = ["K", "L", "M", "N"];
  function shellsFor(z) { const o = [0, 0, 0, 0]; let r = z; SHELL_CAP.forEach((c, i) => { const t = Math.min(c, r); o[i] = t; r -= t; }); return o; }

  // ── Molekyl ──
  const VALENCE = { H: 1, C: 4, N: 5, O: 6, F: 7, Cl: 7 };
  const bondKey = (i, j) => (i < j ? i + "-" + j : j + "-" + i);
  const MOL_W = 400, MOL_H = 300, SHELL_R = 32, ZONE_R = 15;
  function molZones(q) {
    const z = [];
    for (let i = 0; i < q.atoms.length; i++) for (let j = i + 1; j < q.atoms.length; j++) {
      const A = q.atoms[i], B = q.atoms[j];
      if (Math.hypot(A[1] - B[1], A[2] - B[2]) < 150)
        z.push({ key: bondKey(i, j), i, j, x: (A[1] + B[1]) / 2, y: (A[2] + B[2]) / 2, ang: Math.atan2(B[2] - A[2], B[1] - A[1]) });
    }
    return z;
  }
  function molFresh(q) {
    const els = [];
    q.atoms.forEach((A, i) => { const v = VALENCE[A[0]], s = A[0] === "H" ? 2 : 8; for (let k = 0; k < v; k++) els.push({ atom: i, slot: Math.floor((k * s) / v), zone: null }); });
    return els;
  }
  function molBonds(q, els) {
    const out = {};
    molZones(q).forEach(z => {
      const a = els.filter(e => e.zone === z.key && e.atom === z.i).length, b = els.filter(e => e.zone === z.key && e.atom === z.j).length;
      if (a || b) out[z.key] = a === b ? a : -1;
    });
    return out;
  }

  function Quiz(root, data, key) {
    const store = "lax-" + key;
    let saved = {};
    try { saved = JSON.parse(localStorage.getItem(store) || "{}"); } catch (e) { saved = {}; }
    const st = {};
    data.forEach(q => { st[q.id] = Object.assign({ status: "new", pts: 0, text: "", shell: [0, 0, 0, 0], els: null }, saved[q.id] || {}); });
    const save = () => { try { localStorage.setItem(store, JSON.stringify(st)); } catch (e) { } };

    root.innerHTML = "";
    const head = h("div", "lx-head");
    const score = h("div", "lx-score");
    const reset = btn("Börja om hela läxförhöret", "lx-ghost", () => {
      if (!confirmReset()) return;
      data.forEach(q => { st[q.id] = { status: "new", pts: 0, text: "", shell: [0, 0, 0, 0], els: null }; });
      save(); renderAll();
    });
    let armed = false;
    function confirmReset() { if (armed) { armed = false; reset.textContent = "Börja om hela läxförhöret"; return true; } armed = true; reset.textContent = "Klicka igen för att rensa alla svar"; setTimeout(() => { armed = false; reset.textContent = "Börja om hela läxförhöret"; }, 4000); return false; }
    head.append(score, reset);
    root.appendChild(head);
    const list = h("div", "lx-list");
    root.appendChild(list);

    function updateScore() {
      let p = 0, done = 0;
      data.forEach(q => { const s = st[q.id]; if (s.status === "done") { done++; p += s.pts; } });
      score.innerHTML = `<strong>${String(p).replace(".", ",")}</strong> av ${data.length} poäng · ${done}/${data.length} besvarade`;
    }

    const cards = {};
    let lastSec = null, n = 0;
    data.forEach(q => {
      const sec = q.id.split("-")[1][0];
      if (sec !== lastSec) { list.appendChild(h("h3", "lx-sec", SECTIONS[sec] || "")); lastSec = sec; }
      n++;
      const card = h("div", "lx-card");
      card.dataset.n = n;
      list.appendChild(card);
      cards[q.id] = card;
    });

    function renderAll() { data.forEach(q => render(q)); updateScore(); }

    function render(q) {
      const s = st[q.id], card = cards[q.id];
      card.innerHTML = "";
      card.classList.toggle("lx-done", s.status === "done");
      const top = h("div", "lx-top");
      top.append(h("span", "lx-num", card.dataset.n), h("span", "lx-type", TYPE[q.type] || q.type));
      if (s.status === "done") top.appendChild(h("span", "lx-pts " + (s.pts >= 1 ? "good" : s.pts > 0 ? "mid" : "bad"), (s.pts >= 1 ? "✓ " : s.pts > 0 ? "½ " : "✗ ") + String(s.pts).replace(".", ",") + " p"));
      card.appendChild(top);
      card.appendChild(h("p", "lx-q", q.text));
      if (q.type === "open") paintOpen(q, s, card);
      else if (q.type === "shells") paintShells(q, s, card);
      else if (q.type === "molecule") paintMolecule(q, s, card);
    }

    function finish(q, pts) { const s = st[q.id]; s.status = "done"; s.pts = pts; save(); render(q); updateScore(); }
    function redo(q) { const s = st[q.id]; s.status = "new"; s.pts = 0; s.revealed = false; save(); render(q); updateScore(); }

    // ── Öppen fråga ──
    function paintOpen(q, s, card) {
      const ta = h("textarea", "lx-ta");
      ta.rows = 3; ta.placeholder = "Skriv ditt svar här …"; ta.value = s.text || "";
      ta.disabled = s.status === "done";
      ta.addEventListener("input", () => { s.text = ta.value; save(); });
      card.appendChild(ta);
      const row = h("div", "lx-row");
      if (!s.revealed && s.status !== "done") {
        row.appendChild(btn("Visa facit", "", () => { s.revealed = true; save(); render(q); }));
        card.appendChild(row);
        return;
      }
      const f = h("div", "lx-facit");
      f.innerHTML = "<strong>Facit:</strong> ";
      f.appendChild(document.createTextNode(q.modelAnswer));
      card.appendChild(f);
      if (s.status !== "done") {
        row.appendChild(h("span", "lx-ask", "Jämför med ditt svar. Hur gick det?"));
        row.append(btn("Rätt", "good", () => finish(q, 1)), btn("Delvis", "mid", () => finish(q, 0.5)), btn("Fel", "bad", () => finish(q, 0)));
      } else row.appendChild(btn("Svara igen", "lx-ghost", () => redo(q)));
      card.appendChild(row);
    }

    // ── Fyll skalen ──
    function paintShells(q, s, card) {
      const done = s.status === "done", right = shellsFor(q.z), nR = q.z > 18 ? 4 : 3;
      const wrap = h("div", "lx-shells");
      const svg = mk("svg", { viewBox: "0 0 300 300", class: "lx-svg", role: "img", "aria-label": "Atom med elektronskal" });
      const cx = 150, cy = 150, radii = nR === 4 ? [50, 80, 110, 138] : [52, 90, 126];
      radii.forEach((rad, i) => {
        const n = s.shell[i], ok = done && n === right[i];
        const col = done ? (ok ? "#2e9e5b" : "#c0392b") : "#9bb0c8";
        svg.appendChild(mk("circle", { cx, cy, r: rad, fill: "none", stroke: col, "stroke-width": 1.8 }));
        for (let k = 0; k < SHELL_CAP[i]; k++) { const a = (2 * Math.PI * k) / SHELL_CAP[i] - Math.PI / 2; svg.appendChild(mk("circle", { cx: cx + rad * Math.cos(a), cy: cy + rad * Math.sin(a), r: 3, fill: "#d5dde7" })); }
        for (let k = 0; k < n; k++) { const a = (2 * Math.PI * k) / SHELL_CAP[i] - Math.PI / 2; svg.appendChild(mk("circle", { cx: cx + rad * Math.cos(a), cy: cy + rad * Math.sin(a), r: 7, fill: done ? (ok ? "#2e9e5b" : "#c0392b") : "#2a6fd0", stroke: "#fff", "stroke-width": 1.5 })); }
        svg.appendChild(mk("text", { x: cx + rad * 0.72 + 4, y: cy - rad * 0.72 - 4, "font-size": 12, fill: "#5b6878" }, SHELL_NAME[i]));
        if (!done) { const hit = mk("circle", { cx, cy, r: rad, fill: "none", stroke: "transparent", "stroke-width": 20, style: "cursor:pointer" }); hit.addEventListener("click", () => change(i, 1)); svg.appendChild(hit); }
      });
      svg.appendChild(mk("circle", { cx, cy, r: 26, fill: "#fdecea", stroke: "#c0392b", "stroke-width": 1.6 }));
      svg.appendChild(mk("text", { x: cx, y: cy + 5, "text-anchor": "middle", "font-size": 14, fill: "#c0392b", "font-weight": "bold" }, "+" + q.z));
      wrap.appendChild(svg);
      const ctr = h("div", "lx-ctrls");
      for (let i = 0; i < nR; i++) {
        const row = h("div", "lx-srow");
        const minus = btn("−", "lx-sq", () => change(i, -1)), plus = btn("+", "lx-sq", () => change(i, 1));
        minus.disabled = done || s.shell[i] <= 0; plus.disabled = done || s.shell[i] >= SHELL_CAP[i];
        row.append(h("span", "", SHELL_NAME[i] + "-skalet"), minus, h("strong", "", String(s.shell[i])), plus);
        if (done) row.appendChild(h("span", s.shell[i] === right[i] ? "good" : "bad", s.shell[i] === right[i] ? "✓" : "✗ rätt: " + right[i]));
        ctr.appendChild(row);
      }
      ctr.appendChild(h("div", "lx-small", `Placerade elektroner: ${s.shell.reduce((a, b) => a + b, 0)} (${q.sym} har ${q.z})`));
      wrap.appendChild(ctr);
      card.appendChild(wrap);
      const row = h("div", "lx-row");
      if (!done) row.appendChild(btn("Kontrollera", "", () => {
        const ok = right.every((v, i) => v === s.shell[i]);
        s.fb = ok ? "Rätt! " + q.modelAnswer : "Inte riktigt. Elektronerna fyller skalen inifrån och ut (K rymmer 2, L 8, M 8). " + q.modelAnswer;
        finish(q, ok ? 1 : 0);
      }));
      else { card.appendChild(h("div", "lx-facit", s.fb || q.modelAnswer)); row.appendChild(btn("Försök igen", "lx-ghost", () => { s.shell = [0, 0, 0, 0]; redo(q); })); }
      card.appendChild(row);
      function change(i, d) { if (s.status === "done") return; const v = s.shell[i] + d; if (v < 0 || v > SHELL_CAP[i]) return; s.shell[i] = v; save(); render(q); }
    }

    // ── Bygg molekyl ──
    function paintMolecule(q, s, card) {
      const done = s.status === "done";
      if (!s.els) s.els = molFresh(q);
      const zones = molZones(q);
      const svg = mk("svg", { viewBox: `0 0 ${MOL_W} ${MOL_H}`, class: "lx-svg lx-mol", role: "img", "aria-label": "Atomer med valenselektroner" });
      const colorOf = i => (q.atoms[i][0] === "H" ? "#2a6fd0" : q.atoms[i][0] === "O" ? "#d0503e" : "#333");
      const target = {}; q.bonds.forEach(([i, j, o]) => { target[bondKey(i, j)] = o; });
      const mine = molBonds(q, s.els);
      zones.forEach(z => {
        svg.appendChild(mk("circle", { cx: z.x, cy: z.y, r: ZONE_R + 4, fill: "rgba(42,111,208,.06)", stroke: "#9bb0c8", "stroke-width": 1.2, "stroke-dasharray": "3 3" }));
        if (done) { const m = mine[z.key] || 0, w = target[z.key] || 0; if (m || w) svg.appendChild(mk("text", { x: z.x, y: z.y - ZONE_R - 8, "text-anchor": "middle", "font-size": 11, fill: m === w ? "#2e9e5b" : "#c0392b" }, m === w ? "✓" : "✗ ska vara " + w)); }
      });
      q.atoms.forEach((A, i) => {
        const need = A[0] === "H" ? 2 : 8;
        const own = s.els.filter(e => e.atom === i).length;
        const partner = s.els.filter(e => e.zone && zones.some(z => z.key === e.zone && (z.i === i || z.j === i)) && e.atom !== i).length;
        const tot = own + partner, okc = tot === need;
        svg.appendChild(mk("circle", { cx: A[1], cy: A[2], r: SHELL_R, fill: "#f6f8fa", stroke: okc ? "#2e9e5b" : "#9bb0c8", "stroke-width": 1.8 }));
        svg.appendChild(mk("circle", { cx: A[1], cy: A[2], r: 17, fill: "#fff", stroke: "#c0392b", "stroke-width": 1.6 }));
        svg.appendChild(mk("text", { x: A[1], y: A[2] + 2, "text-anchor": "middle", "font-size": 14, "font-weight": "bold", fill: "#222" }, A[0]));
        svg.appendChild(mk("text", { x: A[1], y: A[2] + 13, "text-anchor": "middle", "font-size": 8, fill: okc ? "#2e9e5b" : tot > need ? "#c0392b" : "#5b6878" }, tot + "/" + need));
      });
      const pos = e => {
        if (!e.zone) { const A = q.atoms[e.atom], sl = A[0] === "H" ? 2 : 8, ang = -Math.PI / 2 + (e.slot * 2 * Math.PI) / sl; return [A[1] + SHELL_R * Math.cos(ang), A[2] + SHELL_R * Math.sin(ang)]; }
        const z = zones.find(x => x.key === e.zone), same = s.els.filter(o => o.zone === e.zone);
        const sI = same.filter(o => o.atom === z.i), sJ = same.filter(o => o.atom === z.j), lst = e.atom === z.i ? sI : sJ, idx = lst.indexOf(e);
        const along = e.atom === z.i ? -6 : 6, across = (idx - (Math.max(sI.length, sJ.length) - 1) / 2) * 11, nx = -Math.sin(z.ang), ny = Math.cos(z.ang);
        return [z.x + Math.cos(z.ang) * along + nx * across, z.y + Math.sin(z.ang) * along + ny * across];
      };
      s.els.forEach(e => {
        const [x, y] = pos(e);
        const dot = mk("circle", { cx: x, cy: y, r: 6, fill: colorOf(e.atom), stroke: "#fff", "stroke-width": 1.5 });
        if (!done) { dot.style.cursor = "grab"; dot.style.touchAction = "none"; dot.addEventListener("pointerdown", ev => drag(ev, e, dot)); }
        svg.appendChild(dot);
      });
      function drag(ev, e, dot) {
        ev.preventDefault();
        const rect = svg.getBoundingClientRect();
        const toSvg = (cx, cy) => [((cx - rect.left) * MOL_W) / rect.width, ((cy - rect.top) * MOL_H) / rect.height];
        dot.setPointerCapture(ev.pointerId); dot.setAttribute("r", 8);
        const move = m => { const [x, y] = toSvg(m.clientX, m.clientY); dot.setAttribute("cx", x); dot.setAttribute("cy", y); };
        const up = m => {
          dot.removeEventListener("pointermove", move); dot.removeEventListener("pointerup", up); dot.removeEventListener("pointercancel", up);
          const [x, y] = toSvg(m.clientX, m.clientY);
          let best = null, bd = 34;
          zones.forEach(z => { if (z.i !== e.atom && z.j !== e.atom) return; const d = Math.hypot(z.x - x, z.y - y); if (d < bd) { bd = d; best = z; } });
          if (best) { const side = s.els.filter(o => o.zone === best.key && o.atom === e.atom && o !== e).length; e.zone = side < 3 ? best.key : null; } else e.zone = null;
          save(); render(q);
        };
        dot.addEventListener("pointermove", move); dot.addEventListener("pointerup", up); dot.addEventListener("pointercancel", up);
      }
      const wrap = h("div", "lx-molwrap");
      wrap.appendChild(svg);
      wrap.appendChild(h("div", "lx-small", done
        ? "✓ = rätt antal delade elektronpar, ✗ = fel. Siffran i atomen visar elektroner i yttre skalet (egna + delade)."
        : "Dra valenselektronerna (prickarna) till de streckade ringarna mellan två atomer. Två elektroner – en från vardera atom – bildar ett delat elektronpar. Målet är fullt yttre skal: väte 2, övriga 8."));
      card.appendChild(wrap);
      const row = h("div", "lx-row");
      if (!done) {
        row.appendChild(btn("Kontrollera", "", () => {
          const all = new Set([...Object.keys(target), ...Object.keys(molBonds(q, s.els))]), m2 = molBonds(q, s.els);
          const ok = [...all].every(k => (target[k] || 0) === (m2[k] || 0));
          s.fb = (ok ? "Rätt! " : "Inte riktigt. ") + q.modelAnswer;
          finish(q, ok ? 1 : 0);
        }));
        const rs = btn("Börja om", "lx-ghost", () => { s.els = molFresh(q); save(); render(q); });
        rs.disabled = s.els.every(e => !e.zone);
        row.appendChild(rs);
      } else { card.appendChild(h("div", "lx-facit", s.fb || q.modelAnswer)); row.appendChild(btn("Försök igen", "lx-ghost", () => { s.els = molFresh(q); redo(q); })); }
      card.appendChild(row);
    }

    renderAll();
  }

  function boot() {
    document.querySelectorAll(".lax[data-quiz]").forEach(el => {
      const data = window[el.dataset.quiz];
      if (data) Quiz(el, data, el.dataset.key || el.dataset.quiz);
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})();
