// Partial to full access: cursor glides, clicks (ring), screen changes. node anim.mjs <shot>  ->  anim/s<shot>/*.png
// Targets are element ids on access.html, measured on the screen they're clicked on; [x,y] for a fixed point.
import puppeteer from 'puppeteer-core';
import fs from 'fs';
const FPS = 30;
// segments: [state, from, to, seconds, click-at-end]
export const SHOTS = {
  2: [['home', [1100, 520], [1100, 520], 2.2], ['home', [1100, 520], 'dd', 1.2, true], ['homeDrop', 'dd', 'dd', 0.5],
      ['homeDrop', 'dd', 'pf0', 1.0], ['homeDrop', 'pf0', 'pf0', 1.4], ['homeDrop', 'pf0', 'pf0', 0.3, true], ['home', 'pf0', 'pf0', 1.0]],
  3: [['home', 'pf0', 'settings', 1.4, true], ['homeSet', 'settings', 'settings', 0.5], ['homeSet', 'settings', 'bizset', 1.0, true],
      ['overview', 'bizset', 'bizset', 1.4]],
  4: [['overview', 'bizset', 'navPeople', 1.3, true], ['people', 'navPeople', 'navPeople', 1.4]],
  5: [['people', 'navPeople', 'usEmail', 1.5], ['people', 'usEmail', 'usEmail', 2.0], ['people', 'usEmail', 'usAcc', 1.0],
      ['people', 'usAcc', 'usAcc', 1.6], ['people', 'usAcc', 'usMore', 1.2, true], ['peopleMenu', 'usMore', 'usMore', 0.9]],
  6: [['peopleMenu', 'usMore', 'miPerm', 1.2, true], ['perm', 'miPerm', 'miPerm', 1.0]],
  7: [['perm', 'miPerm', 'tg', 1.4, true], ['permOn', 'tg', 'tg', 1.3], ['permOn', 'tg', [728, 436], 1.0], ['permOn', [728, 436], [728, 436], 1.4]],
  8: [['permOn', [728, 436], 'save', 1.4, true], ['permOn', 'save', 'save', 0.6], ['peopleFull', 'save', 'save', 1.0]],
  9: [['peopleFull', 'save', 'usAcc', 1.3], ['peopleFull', 'usAcc', 'usAcc', 2.6]],
};
if (process.argv[2]) {
  const n = process.argv[2], dir = `anim/s${n}`; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
  const ease = (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);
  const b = await puppeteer.launch({ executablePath: process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new' });
  const p = await b.newPage(); await p.setViewport({ width: 1920, height: 1080, deviceScaleFactor: 2 });
  const url = (q) => `file://${process.cwd()}/access.html?${q}`;
  const ALL = [...new Set(Object.values(SHOTS).flat().map((x) => x[0]))];
  const where = async (st, t) => {
    if (Array.isArray(t)) return t;
    for (const s of [st, ...ALL]) {
      await p.goto(url(`s=${s}`));
      const r = await p.evaluate((id) => { const e = document.getElementById(id); if (!e) return null; const b = e.getBoundingClientRect(); return [b.x + Math.min(b.width / 2, 60) - 6, b.y + b.height / 2 - 6]; }, t);
      if (r) return r;
    }
    throw new Error(`no #${t}`);
  };
  let i = 0, ripple = -1; const RIP = 8;
  for (const [st, from, to, sec, click] of SHOTS[n]) {
    const a = await where(st, from), z = await where(st, to), N = Math.round(sec * FPS);
    await p.goto(url(`s=${st}&x=0&y=0`));
    for (let k = 0; k < N; k++) {
      const t = N > 1 ? ease(k / (N - 1)) : 1, x = a[0] + (z[0] - a[0]) * t, y = a[1] + (z[1] - a[1]) * t;
      const r = ripple >= 0 && ripple < RIP ? (ripple + 1) / RIP : 0; if (ripple >= 0) ripple++;
      await p.evaluate((x, y, r) => {
        document.querySelectorAll('.cur,.ring').forEach((e) => e.remove());
        if (r > 0) document.body.insertAdjacentHTML('beforeend', `<div class="ring" style="left:${x + 4}px;top:${y + 4}px;width:${30 + 70 * r}px;height:${30 + 70 * r}px;opacity:${1 - r}"></div>`);
        document.body.insertAdjacentHTML('beforeend', `<div class="cur" style="left:${x}px;top:${y}px">${cursorSvg}</div>`);
      }, x, y, r);
      await p.screenshot({ path: `${dir}/${String(i++).padStart(4, '0')}.png` });
    }
    if (click) ripple = 0;
  }
  await b.close();
  console.log(n, i, 'frames');
}
