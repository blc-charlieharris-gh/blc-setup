// The real portal's Finance page (sample business), from a Hub dev server: node portal.mjs http://localhost:5217
import puppeteer from 'puppeteer-core'; import fs from 'fs';
fs.mkdirSync('work', { recursive: true });
const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', protocolTimeout: 300000 });
const p = await b.newPage(); await p.setViewport({ width: 1920, height: 1080, deviceScaleFactor: 2 });
await p.goto(`${process.argv[2]}/arktek?k=${'dead'.repeat(12)}&demo=live&fca=asked#finance`, { waitUntil: 'domcontentloaded', timeout: 180000 });
const at = async (words, file) => {
  const find = (t) => [...document.querySelectorAll('a,button')].find((e) => e.textContent.trim().replace('’', "'") === t);
  await p.waitForFunction(`(${find})(${JSON.stringify(words)})`, { timeout: 180000 });
  await new Promise((r) => setTimeout(r, 4000));
  await p.evaluate(`(${find})(${JSON.stringify(words)}).scrollIntoView({ block: 'center' })`);
  await new Promise((r) => setTimeout(r, 1500));
  const r = await p.evaluate(`(() => { const x = (${find})(${JSON.stringify(words)}).getBoundingClientRect(); return [x.x + x.width / 2, x.y + x.height / 2] })()`);
  await p.screenshot({ path: `work/${file}.png` }); console.log(file, r); return r;
};
const spots = { portal: await at('Open your rejected ads', 'portal'), portalDone: await at("I've done this", 'portalDone') };
fs.writeFileSync('work/spots.json', JSON.stringify(spots)); await b.close();
