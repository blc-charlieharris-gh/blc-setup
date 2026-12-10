// One still per screen, for checking against live Meta: node stills.mjs -> stills/<state>.png
import puppeteer from 'puppeteer-core';
import fs from 'fs';
const STATES = ['home', 'homeDrop', 'homeSet', 'overview', 'people', 'peopleMenu', 'perm', 'permOn', 'peopleFull'];
fs.mkdirSync('stills', { recursive: true });
const b = await puppeteer.launch({ executablePath: process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new' });
const p = await b.newPage(); await p.setViewport({ width: 1920, height: 1080 });
for (const s of STATES) { await p.goto(`file://${process.cwd()}/access.html?s=${s}`); await p.screenshot({ path: `stills/${s}.png` }); }
await b.close();
