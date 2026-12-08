// Add a payment card to the ad account: cursor glides, clicks (ripple), screen changes. node anim.mjs <shot>
// Targets are element ids on pay.html, measured on the screen they're clicked on.
import puppeteer from 'puppeteer-core';
import fs from 'fs';
const FPS = 30;
// segments: [state, from, to, seconds, click-at-end]; from/to are element ids or [x,y]
const SHOTS = {
  2: [['start',[1100,500],[1100,500],2.6],['start',[1100,500],[30,300],1.2],['startExp',[30,300],[30,300],1.0],['startExp',[30,300],'alltools2',1.2,true],['tools2','alltools2','alltools2',1.4]],
  3: [['tools2','alltools2','billing',1.4,true],['tools2','billing','billing',1.2]],
  4: [['bill0','billing','pmnav',1.4,true],['bill0','pmnav','pmnav',0.8]],
  5: [['pmTop','pmnav',[1100,260],1.0],['pmTop',[1100,260],[1100,260],3.2],['pmS1',[1100,260],[1100,500],0.3],['pmS2',[1100,500],[1100,500],0.3],['pmS3',[1100,500],[1100,500],0.3],['pmS4',[1100,500],[1100,500],0.3],['pmAcct',[1100,500],'selacc',1.2],['pmAcct','selacc','selacc',2.4],['pmAcct','selacc','addpm2',1.2,true],['pmAcct','addpm2','addpm2',0.8]],
  6: [['pmD1','addpm2','debit',1.2],['pmD1','debit','debit',1.0],['pmD1','debit','next',1.0,true],['pmD1','next','next',0.6]],
  7: [['pmD2a','next','cname',1.0],['pmD2a','cname','cname',1.0],['pmD2b','cname','cnum',1.0],['pmD2b','cnum','save',1.2,true],['pmD2b','save','save',0.6]],
  8: [['pmPaid','save','how2',1.4],['pmPaid','how2','how2',3.0]],
};
const n = process.argv[2], dir = `anim/s${n}`; fs.rmSync(dir,{recursive:true,force:true}); fs.mkdirSync(dir,{recursive:true});
const ease = t => t<.5 ? 2*t*t : 1-Math.pow(-2*t+2,2)/2;
const b = await puppeteer.launch({executablePath:process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless:'new'});
const p = await b.newPage(); await p.setViewport({width:1920,height:1080,deviceScaleFactor:2});
const url = (q) => `file://${process.cwd()}/pay.html?${q}`;
const where = async (st, t) => {
  if (Array.isArray(t)) return t;
  for (const s of [st, ...Object.values(SHOTS).flat().map((x) => x[0])]) {
    await p.goto(url(`s=${s}`));
    const r = await p.evaluate((id) => { const e = document.getElementById(id); if (!e) return null; const b = e.getBoundingClientRect(); return [b.x + b.width / 2 - 6, b.y + b.height / 2 - 6]; }, t);
    if (r) return r;
  }
  throw new Error(`no #${t}`);
};
let i = 0, ripple = -1; const RIP = 8;
for (const [st,from,to,sec,click] of SHOTS[n]) {
  const a = await where(st, from), z = await where(st, to), N = Math.round(sec*FPS);
  for (let k=0;k<N;k++) {
    const t = N>1 ? ease(k/(N-1)) : 1, x = a[0]+(z[0]-a[0])*t, y = a[1]+(z[1]-a[1])*t;
    const r = ripple>=0 && ripple<RIP ? (ripple+1)/RIP : 0; if (ripple>=0) ripple++;
    await p.goto(url(`s=${st}&x=${x.toFixed(1)}&y=${y.toFixed(1)}&r=${r.toFixed(2)}`));
    await p.screenshot({path:`${dir}/${String(i++).padStart(4,'0')}.png`});
  }
  if (click) ripple = 0;
}
await b.close();
console.log(n, i, 'frames');
