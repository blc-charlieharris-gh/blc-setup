// Exports Signature and Badge as SVG (lettering turned into shapes) and transparent PNG.
// Run inside index.html served by save_server.py: await runExport()
async function loadScript(src) {
  await new Promise((ok, bad) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = bad; document.head.appendChild(s); });
}
const FONT_FILES = {
  'Orbitron|600': 'fonts/Orbitron-600.ttf',
  'Orbitron|700': 'fonts/Orbitron-700.ttf',
  'Russo One|400': 'fonts/RussoOne-400.ttf',
  'Montserrat|500': 'fonts/Montserrat-500.ttf',
};
const LOADED = {};
async function loadFonts() {
  for (const [k, url] of Object.entries(FONT_FILES)) {
    const buf = await (await fetch(url)).arrayBuffer();
    LOADED[k] = opentype.parse(buf);
  }
}
function fontFor(el) {
  const fam = el.getAttribute('font-family').replace(/['"]/g, '');
  const w = el.getAttribute('font-weight') || '400';
  const f = LOADED[fam + '|' + w];
  if (!f) throw new Error('No font file for ' + fam + ' ' + w);
  return f;
}
// Replace every <text> with glyph paths at the exact positions the browser laid them out.
function outline(svg) {
  [...svg.querySelectorAll('text')].forEach(t => {
    const font = fontFor(t), size = parseFloat(t.getAttribute('font-size'));
    const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
    if (t.getAttribute('filter')) g.setAttribute('filter', t.getAttribute('filter'));
    // map each character to its fill
    const fills = [];
    t.childNodes.forEach(n => {
      const fill = n.nodeType === 1 ? (n.getAttribute('fill') || t.getAttribute('fill')) : t.getAttribute('fill');
      for (const ch of n.textContent) fills.push([ch, fill]);
    });
    const n = t.getNumberOfChars();
    if (n !== fills.length) throw new Error('char count mismatch in ' + t.textContent);
    const runs = {};
    for (let i = 0; i < n; i++) {
      const [ch, fill] = fills[i];
      if (ch === ' ') continue;
      const p = t.getStartPositionOfChar(i);
      const d = font.getPath(ch, p.x, p.y, size).toPathData(2);
      (runs[fill] = runs[fill] || []).push(d);
    }
    for (const [fill, ds] of Object.entries(runs)) {
      const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
      path.setAttribute('d', ds.join(''));
      path.setAttribute('fill', fill);
      g.appendChild(path);
    }
    t.replaceWith(g);
  });
}
// Tight viewBox around everything drawn, with room for shadows.
function crop(svg, pad) {
  let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
  const root = svg.getScreenCTM().inverse();
  svg.querySelectorAll('path, circle, ellipse, rect').forEach(el => {
    if (el.closest('defs, mask, clipPath')) return;
    const r = el.getBoundingClientRect(); if (!r.width) return;
    for (const [px, py] of [[r.left, r.top], [r.right, r.bottom]]) {
      const pt = new DOMPoint(px, py).matrixTransform(root);
      x0 = Math.min(x0, pt.x); y0 = Math.min(y0, pt.y); x1 = Math.max(x1, pt.x); y1 = Math.max(y1, pt.y);
    }
  });
  const w = x1 - x0, h = y1 - y0, p = Math.max(w, h) * pad;
  const vb = [x0 - p, y0 - p, w + 2 * p, h + 2 * p].map(v => +v.toFixed(2));
  svg.setAttribute('viewBox', vb.join(' '));
  svg.setAttribute('width', vb[2]); svg.setAttribute('height', vb[3]);
  return vb;
}
function clean(svg) {
  svg.querySelectorAll('*').forEach(el => [...el.attributes].forEach(a => { if (a.name.startsWith('data-')) el.removeAttribute(a.name); }));
  svg.removeAttribute('style');
}
async function post(name, body) {
  const r = await fetch('/save?name=' + encodeURIComponent(name), { method: 'POST', body });
  if (!r.ok) throw new Error('save failed ' + name);
}
async function toPng(svgText, vb, longSide) {
  const scale = longSide / Math.max(vb[2], vb[3]);
  const W = Math.round(vb[2] * scale), H = Math.round(vb[3] * scale);
  const img = new Image();
  const url = URL.createObjectURL(new Blob([svgText], { type: 'image/svg+xml' }));
  await new Promise((ok, bad) => { img.onload = ok; img.onerror = bad; img.src = url; });
  const c = document.createElement('canvas'); c.width = W; c.height = H;
  c.getContext('2d').drawImage(img, 0, 0, W, H);
  URL.revokeObjectURL(url);
  return await new Promise(ok => c.toBlob(ok, 'image/png'));
}
async function runExport() {
  if (!window.opentype) await loadScript('https://cdnjs.cloudflare.com/ajax/libs/opentype.js/1.3.4/opentype.min.js');
  await loadFonts();
  BF = FONTS.find(f => f.f === 'Russo One');
  const jobs = [];
  for (const mode of ['light', 'dark']) {
    const on = mode === 'light' ? 'for-light-backgrounds' : 'for-dark-backgrounds';
    jobs.push(['HHE-Energy-Signature', `horizontal-${on}`, () => sigWide(mode, 900), 3000]);
    jobs.push(['HHE-Energy-Signature', `stacked-${on}`, () => sigStacked(mode, 420), 2000]);
    jobs.push(['HHE-Energy-Signature', `icon-${on}`, () => sigMark(mode, 224), 1024]);
    jobs.push(['HHE-Energy-Badge', `horizontal-${on}`, () => badgeWide(mode, 900), 3000]);
    jobs.push(['HHE-Energy-Badge', `stacked-${on}`, () => badgeStacked(mode, 420), 2000]);
    jobs.push(['HHE-Energy-Badge', `icon-${on}`, () => badgeMark(mode, 236), 1024]);
  }
  const stage = document.createElement('div');
  stage.style.cssText = 'position:fixed;left:0;top:0;z-index:999;background:#888;padding:10px';
  document.body.appendChild(stage);
  const done = [];
  for (const [pack, name, make, px] of jobs) {
    stage.innerHTML = make();
    const svg = stage.querySelector('svg');
    fit(stage);
    outline(svg);
    const vb = crop(svg, 0.03);
    clean(svg);
    const text = '<?xml version="1.0" encoding="UTF-8"?>\n' + new XMLSerializer().serializeToString(svg);
    await post(`${pack}/SVG/${pack}-${name}.svg`, text);
    await post(`${pack}/PNG/${pack}-${name}.png`, await toPng(text, vb, px));
    done.push(`${pack}-${name}`);
  }
  stage.remove();
  return done;
}

// Flat versions for the Hub's "simplified version" step (vinyl, embroidery, brand card):
// one solid colour per part, no shading, glow, sheen or shadow.
const FLAT = { ink:'#14171c', blue:'#1f9fd8', rule:'#1f9fd8', rA:'#1f9fd8', rB:'#1f9fd8', dg:'#1f9fd8', cw:'#ffffff' };
const FLAT_DROP = ['sh', 'gl', 'rim'];
function flatten(svg) {
  svg.querySelectorAll('[filter]').forEach(el => el.removeAttribute('filter'));
  svg.querySelectorAll('filter').forEach(el => el.remove());
  // the faint inner line (Signature) and the white edge line (Badge)
  svg.querySelectorAll('circle[stroke]').forEach(el => el.remove());
  svg.querySelectorAll('[fill^="url(#"]').forEach(el => {
    const id = el.getAttribute('fill').slice(5, -1);
    const suffix = id.replace(/^[a-z]\d+/, '');
    if (FLAT_DROP.includes(suffix)) { el.remove(); return; }
    if (!(suffix in FLAT)) throw new Error('No flat colour for ' + id);
    el.setAttribute('fill', FLAT[suffix]);
  });
  svg.querySelectorAll('linearGradient, radialGradient').forEach(el => el.remove());
}
async function runFlat() {
  if (!window.opentype) await loadScript('https://cdnjs.cloudflare.com/ajax/libs/opentype.js/1.3.4/opentype.min.js');
  await loadFonts();
  BF = FONTS.find(f => f.f === 'Russo One');
  const jobs = [
    ['HHE-Energy-Signature', 'horizontal-flat', () => sigWide('light', 900), 3000],
    ['HHE-Energy-Signature', 'icon-flat', () => sigMark('light', 224), 1024],
    ['HHE-Energy-Badge', 'horizontal-flat', () => badgeWide('light', 900), 3000],
    ['HHE-Energy-Badge', 'icon-flat', () => badgeMark('light', 236), 1024],
  ];
  const stage = document.createElement('div');
  stage.style.cssText = 'position:fixed;left:0;top:0;z-index:999;background:#888;padding:10px';
  document.body.appendChild(stage);
  const done = [];
  for (const [pack, name, make, px] of jobs) {
    stage.innerHTML = make();
    const svg = stage.querySelector('svg');
    fit(stage);
    outline(svg);
    flatten(svg);
    const vb = crop(svg, 0.03);
    clean(svg);
    const text = '<?xml version="1.0" encoding="UTF-8"?>\n' + new XMLSerializer().serializeToString(svg);
    await post(`${pack}/Flat/${pack}-${name}.svg`, text);
    await post(`${pack}/Flat/${pack}-${name}.png`, await toPng(text, vb, px));
    done.push(`${pack}-${name}`);
  }
  stage.remove();
  return done;
}

// 4:3 mockup for the Hub's option tab: a dark and a white business card on a soft desk.
async function runMockups() {
  const get = async (p) => (await (await fetch('export/' + p)).text()).replace(/<\?xml[^>]*>\s*/, '');
  const inner = (svgText, x, y, w, h) => {
    const doc = new DOMParser().parseFromString(svgText, 'image/svg+xml').documentElement;
    doc.setAttribute('x', x); doc.setAttribute('y', y); doc.setAttribute('width', w); doc.setAttribute('height', h);
    doc.setAttribute('preserveAspectRatio', 'xMidYMid meet');
    return new XMLSerializer().serializeToString(doc);
  };
  const done = [];
  for (const pack of ['HHE-Energy-Signature', 'HHE-Energy-Badge']) {
    const stackedDark = await get(`${pack}/SVG/${pack}-stacked-for-dark-backgrounds.svg`);
    const wideLight = await get(`${pack}/SVG/${pack}-horizontal-for-light-backgrounds.svg`);
    const W = 1600, H = 1200, cw = 760, ch = 492;
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}">
      <defs>
        <radialGradient id="desk" cx=".45" cy=".35" r=".9"><stop offset="0" stop-color="#e9edf1"/><stop offset="1" stop-color="#c3ccd5"/></radialGradient>
        <linearGradient id="navy" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#132a44"/><stop offset="1" stop-color="#071320"/></linearGradient>
        <filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="26" stdDeviation="26" flood-color="#0b1a2b" flood-opacity=".35"/></filter>
      </defs>
      <rect width="${W}" height="${H}" fill="url(#desk)"/>
      <g transform="rotate(-6 500 396)" filter="url(#sh)">
        <rect x="120" y="150" width="${cw}" height="${ch}" rx="18" fill="url(#navy)"/>
        ${inner(stackedDark, 120 + 230, 150 + 70, cw - 460, ch - 140)}
      </g>
      <g transform="rotate(4 1120 846)" filter="url(#sh)">
        <rect x="740" y="600" width="${cw}" height="${ch}" rx="18" fill="#ffffff"/>
        ${inner(wideLight, 740 + 90, 600 + 120, cw - 180, ch - 240)}
      </g>
    </svg>`;
    await post(`${pack}/Mockup/${pack}-mockup-4x3.png`, await toPng(svg, [0, 0, W, H], W));
    done.push(pack);
  }
  return done;
}
