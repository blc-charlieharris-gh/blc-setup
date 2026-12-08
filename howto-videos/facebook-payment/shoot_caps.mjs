import puppeteer from 'puppeteer-core';
const C = {2:'Hover over the icons, then <span class="g">All tools</span> at the bottom',3:'Under Manage: <span class="g">Billing &amp; payments</span>',4:'On the left: <span class="g">Payment methods</span>',5:'Second box, <span class="g">Payment methods by account</span>: <span class="g">Add payment method</span>',6:'<span class="g">Debit or credit card</span>, then <span class="g">Next</span>',7:'Enter your card, then <span class="g">Save</span>',8:'Your card shows on your ad account'};
const b = await puppeteer.launch({executablePath:process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless:'new'});
const p = await b.newPage(); await p.setViewport({width:1920,height:1080,deviceScaleFactor:2});
for (const [s,t] of Object.entries(C)) { await p.goto(`file://${process.cwd()}/../../shared/caps.html?n=${s-1}&t=${encodeURIComponent(t)}`); await p.screenshot({path:`cap${s}.png`, omitBackground:true}); }
for (const s of ['intro','outro']) { await p.goto(`file://${process.cwd()}/card.html?s=${s}`); await p.addStyleTag({content:'html,body{background:transparent!important}'}); await new Promise(r=>setTimeout(r,300)); await p.screenshot({path:`cap_${s}.png`, omitBackground:true}); }
await b.close();
