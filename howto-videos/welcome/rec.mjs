// Records one shot of the welcome video from the REAL local portal pages: a drawn cursor glides and clicks.
// node rec.mjs <shot>. Steps: ['go', url] | ['hash', h] | ['to', target, secs] | ['click', target, real?] | ['hold', secs] | ['scroll', y, secs] | ['mark', target]
// target = 'text:<exact button/link text>' | 'sel:<css>' | [x,y]
import puppeteer from 'puppeteer-core';
import fs from 'fs';
const B='http://localhost:5223', K='dead'.repeat(12), FPS=30;
const NEW=`/demo?k=${K}&demo=new`, LIVE=`/arktek?k=${K}&demo=live&surveys=1`, QS=`/demo?k=${K}&demo=questions`;
const SHOTS = {
  2:  [['go','/rec-onb?crew=1&stage=email'],['emailpage'],['hold',1.2],['scroll',520,1.6],['to','text:Open your portal',1.4],['click','text:Open your portal'],['hold',0.6],['go','/rec-onb?crew=1&stage=signin'],['hold',3.0]],
  3:  [['go','/rec-onb?crew=1&stage=signin'],['to','sel:#portal-email',1.2],['hold',1.6],['to','text:Email me a sign-in link',1.2],['click','text:Email me a sign-in link',true],['hold',3.2]],
  4:  [['go','/sign-in/confirm?crew=1&t=x'],['hold',1.6],['to','text:Sign me in',1.4],['click','text:Sign me in'],['hold',2.4]],
  5:  [['go','/rec-onb?crew=1&stage=setup'],['to','text:Get set up',1.2],['hold',1.6],['to',"text:Let’s go",1.6],['click',"text:Let’s go",true],['hold',2.4]],
  6:  [['go','/rec-onb?crew=1&stage=setup'],['click',"text:Let’s go",true,true],['hold',0.6],['nextpage',2],['hold',1.6],['nextpage',2],['hold',2.0]],
  7: [['go','/rec-onb?crew=1&stage=setup'],['click',"text:Let’s go",true,true],['skipto','Let us into your Facebook'],['hold',1.0],['to','sel:video',1.4],['hold',2.4],['scroll',640,1.4],['to','text:I need a hand',1.4],['click','text:I need a hand',true],['hold',3.0]],
  8: [['go',NEW],['hold',0.6],['scroll',560,1.4],['to',"text:Book a call and we'll help",1.4],['hold',1.0],['click',"text:Book a call and we'll help"],['hold',0.4],['go',NEW+'#book-access'],['hold',1.4],['pickday'],['hold',1.0],['picktime'],['hold',1.0],['tobook'],['hold',2.2]],
  9: [['go','/rec-onb?crew=1&stage=setup&rec=1'],['click',"text:Let’s go",true,true],['skipto','Your onboarding call'],['hide','A call has already been booked'],['hide','Preview'],['hold',1.2],['pickday'],['hold',1.0],['picktime'],['hold',1.0],['tobook'],['hold',3.0]],
  10: [['go','/rec-onb?crew=1&stage=after'],['hold',2.0],['scroll',300,1.4],['to','text:Go to your portal',1.6],['hold',2.4]],
  11:  [['go',QS],['hold',1.0],['to',"text:Where you're up to",1.4],['mark',"text:Where you're up to"],['hold',4.0]],
  12: [['go',QS],['hold',1.0],['to','text:Your questions',1.4],['hold',1.0],['scroll',700,1.6],['hold',3.0]],
  13: [['go',LIVE+'#surveys'],['hold',1.2],['to','row:Jamie Specimen',1.4],['click','row:Jamie Specimen',true],['hold',1.4],['to','text:Where this job is',1.0],['hold',1.0],['to',[1006,458],1.0],['hold',0.6],['to',[1236,458],0.8],['hold',1.6]],
  14: [['go',LIVE+'#surveys'],['click','row:Jamie Specimen',true,true],['hold',0.8],['to',[1236,458],1.0],['hold',1.4],['to',[1306,394],1.0],['hold',1.2],['to',[1236,458],0.8],['hold',3.0]],
  15: [['go',LIVE+'#settings'],['hold',1.0],['to','text:Hours and days off',1.4],['hold',1.6],['to','text:Areas we cover',1.0],['hold',2.2]],
  16: [['go',LIVE+'#help'],['hold',1.0],['scroll',300,1.4],['to','sel:textarea',1.6],['hold',1.6],['to','text:Book a call',1.2],['hold',2.6]],
};
const n = process.argv[2], dir = `anim/s${n}`; fs.rmSync(dir,{recursive:true,force:true}); fs.mkdirSync(dir,{recursive:true});
const b = await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless:'new'});
const p = await b.newPage(); await p.setViewport({width:1920,height:1080,deviceScaleFactor:1});
const wait = (ms) => new Promise(r=>setTimeout(r,ms));
const ease = t => t<.5 ? 2*t*t : 1-Math.pow(-2*t+2,2)/2;
let cur=[960,700], i=0, ripple=-1, ring=null;
const CUR = `<svg viewBox="0 0 24 24" width="34" height="34"><path d="M4 2l16 10-7 1.5L9.5 21z" fill="#000" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>`;
const frame = async () => {
  const r = ripple>=0 && ripple<8 ? (ripple+1)/8 : 0; if (ripple>=0) ripple++;
  await p.evaluate(({x,y,r,CUR,ring}) => {
    let c=document.getElementById('__cur'); if(!c){c=document.createElement('div');c.id='__cur';c.style.cssText='position:fixed;z-index:2147483647;pointer-events:none;width:34px;height:34px';c.innerHTML=CUR;document.body.appendChild(c)}
    c.style.left=x+'px'; c.style.top=y+'px';
    let g=document.getElementById('__rip'); if(!g){g=document.createElement('div');g.id='__rip';g.style.cssText='position:fixed;z-index:2147483646;pointer-events:none;border-radius:50%;border:4px solid rgba(74,158,79,.6);transform:translate(-50%,-50%)';document.body.appendChild(g)}
    g.style.display=r>0?'block':'none'; g.style.left=(x+4)+'px'; g.style.top=(y+4)+'px'; g.style.width=g.style.height=(30+70*r)+'px'; g.style.opacity=1-r;
    let m=document.getElementById('__mark'); if(ring){ if(!m){m=document.createElement('div');m.id='__mark';m.style.cssText='position:fixed;z-index:2147483645;pointer-events:none;border:4px solid #f5b800;border-radius:14px';document.body.appendChild(m)} m.style.left=(ring[0]-8)+'px';m.style.top=(ring[1]-8)+'px';m.style.width=(ring[2]+16)+'px';m.style.height=(ring[3]+16)+'px'} else if(m) m.remove();
  },{x:cur[0],y:cur[1],r,CUR,ring});
  await p.screenshot({path:`${dir}/${String(i++).padStart(4,'0')}.png`});
};
const find = async (t) => {
  if (Array.isArray(t)) return {c:t};
  return p.evaluate((t) => {
    let el=null;
    if (t.startsWith('sel:')) el=document.querySelector(t.slice(4));
    else if (t.startsWith('row:')) el=[...document.querySelectorAll('a,button,[role=button],tr')].find(e=>e.textContent.includes(t.slice(4)) && e.textContent.length<300);
    else { const s=t.slice(5); el=[...document.querySelectorAll('button,a,h1,h2,h3,label,summary,[role=tab],span,div,p')].filter(e=>e.textContent.trim()===s && e.offsetParent!==null).sort((a,b)=>a.textContent.length-b.textContent.length)[0] }
    if(!el) return null; el.scrollIntoView({block:'nearest'}); const r=el.getBoundingClientRect(); return {c:[r.x+Math.min(r.width/2,140)-6, r.y+r.height/2-6], box:[r.x,r.y,r.width,r.height]};
  }, t);
};
const realClick = (t) => p.evaluate((t) => { let el; if (t.startsWith('sel:')) el=document.querySelector(t.slice(4)); else if (t.startsWith('row:')) el=[...document.querySelectorAll('a,button,[role=button],tr')].find(e=>e.textContent.includes(t.slice(4)) && e.textContent.length<300); else { const s=t.slice(5); el=[...document.querySelectorAll('button,a')].find(e=>e.textContent.trim()===s) } el&&el.click(); }, t);
const nextBtn = () => p.evaluate(() => { const el=[...document.querySelectorAll('button')].filter(e=>/^(Save and continue|Continue|Next|Skip)/i.test(e.textContent.trim())).pop(); el&&el.click(); return !!el });
const heading = () => p.evaluate(() => document.querySelector('h1')?.textContent || '');
for (const [k,a,b2,silent] of SHOTS[n]) {
  if (k==='go') { await p.goto(B+a,{waitUntil:'networkidle2',timeout:60000}); await wait(1800); ring=null; }
  else if (k==='emailpage') { const html = await p.evaluate(()=>document.querySelector('iframe').srcdoc); await p.setContent(html,{waitUntil:'domcontentloaded'}).catch(()=>{}); await wait(2500); }
  else if (k==='hide') { await p.evaluate((t)=>{ for (const e of [...document.querySelectorAll('p,div,button,label')]) { if (e.textContent.includes(t) && e.textContent.length<220) e.style.visibility='hidden' } }, a); }
  else if (k==='pickday' || k==='picktime') {
    const t = await p.evaluate((k) => { const bs=[...document.querySelectorAll('button')].filter(b=>b.offsetParent!==null && !b.disabled && (k==='pickday' ? /^(Mon|Tue|Wed|Thu|Fri)/.test(b.textContent.trim()) && b.textContent.trim().length<16 : /^\d{1,2}:\d{2}/.test(b.textContent.trim()))); const b=bs[k==='pickday'?1:1]||bs[0]; if(!b) return null; b.scrollIntoView({block:'center'}); const r=b.getBoundingClientRect(); return {c:[r.x+r.width/2-6,r.y+r.height/2-6], i:bs.indexOf(b)} }, k);
    if (!t) { console.error('no', k); continue }
    const s0=cur.slice(), N=Math.round(1.0*FPS); for(let f=0;f<N;f++){ const e=ease(f/(N-1)); cur=[s0[0]+(t.c[0]-s0[0])*e, s0[1]+(t.c[1]-s0[1])*e]; await frame(); }
    ripple=0; await p.evaluate(({k,i}) => { const bs=[...document.querySelectorAll('button')].filter(b=>b.offsetParent!==null && !b.disabled && (k==='pickday' ? /^(Mon|Tue|Wed|Thu|Fri)/.test(b.textContent.trim()) && b.textContent.trim().length<16 : /^\d{1,2}:\d{2}/.test(b.textContent.trim()))); bs[i]?.click() }, {k, i:t.i});
  }
  else if (k==='tobook') { const t = await p.evaluate(() => { const b=[...document.querySelectorAll('button')].find(b=>/^Book (Mon|Tue|Wed|Thu|Fri|Sat|Sun)/.test(b.textContent.trim())); if(!b) return null; const r=b.getBoundingClientRect(); return [r.x+Math.min(r.width/2,120)-6, r.y+r.height/2-6] }); if (t) { const s0=cur.slice(), N=Math.round(1.0*FPS); for(let f=0;f<N;f++){ const e=ease(f/(N-1)); cur=[s0[0]+(t[0]-s0[0])*e, s0[1]+(t[1]-s0[1])*e]; await frame(); } } }
  else if (k==='hold') { for (let f=0; f<Math.round(a*FPS); f++) await frame(); }
  else if (k==='scroll') { const y0=await p.evaluate(()=>window.scrollY); const N=Math.round(b2*FPS); for(let f=0;f<N;f++){ await p.evaluate((y)=>window.scrollTo(0,y), y0+(a-y0)*ease(f/(N-1||1))); await frame(); } }
  else if (k==='to') { const t=await find(a); if(!t){console.error('missing',a);continue} const s=cur.slice(), N=Math.round(b2*FPS); for(let f=0;f<N;f++){ const e=ease(f/(N-1||1)); cur=[s[0]+(t.c[0]-s[0])*e, s[1]+(t.c[1]-s[1])*e]; await frame(); } }
  else if (k==='mark') { const t=await find(a); if(t){ ring=t.box; const card = await p.evaluate((y)=>{const els=[...document.querySelectorAll('section,div')].filter(d=>{const r=d.getBoundingClientRect(); return r.top<=y+10 && r.top>=y-60 && r.width>600 && r.height>80 && r.height<400}); const r=els.sort((a,b)=>a.getBoundingClientRect().height-b.getBoundingClientRect().height)[0]?.getBoundingClientRect(); return r?[r.x,r.y,r.width,r.height]:null}, t.box[1]); if(card) ring=card; } }
  else if (k==='click') { if (!silent) ripple=0; if (b2) await realClick(a); if (silent) await wait(1500); }
  else if (k==='nextpage') { for(let j=0;j<a;j++){ await nextBtn(); await wait(700);} await wait(800); }
  else if (k==='skipto') { for(let j=0;j<20 && !(await heading()).includes(a);j++){ await nextBtn(); await wait(600);} await wait(900); }
}
await b.close(); console.log(n, i, 'frames');
