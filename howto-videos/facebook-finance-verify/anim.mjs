// Cursor glides, clicks (ring), screen changes: node anim.mjs -> clips/sN.mp4. A frame where nothing moves is copied, not re-shot.
import puppeteer from 'puppeteer-core'; import fs from 'fs'; import { execFileSync } from 'child_process';
const FPS = 30, RIP = 8, spots = JSON.parse(fs.readFileSync('work/spots.json'));
const open = spots.portal, done = spots.portalDone;
// [screen, from, to, seconds, click at the end]
const SHOTS = {
  3: [['portal', [1150, 480], [1150, 480], 6], ['portal', [1150, 480], open, 1.6], ['portal', open, open, 1.2, true], ['list', open, open, 3.4]],
  4: [['list', [1100, 600], 'take', 1.8], ['list', 'take', 'take', 0.6, true], ['rejected', 'take', 'take', 1.6]],
  5: [['rejected', 'take', 'take', 1.6], ['rejected', 'take', 'fix', 1.5, true], ['fix', 'fix', 'fix', 1.2]],
  6: [['fix', 'fix', 'uk', 1.6], ['fixOn', 'uk', 'uk', 1.6, true], ['confirm', 'uk', 'uk', 1.2]],
  7: [['confirm', 'uk', 'start', 1.3, true], ['num', 'start', 'start', 1]],
  8: [['num', 'start', 'ref', 1.2, true], ['num', 'ref', 'ref', 0.5], ...[1, 2, 3, 4, 5, 6].map((i) => [`num${i}`, 'ref', 'ref', 0.28]), ['num6', 'ref', 'ref', 2.2], ['num6', 'ref', 'next', 1.2, true], ['num6', 'next', 'next', 0.8]],
  10: [['portalDone', [1150, 420], [1150, 420], 2.6], ['portalDone', [1150, 420], done, 1.5], ['portalDone', done, done, 0.5, true], ['portalDone', done, done, 3]],
};
const ease = (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);
const cur = '<svg viewBox="0 0 24 24"><path d="M4 2l16 10-7 1.5L9.5 21z" fill="#000" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>';
fs.mkdirSync('clips', { recursive: true });
const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', protocolTimeout: 300000 });
const p = await b.newPage(); await p.setViewport({ width: 1920, height: 1080, deviceScaleFactor: 2 });
const url = (s) => `file://${process.cwd()}/verify.html?s=${s}`, HOME = { take: 'list', fix: 'rejected', uk: 'fix', start: 'confirm', ref: 'num', next: 'num' }, at = {};
for (const [id, s] of Object.entries(HOME)) { await p.goto(url(s)); at[id] = await p.evaluate((i) => { const r = document.getElementById(i).getBoundingClientRect(); return [r.x + Math.min(r.width / 2, 260) - 6, r.y + r.height / 2 - 4]; }, id); }
const pos = (t) => (Array.isArray(t) ? t : at[t]);
for (const n of process.argv[2] ? [process.argv[2]] : Object.keys(SHOTS)) {
  const dir = `anim/s${n}`; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
  let i = 0, ripple = -1, last = '';
  for (const [st, from, to, sec, click] of SHOTS[n]) {
    const a = pos(from), z = pos(to), N = Math.round(sec * FPS);
    await p.goto(url(st)); await p.evaluate(() => Promise.all([...document.images].map((x) => x.decode().catch(() => {}))));
    for (let k = 0; k < N; k++) {
      const t = ease(N > 1 ? k / (N - 1) : 1), x = a[0] + (z[0] - a[0]) * t, y = a[1] + (z[1] - a[1]) * t, r = ripple >= 0 && ripple < RIP ? (ripple + 1) / RIP : 0; if (ripple >= 0) ripple++;
      const key = [st, x.toFixed(1), y.toFixed(1), r].join(), file = `${dir}/${String(i).padStart(4, '0')}.jpg`;
      if (key === last) fs.linkSync(`${dir}/${String(i - 1).padStart(4, '0')}.jpg`, file);
      else {
        await p.evaluate((x, y, r, cur) => {
          document.querySelectorAll('.cur,.ring').forEach((e) => e.remove());
          if (r) document.body.insertAdjacentHTML('beforeend', `<div class="ring" style="left:${x + 4}px;top:${y + 4}px;width:${30 + 70 * r}px;height:${30 + 70 * r}px;opacity:${1 - r}"></div>`);
          document.body.insertAdjacentHTML('beforeend', `<div class="cur" style="left:${x}px;top:${y}px">${cur}</div>`);
        }, x, y, r, cur);
        await p.screenshot({ path: file, type: 'jpeg', quality: 96 });
      }
      last = key; i++;
    }
    if (click) ripple = 0;
  }
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', '30', '-i', `${dir}/%04d.jpg`, '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', `clips/s${n}.mp4`]);
  console.log(n, i, 'frames');
}
await b.close();
