// Körs i OneNote-fliken (javascript_tool) efter att tabellen klistrats in i fångstrutan.
// Indata: window.__vp = HTML från urklipp. Utdata: förenklad tabell-HTML (text, länkar, fetstil, röd text, cellfärg).
window.__simplify = (html) => {
  const d = new DOMParser().parseFromString(html, 'text/html');
  const tbl = d.querySelector('table');
  if (!tbl) return 'NO TABLE';
  const inl = (node) => {
    let o = '';
    node.childNodes.forEach(n => {
      if (n.nodeType === 3) { o += n.textContent.replace(/\s+/g, ' ').replace(/</g, '&lt;'); return; }
      if (n.nodeType !== 1) return;
      const t = n.tagName.toLowerCase(), st = n.getAttribute('style') || '';
      if (t === 'br') { o += '<br>'; return; }
      if (t === 'img') return;
      let inner = inl(n);
      if (t === 'a') { o += '<a href="' + (n.getAttribute('href') || '').replace(/"/g, '&quot;') + '">' + inner + '</a>'; return; }
      if (t === 'sub' || t === 'sup') { o += '<' + t + '>' + inner + '</' + t + '>'; return; }
      if ((t === 'p' || t === 'div' || t === 'li') && o && !o.endsWith('<br>')) o += '<br>';
      const bold = t === 'b' || t === 'strong' || /font-weight:\s*(bold|[6-9]00)/.test(st);
      const red = /(^|;)\s*color:\s*(red|#(c00000|ff0000|e00|c0504d)|rgb\(\s*(19[0-9]|2\d\d)\s*,\s*([0-9]|[1-6][0-9])\s*,\s*([0-9]|[1-6][0-9])\s*\))/i.test(st);
      if (red) inner = '<span class="red">' + inner + '</span>';
      if (bold) inner = '<b>' + inner + '</b>';
      o += inner;
    });
    return o;
  };
  const rows = [...tbl.querySelectorAll('tr')].map(tr => '<tr>' + [...tr.children].map(td => {
    const m = (td.getAttribute('style') || '').match(/background(?:-color)?:\s*(rgb\([^)]*\)|#[0-9a-fA-F]{3,6})/);
    const cell = inl(td).replace(/^(\s*<br>)+|(<br>\s*)+$/g, '').replace(/(<br>\s*){2,}/g, '<br>').trim();
    return '<td' + (m ? ' data-bg="' + m[1] + '"' : '') + '>' + cell + '</td>';
  }).join('') + '</tr>');
  return '<table>\n' + rows.join('\n') + '\n</table>';
};
