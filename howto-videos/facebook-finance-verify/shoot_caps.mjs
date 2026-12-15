// Step captions (work/capN.png), word cards (work/card_*.png) and the bokeh frames. node shoot_caps.mjs
import puppeteer from 'puppeteer-core'; import fs from 'fs';
const C = {
  3: 'In your portal: <span class="g">Settings</span>, <span class="g">Finance</span>, <span class="g">Open your rejected ads</span>',
  4: 'Next to the ad: <span class="g">Take action</span>',
  5: 'Click <span class="g">Fix issue</span>',
  6: '<span class="g">Get verified to run ads: United Kingdom</span>',
  7: 'Click <span class="g">Get started</span>',
  8: 'Type in <span class="g">your own</span> FCA number, then <span class="g">Next</span>',
  10: 'Back in your portal: <span class="g">I’ve done this</span>',
};
fs.mkdirSync('work/bokeh', { recursive: true });
const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', protocolTimeout: 300000 });
const p = await b.newPage(); await p.setViewport({ width: 1920, height: 1080, deviceScaleFactor: 2 });
const here = `file://${process.cwd()}`; let n = 0;
for (const [s, t] of Object.entries(C)) { n++; await p.goto(`${here}/caps.html?n=${s === '10' ? 8 : n}&t=${encodeURIComponent(t)}`); await p.screenshot({ path: `work/cap${s}.png`, omitBackground: true }); }
for (const s of ['intro', 'before', 'code', 'outro']) { await p.goto(`${here}/card.html?s=${s}`); await new Promise((r) => setTimeout(r, 500)); await p.screenshot({ path: `work/card_${s}.png`, omitBackground: true }); }
await p.setViewport({ width: 1920, height: 1080, deviceScaleFactor: 1 });
if (!process.argv.includes('nobokeh')) for (let f = 0; f < 15 * 15; f++) { await p.goto(`${here}/bokeh.html?t=${(f / 15).toFixed(3)}`); await p.screenshot({ path: `work/bokeh/${String(f).padStart(4, '0')}.png` }); }
await b.close();
