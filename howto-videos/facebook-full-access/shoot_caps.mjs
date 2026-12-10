// Captions (work/capN.png), intro/outro words (work/cap_intro.png, cap_outro.png) and the bokeh frames (work/bokeh/*.png).
import puppeteer from 'puppeteer-core';
import fs from 'fs';
const C = {
  2: 'Go to <span class="g">business.facebook.com</span>, check your business',
  3: 'Bottom left: <span class="g">Settings</span>, then <span class="g">Business settings</span>',
  4: 'Under Users: <span class="g">People</span>',
  5: 'Find <span class="g">access@installrhub.com</span>, then the <span class="g">three dots</span>',
  6: '<span class="g">Edit business portfolio permissions</span>',
  7: 'Under Full access: turn on <span class="g">Manage</span>',
  8: 'Click <span class="g">Save</span>',
  9: 'Now: <span class="g">Full access, Everything</span>',
};
fs.mkdirSync('work/bokeh', { recursive: true });
fs.copyFileSync('/Users/charlotteharris/code/BLC/site-installrhub/installrhub-static/images/installrhub-logo-white.svg', 'logo-white.svg');
const b = await puppeteer.launch({ executablePath: process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new' });
const p = await b.newPage(); await p.setViewport({ width: 1920, height: 1080, deviceScaleFactor: 2 });
for (const [s, t] of Object.entries(C)) { await p.goto(`file://${process.cwd()}/caps.html?n=${s - 1}&t=${encodeURIComponent(t)}`); await p.screenshot({ path: `work/cap${s}.png`, omitBackground: true }); }
for (const s of ['intro', 'outro']) { await p.goto(`file://${process.cwd()}/card.html?s=${s}`); await new Promise((r) => setTimeout(r, 300)); await p.screenshot({ path: `work/cap_${s}.png`, omitBackground: true }); }
await p.setViewport({ width: 1920, height: 1080, deviceScaleFactor: 1 });
for (let f = 0; f < 12 * 30; f++) { await p.goto(`file://${process.cwd()}/bokeh.html?t=${(f / 30).toFixed(3)}`); await p.screenshot({ path: `work/bokeh/${String(f).padStart(4, '0')}.png` }); }
await b.close();
